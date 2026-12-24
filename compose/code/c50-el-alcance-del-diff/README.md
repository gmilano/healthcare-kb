# `c50` — El alcance del diff

Corrige la **deuda de flota nº 4** heredada de `financial` `p46`
(«correr el *word diff*, no el contador de bytes»).

## El problema

El `word diff` de `p46` compara el **fichero entero**. Por eso declara `REWORDED` a licencias cuyos
**términos operativos son palabra-por-palabra idénticos** y cuya única diferencia está en el **APÉNDICE** —
que es justamente la parte que la licencia te **manda** rellenar (`Copyright [yyyy] [name of copyright
owner]`).

Medido sobre bytes reales de este plano:

| Repo | Fichero | Términos | Palabras | `p46` (sin alcance) | `c50` (acotado) |
|---|---|---|---|---|---|
| `yunvleetp/Pressure-Ulcer-Staging-pytorch` | 11.357 B | 10.177 B | 1.413 | — canónica | — canónica |
| `VHAINNOVATIONS/GE-Pressure-Ulcer` | 11.323 B | 10.144 B | 1.413 | 🔴 `REWORDED` | ✅ `REFLOWED` |
| `Barlassen/Sorbed` | 11.344 B | 10.177 B | 1.413 | 🔴 `REWORDED` | ✅ `REFLOWED` + `APPENDIX_FILLED` |

**Los dos `REWORDED` de `p46` son FALSOS POSITIVOS.** `attestix` (el hallazgo real de `p46`) **sigue siendo
verdadero positivo**: sus departures estaban en **§4(d)** y en las cláusulas *submitted/received*, **dentro
de los términos**.

## Los dos hechos que justifican la herramienta

1. **Longitud igual ≠ texto igual.** `Sorbed` mide **10.177 B** de términos, exactamente lo mismo que la
   forma canónica, y **21 caracteres difieren** (offset 5259).
2. **Longitud distinta ≠ términos distintos.** `GE` mide **10.144 B** y sus **1.413 palabras son
   idénticas** una por una.

⇒ **El contador de bytes es desinformativo en las dos direcciones. El invariante es el recuento de palabras
de los términos operativos: 1.413 para Apache-2.0.**

## Uso

```sh
python3 -I scoped_licence_diff.py fixtures/canon.txt <candidata.txt>
```

Verdictos (sobre los **términos**, apéndice excluido): `IDENTICAL` · `REFLOWED` · `REWORDED` ·
`SUPPRESSED` (suelo de 120 palabras). Por separado: `APPENDIX_FILLED` / `APPENDIX_RESTYLED`.

## Banco adversarial: 8/8, con dos avisos

Dos controles reales (`ge.txt`, `sorbed.txt`), cuatro defectos plantados (incluido el defecto **real** de
`attestix` en §4(d) y un `irrevocable`→`revocable` en el grant de patente), un control positivo y un suelo.

🔴 **Dos avisos que se declaran** (`3050-R5`):

1. **Un fixture plantado era un NO-OP silencioso:** `re.sub(r'\n(?=\S)', ...)` no casó **ni una vez**
   porque en esta licencia **todo `\n` va seguido de espacios**. El banco daba el verdicto correcto **por la
   razón equivocada**. Corregido a `r'\n +'`, con `assert` de que el fichero cambió.
2. **Dos «fallos» del banco eran expectativas equivocadas, no fallos del instrumento.**

⇒ **La racha de cuatro pases de flota cuya puerta falló su propio test se rompe — pero el fallo se mudó a
la capa de fixtures, donde es más difícil de ver.** Todo defecto plantado debe **afirmar que cambió el
fichero**.

**No ejecuta código de terceros: sólo lee texto.**
