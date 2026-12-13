"""Read existing copper and report advisory width checks. Never writes KiCad files."""
import csv
from collections import Counter, defaultdict
from heapq import heappop, heappush
import math
import re

from budget import Board, COPPER_MM, DROP_V, HERE, KICAD, RHO, short, thermal_mm, write


def point(coords):
    return tuple(round(float(c), 6) for c in coords)


def geometry(source, board):
    """Graphs per net. Switch layers only at plated through pads and vias."""
    graphs = defaultdict(lambda: defaultdict(list))
    planes = set()
    for block in source.split('\n\t(footprint ')[1:]:
        ref = re.search(r'\(property "Reference" "([^"]+)"', block)[1].split(".", 1)[1]
        for pad in re.findall(r'^\t\t\(pad "([^"]+)" thru_hole ', block, re.M):
            for net, xy in board.pads.get(ref + "." + pad, []):
                p = point(xy)
                graphs[net][p, "F.Cu"].append(((p, "B.Cu"), 0, math.inf))
                graphs[net][p, "B.Cu"].append(((p, "F.Cu"), 0, math.inf))
    for kind, body in re.findall(r'^\t\((segment|via|zone|arc)\n(.*?)^\t\)', source, re.M | re.S):
        match = re.search(r'\(net "([^"]+)"\)', body)
        if not match:
            continue
        net = match[1]
        if kind in {"zone", "via", "arc"}:
            planes.add(net)
            continue
        layer = re.search(r'\(layer "([^"]+)"', body)[1]
        width = float(re.search(r'\(width ([\d.]+)\)', body)[1])
        a, b = [point(x.split()) for x in re.findall(r'\((?:start|end) ([^)]+)\)', body)]
        length = math.dist(a, b)
        graphs[net][a, layer].append(((b, layer), length, width))
        graphs[net][b, layer].append(((a, layer), length, width))
    return graphs, planes


def path_metrics(graph, start, end):
    """Shortest explicit segment path, ignoring pad and contact resistance."""
    queue = [(0, (start, layer), math.inf, 0) for layer in ("F.Cu", "B.Cu") if (start, layer) in graph]
    visited = set()
    while queue:
        length, node, width, squares = heappop(queue)
        if node in visited:
            continue
        visited.add(node)
        if node[0] == end and length:
            return length, width, squares * RHO / COPPER_MM
        for to, distance, w in graph[node]:
            if to not in visited:
                heappush(queue, (length + distance, to, min(w, width), squares + distance/w))
    return None


def report(board, source, cases):
    graphs, planes = geometry(source, board)
    for net, fixture, a, b, rms, peak, screen in cases:
        row = [board.name, net, fixture, a, b, screen]
        if net in planes:
            yield row + [""] * 4 + ["review zone, via or arc"]
            continue
        if not any(edge[1] for edges in graphs[net].values() for edge in edges):
            yield row + [""] * 4 + ["no tracks"]
            continue
        start, end = board.pads[a], board.pads[b]
        if len(start) != 1 or len(end) != 1:
            yield row + [""] * 4 + ["review duplicate pads"]
            continue
        assert start[0][0] == end[0][0] == net, row
        result = path_metrics(graphs[net], point(start[0][1]), point(end[0][1]))
        if result is None:
            yield row + [""] * 4 + ["no complete segment path"]
            continue
        length, minimum, resistance = result
        warnings = []
        if minimum < screen:
            warnings.append("below estimated width")
        if minimum < thermal_mm(rms):
            warnings.append("thermal")
        if resistance * peak > DROP_V:
            warnings.append("drop")
        yield row + [length, minimum, resistance * peak * 1000, resistance * rms**2 * 1000,
                     " + ".join(warnings) or "within screen"]


def rows():
    cases = defaultdict(list)
    with (HERE / "branches.csv").open(encoding="utf-8") as file:
        for r in csv.DictReader(file):
            cases[r["board"]].append((r["net"], r["fixture"], r["from_pin"], r["to_pin"],
                                      float(r["rms_A"]), float(r["peak_A"]), float(r["screen_mm"])))
    with (HERE / "nets.csv").open(encoding="utf-8") as file:
        for r in csv.DictReader(file):
            if r["probe100mA_mm"] and not r["net"].startswith("unconnected-"):
                cases[r["board"]].append((r["net"], "probe100mA", short(r["span_from"]),
                                          short(r["span_to"]), .1, .1, float(r["probe100mA_mm"])))
    for path in sorted(KICAD.glob("*/*.kicad_pcb")):
        source = path.read_text(encoding="utf-8")
        if "\n\t(segment\n" in source:
            yield from report(Board(path), source, cases[path.stem])


if __name__ == "__main__":
    results = list(rows())
    write(HERE, "routed.csv", "board net fixture from_pin to_pin screen_mm path_mm min_mm peak_mV loss_mW result", results)
    print(Counter(r[-1] for r in results))
