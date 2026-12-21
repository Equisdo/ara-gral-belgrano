"""Regional evidence audit. Geographic arrays use (longitude, latitude)."""
import csv
import gzip
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

DATA = Path("data")
P = {k: np.array([-61 - x / 60, -55 - y / 60]) for k, x, y in [
    ("A", 32, 24), ("B", 25, 27), ("J", 0, 30), ("R", 30, 24),
    ("S", 42, 17), ("F", 24, 27), ("O", 12, 30), ("C", 40, 30)]}
CAPE = [-63.81014, -54.72085]
KM = 6371.0088 * np.pi / 180
SCALE = KM * np.array([np.cos(np.radians(55.425)), 1])
MID = (P["A"] + P["B"]) / 2
N = 200_000
MISPLACED = {"RA188-16"}  # filed by NCEI with latitude and longitude exchanged; see src/trackline.py
CURRENT = Path("phase2/recovered/oceano/corriente_soda3_mayo1982.csv")
CELL = 2.5  # km
LEVELS = (.5, .8, .95)
CASES = [(.5, 2), (.5, 5), (.5, 10), (1, 5), (0, 5)]  # weight of A, navigation sigma in km; the second is drawn


def distance(a, b):
    x, y = np.radians(a)
    u, v = np.radians(b)
    h = np.sin((v-y)/2)**2 + np.cos(y)*np.cos(v)*np.sin((u-x)/2)**2
    return 12742.0176 * np.arcsin(np.sqrt(h))


def bearing(a, b):
    x, y = np.radians(a)
    u, v = np.radians(b)
    return np.degrees(np.arctan2(np.sin(u-x)*np.cos(v),
                      np.cos(y)*np.sin(v)-np.sin(y)*np.cos(v)*np.cos(u-x))) % 360


def segment(path):
    """Minimum km from origin to projected polyline, including endpoints."""
    start = path[:-1]
    vec = np.diff(path, axis=0)
    t = -(start * vec).sum(1) / np.maximum((vec * vec).sum(1), 1e-20)
    return np.linalg.norm(start + t.clip(0, 1)[:, None] * vec, axis=1).min()


def grid(name):
    lines = (DATA / (name + ".txt")).read_text().splitlines()
    rows = [line.split(",") for line in lines if line.startswith("[")]
    assert [r[0] for r in rows] == [f"[{i}]" for i in range(240)]
    for dim, start, n in [("lon", -62, 288), ("lat", -56, 240)]:
        i = lines.index(f"{name}.{dim}[{n}]")
        np.testing.assert_allclose(np.fromstring(lines[i+1], sep=","),
                                   start+(np.arange(n)+.5)/240, atol=1e-9, rtol=0)
    return np.array([r[1:] for r in rows], dtype=int)


def tile(key):
    return np.asarray(Image.open(DATA / (key+".jp2"))).astype(float)-32768


def survey():
    z, tid = grid("elevation"), grid("tid")
    y, x = np.mgrid[:240, :288]
    lon, lat = -62+(x+.5)/240, -56+(y+.5)/240
    im = Image.open(DATA / "topo-mask.tif")
    fine = np.asarray(im)
    dx, dy, _ = im.tag_v2[33550]
    west, north = im.tag_v2[33922][3:5]
    fy, fx = np.ogrid[:im.height, :im.width]
    valid = np.isfinite(fine)
    filled = np.asarray(Image.open(DATA / "topo.tif"))
    assert filled.shape == fine.shape and not np.any(valid & ~np.isfinite(filled))
    domain = np.isfinite(filled)
    print("GMRT fraction, pitch m", valid[domain].mean(), SCALE*[dx, dy]*1000)
    print("TID counts", np.unique(tid, return_counts=True))
    for k, scale in [("gebco", 1), ("relief", .5)]:
        other = tile(k)[1200:1440, 1920:2208][::-1]*scale
        print(k, "absolute delta m p50,p95", np.percentile(abs(other-z), [50, 95]))
    gravity = tile("faa")[1500:1560, 1680:1752]*.025+300
    print("FAA mGal", gravity.min(), gravity.max())
    for key in ("an", "dd"):
        with gzip.open(DATA / (key+".gz"), "rt") as f:
            print("WOA", key, [r[:3] for r in csv.reader(f) if r[:2] == ["-55.500", "-61.500"]])
    tracks = json.loads((DATA/"tracks.json").read_text())
    assert not tracks.get("exceededTransferLimit")
    for key, point in P.items():
        print(key, "J nm, cape nm/deg, oil km/deg", np.round([
            distance(point, P["J"])/1.852, distance(point, CAPE)/1.852,
            bearing(point, CAPE), distance(point, P["O"]), bearing(point, P["O"])], 2))
        radius = np.hypot((lon-point[0])*SCALE[0], (lat-point[1])*KM)
        d2 = ((west+(fx+.5)*dx-point[0])*SCALE[0])**2 + ((north-(fy+.5)*dy-point[1])*KM)**2
        print("nearest masked grid km", np.sqrt(np.min(d2, where=valid, initial=np.inf)).round(2))
        for r in [5, 9.26]:
            inside = radius <= r
            print(r, "km: n, depth p05/50/95, TID 10/11/41 %, GMRT %",
                  inside.sum(), np.percentile(-z[inside], [5,50,95]),
                  np.round([(tid[inside]==v).mean()*100 for v in [10,11,41]], 2),
                  round(100*valid[(d2<=r*r) & domain].mean(), 2))
        if key in ("A", "B", "C"):
            for feature in tracks["features"]:
                paths = feature["geometry"]["paths"]
                print(feature["attributes"]["SURVEY_ID"],
                      round(min(segment((np.array(p)-point)*SCALE) for p in paths if len(p)>1), 2))
            lines = json.loads((DATA/"lines.json").read_text())
            assert len(lines["features"]) == 22 and not lines.get("exceededTransferLimit")
            near = []
            for f in lines["features"]:
                a = f["attributes"]
                if a["SURVEY_ID"] in MISPLACED:
                    continue
                d = min(segment((np.array(p)-point)*SCALE)
                        for p in f["geometry"]["paths"] if len(p)>1)
                near.append((float(round(d,2)), a["SURVEY_ID"], a["START_YR"]))
            print("nearest tracklines", sorted(near)[:5])
            # Catalogue lines are simplified: a long segment may pass closer than any vertex.
            print("nearest vertex of each, km", [
                (name, min(np.linalg.norm((np.array(p)-point)*SCALE, axis=1).min()
                           for f in lines["features"] if f["attributes"]["SURVEY_ID"] == name
                           for p in f["geometry"]["paths"]).round(2).item())
                for _, name, _ in sorted(near)[:5]])
    return z, tid, valid


def union_area(keys, radius=9.26, step=.02):
    """Area in km2 covered by equal discs on the local plane; not a probability region."""
    centres = np.array([(P[k]-MID)*SCALE for k in keys])
    x, y = (np.arange(a-radius, b+radius, step)+step/2
            for a, b in zip(centres.min(0), centres.max(0)))
    covered = np.zeros((y.size, x.size), dtype=bool)
    for u, v in centres:
        covered |= (x-u)**2 + (y[:, None]-v)**2 <= radius**2
    return covered.sum()*step**2


def drift(minutes, knots, heading):
    """Surface displacement, km east and north, towards a heading in degrees."""
    angle = np.radians(heading)
    return np.stack([np.sin(angle), np.cos(angle)], -1) * np.asarray(
        1.852*np.asarray(minutes)/60*knots)[..., None]


def descent(speed, depth=4200):
    """Advection, km east and north, of a body sinking at constant speed (m/s) through the modelled current."""
    z, *current = np.genfromtxt(CURRENT, delimiter=",", names=True, usecols=("depth_m", "u_mean", "v_mean"),
                                unpack=True)
    wet = current[0] > -1e10  # the reanalysis marks cells below the sea floor with -1e20
    fine = np.arange(.5, depth)
    integral = np.array([np.interp(fine, z[wet], c[wet]).sum() for c in current])
    return integral / np.asarray(speed, dtype=float)[..., None] / 1000


def simulate(n, weight, sigma, seed=19820502, minutes=(0, 65), knots=(.5, 1.6), heading=(99, 140),
             sink=(3, 15), glide=.1):
    """Sensitivity experiment, not a fitted posterior. Every (low, high) pair is sampled uniformly."""
    rng = np.random.default_rng(seed)
    origin = np.where((rng.random(n)<weight)[:, None], P["A"], P["B"])
    rounding = rng.uniform(-.5, .5, (n, 2))/60
    offset = rng.normal(0, sigma, (n, 2))
    offset += drift(*(rng.uniform(*pair, n) for pair in (minutes, knots, heading)))
    offset += descent(rng.uniform(*sink, n))
    offset += (4.2*glide*np.sqrt(rng.random(n)))[:, None]*drift(60, 1/1.852, rng.uniform(0, 360, n))
    return origin + rounding + offset/SCALE


def density(points, limit=60):
    """Share of the samples per square cell, rows north to south, around the documentary midpoint."""
    bins = np.arange(-limit, limit+CELL/2, CELL)
    return np.histogram2d(*((points-MID)*SCALE).T, bins=bins)[0].T[::-1]/len(points)


def priority(mass, levels=LEVELS):
    """Tier of each cell: 1 for the fewest cells holding the first share, and so on; 0 outside them all."""
    order = np.argsort(-mass, axis=None, kind="stable")
    before = np.cumsum(mass.flat[order]) - mass.flat[order]
    tiers = np.zeros(mass.size, dtype=int)
    for tier, level in reversed(list(enumerate(levels, 1))):
        tiers[order[before < level-1e-9]] = tier
    return tiers.reshape(mass.shape)


def tier_areas(mass):
    """Cumulative km2 of the tiers."""
    tiers = priority(mass)
    return [float(((tiers > 0) & (tiers <= t)).sum()*CELL**2) for t in range(1, len(LEVELS)+1)]


def scenarios():
    print("AB km", distance(P["A"], P["B"]))
    print("AC, BC km; bearing A to C deg", distance(P["A"], P["C"]), distance(P["B"], P["C"]),
          bearing(P["A"], P["C"]))
    print("union of 5 nm discs km2: AB, ABC", *[union_area(k).round(1) for k in ("AB", "ABC")])
    for speed in (3, 5, 15):
        east, north = descent(speed)
        print("descent m/s, km, deg", speed, np.hypot(east, north).round(2),
              np.degrees(np.arctan2(east, north)).round(1))
    with open("simulations/sensitivity.csv", "w") as f:
        f.write("weight_A,sigma_km,shift_km,shift_deg,major_km,minor_km,major_axis_deg,"
                "area50_km2,area80_km2,area95_km2,outside_union_5nm\n")
        for weight, sigma in CASES:
            points = simulate(N, weight, sigma)
            source = weight*P["A"] + (1-weight)*P["B"]
            east, north = ((points-source)*SCALE).mean(0)
            spread, axes = np.linalg.eigh(np.cov(((points-MID)*SCALE).T))
            nearest = np.minimum.reduce([np.linalg.norm((points-P[k])*SCALE, axis=1) for k in "AB"])
            row = [weight, sigma, np.hypot(east, north), np.degrees(np.arctan2(east, north)) % 360,
                   *np.sqrt(spread[::-1]), np.degrees(np.arctan2(*axes[:, 1])) % 180,
                   *tier_areas(density(points)), (nearest>9.26).mean()]
            f.write(",".join(f"{v:.6f}" for v in row)+"\n")
    mass = density(simulate(N, *CASES[1]), 30)
    np.savetxt("simulations/mass.csv", mass, delimiter=",", fmt="%.8f")
    print("mass retained", mass.sum())
    return mass


if __name__ == "__main__":
    survey()
    scenarios()
