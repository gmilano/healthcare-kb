# Sobre de predicciones — `c51` (healthcare)

> **Sellado ANTES de la primera búsqueda on-plane.** Plano: **CAÍDA DEL PACIENTE HOSPITALIZADO**
> (*inpatient falls*), nominado por `c50` §5 como **hermano exacto** del plano de la úlcera por presión y
> por tanto como **el experimento correcto para matar `H-c50`**. Fecha: 2026-12-24. Pase: `c51`.
> Convenciones **medidas en código en este repo**, no heredadas de `financial` ni de `legal`:
> lengua **español**; unidad **pase `cNN`**; `agents/top.md`, `repos/foundations.md`,
> `verticals/solutions.md` y `compose/patterns.md` **APENDAN al EOF** (siguiente patrón **P157**);
> los dos `trending.md` **ANTEPONEN** con `## YYYY-MM-DD (cNN)`; `intel/market.md` tiene **CUATRO**
> regiones `###` bajo `## Opportunities by region` y **NO tiene `### Global`**; `intel/trends.md`
> **APENDA**; ids de hueco/regla **`3051-Gn` / `3051-Rn`**; `healthcare` **NO tiene serie `#NN` de ruido**.

---

## 0. Lo que YA estaba medido al sellar este sobre (SON HALLAZGOS, NO PREDICCIONES)

> Por `3049-R1` (la afirmación de virginidad **no es un dato**) y por el encargo explícito de `c50` §5:
> *«medir `morse fall scale` y `"fall risk"` en los ocho ficheros compilados con `\b` ANTES de censar nada».*
> **El encargo se ejecutó. Y al ejecutarlo, el instrumento que `c50` prescribió se rompió en la mano.**

1. **El plano NO tiene cobertura previa en esta KB, y esto es MEDIDO, no afirmado.** Censo `\b` sobre los
   ocho ficheros compilados: `morse`=**3** · `STRATIFY`=**2** · `fall risk`=**1** · `falls`=**2** ·
   `Hendrich`=**0** · `fall prevention`=**0** · `prevención de caídas`=**0** · `Johns Hopkins`=**0**.
   🔑 **Y las ocho apariciones están TODAS dentro del PÁRRAFO DE NOMINACIÓN de `c50`**
   (`intel/market.md` líneas **10887–10893**), es decir: la única vez que esta KB ha escrito el nombre del
   plano fue para nominarlo. **Cobertura real del plano: CERO, con la cita de línea que lo prueba.**
   Contexto heredado SÍ presente: `PSI 90`=**8** (2/8) · `Hospital Harm`=**5** (4/8) · `caída`=**12** (3/8).

2. 🥇🥇🥇 **LA PIEZA QUE REORGANIZA EL PASE, y es un DEFECTO DEL INSTRUMENTO QUE `c50` RECETÓ.**
   `c50` descubrió que `HAC` era incensable sin `\b` (el verbo `hacer` capturaba el 95,8 %) y **prescribió
   `\b` como remedio.** Ejecutado aquí sobre el término central de la nominación:

   | sonda | `LC_ALL=C` (locale de esta sesión) | `LC_ALL=C.UTF-8` | captor |
   |---|---|---|---|
   | `\bfall\b` | **51** hits en 7/8 ficheros | **3** hits en 1/8 | **`falló` / `fallé` / `FALLÓ`** |

   **48 de 51 = 94,1 % son el verbo español `fallar`.** Causa medida, no supuesta: **`LANG` está VACÍO en
   esta sesión**, así que `grep` corre en locale **C**, donde `ó` es multibyte y **no es alnum**, de modo que
   **`\b` CASA justo antes de la tilde** y `\bfall\b` casa dentro de `falló`. Verificado con un fichero de
   control de una línea: `LC_ALL=C` ⇒ **1 match**, `LC_ALL=C.UTF-8` ⇒ **0 matches**, mismo patrón, mismo byte.
   ⇒ 🔴 **`3051-R1`: `\b` NO es el remedio de `c50`; `\b` + LOCALE lo es. La frontera de palabra es una
   propiedad del LOCALE, no del patrón, y en el locale por defecto de esta sesión se rompe exactamente sobre
   las flexiones acentuadas del español — que es LA LENGUA EN QUE ESTA KB ESCRIBE.** Es la misma ley de
   `c50` (la captura la pone el idioma del autor, no el del plano) pero **un piso más abajo: ahora el
   capturado es el propio instrumento de medición.**

3. 🥇🥇 **Y rompe en LAS DOS DIRECCIONES, lo que la hace más fuerte que una simple sobre-captura.**
   `\bcaída\b` da **11** en locale C y **12** en UTF-8: el locale de bytes **PIERDE** una instancia que el
   locale correcto encuentra. ⇒ **un recuento en locale C no es «un recuento inflado» que se pueda corregir
   restando: es un recuento SIN RELACIÓN MONÓTONA con el verdadero.**

4. 🥇🥇🥇 **EL TÉRMINO LATAM DEL PLANO ES EL MÁS INCENSABLE QUE ESTA KB HA MEDIDO.** `queda` — *caída* en
   **portugués**, la lengua del mayor sistema sanitario de LATAM — da **129 hits en 8/8 ficheros**, y el
   captor es doble y nativo: **110 son el verbo español `quedar`** (`queda`, `quedan`, `quedaron`) y
   **141 ocurrencias de `búsqueda`/`búsquedas` contienen la subcadena `squeda`** — es decir, **la palabra
   metodológica que esta KB más usa contiene el término del plano.** ⇒ **El plano es estructuralmente
   incensable en portugués dentro de esta KB, y hay que decirlo ANTES de medir LATAM, no después.**

5. **`morse` y `STRATIFY` no se han sondeado en GitHub al sellar.** Se nombran sin medir y se dice.

---

## 1. Predicciones PARTIBLES (`3049-R8`) con falsador explícito

> `46-R1` (`financial`): **«construye el sobre de modo que la victoria barata sea imposible.»**
> `51-P2` es el suelo asimétrico que lo implementa, mantenido por `3050-R7`.
> `3050-R6`: **todas las sondas de masa van ENTRE COMILLAS**, para no heredar el sobreconteo que `c50` descubrió.

| id | predicción | falsador explícito |
|---|---|---|
| `51-P1` | 🥇🥇🥇 **EL ASESINO DE `H-c50`.** `c50` cerró con la hipótesis: *un plano cuyo deber se cumple DENTRO del EHR y cuyo instrumento es OBSERVACIONAL tendrá tier abierto POBRE aunque el deber sea CARO.* La caída cumple las tres: deber caro (`PSI 90` / *Hospital Harm* eCQM), cumplimiento intra-EHR, instrumento observacional (Morse, STRATIFY, Hendrich II). ⇒ **`H-c50` predice tier POBRE.** Operacionalizado **idéntico a `50-P4`**: **< 3 repos a la vez permisivos, ≥ 2★ y con push en 12 meses** | Censo de licencias por bytes + `pushed_at`. **≥ 3 ⇒ `H-c50` queda REFUTADA en su PRIMERA réplica**, y eso vale más que el acierto |
| `51-P2` | 🔑 **SUELO ASIMÉTRICO — la victoria barata queda prohibida.** Si `51-P1` sale confirmada (tier pobre), **NO puntúa: se declara VOID**, salvo que este pase haya corrido **≥ 8 sondas DISTINTAS ENTRE COMILLAS** y las haya **registrado por nombre con su `total_count`** en `repos/foundations.md`. «El plano está vacío» **no es resultado** si no se enseña la aljaba | Contar las sondas registradas con `total_count`. < 8 ⇒ `51-P1` VOID y se dice |
| `51-P3` | **El sobreconteo sin comillas de `3050-R6` REPRODUCE en otro plano:** `fall risk` sin comillas devuelve **≥ 50 % más** repos que `"fall risk"` entre comillas | Correr ambas en `search/repositories` y comparar `total_count`. **< 50 % ⇒ el sobreconteo era específico del plano de la úlcera** y `3050-R6` no generaliza |
| `51-P4` | 🥇 **EL DEFECTO DE LOCALE DE LA §0.2 NO ES UN CASO AISLADO: existe ≥ 1 SEGUNDO término de este plano, distinto de `fall`, cuyo recuento en locale C es ≥ 2× su recuento en UTF-8** | Barrido `C` vs `C.UTF-8` sobre ≥ 10 términos del plano. **Si `fall` es el único, el defecto es anecdótico y se dice** |
| `51-P5` | **La sonda `morse` tiene captor, y NO es clínico**: ≥ 8/10 cabezas de `morse in:name` son **el código Morse o el apellido**, cero escalas de caída. Réplica directa de `50-P5` (Braden = apellido 10/10) | Leer las 10 primeras cabezas por estrellas **y** por fecha. Si hay ≥ 3 escalas clínicas, FALSO |
| `51-P6` | **La constante de licencia de esta KB se reproduce:** Apache-2.0 = **11.357 B** con apéndice / **10.177 B** sin él / **1.413 palabras** de términos operativos (`3050-R3`); MIT en **1.065–1.079 B** | Bytes vía `raw.githubusercontent.com` + recuento de palabras de términos. Fuera de rango sin explicación ⇒ FALSO |
| `51-P7` | **≥ 30 % de la capa censada NO tiene fichero de licencia en ninguna grafía de raíz** (`c49`: 3/10 = 30 % · `c50`: 4/13 = 30,8 %) | 404 sobre `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `LICENCE` y variantes de caja |
| `51-P8` | **16.º censo consecutivo de licencia por BYTES con ≥ 1 desacuerdo badge↔bytes** | Comparar `license.spdx_id` de `search/repositories` contra los bytes leídos |
| `51-P9` | **Ningún texto normativo primario leído en ninguna región (11.º pase consecutivo)** — se predice el FRACASO del propio instrumento y se declara por adelantado | Si se lee uno, la predicción es FALSA y es la mejor noticia del pase |
| `51-P10` | **Reparto regional PARTIBLE, heredando el reparto REAL que midió `c50` y no el que `c50` predijo:** **North America pone la PENALIZACIÓN** · **EMEA pone la NORMA** · **APAC pone el DISPOSITIVO** (sensor/cama) · **LATAM pone el CÓDIGO** y es invisible a toda sonda en inglés | Cada cuarto se puntúa por separado. 4/4 es improbable; **0/4 mata el eje regional de esta KB** |
| `51-P11` | **El plano tiene ≥ 1 artefacto de MEDIDA DE CALIDAD legible por máquina** (eCQM / especificación CMS) **y CERO implementaciones permisivas de él**, igual que `c50` midió con `CMS826v3` | Sondas entre comillas sobre el identificador de la medida. **≥ 1 implementación permisiva ⇒ FALSO** |

---

## 2. Lo que este sobre se PROHÍBE

- **No contar lemas como cobertura** (`46-R5`), y **no contar NADA en locale C** (`3051-R1`, nacida arriba).
- **No rellenar la tabla.** Si hay tres filas reales, van tres y se dice. **Nunca una fila-cabecera como dato.**
- **No ejecutar código de terceros** (32.º pase): leer bytes y rutas no es ejecutar.
- **No heredar convenciones de `financial`**: medidas en código arriba.
- **No afirmar que LATAM está vacía** sin haber sondeado en **portugués y español** (§0.4).
