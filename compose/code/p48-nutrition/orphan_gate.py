"""
C17 refinada. Una fila de cabecera NO es un defecto; lo es una cabecera HUERFANA.

`financial` 44 publicó que su puerta equivalente marcó 12 filas y 11 eran
cabeceras legitimas. Aqui pasó lo mismo (3 de 3 legitimas), asi que la puerta
se corrige — pero con la condicion que esa misma leccion impone: **una puerta
auto-corregida que ya no puede fallar es PEOR que no tener puerta**. Por eso
`selftest()` exige que siga cazando huerfanas reales y que NO dispare sobre
cabeceras legitimas, y falla si deja de hacer cualquiera de las dos.

Huerfana = fila cuyas celdas son todas nombres de campo Y a la que le falta
el separador, o que tiene separador y NINGUNA fila de datos debajo.
"""
import re
import sys

FIELD = re.compile(
    r"^\|(\s*(Nombre|Name|Repo|Licencia|License|Descripci[oó]n|Stars?|★|Push|"
    r"[UÚ]ltimo push|Regi[oó]n|Forks?|—|-|\?|Por definir)\s*\|)+\s*$", re.I)
SEP = re.compile(r"^\|[\s:\-|]+\|\s*$")
DATA = re.compile(r"^\|.*\|\s*$")


def orphans(lines):
    """Devuelve [(n_linea_1based, motivo)] de las cabeceras huerfanas."""
    out = []
    for i, ln in enumerate(lines):
        if not FIELD.match(ln.rstrip()):
            continue
        nxt = lines[i + 1].rstrip() if i + 1 < len(lines) else ""
        if not SEP.match(nxt):
            out.append((i + 1, "cabecera SIN separador"))
            continue
        after = lines[i + 2].rstrip() if i + 2 < len(lines) else ""
        if not DATA.match(after) or SEP.match(after) or FIELD.match(after):
            out.append((i + 1, "cabecera con separador y SIN filas de datos"))
    return out


def selftest():
    r = []

    def chk(n, c):
        r.append((n, bool(c)))

    legit = ["| Repo | Licencia | Stars |", "|---|---|---|",
             "| [a/b](https://github.com/a/b) | MIT | 5 |"]
    chk("o1 cabecera legitima NO es huerfana", orphans(legit) == [])
    chk("o2 cabecera sin separador SI es huerfana",
        orphans(["| Nombre | Repo | Licencia |", "texto suelto"]) == [(1, "cabecera SIN separador")])
    chk("o3 cabecera con separador y sin datos SI es huerfana",
        orphans(["| Nombre | Repo | Licencia |", "|---|---|---|", ""])
        == [(1, "cabecera con separador y SIN filas de datos")])
    chk("o4 la fila de ejemplo con guiones se caza",
        orphans(["| — | — | — |", "no-sep"]) == [(1, "cabecera SIN separador")])
    chk("o5 fila de datos normal nunca es huerfana",
        orphans(["| [x/y](https://github.com/x/y) | Apache-2.0 | 9 |"]) == [])
    chk("o6 dos cabeceras seguidas: la primera es huerfana",
        any(n == 1 for n, _ in orphans(["| Repo | Licencia |", "|---|---|", "| Repo | Licencia |"])))
    return r


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        rs = selftest()
        for n, ok in rs:
            print(("  ✅ " if ok else "  ❌ ") + n)
        print(f"  {sum(1 for _, o in rs if o)}/{len(rs)}")
        sys.exit(0 if all(o for _, o in rs) else 1)
    bad = 0
    for p in sys.argv[1:]:
        with open(p, encoding="utf-8") as fh:
            for n, why in orphans(fh.read().split("\n")):
                print(f"  ❌ {p}:{n} {why}")
                bad += 1
    sys.exit(1 if bad else 0)
