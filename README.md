# Operación Belgrano

Estudio documental sobre la incertidumbre de las posiciones publicadas del crucero ARA *General Belgrano*,
hundido el 2 de mayo de 1982. Este repositorio contiene el informe, el código, las pruebas y las referencias.

**[Leer el informe](reports/informe.md)** · [Fuentes](sources/archivo.md) · [Fe de erratas](phase2/erratas.md) · [Mapas](maps/) · [Resultados numéricos](reports/audit.txt)

**No localiza el naufragio.** El casco no está identificado en ninguna de las fuentes consultadas. El sitio es un
lugar de memoria: la [Ley 25.546](https://www.argentina.gob.ar/normativa/nacional/ley-25546-71524/texto) lo declaró
tumba de guerra de «los trescientos veintitrés (323) tripulantes que allí reposan». El
[registro del UKHO](phase2/recovered/ukho/record_56749.tsv) dice 321 muertos.

Los mapas muestran posiciones ya publicadas y un ensayo con parámetros hipotéticos: no son cartas de navegación ni
objetivos de búsqueda. Cualquier trabajo de campo corresponde a las autoridades argentinas competentes.

## Qué hace

| Módulo | Contenido |
|---|---|
| `src/analysis.py` | Distancias entre posiciones publicadas, tipos de dato de GEBCO y simulación de sensibilidad con parámetros hipotéticos |
| `src/rop.py` | Coherencia interna del parte público del HMS *Conqueror* |
| `src/coverage.py` | Campañas y tipos de dato cercanos a cada posición; no contiene sondeos |
| `src/trackline.py` | Sondas de RA188-16 y D172_878 entregadas por NCEI; muestra que el archivo de RA188-16 tiene latitud y longitud intercambiadas |
| `src/polarstern.py` | Lectura del sondeo crudo del Polarstern del 17/3/1995 y alcance de su franja |
| `src/figures.py` | Figuras y controles |

## Cómo reproducirlo

Python 3.12, NumPy 2.5.1 y Pillow 10.2.0 con JPEG2000 (versiones probadas, no mínimas), `curl` y `sha256sum`.

```sh
./fetch.sh
python3 -B -m unittest discover -s tests
python3 -B -m src.analysis >reports/audit.txt
python3 -B -m src.figures >reports/diagnostics.txt
```

`fetch.sh` descarga unos 75 MB desde los proveedores originales. Los catálogos son dinámicos: si un hash no coincide,
el proveedor cambió el archivo y los resultados pueden variar.

## Posiciones de referencia

Todas proceden de publicaciones oficiales o citadas, y ninguna está verificada sobre el fondo.

- **A**: compilación de la [Armada Argentina](https://www.argentina.gob.ar/sites/default/files/ar-ara-coac-7b5.pdf), [registro de mensajes COOP 37](https://www.argentina.gob.ar/sites/default/files/ar_iaadehn_coophmlv_37.pdf) (p. 101) y registro 56749 del UKHO.
- **B**: [respuesta parlamentaria británica del 6/12/1982](https://hansard.parliament.uk/commons/1982-12-06/debates/f7ad2e84-b93f-4931-b084-f801dde18b70/GeneralBelgrano).
- **C**: cita de Gavshon y Rice (1984) recogida en el registro del UKHO. El libro no se consultó.
- **Parte del Conqueror**: copias públicas de la Fundación Margaret Thatcher, [folio 66](https://archive.margaretthatcher.org/doc18/820502%20HMS%20Conqueror%20ROP%20f66.pdf) y [parte completo](https://archive.margaretthatcher.org/doc18/820406-820616%20HMS%20Conqueror%20ROP.pdf).

## Datos de terceros

Los datos conservan las condiciones de sus autores y no se redistribuyen, salvo extractos pequeños:

- `phase2/recovered/ukho/`: contiene información del sector público del UK Hydrographic Office, bajo
  [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
- `phase2/recovered/coac_coop/`: transcripciones parciales de documentos de la Armada Argentina publicados por el
  programa Archivos Abiertos del Ministerio de Defensa. Cada archivo indica las unidades leídas.
- `phase2/recovered/archives/`: extractos y paráfrasis de documentos de las Naciones Unidas, del Parlamento británico, del
  Departamento de Estado de Estados Unidos y de una publicación de GCHQ, con sus enlaces.
- `phase2/recovered/oceano/`: perfil de corriente de mayo de 1982 extraído de
  [SODA 3.15.2](http://dsrs.atmos.umd.edu/DATA/soda3.15.2/REGRIDED/ocean/soda3.15.2_mn_ocean_reg_1982.nc)
  (University of Maryland), media de dos celdas vecinas en m/s; los valores de −1e20 son relleno bajo el fondo.
- `phase2/verification/`: origen, hash y licencia en su [README](phase2/verification/README.md).

Esos últimos y los mapas usan datos de NOAA/NCEI, GEBCO 2026, GMRT, Alfred Wegener Institute ([PANGAEA 763235](https://doi.org/10.1594/PANGAEA.763235), CC BY 3.0) e
[IBCSO](https://ibcso.org/) (CC BY). `fetch.sh` usa además GEBCO, GMRT, el servidor de datos de GMT y World Ocean Atlas.
