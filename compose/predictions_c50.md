# Sobre de predicciones — `c50` (healthcare)

> **Sellado ANTES de la primera búsqueda on-plane.** Plano: **ÚLCERA POR PRESIÓN**, y **no como plano
> virgen** sino como **INTENTO DE REFUTACIÓN de `45-P4`** (cinco confirmaciones consecutivas de que no
> existe estadificador NPIAP permisivo, vivo y con tests). Fecha: 2026-12-24. Pase: `c50`.
> Convenciones **medidas en código en este repo**, no heredadas de `financial` ni de `legal`:
> lengua **español**; unidad **pase `cNN`**; `agents/top.md`, `repos/foundations.md`,
> `verticals/solutions.md` y `compose/patterns.md` **APENDAN al EOF** (siguiente patrón **P153**);
> los dos `trending.md` **ANTEPONEN** con `## YYYY-MM-DD (cNN)` y **sin** marcador `(latest)`;
> `intel/market.md` tiene **CUATRO** regiones `###` bajo `## Opportunities by region` y **NO tiene
> `### Global`**; `intel/trends.md` **APENDA**; ids de hueco/regla **`3050-Gn` / `3050-Rn`**;
> `healthcare` **NO tiene serie `#NN` de ruido**.

---

## 0. Lo que YA estaba medido al sellar este sobre (SON HALLAZGOS, NO PREDICCIONES)

> Se declaran aquí por la regla de honestidad de `legal` p49 y por `3049-R1`: **la afirmación de
> virginidad de una nominación no es un dato.** Esta vez la nominación ya venía con el aviso puesto.

1. **El plano NO está virgen, y la propia `c49` lo dejó dicho.** Censo de los ocho ficheros compilados,
   hecho antes de gastar una búsqueda: `Braden`=**17** (7/8 ficheros) · `NPIAP`=**23** (7/8) ·
   `ulcer`=**41** (8/8) · `úlcera`=**21** (5/8) · `úlcera por presión`=**12** (5/8) · `EPUAP`=**2** (2/8) ·
   `MDS 3.0`=**8** (3/8). `c45` ya cubrió el plano bajo «herida crónica».
2. **`braden.py` dentro de `medical-calc-mcp` sigue SIN buscarse al sellar.** `c49` lo nombró sin medirlo
   y lo dijo. Este sobre lo convierte en `50-P1` **antes** de mirarlo, para que sea predicción y no relato.
3. 🥇🥇 **`HAC` ES UNA CAPTURA POR LA LENGUA DE LA PROPIA KB, y es instancia nueva.** `HAC` (Hospital-Acquired
   Condition, el programa que PENALIZA este plano en EE. UU.) da **503 hits como subcadena y 21 con
   frontera de palabra**: **482 de 503 = 95,8 % los captura el verbo español `hacer`** (`hace`=253,
   `hacia`≈88, resto flexiones). ⇒ **El hallazgo de `c49` «la captura de la palabra es ESPECÍFICA DEL
   IDIOMA» se reproduce, pero no en el idioma del plano: en el idioma en que esta KB ESCRIBE.** Un acrónimo
   clínico de tres letras es incensable en una KB en español sin `\b`.
4. 🥇🥇🥇 **Y LA PIEZA QUE REORGANIZA EL PASE ENTERO, medida gratis y antes de buscar: `pressure injury` = 0
   hits en 0/8 ficheros**, igual que `pressure injuries`=0, `lesión por presión`=0 e `injury staging`=0 —
   **mientras `ulcer`=41 en 8/8.** 🔴 **El NPIAP RENOMBRÓ la entidad de *pressure ulcer* a *pressure injury*
   en 2016, y esta KB lleva 49 pases midiendo el plano SÓLO por el término obsoleto.** ⇒ **Hay una segunda
   hipótesis de CANAL, rival de la que nominó `c49`, más barata que ella y que ella no contempla:
   `45-P4` pudo confirmarse cinco veces por un ARTEFACTO DE TERMINOLOGÍA.** Las dos hipótesis se prueban
   este pase y **predicen cosas distintas** (`50-P1` frente a `50-P3`).

---

## 1. Predicciones de ESTRUCTURA y PARTIBLES (`3049-R8`), con falsador explícito

> `46-R1` (`financial`, ayer): **«construye el sobre de modo que la victoria barata sea imposible.
> Una predicción que no puede ser refutada por los datos que vas a recoger no es una predicción.»**
> `50-P2` es el suelo asimétrico que lo implementa.

| id | predicción | falsador explícito |
|---|---|---|
| `50-P1` | **El canal de la nominación acierta: `medical-calc-mcp` SÍ trae una implementación de Braden.** H-`c48`/`c49`: el instrumento del plano vive DENTRO de una calculadora general, invisible a las sondas por nombre de plano. **PARTIBLE:** (a) el fichero existe · (b) trae test propio · (c) no aparece en ninguna sonda por nombre | `git ls-tree -r HEAD` del repo + `grep -i braden` sobre la lista de rutas. **Si no hay ninguna ruta con `braden`, (a) es FALSO** y el canal de la nominación no explica `45-P4` |
| `50-P2` | 🔑 **SUELO ASIMÉTRICO — la victoria barata queda prohibida.** Si `50-P1(a)` sale NEGATIVO, `50-P1` **NO puntúa: se declara VOID**, salvo que este pase haya hecho `ls-tree` sobre **≥ 6 calculadoras generales DISTINTAS** y las haya **registrado por nombre con su `total_count`**. «No encontré nada» **no es resultado** si no se enseñan las seis aljabas | Contar las rutas `ls-tree` registradas en `repos/foundations.md`. < 6 ⇒ `50-P1` VOID y se dice |
| `50-P3` | 🥇 **EL CANAL DEL TÉRMINO (hipótesis rival, nacida en la sección 0): `pressure injury` devuelve un conjunto de cabezas DISTINTO de `pressure ulcer`, y al menos UN repo permisivo y vivo aparece SÓLO bajo el término nuevo.** | Correr ambas sondas en `search/repositories`, diffear los `full_name` del top-10. **Si la intersección es ≥ 8/10, la hipótesis del término está MUERTA** y hay que decirlo |
| `50-P4` | 🥇🥇🥇 **EL ASESINO CRUZADO DE `H-c49`.** `c49` concluyó que **la pobreza de código la explica EL OBLIGADO**. Este plano **SÍ tiene obligado nombrado y con multa en North America** (programa HAC + sección M del MDS 3.0) ⇒ **H-`c49` predice una capa RICA.** Operacionalizado: **≥ 3 repos a la vez permisivos, ≥ 2★ y con push en 12 meses** (la deshidratación tuvo exactamente **1** adoptable) | Censo de licencias por bytes + `pushed_at`. **< 3 ⇒ `H-c49` queda REFUTADA en su PRIMERA réplica**, y eso vale más que el acierto |
| `50-P5` | **La sonda `braden` tiene captor, y es un NOMBRE DE PERSONA** (apellido), no un producto ni una subcadena | Leer las 10 primeras cabezas de `braden in:name`. Si el captor es un producto o no hay captor, FALSO |
| `50-P6` | **La constante de licencia de esta KB se reproduce:** Apache-2.0 = **11.357 B** con apéndice / **10.177 B** sin él; MIT en **1.067–1.079 B**. Y **≥ 1 instancia REFLOWED o REWORDED** que sólo el diff por palabras distingue | Bytes vía `raw.githubusercontent.com` + el `word diff` de `financial` `p46`. Longitud fuera de rango sin explicación ⇒ FALSO |
| `50-P7` | **≥ 30 % de la capa censada NO tiene fichero de licencia en ninguna grafía de raíz** (`c49`: 3/10) | 404 sobre `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `LICENCE` |
| `50-P8` | **15.º censo consecutivo de licencia por BYTES con ≥ 1 desacuerdo badge↔bytes** | Comparar `license.spdx_id` de `search/repositories` contra los bytes leídos |
| `50-P9` | **Ningún texto normativo primario leído en ninguna región (10.º pase consecutivo)** — se predice el FRACASO del propio instrumento, y se declara | Si se lee uno, la predicción es FALSA y es la mejor noticia del pase |
| `50-P10` | **Reparto regional PARTIBLE: EMEA pone la NORMA** (guía internacional EPUAP/NPIAP/PPPIA), **North America pone la PENALIZACIÓN**, **APAC pone el DISPOSITIVO** (sensor/colchón), **LATAM no pone ninguna de las tres** | Cada mitad se puntúa por separado; acertar 4/4 es improbable y 0/4 mata el eje |

---

## 2. Lo que este sobre se PROHÍBE

- **No contar lemas como cobertura** (`46-R5` y la sección 0 de este sobre): esta KB se escribió encima de
  la palabra `ulcer` 41 veces y eso **no** es conocimiento del plano. **Y se prohíbe contar `HAC` sin `\b`.**
- **No rellenar la tabla.** Si hay tres filas reales, van tres y se dice. Nunca una fila-cabecera como dato.
- **No ejecutar código de terceros** (31.º pase): leer bytes y rutas no es ejecutar.
- **No heredar convenciones de `financial`**: medidas en código arriba.
