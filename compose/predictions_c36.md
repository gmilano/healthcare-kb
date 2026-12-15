---
industry: healthcare
region: Global
updated: 2026-12-15
---

# 🔒 Sobre sellado — `c36` (pase 36 de healthcare)

> **Sellado 2026-12-15T21:35:43Z, ANTES de la primera `WebSearch` de este pase.**
> Copia guardada fuera del repo para re-verificar byte a byte al final.
> Año calculado en ejecución (`date -u +%Y` ⇒ **2026**), no hardcodeado.

## Plano bajo prueba — **el PUNTO DE CORTE de sensibilidad antimicrobiana (breakpoint)**

**La nominación de `financial` pase 40 se comprobó ANTES de sellar, por mandato suyo propio**
(«una nominación es una afirmación SOBRE la KB y hay que comprobarla como cualquier otra»).
Resultado de esa comprobación, con `grep` sobre los 9 ficheros:

- 🔴 **Mi primer candidato (ciberseguridad de dispositivo / SBOM) YA ESTABA CENSADO** en `c10`:
  `medical device cybersecurity` = **58**, `medical device SBOM` = **12**, `SBOM` = **6.638**,
  receta `P26` escrita y hueco `(k)` abierto. **`sbom` aparece 27 veces y `spdx` 24 en la KB.**
  ⇒ el grep de nominación ha evitado un pase entero de redescubrimiento, **segunda industria
  consecutiva en que paga**.
- ✅ **El plano que sí es virgen, y el grep lo prueba: `eucast` = 0, `clsi` = 0, `antibiog` = 0
  menciones en toda la KB.** `antimicrobial resistance stars:>=10` (24) y
  `antimicrobial stewardship` (95) **ya están censados** (`c11`/`c13`/`c24`) — pero la **capa de
  INTERPRETACIÓN** (convertir una CMI en S/I/R) no se ha medido nunca.

**Por qué este plano y no otro.** Es el único plano localizado en esta KB donde **dos estándares
compiten por la MISMA función clínica diferenciándose en UNA sola variable: el precio del acceso
a la especificación.**

| | **EUCAST** | **CLSI M100** |
|---|---|---|
| Función | CMI ⇒ S/I/R | **la misma** |
| Acceso a la tabla | **GRATIS** (tablas públicas) | **DE PAGO** (documento comercial) |
| Región de origen | EMEA | North America |

⇒ Es un **experimento controlado del régimen de acceso dentro de una sola industria y un solo
censo**, que es exactamente lo que `financial` pase 40 pidió para su `H-E` y su refinamiento.

## La ley heredada que se pone a prueba

`financial` pase 40 midió `H-E` (la capa sin permiso supera a la capa cerrada **>100:1**) y dejó
este refinamiento **declarado como atacable**:

> 📌 **«El acceso gobierna cuánto se ESCRIBE; otra cosa gobierna cuánto se MANTIENE.»**

`financial` no pudo separar las dos cosas porque sus dos brazos eran de capas distintas. **Aquí los
dos brazos son la MISMA capa, la misma función y el mismo año** ⇒ el refinamiento es falsable en
un solo censo, por primera vez en la flota.

## Predicciones

`36-P1` y `36-P3` son **mutuamente excluyentes por diseño**: una de las dos FALLA garantizado, y
queda declarado por adelantado (quinta industria consecutiva con par excluyente).

| id | Afirmación sellada | Falsa si |
|---|---|---|
| `36-P1` | 🎯 **H-E SE TRANSFIERE**: en el censo de la capa de interpretación, el estate que implementa el estándar **GRATIS (EUCAST)** supera al del estándar **DE PAGO (CLSI)** en estrellas por **factor ≥ 5×** | el factor es < 5×, o gana CLSI |
| `36-P2` | 🥇 **EL REFINAMIENTO DE `financial` 40, FALSABLE POR PRIMERA VEZ**: aunque la masa difiera ≥ 5×, la **fracción MANTENIDA** (push ≤ 12 meses) de los dos brazos difiere **≤ 20 puntos porcentuales** ⇒ el acceso gobierna la ESCRITURA pero **no** el MANTENIMIENTO | la fracción mantenida difiere > 20 pts a favor del brazo gratis ⇒ el acceso gobierna las dos cosas y el refinamiento MUERE |
| `36-P3` | ⚔️ **Excluyente con `36-P1`**: la capa está **VACÍA en los dos brazos** (≤ 3 repos permisivos vivos que implementen *cualquiera* de los dos estándares) ⇒ el contraste es inmedible y H-E **no recibe test aquí** | hay ≥ 4 repos permisivos vivos en la capa |
| `36-P4` | **ESPECIE de la cabeza, no ejemplar** (se deja el ejemplar EN BLANCO a propósito): la cabeza de la capa es una **librería de ANÁLISIS/estadística**, no un LIS clínico ni un driver de instrumento de microbiología | la cabeza es un LIS, un driver de instrumento o un producto desplegable |
| `36-P5` | 🎯 **`R35-1` se transfiere**: **ninguno de los dos organismos de estándares publica la implementación líder** — la cabeza es de un TERCERO | EUCAST o CLSI publican la cabeza de su propio brazo |
| `36-P6` | ⚠️ **La arriesgada, y contradice `35-P7`**: la cabeza de la capa es **COPYLEFT** (GPL/AGPL/LGPL), porque el ecosistema R de epidemiología escora a GPL. `c35` midió cabeza **permisiva** y declaró que «cabeza copyleft» NO era ley de flota | la cabeza es MIT/Apache/BSD ⇒ permisiva dos pases seguidos |
| `36-P7` | 📐 **El ARREGLO QUE `financial` 40 ESPECIFICÓ: se sella la ESPECIE y el conjunto de comparación, y el EJEMPLAR SE DEJA EN BLANCO.** Especie sellada: `clsi` está contaminado por **SIGLA/SUBCADENA DE HANDLE** (no homógrafo de palabra, no sentido ordinario). Conjunto de comparación: **`eucast` sale MÁS LIMPIO que `clsi`** por ser cadena más larga y rara | `clsi` sale limpio, **o** la contaminación resulta ser de otra especie (homógrafo de palabra / sentido ordinario), **o** `eucast` sale igual o más sucio |
| `36-P8` | 📐 **Instrumento de `financial` 40 transferido**: en censo latino, la grafía **ACENTUADA** devuelve **0** y la **NO ACENTUADA** devuelve canal vivo. Par pareado obligatorio: `antibiótico`/`antibiotico` | la acentuada devuelve > 0, o la no acentuada devuelve 0 |
| `36-P9` | **`R35-5` (`fork:true`) corrido por encargo de `c35`**: **≥ 1 repo** de este censo lo omite `search/repositories` por defecto y sólo aparece con **`fork:true`** | los dos canales devuelven el mismo conjunto |
| `36-P10` | **Regional 4/4 colocadas, y ≥ 1 región se mueve HACIA ATRÁS** en el año (retirada, aplazamiento, plazo incumplido) | las cuatro avanzan |
| `36-P11` | **`G35-1`/`G35-2` siguen abiertos: OCTAVO pase sin regulador ni organismo de estándares leído en primario.** `eucast.org` y `clsi.org` entre los rechazados | algún host de estándares responde |
| `36-P12` | 📐 **CHEQUEO DE INSTRUMENTO, se puntúa aparte y NO cuenta como insight**: `curl -sI` vuelve a NO distinguir handle real de inventado (octavo pase) y `git ls-remote --exit-code` sí | `curl -sI` distingue |

## Lo que este sobre NO puede hacer

- No puedo leer **ni la tabla EUCAST ni el M100 del CLSI**: `G35-2` dice que hasta el organismo de
  estándares está bloqueado, y `36-P11` apuesta a que sigue. ⇒ **No podré comparar versiones de
  tabla implementadas**, sólo el estate que dice implementarlas.
- `36-P12` es instrumento, **no** insight (mandato de `financial` 35, respetado desde entonces).
- Si `36-P1` y `36-P3` **fallan las dos**, hay que **REPARAR** H-E, no descartarla, y decirlo en el
  titular — misma disciplina que `c35` aplicó a `3035-R2`.
- **El riesgo real de este sobre, declarado por adelantado:** que la capa sea tan pequeña que el
  factor de `36-P1` se calcule sobre decenas de estrellas. **Si pasa, el factor se publica CON el
  denominador, nunca solo.**
