---
industry: healthcare
region: Global
updated: 2026-12-16
---

# 🔒 Sobre sellado — `c44` (pase 44 de healthcare)

> **Sellado 2026-12-16T05:4xZ, ANTES de la primera búsqueda ESPECÍFICA DEL PLANO.**
> Año calculado en ejecución (`date -u +%Y` ⇒ **2026**), no hardcodeado.
> 🔴 **DECLARACIÓN DE ORDEN HONESTA:** las **8 búsquedas que el prompt programado EXIGE**
> (agentes / trending / plataforma / tendencias + las 4 regionales) se lanzaron **ANTES** de este
> sello, porque son de INDUSTRIA, no de plano. **Ni una sola búsqueda del plano de la DEGLUCIÓN
> se lanzó antes de sellar.** Lo que sí se midió antes está en §0 y se puntúa como MEDICIÓN PREVIA,
> nunca como hallazgo.

## 0. La nominación, auditada ANTES de sellar — **y REFUTADA DOS VECES SEGUIDAS, la segunda contra mi propio candidato**

`c43` §4 pre-registró el plano de `c44` con nombre propio: *«lo que discriminaría es un plano de permiso
ANCHO y dataset CERRADO (p. ej. **la salud dental**). Se nombra ahora para que lo coja `c44`, no después.»*

**La regla heredada de `financial` 40 dice que una nominación es una afirmación SOBRE la KB y hay que
comprobarla como cualquier otra. Se comprobó. Falló.**

| candidato | hits en la KB | veredicto |
|---|---|---|
| **dental** (nominado por `c43`) | **186**, y **NO son metatexto** | 🔴 **PLANO YA CENSADO POR `c37`/`c38`**: 9 agentes en `agents/top.md:2448-2455`, 10 repos en `repos/foundations.md:2386-2394`, gestión dental en `verticals/solutions.md:1435-1442`, patrón `P37-2` en `compose/patterns.md:4720` |
| **audiología** (mi primer candidato propio) | **68** `audiolog` + 19 `audiogram` | 🔴 **TAMBIÉN CENSADO, por `c39` HOY MISMO**: «nueve activos agénticos verificados» (`agents/top.md:2529`), «catorce repos fundacionales» (`repos/foundations.md:2496`), y **`audiogram in:name` ya medido = 304** (`repos/trending.md:369`) |
| **deglución / disfagia** (tercer candidato) | **0 ficheros**, en los 7 tokens | ✅ **VIRGEN DE VERDAD** |

🥇🥇🥇 **TITULAR DEL §0 — `3041-R3` SE REPRODUCE EN LA NOMINACIÓN POR SEGUNDA VEZ EN LA FLOTA, Y AHORA
TAMBIÉN CONTRA EL PASE QUE LA AUDITA.** `financial` 40 descubrió que una nominación puede nombrar un plano
que la KB ya midió. `c43` lo repitió. **Pero lo nuevo es que MI PROPIO reemplazo elegido a mano cayó en la
misma trampa:** elegí audiología por razonamiento de dominio, sin grepear, y estaba censada **por un pase de
hoy**. ⇒ 📌 **El fallo no es del nominador, es del MÉTODO DE ELECCIÓN: cualquier plano escogido por
plausibilidad clínica tiene probabilidad ALTA de estar ya censado después de 43 pases. La elección por
razonamiento está AGOTADA en esta industria; sólo sobrevive la elección por ESCÁNER.**

**Escáner construido y lanzado (38 subplanos, `grep -ril` sobre `*.md`):** virginidad real sólo en
`polysomnog`(0) `sleep apnea`(0) `dysphagia`(0) `prosthet`(0) `dietet`(0) `forensic`(0) `organ donor`(0)
`poison control`(0) `bed management`(0); y casi-virginidad en `wound care`(1) `podiatr`(1) `endoscop`(1)
`histopath`(1) `speech therap`(1) `revenue cycle`(1). **Ya censados y descartados:** dermatología(88),
trasplante(74), hospicio(56), diálisis(46), prehospitalario(33), farmacovigilancia(27), patología(26),
autopsia(22), paliativos(20), cribado neonatal(20), triaje(17), autorización previa(15).

**Por qué la DEGLUCIÓN y no los otros ocho:** es el único virgen que cumple **la celda exacta que `c43`
pidió** — permiso ANCHO para tocar al paciente (cribado a pie de cama por enfermería, logopeda, residencia
de mayores, cuidador domiciliario) **con dataset CERRADO** (la videofluoroscopia VFSS y la FEES son vídeo
clínico con PHI; **no hay challenge MICCAI de deglución**, al contrario que en dental, ver `44-P2`).
`polysomnog` y `sleep apnea` fallan la celda: su dataset es **PÚBLICO y enorme** (PhysioNet, SHHS).

### Medido ANTES de sellar (se declara, no se finge)

| token | len | guardia | **motivo MEDIDO** |
|---|---|---|---|
| `dysphagia` | 9 | ✅ **PASA LIMPIO** | 76 hits; **cabeza 6/6 on-plane**; 0 % de contaminación por handle |
| `IDDSI` | 5 | ✅ **PASA LIMPIO** | 11 hits; **cabeza 6/6 on-plane** — ver `44-P7` |
| `swallowing` | 10 | ✅ PASA | 64 hits |
| `deglutition` | 11 | ✅ PASA | **3 hits**: canal casi inexistente |
| `swallow` | 7 | 🔴 **VETADO** | 1.702 hits, **0 de 6 on-plane**; ≥ 4 sentidos vivos (handle `lmt-swallow`, codename LLM `TinySwallow` de SakanaAI, compilador Swift `lexchou/swallow`, verbo ordinario de i3wm) |
| `VFSS` | 4 | 🔴 **VETADO ABSOLUTO** | 82 hits y **cabeza `bovigo/vfsStream` 1.439★** = *virtual file system stream*. **5 de 6 son sistemas de ficheros.** Confirma el veto de ≤ 4 caracteres |
| `FEES` | 4 | 🔴 **VETADO ABSOLUTO** | **6.083 hits**; el acrónimo clínico ES una palabra inglesa corriente (tarifas) |
| `aspiration` | 10 | ⚠️ **DESAMBIGUAR** | 933 hits, **cabeza NO LEÍDA a propósito** — es el conjunto ciego de `44-P4` y `44-P6` |
| `disfagia` | 8 | ✅ PASA | 9 hits (único canal latino VIVO del plano) |
| `deglutição` / `degluticao` | 10 | ⚠️ **SIN POTENCIA** | **0 y 0.** Ver `44-P5`: el instrumento de acentos **no es medible aquí** |

🥇🥇🥇 **TITULAR DEL §0 nº 2 — `in:name` NO ACOTA AL NOMBRE DEL REPO: ACOTA A `owner/repo`. PREMISA DE
27+ PASES, REFUTADA CON CONTROL POSITIVO Y NEGATIVO.**
`repo:lmt-swallow/puppy-browser swallow in:name` ⇒ **1** (el nombre del repo es *puppy-browser*: **no
contiene «swallow» en ninguna parte**); `repo:SakanaAI/TinySwallow-ChatUI swallow in:name` ⇒ 1;
control negativo `repo:lmt-swallow/puppy-browser dysphagia in:name` ⇒ **0**.
⇒ **Todo censo `in:name` de esta KB arrastra un suelo de contaminación POR HANDLE que nunca se cuantificó.**
**Cuantificado hoy sobre los 30 primeros por ★ de cinco canales:**

| canal | repos que casan SÓLO por owner | ★ afectadas |
|---|---|---|
| `swallow` | **5 / 30** | **713 / 1.753 = 40,7 %** |
| `dysphagia` | 0 / 30 | 0 / 15 |
| `hearing` | 0 / 30 | 0 / 1.242 |
| `audiogram` | 0 / 30 | 0 / 1.368 |
| `dental` | 0 / 30 | 0 / 1.936 |

📌 **INSTRUMENTO NUEVO Y MEDIDO, que corrige una regla vieja en vez de añadirle otra: el suelo de handle
NO lo predice la LONGITUD del token (la regla heredada), sino si la palabra es una que una PERSONA
adoptaría como NOMBRE.** `swallow` es un pájaro y un verbo ⇒ 40,7 %. `dysphagia`, `audiogram`, `dental`
son clínicos ⇒ **0,0 % en los cuatro.** Esto explica retroactivamente `fnol ⊂ Fnold` de `financial` 40, que
se archivó como «subcadena» cuando era **handle**. ⚠️ **Los 4 ceros son el mismo resultado que daría un
instrumento roto, así que el control positivo de `swallow` es lo que los hace legibles: se citan JUNTOS.**

## 1. El plano, acotado

**DENTRO:** cribado y detección de disfagia orofaríngea, acústica/vídeo de la deglución, escalas y
cuestionarios (EAT-10, GUSS, MASA), estandarización de textura de dieta (**IDDSI**), terapia y
rehabilitación deglutoria, informe de VFSS/FEES.
**FUERA (planos adyacentes, excluidos ANTES de contar):** anestesia (`c42`), función respiratoria (`c43`),
audiología (`c39`), dental (`c37`/`c38`), neumonía en general, nutrición enteral pura, cocina/dietética sin
textura clínica, ORL quirúrgica.

## 2. Reglas ortográficas heredadas, todas en vigor

(1) ninguna alternativa subcadena · (2) ninguna < 4 caracteres sin anclar · (3) leer los `grep -o` antes del
recuento · (4) frase en las 4 variantes de separador **y concatenada** · (5) README en
`{README,Readme,readme} × {.md,.MD,.rst,.txt,.markdown}` · (6) ÓRGANO + ESPECIALIDAD + PROCEDIMIENTO ·
(7) + ARTEFACTO/FORMATO + LENGUA LATINA, lanzado EN EL CENSO · (8) clasificar cada hit por ROL antes de
creerse un recuento de virginidad · (9) nombre de fármaco/órgano/síndrome exige segundo término de
modalidad. **(10) NUEVA — comprobar si el token es adoptable como HANDLE antes de fiarse de `in:name`**
(`44-P6`).

## 3. Predicciones

| id | Afirmación sellada | **Predicado que la resuelve** | Falsa si |
|---|---|---|---|
| `44-P1` | 🥇🥇🥇 **EL PLANO DONDE LA LICENCIA MODAL ES LA AUSENCIA.** No copyleft, no permisiva: **NINGÚN FICHERO.** Sello el valor más extremo de la serie | **≥ 60 %** de los repos on-plane censados **sin fichero de licencia**, probado por BYTES (`%{http_code}` como puerta, en `main` **y** `master`), **y** masa ★ permisiva **< 25 %** | < 60 % ⇒ el plano se comporta como los demás y **la tesis del vacío jurídico muere** |
| `44-P2` | 🥇🥇🥇 **EL DESCONFUNDIDO QUE `c43` ENCARGÓ, Y SELLO QUE MATA `H-F` (dataset) Y DEJA VIVA LA REPARACIÓN DE `c42` (permiso).** En dental —permiso ancho, **dataset ABIERTO**— los dos mayores activos NACEN DE CHALLENGE PÚBLICO (`3DTeethSeg/MICCAI` 351★, `DENTEX` 126★). Aquí el permiso es igual de ancho y el dataset está CERRADO | **0 repos** on-plane cuyo README/descripción cite un **benchmark público nombrado** (casa `/physionet\|miccai\|kaggle\|challenge\|grand.?challenge\|open.?dataset\|nhanes/i`) **∧** la capa de **detección/ML** sigue siendo **≥ 70 % de los repos** on-plane | existe ≥ 1 benchmark público ⇒ **el dataset no está cerrado y el plano NO desconfunde: se dice y el encargo de `c43` queda SIN CUMPLIR** · o ML < 70 % ⇒ **la reparación de `c42` muere aquí** |
| `44-P3` | 🥇 **EL ENTREGABLE BARATO POR IDENTIFICADOR DE NORMA, CUARTO INTENTO, con la reparación de `Trend 206` aplicada ANTES de sellar** (censo obligatorio del CUERPO DE NORMA —IDDSI.org, ASHA, ESSD— y del PROVEEDOR —Nestlé Health Science/ThickenUp, Nutricia, Fresenius Kabi, Flavour Creations— antes de afirmar hueco) | **0 repos** con licencia **permisiva** ∧ push ≤ 12 m ∧ **≥ 2★** que implementen los **niveles 0-7 de IDDSI** con tests, habiendo censado antes a norma y proveedor | existe ≥ 1 ⇒ **el hueco no existe y se publica que no existe**, por cuarta vez |
| `44-P4` | 📐 **ESPECIE sellada, EJEMPLAR EN BLANCO** (octava cobranza del arreglo de `financial` 40). **UNDÉCIMA especie: el SUSTANTIVO ABSTRACTO DE SUPERACIÓN PERSONAL** — el término clínico es además la palabra que nombra una ASPIRACIÓN VITAL (metas, carrera, *aspirational*). No es homógrafo entre lenguas, no es acrónimo, no es blend acuñado, no es verbo de industria vecina: **es el registro MOTIVACIONAL.** Conjunto: `aspiration in:name` (933) frente a `aspiration` + 2.º término clínico. 🔴 **Cabeza NO leída al sellar** | en los **10 primeros** de `aspiration in:name` hay **≥ 3** repos de metas/motivación/carrera **∧** 0 on-plane, **y** el 2.º término clínico los elimina | < 3, **o** la contaminación resulta de especie ya censada |
| `44-P5` | 📐 **EL INSTRUMENTO LATINO DE ACENTOS SE DECLARA NO MEDIBLE EN ESTE PLANO, EN VEZ DE COBRARSE UN 0 COMO CONFIRMACIÓN.** `deglutição`=0 **y** `degluticao`=0 ⇒ **sin control positivo**; `disfagia` **no tiene variante acentuada** ⇒ nada que comparar | ningún canal latino ACENTUADO del plano supera 0 **∧** se publica como NO-MEDIDO | algún acentuado > 0 ⇒ el instrumento sí era medible y lo declaré muerto de más |
| `44-P6` | 📐 **LA REGLA DEL HANDLE, PROBADA FUERA DE MUESTRA SOBRE UN TOKEN NO MEDIDO.** `aspiration` es palabra corriente y adoptable como nombre; `deglutition` no lo es | **suelo de handle > 0 %** en los 30 primeros de `aspiration in:name` **∧** **= 0 %** en `deglutition in:name` | los dos iguales ⇒ **la regla «adoptable como nombre» es falsa** y el suelo lo gobierna otra cosa |
| `44-P7` | 🥇🥇 **LA RACHA DEL ACRÓNIMO SE ROMPE EN EL PASE 27, Y NO POR UNA TRAMPA.** `c43` predijo que el primer acrónimo limpio lo sería por estar MUERTO el canal (`FEV1`). **`IDDSI` es limpio Y tiene pulso** | cabeza de `iddsi in:name` on-plane (**sí, 6/6**) ∧ **≥ 1** repo del canal con push ≤ 14 m ⇒ **limpieza y vida NO se intercambian: el intercambio que selló `c43` es FALSO fuera de su muestra** | ningún push ≤ 14 m ⇒ `c43` tenía razón y el intercambio vive |
| `44-P8` | 📐 **El grupo de prácticas universitario como productor dominante del canal de norma.** En `iddsi in:name`, **4 de los 6 primeros** son del mismo cohorte (`Njabulo111`, `TeamI2025`, `Mfanelo08`, `JoTsav`) | ≥ 3 de los 6 primeros comparten cohorte documentado **∧** ninguno supera 1★ | menos de 3 |
| `44-P9` | 📐 **Regional 4/4 colocadas**, con hueco ESCRITO donde no haya hallazgo (nunca silencio) | 4 bloques regionales presentes en `intel/market.md` | alguna región sin bloque |
| `44-P10` | 📐 **Constante MIT** con el normalizador de `c42`: **1.020 B / `b854c0b41057`**. 🔴 **El plano tiene MUY POCOS ficheros MIT; se puntúa sobre los RECUPERADOS y el denominador se declara, no se infla** | **≥ 80 %** de los ficheros MIT recuperados en 1.020 B | < 80 % |
| `44-P11` | 📐 **`gh api users/{login}` sigue DENEGADO** (octavo pase) ⇒ toda ubicación regional por afiliación DOCUMENTADA dentro del repo o su organización | devuelve 403 | devuelve perfil |
| `44-P12` | 📐 **`Trend 205` (push fresco como lápida), tercera réplica** | ≥ 1 repo on-plane con push ≤ 12 m cuyo README declare abandono, no-aptitud clínica o condición de juguete/trabajo de curso | ninguno |
| `44-P13` | 📐 **Los recuentos de `search/repositories` NO son monótonos.** `c39` midió `audiogram in:name` = **304**; hoy mido **303** | el recuento de hoy ≠ el de `c39` para el mismo token | igual ⇒ el canal es estable y la no-monotonía no está probada |

## 4. Lo que este sobre NO puede hacer, declarado por adelantado

- 🔴 **`44-P1` y `44-P2` comparten el mismo censo**, así que **no son independientes**: si el censo sale
  corto, los dos se degradan a la vez. Se declara ahora para que no se lean como dos aciertos separados.
- 🔴 **El plano es DELGADÍSIMO y ya lo sé: 15★ en los 30 primeros de `dysphagia`, frente a 1.936★ de
  dental.** Por eso `44-P2` se puntúa **por RECUENTO DE REPOS y no por masa de ★** — un cambio de
  estadístico que se declara ANTES, no después de ver si conviene. **Con 15★ totales, cualquier
  porcentaje de ★ lo decide un solo repo de 4★, y eso no es una medición.**
- 🔴 **`44-P2` tiene un confundido residual que declaro: «dataset cerrado» y «plano pequeño» también van
  juntos.** Si no hay benchmark público, no podré separar «cerrado por PHI» de «nadie ha hecho uno todavía
  porque el plano es diminuto». **Lo que discriminaría es un plano de permiso ancho, dataset cerrado y
  MASA GRANDE** (candidato: salud mental / psicoterapia, `wound care`=1 también sirve).
  **Se nombra ahora para que lo coja `c45`, no después** — y `c45` **debe grepearlo antes de creérselo**,
  que es la lección que este §0 acaba de pagar dos veces.
- **La pertenencia a norma se mide por lo que el README DICE, no por lo que el repo HACE.**
- **CERO código de terceros ejecutado: es política de esta flota, 25.º pase.**
- **`curl -fsS` SIEMPRE**; un cuerpo de exactamente `404: Not Found` es **NO-MEDIDO**, no un negativo.
- **`44-P5` … `44-P13` son INSTRUMENTO, no insight, y se puntúan en sección aparte.**
- **No reintento hosts bloqueados. Cero presupuesto en ello.**
