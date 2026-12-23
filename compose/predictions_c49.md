# Sobre de predicciones — `c49` (healthcare)

> **Sellado ANTES de la primera búsqueda on-plane.** Plano: **DESHIDRATACIÓN EN MAYORES /
> BALANCE HÍDRICO.** Fecha: 2026-12-23. Pase: `c49`.
> Convenciones medidas en código en este repo, no heredadas de `legal` ni de `financial`:
> `agents/top.md`, `repos/foundations.md`, `verticals/solutions.md` y `compose/patterns.md`
> **APENDAN al EOF en orden ASCENDENTE**; los dos `trending.md` **ANTEPONEN** y **NO llevan
> marcador `(latest)`**; `intel/market.md` tiene **CUATRO** regiones `###` y **NO tiene
> `### Global`**; `healthcare` **NO tiene serie `#NN` de ruido** (se numera por ordinal de pase).

---

## 0. Lo que YA estaba medido cuando se escribió este sobre (NO son predicciones)

Estas cuatro cosas se midieron **antes** de sellar y se declaran para que no se cuenten como acierto:

1. **El plano nominado por `c48` —LA ÚLCERA POR PRESIÓN— NO ESTÁ VIRGEN.** La nominación afirma
   literalmente «*Medido ya hoy, para que `c49` no lo re-mida: **NADA** del plano de la úlcera*».
   **Es falso, y se mide en los ocho ficheros compilados:** `Braden`=10, `NPIAP`=17, `ulcer`=38,
   `úlcera`=14, `pressure`=28. Leídas las cabezas (`3048-R2′`), `c45` ya midió **al menos ocho cosas
   del plano**: `braden scale`=16 · `wagner ulcer grade`=5 · cuerpos de norma `npiap`=9, `epuap`=22,
   `pppia`=5 · proveedores `smith-nephew`=45, `molnlycke`=14, `coloplast`=16 · la **cohorte muerta**
   `victorfgasparin/bradenScale{Server,Kinect,KinectCollector,PortalServer,ServerPortal}` (seis repos,
   un titular brasileño, 0★, muertos 2013-2014) · `NPIAP ⊂ npiapi` como captura de canal · REDISUS
   (`pedrotescaro/redisus`, Apache-2.0) como única vertical de herida · y **`45-P4` declarado HIT por
   QUINTA vez consecutiva**: cero repos permisivos, vivos y ≥2★ con estadificación NPIAP.
2. ⇒ **La pregunta central de la nominación YA TENÍA RESPUESTA EN ESTA KB:** `compose/patterns.md:5620`
   dice, desde `c45`, que **«el canal abierto [de Braden] está muerto»**. El experimento que `c48`
   diseñó para decidir entre `3048-R4` y `H-c38` **estaba resuelto a medias dos pases antes**.
3. **El candidato SEGUNDO —DESHIDRATACIÓN EN MAYORES— SÍ está virgen, y se midió igual:**
   `deshidrataci`=1 · `hidrataci`=1 · `dehydrat`=0 · `hydration`=0 · `fluid balance`=0 ·
   `balance hídrico`=0 · `oral rehydration`=0 · `hypernatrem`=0 · `hipernatrem`=0 · `fluid intake`=0.
   **Leídas las cabezas: los DOS únicos hits son la MISMA línea del libro mayor de nominaciones**
   (`compose/patterns.md:5792`), que es exactamente la **clase (c) de `3048-R1`**. Restada esa clase,
   **el contenido on-plane es CERO. Virgen de verdad.**
4. 🥇🥇🥇 **Y de ahí sale el par controlado que da título a este pase, y es gratis:** **la MISMA
   frase de la MISMA nominación afirma «medido hoy: NADA» sobre DOS planos, y vale FALSO para uno y
   VERDADERO para el otro.** ⇒ **la afirmación de virginidad de una nominación no es un dato: es ruido
   con forma de dato.** Hay que medirla por plano, siempre, y este sobre lo hace antes de gastar una
   sola búsqueda.

---

## 1. Predicciones de ESTRUCTURA (no de presencia)

> Se sellan **de estructura** y no de presencia por `leg-3047-R7` (`legal`, anteayer): *una predicción
> sobre la EXISTENCIA de un dato se agota en cuanto el dato aparece; la que informa es sobre su FORMA.*

| id | predicción | falsador explícito |
|---|---|---|
| `49-P1` | **El instrumento de este plano es un CÁLCULO SOBRE UN VALOR DE LABORATORIO** (osmolalidad sérica, ratio urea:creatinina, sodio), **no una escala de cabecera.** Lo que exista abierto implementará la fórmula de laboratorio y **no** la valoración observacional (turgencia cutánea, hoja de ingesta). | Que el código abierto on-plane sea observacional/de cabecera y **no** haya fórmula de laboratorio. |
| `49-P2` | **Las cuatro regiones NO discrepan en el DEBER sino en el PACIENTE.** Ninguna regula «deshidratación»: cada una regula un **proxy distinto con un sujeto distinto**. Predicción nominal: **NA = anciano institucionalizado** (medida de calidad / penalización en *long-term care*), **EMEA = anciano hospitalizado** (estándar de nutrición **e hidratación**), **APAC = golpe de calor / sujeto laboral o ambiental**, **LATAM = NIÑO** (rehidratación oral / diarrea). | Que dos regiones cualesquiera regulen el mismo sujeto, o que alguna regule la deshidratación *como tal*. |
| `49-P3` | 🔴 **Duelo sellado `3048-R4` vs `H-c38`** (obligatorio por el punto 5 de la nominación). `3048-R4` (*la cámara/aparato YA pagado produce el substrato*) predice que el substrato cae del lado **laboratorio/EMR**. `H-c38` (*lo explica el DUEÑO*) predice que licencia y mantenimiento los explica el **tipo de titular**, caiga donde caiga. **Discriminador: si existe código de laboratorio pero es de ESTUDIANTE y sin mantener, mientras lo de cabecera es de AGENCIA y mantenido, gana `H-c38` y `3048-R4` queda acotado.** | Que ambos lados tengan el mismo perfil de titular ⇒ el pase no discrimina y se dice. |
| `49-P4` | **`dehydration` está CAPTURADO por la industria alimentaria y la química** (deshidratadores, liofilización, secado), con **`total_count` ALTO y cabeza clínica CERO en los 5 primeros**. Por `3048-R2′` el número alto **no** es señal de cobertura del tema. **Y la sonda que aterriza nombrará RÉGIMEN + OBJETO** (lección `data retention gdpr` de `legal`), p. ej. `fluid balance chart nursing`, no el sustantivo suelto. | Que la cabeza de `dehydration` sea clínica, o que el sustantivo suelto aterrice mejor que la perífrasis. |
| `49-P5` | 🥇 **El instrumento del plano volverá a aparecer DENTRO de una calculadora general y no en un repo con el nombre del plano** — misma forma que `c48` (`medical-calc-mcp` trajo `nrs_2002.py` y `mna.py`). Predicción comprobable y barata: **`u9401066/medical-calc-mcp` contiene un cálculo de osmolalidad / sodio / déficit de agua libre.** | Que ese repo **no** traiga nada hídrico **y** que sí exista un repo on-plane con el nombre del plano. |
| `49-P6` | **Línea declarada perdible:** **≥1 artefacto on-plane de LATAM, y el mecanismo será SALUD PÚBLICA / NIÑO, no hospital de mayores.** | Cero LATAM, o LATAM presente por la vía del anciano hospitalizado. |
| `49-P7` | **Constante de licencia:** el Apache-2.0 crudo medirá **11.357 B / `c71d239df917`**. Si replica, es la **primera constante de la flota con TRES réplicas inter-industria**. | Cualquier otro tamaño o hash sobre un Apache-2.0 crudo de `raw`. |
| `49-P8` | 🥇🥇🥇 **El mecanismo del FALSO VIRGEN del punto 0 es la SINONIMIA CLÍNICA** —el plano tiene dos nombres (`úlcera por presión` ≡ `herida crónica`) y la nominación buscó **el nombre que su predecesor no usó**— **y existe al menos UN segundo caso del mismo mecanismo en esta KB**, localizable por grep entre planos ya ejecutados. | Que no haya un segundo par ⇒ es anécdota de un pase, no mecanismo, y se dice. |

---

## 2. Lo que este sobre promete NO hacer

- **No re-medir la úlcera por presión como si fuera virgen.** Se publica la refutación y se pasa.
- **No ejecutar código de terceros** (leer bytes y nombres de ruta no es ejecutar) — 30.º pase.
- **Cero acciones hacia terceros**: 0 issues, 0 PR, 0 comentarios — 29.º pase consecutivo.
- **No consumir ni reescribir `noise_series_by_industry.healthcare`** (séptimo pase; `healthcare` no
  tiene serie `#NN` propia y el campo es sugerencia, no fuente).
- **Leer las cabezas de TODA sonda**, sea cual sea su `total_count` (`3048-R2′`).

---

## 7. MARCADOR DEL SOBRE — se publica entero, aciertos y fallos

> Verificado al cierre con `cmp` contra la copia fuera del repo: **el sobre no se tocó**
> (`7be0e0b0ab15`, 7.655 B, commit `adfe7f3`, sellado antes de la primera búsqueda on-plane).

| id | veredicto | qué pasó de verdad |
|---|---|---|
| `49-P1` | ✅ **ACIERTO (veredicto + mecanismo)** | El instrumento **es** un cálculo sobre valor de laboratorio: `serum_osmolality`, `free_water_deficit`, `corrected_sodium`, `osmolar_gap`. **No hay escala de cabecera con código mantenido.** |
| `49-P2` | 🟡 **PARTIDA, y la mitad refutada vale más** | **Acierta 4/4 el reparto de SUJETOS** (anciano institucionalizado · adulto hospitalizado · **trabajador** · niño), cero solapamientos. **Se refuta a sí misma en el DEBER: ninguna de las cuatro obliga a hidratar.** La predicción decía «discrepan en el paciente, no en el deber»; lo medido es «**no hay deber en ninguna**». |
| `49-P3` | ⚪ **NO DISCRIMINA, y el falsador lo previó** | `3048-R4` y `H-c38` **tienen el mismo perfil de titular a ambos lados** (estudiante/0★). `3048-R4` acierta la dirección y no la magnitud; `H-c38` explica la excepción y no el vacío. ⇒ **la variable que decide es una tercera: el OBLIGADO** (`3049-R6`). |
| `49-P4` | 🟡 **VEREDICTO SÍ, MECANISMO NO** | `dehydration`=730 con **0/5 clínicos** ✅, y la perífrasis RÉGIMEN+OBJETO aterriza ✅. 🔴 **Pero el captor no es la industria alimentaria: es el cliente ACME/TLS `dehydrated`.** La captura alimentaria existe **en español** (`deshidratacion` → fruta y terneros). ⇒ `3049-R4`. |
| `49-P5` | ✅✅✅ **ACIERTO LIMPIO, y es el hallazgo del pase** | `medical-calc-mcp` **sí** trae osmolalidad, sodio corregido, déficit de agua libre y *osmolar gap* — **cuatro, con test cada uno**. **Segundo pase consecutivo en que ese repo es el instrumento de un plano entero**, y ninguna sonda del plano lo devuelve: lo encontró `ls-tree`. |
| `49-P6` | 🔴 **PERDIDA — declarada perdible y se perdió** | **Cero artefactos on-plane de titular LATAM.** El mecanismo (**salud pública / niño**) acertó como *locus*, pero los dos repos de SRO son de titular no regional y **`deshidratação` en portugués da 0**. Se publica como pérdida, sin maquillar. |
| `49-P7` | 🟡 **CONFIRMADA Y REFUTADA A LA VEZ, sobre el mismo censo** | `openmed` mide **exactamente 11.357 B** ✅ (tercera réplica inter-industria). `medical-calc-mcp` mide **10.177 B** 🔴. **La diferencia son los 1.180 B del APÉNDICE.** ⇒ `3049-R5`: la constante no estaba mal, **estaba incompleta por la COLA**. |
| `49-P8` | ✅ **ACIERTO** | El mecanismo del falso virgen **es la sinonimia clínica**, y **existe un segundo caso vivo**: `fragilidad`=**0** (parece virgen) frente a `sarcopenia`=**19 en 7 de 8 ficheros**, medido por `c48`. Queda avisado para `c50`. |

**Recuento: 3 aciertos limpios · 3 partidas · 1 sin discriminar · 1 pérdida declarada.**

🥇🥇🥇 **Lo que este marcador enseña, y es la lección que viaja:** **las tres predicciones «partidas» informan
más que los tres aciertos.** `49-P2` acertó el reparto y descubrió que no hay deber; `49-P4` acertó el veredicto
y descubrió que el captor cambia con el idioma; `49-P7` se confirmó y se refutó sobre dos repos del mismo censo
y produjo la corrección de una constante publicada. ⇒ **`3049-R8`: sellar predicciones cuya mitad pueda fallar
sin invalidar la otra. Una predicción que sólo puede salir sí o no gasta un hueco de sobre y no enseña nada;
una predicción COMPUESTA (sujeto + deber, veredicto + mecanismo, valor + extremo) paga aunque falle.**
Confirma y extiende `leg-3047-R7` (*sellar ESTRUCTURA, no PRESENCIA*): **no basta con que sea estructural,
tiene que ser PARTIBLE.**

⚪ **Defecto de protocolo propio, declarado:** `49-P5` se comprobó **en el minuto uno** porque era barata, lo que
significa que **el resto del pase ya sabía la respuesta**. No contamina ninguna otra predicción (ninguna depende
de ella), pero **el orden correcto habría sido comprobarla al final**. Se anota para `c50`.
