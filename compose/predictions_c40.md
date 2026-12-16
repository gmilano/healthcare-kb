---
industry: healthcare
region: Global
updated: 2026-12-16
---

# 🔒 Sobre sellado — `c40` (pase 40 de healthcare)

> **Sellado 2026-12-16T01:36Z, ANTES de la primera `WebSearch` de este pase.**
> Año calculado en ejecución (`date -u +%Y` ⇒ **2026**), no hardcodeado.
> Copia byte a byte en el scratchpad para re-verificar al final.

## 0. La nominación, auditada ANTES de sellar — **la aritmética sale EXACTA por tercera vez y la CONCLUSIÓN aun así estaba incompleta**

Aplico las dos reglas heredadas (`financial` 40: una nominación es una afirmación SOBRE la KB y se
comprueba; `c38`: excluir el bloque que la contiene, o mides tu propia tinta).

| grafía | `c39` publicó | **`c40` mide (bruto)** | **excluyendo el bloque de nominación** | veredicto |
|---|---|---|---|---|
| `nephrolog` | 0 | 2 | **0** | ✅ exacto |
| `dialysis` | 1 | 4 | **1** (`intel/trends.md:3866`) | ✅ exacto |
| `diálisis` | — | 9 | **0** | ✅ virgen |
| `hemodial` | — | 1 | 0 | ✅ virgen |
| `peritoneal` | — | **0** | 0 | ✅ virgen |
| **`kidney`** | **NO MEDIDO** | **52** | **52** | 🔴 **EL PLANO NO ESTÁ VIRGEN** |
| **`transplant`** | **NO MEDIDO** | **71** | **71** | 🔴 **ídem** |
| `renal` | — | 7 | 7 (4 = `renalreg`, 1 = `adrenal`) | 🔴 activo heredado vivo |

⇒ ✅ **TERCERA reproducción exacta consecutiva de un recuento heredado** (`c39` midió antes de escribir
su sección y por eso cuadra al dígito). **Pero el recuento exacto se hizo sobre un conjunto de tokens
INCOMPLETO.** Los 52 hits de `kidney` y los 71 de `transplant` son el **pase `c19` (2026-12-02), «el
plano del ÓRGANO»** —`kidney_solver`, `KidneyExchange`, `OpenKPD`, `kpd_opt`, `kpd-mexico-optimizer`,
HLA/`py-ard`— y **`renalreg/radar` (AGPL-3.0, 7★, push 2026-12-07) ya está censado** en
`repos/trending.md:974` y `verticals/solutions.md:968`.

🥇🥇🥇 **HALLAZGO DISPONIBLE ANTES DE BUSCAR — LA SEXTA REGLA DEL GUARDIA, Y ES DE COBERTURA, NO DE
ORTOGRAFÍA: un plano clínico se nombra con TRES familias de token independientes —ÓRGANO, ESPECIALIDAD
y PROCEDIMIENTO— y `c39` midió dos.** La especialidad (`nephrolog`) y el procedimiento (`dialysis`)
dan 0 **porque son específicos de la modalidad**; el **órgano** da 52 **porque un órgano sirve a VARIAS
modalidades**. 📌 **El órgano es exactamente el token que colisiona con los planos adyacentes, así que
es el único de los tres que NO se puede omitir.**

### Lo que esto le REGALA a este pase en vez de quitarle

**No invalida la nominación: la afila.** Diálisis y trasplante son **las dos modalidades de UNA misma
enfermedad (ERC terminal / ESRD)**, con **los mismos pacientes, el mismo registro (USRDS y
equivalentes) y el mismo financiador**, pero con infraestructura y reembolso radicalmente distintos.
⇒ **`c19` ya midió el brazo TRASPLANTE y publicó «GPL-2.0 arriba, MIT abajo» ⇒ esta KB ya POSEE el
brazo de comparación, verificado, sin gastar un solo presupuesto de búsqueda en él.** Es el par
controlado más barato que ha tenido esta flota.

## 1. El plano bajo prueba — la **DIÁLISIS / terapia de reemplazo renal (TRR)**

Hemodiálisis + diálisis peritoneal. **El trasplante queda EXCLUIDO del censo on-plane y se usa como
BRAZO DE COMPARACIÓN heredado de `c19`.** Encargo nº 3 y nº 5 de `c39`.

## 2. El guardia de degeneración — **SEIS reglas, y las cortas las MIDO en vez de suponerlas**

Reglas: (1) ninguna alternativa subcadena, (2) ninguna < 4 caracteres sin anclar, (3) **leer los
`grep -o` antes del recuento**, (4) frase en TODAS las variantes de separador (`espacio -  _ .`),
(5) README en `{README,Readme,readme} × {.md,.MD,.rst,.txt,.markdown}`, (6) **ÓRGANO + ESPECIALIDAD +
PROCEDIMIENTO** (nueva, §0).

| token | len | guardia | **motivo MEDIDO sobre esta KB (no supuesto)** |
|---|---|---|---|
| `aki` | 3 | 🔴 **VETADO** | 12 hits, **12 contaminantes, 0 reales**: `saaki` ×6, `yamazakikeisuke` ×4, `toyonakibirthtrauma` ×2 |
| `ckd` | 3 | 🔴 **VETADO** | 12 hits → **9 = `duckdb`**, 2 = `iblockdata`, **1 real** |
| `urr` | 3 | 🔴 **VETADO** | 35 hits, **todos castellano corriente**: `recurrente`, `ocurre`, `ocurrencias` |
| `krt` | 3 | 🔴 **VETADO** | 0 hits: canal mudo, no limpio |
| `renal` | 5 | ⚠️ **LECTURA** | `⊂ adrenal` confirmado (1/7) pero el grueso es `renalreg`, que es ON-PLANE |
| `esrd` `kdigo` `Kt/V` | 4-5 | ⚠️ **LECTURA** | siglas/nombre propio; `Kt/V` lleva barra |
| `dialysis` `hemodialysis` `peritoneal` `nephrology` `fistula` `catheter` | 7-12 | ✅ **PASAN** | vocabulario seguro del plano |
| `kidney` | 6 | ⚠️ **DESAMBIGUAR** | pasa por longitud pero **colisiona con `c19` ⇒ exige segundo término de modalidad** |

🥇 **Corrección honesta de mi propia expectativa, hecha ANTES de buscar: yo habría vetado `aki` por los
gerundios ingleses (`making`, `taking`, `breaking`). La KB dice que el contaminante real es la
ROMANIZACIÓN JAPONESA de handles.** 📌 **La regla 3 («leer antes de contar») no sólo caza recuentos
falsos: caza MOTIVOS falsos. Un veto acertado por la razón equivocada enseña a vetar mal el próximo.**

## 3. Predicciones

`40-P2` y `40-P3` son **mutuamente excluyentes por diseño** (**novena** industria consecutiva con par
excluyente). **Toda frontera es un predicado aritmético.** Tras `G39-6`, **predicado y afirmación usan
el MISMO término de licencia, deliberadamente.**

| id | Afirmación sellada | **Predicado que la resuelve** | Falsa si |
|---|---|---|---|
| `40-P1` | 🥇🥇🥇 **LA HIPÓTESIS DEL FINANCIADOR, primera salida controlada** (`Trend 178`). *El régimen de licencia de un plano sanitario lo fija su FINANCIADOR PÚBLICO dominante.* La diálisis tiene **el financiador público más explícito de toda la medicina** (la prestación de Medicare por ERC terminal, EE. UU., 1972, única por cubrir todas las edades). `c19` midió el brazo trasplante = **copyleft arriba**. Mismo financiador ⇒ **los dos brazos DEBEN coincidir** | **masa de ★ COPYLEFT ≥ masa de ★ PERMISIVA** sobre el censo on-plane de diálisis (permisiva = MIT/Apache-2.0/BSD; copyleft = GPL/LGPL/AGPL/MPL), midiendo licencia POR FICHERO, no por la etiqueta de la API | **permisiva > copyleft** ⇒ `Trend 178` muere en su primera prueba |
| `40-P2` | 🎯 **La diálisis es un plano de MÁQUINA: el plano más intensivo en infraestructura de la medicina debe enseñar HARDWARE en el índice** | **≥ 50 %** de la masa de ★ on-plane en repos cuyo README casa `/hardware\|firmware\|arduino\|raspberry\|pcb\|pump\|sensor\|valve\|microcontroller\|schematic/i` | < 50 % |
| `40-P3` | ⚔️ **Excluyente con `40-P2`: el índice recibe la capa BARATA DE ESCRIBIR pase lo que pase en el mundo físico** — lo que hay es predicción sobre cohorte/registro, no máquina | **≥ 9 repos** del censo casan `/predict\|cohort\|survival\|mortality\|risk score\|machine learning\|dataset\|classif/i` **y** el brazo hardware de `40-P2` sale **< 50 %** | ≤ 8 repos, o hardware ≥ 50 % |
| `40-P4` | 📐 **ESPECIE sellada, EJEMPLAR EN BLANCO** (arreglo de `financial` 40, **cuarta** cobranza). Especie: **el término clínico ES una palabra nuclear del vocabulario del PROPIO software** — `access` (acceso vascular: fístula, catéter) choca con control de acceso/acceso a datos. No es homógrafo entre lenguas ni sigla ni acuñación de marketing: **es el dominio del índice pisando al dominio clínico.** Conjunto de comparación: **`access in:name` sale inutilizable y `"vascular access"` sale limpio** | la cabeza de `access in:name` casa `/auth\|permission\|token\|login\|rbac\|database\|microsoft access\|accessibility/i`, **y** la frase entrecomillada con las 4 variantes de separador (regla 4) sale on-plane | `access` sale on-plane, **o** la contaminación es de otra especie, **o** la frase sale igual de sucia |
| `40-P5` | 🥇 **EL ENTREGABLE BARATO por identificador de norma** (método `c37`; **mismo término de licencia en predicado y afirmación**, arreglo de `G39-6`). No existe librería **PERMISIVA** viva que calcule la **adecuación de diálisis** (Kt/V, URR, Daugirdas) ni que vigile la **calidad de agua ISO 23500** | **0 repos** con licencia **PERMISIVA** (MIT/Apache-2.0/BSD) **y** push ≤ 12 m **y** ≥ 5★ cuyo README nombre `Kt/V`, `URR`, `Daugirdas`, `adequacy` o `ISO 23500` | existe ≥ 1 **permisivo** |
| `40-P6` | 🥇 **EL HUECO DE INTERCAMBIO TIENE DUEÑO: los datos de la máquina de diálisis son propietarios** (Fresenius, Baxter, B. Braun, Nipro). No hay implementación abierta que los lea/escriba | censo por marca **y** por formato (lección de `c39`: si la marca sale vacía, censar por FORMATO): **0 repos permisivos** on-plane, validado **POR LA CABEZA**, no por `total_count` | existe ≥ 1 |
| `40-P7` | 🥇🥇 **LA PRUEBA QUE PUEDE MATAR LA HIPÓTESIS REGIONAL, y por eso se corre aquí** (encargo nº 5). Heredado: *«la sequía regional aparece sólo donde hace falta INFRAESTRUCTURA»*; la audiología la confirmó por el lado FÁCIL. Dos brazos: **REGULACIÓN/REGISTRO = universal ⇒ 4/4 regiones con instrumento; CÓDIGO atribuible = caro ⇒ ≥ 2 de 4 regiones DESIERTAS** | 4/4 regiones con instrumento regulatorio o registro nombrado, **y** ≥ 2 de 4 sin repo on-plane atribuible por afiliación documentada | el código llega a 3 o 4 regiones ⇒ **la hipótesis muere**, o alguna región se queda sin instrumento |
| `40-P8` | **Regional 4/4 colocadas**, con hueco ESCRITO donde no haya hallazgo (nunca silencio) | 4 bloques regionales presentes en `intel/market.md` | alguna región sin bloque |
| `40-P9` | 📐 **Instrumento latino, SEXTA corrida**: la grafía ACENTUADA muere y la lisa vive | `diálisis in:name` = 0 ∧ `diálise in:name` = 0 ∧ (`dialisis` > 0 ∨ `dialise` > 0) | la acentuada > 0, o las dos lisas = 0 |
| `40-P10` | 📐 **Instrumento, se puntúa aparte**: `gh api users/{login}` sigue **DENEGADO** (**cuarto** pase) ⇒ toda ubicación regional se apoya en afiliación DOCUMENTADA dentro del repo | la llamada devuelve 403/denegado | devuelve perfil |
| `40-P11` | 📐 **Constante MIT, receta `c37`+`c38`**: **1.020 B / `fe2a9817987f`** en **≥ 8 de 10** ficheros MIT del plano | NFKC, plegar comillas, quitar título+copyright, corte de palabras | < 8/10 |
| `40-P12` | 📐 **Pre-filtro de esponjas** (`^-`): **0 otra vez** | ningún repo on-plane con nombre `^-` | aparece ≥ 1 |
| `40-P13` | 📐 **La regla 6 pre-registrada para `c41`**: mido ya el triple ÓRGANO/ESPECIALIDAD/PROCEDIMIENTO sobre la urología, el plano adyacente más probable, y sello que **el órgano la descalifica aunque la especialidad la apruebe** | `urolog` < 5 **y** (`bladder` ≥ 10 ∨ `prostate` ≥ 10) | los tres salen bajos ⇒ urología virgen de verdad y la regla 6 no discrimina aquí |

## 4. Lo que este sobre NO puede hacer, declarado por adelantado

- 🔴 **EL CONFUNDIDO DE `40-P1`, DECLARADO ANTES DE MEDIRLO Y NO DESPUÉS.** Diálisis y trasplante
  comparten financiador **y también especialidad clínica** (la nefrología). **Si los dos brazos
  coinciden, eso NO prueba que mande el financiador: es compatible con que mande la disciplina.**
  `40-P1` sólo puede **FALSAR** `Trend 178` (si discrepan, el financiador no basta); **no puede
  confirmarlo.** Lo que discriminaría es un par con financiador distinto y disciplina igual, y **este
  pase no lo tiene**. Se publica como prueba de UNA cola, no como confirmación.
- **No puedo ubicar ningún repo por el perfil de su dueño** (`G37-7`, `G39-7`, `40-P10`). Donde no haya
  afiliación documentada **NO se afirma región**.
- **No reintento los hosts bloqueados** (`G38-6`: allowlist de sesión, no lista negra). `c39` ya probó
  la FORMA de la política con `who.int`; **repetirlo sería gastar presupuesto en un resultado conocido,
  así que este pase NO gasta ni una llamada en ello.**
- **La pertenencia a norma la mido por lo que el README DICE, no por lo que el repo HACE.** Es una
  medida de DECLARACIÓN. **Cero código de terceros ejecutado es política de esta flota.**
- **`40-P9` … `40-P13` son instrumento, NO insight**, y se puntúan en sección aparte.
- Si **`40-P2` y `40-P3` fallan las dos**, el eje máquina/cohorte hay que **REPARARLO**, no descartarlo.
- **Riesgo de tamaño, declarado ahora y no cuando vea el número:** si el censo on-plane no llega a
  **15 repos verificados**, `40-P1`, `40-P2` y `40-P3` se declaran **NO MEDIBLES por tamaño de muestra**
  y **no se puntúan como aciertos**. Un porcentaje sobre n=6 es una anécdota con decimales.
- **`40-P7` la sello en la dirección que me obliga a más:** si el código llega a 3 o 4 regiones, la
  hipótesis regional que esta KB arrastra desde `c38` **muere y lo publico**, en vez de reinterpretarla.
