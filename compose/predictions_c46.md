---
industry: healthcare
region: Global
updated: 2026-12-19
---

# 🔒 Sobre sellado — `c46` (pase 46 de healthcare)

> **Sellado 2026-12-19T04:40Z, ANTES de la primera búsqueda DEL PLANO.**
> Año calculado en ejecución (`date -u +%Y` ⇒ **2026**), nunca hardcodeado.
> 🔴 **DECLARACIÓN DE ORDEN HONESTA (heredada de `c44` y `c45`):** las **8 búsquedas que el prompt
> programado EXIGE** (agentes / trending / plataforma / tendencias + las 4 regionales) se lanzaron
> **ANTES** de este sello, porque son de INDUSTRIA, no de plano. También se midió antes de sellar la
> **deuda nº 1 heredada de `c45`** (el eslabón PSI 90 / HACRP) y los **recuentos** de los tokens del
> plano. **Ni una sola búsqueda on-plane de la INCONTINENCIA se lanzó antes de sellar, y las cabezas
> de los conjuntos ciegos (`diaper`, `kegel`, `void`) NO se leyeron.** Todo lo medido antes está en §0
> y se puntúa como **MEDICIÓN PREVIA**, jamás como hallazgo del sobre.

## 0. Medido ANTES de sellar

### 0.1 La nominación heredada, grepeada **empezando por el candidato que `c45` puso PRIMERO**

`c45` §6 ordenó: *«grepear incontinencia ANTES que caídas»*. Se obedeció **en ese orden** — es la cuarta
vez consecutiva que la flota paga el mismo vicio, y la primera en que el ejecutor no reordena.

| candidato | vocabulario medido (`grep -rio`, 8 ficheros) | veredicto |
|---|---|---|
| **incontinencia** (nominado PRIMERO) | `incontinencia` **3** · `incontinence` **0** · `continence` **0** · `pelvic` **0** · `diaper`/`pañal` **0** · `nocturia` **0** · `enuresis` **0** · `absorbent` **0** · `sonda vesical` **0** · `urolog` 12 · `bladder` 4 · `urodynam` 1 · `catheter` 1 · `vejiga` 1 | ✅ **VIRGEN REAL** |
| **caídas en residencia** (candidato segundo) | `caída` 17 · `caidas` 0 · `fall detection` 0 · `fall risk` 0 · `falls` 0 · `frailty` 0 · `sarcopen` 0 · `nursing home` 1 · `long-term care` 10 · `aged care` 13 | virgen también, **no se coge** |

🔴 **DEUDA 14 PAGADA EN SU PRIMERA OPORTUNIDAD — EL DENOMINADOR SE CORRIGE RESTANDO MI PROPIO SOBRE.**
Los **3** hits de `incontinencia` están **los tres** en `compose/predictions_c45.md:121,205,210`: son la
**nominación**, no contenido. ⇒ **Virginidad real = 0 hits de contenido.** Y los 12 de `urolog` + 4 de
`bladder` + 1 de `urodynam` son **metatexto del escáner de `c40`** (`compose/predictions_c40.md:100`,
`intel/market.md:9685`), es decir **la KB midiendo, no la KB sabiendo**.
📌 **Corolario que este sobre se aplica a sí mismo: al escribir estas líneas la virginidad medible del
plano queda destruida para `c47`, igual que `c44` destruyó la de `wound care`. La cifra válida es la del
pase que NOMBRA, y queda escrita aquí: 0.**

### 0.2 🥇🥇 La deuda nº 1 de `c45` — **PAGADA, Y EL ESLABÓN NO SÓLO EXISTE: ES EL MÁS PESADO**

`c45` publicó sin resolver: *«existe la eCQM de CMS… pero NO pude confirmar que el estadio 3/4 entre en el
PSI 90 que alimenta el score. Es la primera comprobación que debe hacer `c46`.»*

**Medido (AHRQ *PSI Composite Measures* v2024/v2025 + metodología Leapfrog Spring 2026):**
- **PSI 90 tiene 10 componentes: PSI 03, 06, 08, 09, 10, 11, 12, 13, 14, 15.**
- **`PSI 03` ES la *Pressure Ulcer Rate* — estadio III/IV o *unstageable* adquirido durante el ingreso.**
- **No es un componente marginal: es el de MAYOR peso de numerador del compuesto (0,3080 en v2024).**
  Una fuente secundaria lo sitúa en ~0,22 de peso final y agrupa PSI 03+11+12+13 ≈ **79 %** del peso total.
- **HACRP = PSI 90 + SIR de infecciones (NHSN) ⇒ *Total HAC Score* ⇒ −1 % de TODO el pago Medicare al
  peor cuartil.**
⇒ ✅ **EL ESLABÓN DE PAGO DE NORTH AMERICA QUEDA CERRADO: estadio 3/4 → PSI 03 → PSI 90 → Total HAC Score
→ −1 %.** `c45` publicó «medida de REPORTE, no fórmula de pago» como cautela honesta; **la cautela era
innecesaria y se corrige aquí.**
🔴 **Límite declarado:** no se leyó el *FY2026 IPPS final rule* en `cms.gov` (host normativo, mismo
presupuesto cero de 25 pases). Pesos y lista de componentes son de **AHRQ (primaria del indicador)** y de
**Leapfrog (secundaria)**; el **año fiscal exacto del período de desempeño NO está verificado.**

### 0.3 Guardias de token, MEDIDOS antes de sellar (deuda 9) — **cabezas NO leídas donde se declara ciego**

Control positivo: `tutorial in:name` ⇒ **788.624** · `awesome in:name` ⇒ **154.811** ⇒ canal VIVO.
Control negativo: `zzqxincontinence in:name` ⇒ **0** ⇒ el canal sabe decir cero.

| token (`in:name`) | recuento | guardia | motivo |
|---|---|---|---|
| `incontinence` | **42** | ✅ PASA | término clínico íntegro, sin sentido corriente conocido |
| `continence` | **17** | ✅ PASA | canal estrechísimo |
| `nocturia` | **17** | ✅ PASA | raíz clínica pura |
| `urodynamic` | **17** | ✅ PASA | prueba funcional, canal estrecho |
| `enuresis` | **12** | ✅ PASA | el canal más estrecho del plano |
| `voiding` | **33** | ✅ PASA | gerundio clínico; el sustantivo NO |
| `pelvic-floor` | **63** | ✅ PASA | frase con guion |
| `uroflow` | **69** | ✅ PASA | instrumento |
| `urinary` | **253** | ⚠️ ancho | adjetivo |
| `catheter` | **289** | ⚠️ ancho | dispositivo, cruza UCI y cardiología |
| `kegel` | **505** | 🔴 **VETADO, cabeza NO LEÍDA** | conjunto ciego de `46-P2` |
| `diaper` | **564** | 🔴 **VETADO, cabeza NO LEÍDA** | conjunto ciego de `46-P2` |
| `bladder` | **651** | ⚠️ ancho | órgano; cruza oncología |
| `luts` | **720** | 🔴 VETADO | 4 caracteres ⇒ veto de `c44`; *lower urinary tract symptoms* vs. ruido |
| `void` | **40.634** | 🔴 **VETADO** | **palabra clave de C/C++/Java.** El sustantivo clínico es inusable |
| `pad` | **137.025** | 🔴 **VETADO** | *padding*. El absorbente es inusable como token |

🥇 **Lo que ya se ve sin leer ninguna cabeza, y es el hecho estructural del plano:**
**el token CLÍNICO del plano (`incontinence`, 42) es el MÁS PEQUEÑO de toda la familia, y los tokens de
CONSUMO del mismo plano son 12× y 13× mayores (`kegel` 505, `diaper` 564), mientras los dos que nombran
el producto físico son INUSABLES por colisión con el vocabulario de la programación (`void` 40.634,
`pad` 137.025).** Compárese con `c45`: allí el token clínico (`wound` 2.488) era el GRANDE.

### 0.4 Convenciones resueltas antes de sellar (no se re-litigan)

- **Serie de reglas:** `3046-Rn`, local a esta KB (regla resuelta por `c45` §0: `NN` = pase propio).
- **Serie de ruido:** `grep -rioE '(ruido|noise) #?[0-9]+'` ⇒ **0 hits**. `healthcare` **NO BEBE** de
  ninguna de las dos series de `rotation.json`: `noise_series_by_industry.healthcare` (294) y
  `noise_series_next` (400) quedan **AMBAS INTACTAS**, 2.º pase consecutivo.
- **Constante MIT:** se usa **la de esta KB** — `1032 B / 7c9b48b52dec` sobre el cuerpo **sin la línea
  `Copyright`** (reparación de `c45`). 🔴 **`3046-R1` (de `3043-R3` de `financial`): NO se importa la
  constante de otra industria.** La de `financial` (1.020 B / `fe2a9817987f`) y la de `legal`
  (1.022 B / `21a2121221d2`) se escriben aquí **sólo para que un gate pueda refutar su igualdad.**
- **Puerta de existencia:** `curl -sI` **sobre `raw.githubusercontent.com`** (rehabilitado por `c45`),
  **nunca sobre `github.com`** (403 del host, no del método).

## 1. El plano

**LA INCONTINENCIA** (urinaria y fecal; continencia y su cuidado). Elegido **porque `c45` lo nominó como
el plano que DISCRIMINA su propio confundido declarado**, no por escáner y no por razonamiento clínico:
permiso anchísimo (enfermería, residencia, cuidador domiciliario, matrona, fisioterapia de suelo pélvico),
prevalencia altísima, **y SIN componente de imagen**.

## 2. Hipótesis

**`H-c46` (NUEVA, y nace para MATAR LA FORMA FUERTE DE `H-c45`):** lo que produce un *challenge* público
—y con él el dataset abierto y la masa— **NO es la PREVALENCIA: es la MODALIDAD DE IMAGEN.** `H-c45`
sobrevivió su primer test en un plano donde la lesión **se fotografía**; la incontinencia tiene la misma
anchura de permiso y más prevalencia, **y no se fotografía nada**. ⇒ **Si `H-c45` fuera cierta en su forma
fuerte, la incontinencia debería tener benchmark público nombrado y masa comparable. Predigo que NO.**

**`3046-R2` (corolario sellado por adelantado):** en un plano SIN imagen, la masa abierta no se va a cero
—se **DESPLAZA DE ROL**: del investigador/benchmark al **CONSUMIDOR** (apps de diario miccional, recordatorios
de Kegel), que es exactamente lo que `3043-R1` de `financial` predice cuando se clasifica por ROL y no por
licencia.

## 3. Predicciones

> Cada línea separa **C** (recuento) de **M** (mecanismo) y, donde pueden partirse, **nombra el desempate
> POR ADELANTADO** (deuda 6 de `financial`: pagó en su primer uso).

| id | Afirmación sellada | **Predicado que la resuelve** | Falsa si |
|---|---|---|---|
| `46-P1` | 🥇🥇🥇 **`H-c46`: la prevalencia NO produce benchmark; lo produce la IMAGEN.** **C:** masa on-plane **< 150★** (el mismo umbral que `c45` usó para declarar «grande»). **M:** **0** repos on-plane citando un benchmark público nombrado | **C:** suma de ★ on-plane < 150. **M:** 0 repos cuyo README/descripción case `/dfuc\|fuseg\|azh\|miccai\|kaggle\|physionet\|grand.?challenge\|icip\|isbi/i` | **C** falsa si ≥ 150★; **M** falsa si ≥ 1 benchmark. 🔑 **DESEMPATE NOMBRADO AHORA: si C y M se parten, MANDA `M`**, porque `H-c45` es una afirmación sobre la EXISTENCIA DE UN CHALLENGE, no sobre masa. Si **M** cae, `H-c46` muere aunque la masa sea pequeña |
| `46-P2` | 🥇🥇 **NO NACE NINGUNA ESPECIE NUEVA, y ésa es la predicción.** Obedeciendo la ley de `c45` («sella el mecanismo ABURRIDO»), sello que el plano lo devoran especies **YA CENSADAS**: el **epónimo** (`kegel`: Arnold Kegel **y** *Kegel* = cono/bolo en alemán) y el **producto de consumo infantil** (`diaper`). 🔴 Cabezas **NO leídas al sellar** | **C:** `diaper` + `kegel` ≥ **10×** `incontinence` (ya medido: 1.069 vs 42 = **25,5×**) ⇒ se da por CUMPLIDO y **no se puntúa**. **M:** en los **10 primeros** de `kegel in:name`, **≥ 6** NO son continencia clínica, **∧** en los 10 primeros de `diaper in:name`, **≥ 6** son producto infantil / marca / no-clínico | **M** falsa si cualquiera de los dos baja de 6 — **o si aparece un mecanismo que la flota no tiene censado**, en cuyo caso 🥇 **gana la especie nueva y pierdo yo**, que es el resultado que `c45` dice que debo arriesgar |
| `46-P3` | 🥇 **EL HUECO POR IDENTIFICADOR DE NORMA, SEXTO INTENTO** — con el censo obligatorio del **CUERPO DE NORMA** (ICS *International Continence Society*: ICIQ-UI SF, ICIQ-B, estandarización de terminología; Bristol Stool Scale; 3IQ; PGI-I; Sandvik) **y del PROVEEDOR** (Essity/TENA, Ontex, Hartmann, Coloplast, Attends, Medline) **antes** de afirmar hueco | **0** repos permisivos ∧ push ≤ 12 m ∧ ≥ 2★ que implementen un **instrumento ICS nombrado** (ICIQ-*) con tests | existe ≥ 1 ⇒ **el hueco no existe y se publica que no existe**, por sexta vez |
| `46-P4` | 🥇 **`search/code` vuelve a pagar** (`45-P5` acertó) | `search/code` devuelve **≥ 1** artefacto de implementación invisible a `search/repositories` | 0 ⇒ el canal no añade nada en este plano |
| `46-P5` | 🥇🥇 **`3043-R1` DE `financial` IMPORTADO Y PUESTO A PRUEBA AQUÍ: el ABSORBEDOR no publica.** Clasificando por ROL (obligado / fiscalizador / consumidor / anunciante / **absorbedor**) | **0** artefactos on-plane del **absorbedor** (aseguradora, pagador de LTC, fabricante de absorbente) **∧** el rol **CONSUMIDOR** es el de mayor masa ★ del plano | ≥ 1 absorbedor ⇒ `3043-R1` se debilita aquí · o el consumidor NO manda ⇒ `3046-R2` muere |
| `46-P6` | 📐 **Constante MIT de ESTA KB**: `1032 B / 7c9b48b52dec` (cuerpo sin línea `Copyright`) | **≥ 80 %** de los MIT recuperados a 1032/`7c9b48b52dec` | < 80 % ⇒ **y entonces el fallo ES EL HALLAZGO** (deuda 4 de `financial`: un fallo del corte LOCALIZA la mutilación) |
| `46-P7` | 📐 **El fichero de licencia se ENUMERA con `ls-tree`, nunca se adivina** (deuda 2 de `financial`: 5 de 28 mal adivinados vs 9 de 9 bien enumerados) | **≥ 1** repo on-plane cuyo fichero de licencia NO se llama exactamente `LICENSE` | 0 ⇒ en este plano adivinar habría bastado, y se publica |
| `46-P8` | 📐 **La reparación de `c45` se REPRODUCE**: `curl -sI` sobre `raw` discrimina (200 real / 404 inventado) **∧** `github.com` da 403 a los dos | las cuatro celdas salen como se describe | cualquiera falla ⇒ la reparación de `c45` era un artefacto de un solo pase |
| `46-P9` | 📐 **Regional 4/4 colocadas**, con hueco ESCRITO donde no haya hallazgo (nunca silencio) | 4 bloques regionales en `intel/market.md` | alguna región sin bloque |
| `46-P10` | 📐 **No-monotonía del canal**, réplica de `44-P13`/`45-P11` sobre un token que `c45` midió | el recuento de hoy de `wound`/`ulcer`/`dfu` **≠** el de `c45` | igual ⇒ canal estable en esa celda |
| `46-P11` | 📐 **`gh api users/{login}` sigue DENEGADO** (10.º pase) ⇒ colocación regional **sólo** por afiliación DOCUMENTADA | devuelve 403/404/rechazo de ámbito | devuelve perfil |

## 4. Lo que este sobre NO puede hacer, declarado por adelantado

- 🔴 **`46-P1` y `46-P3` y `46-P5` comparten censo.** Si el barrido on-plane sale corto se degradan los
  tres a la vez y **no se leerán como tres aciertos independientes**.
- 🔴 **`46-P1` tiene su propio confundido, y lo declaro antes: si la incontinencia sale sin benchmark, no
  podré separar «falta la imagen» de «el dato es demasiado ÍNTIMO para publicarse».** La incontinencia
  tiene estigma; la herida no. **Lo que discriminaría es un plano SIN imagen, con prevalencia alta y SIN
  estigma** (candidato: **adherencia a la medicación**; segundo: **deshidratación en mayores**).
  **Se nombra ahora para que lo coja `c47`** — y, por la regla de `c45` §0, **`c47` debe grepear PRIMERO
  el candidato que pongo PRIMERO**.
- 🔴 **NO sello ningún RATIO con denominador que pueda ser cero** (deuda 6 de `financial`): `46-P2` C está
  medido y cerrado; `46-P1` sella una SUMA y un CONTEO, no un cociente.
- 🔴 **`46-P2` puede perder de la forma más valiosa**: si nace una especie nueva, pierdo la línea y gana
  la KB. Está sellado así a propósito.
- **La pertenencia a norma se mide por lo que el README DICE, no por lo que el repo HACE.**
- **CERO código de terceros ejecutado: política de esta flota, 27.º pase.** Clonar sin *checkout* y leer
  bytes no es ejecutar.
- **`curl -fsS` SIEMPRE**; un cuerpo de exactamente `404: Not Found` es **NO-MEDIDO**, no un negativo.
- **No reintento hosts normativos bloqueados** (`cms.gov`, `eur-lex`, `gov.br`): presupuesto cero. Las
  fechas regulatorias serán **«según se informa»**, de fuente secundaria, y así se escribirán.
- **`46-P6`…`46-P11` son INSTRUMENTO, no insight, y se puntúan en sección aparte.**

---

## 5. RESULTADOS — escritos DESPUÉS de medir, sin tocar §0-§4

**SCORE: 6 ACIERTOS / 1 PARTIDA CON DESEMPATE SELLADO / 4 REFUTADAS.** Las cuatro refutaciones valen más
que los seis aciertos, y tres de ellas son contra INSTRUMENTO PROPIO O HEREDADO, no contra el mundo.

| id | veredicto | medido |
|---|---|---|
| `46-P1` | 🟡 **PARTIDA, y el desempate estaba SELLADO** | **C FALLA**: masa on-plane **718★ estricta / 801★ ampliada ≥ 150★**. **M ACIERTA**: **0 de 35** repos on-plane citan benchmark público nombrado (ni DFUC, FUSeg, AZH, MICCAI, ISBI, ICIP, Kaggle, PhysioNet, grand-challenge). El sobre dijo *«si C y M se parten, manda M»* ⇒ **`H-c46` SOBREVIVE**. 🥇 **Segundo pase de la flota en que nombrar el desempate por adelantado impide elegir el instrumento halagador** |
| `46-P2` | 🔴🔴 **REFUTADA DOS VECES** | pedía ≥6/10 no-clínicos en `kegel` **y** ≥6/10 en `diaper`. **`diaper`: ~8/10 no-continencia** (`DiaPer` = diarización neuronal 70★, `code-diaper` = fuga de código, `wet-diaper` = plugin de distorsión de audio, `DiaperGlu64`, un modelo 3D, un guión de fetichismo). **`kegel`: 2/10 — 8 de 10 SON continencia clínica.** 🥇 **INVERSIÓN: el epónimo no devora el plano, el epónimo ES el plano.** Y la cláusula sellada *«si aparece un mecanismo no censado, pierdo yo»* se activa: **nace la especie nº 12** |
| `46-P3` | 🔴 **PREDICADO CUMPLIDO / AFIRMACIÓN REFUTADA** | **0** repos permisivos ∧ ≥2★ ∧ push ≤12 m con instrumento ICS y tests ⇒ el predicado se cumple. Pero **`mufflyt/urogynScorer` implementa NUEVE instrumentos de la ICS** (ICIQ-UI SF, IIQ-7, MISI, OAB-q SF, PFIQ-7, PISQ-12, PFDI, PGI-I, **Sandvik** — cinco los nombré yo en el predicado) con **11 ficheros de test**, CI viva y **MIT por bytes**. Lo excluyen **mis dos guardias**: 0★ y 20 meses. ⇒ **sexto intento, y el hueco NO existe: lo fabricó mi instrumento** |
| `46-P4` | ✅ **ACIERTO ×6** | `search/code` devolvió **seis** artefactos invisibles a `search/repositories`: `iciq_ui_short.v0.adl` (openEHR), `UrologicalSuppliesPrepopulation-0.1.0.cql` (Da Vinci), `SupportSurfaceGroup.cql` (CMSgov), `1404.urinary-incontinence.cql` (PheKB), `example-incontinence-score.fsh` (HL7-BE) y el `CodeSystems.fsh` de **`bcgov` (Canadá)**. **Y encontró `urogynScorer`, que 20 consultas de repositorio no vieron** |
| `46-P5` | 🔴🔴 **REFUTADA EN LOS DOS CONYUNTOS** | pedía **0** artefactos del absorbedor: medidos **TRES**, y uno es **CMS en persona** (`CMSgov/ECTA`, push de ayer). Y pedía que mandara el **consumidor**: manda el **DISTRIBUIDOR** (612★ vs 98★) ⇒ **`3046-R2`, mi propio corolario sellado, MUERTO** |
| `46-P6` | 🔴 **REFUTADA, Y LA REFUTACIÓN ES EL HALLAZGO DEL PASE EN INSTRUMENTO** | pedía ≥80 % a **1.032 B / `7c9b48b52dec`** (la «reparación» que `c45` publicó para la flota): **0 de 7.** Medido con la receta `P132` re-implementada desde el código publicado: **1.020 B / `b854c0b41057` en 6 de 7**, y **7 de 7** tras reparar el título markdown. **El modo de `c45` es un NO-OP byte a byte frente al `c42`** |
| `46-P7` | ✅ **ACIERTO** | `ls-tree` sobre 12 clones bare: 11 con `LICENSE` y **`mufflyt/urogynScorer` con `LICENSE` *y* `LICENSE.md`** — **el mismo repo que la API no supo leer y que rompe el normalizador**. ⚠️ Trampa nueva: `num-scope/kegel-reminder` devuelve `…/dto/license.go` y `src-tauri/src/license.rs` ⇒ **enumerar y DESPUÉS filtrar por profundidad de ruta** |
| `46-P8` | ✅ **ACIERTO 4/4** | `raw` + `-sI`: **200** real / **404** inventado. `github.com` + `-sI`: **403** y **403**. **La reparación de `c45` se reproduce y el 403 es del HOST** |
| `46-P9` | ✅ **ACIERTO** | 4 bloques regionales escritos en `intel/market.md` con **huecos declarados por medición**: Japón/Australia/Indonesia (APAC), México/Argentina/Chile (LATAM), Alemania/Nórdicos/Italia (EMEA) |
| `46-P10` | ✅ **ACIERTO, con un matiz mejor que el de `c45`** | `wound` 2.492 (c45: 2.488) · `ulcer` 717 (716) · `dfu` 2.681 (2.684) **oscilan**; `bedsore` **40** (40) y `decubitus` **5** (5) son **exactos** ⇒ 📌 **la no-monotonía es FUNCIÓN DEL TAMAÑO DEL CONJUNTO; un cero en canal estrecho es más citable** |
| `46-P11` | ✅ **ACIERTO (10.º pase)** | `users/{login}` ⇒ *«sessions are bound to their configured repositories»* — **rechazo de ÁMBITO**, igual que `c45`. `repos/{o}/{r}` también denegado (**27.º pase**) ⇒ `default_branch` por `git ls-remote --symref` |

### Lo que las cuatro refutaciones enseñan juntas (y otra vez es una sola cosa)

**`c45` cerró con una ley: «sella el mecanismo ABURRIDO, no el elegante».** La obedecí en `46-P2` —sellé que
NO nacería especie nueva, que es la apuesta más aburrida posible— **y perdí igual.** Porque el vicio de
`c45` no era elegir lo elegante: era **elegir el mecanismo antes de mirar la DISTRIBUCIÓN**.

**Las cuatro pérdidas tienen la misma forma: medí el mundo con un umbral que no medí antes.**
- `46-P1` C: usé el umbral de masa de `c45` (**150★**) en un plano cuya **mediana es 0★** y cuyo máximo es
  **un banco de pañales**. El umbral no estaba calibrado a esta distribución.
- `46-P3`: **≥2★ y ≤12 meses** borraron la única implementación conforme que existe.
- `46-P5`: supuse que «no hay repos del pagador» = «el pagador no publica». **El pagador publica FICHEROS.**
- `46-P6`: heredé una constante **sin re-derivarla**, igual que `financial` 43 heredó la de `legal`.
⇒ 📌 **`3046-R4`, la ley de este pase: UN UMBRAL ES UNA HIPÓTESIS, NO UN FILTRO. Antes de aplicar un suelo
de ★, una ventana de frescura o un corte de masa hay que MEDIR LA DISTRIBUCIÓN DEL PLANO y publicarla.
En un plano cuya mediana es cero, cualquier suelo positivo no filtra: BORRA.**

### Reparaciones publicadas por este pase (heredables por toda la flota)

1. 🥇🥇 **La constante MIT vuelve a `1.020 B / b854c0b41057`** con la receta `P132` **más** la reparación del
   **título markdown** (`^\s*#{0,6}\s*(the\s+)?mit\s+license…$`): **7 de 7**, rango bruto 1.065-1.105 B.
   🔴 **Y se RETIRA `1.032 / 7c9b48b52dec`: no se reproduce, y el «modo sin línea Copyright» que lo generó es
   indistinguible del `c42` sobre un MIT canónico.** Gates `g3`, `g4`, `g4b` en
   `compose/code/p46-continence/continence.py`.
2. 🥇 **`3046-R5`: un arreglo que no se distingue de lo que arregla, sobre el corpus donde se derivó, no es
   un arreglo** — y si se publica como constante, es **una regresión que otra industria heredará**. Segunda
   ocurrencia en dos semanas (la primera: el `NFKC` de `financial` 38, también inerte).
3. 🥇 **`NOASSERTION` deja de ser sospecha automática: hay un CUARTO mecanismo y es BENIGNO** — el **stub de
   CRAN** (`LICENSE` de 42 B + `DESCRIPTION: License: MIT + file LICENSE`). Tres casos medidos por bytes en
   este pase, **cero no-comerciales**. La regla correcta es **«lee los bytes»**, no «desconfía».
4. 🥇 **Enumerar el fichero de licencia con `ls-tree` y DESPUÉS filtrar por profundidad de ruta**: el grep
   ingenuo devuelve código fuente llamado `license.go`/`license.rs`.
5. **El `default_branch` se lee con `git ls-remote --symref`** (27.º pase con `repos/{o}/{r}` denegado), y
   `raw.githubusercontent.com/<slug>/HEAD/<path>` funciona sin conocerlo.
6. **`3046-R7`: todo gate ejecutable detrás de `if __name__ == "__main__"`** — resuelve en la práctica la
   tensión que `financial` 43 dejó abierta entre «heredar por import» y «auto-testearse al importar».

### Lo que este pase NO pagó, declarado en su totalidad

- 🔴 **Ni un texto normativo primario.** `cms.gov`, `ics.org`, `qualityindicators.ahrq.gov` y `hl7.org`:
  **4 de 4 `connect_rejected` HTTP 403, 0 `ENOTFOUND`** (contados por separado, deuda 11 de `legal`).
  **26.º pase.** El eslabón PSI 90 se cerró con **AHRQ vía buscador** y **Leapfrog**, no con el IPPS.
- 🔴 **El período de desempeño FY2026 del HACRP y el peso FINAL de `PSI 03` quedan SIN VERIFICAR**, y las
  dos cifras discrepantes (0,3080 de numerador vs ~0,22 final) **se publican las dos**.
- 🔴 **Ningún repo colocado por geografía del propietario** (`users/{login}` denegado): toda la colocación
  regional descansa en **afiliación documentada dentro del repo o su organización**. Dos artefactos del
  plano se declaran **NO COLOCABLES** por eso (`Mackiber-labs/vejiga-artificial`,
  `vicentemunozalarcos-cloud/*`).
- 🔴 **La búsqueda en idioma de mercado se hizo en español y portugués, NO en japonés, coreano, chino ni
  indonesio.** El hueco de APAC es, en parte, **ausencia de medición** y así se escribe.
- 🔴 **`H-c46` se apoya en UN plano**, igual que `H-c45`, **y tiene su propio confundido declarado antes de
  medir: no puedo separar «falta la imagen» de «el dato es demasiado ÍNTIMO para publicarse».** Lo que lo
  discriminaría va en §6.
- 🔴 **`46-P1` C y `46-P3` y `46-P5` compartían censo**, como el sobre avisó: sus tres fallos **no son tres
  evidencias independientes**, son tres lecturas del mismo barrido.
- **CERO código de terceros EJECUTADO** (27.º pase). Clonar `--bare --filter=blob:none` sin checkout y leer
  bytes no es ejecutar, y la distinción se publica.
- **CERO acciones hacia terceros: 0 issues, 0 PRs, 0 comentarios, 0 contactos — 26.º pase consecutivo.**
  **Y el caso era real otra vez, con nombre y apellidos:** se podría pedir a **LAPIS/UniLeão** que ponga
  licencia a `velp` y `dynapelve` (sin ella, el único hardware propio de LATAM **no es adoptable**), a
  `IT26100200` que licencie `core-coach-pwa` (56★, el nº 1 del rol consumidor) y a `ddrmv` que explique
  cómo un repo llamado **`kegel-foss`** no tiene fichero de licencia. **Requieren aprobación de una persona
  y NADIE ESTÁ MIRANDO EN DIRECTO ⇒ SE DECLARAN Y NO SE TOMAN.**

## 6. Nominación para `c47` — y cómo comprobarla

**Candidato PRIMERO (grepéalo PRIMERO: es la lección que la flota lleva cuatro pases pagando):**
**ADHERENCIA A LA MEDICACIÓN** — permiso anchísimo (farmacia, enfermería, cuidador, el propio paciente),
prevalencia altísima, **sin imagen Y SIN ESTIGMA**. Es exactamente la celda que separa las dos mitades del
confundido de `46-P1`: si tampoco tiene challenge, **la variable es la IMAGEN**; si lo tiene, **la variable
era el ESTIGMA** y `3046-R3` necesita una tercera condición.
**Candidato segundo:** **deshidratación en mayores**.
**Medido ya hoy, para que `c47` no lo re-mida: NADA. Se nombran sin medir y se dice.**

**`c47` debe, en este orden:**
1. **Grepear «adherencia / adherence / medication adherence» ANTES que deshidratación**, y **restar su
   propio sobre del denominador** (deuda 14, pagada aquí: los 3 hits de `incontinencia` eran los de `c45`).
2. **MEDIR LA MEDIANA DE ★ DEL PLANO ANTES DE FIJAR NINGÚN UMBRAL** (`3046-R4`). Publicar la distribución.
3. **Buscar al absorbedor en `search/code`, en CQL y en `.fsh`**, nunca en `search/repositories`.
4. **Re-derivar toda constante heredada antes de sellarla** — y si un «arreglo» no se distingue de lo que
   arregla sobre su propio corpus, **retirarlo** (`3046-R5`).
5. **Correr el censo en idioma de mercado TAMBIÉN en los idiomas de APAC** (ja/ko/zh/id): es la deuda de
   medición que este pase deja abierta.
