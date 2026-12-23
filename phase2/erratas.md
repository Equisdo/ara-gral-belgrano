# Fe de erratas
14 diciembre 2026, revisada el 22 · Cotejo contra facsímiles, servicios públicos y datos locales · Misma máquina: no es un control independiente

La Fase II es la búsqueda documental del 14/12/2026 que amplió la primera versión del informe (Fase I); sus documentos de trabajo no se publican, y aquí se cita lo que decían para dejar constancia de cada corrección. E1 a E26 corrigen la Fase II. E27 a E48 salen de la relectura del 22/12/2026 y alcanzan también al [informe principal](../reports/informe.md); están [al final](#revisión-del-22-de-diciembre-de-2026).

En la columna de pruebas, «f66» y «rop.pdf» son las dos copias públicas del parte del Conqueror: [folios 141 a 152](https://archive.margaretthatcher.org/doc18/820502%20HMS%20Conqueror%20ROP%20f66.pdf) y [parte completo](https://archive.margaretthatcher.org/doc18/820406-820616%20HMS%20Conqueror%20ROP.pdf). Los demás documentos se identifican en el [registro de fuentes](../sources/archivo.md).

## Lo que se sostiene

- El registro UKHO 56749 tiene los cuatro asientos de `surveying_details`, bien transcriptos.
- C = 55°30′ S 61°40′ O es lo que el UKHO anotó el 2/3/1987 a partir de un libro. Las distancias A–B 9,23, A–C 13,94 y B–C 16,71 km son correctas.
- El catálogo de NCEI lista 20 campañas multihaz en 55–57° S, 58–64° O.
- World Ocean Database no tiene lances entre abril y agosto de 1982 en 54,8–56,2° S, 62,5–60,2° O. PANGAEA no tiene allí conjuntos iniciados en mayo de 1982.
- El 16/12/2026 se obtuvieron de NCEI las sondas de RA188-16 y D172_878 (E25 y E26). Siguen sin obtenerse las de otras campañas, entre ellas la 19920028.
- El informe Argüeso y los registros acústicos de 2003 siguen sin obtenerse.

## Posición y *Report of Proceedings* (ROP) del Conqueror

Los folios citados se leyeron en imagen. Los cálculos están en [`src/rop.py`](../src/rop.py) y se imprimen en [`diagnostics.txt`](../reports/diagnostics.txt). Las horas del documento son Zulu.

|N.º|Dice la Fase II|Corresponde|Prueba|
|---|---|---|---|
|E1|Entre fijación y disparo hay 34 min a 21 nudos; «Sólo C cierra»; la observación náutica apunta a C|De 18:13Z a 18:56¾Z hay 43¾ min. A exige 8,7 nudos medios, B 6,2 y C 17,6. Los 21 nudos rigen 17 min; con las velocidades ordenadas el recorrido es de 19,0 km y C está a 23,7. El argumento no favorece a C ni la excluye|Folios 146 y 147|
|E2|Longitud 61° 21,04′ y latitud 55° 42,65′, confirmadas por aparecer dos veces|Son 61° 21,0′ y 55° 42,6′. Las páginas 66–77 de rop.pdf son el mismo escaneo que f66.pdf, con imágenes idénticas: la repetición no confirma la lectura. Con la longitud correcta, B queda a 8,36 km y 210,2° de la posición de las 18:13Z [E31], y exigiría 8,0 nudos en 34 min|Folios 146 y 149|
|E3|Inicio a las 1718/1820, disparo 1853–1854, última posición 1904, datum hacia las 2052|18:13Z, 18:56¾Z, 20:00Z y 20:04Z, en ese orden|Folios 146, 147 y 149|
|E4|A las 18:20 el blanco está «5 kyds astern»|Esa frase es de las 07:45Z y expresa la intención de seguir al crucero a esa distancia por su popa. A las 18:20Z el blanco está a 020° y 5,2 kyds|Folios 143 y 146|
|E5|Blanco a 270–280° y 10–10,5 nudos|274°, 294° y 280°, entre 10 y 11 nudos, con zigzag de unos ±30° en torno a 270°. La reconstrucción del propio documento da 296° y 10 nudos|Folios 146–148|
|E6|El comandante anota una solución de tiro marginal; blanco a 0,8–1,5 millas|El texto no dice eso: dice que la visibilidad de 3 kyds dificultó estimar el ángulo y la distancia. El disparo fue a 1400 yardas, 1200 según la reconstrucción, y 1,55 kyds en la última medición: 0,6–0,8 millas náuticas. El folio 149 sí dice que la salva usó soluciones promediadas|Folios 147–149|
|E7|El ROP sitúa el ataque al SSO–OSO de la fijación, entre 12 y 24 km|El ROP no da ese sector: da al submarino un rumbo 225° después de las 18:13Z [E31], pero el blanco, por estima desde la solución de las 18:20Z, queda a 12,2 km y 292°. Las soluciones de las 18:39Z y 18:56Z y las cartas dan otras posiciones|`diagnostics.txt`|
|E8|El ROP se escribió sobre la pérdida del diario, y eso explica que no cierre|Sin respaldo. El ROP lleva fecha 1/7/1982; los expedientes sobre la pérdida empiezan en 1984. No consta cuándo se perdió el diario|rop.pdf, p. 2; catálogo del TNA|
|E9|Los folios son 143–151 y todo rop.pdf es DEFE 24/2837|f66 tiene los folios 141–152 y es el único que el archivo identifica como DEFE 24/2837. No consta la signatura de rop.pdf. La leyenda «in the clear» no figura en los folios: los sellos son SECRET y UK EYES 'B', tachados, y UNCLASS/NPM|Folios 141 y 152|
|E10|El ROP se recuperó íntegro|Recuperado parcial. Los folios 148 a 150 tienen pasajes tachados con equis, entre ellos la distancia y la dirección al datum (19:04Z y 21:30Z) y los cambios de rumbo de las 19:11Z y 19:17Z|Folios 148–150|

### Lo que la Fase II no recogió

Los folios 153 a 159 estaban en el OCR recuperado y traen más posiciones.

- **Folio 153.** Un mensaje recibido el 3 de mayo, COR 186, figura resumido como «BELGRANO adrift 55 18S 61 47W at 030500Z». Es una cuarta posición documental, de origen no declarado y con hora posterior al hundimiento; coincide con la del mensaje 021635 del Piedra Buena (E28). Dista 19,3 km de A, 28,5 de B y 23,4 de C, y 5,6 de S, la posición recibida para la búsqueda aérea argentina. El folio 154 la ubica además por marcación y distancia desde el submarino; ese cálculo cae a 16,3, 24,9 y 16,0 km.
- **Folio 156.** El 4 de mayo a las 11:13Z el submarino está en 55°52,1′ S 60°55,0′ O, «approximately 40 miles SSE of the BELGRANO datum». El punto que resulta queda a 19,6 km de A, 22,3 de B y 33,6 de C.
- **Folio 158.** A las 12:34Z dice estar «40 NM 140 from where I attacked the BELGRANO». Con la posición propia interpolada, el punto queda a 15,1, 16,8 y 29,0 km. La frase podría referirse a la zona de rescate y no al submarino.
- **Folio 159.** Estima una deriva de 140° y 1 nudo desde la posición del crucero. No dice cómo se obtuvo; coincide con dividir por el tiempo la distancia del folio 158 (E33).

Son cifras redondeadas por el documento. En las dos del 4 de mayo, C es la más lejana de las tres.

## Cadena documental

|N.º|Dice la Fase II|Corresponde|Prueba|
|---|---|---|---|
|E11|B aparece en Hansard el 8/12/1982, a partir de una llamada de S. Charlton, cuatro meses después del hecho|La respuesta parlamentaria es del 6/12/1982, siete meses después. El 8/12 es la fecha del asiento del UKHO y de su comunicación telefónica|[Hansard, 6/12/1982](https://hansard.parliament.uk/commons/1982-12-06/debates/f7ad2e84-b93f-4931-b084-f801dde18b70/GeneralBelgrano); [`record_56749.tsv`](recovered/ukho/record_56749.tsv)|
|E12|El aviso argentino 19/222/03 es del 27/10/2003|Esa es la fecha de la nota del UKHO que lo cita. La del aviso es el 1/10/2003 (agregado el 21/12/2026)|`record_56749.tsv`; aviso 222|
|E13|El dataset del UKHO tiene unos 94 mil registros; «WGD 2» sería WGS 72; C es una cita de segundo orden y la más informativa de las tres|Tiene 103.244 registros; «WGD 2» queda sin interpretar; la cita es de tercer orden (libro, nota, dataset) y, sin E1, C no aporta más información que A o B|Conteo del ZIP del UKHO|
|E24|El triángulo A–B–C tiene entre 13,9 y 16,7 km de lado|Los lados miden 9,23, 13,94 y 16,71 km|`audit.txt`|
|E14|El enlace de DEFE 69/1062/1 en la lista de expedientes británicos|Abre DEFE 47/43/1, otro extracto: 44 páginas, cerrado hasta 2062. El correcto es [C16483667](https://discovery.nationalarchives.gov.uk/details/r/C16483667)|API Discovery|
|E15|Las hojas de registro de DEFE 24/2837 permiten decidir entre A, B y C|No se vieron. El catálogo las fecha del 1 al 31/7/1982 y no aclara si cubren el 2 de mayo|Catálogo del TNA|

## Cobertura del fondo

|N.º|Dice la Fase II|Corresponde|Prueba|
|---|---|---|---|
|E16|El multihaz más cercano está a 24,5 km y ninguna campaña cubre el sitio|24,5 km es la distancia de A a un vértice. A los segmentos de NBP1103 hay 23,68 km desde A, 29,43 desde B y 12,75 desde C; a su navegación decodificada, 23,84, 29,4 y 12,8. El catálogo tampoco alcanza para negar cobertura: GEBCO 2026 tiene celdas multihaz a 6,79, 7,33 y 0,71 km, aunque ninguna toca los tres puntos|`verification/multibeam_ncei.csv`; `diagnostics.txt`|
|E17|Una cuenta de las campañas pedidas a NCEI|Estaba mal y se corrigió. No afecta ningún resultado|Constancia del pedido, que no se publica|
|E18|RA188-16 pasa a 0,76 km de A y D172 a 1,13 de B; son las únicas sondas digitales cercanas; la franja de RA188-16 debería atravesar el casco si está en A|Son distancias a líneas simplificadas: los vértices más próximos quedan a 2,6 y 16,5 km, y la celda de IBCSO atribuida a D172, a 3,46 km de B. No son las únicas: SHACK_75 y 19920028 pasan a 0,90 y 1,33 km de A en el mismo catálogo. RA188-16 figura como monohaz, sin franja lateral. IBCSO atribuye ese nombre a otra derrota, a más de 183 km. Véase E25|`audit.txt`; [verificación](verification/README.md)|
|E19|La serie BODC 1195942 corresponde a D172; el informe de campaña es de 1998|Esa serie es un CTD en 63°56′ S 40°53′ O; la campaña es la [ficha 5081](https://www.bodc.ac.uk/resources/inventories/cruise_inventory/report/5081/). El informe es de diciembre de 1988; 1998 es el año del PDF. El enlace erróneo venía de la Fase I y también se corrigió allí|Fichas del BODC; portada del informe|
|E25|RA188-16 pasa junto a A y C; «si el casco está en A» debería cruzarlo. E18 conservó el paso y dejó sin resolver la diferencia con IBCSO|El archivo de NCEI tiene latitud y longitud intercambiadas. Corregido, el buque queda a 184,8, 192,4 y 177,1 km de A, B y C, y coincide con las celdas de IBCSO. Agregada el 21/12/2026|`src/trackline.py`; [verificación](verification/README.md)|
|E26|D172 pasa a 1,13 km de B (distancia a la línea simplificada)|La sonda más próxima está a 3,67 km de B. Agregada el 21/12/2026|`verification/d172_1988-02-26.csv`|

## Oceanografía de mayo de 1982

|N.º|Dice la Fase II|Corresponde|Prueba|
|---|---|---|---|
|E20|WODselect no devuelve nada en la caja chica para todo 1982, y 1 XBT en la grande para mayo; eso «prueba el vacío»|En la caja chica hay 3 XBT (26/2, 28/2 y 6/12) y ninguno entre abril y agosto. En la grande hay 106 XBT en mayo; el más próximo dista 366 km. WOD es una recopilación: que falte un dato no prueba que no se haya medido|`verification/wod_xbt_1982.csv`|
|E21|PANGAEA no tiene conjuntos de batimetría en la caja|Tiene 40 con «bathymetry» en título o palabra clave, sobre 2149 que intersecan la caja (la Fase II contó 1922). Sí se sostiene que ninguno empieza en mayo de 1982|[verificación](verification/README.md)|

## Expedición de 2003

|N.º|Dice la Fase II|Corresponde|Prueba|
|---|---|---|---|
|E22|Según Ciarlo (2009), la búsqueda llevó magnetómetro y ecosonda de simple haz; Ciarlo cita el informe Argüeso|Ciarlo atribuye esos dos instrumentos al sitio Hoorn, en 2005. Para el Belgrano solo menciona el barrido lateral. No cita el informe Argüeso: lo cita el Plan de Gestión del AMP, p. 43 y bibliografía|Ciarlo, p. 32 impresa y bibliografía|

## Contactos

|N.º|Dice la Fase II|Corresponde|Prueba|
|---|---|---|---|
|E23|Tres datos de contacto de instituciones|Estaban mal y se corrigieron. No se publican aquí|Páginas oficiales, 14/12/2026|

## Revisión del 22 de diciembre de 2026

Se volvió a las fuentes del informe principal y se leyeron unidades de Archivos Abiertos que el expediente no tenía ([transcripción](recovered/coac_coop/mensajes_y_diarios_2-3_mayo.md)). Las correcciones se aplicaron en cada texto; aquí queda lo que decía. La conclusión principal no cambia: el casco no está identificado y ninguna posición está verificada sobre el fondo.

### Informe principal

|N.º|Decía|Corresponde|Prueba|
|---|---|---|---|
|E27|A la hora de las posiciones, los escoltas estaban a unas 25 millas del crucero y sin contacto con él|Las 25 millas son de la espera posterior, entre las 18:10 y las 19:00 (mensaje 021837). A las 16:50, hora del Punto Dato, los dos destructores lo tenían en el radar: el Bouchard lo perdió a las 16:55, a 16 millas, y el Piedra Buena hacia las 17:02, a 15|COAC 0122_3_A_11_1, p. 119; COAC 0479_6_A_7, p. 52; COAC 0335_5_D_1, p. 45; compilación de la Armada, p. 30|
|E28|La síntesis de la Fuerza de Tareas 79 atribuye 55°18′ S 61°47′ O a un mensaje del Bouchard, 021630|El párrafo cita cinco mensajes y no dice cuál da la posición. La da el 021635, del Piedra Buena. El 021630 del Bouchard informa el torpedo que sintió a bordo; el único resumen conocido no trae posición. El nombre del Bouchard aparece en la retransmisión de Río Grande, 021730|COAC 0374_2_C_10, p. 139; COAC 0209_4_B_13, pp. 85 y 87; COOP 24, pp. 19 y 21; COAC 0055_2_A_4_E2, p. 111|
|E29|El mensaje de las 16:35 es «quince minutos» anterior al Punto Dato rectificado de las 16:50|Compara la hora de un mensaje con la de un dato. El Punto Dato de las 16:50 se transmitió en el grupo 022130, a las 21:30: entre los dos mensajes hay casi cinco horas|COAC 0209_4_B_13, pp. 85 y 123|
|E30|El Punto Dato de la búsqueda aérea es S según el Boletín del Centro Naval, o A según la compilación de la Armada|Los dos primeros vuelos, de los Neptune, usaron 55°18′ S 61°47′ O, la posición del mensaje 021635, pero su orden, 022025, era de apoyo antisubmarino y no de búsqueda de náufragos. El primer avión enviado al «Punto Dato probable naufragio» salió a las 10:10 y recibió otro punto: 115 millas al 090° de San Juan|COAC 0209_4_B_13, p. 121; COAC 0100_2_C_1, p. 67|
|E31|«Fijación» para la posición del submarino a las 18:13Z, en el informe, en la Fase II y en E1, E2 y E7; también «hora de fijación incierta» en la fila S del informe|El folio dice «In position». El parte usa «Fix» en otras horas; la última antes del ataque es la de las 05:30Z. Es una posición declarada, sin método anotado. Tampoco se conoce el método de S|Folios 142 y 146; Boletín del Centro Naval 829|
|E32|En la tabla del parte del Conqueror, las filas de las 18:39Z y las 18:56Z valen lo mismo que la primera, y la de las 20:04Z es una lectura más|Las dos primeras dependen de un rumbo que el parte no anota: el cálculo mantiene 225° desde las 18:22Z. Con ese rumbo, las soluciones de las 18:20Z y las 18:39Z exigirían que el crucero corriera hacia 213° a 15,5 nudos; el parte le anota 274° y 10. No sirven para elegir entre A y B. La de las 20:04Z parte de una posición escrita que queda a 59 kyds del blanco al disparo; cuatro minutos después el folio anota 26 al datum|Folios 146, 147 y 149; `diagnostics.txt`; dos pruebas en `tests/test_analysis.py`|
|E33|El folio 159 aporta a la deriva una estimación propia, 140° y 1 nudo|El folio dice «Set from BELGRANO position … is 140-1 knot». Probablemente sale de dividir las 40 millas a 140° del folio 158 por las 41,6 horas desde el ataque: 0,96 nudos. El folio no lo dice. El mensaje argentino 032025 da también 40 millas al 140°, pero en 24 horas. No se cuenta como una medición aparte|Folios 158 y 159; COAC 0209_4_B_13, p. 297|
|E34|El control de deriva usa un solo punto para la mancha, sin C y sin las balsas|La mancha medía 10 millas por 300 metros. El avión que la sobrevoló dio 55°27′ S 61°15′ O, a 6,4 km de O. Las balsas se avistaron a las 13:20 en 55°55′ S 60°40′ O, posición ratificada a las 20:25; el formulario lleva anotado a mano 60°32′, la misma cifra que da el Boletín del Centro Naval. La proyección de las 12:00 es del Piedra Buena, y las balsas aparecieron una hora y veinte después a 26 millas de ese punto|COAC 0209_4_B_13, pp. 201, 233, 235 y 297; COAC 0100_2_C_1, p. 67|
|E35|El aviso argentino salió «siete meses después» de la campaña de 2003|Seis meses y medio: el fin de la campaña se informó el 15/3/2003 y el aviso es del 1/10/2003, 200 días|La Nación, 15/3/2003; aviso 222|
|E36|La sonda de D172 más próxima está a 12,79 km de A|A 12,78 km; el valor sin redondear es 12,7827|`verification/d172_1988-02-26.csv`; prueba en `tests/test_analysis.py`|
|E37|Junto a A, IBCSO tiene la fuente sin nombre 11442, a 0,80 km|Hay dos más cerca, que el cálculo ya imprimía y el texto omitía: la 11434, también sin entrada en la tabla pública, a 0,29 km, y FDRK02MV, del buque Melville, 1975, a 0,34|`diagnostics.txt`; catálogo de NCEI|
|E38|El segundo mapa se titula «Prioridad de búsqueda simulada»; las áreas «ordenan» la búsqueda. El mapa rotula 162 km² y la tabla 163|El modelo reparte supuestos y no indica dónde buscar: ningún documento respalda los pesos y el área del 95 % va de 169 a 2094 km² según σ. El README público ya decía que los mapas no son objetivos de búsqueda. El valor es 162,5; ahora los dos redondean igual|`simulations/sensitivity.csv`; el redondeo, en una prueba de `tests/test_analysis.py`|
|E43|«No se sabe si A y B describen el ataque o un momento posterior». B figura como declaración sin momento ni origen conocidos|B es la posición del crucero al ser torpedeado: así lo pregunta y lo responde la sesión del 6/12/1982, y la pregunta del 10/12 la repite. La del 15/12 dice «was sunk», pero la hora que recibió, 14:57, es la del ataque, como aclaró el ministerio el 17/1/1983. La transcripción del 6/12 ya estaba en el expediente. El origen probable es el parte de ataque, que traía posición y rumbo|[Extractos](recovered/archives/ataque_fuentes_1982-1984.md); Hansard, vol. 33, 411W y 621W; vol. 34, 170–171W; vol. 35, 33W; vol. 65, 595W|
|E44|«El dato no es británico», sobre la posición del mensaje COR 186|El folio 153 no declara el origen. La posición coincide al minuto con la del mensaje 021635 del Piedra Buena: es casi seguro que la repite, pero es una inferencia|Folio 153; COAC 0209_4_B_13, p. 85|
|E45|El registro del UKHO no tiene «ningún sensor posterior». El año 2022 que trae como última detección quedaba sin mencionar|El campo dice «None reported»: ninguno informado. El año no describe una detección: en el mismo archivo lo llevan 1.688 de los 59.822 registros sin sensor informado, y los más frecuentes entre ellos son 2025 y 2026|`record_56749.tsv`; conteo del ZIP del UKHO|
|E47|La posición del mensaje 021635 es la argentina «más temprana que reúne este expediente»|Es la del mensaje más temprano entre los posteriores al ataque. La síntesis de la Fuerza de Tareas 79 anota otra con hora anterior: J, a las 16:00|COAC 0374_2_C_10, p. 135; el informe la citaba en el párrafo siguiente|
|E48|La línea de la fuente 11442 de IBCSO «termina, en la grilla, a 0,59 km de B»|Pasa a 0,59 km de B y termina a 0,68: la celda más próxima no es la última|`verification/ibcso_11442.csv`|

### Fase II y archivos de apoyo

|N.º|Decía|Corresponde|Prueba|
|---|---|---|---|
|E39|Todos los archivos de la Fase II tienen hash en `sources/sha256`|Faltaban cuatro: la transcripción de COAC 0258 y los perfiles SODA, ERA5 e ICOADS. Se agregaron, y una prueba lo controla. Los dos últimos no se publican|`tests/test_analysis.py`|
|E40|«El ROV nunca se sumergió», como hecho|Lo afirman tripulantes citados por La Nación (16/3/2003). La Nueva (18/3/2003) dice que el área se rastreó también con él. Ninguna nota es un parte de la campaña|La Nación, 16/3/2003, cuyo texto no se publica; [La Nueva, 18/3/2003](https://www.lanueva.com/nota/2003-3-18-9-0-0-frustrada-expedicion-para-dar-con-el-crucero-general-belgrano). El informe principal también lo daba por hecho|
|E41|«Banco Burwood»|Banco Burdwood. La grafía errada viene del nombre del archivo del plan de gestión|Portada del plan|
|E42|COAC 0123_3_A_12 es el informe del Piedra Buena. COAC 0100 y COOP 24 y 35 no se pueden leer. El datum de los Neptune tiene tres versiones|Esa unidad es del destructor Py. Las otras tres están en Internet Archive. Las versiones son cuatro: faltaba la de la orden original, de apoyo antisubmarino (E30)|Portada de la unidad; `https://archive.org/details/ar_iaadehn_coophmlv_24`|
|E46|En el inventario de la Fase II, la nota H3740/82 del UKHO y *Lloyd's List* son el «origen real de la posición A»|Son el origen de A en el registro del UKHO, del 6/5/1982. A ya estaba en el mensaje 022130 del 2 de mayo y en la carta argentina a la ONU del 3|COAC 0209_4_B_13, p. 123; S/15032|
