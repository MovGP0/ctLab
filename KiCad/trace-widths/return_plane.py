"""DC sheet resistance of the filled RPI and EFP ground zones."""
import re

import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import spsolve
import shapely

from budget import COPPER_MM, RHO


def contacts(board, source):
    """Approximate each pad by an inscribed equipotential disk. Join plated layers."""
    for block in source.split('\n\t(footprint ')[1:]:
        ref = re.search(r'\(property "Reference" "([^"]+)"', block)[1].split(".", 1)[1]
        for pad in re.findall(r'^\t\t\(pad .*?^\t\t\)', block, re.M | re.S):
            if '(net "/DGnd")' not in pad:
                continue
            pin = ref + "." + pad.split('"')[1]
            (net, xy), = board.pads[pin]
            assert net == "/DGnd"
            radius = min(map(float, re.search(r'\(size ([\d.]+ [\d.]+)\)', pad)[1].split())) / 2
            sides = (0, 1) if "thru_hole" in pad else (int('"B.Cu"' in pad),)
            yield pin, xy, radius, sides
    for i, via in enumerate(re.findall(r'^\t\(via\n.*?^\t\)', source, re.M | re.S)):
        if '(net "/DGnd")' in via:
            xy = tuple(map(float, re.search(r'\(at ([^)]*)\)', via)[1].split()))
            yield f"via{i}", xy, float(re.search(r'\(size ([\d.]+)\)', via)[1])/2, (0, 1)


def plane(layout, pitch, sink, currents):
    """Solve all load columns together. Positive current enters the plane at a pad."""
    board, source = layout.board, layout.source
    zones = []
    for zone in re.findall(r'^\t\(zone\n.*?^\t\)', source, re.M | re.S):
        if '(net "/DGnd")' not in zone:
            continue
        for fill in zone.split("(filled_polygon")[1:]:
            points = re.findall(r'\(xy ([-\d.]+) ([-\d.]+)\)', fill.split('\n\t\t\t)')[0])
            # KiCad joins internal holes to the outer ring with zero-width slits.
            poly = shapely.Polygon(np.asarray(points, float))
            clean = poly.buffer(0)
            assert abs(poly.area - clean.area) < 1e-5
            zones.append((int('"B.Cu"' in fill), clean))
    left, top, right, bottom = shapely.total_bounds([p for _, p in zones])
    x = np.arange(left + pitch/2, right, pitch)
    y = np.arange(top + pitch/2, bottom, pitch)
    grid = np.full((2, len(y), len(x)), -1, dtype=np.int32)
    for side, poly in zones:
        grid[side, shapely.contains_xy(poly, x[None, :], y[:, None])] = -2
    ports = {}
    for pin, (cx, cy), radius, sides in contacts(board, source):
        iy = np.flatnonzero(abs(y - cy) <= radius)
        ix = np.flatnonzero(abs(x - cx) <= radius)
        j, i = np.nonzero((x[ix][None, :] - cx)**2 + (y[iy][:, None] - cy)**2 <= radius**2)
        assert len(i) and pin not in ports
        ports[pin] = len(ports)
        for side in sides:
            grid[side, iy[j], ix[i]] = ports[pin]
    free = grid == -2
    count = len(ports) + int(free.sum())
    grid[free] = np.arange(len(ports), count)
    # A square of uniform copper has resistance rho/thickness on either axis.
    a, b = [], []
    for view in (grid, grid.transpose(0, 2, 1)):
        u, v = view[:, :, :-1], view[:, :, 1:]
        ok = (u >= 0) & (v >= 0) & (u != v)
        a.append(u[ok])
        b.append(v[ok])
    a, b = np.concatenate(a), np.concatenate(b)
    adj = sparse.coo_matrix((np.ones(len(a)), (a, b)), shape=(count, count)).tocsr()
    adj = adj + adj.T
    _, groups = connected_components(adj, directed=False)
    keep = groups == groups[ports[sink]]
    lap = sparse.csgraph.laplacian(adj).tocsr()
    rhs = np.zeros((count, len(currents)))
    for col, loads in enumerate(currents):
        for name, amps in loads.items():
            if not keep[ports[name]]:
                raise ValueError(f"{board.name}.{name} detached at {pitch} mm")
            rhs[ports[name], col] += amps
    keep[ports[sink]] = False
    volts = np.zeros_like(rhs)
    volts[keep] = spsolve(lap[keep][:, keep], rhs[keep] * (RHO / COPPER_MM)).reshape(-1, len(currents))
    heat = np.sum((volts[a] - volts[b])**2, axis=0) * (COPPER_MM / RHO)
    np.testing.assert_allclose(heat, (volts * rhs).sum(axis=0), rtol=1e-7, atol=1e-10)
    return [({pin: volts[ports[pin], i] for pin in loads}, heat[i]) for i, loads in enumerate(currents)]
