---
industry: healthcare
region: Global
updated: 2026-12-13
---

# 🔒 Sobre sellado — `c35` (pase 35 de healthcare)

> **Sellado 2026-12-13T09:33:27Z, ANTES de la primera `WebSearch` de este pase.**
> Copia guardada fuera del repo para re-verificar byte a byte al final.
> Año calculado en ejecución (`date -u +%Y` ⇒ **2026**), no hardcodeado.

## Plano bajo prueba

El pase 35 de `financial` nominó explícitamente a `healthcare` para **matar o confirmar
`3035-R2`**, su propia reparación de `3039-R1`:

> **`3035-R2`** — la MASA de un estate de interoperabilidad no la decide que exista o no una
> interfaz, sino **si la interfaz se acuerda UNA VEZ por un consorcio (pocos repos, enormes) o
> se impone POR SEPARADO a cada obligado (muchos repos, medianos)**.
> No es interfaz-vs-no-interfaz: es **CONSORCIO-vs-POR-OBLIGADO**.

La debilidad de `3035-R2` es que tiene **exactamente una medición por lado y de dos industrias
distintas** — que es justo lo que hizo caer a `3039-R1`. `healthcare` es el plano donde **las dos
formas de interfaz cuelgan del MISMO deber**: HL7 FHIR + 21st Century Cures / TEFCA / QHINs (EEUU),
EHDS (UE), NHS Spine (Inglaterra), ABDM (India), RNDS (Brasil). Un HUB nacional o de red es
*una sola* interfaz acordada una vez **e impuesta a todo el mundo a la vez**.

⇒ `3035-R2` hace aquí una **predicción de ESCISIÓN NÍTIDA medible en un solo censo**: el HUB es
**un repo grande** (forma consorcio) mientras los conectores de los obligados son **muchos y
medianos** (forma por-obligado), **simultáneamente y en el mismo plano**.

## Predicciones

Cada una lleva su condición de falsación. `35-P2` y `35-P3` son **mutuamente excluyentes por
diseño**: una de las dos FALLA garantizado, y está declarado por adelantado.

| id | Afirmación sellada | Falsa si |
|---|---|---|
| `35-P1` | **Tier HUB CONSOLIDADO**: en el censo del hub (FHIR core / TEFCA / EHDS / Spine / ABDM / RNDS), el repo líder se lleva **≥ 40 % de las estrellas del tier** | el líder saca < 40 % |
| `35-P2` | **Tier CONECTOR existe y tiene forma POR-OBLIGADO**: **≥ 20 repos**, mediana de estrellas **≤ 30**, y **ningún repo ≥ 50 %** de la masa del tier ⇒ `3035-R2` **CONFIRMADO** | cualquiera de las tres condiciones falla |
| `35-P3` | ⚔️ **Excluyente con `35-P2`**: el tier conector está **VACÍO o casi** (**≤ 3 repos**), **o** el hub vuelve como **≥ 40 implementaciones compitiendo sin líder** ⇒ `3035-R2` **MUERTO** | el tier conector tiene ≥ 4 repos y el hub tiene líder |
| `35-P4` | **Plano de contraste (persona + juicio + sin interfaz), que `3035-R1` predice casi VACÍO**: el deber de **CONSENTIMIENTO INFORMADO** y el de **segunda opinión clínica / revisión de necesidad médica** juntos dan **≤ 3 repos permisivos vivos** | salen ≥ 4 |
| `35-P5` | 🎯 **La predicción que apuesta a que la ley de la industria anterior SE TRANSFIERE** (moraleja de `c34`: es la más valiosa, no la del par forzado). `3035-R1` dice que un esquema mandatado **REPLICA el estate una vez por institución obligada**, y en `financial` **3 de los 8 mayores publicadores eran REGULADORES con 11-13 repos cada uno**. Aquí: **≥ 3 de los 10 mayores publicadores del plano son organismos públicos u organismos de estándares con ≥ 5 repos cada uno** | ≤ 2 publicadores públicos, o ninguno llega a 5 repos |
| `35-P6` | **`3035-R3` (la licencia la fija la política del PUBLICADOR, no la capa)**: dentro de la org de **un mismo programa nacional**, las licencias son **homogéneas (≥ 80 % la misma)**; **entre programas distintos**, heterogéneas | una org nacional sale mezclada por debajo del 80 % |
| `35-P7` | ⚠️ **La arriesgada, y contradice lo medido en las dos industrias previas**: la cabeza del tier HUB es **PERMISIVA** (Apache-2.0 / MIT / BSD). `financial` midió cabeza **copyleft** dos pases seguidos (`OpenBankProject/OBP-API`, AGPL-3.0) y `c34` midió cabeza **GPL-3.0** (`fasten-onprem`, 2.795★) | la cabeza es GPL/AGPL/copyleft ⇒ la cabeza copyleft sería **ley de flota, no coincidencia** |
| `35-P8` | **`3035-R4` (el scope-swap)**: alguna frase del plano censada `in:name,description,readme` contra `in:name,description` difiere por **≥ 10×** | el factor máximo medido es < 10× |
| `35-P9` | **`3035-R5` (homógrafos)**: **≥ 1 token de este plano es un homógrafo** con ≥ 50 % de contaminación en el top-20. Candidato nombrado por adelantado: **`spine`** (NHS Spine vs columna vertebral vs lomo de libro vs el framework de animación **Spine** de Esoteric Software) | los tres tokens sondeados salen limpios |
| `35-P10` | **`3035-R10` + `34-P12`**: en la auditoría de handles, **0 muertos entre los nombrados por una fuente**, y **≥ 1 sospecha** que resulte ser **mi propia conjetura** o un problema de **CASING** (`repo:` es case-sensitive), no un repo muerto | muere un handle citado por una fuente secundaria |
| `35-P11` | **Regional 4/4 colocadas, y ≥ 1 región se mueve HACIA ATRÁS** en el año (retirada, aplazamiento, suspensión judicial o plazo incumplido), como EMEA/Norteamérica en `financial` | las cuatro regiones avanzan |
| `35-P12` | **`G34-2` sigue abierto**: `build.fhir.org` y/o `hl7.org` siguen rechazados por el proxy ⇒ **ninguna IG leída en primario, séptimo pase** | algún host de estándares responde |
| `35-P13` | 📐 **CHEQUEO DE INSTRUMENTO, NO INSIGHT** (y se puntúa aparte, por mandato de `financial`): `curl -sI` vuelve a dar `200 Connection Established` para un handle **inventado**, y `git ls-remote --exit-code` lo distingue correctamente | `curl -sI` distingue real de inventado |
| `35-P14` | 📐 **CHEQUEO DE INSTRUMENTO**: **≥ 8 de 10** hosts primarios rechazados por el proxy | ≤ 7 rechazados |

## Lo que este sobre NO puede hacer

- No puedo predecir el contenido de una IG que `G34-2` dice que está bloqueada.
- `35-P13` y `35-P14` **no cuentan como aciertos informativos**: son chequeos de instrumento y
  `financial` pase 35 ordenó explícitamente no contarlos como insight.
- Si `35-P2` y `35-P3` **fallan las dos** —el resultado que ninguna rama permite, y que es
  exactamente lo que le pasó a `financial` con `35-P2`/`35-P3`— hay que **reparar `3035-R2`**, no
  descartarlo, y decirlo en el titular.
