#!/usr/bin/env python3
"""
c50 — EL ALCANCE DEL DIFF.

Corrige la herramienta de `financial` p46 (`p46-the-word-diff`), que esta KB
heredó como deuda de flota nº 4. Aquel diff compara el fichero ENTERO y por eso
marca REWORDED a licencias cuyos TÉRMINOS son palabra-por-palabra idénticos y
cuya única diferencia está en el APÉNDICE — que es justo la parte que la propia
licencia te MANDA rellenar («Copyright [yyyy] [name of copyright owner]»).

Verdictos, siempre sobre los TÉRMINOS OPERATIVOS (apéndice excluido):
  IDENTICAL  — bytes iguales
  REFLOWED   — cero palabras distintas, sólo espacios/saltos  => legalmente igual
  REWORDED   — >=1 palabra distinta en los términos           => NO reutilizar sin leer
y por separado:
  APPENDIX_FILLED / APPENDIX_RESTYLED  — cambios SÓLO en el apéndice (inocuos)

No ejecuta nada de terceros: sólo lee texto.
"""
import re
import sys
import unicodedata

# Frontera del apéndice en las familias que esta KB audita.
APPENDIX_MARKERS = (
    "APPENDIX: How to apply the Apache License to your work",
    "END OF TERMS AND CONDITIONS",
    "How to Apply These Terms to Your New Programs",
)
MIN_TERMS_WORDS = 120   # suelo: por debajo, la muestra no da para un verdicto


def split_terms(text):
    """Devuelve (terminos, apendice). Corta en el PRIMER marcador presente."""
    for m in APPENDIX_MARKERS:
        i = text.find(m)
        if i != -1:
            return text[:i], text[i:]
    return text, ""


def words(text):
    """Normaliza a lista de palabras. NFC para que un acento compuesto no cuente
    como palabra distinta (lección de `c43`: los acentos se degradan por una vía
    que el instrumento de acentos no ve)."""
    text = unicodedata.normalize("NFC", text)
    return [w for w in re.split(r"\s+", text) if w]


def verdict(a_text, b_text):
    a_terms, a_app = split_terms(a_text)
    b_terms, b_app = split_terms(b_text)
    aw, bw = words(a_terms), words(b_terms)

    out = {
        "terms_words_a": len(aw),
        "terms_words_b": len(bw),
        "terms_bytes_a": len(a_terms.encode()),
        "terms_bytes_b": len(b_terms.encode()),
        "appendix_present": bool(a_app) and bool(b_app),
    }

    if min(len(aw), len(bw)) < MIN_TERMS_WORDS:
        out["verdict"] = "SUPPRESSED"
        out["why"] = ("menos de %d palabras de términos: muestra insuficiente"
                      % MIN_TERMS_WORDS)
        return out

    if aw != bw:
        diff = [(x, y) for x, y in zip(aw, bw) if x != y]
        out["verdict"] = "REWORDED"
        out["term_departures"] = len(diff) + abs(len(aw) - len(bw))
        out["examples"] = diff[:5]
        return out

    # Términos palabra-idénticos. ¿Difieren en bytes (reflow) o sólo el apéndice?
    if a_terms == b_terms:
        out["verdict"] = "IDENTICAL"
    else:
        out["verdict"] = "REFLOWED"
        out["why"] = "cero palabras distintas en los términos; sólo espaciado"

    if a_app != b_app:
        aa, ba = words(a_app), words(b_app)
        placeholder = re.compile(r"[\[\{](yyyy|name of copyright owner)[\]\}]", re.I)
        if placeholder.search(a_app) and not placeholder.search(b_app):
            out["appendix"] = "APPENDIX_FILLED"
        else:
            out["appendix"] = "APPENDIX_RESTYLED"
        out["appendix_departures"] = sum(
            1 for x, y in zip(aa, ba) if x != y) + abs(len(aa) - len(ba))
    return out


def main(argv):
    if len(argv) != 3:
        print("uso: scoped_licence_diff.py <canonica.txt> <candidata.txt>")
        return 2
    a = open(argv[1], encoding="utf-8", errors="replace").read()
    b = open(argv[2], encoding="utf-8", errors="replace").read()
    r = verdict(a, b)
    print("VERDICT (términos operativos): %s" % r["verdict"])
    for k in ("why", "term_departures", "examples", "appendix",
              "appendix_departures"):
        if k in r:
            print("  %-20s %s" % (k, r[k]))
    print("  terms_words          a=%s b=%s" % (r["terms_words_a"], r["terms_words_b"]))
    print("  terms_bytes          a=%s b=%s" % (r["terms_bytes_a"], r["terms_bytes_b"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
