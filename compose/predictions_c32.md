---
industry: healthcare
region: Global
updated: 2026-12-11
---

# 🔮 Sobre sellado — c32 (farmacovigilancia / notificación de acontecimientos adversos)

> **Sellado `2026-12-11T20:35:18Z`, ANTES de la primera búsqueda del pase.** Se puntúa en
> `agents/trending.md` del mismo pase. La regla heredada de `financial` (pase 32) se mantiene:
> **al menos DOS predicciones tienen que poder fallar contra algo YA MEDIDO** por esta KB o por mí
> antes de sellar. Una predicción que no puede fallar es un adorno.

## El plano

**La farmacovigilancia.** Elegido porque el traspaso de `financial` (pase 32, `T240`) ordena
aplicar a `healthcare` la **TRAMPA DE NIVEL**: la obligación no vive en el acto que se cita, vive en
el **segundo nivel** que ese acto delega. Y porque lo medí antes de elegir: en 31 pases de esta KB
`MDCG` = **0**, `Common Specification` = **0**, `acto delegado` = **0**, `45 CFR` = **0**.
El vocabulario del segundo nivel no existe en esta KB.

## Predicciones

| id | Predicción | Puede fallar contra |
|---|---|---|
| `32-P1` | `pharmacovigilance stars:>=10` sigue dando **12 ± 3** repos en todo el mundo | 🔴 **cifra YA PUBLICADA por esta KB** (`agents/top.md` l.542: «12 repos en todo el mundo»). Si el corpus se ha movido, falla. |
| `32-P2` | La capa agéntica de este plano es **0** en `pharmacovigilance MCP` y en `adverse event reporting agent` entrecomillado | el patrón de c29/c30/c31 (0 en 4 de 5 consultas) |
| `32-P3` | La afirmación heredada «**el único sistema E2B completo es GPL-3.0**» se reproduce al remedirla | 🔴 **afirmación YA PUBLICADA por esta KB.** Si encuentro un E2B permisivo, falla. |
| `32-P4` | **MedDRA no tiene distribución abierta permisiva**, y cualquier repo que publique sus términos tendrá defecto de licencia o será un subconjunto | la trampa de terminología ya medida en c-anteriores (LOINC/SNOMED) |
| `32-P5` | **Cláusula de inmedibilidad (obligatoria, 5/5 en la flota):** `guidance document tracking`, `label change tracking` y `recall tracking` saldrán **≤ 5** cada una | `legal` 0, `financial` 1 y 4 |
| `32-P6` | La asimetría vendible será **EMEA tiene el instrumento (pasarela E2B(R3) obligatoria), North America tiene el VOLUMEN público (FAERS)** | podría invertirse |
| `32-P7` | El segundo nivel estará **ausente del substrato abierto**: 0 repos que sigan **MDCG** o **Common Specifications**, aunque sí haya repos de E2B | `T240` dice que el segundo nivel falta en los corpus; si aquí está, falla |
| `32-P8` | **LATAM tendrá obligación escrita (ANVISA) y CERO producto abierto**, nº-ésimo pase consecutivo | si aparece producto brasileño, falla |

## Lo que NO predigo

No predigo el techo de estrellas del plano, porque c31 lo midió en 255★ sobre un corpus de 8.506 y
no tengo base para extrapolar de un plano a otro. No predigo cifras de mercado.
