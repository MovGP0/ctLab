"""Build the 3U ctLab rack with SolidCraft CLI and KiCad 10. Run from repository root."""
import csv
from collections import Counter
from decimal import Decimal
import re
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import struct
import tempfile

OUT = Path("Mechanical/RPI").resolve()
OUT.mkdir(parents=True, exist_ok=True)
CLI = shutil.which("kicad-cli") or Path(os.environ.get("LOCALAPPDATA", "")) / "Programs/KiCad/10.0/bin/kicad-cli.exe"
SC = "solidcraft-cli"
AL, DARK, BLACK, BLUE = "#b8c2c8", "#324452", "#1a2229", "#17658a"
STEEL, GOLD, NYLON = "#d9dfe2", "#c5a15b", "#f0eee3"
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
RACK_X = -.15
SPAN = 84 * 5.08
BAY = 50.5
PITCH = 10 * 5.08
HEIGHT = 128.4
THICK = 2.5
BOARD = 30.32
TOP = 114.2
FRONT = -160.4
EFP_X = BAY / 2
EFP_Z = -13.60
C6_SHIFT = 1.6  # 16.1 mm to the glass vs 14.5 mm on the Feather
C6_MOUNTS = [(s*x,y) for x,y in [(6.64,16.215),(8.16,-15.785)] for s in (-1,1)]
ENC = TOP - 77.5
LCD = 79.218
EARS = (5.5,45)
PILLARS = [(x, y) for x in (EFP_X-17.78, EFP_X+17.78) for y in (TOP-5.08, TOP-96.52)]
SLOTS = [(x, y) for x in (7.45, BAY-7.45) for y in (3, 125.4)]
cmds = []
colors = {}
hardware = []
# Port centres from the bottom of the Pi board, in front view.
PORTS = {
    "Pi3": (("LAN",10.25),("USB2",29),("USB2",47)),
    "Pi4": (("USB2",9),("USB3",27),("LAN",45.75)),
    "Pi5": (("LAN",10.2),("USB3",29.1),("USB2",47)),
}


def cmd(key, **params):
    cmds.append(dict(command=key, params=params))


def name_body(name, color):
    colors.setdefault(color, []).append(name)
    return dict(body_name=name, name=name, operation="new")


def box(name, x, y, z, w, h, depth, color=AL, cut=None, join=None):
    if cut or join:
        args = dict(name=name, targets=[cut or join], operation="cut" if cut else "join")
    else:
        args = name_body(name, color)
    cmd("solid.box", corner=[x,y,z], length=w, width=h, height=depth, **args)


def cyl(name, xyz, diameter, length, color=STEEL, axis=Z, cut=None, join=None):
    if cut or join:
        args = dict(name=name, targets=[cut or join], operation="cut" if cut else "join")
    else:
        args = name_body(name, color)
    cmd("solid.cylinder", base=xyz, axis=axis, diameter=diameter, height=length, **args)


def bevel(name, picks, radius, label):
    cmd("solid.fillet", body=name, edges=picks, radius=radius, name=label)


def window(name, x, y, w, h, radius):
    box(name, x-w/2, y-h/2, -1, w, h, "plate + 2", cut="Faceplate")
    bevel("Faceplate", [[x+i*w/2, y+j*h/2, 1.25] for i in (-1,1) for j in (-1,1)],
          radius, name+" radii")


def panel(module):
    cmd("parameters.add", name="plate", expression="2.5 mm")
    box("Faceplate", 0,0,0,BAY,HEIGHT,"plate",AL)
    for i,(x,y) in enumerate(SLOTS):
        window(f"Rail slot {i+1}",x,y,5.9,3.3,1.64)
    cmd("parameters.add", name="shaftClearance", expression="12.5 mm")
    window("TFT bezel seat",EFP_X,86,29.7,57.5,1.5)
    for i,x in enumerate(EARS):
        cyl(f"Bezel fixing {i}",[x,82,-1],2.8,"plate + 2",cut="Faceplate")
    for i,(x,y) in enumerate(PILLARS):
        cyl(f"Display fixing {i+1}",[x,y,-1],3.4,"plate + 2",cut="Faceplate")
    cyl("Knob throat",[EFP_X,ENC,-1],"shaftClearance","plate + 2",cut="Faceplate")


def run(args, data=None):
    p = subprocess.run([str(x) for x in args], input=data, capture_output=True)
    if p.returncode:
        raise RuntimeError((str(args[1:3]),p.stderr.decode(errors="replace")[-950:],
                            p.stdout.decode(errors="replace")[-400:]))


def make(name, work, extra=(), step=False):
    for color, names in colors.items():
        cmd("appearance.assign", bodies=names, color=color)
    out = OUT / (name+".sc")
    info = work / (name+".json")
    args = [SC,"run","-","--save",out,"--json-out",info,"--quiet",*extra]
    if step:
        args += ["--out",out.with_suffix(".step")]
    run(args, json.dumps(cmds).encode())
    bodies = json.loads(info.read_bytes())["bodies"]
    assert bodies and all(a["closed"] for a in bodies)
    print(name,len(bodies),"closed bodies",flush=True)
    colors.clear()
    cmds.clear()
    return {a["name"]: a for a in bodies}


def plate_files(work, module):
    name = module+"-Panel"
    panel(module)
    cmd("sheet.recognize",body="Faceplate",face=[12,50,2.5],name="Recognize aluminium sheet",new_rule="Aluminium 2.5")
    cmd("sheet.export_dxf",body="Faceplate",path=str(OUT/(name+".dxf")),units="mm",curves="arcs")
    plate = make(name,work,step=True)["Faceplate"]
    assert all(abs(a-b)<.001 for a,b in zip(plate["bbox"]["max"],(50.5,128.4,2.5)))
    return plate


def board(work, module):
    matrix = {
        "EFP": [[1,0,0,EFP_X-21.59],[0,1,0,TOP],[0,0,1,EFP_Z]],
        "EFP-C6": [[1,0,0,EFP_X-21.59],[0,1,0,TOP],[0,0,1,EFP_Z-C6_SHIFT]],
    }[module]
    path = Path("KiCad")/module/(module+".kicad_pcb")
    p = work / (module+".step")
    run([CLI,"pcb","export","step","--user-origin","50x50mm","--force","-o",p,path])
    cmd("file.insert_step",path=str(p.resolve()),name=module,link=False,matrix=matrix)


def bezel(standalone=False, flat=False):
    # Keep header tails below the surround. Hood over the Feather's end connectors.
    x,y,z = (-1.5,-57.5,3.2) if standalone else (0,0,0)
    body = "Port insert"
    box(body,x+10.65,y+57.5,z-.8,29.2,57,3.3 if flat else 8.4,DARK)
    bevel(body,[[x+a,y+b,z+1] for a in (10.65,39.85) for b in (57.5,114.5)],1.3,"Outer corners")
    if flat:
        # A step at Z=1 clears the board behind the glass. Allow for the
        # folded display flex at the USB end, below the visible pixels.
        box("Glass and flex",x+14.95,y+64.75,z-1,20.6,38.25,4,cut=body)
        bevel(body,[[x+a,y+b,z+2] for a in (14.95,35.55) for b in (64.75,103)],3,"LCD corners")
        box("C6 module clearance",x+14.35,y+64.4,z-1,21.8,39.6,2,cut=body)
        bevel(body,[[x+a,y+b,z] for a in (14.35,36.15) for b in (64.4,104)],2.55,"Rear corners")
    else:
        hood(body,x,y,z)
    for i,cx in enumerate(EARS):
        box(f"Ear {i}",x+(1.5 if i==0 else 38.6),y+78,z-3.2,10.4,8,3.2,join=body)
        cyl(f"Through hole {i}",[x+cx,y+82,z-4],2.8,5,cut=body)


def hood(body,x,y,z):
    box("Flush surround",x+10,y+57,z+2.5,31,36.95,6,cut=body)
    bevel(body,[[x+a,y+93.95,z+5] for a in (10.65,39.85)],1.3,"Hood corners")
    bevel(body,[[x+25,y+114.5,z+7.6]],.8,"Hood lip")
    box("Header relief",x+12.1,y+58.8,z-1,26.3,54.3,2.5,cut=body)
    box("USB JST and buttons",x+12.1,y+95.05,z-1,26.3,18.05,7.35,cut=body)
    box("TFT glass",x+15.85,y+LCD-16.1,z-1,18.8,32.2,4.1,cut=body)
    bevel(body,[[x+a,y+LCD-16.1,z+2] for a in (15.85,34.65)],.6,"Glass corners")


def insert_file(work, model, draw=None):
    if model in ("EFP","EFP-C6"):
        bezel(True,model=="EFP-C6")
    else:
        draw(model,True)
    name = "Insert-"+model
    path = OUT/(name+".stl")
    bodies = make(name,work,["--out",path,"--quality","fine"],step=True)
    assert len(bodies)==1
    # Check winding and closed edges, then Euler characteristic for the through holes.
    data = path.read_bytes()
    assert len(data)==84+50*struct.unpack_from("<I",data,80)[0]
    edges = Counter()
    for tri in struct.iter_unpack("<12x9f2x",data[84:]):
        a,b,c = tri[:3],tri[3:6],tri[6:]
        assert len({a,b,c})==3
        edges.update(((a,b),(b,c),(c,a)))
    assert all(n==1 and edges[b,a]==1 for (a,b),n in edges.items())
    holes = 5 if model in PORTS else 3
    assert len({a for a,b in edges})-len(edges)//2+len(edges)//3==2-2*holes
    return bodies["Port insert"]["volume_mm3"]


def earlier_pi(model, gap):
    # Simplified mating envelopes for the older boards in the same J8 fixture.
    seat = 41.405
    box(model,seat,45.2,-85.4,1.6,56,85,"#108849")
    for i,(u,v) in enumerate((u,v) for u in (78.5,136.5) for v in (16.5,65.5)):
        cyl(f"Pi fixing {i}",[seat-1,TOP-v,FRONT+u],2.7,4,axis=X,cut=model)
        sleeve(f"Spacer {i}",[seat-gap,TOP-v,FRONT+u],X,5.2,2.7,gap,NYLON)
    box("J8 stack",seat-gap,95.16,-78.30,gap,5.08,50.8,BLACK)
    tip = 1.8 if model=="Pi3" else 2.6
    for i,(kind,offset) in enumerate(PORTS[model]):
        lan = kind=="LAN"
        h,w,rear = (13.5,16,-19.9) if lan else (16,15.2,-16.4)
        y = 45.2+offset
        box(f"Shell {i}",seat-h,y-w/2,rear,h,w,tip-rear,STEEL)
        for j in range(1 if lan else 2):
            x = seat-h+1.25+j*7.5
            box(f"Socket {i}-{j}",x,y-6.6,tip,11 if lan else 5.6,13.2,.1,BLACK)
            if not lan:
                box(f"Tongue {i}-{j}",x+1.35,y-6,tip+.1,1.3,12,.1,BLUE if kind=="USB3" else DARK)
    box("Audio jack",seat-6,42.5,-35.4,6,14.5,7,BLACK)
    for i,(z,w) in enumerate([(-74.2,9),(-53.4,16)] if model=="Pi3"
                             else [(-74.2,9),(-59.6,8),(-46,8)]):
        box(f"Side port {i}",seat-5,43.2,z-w/2,5,11,w,STEEL)


def knob(shift=0):
    cyl("Knob",[EFP_X,ENC,4],22,13,BLACK)
    bevel("Knob",[[EFP_X+11,ENC,17]],1.25,"Grip edge")
    cyl("Hub",[EFP_X,ENC,1.2-shift],10,2.85+shift,join="Knob")
    cyl("Shaft socket",[EFP_X,ENC,1-shift],6.15,7.5,cut="Knob")
    for j in range(24):
        a = j*math.pi/12
        cyl(f"Flute {j+1}",[EFP_X+11.4*math.cos(a),ENC+11.4*math.sin(a),3],1.6,15,cut="Knob")


def screw(name,xyz,d,length,direction=Z,color=STEEL):
    # Axis points out of the seat. Show a circular thread envelope and pan head.
    def at(v):
        return [x+v*a for x,a in zip(xyz,direction)]
    head = d*.63
    cyl(name,at(0),d*1.83,head,color,axis=direction)
    cyl(name+" shank",at(-length),d,length+.03,axis=direction,join=name)
    # A recessed cross makes the seating face and orientation visible.
    for j in range(2):
        wh = [d*.98,d*.20]
        if j: wh.reverse()
        dims = iter(wh)
        size = [head if a else next(dims) for a in direction]
        box(name+f" recess {j+1}",*[x-v/2 for x,v in zip(at(head),size)],*size,cut=name)
    hardware.append((name,d,length))


def sleeve(name,pos,axis,od,id_,length,color):
    cyl(name,pos,od,length,color,axis=axis)
    cyl(name+" bore",[x-.1*a for x,a in zip(pos,axis)],id_,length+.2,cut=name,axis=axis)


def display_mountings(shift=0):
    for i,(x,y) in enumerate(PILLARS,1):
        sleeve(f"TFT spacer {i}",[x,y,-12-shift],Z,5.5,3,12+shift,GOLD)
        screw(f"TFT front {i}",[x,y,2.5],3,8)
        screw(f"TFT rear {i}",[x,y,EFP_Z-shift],3,6,(0,0,-1))
    if shift:
        for i,(dx,dy) in enumerate(C6_MOUNTS):
            x,y = EFP_X+dx,TOP-30+dy
            sleeve(f"LCD sleeve {i}",[x,y,EFP_Z-shift+1.595],Z,3.2,2.2,8.5,NYLON)
            screw(f"LCD fixing {i}",[x,y,EFP_Z-shift],2,12,(0,0,-1))


def rail_screws():
    for i,(x,y) in enumerate(SLOTS,1):
        screw(f"Rail screw {i}",[x,y,2.5],2.5,8)


def frame(host_pitch):
    # 3U, 84 HP. Coordinates of the rack ears are symmetric about the subrack.
    for i, y in enumerate((-.8,119.2)):
        for j,z in enumerate((-12,-172,-234)):
            name = f"Cross rail {i+1}-{j+1}"
            box(name,RACK_X,y,z,SPAN,10,12,DARK)
            if j==0:
                for k,x in enumerate((7.45, host_pitch-.30-7.45, host_pitch+7.45, host_pitch+BAY-7.45)):
                    cyl(name+f" insert {k+1}",[x,(3,125.4)[i],-7],2.5,8,cut=name)
        box(f"Cover {i+1}",RACK_X,(-2.05,129.2)[i],-235.5,SPAN,1.25,235.5,AL)
        # One pair of U tracks, 2 mm channel, 0.2 mm running clearance at board edges.
        guide = f"Guide {i+1}"
        box(guide,26.565,(9.2,111.2)[i],-169,6,8,157,BLUE)
        box(guide+" channel",28.565,(14,110.2)[i],-170,2,4.2,159,cut=guide)
    for i,side in enumerate((-1,1)):
        edge = RACK_X+(SPAN if i else 0)
        px = edge if i else edge-2
        box(f"Cheek {i+1}",px,-2.05,-235.5,2,132.5,235.5,AL)
        ear = f"Rack ear {i+1}"
        ex = RACK_X+SPAN/2+side*232.55
        box(ear,edge+2 if i else edge-27.94,-2.05,-3,25.94,132.5,3,AL)
        for j,y in enumerate((19.75,64.2,108.65)):
            cyl(ear+f" cage clearance {j}",[ex,y,-4],7.2,5,cut=ear)
            if j!=1:
                sleeve(f"Rack washer {i}-{j}",[ex,y,0],Z,12,6.4,1.2,DARK)
                screw(f"Rack bolt {i}-{j}",[ex,y,1.2],6,16)
                sleeve(f"Cage nut {i}-{j}",[ex,y,-10],Z,11,6,7,GOLD)
        for j,z in enumerate((-9,-166,-228)):
            for k,y in enumerate((4.2,124.2)):
                x = edge + side*2
                for target in [f"Cheek {i+1}",f"Cross rail {k+1}-{j+1}"]:
                    cyl(f"Rail bore {i}-{j}-{k} "+target,[x+side,y,z],4,13,
                        axis=(-side,0,0),cut=target)
                screw(f"Frame bolt {i}-{j}-{k}",[x,y,z],4,10,(side,0,0))


def module_files(work, module):
    flat = module=="EFP-C6"
    panel("EFP" if flat else module)
    shift = C6_SHIFT if flat else 0
    knob(shift)
    display_mountings(shift)
    bezel(flat=flat)
    for i,x in enumerate(EARS):
        screw(f"Bezel bolt {i}",[x,82,2.5],2.5,8)
        sleeve(f"Bezel nut {i}",[x,82,-5.2],Z,5.8,2.5,2,NYLON)
    panel_marks("EFP")
    rail_screws()
    board(work,module)
    cmd("view.save",name="Controls",camera=dict(target=[BAY/2,64.2,0],yaw=0,pitch=1.570796,distance=196))
    return make(module+"-Module",work,step=True)


def panel_marks(module):
    # Markings and cuts use the individual plate's lower-left corner.
    first = len(cmds)
    cmd("sketch.create",plane="XY",offset=2.5,name="Legends")
    assert module == "EFP"
    cmd("sketch.text",at=[EFP_X-9,17.4],height=2.1,text="PUSH  /  SET")
    cmd("sketch.solve")
    cmd("sketch.finish")
    cmd("solid.extrude",name="Printed legends",body_name="Ink",operation="new",distance=.025)
    # Ask SolidCraft for outlines, including separate dots and punctuation.
    result=json.loads(subprocess.check_output([SC,"run","-","--results"],input=json.dumps(cmds[first:]).encode()))
    assert result[-3]["dof"]==0 and result[-3]["status"]=="solved"
    colors.setdefault(DARK,[]).extend(result[-1]["created_bodies"])
    cmd("sketch.export_dxf",sketch="Legends",layer="MARK",path=str(OUT/(module+"-Marking-only.dxf")),units="mm")



def covers():
    for side in (-1,1):
        for x in range(20,422,24):
            for j in range(3):
                box(f"Vent {side} {x} {j}",x+6*j,(-3 if side<0 else 129),-102,
                    2.8,3,60,cut=f"Cover {1 if side<0 else 2}")
        for x in (74,213,352):
            for z in (-7.5,-166,-228):
                i=1 if side<0 else 2
                j=1 if z>-100 else 2 if z>-200 else 3
                y=-2.05 if side<0 else 130.45
                for target in [f"Cover {i}",f"Cross rail {i}-{j}"]:
                    cyl(f"Cover hole {i}-{j}-{x} "+target,[x,y+side,z],3,8,cut=target,axis=(0,-side,0))
                name = f"Cover screw {i}-{j}-{x}"
                shape = dict(base=[x,y,z],axis=(0,-side,0),height=1.5,diameter=6,top_diameter=3)
                for target in [f"Cover {i}",f"Cross rail {i}-{j}"]:
                    cmd("solid.cone",**shape,operation="cut",targets=[target],name=name+" countersink "+target)
                cmd("solid.cone",**shape,**name_body(name,STEEL))
                cyl(name+" thread",[x,y-1.4*side,z],3,4.6,axis=(0,-side,0),join=name)
                box(name+" drive",x-1.55,y-.6,z-.4,3.1,1.2,.8,cut=name)
                hardware.append((name,3,6))


def inspect(name, command, **params):
    return json.loads(subprocess.check_output([SC,"exec","--in",OUT/(name+".sc"),
                                                command,json.dumps(params)]))


def validate_dxf(name, width=BAY, slots=SLOTS):
    """Check joins on the SolidCraft line/arc export. The marking sketch stays separate."""
    text = (OUT/name).read_text(encoding="ascii")
    assert re.search(r"\$INSUNITS\s+70\s+4\s",text)
    raw = text.split("ENTITIES",1)[1].split("ENDSEC",1)[0]
    graph, holes = {}, set()
    for part in re.split(r"\n\s*0\n(?=LINE|ARC|CIRCLE)",raw)[1:]:
        data = part.split()
        info = dict(zip(data[1::2],data[2::2]))
        x,y = float(info["10"]),float(info["20"])
        if data[0]=="CIRCLE":
            holes.add((x,y,2*float(info["40"])))
            continue
        if data[0]=="LINE":
            pts = [(x,y),(float(info["11"]),float(info["21"]))]
        else:
            pts = [(x+float(info["40"])*math.cos(math.radians(float(info[i]))),
                    y+float(info["40"])*math.sin(math.radians(float(info[i])))) for i in ("50","51")]
        a,b = [tuple(round(z,5) for z in pt) for pt in pts]
        assert a!=b and b not in graph.get(a,[])
        graph.setdefault(a,[]).append(b)
        graph.setdefault(b,[]).append(a)
    assert graph and all(len(v)==2 for v in graph.values())
    loops = []
    while graph:
        a = next(iter(graph))
        nodes = [a]
        prev = None
        while a in graph:
            p,q = graph.pop(a)
            prev,a = a,(q if p==prev else p)
            nodes.append(a)
        assert a==nodes[0]
        loops.append(tuple((min(row),max(row)) for row in zip(*nodes)))
    if name.endswith("-Panel.dxf"):
        expected = [(0,width,0,128.4)]
        expected.extend((x-2.95,x+2.95,y-1.65,y+1.65) for x,y in slots)
        if Path(name).name=="RPI8-Panel.dxf":
            assert holes=={(23.625,14.7,2.8),(23.625,113.7,2.8),(11.2,21.2,2.8),(11.2,89.2,2.8)}
            expected.append((5.835,29.635,25.2,85.2))
        else:
            assert holes=={(x,y,3.4) for x in (7.47,43.03) for y in (17.68,109.12)}|{(25.25,36.7,12.5),(5.5,82,2.8),(45,82,2.8)}
            expected.append((10.4,40.1,57.25,114.75))
        assert set(loops)=={((round(a,5),round(b,5)),(round(c,5),round(d,5))) for a,b,c,d in expected}
    else:
        assert all(0<=x[0]<x[1]<=BAY and 0<=y[0]<y[1]<=HEIGHT for x,y in loops)
    print(name,len(holes)+len(loops),"closed contours")


def snapshot(name, output, x,y,z,distance,width,height,yaw=0,pitch=math.pi/2):
    camera = dict(target=[x,y,z],yaw=yaw,pitch=pitch,distance=distance)
    run([SC,"snapshot",Path(name).with_suffix(".step"),"--camera",json.dumps(camera),"--width",width,
         "--height",height,"--no-grid","--no-axes","--out",OUT/(output+".png")])


def check_bom():
    with (OUT/"BOM.csv").open(encoding="utf-8-sig", newline="") as stream:
        purchases = list(csv.DictReader(stream))
    with (OUT/"BOM-EFP-C6.csv").open(encoding="utf-8-sig", newline="") as stream:
        alternate = list(csv.DictReader(stream))
    for board in ("RPI8", "EFP", "EFP-C6"):
        items = [r for r in purchases+alternate if r["Assembly"]==board]
        assert sum(int(r["Qty"]) for r in items if r["Part or drawing"]=="M2.5 x 8")==6
        expected = {board.split("-")[0]+"-Panel.dxf"}
        if board != "RPI8":
            expected.add("EFP-Marking-only.dxf")
        assert {r["Part or drawing"] for r in items if r["Part or drawing"].endswith(".dxf")} == expected
        with (Path("KiCad")/board/"BOM.csv").open(encoding="utf-8-sig", newline="") as stream:
            for part in csv.DictReader(stream):
                matches = [(r["Description"], r["Qty"]) for r in items
                           if r["Reference"] == part["References"]]
                assert matches == [(part["Value"], part["Qty"])], part
    for row in purchases+alternate:
        assert row["Source URL"].startswith("https://"), row
        assert Decimal(row["Unit EUR net"])*int(row["Qty"]) == Decimal(row["Line EUR net"]), row
    total = sum(Decimal(row["Line EUR net"]) for row in purchases)
    print(len(purchases), "purchasing lines,", total, "EUR net including rack")
    print("C6 panel substitution",sum(Decimal(r["Line EUR net"]) for r in alternate),"EUR net")
    with (OUT/"U1-options.csv").open(encoding="utf-8-sig", newline="") as stream:
        options = {r["KiCad variant"]:r for r in csv.DictReader(stream)}
    for key,model in zip(("Pi3B","Pi3Bplus","Pi4B","Default"),("Pi3","Pi3","Pi4","Pi5")):
        row = options[key]
        assert row["Printed insert"]=="RPI8/Insert-"+model+".stl"
        assert row["EFP and Link"]==("Omit" if model=="Pi3" else "Optional")
        variants = [] if key=="Default" else ["--variant",key]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/"variant.csv"
            run([CLI,"sch","export","bom",*variants,"--fields","Reference,Value,MPN,Datasheet",
                 "-o",path,"KiCad/RPI8/RPI8.kicad_sch"])
            with path.open(encoding="utf-8-sig",newline="") as f:
                u1 = next(r for r in csv.reader(f) if r[0]=="RPI8.U1")
            assert u1[1]==u1[2]==row["RPI8.U1"] and u1[3].startswith("https://"),u1


def check_waveshare(work, step):
    """Optional independent fit check using the vendor drawing archive."""
    panel("EFP")
    bezel(flat=True)
    cmd("file.insert_step",path=str(Path(step).resolve()),name="Waveshare",link=False,
        matrix=[[1,0,0,EFP_X],[0,1,0,85.2],[0,0,1,THICK-1.45]])
    for side in (-1,1):
        box(f"Socket {side}",EFP_X+side*8.89-1.205,76.065,-13.6,2.41,22.86,11,BLACK)
    for i,(dx,dy) in enumerate(C6_MOUNTS):
        sleeve(f"Sleeve {i}",[EFP_X+dx,TOP-30+dy,-13.6],Z,3.2,2.2,8.5,NYLON)
    name = str(work/"Waveshare-check")
    make(name,work)
    check = inspect(name,"inspect.interference",skip_within="component")
    assert check["pairs_not_checked"]==check["count"]==0,check["interferences"][:4]
    print("Manufacturer STEP fits the insert, sockets and spacers.")


def c6_files(work):
    if "WAVESHARE_STEP" in os.environ:
        check_waveshare(work,os.environ["WAVESHARE_STEP"])
    volume = insert_file(work,"EFP-C6")
    knob(C6_SHIFT)
    make("Knob-C6",work,step=True)
    bodies = module_files(work,"EFP-C6")
    assert abs(bodies["Port insert"]["volume_mm3"]-volume)<.002
    assert all(0<=b["bbox"]["min"][0] and b["bbox"]["max"][0]<=BAY for b in bodies.values())
    glass = [b["bbox"] for b in bodies.values()
             if abs(b["bbox"]["max"][0]-33.945)<.01 and abs(b["bbox"]["max"][1]-101.375)<.01]
    assert len(glass)==1 and abs(glass[0]["max"][2]-THICK)<.01,glass
    print("C6 face",round(glass[0]["max"][2],3),"mm above seat")
    check = inspect("EFP-C6-Module","inspect.interference",skip_within="component")
    assert check["pairs_not_checked"]==check["count"]==0,check["interferences"][:4]
    for i,name in enumerate(("EFP-Module","EFP-C6-Module")):
        cmd("file.insert_step",path=str(OUT/(name+".step")),name=name,link=False,
            matrix=[[1,0,0,i*55],[0,1,0,0],[0,0,1,0]])
    run([SC,"run","-","--out",work/"Displays.step","--quiet"],json.dumps(cmds).encode())
    cmds.clear()
    snapshot(work/"Displays","Displays",52.75,64.2,0,181,1080,1250,.19,1.31)


def main():
    check_bom()
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        volume = insert_file(work,"EFP")
        plate = plate_files(work,"EFP")
        knob()
        make("Knob",work,step=True)
        bodies = module_files(work,"EFP")
        assert abs(bodies["Port insert"]["volume_mm3"]-volume)<.002
        assert abs(bodies["Faceplate"]["volume_mm3"]-plate["volume_mm3"])<.002
        glass = [b["bbox"] for b in bodies.values()
                 if abs(b["bbox"]["max"][0]-32.65)<.01 and abs(b["bbox"]["max"][1]-93.118)<.01]
        assert len(glass)==1 and abs(glass[0]["max"][2]-THICK)<.01,glass
        check = inspect("EFP-Module","inspect.interference",skip_within="component")
        assert check["pairs_not_checked"]==check["count"]==0,check["interferences"][:4]
        validate_dxf("EFP-Panel.dxf")
        validate_dxf("EFP-Marking-only.dxf")
        c6_files(work)


if __name__=="__main__":
    main()
