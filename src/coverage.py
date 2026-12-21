"""Which surveys lie behind the grid near A, B and C, from the excerpts in phase2/verification.

IBCSO assigns each 500 m cell to a single source, so a cell centre is neither a sounding nor
proof that other surveys are absent. The Polarstern positions are ten minutes apart. No excerpt
holds depths or beams: nothing here inspects the seabed.
"""
import csv
import json
import numpy as np
from .analysis import DATA, KM, P, SCALE, distance, grid, segment

FOLDER = "phase2/verification/"
RADIUS = 9.26  # km, five nautical miles
SWATH = 4.5    # km either side of the 1995 track; multibeam cells thin out from 4 km
# A, B and C are whole minutes, hence corners shared by four 15-second cells; these are their centres.
CORNER = np.array([[-1, -1], [1, -1], [-1, 1], [1, 1]])/480


def rows(name):
    with open(FOLDER+name, newline="") as f:
        return list(csv.DictReader(f))


def points(table):
    return np.array([[float(r["lon"]), float(r["lat"])] for r in table])


def gap(cells, point):
    """Smallest planar distance in km from a point to a set of cell centres."""
    return float(np.linalg.norm((cells-point)*SCALE, axis=1).min())


def multibeam_cells():
    """Centres of the GEBCO cells whose type identifier is multibeam."""
    y, x = np.nonzero(grid("tid") == 11)
    return np.column_stack((-62+(x+.5)/240, -56+(y+.5)/240))


def gebco_types(cells):
    """GEBCO type identifier (10 single beam, 11 multibeam, 41 interpolated) at each position."""
    x, y = np.floor((cells-[-62, -56])*240).astype(int).T
    return grid("tid")[y, x]


def offset_from_line(cells, paths):
    """Distance in km from each cell centre to the nearest segment, on the plane tangent at that cell."""
    scales = KM*np.column_stack((np.cos(np.radians(cells[:, 1])), np.ones(len(cells))))
    return np.array([min(segment((p-c)*s) for p in paths) for c, s in zip(cells, scales)])


def vertices_near(paths, point, radius=10.):
    """Number of vertices within radius km of a point, for every path that has any."""
    counts = [int((np.linalg.norm((p-point)*SCALE, axis=1) <= radius).sum()) for p in paths]
    return [n for n in counts if n]


def along_track(point, track, cells):
    """Number of cells within RADIUS of a point and the share of them within SWATH of a track."""
    near = cells[np.linalg.norm((cells-point)*SCALE, axis=1) <= RADIUS]
    return len(near), float((offset_from_line(near, [track]) <= SWATH).mean()) if len(near) else 0.


def on_axis(cells, start, end, width=1.):
    """Sorted km from start towards end of the cells lying within width km of that axis."""
    axis = (end-start)*SCALE/np.linalg.norm((end-start)*SCALE)
    offset = (cells-start)*SCALE
    return np.sort((offset @ axis)[np.abs(offset @ [axis[1], -axis[0]]) <= width])


def catalogue_lines():
    features = json.loads((DATA/"lines.json").read_text())["features"]
    return {f["attributes"]["SURVEY_ID"]: [np.array(p) for p in f["geometry"]["paths"] if len(p) > 1]
            for f in features}


def check():
    track, multibeam = points(rows("ps34_1995-03-17.csv")), multibeam_cells()
    table, lines = rows("ibcso_cells.csv"), catalogue_lines()
    sources = [(s["dataset"], s["rid"], s["type"], points([r for r in table if r["rid"] == s["rid"]]))
               for s in rows("ibcso_sources.csv")]
    for k in "ABC":
        count, share = along_track(P[k], track, multibeam)
        print("Coverage", k, "GEBCO types touching it; km to multibeam cell, Polarstern 1995 track",
              gebco_types(P[k]+CORNER).tolist(), round(gap(multibeam, P[k]), 2),
              round(segment((track-P[k])*SCALE).item(), 2))
        print("Coverage", k, "multibeam cells within 5 nm; share along that track", count, round(share, 3))
        print("Coverage", k, "IBCSO sources within 8 km",
              sorted((round(gap(c, P[k]), 2), name, rid) for name, rid, _, c in sources if gap(c, P[k]) <= 8))
    # Source 11442 is not in the public metadata table. Its 100,257 cells cover the whole Southern
    # Ocean, so it is a compilation; one of its lines is examined here. Ship and year are unknown.
    unknown = points(rows("ibcso_11442.csv"))
    along = on_axis(unknown, P["B"], P["A"], 3)
    print("Coverage IBCSO source 11442: km to A, B; cells within 3 km of axis B to A, first and last km",
          *[round(gap(unknown, P[k]), 2) for k in "AB"], len(along), round(along[0], 2), round(along[-1], 2))
    # As filed by NCEI, RA188-16 does not follow its IBCSO cells: its axes are exchanged (src/trackline.py).
    brazil, line = points(rows("ibcso_ra188-16.csv")), lines["RA188-16"]
    offset = offset_from_line(brazil, line)
    print("Coverage NCEI line RA188-16: vertices within 10 km by path, A, B, C",
          *[vertices_near(line, P[k]) for k in "ABC"])
    print("Coverage IBCSO cells named ra188-16: n; km to A, B, C; km to that line, min and p50", len(brazil),
          *[round(min(float(distance(c, P[k])) for c in brazil), 1) for k in "ABC"],
          *np.percentile(offset, [0, 50]).round(1))
    # Only single-beam lines: the cells of a swath are expected to lie away from its track.
    for name, _, kind, c in sources:
        if kind == "Singlebeam" and name in lines:
            print("Coverage IBCSO cells to simplified NCEI line, km p50, max", name,
                  *np.percentile(offset_from_line(c, lines[name]), [50, 100]).round(2))
