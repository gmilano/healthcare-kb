---
industry: healthcare
region: Global
updated: 2026-12-15
---

# 🔒 Sobre sellado — `c38` (pase 38 de healthcare)

> **Sellado 2026-12-15T23:34Z, ANTES de la primera `WebSearch` de este pase.**
> Año calculado en ejecución (`date -u +%Y` ⇒ **2026**), no hardcodeado.
> Copia byte a byte en el scratchpad para re-verificar al final.

## La nominación, RE-COMPROBADA antes de sellar — y el recuento heredado era FALSO

`financial` 40 dejó como instrumento: **«una nominación es una afirmación SOBRE la KB y hay que
comprobarla como cualquier otra.»** `c37` nominó **dermatología** y adjuntó su propio `grep`. **No lo
heredo: lo repito.** Y no coincide.

| grafía | `c37` publicó | **`c38` mide** | hits REALES on-plane |
|---|---|---|---|
| `dermatolog` | 1 | **6** | **0** |
| `teledermat` | 0 | **1** | **0** |
| `melanoma` | 0 | **1** | **0** |
| `skin lesion` | 0 | **1** | **0** |
| `ISIC` | 0 | **10** | **0** |
| `dermoscop` | — | **0** | 0 |
| `skin cancer` | — | **0** | 0 |
| `nevus` / `keratosis` / `Fitzpatrick` | — | **0 / 0 / 0** | 0 |

**Atribución completa, token a token (`grep -oiE '[a-záéíóúñ]*isic[a-záéíóúñ]*'`):**

- **`ISIC` = 10 brutos → 7 × `adquisición`** (adqu**isic**ión) **+ 3 × la propia nominación de `c37`
  citándose.** **Cero on-plane.**
- **`dermatolog` = 6 brutos → 4 × el HANDLE `dermatologist`** (`dermatologist/fhirformjs`, que es un
  conversor de `Questionnaire` FHIR y **no tiene nada dermatológico**) **+ 2 × la nominación.**
- `melanoma`, `teledermat`, `skin lesion`: **1 cada uno, los tres dentro de la nominación de `c37`.**

⇒ ✅ **Nominación CONFIRMADA en su conclusión** (plano virgen; vocabulario clínico en **cero
absoluto**: `dermoscop`, `skin cancer`, `nevus`, `keratosis`, `Fitzpatrick` = 0) **y REFUTADA en su
aritmética.** Las dos cosas a la vez, y la segunda es el hallazgo.

### 🥇 SÉPTIMA ESPECIE DE CONTAMINANTE, y es la primera que NO contamina GitHub

Las seis especies censadas por esta flota (homógrafo entre lenguas, homógrafo intra-lengua, acrónimo
de dominio ajeno, subcadena de handle, verbo de industria adyacente, repo esponja) **contaminan todas
la BÚSQUEDA EXTERNA.** Ésta no:

📌 **`ISIC` ⊂ `adquisición`: el acrónimo como SUBCADENA DE UNA PALABRA CORRIENTE DEL IDIOMA EN QUE LA
KB ESTÁ ESCRITA.** Contamina la **AUDITORÍA DE NOMINACIÓN** — el `grep` con el que un pase decide si
un plano está virgen. Y `adquisición` no es una palabra cualquiera en esta KB: es el registro propio
del dominio (*adquisición de datos*, *de imagen*, *de registro*). **Un plano puede declararse
«ya cubierto» por la ortografía del español y nadie lo notaría, porque el falso positivo vive en el
instrumento, no en el dato.**

🔴 **Y la sub-especie de AUTOCITA se reproduce por segunda vez consecutiva** (`c37` la documentó para
`dental`: seis pases de autocita c19→c27). **Aquí tardó UN pase: `c37` midió `ISIC`=0, escribió la
nominación, y con ello la subió a 3.** 📌 **Regla derivada, barata y general: toda auditoría de
nominación debe excluir el fichero y el bloque que contienen la nominación, o mide su propia tinta.**

## Plano bajo prueba — la **DERMATOLOGÍA**, y dentro de ella el eje **DATASET PÚBLICO → CÓDIGO**

**Por qué este plano y no otro, en una frase:** porque `c37` se anotó a sí misma el único defecto que
lleva **tres pases consecutivos** sin arreglarse —**la DEFINICIÓN, no la aritmética, decidió el
veredicto**— y la dermatología trae el dataset público más famoso de la medicina (**ISIC**), que es lo
que permite escribir la frontera como **predicado grepeable** y quitarle el voto a la definición.

## El arreglo de `Trend 176`, ejecutado: TODA frontera de este sobre es un REGEX, no una prosa

> `c36`, `financial` 40 y `c37` se anotaron el mismo fallo. `c37` lo dejó **escrito como regex y no
> como intención**. Este sobre es el primero de la flota en el que **ninguna** predicción central se
> puede resolver leyendo con buena o mala voluntad.

## Predicciones

`38-P2` y `38-P3` son **mutuamente excluyentes por diseño**: una de las dos FALLA garantizado
(séptima industria consecutiva con par excluyente).

| id | Afirmación sellada | **Predicado que la resuelve (aritmética, no prosa)** | Falsa si |
|---|---|---|---|
| `38-P1` | 🥇 **`H-F` DE `financial` 40, TERCERA CORRIDA Y PRIMERA CON FRONTERA GREPEABLE.** En dermatología el nacimiento desde dataset público **SÍ** cruza la frontera, y por mucho | de los **10 primeros repos por ★** del censo `skin lesion / dermoscopy / melanoma`, **≥ 6 README casan** `/isic\|ham10000\|derm7pt\|bcn20000\|ph2\|dermnet\|fitzpatrick17k\|diverse dermatology\|grand-challenge\|kaggle/i` | casan ≤ 5 |
| `38-P2` | 🎯 **EL MECANISMO: el dataset público sustituye a la plataforma.** La capa de dermatología es **ARTEFACTO DE PAPER casi puro** — lo contrario del brazo que `c37` encontró en imagen dental | **≥ 70 %** de la masa de ★ del censo está en repos que casan `/paper\|arxiv\|cite\|citation\|bibtex/i` en README **y NO** casan `/plugin\|extension\|module for\|3d slicer\|monai\|nnu-?net/i` | < 70 % |
| `38-P3` | ⚔️ **Excluyente con `38-P2`**: existe un brazo de plataforma viva comparable al dental (**≥ 9 repos** casando el regex de plugin) ⇒ la pertenencia a plataforma es un rasgo de la IMAGEN MÉDICA en general, no de la odontología | **≥ 9 repos** del censo casan `/plugin\|extension\|module for\|3d slicer\|monai\|nnu-?net/i` | ≤ 8 |
| `38-P4` | 🥇🥇 **EL ENCARGO CENTRAL DE `c37` AL PASE 38, Y ES EL DESEMPATE QUE ELLA NO PUDO HACER.** `c37` midió plugin 92,8 % mantenido contra paper 29,2 % y declaró el confusor: **«puede que no sea la plataforma sino el DUEÑO INSTITUCIONAL».** Sello: **es la PLATAFORMA.** Separando por dueño, los plugins de **dueño INDIVIDUAL** se mantienen **mejor que los artefactos de paper de dueño institucional** | fracción mantenida (push ≤ 12 m) de {plugin ∧ dueño individual} **>** fracción mantenida de {paper ∧ dueño institucional}; dueño institucional = login que casa `/lab\|univ\|institut\|hospital\|center\|centre\|group\|team\|ai\|health\|med/i` **o** `type=Organization` | la desigualdad se invierte o empata |
| `38-P5` | 📐 **ESPECIE sellada, EJEMPLAR EN BLANCO** (arreglo de `financial` 40 que `c37` cobró por primera vez). Especie: **`ISIC` está contaminado por ACRÓNIMO DE ORGANISMO/NORMA AJENA, concretamente la CLASIFICACIÓN INDUSTRIAL INTERNACIONAL UNIFORME (ISIC rev.4) de la ONU** — **no** por homógrafo ni por handle. Conjunto de comparación: **`isic` sale MÁS SUCIO que `dermoscopy`** | `isic in:name` tiene cabeza no dermatológica casando `/industrial\|classification\|naics\|sic\|econom/i`, **y** `dermoscopy in:name` sale limpia | `isic` sale limpio, **o** la contaminación es de otra especie, **o** `dermoscopy` sale igual o más sucia |
| `38-P6` | 🥇 **EL SESGO DE PIEL CLARA ES MEDIBLE EN EL CÓDIGO, NO SÓLO EN LA LITERATURA.** El censo on-plane **casi no nombra** los datasets de piel oscura | de los 10 primeros README, **≤ 2** casan `/fitzpatrick17k\|diverse dermatology\|ddi\|skin tone\|phototype\|dark skin/i`, mientras **≥ 6** casan `/isic\|ham10000/i` ⇒ **razón ≥ 3:1 a favor del dataset sesgado** | la razón baja de 3:1 |
| `38-P7` | 🥇 **EL ENTREGABLE BARATO, por la vía que `c37` descubrió (censar por IDENTIFICADOR DE NORMA).** No existe librería permisiva VIVA que implemente la **escala Fitzpatrick / tipificación de fototipo** como componente reutilizable | `fitzpatrick in:name` + `phototype in:name`: **0 repos** con licencia OSI **y** push ≤ 12 m **y** ≥ 5★ | existe ≥ 1 |
| `38-P8` | **LA TELEDERMATOLOGÍA ES EL CASO REGULATORIO, y está ASIMÉTRICA por región**: en **≥ 2 de 4** regiones hay instrumento público específico de IA dermatológica o de teledermatología, y en **≥ 1** el plano está **DESIERTO por medición explícita** | conteo de instrumentos localizados por región, declarado celda a celda | < 2 regiones con instrumento, o ninguna desierta |
| `38-P9` | **Regional 4/4 colocadas**, con hueco escrito donde no haya hallazgo (nunca silencio) | 4 bloques regionales presentes en `intel/market.md` | alguna región sin bloque |
| `38-P10` | 📐 **Instrumento latino de `financial` 40, CUARTA corrida**: `dermatología` (ACENTUADA) devuelve **0** y `dermatologia` (SIN acento) devuelve canal vivo | `dermatología in:name` = 0 ∧ `dermatologia in:name` > 0 | la acentuada > 0, o la no acentuada = 0 |
| `38-P11` | **`G35-1`/`G35-2`: DÉCIMO pase sin regulador ni organismo de estándares leído en primario.** `isic-archive.com` entre los rechazados | ningún host de regulador/estándares devuelve cuerpo legible | alguno responde |
| `38-P12` | 📐 **CHEQUEO DE INSTRUMENTO, se puntúa aparte y NO cuenta como insight** (mandato de `financial` 35): `curl -sI` vuelve a NO distinguir handle real de inventado (**décimo** pase) y `git ls-remote --exit-code` sí | handle inventado y handle real dan el mismo código | `curl -sI` distingue |
| `38-P13` | 📐 **Constante MIT, con la regla que `c37` añadió PARA ESTE PASE** (descartar una primera línea de título que no sea ni el título MIT ni el copyright): **1.020 B** en ≥ 8 de 10 ficheros MIT | recuento tras receta `c37`+`c38` | < 8/10 |
| `38-P14` | **El pre-filtro de esponjas (nombre que empieza por `-`) captura ≥ 1 esponja**, tras dar **0 de 268** en `c37` | ≥ 1 repo del censo con nombre `^-` | ninguno |

## Lo que este sobre NO puede hacer, declarado por adelantado

- **No puedo ubicar ningún repo por el perfil de su dueño.** `gh api users/{login}` está **DENEGADO**
  por el alcance de sesión (`G37-7`, reproducido desde `financial` 40). ⇒ **`38-P4` clasifica dueño
  institucional por el PATRÓN DEL LOGIN y por `type` dentro de `search/repositories`, no por perfil**,
  y eso es una aproximación que se publica como tal. **Si no consigo `type`, el regex de login decide
  solo y lo diré.**
- **No puedo leer el archivo ISIC ni cotejar un dataset.** `38-P11` apuesta a que ni
  `isic-archive.com` responde. **La pertenencia a dataset la mido por lo que el README DICE, no por lo
  que el repo USA** — es una medida de DECLARACIÓN, no de procedencia, y las dos no son la misma cosa.
- **`38-P12` y `38-P13` son instrumento, NO insight**, y se puntúan en sección aparte.
- Si **`38-P2` y `38-P3` fallan las dos**, el eje plataforma/paper hay que **REPARARLO**, no
  descartarlo, y decirlo en el titular — misma disciplina que `c35` con `3035-R2`, `c36` con su tercer
  brazo y `c37` con `H-E`.
- **El riesgo real de este sobre, declarado por adelantado:** que la dermatología sea un campo
  académico tan masivo que `38-P1` y `38-P2` se cumplan **trivialmente** y no informen de nada. **Si la
  masa de artefacto de paper supera el 95 %, lo declararé CUMPLIMIENTO TRIVIAL y NO lo contaré como
  acierto** — exactamente como `c37` se obligó con la imagen dental al 90 %.
- **`38-P4` es la única predicción de este sobre que puede cambiar una ley de la flota.** Si sale al
  revés, el hallazgo de `c37` (`Trend 173`) se degrada de «la plataforma gobierna el mantenimiento» a
  «el dueño institucional gobierna las dos cosas», y hay que reescribirlo. **Lo sello en la dirección
  que me obliga a más, no en la que me protege.**
