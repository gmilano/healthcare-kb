---
industry: healthcare
region: Global
updated: 2026-12-16
---

# 🔒 Sobre sellado — `c41` (pase 41 de healthcare)

> **Sellado 2026-12-16T02:40Z, ANTES de la primera `WebSearch` de este pase.**
> Año calculado en ejecución (`date -u +%Y` ⇒ **2026**), no hardcodeado.
> Copia byte a byte en el scratchpad para re-verificar al final.

## 0. La nominación, auditada ANTES de sellar — **la aritmética sale EXACTA por CUARTA vez y la conclusión es FALSA, y el fallo es de una especie que esta KB no tenía**

Aplico las reglas heredadas (`financial` 40: una nominación es una afirmación SOBRE la KB y se
comprueba; `c38`: excluir el bloque que la contiene; `c40`: medir ÓRGANO + ESPECIALIDAD +
PROCEDIMIENTO). Bloque excluido: `intel/market.md` ≥ línea 8732 (la sección de nominación de `c40`).

| familia | grafía | `c40` publicó | **`c41` mide (bruto)** | **excluyendo el bloque** | veredicto |
|---|---|---|---|---|---|
| especialidad | `radiotherap` | 0 | 1 | **0** | ✅ exacto |
| órgano/estructura | `radiation oncology` | 0 | 0 | **0** | ✅ exacto |
| procedimiento | `brachytherap` | 0 | 2 | **0** | ✅ exacto |
| — | `tomotherap` `imrt` `vmat` `proton therapy` `gamma knife` `cyberknife` | — | **0** | **0** | ✅ virgen |
| — | `fraction` `contour` | — | **0** | **0** | ✅ virgen |
| **ARTEFACTO** | **`dose`** | **NO MEDIDO** | **103** | **99** | 🔴 **EL PLANO NO ESTÁ VIRGEN** |
| **ARTEFACTO** | **`dicom-rt`** | **NO MEDIDO** | 3 | **0** | ⚠️ sólo en el bloque |
| **ARTEFACTO** | **`linac`** | **NO MEDIDO** | 1 | **0** | ⚠️ sólo en el bloque |
| **ARTEFACTO** | **`dvh`** | **NO MEDIDO** | **2** | **2** | 🔴 activo heredado vivo |
| lengua latina | `radioterapia` | **NO MEDIDO** | 16 | **11** | 🔴 **ídem** |
| lengua latina | `oncolog` | **NO MEDIDO** | 33 | **31** | 🔴 **ídem** |

⇒ ✅ **CUARTA reproducción exacta consecutiva de un recuento heredado en las tres familias que `c40`
midió.** 🔴 **Y aun así la conclusión «virgen en las TRES» es FALSA: el pase `c28` (2026-12-09, «el
substrato de la DOSIS») YA MIDIÓ LA CABEZA DEL ÍNDICE DE RADIOTERAPIA** y la publicó en
`repos/foundations.md:1872-1905`, `intel/trends.md:3066`, `repos/trending.md:981` e `intel/market.md:8039`:
`SlicerRt/SlicerRT` **159★ MIT**, `brianmanderson/Dicom_RT_and_Images_to_Mask` **110★ GPL-3.0**,
`hdclark/DICOMautomaton` **91★**, `medicalphysics/OpenXRayMC` 31★ GPL-3.0. **`c28` llegó a escribir la
frase literal «"dose" en abierto significa RADIOTERAPIA».**

🥇🥇🥇 **HALLAZGO DISPONIBLE ANTES DE BUSCAR — LA SÉPTIMA REGLA DEL GUARDIA, Y ES LA QUE EXPLICA POR QUÉ
LAS TRES FAMILIAS DE `c40` DAN CERO SOBRE UN PLANO YA CENSADO: las tres son CLÍNICAS. Un plano cuyo
software se nombra por su ARTEFACTO o su FORMATO DE DATOS es INVISIBLE a las tres.** Los cuatro repos
que `c28` censó se llaman `SlicerRT`, `Dicom_RT_and_Images_to_Mask`, `DICOMautomaton` y `OpenXRayMC`:
**ni uno contiene `radiotherap`, `brachytherap` ni `radiation oncology`.** 📌 **Regla 7: ARTEFACTO /
FORMATO es una CUARTA familia, y es la única que atrapa los planos intensivos en física.**

🥇🥇 **Y el filo que lo convierte en ley y no en anécdota: `c28` PUBLICÓ la regla que explica su propio
hallazgo —«EL TOKEN QUE NOMBRA EL ARTEFACTO ES LIMPIO; lo que nombra el CONCEPTO es ruido»— trece pases
antes de que `c40` construyera un guardia hecho SÓLO de tokens de concepto.** ⇒ **Esta KB no se
contradijo por falta de datos: se contradijo porque la regla 6 se construyó sin grepear la regla de
`c28`. Una regla nueva debe comprobarse contra las reglas YA PUBLICADAS, igual que una nominación se
comprueba contra el corpus.**

### Lo que esto le REGALA a este pase en vez de quitarle

**No invalida la nominación: la convierte en la mejor de la flota.** `c28` midió la cabeza del índice de
radioterapia **como CONTAMINANTE del plano de protección radiológica**, es decir **sin un solo sesgo a
favor de la hipótesis que hoy se prueba** — es un brazo de comparación ciego, verificado, y gratis.
⇒ **El test pre-registrado de `Trend 186` se puede puntuar contra datos que esta KB ya posee, y encima
medidos por un pase que no sabía que los estaba midiendo.** 🔴 **Pero el censo de este pase se levanta
FRESCO y se re-verifica: lo heredado entra como brazo de comparación, NO como fila publicada de nuevo.**

## 1. El plano bajo prueba — la **RADIOTERAPIA / oncología radioterápica**

Teleterapia (acelerador lineal, IMRT/VMAT, protones) + braquiterapia + el tren de datos que las sostiene
(DICOM-RT: RTSTRUCT / RTPLAN / RTDOSE, DVH, planificación, QA de dosis). **La oncología de PRECISIÓN y
los modelos de datos oncológicos (mCODE, OMOP Oncology CDM, `genomoncology/biomcp`, `OHDSI/OncologyWG`)
quedan EXCLUIDOS del censo on-plane** — son el plano adyacente que ya está censado y son la razón de los
31 hits de `oncolog`. Recomendación nº 1 de `c40`.

## 2. El guardia de degeneración — **SIETE reglas, y las cortas las MIDO en vez de suponerlas**

Reglas: (1) ninguna alternativa subcadena, (2) ninguna < 4 caracteres sin anclar, (3) **leer los
`grep -o` antes del recuento**, (4) frase en TODAS las variantes de separador (`espacio - _ .`) **y
además CONCATENADA**, (5) README en `{README,Readme,readme} × {.md,.MD,.rst,.txt,.markdown}`,
(6) ÓRGANO + ESPECIALIDAD + PROCEDIMIENTO, (7) **+ ARTEFACTO/FORMATO + LENGUA LATINA** (nueva, §0).

| token | len | guardia | **motivo MEDIDO sobre esta KB (no supuesto)** |
|---|---|---|---|
| `rt` | 2 | 🔴 **VETADO ABSOLUTO** | **5.832 hits** medidos: 5.032 `rt` minúscula dentro de palabra corriente. El veto que `c40` predijo por longitud queda **confirmado por recuento**, no por regla |
| `dvh` | 3 | ⚠️ **LECTURA** | 2 hits, **los dos de `c28`** y los dos ON-PLANE ⇒ es señal, no ruido |
| `imrt` `vmat` | 4 | ✅ **PASAN** | **0 hits**: canal virgen Y limpio (no mudo: el plano existe, lo probó `c28`) |
| `dose` | 4 | ⚠️ **LECTURA OBLIGATORIA** | 99 hits fuera del bloque; `⊂ dosed, overdose, dosen`. **Es el token que delató el plano y a la vez el más sucio** |
| `beam` | 4 | 🔴 **VETADO** | 5 hits y **4 son `beamforming` de ULTRASONIDO/audio** |
| `plan` | 4 | 🔴 **VETADO sin anclar** | vocabulario nuclear del software (planificador, roadmap) — **la especie `access` de `40-P4`** |
| `linac` `brachytherap` `tomotherap` `fraction` `contour` `rtstruct` `rtplan` `rtdose` | 5-11 | ✅ **PASAN** | vocabulario seguro del plano |
| `oncolog` | 7 | ⚠️ **DESAMBIGUAR** | pasa por longitud pero **colisiona con el plano de oncología de datos ya censado (31 hits) ⇒ exige segundo término de modalidad** |

🥇 **Corrección honesta de mi propia expectativa, hecha ANTES de buscar, y es la SEGUNDA vez seguida que
la especie se acierta y el EJEMPLAR se falla: `c40` predijo que `beam` lo ensuciarían las
TELECOMUNICACIONES, la construcción (viga) y Apache Beam. La KB dice que el contaminante real es el
BEAMFORMING DE ULTRASONIDO — es decir, OTRA MODALIDAD DE IMAGEN MÉDICA, dentro de la propia medicina.**
📌 **Exactamente el mismo modo de fallo que `aki` en `c40` (predije gerundios ingleses, salió
romanización japonesa). Dos pases seguidos: el veto acierta, el motivo falla. La regla 3 («leer antes de
contar») es lo único que separa un veto correcto de un veto correcto POR CASUALIDAD.**

## 3. Predicciones

`41-P2` y `41-P3` son **mutuamente excluyentes por diseño** (**décima** industria consecutiva con par
excluyente). **Toda frontera es un predicado aritmético.** Predicado y afirmación usan el MISMO término
de licencia (`G39-6`). **Umbrales de ★ calibrados ANTES de sellar contra la cabeza heredada de `c28`
(159★/110★/91★), que es el arreglo de `G40-9`: en este plano un suelo de 5★ SÍ muerde.**

| id | Afirmación sellada | **Predicado que la resuelve** | Falsa si |
|---|---|---|---|
| `41-P1` | 🥇🥇🥇 **`Trend 186` BAJO LA PRUEBA DISEÑADA PARA MATARLA.** *«La intensidad de infraestructura del MUNDO no produce código de infraestructura en el ÍNDICE: el índice recibe la capa BARATA DE ESCRIBIR».* La radioterapia es el par casi perfecto de la diálisis en capital físico, **pero su artefacto característico es FÍSICA CARA DE ESCRIBIR** | **masa de ★ on-plane en repos de MOTOR/FÍSICA/FORMATO ≥ 50 %** (README o nombre casa `/dose engine\|monte carlo\|dicom.?rt\|rtstruct\|rtplan\|rtdose\|dvh\|treatment plan\|linac\|brachy\|dosimetr\|gamma (analysis\|index)\|TPS/i`) | **< 50 % ⇒ `Trend 186` SOBREVIVE** a la prueba más dura que esta KB sabe construirle |
| `41-P2` | 🎯 **La radioterapia enseña MOTOR en el índice**: el plano publica física, no cuadernos | **≥ 50 %** de la masa de ★ on-plane en el brazo motor/física/formato de `41-P1` | < 50 % |
| `41-P3` | ⚔️ **Excluyente con `41-P2`: el índice recibe la capa barata PASE LO QUE PASE** — también aquí sale predicción sobre cohorte | **≥ 9 repos** del censo casan `/predict\|cohort\|survival\|mortality\|risk score\|machine learning\|dataset\|classif\|segmentation/i` **y** el brazo motor sale **< 50 %** | ≤ 8 repos, o motor ≥ 50 % |
| `41-P4` | 📐 **ESPECIE sellada, EJEMPLAR EN BLANCO** (arreglo de `financial` 40, **quinta** cobranza). Especie: **el término clínico ES palabra nuclear del vocabulario del PROPIO software** — reproducción PREDICHA de la especie `access` de `40-P4`. Candidatos: **`plan`** (planificación de tratamiento vs. planificador/roadmap) y **`beam`** (Apache Beam / beamforming). Conjunto de comparación: **la grafía abierta sale inutilizable y la frase entrecomillada `"treatment planning"` sale limpia** | la cabeza de la grafía abierta casa `/roadmap\|project\|sprint\|kanban\|apache beam\|beamform\|planner app/i`, **y** la frase entrecomillada en las 4 variantes de separador **+ concatenada** sale on-plane | la grafía abierta sale on-plane, **o** la contaminación es de otra especie, **o** la frase sale igual de sucia |
| `41-P5` | 🥇 **EL ENTREGABLE BARATO por identificador de norma** (método `c37`). No existe librería **PERMISIVA** viva que implemente el **QA de dosis por norma de la AAPM** (**TG-218** tolerancias de gamma, **TG-119** commissioning de IMRT, **TG-275** chequeo de plan) | **0 repos** con licencia **PERMISIVA** (MIT/Apache-2.0/BSD) **y** push ≤ 12 m **y** **≥ 5★** cuyo README nombre `TG-218`, `TG-119`, `TG-275` o `gamma index/analysis` | existe ≥ 1 **permisivo** ⇒ el hueco no existe y se dice |
| `41-P6` | 🥇 **EL HUECO DE INTERCAMBIO TIENE DUEÑO: el plan de tratamiento es propietario** (Varian/Siemens **Eclipse**, Elekta **Monaco**, RaySearch **RayStation**, Accuray). No hay implementación abierta que lea/escriba sus formatos nativos | censo por MARCA **y** por FORMATO (lección de `c39`): **0 repos permisivos** que declaren leer formato NATIVO de TPS, validado **POR LA CABEZA**, no por `total_count`. **DICOM-RT no cuenta: es el formato de INTERCAMBIO, no el nativo** | existe ≥ 1 |
| `41-P7` | 🥇🥇 **LA PRUEBA QUE PUEDE MATAR LA HIPÓTESIS REGIONAL SUCESORA.** `Trend 187` murió en `c40` (el código llegó a 3/4). Sucesora sellada aquí: *«el código on-plane se concentra donde está el FABRICANTE del aparato, no donde está el paciente»*. Varian=EE.UU., Elekta=Suecia, Accuray=EE.UU., RaySearch=Suecia | **≥ 70 % de la masa de ★ on-plane con afiliación DOCUMENTADA** cae en North America ∪ EMEA | < 70 % ⇒ la sucesora muere en su primera salida y se publica muerta |
| `41-P8` | **Regional 4/4 colocadas**, con hueco ESCRITO donde no haya hallazgo (nunca silencio) | 4 bloques regionales presentes en `intel/market.md` | alguna región sin bloque |
| `41-P9` | 📐 **Instrumento latino, SÉPTIMA corrida**: la grafía ACENTUADA muere y la lisa vive | `radioterapia in:name` > 0 ∧ `oncología in:name` = 0 ∧ `oncologia in:name` > 0 | la acentuada > 0, o la lisa = 0 |
| `41-P10` | 📐 **Instrumento**: `gh api users/{login}` sigue **DENEGADO** (**quinto** pase) ⇒ toda ubicación regional se apoya en afiliación DOCUMENTADA dentro del repo | la llamada devuelve 403/denegado | devuelve perfil |
| `41-P11` | 📐 **Constante MIT, receta `c37`+`c38`+`c40`**: **1.020 B** en **≥ 8 de 10** ficheros MIT del plano, **publicando el normalizador junto al hash** (arreglo de `G40-8`) | NFKC, plegar comillas, quitar título+copyright, corte de palabras | < 8/10 |
| `41-P12` | 📐 **Pre-filtro de esponjas** (`^-`): `40-P12` demostró que SÍ dispara en planos pequeños. Este plano es GRANDE (cabeza 159★) ⇒ **sello que NO dispara** | ningún repo on-plane con nombre `^-` | aparece ≥ 1 |
| `41-P13` | 📐 **La deuda pre-registrada de `c40`, cobrada**: `isbt` es el acrónimo más limpio del CORPUS (50/51), pero la racha «cero acrónimos limpios» se midió sobre el ÍNDICE. Sello que **`isbt in:name` en el índice sale SUCIO** y la racha sobrevive | la cabeza de `isbt in:name` NO es medicina transfusional | sale limpio ⇒ **primer acrónimo limpio del índice en 24 pases** |
| `41-P14` | 📐 **La regla 7 pre-registrada para `c42`**: mido ya las CUATRO familias sobre la anestesia (candidata virgen de `c40`) y sello que **la familia ARTEFACTO la descalifica aunque las tres clínicas la aprueben** — mismo diseño que mató a `40-P13` | `anesthe` < 5 ∧ `intubat` < 5 **pero** (`capnograph` ≥ 5 ∨ `ventilator` ≥ 10 ∨ `infusion pump` ≥ 5) | las cuatro salen bajas ⇒ anestesia virgen de verdad y la regla 7 no discrimina ahí |

## 4. Lo que este sobre NO puede hacer, declarado por adelantado

- 🔴 **EL CONFUNDIDO DE `41-P1`, DECLARADO ANTES DE MEDIRLO.** Si el motor gana, eso mata `Trend 186`
  pero **no identifica al sustituto**: «física cara» y «el plano tiene un ESTÁNDAR DE INTERCAMBIO
  PUBLICADO (DICOM-RT)» están perfectamente confundidos en la radioterapia. La diálisis no tiene
  estándar abierto de máquina (`40-P6`) **y** no tiene motor; la radioterapia tiene los dos. **Este pase
  puede FALSAR `Trend 186`; no puede nombrar a su sucesora.** Lo que discriminaría es un plano con
  estándar abierto y física barata (p. ej. la espirometría), y **este pase no lo tiene**.
- 🔴 **El brazo heredado de `c28` se midió con el token `DICOM dose`, no con el censo on-plane de este
  pase.** Si los dos censos discrepan, **gana el de este pase** y la discrepancia se publica como dato,
  no se promedia.
- **No puedo ubicar ningún repo por el perfil de su dueño** (`41-P10`). Donde no haya afiliación
  documentada **NO se afirma región**.
- **No reintento los hosts bloqueados** (`G38-6`: allowlist de sesión). **Cero presupuesto en ello.**
- **La pertenencia a norma la mido por lo que el README DICE, no por lo que el repo HACE.**
  **Cero código de terceros ejecutado es política de esta flota.**
- **`41-P9` … `41-P14` son instrumento, NO insight**, y se puntúan en sección aparte.
- Si **`41-P2` y `41-P3` fallan las dos**, el eje motor/cohorte hay que **REPARARLO**, no descartarlo.
- **Riesgo de tamaño, declarado ahora y no cuando vea el número:** si el censo on-plane no llega a
  **15 repos verificados**, `41-P1`, `41-P2` y `41-P3` se declaran **NO MEDIBLES por tamaño de muestra**.
  Dado que `c28` ya vio 159★/110★/91★, **este riesgo se declara BAJO, y por eso el suelo de 5★ de
  `41-P5` no puede cumplirse vacuamente como le pasó a `40-P5`.**
