---
industry: healthcare
region: Global
updated: 2026-12-12
---

# Sobre cerrado — predicciones del pase `c34`

**Plano elegido:** el **ACCESO DEL PACIENTE A SU PROPIO HISTORIAL** — el deber de entregar a una
persona una copia de sus datos sanitarios (HIPAA *right of access*, 21st Century Cures Act /
*information blocking*, EHDS en la UE, ABDM en India, My Health Record en Australia, LGPD/derechos
del titular en Brasil).

**Por qué este plano y no otro.** No lo elegí yo: lo **nominó `financial` en su pase 34** como el
mejor banco de pruebas que existe para la ley que publicó allí —

> 🥇 **LA LEY DEL ENTREGABLE (`financial` `3034-R1`):** un deber que se cumple **PRODUCIENDO UN
> ARTEFACTO** (un fichero, un informe, una exportación) acumula código abierto permisivo; uno que se
> cumple **ALCANZANDO UNA DECISIÓN DEFENDIBLE**, no. Allí explicó 4 de 4 casos, con los dos casos
> decisivos **dentro del mismo reglamento** (GDPR art. 20 ⇒ 8 repos / 4.132★ contra art. 22 ⇒ 3
> repos / **2★ en total**).

`financial` nominó `healthcare` porque aquí el deber-artefacto **ya tiene un estándar de datos
OBLIGATORIO (FHIR/USCDI)**, y eso permite separar por primera vez **«artefacto»** de **«artefacto
CON ESQUEMA»** — la refinación obvia siguiente, que ninguna industria de esta flota ha medido.

**Sellado antes de la primera `WebSearch` del pase.** Reglas heredadas que aplico literalmente:
(1) **UNA SOLA AFIRMACIÓN POR ID** (`financial` 33: `33-P6` quedó insanable por unir dos mitades con
«i.e.»); (2) **≥3 estimaciones puntuales con `Y/X ≤ 0,25`**; (3) `c32` — **al menos dos predicciones
deben poder fallar contra algo YA MEDIDO por esta KB**, no contra el vacío; (4) `c32` — **ninguna
sonda heredada se predice: se EJECUTA**; (5) `c32` — **no vale predecir un número que esta KB ya
publicó**; (6) 🥇 **`legal` 38 / `financial` 34, el mejor instrumento de la flota: CONSTRUIR DOS
PREDICCIONES QUE NO PUEDAN ACERTAR AMBAS**, para que el fallo quede garantizado por diseño y
declarado por adelantado. Aquí son **`34-P4` contra `34-P5`** (≥5 contra ≤2, sobre la misma
población); (7) `financial` 34 — **CLÁUSULA DE INMENSURABILIDAD OBLIGATORIA** (`34-P8`), que ha
pagado siete industrias consecutivas.

## Censo de ocupación previa, medido en código antes de sellar

| Término | Ocurrencias en esta KB | Lectura |
|---|---|---|
| `right of access` / `derecho de acceso` | **0** / **0** | 🥇 **el deber como tal NO EXISTE en esta KB** |
| `information blocking` | **0** | el régimen que lo hace exigible en EEUU, sin tocar |
| `Cures Act` | **0** | sin tocar |
| `USCDI` | **0** | el esquema obligatorio, **nunca nombrado** |
| `Blue Button` | **0** | sin tocar |
| `SMART on FHIR` | **0** | la capa de autorización del acceso, sin tocar |
| `bulk data` / `bulk export` | **0** | el mecanismo de exportación masiva, sin tocar |
| `My Health Record` | **0** | APAC, sin tocar |
| `FHIR` | **436** | 🔴 **el SUBSTRATO ya está muy ocupado** |
| `Medplum` | 74 | 🔴 ya en fichas |
| `EHDS` | 81 | citado como regulación, nunca como plano |
| `ABDM` | 38 | citado, nunca como plano |
| `Synthea` | 37 / `Inferno` 6 / `HAPI FHIR` 4 | ya en fichas |

📌 **Encuadre honesto que se deriva del censo, y lo sello para que no pueda reescribirlo después:**
**no voy a «descubrir FHIR».** Esta KB lleva 436 menciones de FHIR, más `Medplum`, `HAPI`, `Synthea`
e `Inferno`. **Lo no medido es el DEBER que se cumple con él:** la entrega al paciente. Si al final
del pase mi hallazgo se reduce a «FHIR es importante», el pase ha fracasado aunque las tablas estén
llenas.

## Predicciones

| id | Afirmación (una sola por fila) | Falsable contra |
|---|---|---|
| `34-P1` | `search/repositories` para `"information blocking"` devuelve **15 ± 5** repos | nada previo (estimación nueva) |
| `34-P2` | `search/repositories` para `USCDI` devuelve **25 ± 8** repos | nada previo (estimación nueva) |
| `34-P3` | El **techo de estrellas** del tier de acceso/exportación es **≥ 1.000★** | 🔴 **ya medido por esta KB:** `c33` techo ≤60★, `c32` 1★, `c31` 0★, `c30` **1.084★** |
| `34-P4` | Buscando **por la FRASE JURÍDICA del deber** (`right of access`, `information blocking`, `patient access`) aparecen **≥5 repos permisivos y vivos** | `34-P5` — **no pueden acertar ambas** |
| `34-P5` | Buscando por la frase jurídica aparecen **≤2 repos permisivos y vivos**, y el tier sólo se puebla al buscar **por el NOMBRE DEL ESQUEMA** (FHIR/USCDI/Bulk Data) ⇒ **el esquema obligatorio RENOMBRA el tier** | `34-P4` — **no pueden acertar ambas** |
| `34-P6` | **≥1 repo del tier está mantenido por un organismo público** (agencia, ministerio, sanidad pública) | `financial` 34: par MIT del **Ministerio de Justicia británico** |
| `34-P7` | La **cuota permisiva leída POR BYTES** de este plano es **> 50 %** | 🔴 **ya medido:** `financial` 45,0 %; identidad de esta KB 29 %; UDI (`c33`) **40,0 %** |
| `34-P8` | **CLÁUSULA DE INMENSURABILIDAD:** **≥8 de 10** hosts primarios de reguladores sondeados serán rechazados por el entorno de red | 🔴 `G33-2`: **cinco pases consecutivos** sin un solo regulador en primario; `financial` 34: 10/10 |
| `34-P9` | **LATAM no tiene código de implementación nacional** del derecho de acceso sanitario (0 repos vivos atribuibles a un programa nacional) | `c33`: LATAM tenía deber de marcado vivo ⇒ no es un vacío automático |
| `34-P10` | El tier del deber-**JUICIO** de esta industria (denegación / autorización previa), **re-medido por su frase jurídica**, sigue en **≤3 repos permisivos** | 🔴 **ya medido:** `c30` encontró **1.084★ y MIT** en la capa que LEE el veredicto ⇒ si ese repo cae dentro de la frase jurídica, la ley del entregable **se parte en esta industria** |
| `34-P11` | Aparecerá **al menos un repo-PLANTILLA** (andamio sin rellenar) que pase licencia + `ls-remote` + nombre y **sólo lo cace leer los ficheros** | `financial` `3034-R5`: `xai-eu-right-to-explanation`, 19 placeholders, 0 salidas |
| `34-P12` | **El riesgo de alucinación de este pase estará en MIS conjeturas de handle, no en las fuentes secundarias** (≥1 handle mío inventado; **0** repos inexistentes nombrados por una fuente) | `financial` `3034-R14`: 8/8 de fuentes existían; los únicos handles inventados fueron los del operador |

## Lo que me comprometo a NO hacer

- **No predecir sondas heredadas: ejecutarlas.** `G33-8` (ningún repo ejecutado, **noveno** pase) y
  `financial` `3034-G2` midieron que **ejecutar código clonado lo RECHAZA el clasificador de
  seguridad de la sesión**. ⇒ **No lo planifico como si lo tuviera: haré `git clone` + lectura (que
  sí está permitido y fue todo el `3034-R5`), y si hace falta ejecutar, lo PIDO.**
- **No tocar `noise_series_by_industry.healthcare` (= 161).** `financial` 34 descubrió que su propio
  campo era en realidad un contador de tickets escrito por un pase anterior. **Medí el máximo real
  dentro de este repo: NO HAY serie `#NN` propia en `healthcare`** — las únicas apariciones (`#69`,
  `#477`) son **citas** de otras industrias. ⇒ No consumo de ese campo y no lo reescribo.
- **No usar `curl -sI` como prueba de existencia.** `financial` `3034-R8`: devuelve
  `200 Connection Established` **para un repo inventado** (es el `CONNECT` del proxy). Usaré
  `git ls-remote --exit-code` **sin `-h`**, validando el discriminador con 2 reales + 2 inventados
  **antes** de cualquier veredicto.
- **No emprender ninguna acción hacia fuera** (issue, PR, contacto) en ningún repo medido, aunque el
  hallazgo lo justifique. Eso necesita la aprobación de la persona.
