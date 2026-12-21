"""Soundings of RA188-16 and D172_878, delivered by NCEI on 16 December 2026.

The RA188-16 file has latitude and longitude exchanged. Read as filed, the ship passes between A, B
and C with depths of 100 to 1200 m; with the axes restored it is off Tierra del Fuego and the South
Shetland Islands. The catalogue line inherits the error. The excerpts are described in
phase2/verification/README.md; row numbers refer to the delivered file.
"""
import numpy as np
from .analysis import P, distance
from .coverage import points, rows


def positions(name, swapped):
    """(lon, lat) of each row of a RA188-16 excerpt, as filed or with the axes restored."""
    filed = np.array([[float(r["lon_file"]), float(r["lat_file"])] for r in rows(name)])
    return filed[:, ::-1] if swapped else filed


def grid_match(swapped):
    """Distance in km from each cell that IBCSO attributes to the cruise to the nearest position."""
    track = positions("ra188-16_track.csv", swapped).T
    return np.array([distance(cell, track).min() for cell in points(rows("ibcso_ra188-16.csv"))])


def depth_mismatch(swapped):
    """Absolute difference in metres between 90 soundings spread over the cruise and GMRT there."""
    column = "gmrt_swapped_m" if swapped else "gmrt_as_filed_m"
    return np.array([abs(float(r["depth_m"])-float(r[column])) for r in rows("ra188-16_gmrt.csv")])


def closest(point, swapped):
    """Least distance in km from a point to the cruise. The excerpt keeps the nearest row of the whole file."""
    return float(distance(point, positions("ra188-16_track.csv", swapped).T).min())


def discovery(point):
    """Distance in km to the nearest D172_878 sounding, and its depth in metres."""
    table = rows("d172_1988-02-26.csv")
    away = distance(point, points(table).T)
    return float(away.min()), float(table[int(away.argmin())]["depth_m"])


def check():
    for name, swapped in [("as filed", False), ("axes restored", True)]:
        print("Trackline RA188-16", name, "km to its IBCSO cells p50, max; m from GMRT p50; km to A, B, C",
              *np.percentile(grid_match(swapped), [50, 100]).round(2), np.median(depth_mismatch(swapped)).round(0),
              *[round(closest(P[k], swapped), 2) for k in "ABC"])
    for k in "ABC":
        print("Trackline D172_878", k, "km to nearest sounding, its depth m", *np.round(discovery(P[k]), 2))
