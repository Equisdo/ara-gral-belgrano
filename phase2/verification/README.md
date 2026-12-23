# verification/ — extractos del cotejo de la Fase II

La Fase II es la búsqueda documental del 14/12/2026 que amplió la primera versión del informe; véase la
[fe de erratas](../erratas.md).

Capturado el 2026-12-14. Son recortes pequeños de descargas públicas, hechos para poder repetir sin
red los controles de `src/coverage.py`. Los extractos de RA188-16 y D172, agregados el 21/12/2026, traen profundidades; los demás, no. Ninguno contiene haces ni ecogramas.
Los originales no se versionan; se identifican por URL y SHA-256.

| Archivo | Qué contiene |
|---|---|
| `wod_xbt_1982.csv` | Los 3 lances XBT de 1982 en la caja chica y los 106 de mayo de 1982 en la caja grande, con distancia a la más cercana de A, B y C |
| `multibeam_ncei.csv` | Las 20 campañas multihaz del catálogo de NCEI en 55–57° S, 58–64° O; distancia a los segmentos (`line_km`) y a los vértices (`vertex_km`) |
| `ps34_1995-03-17.csv` | Navegación del Polarstern cada 10 minutos, 17 de marzo de 1995 (campaña ANT-XII/3, PS34) |
| `ibcso_cells.csv` | Centros de las celdas de 500 m con fuente asignada a menos de 12 km de A, B o C |
| `ibcso_11442.csv` | Celdas de la fuente 11442 a menos de 170 km de B |
| `ibcso_ra188-16.csv` | Todas las celdas que IBCSO atribuye a `ra188-16.xyz` (identificador 10739) |
| `ibcso_sources.csv` | Nombre, organismo, año y tipo de cada fuente según la tabla pública de la versión 2 |
| `ibcso_2026_sources.csv` | Fuentes de la grilla de 2026 a menos de 12 km de A, B o C, con su ficha en la cobertura de ese año y la distancia a la celda más próxima |
| `ra188-16_track.csv` | Filas del archivo de NCEI más próximas a cada celda de IBCSO y a A, B y C, en las dos lecturas de los ejes. Coordenadas tal como vienen en el archivo |
| `ra188-16_gmrt.csv` | 90 sondas repartidas por toda la campaña y la profundidad de GMRT en cada lectura (PointServer, 21/12/2026) |
| `d172_1988-02-26.csv` | Sondas de D172_878 a menos de 30 km de A, B o C |

## Originales

| Origen | SHA-256 | Licencia |
|---|---|---|
| [XBTO5505.gz](https://www.ncei.noaa.gov/data/oceans/woa/WOD/GEOGRAPHIC/XBT/OBS/XBTO5505.gz), World Ocean Database | `97182666bce96fe3502301e61f12a5d9d475eaee67b9f77e191ddc5c08d43190` | NOAA |
| [XBTO5506.gz](https://www.ncei.noaa.gov/data/oceans/woa/WOD/GEOGRAPHIC/XBT/OBS/XBTO5506.gz), World Ocean Database | `c3a916ae1de82dfbc16dfa72d23ff4090e0ed8cd85cd67ac316426cfa2af782c` | NOAA |
| Servicio `gis.ngdc.noaa.gov/arcgis/rest/services/web_mercator/multibeam_dynamic/MapServer/0/query`, `geometry=-64,-57,-58,-55`, `geometryPrecision=5` | `1ea00f189578c8820232c20a218cd95e0f470db12fb8b0018aa83fa3c62276d2` | NOAA |
| [PANGAEA 763235](https://doi.org/10.1594/PANGAEA.763235), navegación con enlaces a los archivos crudos | `9aac7b36233ddf10bb546b28721d1645e5aab7468cf783abf389ebdc1e117552` | CC-BY 3.0 |
| [IBCSO 2025, identificador de fuente](https://ibcso.org/wp-content/uploads/_ANNUAL/IBCSO_RID.tif), EPSG:9354, 500 m ([página](https://ibcso.org/ibcso-2025-annual-release/)) | `0616649a1f2cfd3ea9668d16a757ada75cea255fc3a9f1129712a759f2cb7371` | CC-BY |
| [IBCSO 2026, identificador de fuente](https://ibcso.org/wp-content/uploads/_ANNUAL/ANNUAL2026_IBCSO_RID_EPSG9354.tif), EPSG:9354, 500 m ([página](https://ibcso.org/ibcso-2026-annual-release/)), leída el 22/12/2026 | `4ea5c9436c2441a6f02e6d605483fadb8f9f50200d46d798575de69aa2205fd3` | CC-BY |
| [IBCSO 2026, cobertura con la ficha de cada fuente](https://ibcso.org/wp-content/uploads/_ANNUAL/ANNUAL2026_coverage.gpkg), 1,14 GB, leída el 22/12/2026. El enlace de la página lleva una coma en lugar del punto y da error 404 | `0947b717d18d8411f48ec8dcd73e08cef2c793c3b4b84fa9a0c164887314347e` | CC-BY |
| [IBCSO v2, tabla de metadatos](https://download.pangaea.de/reference/110802/attachments/IBCSO_v_2_metadata_table.xlsx) | `8834261547eb922dda8ea2b76d94974f2c19e7dd49aa2c3577cdad7fe092c993` | CC-BY 4.0 |
| Archivo ZIP, entrega de NCEI por FTP del 16/12/2026: RA188-16 y D172_878 | `f98fe7b43f24065698c8927f8d82bfb935968f1c0d3d3e92141ac7f56cfbdb60` | NOAA |

## WODselect, respuestas literales

Consultas a todos los instrumentos. Hora del servidor, UTC.

| Caja | Ventana | Hora | Respuesta |
|---|---|---|---|
| 54,8–56,2 S / 62,5–60,2 O | 25/4 a 5/6/1982 | 05:55:48 | «There were no data found for your request» |
| 54,8–56,2 S / 62,5–60,2 O | año 1982 | 05:56:37 | 3 XBT; 0 en los demás instrumentos |
| 54,8–56,2 S / 62,5–60,2 O | enero a marzo | 05:58:43 | 2 XBT; 0 en los demás |
| 54,8–56,2 S / 62,5–60,2 O | abril a agosto | 05:59:39 | «There were no data found for your request» |
| 54,8–56,2 S / 62,5–60,2 O | mayo | 06:00:34 | «There were no data found for your request» |
| 54,8–56,2 S / 62,5–60,2 O | septiembre a diciembre | 06:00:10 | 1 XBT; 0 en los demás |
| 52–58 S / 64–58 O | 20/4 a 10/6/1982 | 05:57:22 | «There were no data found for your request» |
| 50–60 S / 70–55 O | mayo de 1982 | 05:58:03 | 0 OSD, 0 CTD, 106 XBT; 0 en los demás |

La lectura directa de los dos archivos XBT da los mismos 3 y 106 lances. Esto contradice los
conteos 0 y 1 de una captura anterior de WODselect.

## PANGAEA, índice público

Consulta a `ws.pangaea.de/es/pangaea/panmd/_search`, cobertura geográfica que interseca la caja
54,8–56,2 S / 62,5–60,2 O, repetida a las 07:57Z: 2149 conjuntos; 40 con «bathymetry» en título o
palabra clave; 0 con inicio en mayo de 1982; 195 cuyo intervalo, siempre mayor de un año,
incluye mayo de 1982; 0 con «Belgrano» en el título. En 50–60 S / 70–55 O, también 0 con inicio en
mayo de 1982.

De esos 195 se leyeron fila por fila los 39 que traen fecha y posición (2,2 millones de filas; tres
archivos, hasta 120 MB): ninguno tiene una fila de mayo de 1982 en la caja chica. En la grande solo
aparece una temperatura media mensual del aire de Ushuaia. Los otros 156 no se pudieron revisar así:
90 no traen esas columnas y 66 no se descargaron (62 respuestas 400 y 4 respuestas 503).

## IBCSO 2025, lectura de la grilla completa

- La fuente 11442 suma 100.257 celdas, la 11434, 66.484 y la 11443, 10.922, repartidas por todo el
  océano Austral. Son compilaciones, no campañas locales.
- Una línea de la 11442 va de 54,66° S 63,32° O hasta B, unos 150 km con huecos de hasta 25 km: pasa
  a 0,80 km de A y a 0,59 de B, y su última celda está a 0,68 km de ese punto. Más allá, la siguiente está a 7,3 km, al sur.
- `ra172-11.xyz` (10738) sigue la línea de NCEI de ese nombre: mediana 0,3 km, todas sus celdas a menos
  de 2 km. `ra188-16.xyz` (10739) no sigue la suya: mediana 89,5 km, 3 de 1.090 celdas a menos de 2 km.
  Su extremo occidental, 67,0° O, cae fuera de los límites que NCEI declara (64,14 a 22,97° O). Explicado el 21/12/2026: ver la sección siguiente.

## IBCSO 2026, ficha de las fuentes

- A menos de 12 km de A y de B, la grilla de 2026 tiene las mismas fuentes que la de 2025, a las mismas distancias.
- La 11434, la más próxima a A, son sondas monohaz de la National Geospatial-Intelligence Agency de Estados Unidos.
  La ficha no da buque, campaña ni fecha.
- La 11442 sigue en la grilla y no tiene ficha. Las doce fuentes con ficha entre 11430 y 11450 son de esa misma
  agencia: es un indicio de su origen, no una identificación.

## RA188-16, ejes intercambiados

El archivo de NCEI (860.154 sondas, sin fecha ni hora por fila) guarda la latitud en el campo de longitud y al
revés. Lo mismo ocurre en el formato a77, en los límites del encabezado y en la línea del catálogo.

| Control | Como viene | Ejes corregidos |
|---|---:|---:|
| Distancia de las 1.090 celdas de IBCSO a la derrota, mediana y máxima, km | 89,18 y 247,49 | 0,13 y 0,34 |
| Diferencia con GMRT en 90 sondas, mediana, m | 3.013 | 12 |
| Distancia mínima a A, B y C, km | 0,79, 1,96 y 0,17 | 184,85, 192,44 y 177,15 |

La primera sonda es un ejemplo: 43,14° S 22,98° O en el archivo; 22,98° S 43,14° O corregida, en Río de
Janeiro. GMRT e IBCSO pueden incluir esta campaña, de modo que no miden la exactitud de las sondas; sí
distinguen entre las dos lecturas. La cotejada es la posición, no la calidad de cada profundidad.

El control del 16/12/2026 había dado por buena la navegación y por inservibles las profundidades. Era al
revés: la pista fue que la derrota repite la misma profundidad en sus propios cruces, con 1,2 m de mediana.

## Límites

- Las líneas de NCEI son geometría simplificada: no equivalen a la derrota ni a las sondas.
- IBCSO asigna una sola fuente por celda. Una celda no es un sondeo, y la falta de una fuente no
  prueba que no haya pasado por allí.
- Las fuentes 11434, 11442 y 11443 aparecen en la grilla de 2025 y no en la tabla de la versión 2. La ficha de 2026
  solo agrega el organismo de la 11434: siguen sin conocerse los buques y los años.
- Que una línea termine en la grilla no prueba que el buque se detuviera: puede ser un corte del dato.
- El índice de PANGAEA y WOD son recopilaciones: un vacío en ellos no prueba que no se haya medido.
