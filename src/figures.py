"""Local report graphics; grid origin is the documentary midpoint, not a fix."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from . import coverage, polarstern, rop
from .analysis import MID, P, SCALE, grid, DATA, simulate, N

WHITE, NAVY = "#eff6fb", "#0b1c30"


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
    page, draw, label = canvas((1150, 890), "02   /   Frecuencia simulada por celda de 5 × 5 km",
                               "Escenario ilustrativo   ·   No es una localización ni una región de confianza observacional")
    for (i, j), value in np.ndenumerate(mass):
        x, y = 88+48*j, 140+48*i
        t = np.sqrt(value/mass.max())
        c = tuple((np.array([18,48,80])+t*np.array([224,152,24])).astype(int))
        draw.rectangle((x,y,x+46,y+46),fill=c)
        if value >= .001:
            label(x+4,y+1,f"{100*value:.1f}",14,NAVY if t>.55 else WHITE)
    for k in "ABC":
        east, north = (P[k]-MID)*SCALE
        mark(draw, k, 88+9.6*(35+east), 140+9.6*(35-north), 9)
    for i in range(0, 15, 2):
        label(36,129+i*48,str(35-5*i),17)
        label(74+i*48,824,str(5*i-35),17)
    for i, s in enumerate(["Norte ↑   /   Este →", "Distancias en km", "Origen: punto medio A–B", "", "Valores en % por celda",
            "Sin cifra: menos de 0,1 %", "", "200.000 realizaciones", "A y B con igual peso", "σ de navegación: 5 km",
            "Superficie: hasta 1,6 kn", "Descenso: hasta 0,42 km", "", "Parámetros hipotéticos,", "no observaciones.",
            "", "C: cita de tercer orden,", "fuera de la simulación."]):
        label(800,150+39*i,s,21,WHITE if i not in (4,13,14,16,17) else "#ffcc78")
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
        x = simulate(N,.5,5,1.6,.1,seed)
        print("seed, r95 km",seed,np.percentile(np.linalg.norm((x-MID)*SCALE,axis=1),95))


if __name__ == "__main__":
    charts()
    probability()
    checks()
    rop.check()
    coverage.check()
    polarstern.check()
