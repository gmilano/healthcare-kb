#!/usr/bin/env python3
"""
c46 — instrumento del plano de la INCONTINENCIA  (healthcare-kb)

Publica TRES cosas y una sola de ellas es nueva:
  1. el normalizador de licencia de `c42`/`P132`, CON LA TERCERA REPARACION (titulo markdown),
  2. el modo `c45` CONSERVADO AL LADO aunque sea un NO-OP, para que su defecto siga siendo
     demostrable (disciplina `naive_family` de la flota: no se borra lo que se refuta),
  3. el clasificador de ROL de `3043-R1` (`financial` 43) aplicado a este plano.

Regla `3046-R6` (de `3043-R6` de `financial`): TODO gate ejecutable vive detras de
`if __name__ == "__main__"`. Este modulo se puede importar sin ejecutar nada.

uso:  python3 -I continence.py --autotest
"""
import re
import sys
import hashlib
import unicodedata

# --- 1. normalizador -------------------------------------------------------

# titulo: `c42` no contempla un fichero .md  =>  "# MIT License" NO casa y sobran 14 B.
TITLE_C42 = r'(?im)^\s*(the\s+)?mit\s+license(\s*\(mit\))?\s*$'
TITLE_C46 = r'(?im)^\s*#{0,6}\s*(the\s+)?mit\s+license(\s*\(mit\))?\s*$'   # REPARACION c46
COPY_C42 = r'(?im)^\s*copyright\s*(\(c\)|\u00a9)?\s*\d{4}.*$'   # ancla a NOTA real (con anio)
COPY_C45 = r'(?im)^\s*copyright\b.*$'                           # lectura literal de c45

MODES = {
    'c42': (TITLE_C42, COPY_C42),   # receta publicada en patterns.md P132
    'c45': (TITLE_C42, COPY_C45),   # "sin la linea Copyright" -- conservado para refutarlo
    'c46': (TITLE_C46, COPY_C42),   # c42 + titulo markdown
}


def cut(text, mode='c46'):
    """Devuelve (bytes, md5_12) del cuerpo normalizado. El byte es la constante
    transportable entre industrias; el HASH NO lo es (ver gate g6)."""
    title, copy = MODES[mode]
    t = unicodedata.normalize('NFKC', text)
    for a, b in (('\u2018', "'"), ('\u2019', "'"), ('\u201c', '"'), ('\u201d', '"')):
        t = t.replace(a, b)
    t = re.sub(title, '', t)
    t = re.sub(copy, '', t)
    body = ' '.join(t.split()).encode('utf-8')
    return len(body), hashlib.md5(body).hexdigest()[:12]


# --- 2. el suelo de estrellas como BORRADOR, no como filtro ----------------

def erased_by_floor(repos, star_floor=2, months=12, age_months=None):
    """Devuelve los repos que un suelo de ★ / ventana de frescura ELIMINA.
    `c46` lo publica porque su `46-P3` excluyo, con ★>=2 y push<=12m, la UNICA
    implementacion permisiva y testeada de los instrumentos de la ICS que existe."""
    out = []
    for r in repos:
        if r['stars'] < star_floor or (age_months or r.get('age_months', 0)) > months:
            out.append(r['name'])
    return out


# --- 3. clasificador de ROL (3043-R1 de financial, importado por CITA) -----

ROLES = ('obligado', 'fiscalizador', 'consumidor', 'anunciante', 'absorbedor',
         'distribuidor', 'investigador', 'normalizador', 'sujeto-no-clinico')


def role_mass(rows):
    """rows: [(rol, estrellas)] -> {rol: estrellas}. Sin inferencias: el rol se
    asigna a mano a partir de lo que el repo DICE, nunca de lo que parece."""
    m = {}
    for rol, stars in rows:
        if rol not in ROLES:
            raise ValueError(f'rol no censado: {rol}')
        m[rol] = m.get(rol, 0) + stars
    return m


# --- fixtures --------------------------------------------------------------

_BODY = (
    'Permission is hereby granted, free of charge, to any person obtaining a copy\n'
    'of this software and associated documentation files (the "Software"), to deal\n'
    'in the Software without restriction, including without limitation the rights\n'
    'to use, copy, modify, merge, publish, distribute, sublicense, and/or sell\n'
    'copies of the Software, and to permit persons to whom the Software is\n'
    'furnished to do so, subject to the following conditions:\n\n'
    'The above copyright notice and this permission notice shall be included in all\n'
    'copies or substantial portions of the Software.\n\n'
    'THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR\n'
    'IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,\n'
    'FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE\n'
    'AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER\n'
    'LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,\n'
    'OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE\n'
    'SOFTWARE.\n'
)
MIT_PLAIN = 'MIT License\n\nCopyright (c) 2026 Alguien\n\n' + _BODY
MIT_MD = '# MIT License\n\nCopyright (c) 2025 urogynScorer authors\n\n' + _BODY

# constantes MEDIDAS, cada una con su KB de origen. 3046-R1: no se importan.
K_HEALTHCARE = (1020, 'b854c0b41057')   # medido en c40/c42 y RE-medido en c46 (7 de 7)
K_FINANCIAL = (1020, 'fe2a9817987f')    # citado de financial 43, NO re-medido aqui
K_C45_CLAIM = (1032, '7c9b48b52dec')    # la "reparacion" de c45, REFUTADA en c46


def _gate(ok, name, detail=''):
    print(f"  [{'OK ' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ''))
    return 0 if ok else 1


def _autotest():
    fails = 0
    print('== c46 / plano de la INCONTINENCIA — gates ==')

    # g1: la constante de ESTA KB se reproduce sobre el fixture de texto plano
    fails += _gate(cut(MIT_PLAIN, 'c46') == K_HEALTHCARE, 'g1 constante healthcare',
                   f"{cut(MIT_PLAIN,'c46')}")

    # g2: el .md tambien, DESPUES de la reparacion de c46
    fails += _gate(cut(MIT_MD, 'c46') == K_HEALTHCARE, 'g2 markdown == plano',
                   f"{cut(MIT_MD,'c46')}")

    # g3: REGRESION — sin la reparacion el .md NO casa. Un arreglo no es un arreglo
    #     hasta que un gate ha FALLADO sin el (deuda 5 de financial).
    fails += _gate(cut(MIT_MD, 'c42') != K_HEALTHCARE, 'g3 regresion: c42 falla en .md',
                   f"c42={cut(MIT_MD,'c42')} vs c46={cut(MIT_MD,'c46')}")
    fails += _gate(cut(MIT_MD, 'c42')[0] - cut(MIT_MD, 'c46')[0] == 14,
                   'g3b el defecto son 14 B = len("# MIT License")',
                   f"delta={cut(MIT_MD,'c42')[0]-cut(MIT_MD,'c46')[0]}")

    # g4: REFUTACION de la "reparacion" de c45: sobre el corpus donde se derivo,
    #     el modo c45 es INDISTINGUIBLE del c42. Un arreglo que no se distingue
    #     de lo que arregla no es un arreglo.
    fails += _gate(cut(MIT_PLAIN, 'c45') == cut(MIT_PLAIN, 'c42'),
                   'g4 el modo c45 es NO-OP sobre MIT canonico',
                   f"{cut(MIT_PLAIN,'c45')}")
    fails += _gate(cut(MIT_PLAIN, 'c46') != K_C45_CLAIM,
                   'g4b 1032/7c9b48b52dec NO se reproduce', f"{cut(MIT_PLAIN,'c46')}")

    # g5: control negativo — un texto que no es MIT no puede dar la constante
    fails += _gate(cut('texto cualquiera\n', 'c46') != K_HEALTHCARE, 'g5 control negativo')

    # g6: 3046-R1 — el BYTE viaja entre industrias, el HASH NO.
    fails += _gate(K_HEALTHCARE[0] == K_FINANCIAL[0] and K_HEALTHCARE[1] != K_FINANCIAL[1],
                   'g6 byte transportable, hash no', f"{K_HEALTHCARE} vs {K_FINANCIAL}")
    fails += _gate(K_HEALTHCARE != K_FINANCIAL,
                   'g6b las dos constantes NO comparan iguales (3046-R1)')

    # g7: el suelo de ★ borra la unica implementacion conforme del plano
    plano = [
        {'name': 'mufflyt/urogynScorer', 'stars': 0, 'age_months': 20},   # MIT + 11 tests
        {'name': 'rubyforgood/human-essentials', 'stars': 602, 'age_months': 0},
    ]
    borrados = erased_by_floor(plano, star_floor=2, months=12)
    fails += _gate('mufflyt/urogynScorer' in borrados,
                   'g7 el suelo >=2★/<=12m BORRA la unica implementacion ICS', str(borrados))

    # g8: el rol manda sobre la licencia — la masa NO la tiene el consumidor
    # masa MEDIDA en c46 sobre 35 filas on-plane (7 de ellas CONTENEDORES, marcadas
    # en agents/top.md). Agregada por rol para que el gate no dependa del orden.
    masa = role_mass([('distribuidor', 612), ('consumidor', 98), ('normalizador', 62),
                      ('absorbedor', 14), ('investigador', 14), ('fiscalizador', 1),
                      ('sujeto-no-clinico', 31)])
    top = max(masa, key=masa.get)
    fails += _gate(top == 'distribuidor', 'g8 la masa es del DISTRIBUIDOR, no del consumidor',
                   f"{masa}")
    fails += _gate(masa['absorbedor'] > 0,
                   'g8b el ABSORBEDOR publica (46-P5 refutada)', f"{masa['absorbedor']}★")

    # g9: rol no censado => error, nunca invencion silenciosa
    try:
        role_mass([('pagador', 1)])
        fails += _gate(False, 'g9 rol no censado debe fallar')
    except ValueError:
        fails += _gate(True, 'g9 rol no censado falla ruidosamente')

    print(f"== 13 aserciones, {fails} fallo(s) ==")
    return fails


if __name__ == '__main__':
    if '--autotest' in sys.argv:
        sys.exit(1 if _autotest() else 0)
    print(__doc__)
