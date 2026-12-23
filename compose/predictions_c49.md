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
