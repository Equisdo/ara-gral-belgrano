"""Local report graphics; grid origin is the documentary midpoint, not a fix."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from . import coverage, polarstern, rop, trackline
from .analysis import (CASES, CELL, DATA, LEVELS, MID, N, P, SCALE, density, grid, priority, simulate,
                       tier_areas)

WHITE, NAVY = "#eff6fb", "#0b1c30"


def whole(value):
    """Round half up, as the tables of the report do; format() would turn 162.5 into 162."""
    return int(value + .5)


def canvas(size, title, sub):
    page = Image.new("RGB", size, NAVY)
    draw = ImageDraw.Draw(page)
    def label(x, y, text, n=19, color=WHITE):
        draw.text((x, y), text, font=ImageFont.truetype("DejaVuSans.ttf", n), fill=color)
    label(40, 22, title, 32)
    label(40, 70, sub, 20, "#9dd6dd")
    return page, draw, label


def mark(draw, name, u, v, lift=21):
    """Same symbol for every documentary position; the outline keeps it legible on light cells."""
    draw.ellipse((u-5,v-5,u+5,v+5), fill="white", outline=NAVY)
    draw.text((u+7, v-lift), name, font=ImageFont.truetype("DejaVuSans.ttf", 18), fill=WHITE,
              stroke_width=2, stroke_fill=NAVY)


def charts():
    page, draw, label = canvas((1460, 915), "01   /   Fondo regional y procedencia de las celdas",
                               "55–56° S   ·   62–60,8° O   /   Norte arriba   /   A, B y C son referencias históricas, no hallazgos")
    z, tid = grid("elevation"), grid("tid")
    color = np.array([[13,40,92], [25,146,165], [248,213,136]])
    def shade(values):
        return np.stack([np.interp(values, [-4300,-4100,-3700], c) for c in color.T], -1)
    mask = np.isfinite(np.asarray(Image.open(DATA/"topo-mask.tif")))
    panels = [shade(z)[::-1], color[np.select([tid==10, tid==11], [2,1], 0)][::-1],
              np.where(mask[:, :, None], color[1], color[0])]
    for j, panel in enumerate(panels):
        left = 40+480*j
        label(left, 124, ["GEBCO 2026  /  profundidad", "GEBCO 2026  /  TID", "GMRT  /  sin relleno"][j], 22)
        page.paste(Image.fromarray(panel.astype("uint8")).resize((420,615), Image.Resampling.NEAREST), (left,170))
        for k in "ABC":
            x, y = P[k]
            mark(draw, k, left+(x+62)*350, 170+(-55-y)*615)
        draw.line((left+20,760,left+131,760), fill=WHITE, width=3)
        label(left+20,730,"20 km")
        for i, name in enumerate([["≥4300 m", "4100 m", "≤3700 m"], ["Interpolada", "Multihaz", "Monohaz"],
                                  ["Sin dato fino", "Dato GMRT"]][j]):
            x = left+i*144
            draw.rectangle((x,817,x+18,835),fill=tuple(color[i]),outline=WHITE)
            label(x+23,814,name,16)
    label(40,850,"Escala aproximada a 55,425° S. Los colores indican cota o fuente, no probabilidad de detección.",18)
    label(40,878,"C procede de una cita de tercer orden: libro de 1984, nota del UKHO de 1987, dataset de 2026. No tiene el mismo respaldo que A.",18)
    page.save("maps/coverage.png")


def probability():
    mass = np.loadtxt("simulations/mass.csv", delimiter=",")
    tiers, areas = priority(mass), tier_areas(mass)
    page, draw, label = canvas((1150, 890), "02   /   Frecuencia simulada según los supuestos",
                               "Escenario ilustrativo   ·   No es una localización ni una región de confianza observacional")
    side = 28
    scale = side/CELL
    left, top, limit = 88, 140, len(mass)*CELL/2
    fills = ["#123050", "#f8c068", "#b58a4c", "#4f6670"]
    for (i, j), tier in np.ndenumerate(tiers):
        x, y = left+side*j, top+side*i
        draw.rectangle((x,y,x+side-2,y+side-2),fill=fills[tier])
    for k in "ABC":
        east, north = (P[k]-MID)*SCALE
        mark(draw, k, left+scale*(limit+east), top+scale*(limit-north), 9)
    for km in range(-30, 31, 10):
        label(36,top-11+scale*(limit-km),str(km),17)
        label(left-14+scale*(limit+km),824,str(km),17)
    for i, s in enumerate(["Norte ↑   /   Este →", "Distancias en km", "Origen: punto medio A–B"]):
        label(800,140+36*i,s)
    label(800,270,"Frecuencia acumulada, km²",19,"#ffcc78")
    for i, (level, area) in enumerate(zip(LEVELS, areas)):
        draw.rectangle((800,308+36*i,822,330+36*i),fill=fills[i+1])
        label(834,307+36*i,f"{100*level:.0f} %:  {whole(area)} km²")
    for i, s in enumerate(["200.000 realizaciones", "A y B con igual peso", "σ de navegación: 5 km", "Deriva: 0–65 min, 0,5–1,6 kn",
                           "hacia 99°–140°", "Caída: 3–15 m/s, corriente", "media de mayo de 1982", "",
                           "Parámetros supuestos: no", "localizan el casco ni", "ordenan una búsqueda.", "",
                           "C: cita de tercer orden,", "fuera de la simulación."]):
        label(800,440+29*i,s,19,WHITE if i < 8 else "#ffcc78")
    page.save("maps/scenario.png")


def checks():
    z = grid("elevation").astype(float)
    residual = z[1:-1,1:-1] - (z[:-2,1:-1]+z[2:,1:-1]+z[1:-1,:-2]+z[1:-1,2:])/4
    # Synthetic box averaging; not the GEBCO reconstruction operator.
    area = np.prod(SCALE/240)*1e6
    gain = 186*18/area
    print("cell m2; box gain", area, gain)
    for contrast in (5, 10, 20):
        threshold = np.percentile(residual, 99)
        print("contrast, threshold, fraction passing, injected", contrast, threshold,
              (residual>threshold).mean(), (residual+contrast*gain>threshold).mean())
    for seed in (1,2,3,4):
        print("seed, tier areas km2", seed, tier_areas(density(simulate(N, *CASES[1], seed=seed))))
    for name, still in [("drift", dict(minutes=(0, 0))), ("descent", dict(sink=(1e9, 1e9), glide=0))]:
        print("without", name, "tier areas km2", tier_areas(density(simulate(N, *CASES[1], **still))))


if __name__ == "__main__":
    charts()
    probability()
    checks()
    rop.check()
    coverage.check()
    polarstern.check()
    trackline.check()
