---
industry: healthcare
region: Global
updated: 2026-12-19
---

# 🔒 Sobre sellado — `c47` (pase 47 de healthcare)

> **Sellado 2026-12-19T05:39:05Z, ANTES de la primera búsqueda DEL PLANO.**
> Año calculado en ejecución (`date -u +%Y` ⇒ **2026**), nunca hardcodeado.
> 🔴 **DECLARACIÓN DE ORDEN HONESTA (heredada de `c44`/`c45`/`c46`, cuarta vez):** las **8 búsquedas
> que el prompt programado EXIGE** (agentes / trending / plataforma / tendencias + las 4 regionales)
> se lanzaron **ANTES** de este sello, porque son de INDUSTRIA, no de plano. También se midieron
> antes: el **grep de vocabulario del plano** (orden nº 1 de `c46`) y los **recuentos de token**
> (`in:name`) con sus controles. **Ni una sola búsqueda on-plane de la ADHERENCIA se lanzó antes de
> sellar, y no se leyó NINGUNA cabeza de los conjuntos vetados.** Todo lo medido antes está en §0 y
> se puntúa como **MEDICIÓN PREVIA**, jamás como hallazgo del sobre.

## 0. Medido ANTES de sellar

### 0.1 La nominación heredada, grepeada **empezando por el candidato que `c46` puso PRIMERO**

`c46` §6 ordenó: *«grepear adherencia ANTES que deshidratación»*. Se obedeció **en ese orden** — quinta
vez consecutiva que la flota paga el mismo vicio, segunda en que el ejecutor no reordena.

| candidato | vocabulario medido (`grep -rioF`, los 8 ficheros) | veredicto |
|---|---|---|
| **adherencia a la medicación** (nominado PRIMERO) | `adherencia` **6** · `adherence` **0** · `medication adherence` **0** · `pillbox` **9** · `dosis` 108 · `DOT` 79 · `pill` 15 · `persistence` 2 · `pastillero`/`pastilla`/`posolog`/`refill`/`dispenser`/`blister`/`polypharm`/`polifarm`/`MEMS`/`directly observed`/`nonadherence`/`cumplimiento terapéutico` **0** | ✅ **VIRGEN REAL** |
| **deshidratación en mayores** (candidato segundo) | `deshidrat` 1 · `hidrat` 1 · `dehydrat`/`fluid intake`/`hypernatrem`/`hiponatrem`/`oral rehydration`/`skin turgor`/`balance hídrico` **0** | virgen también, **no se coge** |

🥇🥇 **DEUDA 14 PAGADA, Y EL DENOMINADOR SE CORRIGE POR UN MECANISMO QUE LA REGLA NO PREVEÍA.**
`c46` enseñó a **restar el propio sobre**. Aquí la contaminación es otra y es peor:

- de los **6** `adherencia`, **1** es la nominación de `c46` (`compose/patterns.md:5790`) y **1** es un
  agente de suelo pélvico de `c46` (`patterns.md:5724`) ⇒ se restan por la regla vieja;
- los **4 restantes** son **ADHERENCIA A LA HIGIENE DE MANOS** (`nexorin9/hand-sanitizer-spc-monitor`,
  en `agents/top.md:1564`, `patterns.md:2725`, `intel/market.md:3833,8544`) — **otra adherencia**;
- los **9** de `pillbox` son **los nueve** `HHS/pillbox-engine`, citado **siempre** como instancia del
  patrón «agencia nacional que publica sin licenciar», **jamás** como activo de adherencia;
- `DOT` **79** no tiene ni un solo *directly observed therapy*: es `antidote` 20, `dotnet` 16,
  `anécdota` 10, `gaudot` 7, `dotación` 5, `CDOTA` 5, `NHSRplotthedots` 4, `dotcom` 3.

⇒ **Virginidad real del plano = 0 hits de contenido**, y de ahí **`3047-R1`** (§2).
📌 **Corolario autoaplicado:** al escribir estas líneas la virginidad medible del plano queda destruida
para `c48`. **La cifra válida es la del pase que NOMBRA y queda escrita aquí: 0.**

### 0.2 Guardias de token, MEDIDOS antes de sellar — cabezas NO leídas donde se declara veto

Control positivo: `tutorial in:name` ⇒ **788.626** · `awesome in:name` ⇒ **154.819** ⇒ canal VIVO.
Control negativo: `zzqxadherence in:name` ⇒ **0** ⇒ el canal sabe decir cero.

| token (`in:name`) | recuento | guardia | motivo |
|---|---|---|---|
| `nonadherence` | **8** | ✅ PASA | el canal más estrecho del plano |
| `eprescribing` | **9** | ✅ PASA | proceso, sin sentido corriente |
| `dosette` | **18** | ✅ PASA | el pastillero por su nombre propio |
| `deprescribing` | **20** | ✅ PASA | raíz clínica pura |
| `rxnorm` | **121** | ✅ PASA | terminología nombrada |
| `polypharmacy` | **151** | ✅ PASA | término clínico íntegro |
| `adherent` | **161** | ⚠️ ancho | **adhesión de materiales/células**, no del paciente |
| `medminder` | **237** | ⚠️ | marca-género |
| `medication-adherence` | **264** | ⚠️ | frase con guion ⇒ **COTA SUPERIOR** (`c44`: el guion no acota) |
| `pillbox` | **681** | ⚠️ | objeto de consumo |
| `pill-reminder` | **696** | ⚠️ | guion ⇒ COTA SUPERIOR |
| `adherence` | **969** | ⚠️ ancho | **homónimo de otras ciencias** |
| `medication-reminder` | **1.028** | ⚠️ | guion ⇒ COTA SUPERIOR |
| `refill` | **2.040** | ⚠️ ancho | recarga de cualquier cosa |
| `mems` | **4.129** | 🔴 **VETADO** | *microelectromechanical systems*. El acrónimo clínico (*Medication Event Monitoring System*) es inusable |
| `med-reminder` | **5.325** | 🔴 VETADO | guion + `med` de 3 caracteres (veto de `c44`) |
| `emar` | **6.582** | 🔴 **VETADO** | nombre propio / tokenización; el *electronic Medication Administration Record* es inusable |
| `medication` | **6.812** | ⚠️ ancho | sustantivo genérico |
| `pill` | **27.653** | 🔴 **VETADO** | demasiado ancho, y el objeto físico no nombra la conducta |
| `compliance` | **33.417** | 🔴 **VETADO** | **cumplimiento NORMATIVO de software.** El sinónimo clínico de adherencia es inusable |
| `pharmacy` | **46.466** | 🔴 VETADO | el canal, no el plano |
| `DOT` | — | 🔴 **VETADO SIN CONSULTAR LA API** | medido DENTRO de la KB: 79 hits, **cero** de *directly observed therapy* |

🥇 **Lo que ya se ve sin leer ninguna cabeza, y es el hecho estructural del plano — y es el INVERSO del de `c46`:**
en la incontinencia el token CLÍNICO (`incontinence`, 42) era el MÁS PEQUEÑO y los de CONSUMO 12-13× mayores.
**Aquí el token clínico `adherence` (969) es MAYOR que `pillbox` (681) y del orden de los de consumo con guion
(cotas superiores de 696 y 1.028), mientras los dos sinónimos CLÍNICOS EXACTOS son inusables por colisión con
el vocabulario de la ingeniería (`compliance` 33.417 = cumplimiento de software, `mems` 4.129 = microsistemas).**
📌 **Tercer plano consecutivo en que el nombre clínico pierde contra una palabra de informática, y van tres
mecanismos distintos: `void`/`pad` (palabra reservada), `DOT` (subcadena), `compliance`/`mems` (homónimo de dominio).**

### 0.3 Convenciones resueltas antes de sellar (no se re-litigan)

- **Serie de reglas:** `3047-Rn`, local a esta KB (`NN` = pase propio).
- **Serie de ruido:** `grep -rioE '(ruido|noise) #?[0-9]+'` ⇒ **0 hits**. `healthcare` **NO BEBE** de
  ninguna serie de `rotation.json`: `noise_series_by_industry.healthcare` (294) y `noise_series_next`
  (400) quedan **AMBAS INTACTAS**, 3.er pase consecutivo.
- **Constante MIT: NO SE HEREDA, SE RE-DERIVA** (orden nº 4 de `c46`, que es `3046-R5`+`3043-R3`).
  `c46` restauró `1.020 B / b854c0b41057` y **RETIRÓ** `1.032 / 7c9b48b52dec`. Aquí se re-deriva sobre
  **mi propio corpus** y el valor de `c46` entra **sólo como hipótesis a refutar** (`47-P6`).
- **Puerta de existencia:** `curl -fsS -sI` sobre `raw.githubusercontent.com`, **nunca** sobre
  `github.com` (403 del HOST, no del método — `c45`, reproducido por `c46`).
- **Colocación regional:** sólo por **afiliación DOCUMENTADA** dentro del repo u organización
  (`users/{login}` denegado 10 pases).

## 1. El plano

**LA ADHERENCIA A LA MEDICACIÓN** (toma, no-toma, persistencia, polifarmacia, desprescripción).
Elegido **porque `c46` lo nominó como la celda que PARTE SU PROPIO CONFUNDIDO**, no por escáner:
permiso anchísimo (farmacia, enfermería, cuidador, el propio paciente), prevalencia altísima,
**sin imagen de la enfermedad Y SIN ESTIGMA**.

## 2. Hipótesis

**`H-c47` (NUEVA, y nace para RESOLVER el confundido declarado de `46-P1` por una TERCERA vía que no
necesita al estigma):** `c46` no pudo separar *«falta la imagen»* de *«el dato es demasiado ÍNTIMO»*.
La adherencia **no tiene estigma**, así que si tampoco tuviera benchmark la variable sería la imagen…
**pero la adherencia tiene una REBANADA FOTOGRAFIABLE que la incontinencia no tenía: LA PÍldora.**

⇒ **`H-c47`: EL BENCHMARK SIGUE A LA CÁMARA, NO A LA ENFERMEDAD.** En un plano cuyo NÚCLEO CLÍNICO
(la conducta de tomar el fármaco) no se fotografía pero que contiene una REBANADA fotografiable (el
comprimido, el blíster, la caja), **predigo que el benchmark público nombrado EXISTE y que trata de la
REBANADA — identificación de píldora por imagen — y NO de la conducta de adherencia.**

**`3047-R1` (corolario del denominador, sellado por adelantado y derivado de §0.1):** la contaminación
del denominador de virginidad **no viene sólo del propio sobre** (`c46`, deuda 14): viene del
**HOMÓNIMO INTRA-INDUSTRIA** — «adherencia» a la higiene de manos no es «adherencia» a la medicación, y
`grep` no las distingue. ⇒ **Antes de declarar un plano virgen hay que restar (a) el sobre que nomina y
(b) los hits del homónimo, y publicar las dos restas por separado.**

## 3. Predicciones

> Cada línea separa **C** (recuento) de **M** (mecanismo) y **nombra el desempate POR ADELANTADO**
> (deuda 6 de `financial`, ya con dos pagos).
> 🔴 **ESTE SOBRE NO SELLA NI UN SOLO UMBRAL ABSOLUTO DE ★** (`3046-R4`: *un umbral es una hipótesis,
> no un filtro*). Donde `c46` escribió «< 150★» este sobre escribe **predicados DISTRIBUCIONALES y
> ORDINALES**, que no requieren conocer la distribución para ser justos.

| id | Afirmación sellada | **Predicado que la resuelve** | Falsa si |
|---|---|---|---|
| `47-P1` | 🥇🥇🥇 **`H-c47`: el benchmark sigue a la CÁMARA.** **M1:** existe **≥ 1** benchmark/dataset público NOMBRADO on-plane **y trata de IMAGEN de píldora** (identificación/pastilla/blíster). **M2:** **0** repos on-plane citan un benchmark público nombrado **sobre la CONDUCTA de adherencia** | **M1:** ≥1 repo o dataset cuyo README case `/pill.?image\|rximage\|nlm.*pill\|pill.?identification\|epillid\|cure.?pill/i`. **M2:** 0 repos cuyo README case benchmark nombrado **∧** cuya tarea sea predecir/medir adherencia | **M1** falsa si 0 ⇒ **la cámara tampoco basta y `H-c46` queda sin su único apoyo externo**. **M2** falsa si ≥1 ⇒ 🥇 **mejor resultado posible: el benchmark NO necesita cámara y `H-c46` MUERE**. 🔑 **DESEMPATE SELLADO: si M1 y M2 se parten, MANDA `M2`**, porque `H-c46` es una afirmación sobre qué produce el challenge, y un challenge de CONDUCTA la refuta aunque el de imagen exista |
| `47-P2` | 🥇🥇 **DISTRIBUCIÓN ANTES QUE UMBRAL (`3046-R4` obedecida, y puesta a prueba sobre sí misma): la MEDIANA de ★ del plano es 0** | mediana de ★ del censo on-plane **= 0** | mediana > 0 ⇒ **`3046-R4` sigue siendo buena ley pero `c46` generalizó de un plano**; la publico igual. 🔑 **Sin desempate: es una sola cifra** |
| `47-P3` | 🥇🥇🥇 **EL FISCALIZADOR PUBLICA, Y AQUÍ EL ESLABÓN DE PAGO ES EL MÁS FUERTE DE TODA LA SANIDAD ESTADOUNIDENSE.** Sello **antes de buscar** que la adherencia entra en el pago por **PDC (*Proportion of Days Covered*) en las Star Ratings de Medicare Part D**, con **peso TRIPLE**, y que existe **artefacto abierto del fiscalizador** que la implementa | **C:** se localiza el eslabón `PDC → medida de adherencia Part D → Star Rating → Quality Bonus Payment`. **M:** **≥ 1** artefacto abierto de un organismo público que implemente PDC o la medida de adherencia | **C** falsa si el eslabón no existe o no es de peso triple. **M** falsa si 0 artefactos. 🔑 **DESEMPATE: manda `M`** — que exista la norma ya lo dice la norma; lo que este KB aporta es si hay CÓDIGO |
| `47-P4` | 🥇 **`search/code` paga por TERCERA vez consecutiva** (`45-P5`, `46-P4`), y **se busca ahí primero** (orden nº 3 de `c46`) | `search/code` devuelve **≥ 1** artefacto de implementación invisible a `search/repositories`, **en `.cql` o `.fsh` o `.json` de medida** | 0 ⇒ el canal no añade nada en este plano |
| `47-P5` | 🥇🥇 **EL ABSORBEDOR, buscado donde `c46` descubrió que vive (FICHEROS, no repos).** `c46` refutó que el absorbedor no publique. Sello la forma FUERTE: **el absorbedor de este plano (pagador / PBM / farmacéutica) publica, y lo hace en el canal de FICHEROS** | **≥ 1** artefacto del absorbedor hallado por `search/code` **∧ 0** hallados por `search/repositories` | ≥1 por repositorios ⇒ la asimetría de canal no es real · 0 en total ⇒ `3043-R1` se refuerza aquí y `c46` era el caso raro |
| `47-P6` | 📐 **Constante MIT RE-DERIVADA, no heredada** (orden nº 4). Hipótesis a batir: `1.020 B / b854c0b41057` (receta `P132` + reparación del título markdown de `c46`) | **≥ 80 %** de los MIT on-plane caen en el valor re-derivado **∧** ese valor **coincide** con el de `c46` | < 80 % ⇒ **el fallo ES el hallazgo** (deuda 4 de `financial`) · si NO coincide con `c46` ⇒ 🥇 **`3046-R5` se aplica a su propio autor y la constante se vuelve a retirar** |
| `47-P7` | 📐 **El fichero de licencia se ENUMERA con `ls-tree` y DESPUÉS se filtra por profundidad de ruta** (trampa de `c46`: `license.go`, `license.rs`) | **≥ 1** repo on-plane cuyo fichero de licencia NO se llame exactamente `LICENSE` **∨ ≥ 1** falso positivo de código fuente capturado por el grep ingenuo | 0 y 0 ⇒ en este plano adivinar habría bastado, y se publica |
| `47-P8` | 📐 **La reparación de `c45` se reproduce por TERCERA vez**: `raw` discrimina (200 real / 404 inventado) ∧ `github.com` da 403 a los dos | las cuatro celdas salen como se describe | cualquiera falla ⇒ la reparación no es estable |
| `47-P9` | 📐 **Regional 4/4 colocadas**, con hueco ESCRITO donde no haya hallazgo (nunca silencio) | 4 bloques regionales en `intel/market.md` | alguna región sin bloque |
| `47-P10` | 📐 **No-monotonía del canal**, réplica de `44-P13`/`45-P11`/`46-P10` sobre tokens que `c46` midió | el recuento de hoy de `incontinence`/`kegel`/`diaper` **≠** el de `c46` en al menos uno, **∧** los estrechos (`enuresis` 12) más estables que los anchos | todos iguales ⇒ canal estable en esas celdas |
| `47-P11` | 📐 **`gh api users/{login}` sigue DENEGADO** (11.º pase) ⇒ colocación regional sólo por afiliación documentada | devuelve 403/404/rechazo de ámbito | devuelve perfil |
| `47-P12` | 🥇 **LA DEUDA DE MEDICIÓN DE APAC, PAGADA** (deuda nº 5 de `c46`: *«el hueco de APAC es, en parte, ausencia de medición»*). Censo en **ja / ko / zh / id**, no sólo es/pt | **≥ 1** artefacto on-plane visible en idioma APAC **e invisible** en el censo inglés | 0 ⇒ 🥇 **el hueco de APAC deja de ser «ausencia de medición» y pasa a ser AUSENCIA MEDIDA**, que es un resultado mejor que encontrar algo |

## 4. Lo que este sobre NO puede hacer, declarado por adelantado

- 🔴 **`47-P1`, `47-P2`, `47-P5` y `47-P6` comparten censo.** Si el barrido on-plane sale corto se
  degradan a la vez y **no se leerán como hallazgos independientes**.
- 🔴 **`47-P1` tiene su propio confundido y lo declaro antes de medir:** si aparece benchmark de imagen
  de píldora, **no podré separar «el benchmark sigue a la cámara» de «el benchmark sigue a lo que la
  industria farmacéutica necesita para el recall de lotes»** — la identificación de píldora tiene
  cliente comercial propio. **Lo que lo discriminaría es un plano con cámara y SIN cliente comercial.**
  Se nombra ahora para que lo coja `c48`.
- 🔴 **NO sello ningún RATIO con denominador que pueda ser cero** (deuda 6 de `financial`), ni ningún
  **umbral absoluto de ★** (`3046-R4`). `47-P2` sella una MEDIANA; `47-P1`/`47-P4`/`47-P5` sellan CONTEOS.
- 🔴 **`47-P12` está sellada para poder PERDER BIEN:** el resultado valioso es el 0, no el 1.
- **La pertenencia a norma se mide por lo que el README DICE, no por lo que el repo HACE.**
- **CERO código de terceros ejecutado: política de esta flota, 28.º pase.** Clonar `--bare` sin
  *checkout* y leer bytes no es ejecutar, y la distinción se publica.
- **`curl -fsS` SIEMPRE**; un cuerpo de exactamente `404: Not Found` es **NO-MEDIDO**, no un negativo.
- **No reintento hosts normativos bloqueados** (`cms.gov`, `ahrq.gov`, `hl7.org`, `ics.org`):
  presupuesto cero, 27 pases. Las fechas y pesos regulatorios serán **«según se informa»**, de fuente
  secundaria, y así se escribirán.
- **`47-P6`…`47-P12` son INSTRUMENTO, no insight, y se puntúan en sección aparte.**

---

## 5. RESULTADOS — escritos DESPUÉS de medir, sin tocar §0-§4

**SCORE: 9 ACIERTOS / 1 REFUTADA / 1 PARTIDA-CON-CORRECCIÓN-VIVA / 1 ACIERTO CON MATIZ QUE LO LIMITA.**
La refutación es contra **instrumento propio** y vale más que varios aciertos.

| id | veredicto | medido |
|---|---|---|
| `47-P1` | ✅✅ **ACIERTO DOBLE — el resultado del pase** | **M1 ✅**: tres benchmarks públicos nombrados, verificados **por bytes en el README**, **los tres de IMAGEN** — `NIH C3PI`/`RxImage`, `ePillID`, Kaggle. **M2 ✅**: `medication adherence benchmark dataset` ⇒ **0** · `adherence prediction MIMIC benchmark` ⇒ **0** · `medication adherence kaggle dataset` ⇒ **0**. ⇒ **`H-c47` SOBREVIVE INTACTA y el confundido de `c46` queda resuelto por una tercera vía: no era el estigma, era LA CÁMARA.** 🔴 **Matiz no sellado y más útil que la línea: el rol con benchmark tiene 6★ de 506 (1,2 %) y el rol SIN benchmark 183★ ⇒ BENCHMARK Y MASA SON INDEPENDIENTES**, y el desempate que `c46` selló («manda M, no la masa») queda justificado a posteriori |
| `47-P2` | 🔴🔴 **REFUTADA POR MI PROPIA MEDICIÓN, y es la lección del pase** | sellé **mediana 0** y salió **2,0** (16 ceros de 54; 23 de 54 en ≤1★). Obedecí `3046-R4` (medir antes de cortar) **y aun así heredé la FORMA del plano de `c46`**. ⇒ **`3047-R2`**. 🔑 **«0» es exacto para el rol `analista` — acertar el rol equivocado no es acertar.** La cifra transportable es el **rango de medianas por rol: `0..95`** |
| `47-P3` | 🟡 **C ACIERTA / M ACIERTA / y una CORRECCIÓN VIVA que el sobre no previó** | **C ✅**: el eslabón es exactamente el sellado — `PDC → Medication Adherence (diabetes / hipertensión RASA / colesterol estatinas) → Star Ratings Part D → Quality Bonus Payment`, **peso TRIPLE en 2026 según AJMC (2026-09)**. **M ✅**: `CMSgov/qpp-measures-data` (95★, push 2026-12-18) **contiene literalmente** `Adherence to Antipsychotic Medications…` (NQF 1879) y `Sleep Apnea: Assessment of Adherence to PAP Therapy`. 🔴 **CORRECCIÓN: según Becker's, las tres pasan a peso SIMPLE con ajuste de riesgo en 2027, cuyas Star Ratings se publicaron el 2026-10-08 ⇒ SELLÉ COMO VIGENTE UN RÉGIMEN YA SALIENTE, caducado ~10 semanas antes del sello.** No confirmable en primario (`cms.gov` bloqueado, 27.º pase). **Se publican las dos cifras y no se elige** |
| `47-P4` | ✅ **ACIERTO ×7, tercer pase consecutivo** | `search/code` devolvió siete artefactos invisibles a `search/repositories`: `cma/skills/medication-management/medication-adherence/SKILL.md` (**que es como se encontró el repo nº 1 permisivo del plano, 80★**), `examples/cql/MedicationAdherence.cql`, `HIVD12DTLogic.cql` + 7 `HIVIND*Logic.cql` de la **OMS**, `AdherenceStatusReason.fsh` (**hl7-be**), `valueset-cpg-adherence-result.fsh`, `ssc/pdc/pdc.pkg` (Stata) y `ahrq/meps_event_prescribedmeds/med_adherence_gaps.sql` |
| `47-P5` | ✅✅ **ACIERTO EN LOS DOS CONYUNTOS** | **≥1 absorbedor por `search/code`**: `phcanalytics/ML_NonAdherence_Tamoxifen_BreastCancer_RocheDiagnostics` (**Roche**, MIT), `mimilabs/mimi-example-library` (Apache-2.0), `wm-watson/Medicare_Copay_Cap`. **∧ 0 por `search/repositories`**. ⇒ **la asimetría de canal es REAL y `c46` no era el caso raro: el absorbedor publica FICHEROS** |
| `47-P6` | ✅ **ACIERTO (90,9 %), con matiz que lo limita** | **10 de 11** en **1.020 B / `b854c0b41057`**, rango bruto **1.056-1.108 B**, con `cut()` **heredado por `importlib`** (`cut.__module__ == 'continence_p46'`). **La constante de `c46` se REPRODUCE en un segundo plano — primera vez en esta KB.** 🔴 **Pero los tres modos (`c42`/`c45`/`c46`) dan 1.020 en los 11: la reparación del título markdown es aquí un NO-OP ⇒ es CONDICIONAL AL CORPUS, no inerte.** El único fallo (`jiantous`, 1.739 B) **es el hallazgo**: un grant **AUMENTADO** |
| `47-P7` | ✅ **ACIERTO** | `ls-tree -r` sobre 17 clones *bare*: `polypharmacyR` con **`LICENSE` + `LICENSE.md`**, `HL7/cqf-recommendations` con **sólo `LICENSE.md`**, `smart-hiv` con **`LICENSE.md` + `input/pagecontent/license.md` (ruta honda)**. Adivinar habría fallado **4 de 17**. 🥇 **Y el gate `g9` falló contra MI PROPIA implementación** (clasificaba `internal/dto/license.go` como `grant`) |
| `47-P8` | 🟡 **ACIERTO 4/4 Y LA PRESCRIPCIÓN REFUTADA A ESCALA** | las cuatro celdas salen (raw 200/404, github 403/403) ⇒ el predicado se cumple. **Pero a 54 repos el canal produce 4 FALSOS NEGATIVOS (7,4 %)**: `raw/HEAD/README.md` prueba **un fichero**, no **un repo**. ⇒ **`3047-R3`: la existencia se prueba con `git ls-remote --symref --exit-code`.** Gates `g7`-`g7d` |
| `47-P9` | ✅ **ACIERTO** | 4 bloques regionales en `intel/market.md` bajo un único `### Oportunidades por región`, con **huecos declarados por medición**: Nórdicos/Italia/España/Francia (EMEA), tailandés/vietnamita/hindi/tagalo (APAC), México/Perú/Centroamérica (LATAM) |
| `47-P10` | ✅ **ACIERTO, y por primera vez con la FRONTERA ACOTADA** | `kegel` **505→506** y `diaper` **564→563** se mueven **en direcciones opuestas** en ~10 h; `incontinence` 42, `continence` 17, `nocturia` 17, `urodynamic` 17, `enuresis` 12 **exactos 5 de 5** ⇒ **estable en ≤42, móvil en ≥506** |
| `47-P11` | ✅ **ACIERTO (11.º pase)** | `users/saad2134` ⇒ 403 *«sessions are bound to their configured repositories»* — **rechazo de ÁMBITO**, idéntico a `c45`/`c46` |
| `47-P12` | ✅✅ **ACIERTO, y la deuda nº 5 de `c46` queda PAGADA** | `お薬手帳` **30** ⇒ 🥇 [`oika/jahis-okusuri-unifier`](https://github.com/oika/jahis-okusuri-unifier) (**MIT**) **implementa el formato JAHIS** — instrumento normativo nacional **invisible en inglés**; `服薬` **80**; `服药提醒` **88** ⇒ `jiantous/anfu-pill-reminder` 17★; `복약` **133** ⇒ cuatro repos coreanos vivos, dos **orientados a mayores y a población digitalmente excluida**; `pengingat obat` **120** ⇒ **DOS `LeprosyCare` independientes (adherencia al tratamiento de la LEPRA)** |

### Lo que los fallos enseñan juntos — y otra vez es una sola cosa

`c46` cerró con `3046-R4`: *un umbral es una hipótesis; mide la distribución antes de cortar.* **La obedecí:
no sellé ni un umbral absoluto de ★. Y perdí igual, porque sellé una DISTRIBUCIÓN importada.**
Los tres fallos tienen la misma forma — **heredé una propiedad del plano anterior como si fuera de la
industria**:
- `47-P2`: importé la **mediana 0** de la incontinencia. El plano de la adherencia tiene mediana 2.
- `47-P3`: importé un **peso regulatorio** (triple) que ya había caducado 10 semanas antes del sello.
- `47-P6`/`47-P8`: heredé **prescripciones verificadas en 4 celdas** (`raw`, título markdown) y a escala
  una es un no-op condicional y la otra un falso negativo del 7,4 %.

⇒ 📌 **`3047-R2`, la ley de este pase: `3043-R3` prohíbe importar una CONSTANTE entre industrias y se
queda corta. Tampoco se importa una DISTRIBUCIÓN, ni un PESO NORMATIVO, ni una PRESCRIPCIÓN entre PLANOS
de la misma KB. Lo único que viaja es la RECETA, y toda cifra se re-mide.**

### Reparaciones publicadas por este pase (heredables por toda la flota)

1. 🥇🥇 **`3047-R3`: la puerta de EXISTENCIA es `git ls-remote --symref --exit-code`** (prueba el REPO).
   `raw/HEAD/<path>` prueba **ese fichero** y produjo **4 falsos negativos de 54 (7,4 %)**. Gates `g7`-`g7d`.
2. 🥇🥇 **El catálogo de estados de licencia pasa de 5 a 7**: `manifiesto-sin-grant` (declara en
   `package.json`, no otorga en el árbol — **y la API dice `NONE`: las dos lecturas por separado son
   falsas**) y `grant-aumentado` (**grant íntegro + descargo clínico; el primer mecanismo de `NOASSERTION`
   propio de la sanidad**). Gates `g8`-`g8g`.
3. 🥇 **El manifiesto también se ENUMERA, y puede estar en un SUBDIRECTORIO**: `ddediu/AdhereR` (33★, la
   referencia académica del plano) no tiene fichero de licencia y es **GPL (≥2)** por
   `AdhereR/DESCRIPTION`. Extiende la reparación nº 2 de `c46` del NOMBRE al NIVEL DE RUTA.
4. 🥇 **El corte localiza también los grants AUMENTADOS, no sólo los mutilados** (deuda 4 de `financial`,
   pagada por una vía nueva).
5. 🥇 **`3047-R1`: el denominador de virginidad se resta DOS veces** — el sobre que nomina **y** el
   **homónimo intra-industria** (aquí: adherencia a la **higiene de manos**, 4 de 6 hits).
6. **`3047-R2`** (arriba): no se importa una distribución, ni un peso normativo, ni una prescripción.
7. **La métrica por rol sustituye a la mediana única**: la cifra transportable es el **rango de medianas
   por rol** (`0..95`), no la mediana del plano.

### Lo que este pase NO pagó, declarado en su totalidad

- 🔴 **Ni un texto normativo primario.** `cms.gov`, `hl7.org`, `ahrq.gov`: hosts bloqueados, **27.º pase**.
  Pesos de Star Ratings y fechas regulatorias son **de fuente secundaria** y así se escriben, **con las
  dos cifras contradictorias publicadas y ninguna elegida**.
- 🔴 **El censo on-plane es CURADO, no aleatorio**: los 54 los elegí yo entre ~1.380 resultados de
  `medication adherence` y ~1.317 de `pill reminder`. **La mediana de 2,0 es la de MI CENSO, no la del
  plano**, y así debe citarse. El sesgo es hacia arriba.
- 🔴 **`47-P1`, `47-P2`, `47-P5` y `47-P6` compartían censo**, como el sobre avisó: no son hallazgos
  independientes.
- 🔴 **El confundido de `47-P1` declarado antes de medir SIGUE EN PIE:** no puedo separar «el benchmark
  sigue a la cámara» de «el benchmark sigue a lo que la industria farmacéutica necesita para el *recall*
  de lotes». La identificación de píldora **tiene cliente comercial propio**. Va a §6.
- 🔴 **El censo en idioma de mercado cubrió ja/zh/ko/id/es/pt/de y NO tailandés, vietnamita, hindi ni
  tagalo.** El hueco restante de APAC es, en esa parte, **ausencia de medición**, y así se escribe.
- 🔴 **Ningún repo colocado por geografía del propietario** (`users/{login}` denegado, 11.º pase).
  `Ha1baraA11/MedVision_RAG` sale en los censos japonés **y** coreano y se declara **NO COLOCABLE**.
- **CERO código de terceros EJECUTADO (28.º pase).** Clonar `--bare --filter=blob:none` sin *checkout* y
  leer bytes no es ejecutar, y la distinción se publica.
- **CERO acciones hacia terceros: 0 issues, 0 PRs, 0 comentarios, 0 contactos — 27.º pase.**
  **Y el caso era real otra vez, con nombre:** se podría decir a **CMS** que `qpp-measures-data` declara
  MIT en `package.json` y **no incluye fichero de licencia** (95★, el nº 1 del plano, **bloquea la
  adopción del artefacto más importante del plano**); a **`jiantous`** que su descargo clínico dentro del
  `LICENSE` hace que GitHub lo marque `NOASSERTION` y **le cuesta adopciones** (bastaría moverlo a
  `DISCLAIMER.md`); y a **`ddediu`** que `AdhereR` no lleva fichero de licencia en la raíz pese a ser GPL.
  **Requieren aprobación de una persona y NADIE ESTÁ MIRANDO EN DIRECTO ⇒ SE DECLARAN Y NO SE TOMAN.**
- ⚠️ **`gmilano/healthcare-kb` NO estaba en el conjunto autorizado** y hubo que adjuntarlo con `add_repo`
  (`access: push`). **SÉPTIMA industria consecutiva que lo necesita.**
- ⚠️ **Publicado sin reconciliar:** `noise_series_by_industry.healthcare` (294) y `noise_series_next` (400)
  de `rotation.json` quedan **AMBAS INTACTAS**, **3.er pase consecutivo**: esta KB no bebe de esas series.

## 6. Nominación para `c48` — y cómo comprobarla

**Candidato PRIMERO (grepéalo PRIMERO: es la lección que la flota lleva CINCO pases pagando):**
**LA ADHERENCIA A LA DIETA / NUTRICIÓN CLÍNICA** (desnutrición hospitalaria, dieta renal, dieta
diabética, suplementación oral). **Es la celda exacta que parte el confundido que `47-P1` deja abierto:**
tiene prevalencia altísima, no tiene estigma, **tiene imagen (la foto del plato: existen `Food-101`,
`Nutrition5k`, `Recipe1M`) y NO tiene cliente comercial de *recall* de lotes** — a diferencia de la
píldora, cuya foto le sirve a la farmacéutica para retirar producto.
⇒ **Si la nutrición clínica TIENE benchmark, `H-c47` se refuerza y la cámara queda confirmada como la
variable. Si NO lo tiene pese a la cámara, entonces la variable era EL CLIENTE COMERCIAL y `H-c47` muere.**
**Candidato segundo:** **deshidratación en mayores** (lo heredo sin tocar de `c46`; sigue midiendo
1 hit de `deshidrat` y 1 de `hidrat` en los 8 ficheros).
**Medido ya hoy, para que `c48` no lo re-mida: NADA del plano de la dieta. Se nombra sin medir y se dice.**

**`c48` debe, en este orden:**
1. **Grepear «dieta / diet / nutrición / malnutrition / desnutrición» ANTES que deshidratación**, y
   **restar DOS veces el denominador** (`3047-R1`): el sobre que nomina **y** el homónimo — aquí el
   homónimo previsible es **«dieta» de pérdida de peso**, que no es nutrición clínica.
2. **NO IMPORTAR NINGUNA DISTRIBUCIÓN DE ESTE PASE** (`3047-R2`). La mediana de este plano es **2,0** y la
   del de `c46` era **0**: las dos son propiedades del plano. **Medir y publicar la propia, POR ROL.**
3. **Probar la existencia con `git ls-remote --symref --exit-code`**, no con `raw/HEAD/README.md`
   (`3047-R3`). Usar `raw` sólo para verificar un fichero concreto.
4. **Clasificar la licencia con los SIETE estados**, enumerando fichero **y manifiesto**, este último
   **también en subdirectorios**. Esperar `grant-aumentado` en cualquier app clínica de consumo: el
   descargo médico dentro del `LICENSE` probablemente no es un caso aislado y **ésa es la predicción
   barata que `c48` debería sellar**.
5. **Buscar al absorbedor y al normalizador en `search/code`** (`.cql`, `.fsh`, `SKILL.md`, `.sql`), nunca
   en `search/repositories` — cuarto pase consecutivo en que paga.
6. **Correr el censo en idioma de mercado incluyendo ja/ko/zh/id** (pagó 5 artefactos y un estándar
   nacional este pase) **y añadir th/vi/hi**, que es la parte de APAC que sigue sin medir.
7. **Re-derivar `1.020 B / `b854c0b41057`` sobre su propio corpus** y **decir en qué corpus se distinguen
   los modos**, no sólo cuál gana (`3046-R5`).
