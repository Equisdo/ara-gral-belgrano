# Operación Belgrano
## ¿Qué parte de la incertidumbre puede reducirse con observaciones públicas?
14 diciembre 2026, actualizado el 21 · Estudio exploratorio reproducible · No apto para navegación

**Resultado negativo de identificación, positivo de cobertura.** No se identificó el casco. Hay tres posiciones documentales principales, con estado probatorio distinto: A, la que el UKHO asigna al pecio y el aviso argentino 19/222/03 da como aproximada; B, declarada en el Parlamento británico; y C, atribuida al HMS Conqueror por una cita de tercer orden. Forman un triángulo de lados A–B 9,23 km, A–C 13,94 km y B–C 16,71 km, y ninguna está verificada sobre el fondo. La argentina A concuerda mejor con dos referencias de navegación de su propio archivo, pero no constituye una segunda observación independiente de esas referencias. En la vecindad inmediata de A y B, la batimetría de detalle que parecía disponible regionalmente tiene un vacío; cerca de C la grilla incorpora celdas multihaz atribuidas al Polarstern (1995), cuyo sondeo crudo se leyó (sección 3) y que no alcanzan el punto nominal. La evidencia permite priorizar una región documental, no asignar probabilidad calibrada al lecho.

[Inventario y localizadores](../sources/archivo.md) · [Datos numéricos](audit.txt) · [Diagnósticos](diagnostics.txt) · [Reproducción](../README.md)

**Actualización del 21 de diciembre.** Llegaron cinco respuestas y las sondas de dos campañas. Ninguna da una posición nueva del casco ni cambia la simulación. Cambian tres cosas:

- **La campaña brasileña RA188-16 no pasó por la zona.** Su archivo en NCEI tiene latitud y longitud intercambiadas; corregido, el buque queda a 177 km o más de A, B y C. Era una de las dos prioridades de este informe y deja de serlo (sección 3).
- **El aviso argentino de 2003 no respalda A con evidencia propia.** Agrega una leyenda a un naufragio que ya estaba en las cartas, con posición «(aprox.)» (sección 2).
- **DEFE 69/1155 está cerrado.** El pedido corresponde al Ministerio de Defensa británico, no a The National Archives (sección 6).

### 1. Qué se estima y qué no

El objeto de inferencia es el emplazamiento del cuerpo principal, no el conjunto de fragmentos ni una balsa. Distingo ataque, última observación, desaparición, contacto con el fondo y eventual desplazamiento posterior. A diferencia de [Vetamore](https://github.com/byrohan/Vetamore), no hay aquí dos demoras independientes y un blanco de sonar identificable para contrastarlas. No traslado una corrección magnética a una marcación de referencia desconocida ni selecciono una anomalía por cercanía.

Las búsquedas públicas abarcaron documentación argentina digitalizada, Hansard, inventarios británicos, participantes, crónicas de 2003, literatura de circulación, fondos hidrográficos y metadatos de campañas. Se contrastaron variantes de nombres, puntos y horas. No es un censo de archivos no digitalizados. Las fuentes no recuperadas no son evidencia negativa. No hubo acceso privado ni inspección del sitio. Se enviaron solicitudes a varias instituciones desde el 14/12/2026; al 21/12 respondieron cinco y faltan Archivos Abiertos de Defensa, Parques Nacionales y la casilla de contacto del INAPL.

### 2. Una prueba interna del archivo argentino

La [compilación de la Armada](https://www.argentina.gob.ar/sites/default/files/ar-ara-coac-7b5.pdf#page=20) define Julián con radio 20 millas náuticas (MN). En la p.29 imprime su mismo centro J junto a una descripción del grupo en el **borde**; en p.238 repite la marcación sin repetir J. Interpretar el paréntesis como fijación exacta exige que el centro esté en el borde. Hipótesis más parsimoniosa: es una referencia de área, no una observación puntual. Podría haber cambiado la orden o ser aproximado el lenguaje. No encontré una redefinición que resuelva la contradicción.

Prueba reproducible: distancia de círculo máximo (radio terrestre 6371,0088 km, 1 MN = 1,852 km), azimut inicial geográfico hacia el cabo sustituto y comparación con 87 MN a 290°. Resultados redondeados; las diferencias pequeñas no son necesariamente significativas.

|Hipótesis|Distancia a J, MN|Distancia al cabo, MN|Azimut|Interpretación y objeción|
|---|---:|---:|---:|---|
|A, Armada|19,1|88,3|296,6°|Mejor ajuste conjunto entre A y B; no explica 6,6° y también se usó como referencia SAR|
|B, [Hansard](https://hansard.parliament.uk/commons/1982-12-06/debates/f7ad2e84-b93f-4931-b084-f801dde18b70/GeneralBelgrano)|14,5|93,2|297,0°|Canal institucional distinto; no se conocen errores ni cadena de navegación|
|C, [UKHO 56749](../phase2/recovered/ukho/record_56749.tsv)|22,7|87,2|301,6°|Cita de tercer orden atribuida al Conqueror. Alcance próximo a 87 MN, pero el peor azimut de la tabla y 2,67 MN fuera del borde|
|R, orden duplicada|18,1|89,3|296,2°|Cercana a A, pero misma orden con distinto minuto de longitud|
|F, FAA|13,9|93,7|296,9°|Cercana a B; su texto también cita A|
|S, alerta|27,2|80,1|294,1°|Menor residuo angular de estas alternativas; hora de fijación incierta|
|J, referencia|0|107,2|294,7°|Incompatible con lectura literal del borde|

El valor 290° coincide además con el rumbo de navegación consignado en p.238. Confusión entre rumbo y marcación, redondeo, referencia de carta, error de estima o transcripción son explicaciones rivales, no correcciones demostradas. Los dos residuos de A frente al borde y al alcance son 0,87 y 1,27 MN; los de B, 5,51 y 6,17. No multiplico verosimilitudes: estos datos podrían proceder de la misma estima. El punto sustituto tampoco es un control geodésico de 1982.

**Origen de C.** El registro del UKHO conserva un asiento del 2/3/1987: «POSN ACCORDING TO CONQUEROR WAS 553000S, 614000W», con referencia a *The Sinking of the Belgrano*, pp. 102 y 107. La cadena es libro de 1984, nota de 1987 y dataset de 2026; no se consultó el libro ni se conoce su fuente. C no reemplaza a A ni a B: amplía el intervalo. Su buen ajuste de alcance es un solo dato favorable y no la corrobora.

**Argumento de los 21 nudos, no sostenido.** La Fase II comparó C con el *Report of Proceedings* (ROP) del HMS Conqueror: con 34 min entre fijación y disparo, A exigiría 11,1 nudos medios, B 7,9 y C 22,6, y solo C se acercaría a los 21 anotados. El cotejo con el facsímil (folios 146–147) lo contradice. La fijación, 55°23,1′ S 61°21,0′ O, es de las 18:13Z y el disparo de las 18:56¾Z: son 43¾ min, y las velocidades pasan a 8,7, 6,2 y 17,6 nudos. Los 21 nudos rigen 17 de esos minutos; con las velocidades ordenadas el recorrido suma unos 19,0 km, menos que los 23,7 km hasta C. Son velocidad ordenada del submarino, no una medición del blanco. El argumento no favorece a C ni la excluye, porque la fijación de partida tampoco es segura.

**Inconsistencia interna del ROP.** La anotación «5 kyds astern» es de las 07:45Z y expresa la intención de seguir al crucero a esa distancia por su popa; a las 18:20Z el blanco figura a 020° y 5,2 kyds. Según qué parte del documento se lea, la posición más próxima cambia y los desvíos llegan a decenas de kilómetros:

|Lectura del ROP (2 de mayo, salvo indicación)|A, km|B, km|C, km|
|---|---:|---:|---:|
|Blanco al disparo, por estima desde la fijación de las 18:13Z y la solución de tiro de las 18:20Z (folio 146)|6,2|13,8|19,4|
|El mismo, con la solución de las 18:39Z (folio 146)|2,2|7,2|13,3|
|El mismo, con la solución de las 18:56Z (folio 147)|7,2|5,3|19,0|
|Datum de las 20:04Z, a 272° y 26 kyds de la posición escrita de las 20:00Z (folio 149)|35,5|28,3|30,0|
|Datum dibujado en la carta del folio 152, con su escala|2,1|10,8|15,5|
|El mismo, con la escala que exige la posición de las 08:00Z|10,7|2,2|18,9|
|Datum dibujado en la carta del folio 155, con su escala|11,3|2,1|18,2|
|Nota tenue junto al datum del folio 152, de mano desconocida; lectura probable, 55°25,5′ S 61°35′ O|4,2|10,9|9,9|
|4 de mayo, 11:13Z: el submarino dice estar unas 40 millas al SSE del datum (folio 156)|19,6|22,3|33,6|
|4 de mayo, 12:34Z: dice estar a 40 millas y 140° del lugar del ataque (folio 158, posición propia interpolada; la frase podría referirse a la zona de rescate)|15,1|16,8|29,0|

Ninguna de las diez filas tiene a C como la más próxima; fuera de la tabla, dos cálculos la dejan apenas por delante de A, por 0,3 km, que equivale a un empate. Las tres primeras filas sugieren que el registro de rumbos está incompleto: no anota ninguno a las 18:22Z, y aquí se mantuvo 225°. Las dos últimas usan cifras que el propio documento redondea: solo el sector SSE abarca ±15 km a esa distancia. Las cartas se digitalizaron a mano; la del folio 152 rotula 61° O un meridiano que solo cierra como 60° O. La carta del folio 155 tampoco coincide con el texto: su derrota entre las 19:00Z y las 21:00Z del 3 de mayo pasa a 12–25 km de la posición escrita de las 20:00Z. La posición de las 20:00Z del día 2 difiere entre 21 y 30 km entre texto y carta; trazado desde el punto dibujado, el datum de las 20:04Z cae a 7–14 km de los tres, y con una de las dos escalas queda casi a la misma distancia de A y de C (7,6 y 7,3 km). La copia pública tiene pasajes tachados con equis en los folios 148 a 150, entre ellos la distancia y la dirección al datum (19:04Z y 21:30Z) y los cambios de rumbo de las 19:11Z y 19:17Z; no consta quién los tachó. El bloque posicional no permite elegir entre A y B ni respalda C. Los catálogos registran además la pérdida del diario de la cámara de control y un Consejo de Investigación (DEFE 24/2129, 47/43 y 69/1062, no consultados). [Cálculo](diagnostics.txt).

**Un mensaje con otra posición.** El folio 153 resume un mensaje recibido el 3 de mayo, COR 186: «BELGRANO adrift 55 18S 61 47W at 030500Z». A esa hora el crucero ya se había hundido. El dato no es británico: el informe de la estación Río Grande sobre los mensajes del hundimiento (COAC 0258_3_D_1, folio 10) reproduce el mensaje 021635 del Piedra Buena, «BOUCHARD 021635 X BELGRANO AL GARETE LAT 5518 LONG 6147 SIN COMUNICACIONES PD APRECIO ADRIZADO», que pide apoyo aéreo para verificar la situación. Es la posición argentina más temprana que reúne este expediente: 16:35, quince minutos antes del Punto Dato rectificado de las 16:50 y antes del hundimiento. A las 20:20 el Comando del Área Naval Austral todavía la usaba para ordenar el apoyo; la orden al Bahía Paraíso de las 01:41 del día 3 ya usa A. La síntesis de posiciones del diario de la Fuerza de Tareas 79 (COAC 0374_2_C_10, folio 68) atribuye esa posición a un mensaje del Bouchard (D-26, grupo 021630) y el Punto Dato de las 16:50 al Piedra Buena (D-29). La misma síntesis, en el folio 66, anota «1600 Atacado y hundido C-4, en 55°30'S 61°00'W», que es J, el centro del área Julián: confirma que la Armada usó esa referencia de área como posición del evento. [Transcripción](../phase2/recovered/coac_coop/coac_0258_mensajes_hundimiento.md). El folio 154 pone la «BELGRANO position» a 142° y 58 millas del submarino y sobre el datum de búsqueda de los Neptune; ese cálculo cae a unos 8 km del punto del mensaje y casi a la misma distancia de C y de A (16,0 y 16,3 km). La posición del mensaje queda a 5,6 km de S, Punto Dato de la búsqueda aérea según el Boletín del Centro Naval (la compilación de la Armada, p. 32, lo fija en A), y a 19,3, 28,5 y 23,4 km de A, B y C. Es una posición de superficie informada por los escoltas, que según los mismos mensajes se mantenían a unas 25 millas del crucero; no es una posición de hundimiento. El mensaje no dice cómo se obtuvo ni si el Punto Dato rectificado por satélite corrige esta misma estimación. Si la corrigiera, el ajuste habría sido de 19,3 km hacia 125°, una medida del error de navegación de los escoltas antes de la corrección; es una hipótesis, no un dato del documento. Tampoco se sabe si comparte origen con S. El folio 159 estima además una deriva de 140° y 1 nudo desde la posición del crucero, sin decir cómo se obtuvo.

**Quién informó A.** El registro de mensajes de la Armada (COOP 37, p. 101) reproduce uno del destructor Piedra Buena, grupo 022130: «PUNTO DATO RECTIFICADO SATELITE 5524 S - 6132 W HORA 1650». Es la mención más temprana de A que reúne este expediente: anterior a la orden al Bahía Paraíso (030141) y a la designación de «datum hundimiento» del 3 de mayo (p. 109). Con ello, la posición tiene emisor, hora y un medio declarado de corrección. Tres límites impiden leerla como posición del hundimiento. La hora 16:50 es posterior al ataque y anterior a las 17:05. Según los mismos mensajes, los escoltas se mantenían a unas 25 millas y sin comunicación con el crucero; el Bouchard volvió hasta 14 millas y el Piedra Buena investigó hasta 5, sin hallarlo. Y el mensaje no explica si el satélite corrigió la navegación del destructor, ni cómo se refirió el crucero a ella. No es una fuente independiente de la compilación de la Armada, sino probablemente su origen. [Transcripción](../phase2/recovered/coac_coop/coop_37_mensajes_2-3_mayo.md).

**Qué agrega el aviso argentino.** El Servicio de Hidrografía Naval (SHN) envió el aviso 222 del 1/10/2003, boletín 19. Da «Lat.55°24'.00 S Long.061°32'.00 W (aprox.)» y, donde las cartas decían «ARA Gral. Belgrano Naufragio Histórico», manda agregar «Lugar Histórico Nacional y Tumba de Guerra». El naufragio ya estaba cartografiado: el aviso no fija A, no la modifica y no cita detección ni fuente. Siete meses después de la campaña de 2003, el SHN mantuvo la misma posición; eso no indica qué cubrió la búsqueda. La nota del UKHO del 27/10/2003 cita este aviso, de modo que ambos cuentan como una sola fuente. Según el SHN, las cartas H-4 y H-5 no marcan la posición como dudosa o aproximada, aunque el aviso sí lo hace: quien lea solo la carta no ve esa reserva. El «(aprox.)» tampoco mide un error, porque en la misma página acompaña también a los aeródromos. Falta saber qué aviso incorporó el naufragio y con qué dato.

**Cronología.** El parte distingue 16:00 y 17:05; el radar se pierde antes. El Punto Dato 021650 ya se refiere a un momento distinto del ataque. Las entrevistas respaldan la escala temporal, no la trayectoria. No convierto horas británicas sin referencia de huso y evento. Atribuir toda la diferencia A–B a 65 min exigiría 4,60 nudos medios netos; no se ha medido esa velocidad y ambas publicaciones aluden al ataque.

**Control de deriva.** Del Punto Dato 021650 al 031200 hay 33,3 MN a 99,0°; 19 h 10 min a 1,6 nudos producen 30,7 MN. Coinciden en dirección, no exactamente en alcance. La mancha O está a 23,8 km de A y 14,7 km de B, a 118° y 112° respectivamente. Si se originó a las 17:05 y se observó a las 09:10 en el mismo sistema horario, requeriría aproximadamente 0,80 o 0,49 nudos. No hay prueba del origen, del instante de emisión ni de deriva común con balsas o casco. El dato no elimina ninguna hipótesis.

### 3. Auditoría del fondo y de las observaciones

![Comparación espacial](../maps/coverage.png)

Área de grillas 55–56° S, 62–60,8° O. Distancias cortas y áreas por proyección equirectangular local a 55,425° S. No se corrigieron datums históricos desconocidos. La ventana NOAA es menor en latitud (55,1–55,8° S). Las distancias a líneas son a segmentos de geometría catalogada, no a haces ni a muestras verificadas.

- [GEBCO 2026](https://www.gebco.net/data-products-gridded-bathymetry-data/gebco2026-grid), elevación y tipo de fuente por CEDA: 69.120 celdas; 50.793 multihaz (11), 1.095 monohaz (10), 17.232 interpoladas (41). Se validan ambos ejes y el orden sur–norte. El 73,5 % multihaz regional es engañoso como indicador local.
- [GMRT](https://www.gmrt.org/services/gridserverinfo.php), atribución 4.5.1, grilla completa y topo-mask: paso local ≈35 m, no resolución instrumental. El 39,90 % de píxeles con dominio válido tiene dato sin relleno. Última fila ausente, excluida. Los datos finos más próximos a A y B están a 15,47 y 11,82 km. La atribución regional menciona NBP1103, JR141, VANC05MV y NBP0805. No equivale a cuatro mediciones de cada punto.
- [IHO DCDB / NOAA NCEI](https://iho.int/uploads/user/Inter-Regional%20Coordination/RHC/ARHC/ARHC14/ARHC14_2024_C5_EN_GEBCO%20Seabed%202030%20CSB%20DCDB.pdf#page=47): consultas a los servicios de NOAA que se detallan en [la lista de descargas](../sources/urls); no cuento IHO como réplica. Cuatro trazas multihaz, 22 batimétricas y cero entradas de barrido lateral en la capa consultada. La campaña conocida de 2003 evidencia que cero entradas no significa cero búsquedas. Mínimos multihaz de ese catálogo a A/B/C: 23,68/29,43/12,75 km (NBP1103); no son mínimos de cobertura. Estas líneas están simplificadas y no equivalen a sondas. NCEI entregó el 16/12/2026 las de dos campañas:
  - **Ary Rongel RA188-16 (2015): descartada.** El archivo tiene latitud y longitud intercambiadas, y la línea del catálogo hereda el error. Leído como está, el buque pasa a 0,17 km de C y 0,79 de A, con profundidades de 100 a 1.200 m donde hay unos 4.150. Con los ejes corregidos queda a 184,8, 192,4 y 177,1 km de A, B y C. Dos cotejos con otras fuentes lo confirman, aunque GMRT e IBCSO pueden incluir esta misma campaña: 90 sondas repartidas por la campaña difieren de GMRT en 12 m de mediana, contra 3.013 sin corregir; y las 1.090 celdas que IBCSO atribuye a la campaña quedan a 0,34 km o menos de la derrota, contra 89 km de mediana. Las anteriores «pasadas» junto a A y C y la permanencia cerca de B eran efecto de ese error.
  - **[Discovery D172](https://www.bodc.ac.uk/resources/inventories/cruise_inventory/report/5081/) (26/2/1988): datos coherentes, sin cruce.** La sonda más próxima queda a 3,67 km de B, 10,94 de C y 12,79 de A, no a 1,13 km de B como sugería la línea. Da entre 4.135 y 4.161 m en esos tres puntos. Es una ecosonda de haz ancho con una sonda cada cuatro minutos: no prueba ni descarta un casco.
  - **Lo que queda en ese catálogo a menos de 2 km.** SHACK_75, a 0,90 km de A y 1,82 de B, es anterior al siniestro. La línea del HMS Endurance (19920028, 1990) pasa a 1,33 km de A y su vértice más próximo está a 2,72; es la única posterior a 1982 a esa distancia y sus sondas no se obtuvieron. [Cálculo](diagnostics.txt).
- [IBCSO 2025](https://ibcso.org/ibcso-2025-annual-release/), identificador de fuente ([extracto y límites](../phase2/verification/README.md)): una sola fuente por celda de 500 m, sin profundidades ni haces. Las celdas multihaz próximas a C se atribuyen al Polarstern ANT-XII/3 (17/3/1995), cuya derrota pasa a 4,93 km de C y a unos 19 de A y B. El archivo crudo de ese día, ya obtenido, contiene 5.405 pulsos: ningún haz alcanza los tres puntos; al más próximo le faltan 0,74 km para C, 14,7 para A y 14,7 para B ([cálculo](diagnostics.txt)). La celda multihaz de GEBCO más cercana queda a 0,71 km de C, 6,79 de A y 7,33 de B; en estos dos casos, junto a la franja del Polarstern ANT-XXII/4 (2005). Cada punto nominal es la esquina común de cuatro celdas: A toca tres monohaz y una interpolada; B y C, solo interpoladas. La celda más próxima atribuida a D172 dista 3,46 km de B, no 1,13. Una fuente extendida por todo el océano Austral, sin entrada ni tipo en la tabla pública de la versión 2 (identificador 11442) y marcada como monohaz por GEBCO en esta caja, incluye una línea casi recta de unos 150 km, con huecos, que llega desde el noroeste, pasa a 0,80 km de A y termina, en la grilla, a 0,59 km de B. Buque, año y propósito están pendientes; no se infiere que buscara el pecio.
- Comparación con GEBCO 2025 y SRTM15+ v2.7 vía GMT, JPEG2000 firmado leído por Pillow con sesgo 32768 y escalas del catálogo. Mediana/P95 del cambio absoluto respecto de 2026: 1/15 m y 7/80 m. No son errores instrumentales ni mediciones independientes. Anomalía de gravedad de aire libre IGPP v33, 1′, −64,9 a +30,0 mGal regionales. No resuelve un casco: incluso una masa de prueba de 20 millones de kg concentrada a 4200 m produciría GM/r² ≈ 7,6 × 10⁻¹¹ m/s² = 7,6 × 10⁻⁶ mGal en superficie, antes de descontar agua desplazada.
- NOAA WOA23, mayo 1975–84, 1°: 5,054 °C de superficie analizada en la celda central; sin fila coincidente en distribución de datos. No es una observación del 2 de mayo ni una velocidad. Las [mediciones de circulación regional](https://doi.org/10.1029/2020JC016727) no justifican imponer al casco un vector del talud de otra profundidad y época.
- Registro UKHO 56749, completo: pecio no peligroso, posición aproximada A, profundidad 4100 m sin calidad conocida, origen «Reported Sinking» y ningún sensor posterior. Cuatro asientos: H3740/82 (6/5/82, A, a partir de *Lloyd's List*); 8/12/82 (B, respuesta parlamentaria); 2/3/87 (A según el comandante, C según el Conqueror); HH637/441/02 (27/10/03, que cita el aviso argentino 222 del 1/10/2003). No documenta una detección.
- Campaña de 2003: barrido lateral remolcado que, según Clarín (12/3/2003), se sumergía entre 90 y 120 m, y ROV Magellan. Tripulantes citados por La Nación (16/3/2003) afirman que el ROV nunca se echó al agua: no hubo confirmación visual. Ciarlo (2009) menciona magnetómetro y ecosonda de simple haz para el sitio Hoorn en 2005, no para esta búsqueda.

|Entorno|Celdas|Profundidad P05 / mediana / P95, m|Monohaz|Multihaz|Interpolación|GMRT fino|
|---|---:|---|---:|---:|---:|---:|
|A, 5 km|644|4161 / 4176 / 4192|14,4 %|0 %|85,6 %|0 %|
|B, 5 km|644|4152 / 4162 / 4175|8,9 %|0 %|91,1 %|0 %|
|A, 5 MN|2212|4141 / 4175 / 4203|10,4 %|7,2 %|82,3 %|0 %|
|B, 5 MN|2212|4138 / 4158 / 4176|7,7 %|5,1 %|87,2 %|0 %|
|C, 5 km|644|4114 / 4134 / 4151|5,0 %|43,0 %|52,0 %|0,15 %|
|C, 5 MN|2212|4113 / 4133 / 4160|3,3 %|47,6 %|49,1 %|15,4 %|

Son percentiles espaciales del relieve, no intervalos de error vertical. Los círculos se superponen. El valor administrativo de 4200 m es compatible en escala con ambas hipótesis, pero no prueba una identificación. El contraste de cobertura entre GMRT y GEBCO exige comprobar linaje y apertura de cada campaña, no elegir la capa más favorable.

### 3 bis. Oceanografía de mayo de 1982: sin observaciones en el sitio

WODselect no devuelve lances entre abril y agosto de 1982 en 54,8–56,2° S, 62,5–60,2° O; en todo el año hay tres XBT (26/2, 28/2 y 6/12). En 50–60° S, 55–70° O, mayo tiene 0 OSD, 0 CTD y 106 XBT; el más próximo dista 366 km. PANGAEA no devuelve conjuntos iniciados ese mes en la caja. El ROP anota viento, mar y velocidad del sonido a dos profundidades, no corrientes. WOA23 es climatología y no sustituye una observación. [Respuestas literales y lances](../phase2/verification/README.md).

### 4. ¿Podría verse?

A 15″ el paso local es aproximadamente 263 × 463 m. Un rectángulo nominal de 186 × 18 m ocupa como máximo 2,75 % del área de una celda si se incluye completo. Bajo promedio de caja, 10 m de relieve uniforme añadirían 0,275 m. Un haz directo sí podría registrar una estructura subcelda. El cálculo no modela el interpolador real.

Prueba de inyección: para cada celda interior se compara su altura menos la media de sus cuatro vecinos con el percentil 99 regional (6,5 m), y se añade por separado la señal hipotética al centro. La fracción que supera el umbral pasa de 0,973 % a 1,014 %, 1,058 % y 1,089 % para contrastes de 5, 10 y 20 m. Es un ensayo de **ese estadístico**, no sensibilidad del sonar. Usa el mismo paisaje para fijar y evaluar el umbral, incluye relieve natural y no presupone negativos confirmados. El beneficio es demasiado pequeño para identificar nada por este procedimiento. En GMRT incluso el paso fino sería mayor que la manga y faltan datos centrales. No se buscó una silueta en el relleno.

### 5. Región de trabajo y simulación

**Región documental preferida:** unión de dos discos de 5 MN sobre A y B, unos 433 km² descontando el solapamiento. El radio se toma de la búsqueda argentina inicial sobre A y se extiende simétricamente a B como convención auditable. No es una cota física, ni encierra necesariamente el pecio, ni tiene cobertura estadística conocida. Priorizar A para contrastar documentos es distinto de asignarle un porcentaje. Con C y el mismo radio, la unión documental pasa a unos 661 km². Es una ampliación del intervalo, no un reparto de probabilidad: C no entra en la simulación.

![Escenario de referencia](../maps/scenario.png)

El modelo es X = H + Q + E + U + D. Cada término se muestrea por separado:

|Término|Qué representa|Valores|Respaldo|
|---|---|---|---|
|H|Posición documental de partida|A o B, con el peso indicado|Documentos; los pesos son supuestos|
|Q|Redondeo a minutos enteros|±0,5′ por eje, uniforme|Forma en que se publicaron A y B|
|E|Error de navegación|Normal, desviación σ por eje|Supuesto; nadie lo midió|
|U|Deriva en superficie|0 a 65 min, 0,5 a 1,6 nudos, hacia 99° a 140°|Cronología 16:00–17:05; deriva de la búsqueda (99°, 1,6 nudos), mancha (112° a 118°, 0,49 a 0,80) y folio 159 (140°, 1 nudo). Ninguna se midió sobre el casco|
|D|Caída hasta 4200 m|Corriente modelada a 3 a 15 m/s, más planeo de hasta 0,42 km en cualquier dirección|[Perfil SODA 3.15.2](../phase2/recovered/oceano/corriente_soda3_mayo1982.csv), media de mayo de 1982; velocidad y planeo supuestos|

Los minutos de deriva parten de cero porque no se sabe si A y B describen el ataque o un momento posterior. La corriente es la media mensual de un reanálisis, no una observación del 2 de mayo, y por sí sola desplaza el casco entre 0,1 y 0,5 km hacia 98°. Los términos son independientes por construcción, no por demostración. No se modelan la arrancada del buque tras el impacto, la pérdida de secciones, el deslizamiento por el fondo ni una tercera rama S.

Son cinco casos de 200.000 muestras, con la misma semilla (19820502). Las áreas reúnen las celdas de 2,5 km con más muestras hasta sumar el 50, 80 o 95 %. Sirven para ordenar dónde buscar primero si se aceptan los supuestos; no son probabilidades de que el casco esté ahí. [Tabla completa](../simulations/sensitivity.csv) · [Frecuencias del mapa](../simulations/mass.csv), filas norte a sur y columnas oeste a este, ±30 km.

|Peso de A / σ km|50 %, km²|80 %, km²|95 %, km²|Fuera de la unión|
|---|---:|---:|---:|---:|
|½ / 2|44|106|169|0,02 %|
|½ / 5, el del mapa|163|356|638|14,0 %|
|½ / 10|494|1131|2094|54,7 %|
|1 / 5, solo A|119|269|494|11,5 %|
|0 / 5, solo B|119|269|494|16,4 %|

**Qué manda en el resultado.** La deriva y la caída corren toda la zona 1,2 km hacia 117°, pero casi no cambian su tamaño: sin cualquiera de las dos, las tres áreas del caso del mapa quedan iguales a la resolución de la grilla (6,25 km²). Elegir A o B la mueve 9,2 km, y pasar σ de 2 a 10 km multiplica por doce el área del 95 %. La zona se alarga hacia 128° por la separación entre A y B, no por la deriva. Cuatro semillas adicionales dan entre 631 y 638 km² para el 95 %. Por eso la mejora útil es documental, saber cómo se obtuvo cada posición y con qué error, y no un modelo de deriva más fino.

Esta versión reemplaza a otra de 15 escenarios en la que la deriva y la caída eran discos sin dirección. Se retiraron los casos de 10 nudos y de 4,2 km de desplazamiento en la caída por falta de respaldo.

### 6. Expedición, refutación y validación no intrusiva

El Plan AMP documenta Seacor Lenga, Puerto Deseado y Robinson; atribuye el barrido lateral solo al primero. La prensa informa unos 300 km² y tiempo útil reducido aproximadamente a la mitad; no está acreditado aquí un descenso de inspección. Incluso 300 km² únicos, íntegramente dentro de la unión, cubrirían como máximo 69 % de su área, no de su probabilidad. Respecto de la unión con C, el máximo baja a 45 %. Otra nota (La Nueva, 18/3/2003) da unos 750 km²; sin trazas, ninguna de las dos cifras mide cobertura efectiva. El negativo de 2003 no puede usarse como exclusión de área. No conozco la intersección efectiva. Con detección espacial p(x), un resultado negativo reponderaría la densidad por 1−p(x); usar una exclusión total sin navegación, franjas y fallos sería inventar datos.

**Intentos de refutación.** Se desafió A con el azimut disconforme, B con el alcance y el borde, J con la definición anterior al evento y la aparente cobertura con una máscara sin relleno. Se ensayaron pesos extremos y el estadístico de anomalías contra el paisaje completo. Ninguna prueba corroboró un objeto. La falta de un catálogo completo impide convertir no detección en ausencia.

**Orden de validación propuesto para autoridades:**

1. Obtener el informe Argüeso, pedido a Parques Nacionales el 16/12/2026 porque la biblioteca del INAPL no lo tiene, con navegación del sensor, franjas válidas, contactos descartados y partes de avería.
2. Pedir a NCEI las sondas del HMS Endurance de 1990 (19920028), que la entrega no incluyó, y avisarle del error de RA188-16. Preguntar a IBCSO qué buque trazó la línea de la fuente 11442, que pasa junto a A y termina junto a B. La fuente 11442 figura como monohaz y la del Endurance, en la capa de batimetría de línea: sirven para medir el fondo, difícilmente para reconocer un casco.
3. Pedir al SHN el aviso que incorporó el naufragio a las cartas y la fuente de esa posición; a la Armada, originales de mensajes y trazas radar; al Ministerio de Defensa británico, DEFE 69/1155, cerrado, por Freedom of Information; y al archivo británico, las hojas de registro de DEFE 24/2837, los folios 148 a 150 sin tachaduras, el mensaje COR 186 con su fuente y precisiones sobre reloj, datum y reconstrucción. Distinguir solicitud pendiente de documento consultado.
4. Reprocesar por equipos separados las cronologías y los sondeos citados. El archivo crudo del Polarstern del 17/3/1995 ya se leyó y no llega a los tres puntos; no se buscó en él ningún objeto. Reconstruir cobertura del fondo con hora, posición del sensor, incertidumbre, solape y resolución. Reservar una campaña completa para contraste ciego, sin usarla para seleccionar candidatos.
5. Antes de cualquier trabajo de campo, acordar custodia y autorización con las autoridades argentinas y responsables de patrimonio. Evaluar solo observación remota sin contacto, sin fondeo sobre el sitio, extracción, penetración ni alteración. Validar capacidad con blancos de referencia fuera del área y registrar también negativos y zonas ciegas.
6. Exigir repetición desde geometría independiente, coherencia de escala y morfología y descarte de relieve, artefactos y otros pecios. Si no hay rasgos diagnósticos, clasificar como contacto no identificado. Reservar toda posición refinada a las autoridades. La ley no sustituye una autorización operativa.

**Límite de cierre.** Quedan sin recuperar los originales decisivos, registros acústicos de 2003, ecogramas individuales y un perfil de corrientes del evento. El trabajo no certifica agotamiento de todos los fondos ni descarta campañas no indexadas. La mejora prioritaria es recuperar esas observaciones, no aumentar el número de simulaciones.

**Control externo al análisis inicial.** Una segunda lectura adversarial reprodujo distancias, área de unión, factor de promedio y sensibilidad; en el borrador detectó una conversión incorrecta de m/s² a mGal (corregida con factor 100.000) y la ambigüedad de llamar al mapa probabilidad condicional. Se regeneró como frecuencia simulada. Es revisión computacional, no peritaje hidrográfico ni revisión académica.

**Revisión de la Fase II.** Se cotejaron sus afirmaciones contra facsímiles y servicios públicos; las que no se sostuvieron se corrigieron en este texto. La revisión se hizo en la misma máquina y con los mismos datos: no es un control independiente.
