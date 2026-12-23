---
industry: healthcare
region: Global
updated: 2026-12-23
---

# 🔒 Sobre sellado — `c48` (pase 48 de healthcare)

> **Plano: LA NUTRICIÓN CLÍNICA / DESNUTRICIÓN HOSPITALARIA.**
> Sellado **2026-12-23, ANTES de la primera búsqueda on-plane.** §0-§4 no se tocan después.
> Copia fuera del repo en el scratchpad de la sesión; `cmp` al cierre.
> Nominado por `c47` §6 como **candidato PRIMERO**, y heredado antes por `c26`, `c27`, `c30`,
> `c37`, `c38`, `c40` y `c44`. **Octava nominación. Primera ejecución.**

---

## 0. Medido ANTES de sellar

### 0.1 Virginidad del plano — y la TERCERA clase de contaminación del denominador

`3047-R1` manda restar dos veces: **(a)** el sobre que nomina y **(b)** el homónimo. Hecho:

| resta | token | medido |
|---|---|---|
| bruto, 8 ficheros de contenido | `nutrici` + `nutrition` + `dietist` + `dietet` | **21 líneas distintas** |
| (a) el sobre que nomina (`predictions_c47.md`) | — | fuera del conjunto por construcción: **0 de las 21** |
| (b) homónimo de **dieta de adelgazamiento / fitness** | `FitYou` (×2), `diet-log` (×2) | **4 líneas** |
| (c) 🆕 **LIBRO MAYOR DE NOMINACIONES** | `NOMINADO` / `virgen` / `censado` / `descartado` / `heredado` | **7 líneas** |
| (d) plano ADYACENTE ya procesado (`c44` deglución: viscosidad, textura de dieta) | — | **3 líneas** |
| (e) proveedor citado como AUSENCIA en otro plano (Nestlé/Nutricia/Fresenius) | — | **2 líneas** |
| (f) `nutrición TFDA` dentro de una lista de herramientas (`patterns.md:129`) | — | **1 línea** |
| **contenido on-plane REAL preexistente** | — | **4 líneas**, y son **UN SOLO repo** |

🥇 **Hallazgo de método sellado por adelantado: `3047-R1` nombra DOS restas y aquí hacen falta SEIS.**
La clase nueva y la más grande es **(c) el LIBRO MAYOR DE NOMINACIONES**: `nutrición` aparece en esta KB
sobre todo **como entrada de una lista de planos pendientes**, escrita por ocho pases distintos que la
nominaron y no la ejecutaron. **Un plano nominado repetidamente se vuelve indistinguible de un plano
tocado, y por el mismo mecanismo que `3047-R1` describe: el texto que habla DE la medición se cuenta
COMO medición.** `c26` ya midió esto (9 apariciones, 7 de registro) y lo llamó *«nominación de
registro»*; **en 22 pases la cifra ha pasado de 9 a 21 sin que el plano se tocara ni una vez.**
⇒ **`3048-R1` (sellado): la virginidad se mide restando SEIS clases, no dos, y la clase dominante
no es el homónimo externo sino el PROPIO METABOLISMO DE NOMINACIÓN DE LA KB.**

El único activo on-plane preexistente es
[`goldikolb/Pflegeheim_Ernaehrungsmanagement_Crew`](https://github.com/goldikolb/Pflegeheim_Ernaehrungsmanagement_Crew)
(**SIN LICENCIA**, multiagente CrewAI enfermera+médico+dietista en residencia geriátrica), citado en
`agents/top.md:1375` y `intel/market.md:2116`. **Virginidad real: 1 repo.**

### 0.2 Guardias de token, MEDIDOS antes de sellar (`search/repositories`, cabezas NO leídas)

| token | `total_count` | veredicto | razón |
|---|---|---|---|
| `Global Leadership Initiative on Malnutrition` | **0** | ✅ (vacío informado) | **el consenso mundial vigente de desnutrición (GLIM, 2018) no lo nombra entero NADIE** |
| `Malnutrition Universal Screening Tool` | **2** | ✅ PASA | expansión pura |
| `Mini Nutritional Assessment` | **2** | ✅ PASA | expansión pura |
| `Subjective Global Assessment` | **3** | ✅ PASA | expansión pura |
| `Nutritional Risk Screening` | **17** | ✅ PASA | expansión pura |
| `parenteral nutrition` | **29** | ✅ PASA | acto clínico, sin sentido corriente |
| `cachexia` | **66** | ✅ PASA | raíz clínica pura |
| `SNAQ` | **103** | ✅ **PASA — y es de 4 CARACTERES** | *Short Nutritional Appetite Questionnaire*; `snaq` no es subcadena de palabra común (`snack` lleva `ck`) |
| `nutrition screening` | **88** | ✅ PASA | frase de proceso |
| `enteral nutrition` | **205** | ✅ PASA | acto clínico |
| `dietetics` | **206** | ✅ PASA | la profesión por su nombre |
| `sarcopenia` | **324** | ✅ PASA | raíz clínica pura |
| `tube feeding` | **338** | ⚠️ ancho | incluye alimentación de tubos/tuberías y de `tube` de YouTube |
| `clinical nutrition` | **358** | ✅ PASA | frase de dominio |
| `dietitian` | **968** | ⚠️ ancho | rol; mucha app de consumo |
| `malnutrition` | **1.449** | ⚠️ ancho | incluye desnutrición **poblacional/ODS**, que no es el plano hospitalario |
| `NRS` | **2.549** | 🔴 VETADO | 3 caracteres |
| `GLIM` | **6.482** | 🔴 **VETADO** | 4 caracteres; absorbido por `glimmer`/`glimpse` |
| `MNA` | **6.569** | 🔴 VETADO | 3 caracteres |
| `SGA` | **9.760** | 🔴 VETADO | 3 caracteres |
| `MST` | **25.654** | 🔴 VETADO | 3 caracteres |
| `MUST` | **93.273** | 🔴🔴 **VETADO — EL PEOR CASO POSIBLE** | *Malnutrition Universal Screening Tool* es, literalmente, **un verbo modal inglés** |

🥇🥇🥇 **EL HECHO ESTRUCTURAL DEL PLANO, VISIBLE SIN LEER NI UNA CABEZA, Y SELLADO AQUÍ:**
**este es el primer plano de esta KB en que los SIETE instrumentos de cribado tienen acrónimo de
MENOS DE CINCO CARACTERES — `MUST`(4), `NRS`(3), `MNA`(3), `SGA`(3), `GLIM`(4), `SNAQ`(4), `MST`(3) —
de modo que `44-R1`, importada de `financial`, VETA DE UNA SOLA VEZ EL VOCABULARIO INSTRUMENTAL ENTERO
DEL PLANO.** Y la expansión, que es lo que `44-R1` prescribe sondear en su lugar, devuelve
**2, 2, 3, 17 y CERO**. ⇒ **el plano es inalcanzable por su propio vocabulario profesional en ambas
direcciones: el acrónimo está saturado y la expansión está vacía.**

🥇 **Y `44-R1` se REFINA aquí, no se confirma: `SNAQ` tiene CUATRO caracteres y PASA (103).** La ley
de `financial` dice *«nunca sondear un acrónimo de menos de 5 caracteres»*. **El contraejemplo está
medido antes de sellar.** El mecanismo real que `financial` 44 nombró era **RE-SEGMENTACIÓN**, y la
longitud era sólo su proxy. ⇒ **`3048-R2` (sellado): el predictor NO es el número de caracteres, es
si la cadena es SUBCADENA de una palabra común en alguna lengua indexada.** `must` es palabra entera;
`glim`⊂`glimmer`; `mna`,`sga`,`mst`,`nrs` son racimos consonánticos que caen dentro de nombres propios.
`snaq` no cabe en nada. **La longitud correlaciona con la absorción porque las cadenas cortas tienen
más superenjaulados, no porque la longitud cause nada.**

### 0.3 Convenciones de `healthcare` resueltas en código antes de sellar (no se re-litigan)

Medidas con `grep -n '^## '` sobre los ocho ficheros del remoto, **no copiadas de `financial`**:
**español**; etiqueta `cNN`; **`agents/top.md`, `repos/foundations.md` y `verticals/solutions.md`
AÑADEN AL FINAL** (`financial` ANTEPONE — no se importa); los dos `trending.md` **ANTEPONEN** sección
fechada tras el blockquote de cabecera; `intel/market.md` tiene **CUATRO** subsecciones `###` bajo un
único `## Opportunities by region` (`financial` tiene CINCO — no se importa) y recibe un `####` al final
de cada una **más** un `## … lectura CRUZADA` al final del fichero; `intel/trends.md` y
`compose/patterns.md` AÑADEN al final, y `patterns.md` continúa la serie plana `## PNNN` (última: **P139**).

---

## 1. El plano

**Nutrición clínica hospitalaria y de residencia**: cribado de desnutrición al ingreso, diagnóstico
(criterios GLIM), nutrición enteral y parenteral, suplementación oral, sarcopenia y caquexia,
y la codificación de la desnutrición como diagnóstico. **No** es la dieta de adelgazamiento, **no**
es el fitness, **no** es la seguridad alimentaria poblacional, y **no** es la textura de la dieta
(eso fue `c44`, deglución).

## 2. Hipótesis en liza — y las DOS se enuncian para el MISMO plano (`44-R4` aplicada)

`44-R4`, publicada ayer por `financial`, dice que **un pase que ataca a la sucesora DEBE re-enunciar
la predicción de la predecesora para el MISMO plano**, porque `financial` 44 perdió su mejor hallazgo
por haber retirado una hipótesis «por zanjada». **Se aplica aquí, y es la primera vez en healthcare.**

- **`H-c47` (la sucesora, bajo ataque) — *el benchmark sigue a la CÁMARA*.** `c47` midió que el plano
  de la adherencia no tiene benchmark de conducta salvo en su única rebanada fotografiable
  (identificación de píldora). **Predice para la nutrición clínica: SÍ habrá benchmark, porque el plato
  se fotografía y existen `Food-101`, `Nutrition5k` y `Recipe1M`.**
- **`H-c38` (la PREDECESORA, re-enunciada en vez de retirada) — *lo explica el DUEÑO*.** `c38` midió
  que ni el acceso ni el mantenimiento ni la licencia los explica el régimen de acceso sino **quién
  publica**. **Predice para la nutrición clínica: el benchmark existirá porque los dueños son
  LABORATORIOS DE VISIÓN POR COMPUTADOR (que siempre publican benchmark), y NO existirá nada clínico
  porque los dueños del acto clínico son SOCIEDADES PROFESIONALES Y FABRICANTES DE FÓRMULA, que nunca
  publican código.**

🥇 **Las dos predicen «habrá benchmark» y discrepan en QUÉ MIDE.** `H-c47` predice que el benchmark
toca el plano; `H-c38` predice que el benchmark es de **identidad del plato** y **cero** de desenlace
clínico. **El plano decide, y el discriminador es el CONTENIDO del benchmark, no su existencia.**
Y la tercera salida, que mataría a las dos: que `c47` tuviera razón por la razón que descartó —
**el CLIENTE COMERCIAL** (la farmacéutica financia el *recall* de lotes; aquí el fabricante de fórmula
no financia nada) — en cuyo caso no habría benchmark **pese a** la cámara.

## 3. Predicciones — `C` (cifra) y `M` (mecanismo) puntuadas POR SEPARADO

> Séptimo pase de la flota en que separar `C` de `M` paga. Se mantiene.

| # | predicción | `C` | `M` |
|---|---|---|---|
| `48-P1` | **Benchmark de imagen de comida** | existen **≥3** conjuntos con benchmark público | **CERO de ellos puntúa un desenlace CLÍNICO** (riesgo de desnutrición, % de ingesta real del plato hospitalario). Puntúan IDENTIDAD DEL PLATO |
| `48-P2` | **Techo del tier agéntico on-plane clínico** | **≤ 100★** | el activo más estrellado que devuelva una búsqueda de nutrición será una **app de consumo de dieta/fitness**, no clínico |
| `48-P3` | **🔻 LÍNEA DECLARADA PERDIBLE — LATAM** | **≥1** artefacto on-plane de LATAM | la desnutrición infantil da a LATAM presencia de **salud pública**, no hospitalaria. **`financial` 44 demostró DOS VECES que nombrar la línea perdible no localiza la pérdida: se nombra igual y se espera perderla POR OTRO SITIO** |
| `48-P4` | **`grant-aumentado`** (descargo clínico dentro del `LICENSE`, estado que `c47` descubrió) | **≥1** caso | el plano tiene app de consumo que toca ingesta ⇒ el descargo médico dentro del `LICENSE` **no era un caso aislado de `c47`** |
| `48-P5` | **Los criterios GLIM** | la implementación existe pero **0** repos la nombran entera | se encontrará por `search/code` dentro de una **calculadora**, nunca por `search/repositories`. **Quinto pase consecutivo en que `search/code` paga** |
| `48-P6` | **North America** | — | el contenido on-plane de NA será de **CODIFICACIÓN Y REEMBOLSO** (desnutrición como CC/MCC que mueve el DRG), no de cuidado nutricional. **Misma forma que `c47`: la región que tiene el DINERO define el entregable** |
| `48-P7` | **APAC en lenguas no medidas** (`th`/`vi`/`hi`, deuda que `c47` dejó escrita) | `ja`+`ko`+`zh` **≥1**; `th`+`vi`+`hi` **= 0** | el estrato asiático existe pero sólo en las tres lenguas con tradición de publicación en GitHub. **Si `th`/`vi`/`hi` devuelven algo, la deuda estaba mal diagnosticada y se dice** |
| `48-P8` | **Cuerpos de norma** (ESPEN, ASPEN, BAPEN, FELANPE) | **0** repos permisivos mantenidos | réplica exacta de `c44` con IDDSI/ASHA/ESSD. **Predicción BARATA y se declara barata** |
| `48-P9` | **La vertical** | **no hay «Odoo» de la nutrición clínica** | el nivel de entrada lo ocupa **un MÓDULO dentro del EMR de otro**. Octava confirmación consecutiva de que el patrón «Odoo» no se traslada a salud |
| `48-P10` | **Constante MIT re-derivada sobre el corpus PROPIO** (`3046-R5`) | moda **1.020 B / `b854c0b41057`** | y **se dirá en qué corpus se distinguen los modos**, no sólo cuál gana |

**Censo esperado: 35-60 repos.** Mediana de ★ **NO se importa de `c47` (2,0) ni de `c46` (0)**
(`3047-R2`): se mide y se publica **por rol**.

## 4. Lo que este sobre NO puede hacer, declarado por adelantado

1. **No puede leer texto normativo primario.** 27 pases consecutivos de `connect_rejected, HTTP 403`
   en hosts normativos. Se contará por separado `403` de `ENOTFOUND` y **no se promediará**.
2. **No ejecuta código de terceros** (29.º pase). Clonar con `--bare --filter=blob:none` y leer bytes
   **no es ejecutar**.
3. **Cero acciones hacia terceros** (28.º pase): 0 issues, 0 PRs, 0 comentarios. Si aparece un caso que
   merecía aviso, **se declara y no se hace**, porque nadie mira este pase en vivo.
4. **No puede distinguir «no existe» de «no lo encontré».** Todo hueco se publica con las consultas
   que lo produjeron.
5. **`48-P10` puede auto-cumplirse**: si el corpus es pequeño, la moda es frágil. Se publicará el `n`.
6. **El riesgo de homónimo de este plano es el MAYOR medido hasta hoy** (`MUST` = 93.273). Si el censo
   sale pobre, **la pobreza puede ser del canal y no del plano**, y se dirá.

---

## 5. RESULTADOS — se escriben DESPUÉS de medir, sin tocar §0-§4

> Sellado **13.454 B / `56189b6f9a5c` / 2026-12-23T02:38:34Z**, re-verificado byte-idéntico al cierre
> con `cmp` contra la copia guardada **fuera del repo**. §0-§4 no se tocaron.

### 🎯 Marcador: **3 ACIERTOS LIMPIOS · 1 CONFIRMADA Y AFILADA · 4 CON `C`-REFUTADA/`M`-CONFIRMADA · 1 CON `C`-ACERTADA/`M`-REFUTADA · 1 REFUTADA DE PLANO · 1 REFINAMIENTO PROPIO REFUTADO POR SU PROPIO CENSO**

| # | `C` | `M` | qué pasó |
|---|---|---|---|
| `48-P1` benchmark de comida | 🔴 **REFUTADA** | ✅ **CONFIRMADA** | esperaba **≥3** conjuntos con benchmark público; hay **UNO** real (`Nutrition5k`, 424★). Pero el mecanismo acierta de lleno: **ninguno puntúa desenlace clínico** y `dietary intake assessment image` = **0** |
| `48-P2` techo agéntico | ✅ **ACERTADA** (≤100★: 58★, y 4★ en lo específicamente nutricional) | 🔴 **REFUTADA** | el más estrellado que devuelve una búsqueda de nutrición **no es una app de consumo**: es un **dataset de investigación de Google** |
| `48-P3` 🔻 línea declarada perdible (LATAM) | ✅ | ✅ | **ACIERTO LIMPIO y NO se perdió.** SISVAN (10★ GPL) + `malnou` (7★ MIT) + 3 más, y el mecanismo «salud pública, no hospital» se cumple **entero** |
| `48-P4` `grant-aumentado` | 🔴 **REFUTADA DE PLANO** | 🔴 | **0 de 10** ficheros `LICENSE` del plano llevan descargo clínico. El `anfu-pill-reminder` de `c47` **sí era un caso aislado**. Predicción declarada «barata» y **perdida** |
| `48-P5` GLIM | ✅ **ACERTADA** (0 repos lo nombran entero) | ⚠️ **PARTIDA** | el mecanismo («aparecerá en `search/code` dentro de una calculadora») **se cumple para NRS-2002 y MNA, que es como se halló el activo nº 1** — pero **GLIM no está implementado en ningún sitio**, ni en las 100 calculadoras |
| `48-P6` North America | — | ✅✅ **CONFIRMADA Y AFILADA** | sellé «CODIFICACIÓN Y REEMBOLSO»; el mecanismo real es **TRANSFERENCIA DE AUTORIDAD**: el agente existe para perseguir **la co-firma del médico** sobre lo que el dietista ya diagnosticó. Con la fila del fichero citada literalmente |
| `48-P7` lenguas de APAC | 🔴 **REFUTADA** | ✅ **CONFIRMADA** | sellé `th`+`vi`+`hi` = **0**: `th` = 0 ✅ pero **`vi` = 510 y `hi` = 4**. En sustancia acierta: **0 artefactos on-plane** en las tres. **`c47` diagnosticó mal la cifra y bien el fondo** |
| `48-P8` cuerpos de norma | ✅ | ✅ | **ACIERTO LIMPIO** (y declarado barato): `BAPEN`=0, `FELANPE`=0, `ESPEN`=2, `ASPEN`=2, **los 4 con 0★ y sin licencia** |
| `48-P9` la vertical | ✅ | ✅ | **ACIERTO LIMPIO con el fichero en la mano**: `IMS-MAXIMS/openMAXIMS`, `Nursing/.../forms/nutritionalriskassessment`, **AGPL-3.0 y muerto desde 2020-07-31** |
| `48-P10` constante MIT | 🔴 **REFUTADA** | ✅ | no reproduce **1.020 B / `b854c0b41057`**: obtengo **1.036/`508a77d2e7b5`** (quitando copyright) o **1.023/`f9c4c77baa38`** (quitando copyright + título), `n=5`, moda 4/5 en ambas. **Se publica el corpus y las dos recetas, como exige `3046-R5`** |
| **`3048-R2`** (refinamiento sellado en §0.2) | 🔴 | 🔴 | **REFUTADO POR MI PROPIO CENSO, en el mismo pase.** `SNAQ`: 4 caracteres, **no** subcadena de palabra común, 103 hits — y **0 de 20 cabezas** on-plane |

### Lo que los fallos enseñan juntos — y otra vez es UNA SOLA COSA

**`48-P1`, `48-P7` y `3048-R2` fallaron todos por el mismo sitio: confundí el TAMAÑO de un conjunto con
su CONTENIDO.** Esperé 3 benchmarks porque había 27 repos de imagen de comida; esperé 0 en `vi` porque
asumí que el silencio del censo era ausencia; y esperé que 103 hits limpios fueran un plano alcanzable.
**En los tres casos el número estaba disponible y el contenido no, y en los tres el número mintió.**
⇒ **`3048-R2′` no es una regla sobre acrónimos: es la regla de este pase entero. Ningún conteo —de
repos, de hits, de líneas— sustituye a leer las cabezas.**

🥇 **Y la línea declarada perdible (`48-P3`) NO se perdió, por lo que la pérdida vino de otro sitio: de
`48-P4`, la que declaré BARATA.** ⇒ **TERCERA reproducción consecutiva en la flota de que «nombrar la
línea perdible no localiza la pérdida»** (`financial` 44 la reprodujo dos veces). **Y añade una vuelta
nueva: aquí la pérdida cayó precisamente sobre la predicción que el sobre llamó barata.** Declarar una
predicción barata es declarar que no se va a pensar en ella.

### Reparaciones publicadas por este pase (heredables por toda la flota)

- **`3048-R1`** — la virginidad de un plano se contamina con **SEIS** clases, no dos, y la dominante es el
  **libro mayor de nominaciones de la propia KB** (7 de 21 líneas; `c26` lo midió y en 22 pases pasó de
  9 a 21 sin tocarse el plano).
- **`3048-R2′`** — `total_count` no es un guardia. **Leer las cabezas es la única prueba suficiente, y un
  conteo BAJO es más peligroso que uno alto** porque parece una sonda limpia.
- **`3048-R3`** — `search/code` no basta: hay que buscar **la RUTA** además de la cadena, y **todas las
  grafías** del instrumento. Probado con `ICIQ-SF` (9 ocurrencias) vs `ICIQ-UI` (**0**), que es la razón
  exacta por la que `c46` publicó dos afirmaciones falsas.
- **`3048-R4`** — el benchmark sigue a **la cámara que ya está en el flujo clínico y ya está reembolsada**,
  no a cualquier cámara.
- **`3048-R5`** 🥇🥇🥇 — **las constantes CRUDAS de esta flota replican entre industrias; las NORMALIZADAS
  no replican en ninguna dirección, y la causa es que NINGÚN pase publicó jamás su normalizador.**
  Medido aquí: `qgking/MM-CL` sirve un Apache-2.0 de **11.357 B / `c71d239df917`** — **idéntico byte a
  byte y hash a hash a la constante canónica de `financial` 44**, en otra industria, otro plano y un repo
  chino de sarcopenia. **Primera réplica inter-industria limpia de una constante de esta flota.** En
  cambio **ninguna constante normalizada reproduce**: la MIT da 1.023 o 1.036 frente a 1.020 publicado, y
  el Apache sin APÉNDICE da **10.173/`a6cba85bc92e`** frente a 9.007/`f87b9863f290` publicado.
  ⇒ **publicar el NORMALIZADOR, no la constante.** (Y **2 de 3** Apache del plano **no tienen APÉNDICE**,
  confirmando que `APPENDIX` es un ancla rota, como `financial` 44 ya sospechaba.)

### Lo que este pase NO pagó, declarado en su totalidad

- **NINGÚN texto normativo primario leído.** No se intentó ningún host normativo en este pase, así que
  **este pase no aporta recuento 403/ENOTFOUND nuevo** y no se hereda el de `financial`. **Declarado, no
  estimado.**
- **`gh api repos/{slug}` rechazado 9 de 9** con mensaje que **nombra `add_repo`** ⇒ chequeo de alcance
  por repositorio, no límite de tasa. **28.º pase consecutivo.** Toda la metadata salió de
  `search/repositories` con `repo:`.
- **`search/code` sin acotar está contaminado por FICHEROS DE DICCIONARIO** (`share/dict/words`,
  `dict_en_us`, listas de vocabulario TOEFL): `GLIM criteria malnutrition` devuelve **6.928** y sus
  cabezas son diccionarios. **Mecanismo de contaminación nuevo para este canal, medido y no resuelto.**
- **No se midió el tier de nutrición parenteral por dentro** (`parenteral nutrition` = 29 repos, cabezas
  no leídas). **Nombrado y no pagado.**
- **CERO acciones hacia terceros**: 0 issues, 0 PRs, 0 comentarios. **28.º pase consecutivo — y el caso
  volvía a ser real** (a `AgenticHealthAI` se le podría decir que su índice de 1.303★ no tiene fichero de
  licencia, y a `google-research-datasets` que el benchmark nutricional de referencia del mundo tampoco).
  **NADIE MIRÓ ESTE PASE EN VIVO ⇒ DECLARADO Y NO HECHO.**
- **Código de terceros NO EJECUTADO, 29.º pase.** Descargar `LICENSE` e `iciq_sf.py` por `raw` y contar
  bytes **no es ejecutar**. Único `checkout`: la propia `healthcare-kb`.

## 6. Nominación para `c49` — y cómo comprobarla

**Candidato PRIMERO (grepéarlo PRIMERO, y restando las SEIS clases de `3048-R1`):**
**LA ÚLCERA POR PRESIÓN / LESIÓN POR PRESIÓN.** Es la celda que parte limpio lo que este pase deja
abierto, porque **comparte con la nutrición el instrumento, el formulario y el pagador, y se separa de
ella en la CÁMARA**: la úlcera **se fotografía en la propia herida** (cámara clínica, no de consumo),
es **indicador de calidad con penalización económica en EE. UU.**, su instrumento (**escala de Braden**)
tiene **6 caracteres y no es palabra común** —así que por primera vez en cuatro planos el vocabulario
instrumental **puede** ser sondeable— y **la desnutrición es un ítem DENTRO de Braden**, de modo que
`3048-R4` se prueba en una celda contigua.
⇒ **Si Braden tiene implementación abierta y MNA/NRS la tienen sólo dentro de `medical-calc-mcp`,
`3048-R4` se refuerza. Si Braden tampoco la tiene pese a la cámara y el dinero, lo que decide no es la
cámara sino el INSTRUMENTO PROPIETARIO, y `3048-R4` muere.**
**Candidato segundo:** **deshidratación en mayores** (heredado sin tocar de `c46`/`c47`; sigue sin medir).
**Medido ya hoy, para que `c49` no lo re-mida: NADA del plano de la úlcera. Se nombra sin medir y se dice.**

**`c49` debe, en este orden:**
1. **Grepear «úlcera / ulcer / presión / pressure / Braden / decúbito» ANTES que deshidratación**, y
   **restar las SEIS clases de `3048-R1`**, publicando cada resta por separado — **con la clase (c),
   libro mayor de nominaciones, contada explícitamente**, porque es la que más contamina.
2. **LEER LAS CABEZAS de toda sonda, sea cual sea su `total_count`** (`3048-R2′`). **Prohibido declarar
   un token limpio por su número.** Vetar `PU` y `PI` sin consultar la API; sondear `Braden scale`.
3. **Buscar en `search/code` POR RUTA y en TODAS LAS GRAFÍAS** (`3048-R3`): `braden`, `braden_scale`,
   `bradenScale`, `escala_braden`. **Y empezar por `path:` dentro de
   [`u9401066/medical-calc-mcp`](https://github.com/u9401066/medical-calc-mcp)**, que ya se sabe que
   rellena huecos de otros planos en silencio — **comprobar si trae `braden.py` ANTES de censar nada más.**
4. **No acotar `search/code` sólo por palabras**: añadir `extension:` o `path:`, o volverán **ficheros de
   diccionario** (medido aquí: 6.928 hits de puro `share/dict/words`).
5. **Re-enunciar la predicción de la hipótesis PREDECESORA para el mismo plano** (`44-R4`), que aquí ya
   pagó dos veces seguidas en dos industrias. **Contra `3048-R4` va `H-c38` (el DUEÑO), y las dos se
   sellan.**
6. **PUBLICAR EL NORMALIZADOR, no la constante** (`3048-R5`). Y **re-medir el Apache crudo
   11.357/`c71d239df917`** en el nuevo plano: si vuelve a replicar, es la primera constante de la flota
   con tres réplicas inter-industria.
7. **Medir el tier de nutrición parenteral** (29 repos, cabezas sin leer), que este pase nombró y no pagó.
