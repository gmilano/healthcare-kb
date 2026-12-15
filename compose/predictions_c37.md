---
industry: healthcare
region: Global
updated: 2026-12-15
---

# 🔒 Sobre sellado — `c37` (pase 37 de healthcare)

> **Sellado 2026-12-15T22:34:39Z, ANTES de la primera `WebSearch` de este pase.**
> Año calculado en ejecución (`date -u +%Y` ⇒ **2026**), no hardcodeado.
> Copia byte a byte en el scratchpad para re-verificar al final.

## La nominación, COMPROBADA antes de sellar (mandato de `financial` 40)

`financial` pase 40 dejó como instrumento: **«una nominación es una afirmación SOBRE la KB y hay que
comprobarla como cualquier otra, o el pase gasta su presupuesto redescubriendo lo que el pase
anterior ya escribió.»** El registro de huecos de `c27` nomina `dental`/odontología como **«el hueco
más barato que queda en esta KB»**. No lo acepto heredado: lo mido.

**Resultado del `grep` sobre los 8 ficheros de contenido, ANTES de buscar nada:**

| grafía | hits brutos | hits reales on-plane |
|---|---|---|
| `dental` | **30** | **0** |
| `odontolog` | 9 | 0 |
| `periodont` | **0** | 0 |
| `caries` | **0** | 0 |
| `orthodont` | **0** | 0 |
| `oral-health` | **0** | 0 |

**Las 30 atribuidas una por una:** `occidental` (África occidental, indicación occidental,
jurisdicción occidental), `incidental` (texto «GPL incidental»), `accidental`, y **las propias filas
del registro de colisión citándose a sí mismas** (c19→c27, seis pases de autocita). El único hit
léxicamente dental es `intel/trends.md:3124` — **«guías comerciales dentales»** dentro del plano de
DOSIS DE RADIACIÓN de `c28`, es decir, dental como *fuente de una guía ajena*, no como plano.

⇒ ✅ **Nominación CONFIRMADA por medición: el plano sigue virgen en el pase 37, ocho pases después
de que `c19` lo nominara.** Y el vocabulario CLÍNICO del plano (`periodont`, `caries`, `orthodont`)
está en **CERO absoluto**, que es una señal más fuerte que el recuento de `dental`: la colisión
española infla `dental` pero **no puede inflar `caries`.**

## Plano bajo prueba — **la ODONTOLOGÍA, y dentro de ella el CÓDIGO DE PROCEDIMIENTO DENTAL (CDT)**

**Por qué este plano y no otro, en una frase:** porque `c36` acaba de medir el régimen de acceso con
dos brazos (EUCAST gratis / CLSI de pago) y concluyó que **«el acceso casi no explica nada»** — y la
odontología contiene el **punto EXTREMO de ese mismo eje**, que `c36` no tenía disponible.

| | `c36` — CLSI M100 | **`c37` — CDT (ADA)** |
|---|---|---|
| Acceso a la especificación | de pago | **de pago** |
| ¿Sustituto gratuito? | **SÍ** (EUCAST) | **NO — monopolio** |
| ¿Obligatorio por ley? | **NO** | **SÍ** (conjunto de códigos HIPAA para siniestro dental) |

⇒ **CDT es, hasta donde esta KB ha medido, el régimen de acceso más duro que existe en sanidad: un
conjunto de códigos de uso LEGALMENTE OBLIGATORIO que hay que COMPRARLE a una asociación privada, y
sin alternativa libre.** Si `H-E` en su forma fuerte fuera cierta, este plano debe dar ~0 código
abierto. Si lo que midió `c36` es cierto, debe dar código **que rodee la especificación**.

## Predicciones

`37-P2` y `37-P3` son **mutuamente excluyentes por diseño**: una de las dos FALLA garantizado, y
queda declarado por adelantado (sexta industria consecutiva con par excluyente).

| id | Afirmación sellada | Falsa si |
|---|---|---|
| `37-P1` | 🥇 **LA TRAMPA DEL NOMBRE.** El activo más prominente del plano cuyo NOMBRE contiene «open» + «dental» **NO está bajo licencia OSI**. Es la especie de contaminante inversa a las seis ya censadas: no contamina la BÚSQUEDA, contamina la **CONCLUSIÓN DE LICENCIA** | ese activo resulta tener licencia OSI (MIT/Apache/BSD/GPL/AGPL/MPL) |
| `37-P2` | 🎯 **EL MECANISMO, no el recuento: el código RODEA la especificación de pago.** En el estate on-plane, los **NÚMEROS** de código CDT (`D0120`, `D1110`…) aparecen, y los **DESCRIPTORES TEXTUALES** de la ADA (la parte con copyright) **NO** ⇒ se implementa el identificador y se omite la tabla | aparece ≥ 1 repo permisivo vivo que **sí** vendoriza descriptores CDT, **o** no aparece ningún repo con números CDT |
| `37-P3` | ⚔️ **Excluyente con `37-P2`**: la capa de codificación dental está **VACÍA** (≤ 3 repos vivos que manejen códigos CDT de cualquier forma) ⇒ `H-E` en forma fuerte SOBREVIVE y el extremo del eje sí mata el código | hay ≥ 4 repos vivos manejando CDT |
| `37-P4` | 🎯 **LA MASA ESTÁ EN LA IMAGEN, NO EN LA CLÍNICA.** > 60 % de las estrellas on-plane están en **IA de imagen dental** (panorámica / CBCT / periapical: segmentación, detección de caries), no en gestión de consulta ni en codificación | la imagen queda ≤ 60 % de la masa |
| `37-P5` | 🥇 **`H-F` de `financial` 40 RE-CORRIDA FUERA DE SU INDUSTRIA** (allí murió 3/10): la cabeza de la capa de imagen **NACE DE UN DATASET PÚBLICO** (challenge/benchmark con datos descargables), y en ESTA capa la frontera sí se cruza: **≥ 6 de los 10 primeros** repos de imagen dental citan un dataset público | < 6 de 10 |
| `37-P6` | 🥇 **EL REFINAMIENTO DE `financial` 40, TERCER TEST Y CON EL «ALGO MÁS» NOMBRADO.** La fracción MANTENIDA (push ≤ 12 meses) de la capa de IMAGEN es **MENOR** que la de la capa de GESTIÓN DE CONSULTA, pese a que la imagen tiene mucha más masa ⇒ 📌 **el «algo más» que gobierna el mantenimiento es TENER UN USUARIO, no tener licencia ni tener estrellas** | la imagen se mantiene igual o mejor que la gestión de consulta |
| `37-P7` | 📐 **ESPECIE sellada, EJEMPLAR EN BLANCO** (arreglo que `financial` 40 especificó y que allí acertó la especie y falló el ejemplar **tres pases seguidos**). Especie: `cdt` está contaminado por **ACRÓNIMO DE DOMINIO TÉCNICO AJENO** (huso horario / toolchain / EDA), **no** por homógrafo de palabra ni por sentido ordinario. Conjunto de comparación: **`cdt` sale MÁS SUCIO que `caries`** | `cdt` sale limpio, **o** la contaminación es de otra especie, **o** `caries` sale igual o más sucio que `cdt` |
| `37-P8` | 🥇 **NADIE MANTIENE LA CONVERSIÓN DE NOTACIÓN DENTAL.** No existe librería permisiva VIVA que convierta entre las tres numeraciones de diente (**FDI/ISO 3950 ↔ Universal ↔ Palmer**) ⇒ cada proyecto la reescribe. **Es el entregable más barato que puede salir de este pase** | existe ≥ 1 librería permisiva con push ≤ 12 meses que haga la conversión |
| `37-P9` | **LA EXCLUSIÓN COMO HALLAZGO REGIONAL**: en **≥ 2 de las 4 regiones**, lo dental está **EXPLÍCITAMENTE EXCLUIDO o separado** del mandato sanitario principal (prestación aparte, carve-out de interoperabilidad, seguro distinto) ⇒ el plano no es «pequeño», es **ESTRUCTURALMENTE APARTE** | la exclusión se documenta en ≤ 1 región |
| `37-P10` | **Regional 4/4 colocadas, y ≥ 1 región declarada DESIERTA por medición explícita** (no por silencio) | las cuatro dan hallazgo on-plane |
| `37-P11` | 📐 **Instrumento latino de `financial` 40, tercera corrida**: `odontología` (ACENTUADA) devuelve **0** y `odontologia` (SIN acento) devuelve canal vivo | la acentuada devuelve > 0, o la no acentuada devuelve 0 |
| `37-P12` | **`G35-1`/`G35-2` siguen abiertos: NOVENO pase sin regulador ni organismo de estándares leído en primario.** `ada.org` entre los rechazados | algún host de estándares o regulador responde |
| `37-P13` | 📐 **CHEQUEO DE INSTRUMENTO, se puntúa aparte y NO cuenta como insight** (mandato de `financial` 35): `curl -sI` vuelve a NO distinguir handle real de inventado (noveno pase) y `git ls-remote --exit-code` sí | `curl -sI` distingue |
| `37-P14` | **El pre-filtro de `financial` 40 (nombre que empieza por `-` ⇒ repo esponja) captura ≥ 1 esponja en este censo** | ninguna esponja aparece, o aparece una que el pre-filtro no captura |

## Lo que este sobre NO puede hacer

- **No puedo leer la CDT.** Es de pago por definición del plano; `37-P12` apuesta a que ni
  `ada.org` responde. ⇒ **No podré verificar un descriptor contra el original**, sólo constatar su
  ausencia o presencia en el código. Declarado por adelantado: **la ausencia de descriptores la
  mediré por forma (número sin texto), no por cotejo con la tabla de la ADA.**
- `37-P13` es instrumento, **no** insight.
- Si `37-P2` y `37-P3` **fallan las dos**, hay que **REPARAR** `H-E`, no descartarla, y decirlo en
  el titular — misma disciplina que `c35` aplicó a `3035-R2` y `c36` a su tercer brazo.
- **El riesgo real de este sobre, declarado por adelantado:** que la IA de imagen dental sea un
  campo académico tan grande que `37-P4` se cumpla trivialmente y no informe de nada. **Si la masa
  de imagen supera el 90 %, lo diré como cumplimiento TRIVIAL y no lo contaré como acierto.**
