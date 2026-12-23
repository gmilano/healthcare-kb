"""
c48 — instrumento del plano de la NUTRICIÓN CLÍNICA.

Importable SIN EFECTOS (`3043-R6` de financial): no hace red, no escribe, no imprime
al importarse. Todo el trabajo va en funciones puras + `selftest()`.

Mide las tres cosas que este pase descubrió que la flota hacía mal:

  1. `token_guard_verdict`  — `3048-R2'`: por qué `total_count` NO es un guardia.
  2. `spelling_variants`    — `3048-R3`: las grafías que hay que buscar de un instrumento.
  3. `normalise_license`    — `3048-R5`: publica EL NORMALIZADOR, no la constante.
"""

import hashlib
import re

REGIONS = ("North America", "EMEA", "APAC", "LATAM", "Global")


# ---------------------------------------------------------------- 3048-R2'
def token_guard_verdict(token, total_count, on_plane_heads, heads_read):
    """
    Veredicto de una sonda. La lección de c48: NINGUNA función del token
    (longitud, subcadena, conteo) predice su contenido.

    Devuelve (usable: bool, reason: str).
    `heads_read` es obligatorio: sin cabezas leídas no hay veredicto, se mire
    el conteo que se mire. Ésa es toda la regla.
    """
    if not heads_read:
        return (False, "SIN VEREDICTO: cabezas no leidas (3048-R2')")
    if on_plane_heads == 0:
        return (False, f"VETADO: {total_count} hits y 0/{heads_read} cabezas on-plane")
    return (True, f"USABLE: {on_plane_heads}/{heads_read} cabezas on-plane")


def length_rule_44R1(token):
    """La regla importada de `financial` 44: acronimo < 5 caracteres => vetado.
    c48 la REFUTA con SNAQ (4 car., no subcadena, y aun asi 0/20). Se conserva
    sólo para poder demostrar que falla."""
    return len(token) < 5


def substring_rule_3048R2(token, common_words):
    """Mi propio refinamiento sellado, REFUTADO por mi propio censo en el mismo
    pase. Se conserva por la misma razón que el anterior."""
    t = token.lower()
    return any(t in w.lower() for w in common_words)


# ---------------------------------------------------------------- 3048-R3
def spelling_variants(acronym, qualifiers=("SF", "UI", "UA")):
    """
    `c46` buscó `ICIQ-UI` y publicó «= 0». El fichero dice `ICIQ-SF` 9 veces.
    Genera las grafías que hay que probar ANTES de declarar un hueco.
    """
    a = acronym.strip().upper()
    out = [a, a.lower(), a.title()]
    for q in qualifiers:
        for sep in ("-", "_", ""):
            out += [f"{a}{sep}{q}", f"{a}{sep}{q}".lower()]
    seen, uniq = set(), []
    for s in out:
        if s not in seen:
            seen.add(s)
            uniq.append(s)
    return uniq


def path_queries(acronym, exts=("py", "ts", "java")):
    """`search/code` por RUTA, que es como se halló el activo nº1 del plano."""
    a = re.sub(r"[^a-z0-9]", "_", acronym.lower())
    return [f'"{acronym}" in:file extension:{e}' for e in exts] + [f"path:{a}"]


# ---------------------------------------------------------------- 3048-R5
def normalise_license(raw_bytes, strip_title=True):
    """
    EL NORMALIZADOR, publicado — que es lo que a esta KB le faltaba.

    `financial`/`c46`/`c47` citan constantes normalizadas (MIT 1.020 B /
    b854c0b41057; Apache sin apendice 9.007 B / f87b9863f290) y NINGUN pase
    publicó jamás el código que las produce, así que no son reproducibles.
    Esta función es explícita a propósito: quien no reproduzca una constante
    puede ahora decir CON QUÉ regla no la reproduce.

    Devuelve (n_bytes, sha256_12).
    """
    t = raw_bytes.decode("utf-8", "replace")
    keep = []
    for line in t.split("\n"):
        if re.match(r"^\s*Copyright\s*\(c\)", line, re.I):
            continue
        if strip_title and re.match(r"^\s*(The )?MIT License( \(MIT\))?\s*$", line, re.I):
            continue
        keep.append(line)
    s = re.sub(r"\n{3,}", "\n\n", "\n".join(keep)).strip() + "\n"
    b = s.encode()
    return (len(b), hashlib.sha256(b).hexdigest()[:12])


def strip_apache_appendix(raw_bytes):
    """`44-R3` de financial. 2 de 3 Apache de este plano NO TIENEN apendice,
    asi que esta ancla está rota: devuelve None cuando no hay apéndice en vez
    de fingir que normalizó algo."""
    t = raw_bytes.decode("utf-8", "replace")
    i = t.find("APPENDIX")
    if i < 0:
        return None
    b = (t[:i].rstrip() + "\n").encode()
    return (len(b), hashlib.sha256(b).hexdigest()[:12])


# ---------------------------------------------------------------- 3048-R1
def virginity(hits_by_class):
    """
    Seis clases de resta, no dos. La dominante en c48 fue (c), el libro mayor
    de nominaciones de la propia KB: 7 de 21 lineas.
    """
    classes = ("envelope", "homonym", "nomination_ledger",
               "adjacent_plane", "absence_citation", "toollist")
    gross = hits_by_class.get("gross", 0)
    subtracted = sum(hits_by_class.get(c, 0) for c in classes)
    return {"gross": gross, "subtracted": subtracted,
            "real_on_plane": gross - subtracted,
            "dominant": max(classes, key=lambda c: hits_by_class.get(c, 0))}


def selftest():
    """Autotest. No toca la red ni el disco."""
    r = []

    def chk(name, cond):
        r.append((name, bool(cond)))

    # 3048-R2': el conteo no decide; las cabezas sí.
    chk("t1 SNAQ vetado pese a conteo bajo",
        token_guard_verdict("SNAQ", 103, 0, 20) == (False, "VETADO: 103 hits y 0/20 cabezas on-plane"))
    chk("t2 sin cabezas no hay veredicto", token_guard_verdict("MUST", 93273, 0, 0)[0] is False)
    chk("t3 sin cabezas el motivo lo dice", "cabezas no leidas" in token_guard_verdict("X", 1, 5, 0)[1])
    chk("t4 usable cuando hay cabezas on-plane", token_guard_verdict("sarcopenia", 324, 6, 10)[0] is True)
    # las dos reglas refutadas fallan sobre SNAQ, que es el punto
    chk("t5 44-R1 vetaria SNAQ (y se equivoca)", length_rule_44R1("SNAQ") is True)
    chk("t6 3048-R2 NO veta SNAQ (y tampoco acierta)",
        substring_rule_3048R2("SNAQ", ["snack", "snake", "must", "glimmer"]) is False)
    chk("t7 3048-R2 si veta GLIM", substring_rule_3048R2("GLIM", ["glimmer", "glimpse"]) is True)
    # 3048-R3
    v = spelling_variants("ICIQ")
    chk("t8 variantes incluyen la grafia que c46 NO buscó", "ICIQ-SF" in v)
    chk("t9 variantes incluyen la que si buscó", "ICIQ-UI" in v)
    chk("t10 variantes sin duplicados", len(v) == len(set(v)))
    chk("t11 path_queries produce un path:", any(q.startswith("path:") for q in path_queries("NRS-2002")))
    # 3048-R5
    mit = (b"MIT License\n\nCopyright (c) 2026 Alguien\n\n"
           b"Permission is hereby granted, free of charge, to any person obtaining a copy\n")
    a, _ = normalise_license(mit, strip_title=True)
    b2, _ = normalise_license(mit, strip_title=False)
    chk("t12 quitar titulo reduce mas que no quitarlo", a < b2)
    chk("t13 normalizador determinista", normalise_license(mit) == normalise_license(mit))
    chk("t14 sin apendice devuelve None", strip_apache_appendix(b"Apache License\nno appendix here\n") is None)
    chk("t15 con apendice recorta", strip_apache_appendix(b"body text\nAPPENDIX: how to apply\n")[0] == len(b"body text\n"))
    # 3048-R1
    vv = virginity({"gross": 21, "envelope": 0, "homonym": 4, "nomination_ledger": 7,
                    "adjacent_plane": 3, "absence_citation": 2, "toollist": 1})
    chk("t16 virginidad real = 4", vv["real_on_plane"] == 4)
    chk("t17 la clase dominante es el libro mayor", vv["dominant"] == "nomination_ledger")
    chk("t18 region es vocabulario cerrado de 5", len(REGIONS) == 5 and "Latam" not in REGIONS)
    return r
