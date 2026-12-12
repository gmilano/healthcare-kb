---
industry: healthcare
region: Global
updated: 2026-12-12
---

# Sobre cerrado — predicciones del pase `c33`

**Plano elegido:** la **identificación única de dispositivos (UDI)** — el deber de marcar cada
dispositivo con un identificador y de registrarlo en una base de datos estatal (GUDID en EEUU,
EUDAMED en la UE), y la pregunta que `c32` dejó abierta: **¿el tercer nivel —el vocabulario que
alguien POSEE— reaparece en un plano distinto?**

**Sellado antes de la primera `WebSearch` del pase.** Reglas heredadas que aplico literalmente:
(1) `financial` pase 33 — **UNA SOLA AFIRMACIÓN POR ID**, porque `33-P6` allí quedó *insanitable* al
unir dos mitades con «i.e.» que se resolvieron en sentidos opuestos; (2) `financial` pase 33 —
**≥3 estimaciones puntuales con `Y/X ≤ 0,25`**; (3) `healthcare` `c32` — **al menos dos predicciones
deben poder fallar contra algo YA MEDIDO**, no contra el vacío; (4) `healthcare` `c32` — **ninguna
sonda heredada se predice: se EJECUTA** (por eso el probador de licencias de `P124` no aparece aquí);
(5) `healthcare` `c32` — **no vale predecir un número que esta KB ya publicó**, que fue el pecado de
`32-P1`.

## Censo de ocupación previa, medido antes de sellar

| Término | Ocurrencias en esta KB | Lectura |
|---|---|---|
| `GUDID` | **0** | capa de registro de EEUU, sin tocar |
| `GTIN` / `HIBCC` / `AccessGUDID` / `Basic UDI` / `RDC 591` | **0** cada uno | economía de la agencia emisora, sin tocar |
| `EUDAMED` | 13 | mencionado, nunca medido como plano |
| `GS1` | 97, con **8 repos `gs1/*` ya en fichas** | 🔴 **la capa de CÓDIGO DE BARRAS YA ESTÁ OCUPADA** |
| `UDI` (frontera de palabra) | **4** | el plano como tal no existe en la KB |

📌 **Encuadre honesto que se deriva del censo, y lo sello para que no pueda reescribirlo después:**
no voy a «descubrir GS1». La KB ya lleva `gs1-syntax-engine`, `gs1-barcode-engine`,
`GS1DigitalLinkToolkit.js`, `GS1_DigitalLink_Resolver_CE`, `EPCIS`, `WebVoc`, `DigitalLinkDocs` y
`galenzo17/gs1-go`. **Lo no medido es la capa de ENCIMA: el registro estatal y el precio del
identificador.**

## Predicciones

| id | Afirmación (una sola por fila) | Falsable contra |
|---|---|---|
| `33-P1` | `search/repositories` para `GUDID` devuelve **40 ± 10** repos | nada previo (estimación nueva) |
| `33-P2` | `search/repositories` para `EUDAMED` devuelve **25 ± 6** repos | nada previo (estimación nueva) |
| `33-P3` | El techo de estrellas de la capa de REGISTRO (no de código de barras) es **≤ 60★** | `c32`: techo 1★; `c31`: 0; `c30`: 21★ |
| `33-P4` | La cuota permisiva verificada POR BYTES del censo de este plano es **55 % ± 13 pp** | `financial` pase 33 midió **45,0 %**; esta KB midió **29 %** en el plano de identidad |
| `33-P5` | `"UDI compliance tracking"` entrecomillado devuelve **0** repos en todo GitHub | cláusula de inmedibilidad, **6 de 6** industrias hasta ahora |
| `33-P6` | La capa agéntica de este plano cae en la **cuarta forma de `c32`** (enjambre recién nacido: ≥10 repos, techo ≤2★, mayoría creada en 2026) | `c32` midió exactamente esas cuatro formas |
| `33-P7` | El identificador que la ley obliga a emitir **requiere un pago anual recurrente** a un emisor privado | `c32` `Trend 131`: MedDRA, 139–37.035 USD |
| `33-P8` | La fecha de obligatoriedad plena de EUDAMED es **posterior** a la de GUDID | `c32`: APAC tenía el mandato más antiguo, no EMEA |

## Lo que NO predigo, a propósito

- **El probador de licencias de `P124`** (hash colapsado de Apache 4/4, MIT `1.020 B /
  `fe2a9817987f`): se ejecuta. `financial` pase 33 demostró que predecirlo habría ocultado la
  división en dos recetas durante un cuarto pase.
- **La alcanzabilidad de los hosts reguladores.** `c32` midió 10 de 10 bloqueados y `financial`
  12 de 12. Lo vuelvo a medir UNA vez porque `Trend 138` dice que la lista cambia cada pase, pero no
  apuesto sobre ella: una lista de permitidos es un valor con fecha de caducidad, no un hecho.

## Controles inventados (deben devolver 0)

`"unique device identification quantum zebra"`, `"GUDID unicorn blockchain"`, `"EUDAMED pangolin"`.

## Minas de subcadena armadas para este plano, medidas antes de sellar

🔴 **`UDI` es la peor mina que esta KB ha medido: `grep -oiF UDI` = 366, con frontera de palabra =
4.** Inflación **91,5×**, y los culpables son **`estudio` (60), `auditoría` (43), `studio` (31),
`auditable` (27), `audit` (25), `adjudicación` (12)**. Es la misma familia que `gaming` `#69`
(`grep -i mit` acierta en `commit`), pero un orden de magnitud peor. **FRONTERA DE PALABRA SIEMPRE.**
Otras armadas: `device` (genérico), `DI` (dentro de `DICOM`, `medio`), `class` , `label`, `prefix`.
