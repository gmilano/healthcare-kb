#!/usr/bin/env python3
"""
c47 — instrumento del plano de la ADHERENCIA A LA MEDICACION  (healthcare-kb)

Publica CUATRO cosas y dos son nuevas:
  1. HEREDA `cut()` de `c46` por importlib (NUNCA se copia: disciplina de la flota),
     y lo re-deriva sobre ESTE corpus en vez de importar la constante (3046-R5/3043-R3).
  2. `license_state()`: el catalogo de estados de licencia de esta KB, con el QUINTO
     estado descubierto por este pase (MANIFIESTO-SIN-GRANT) y el SEXTO (GRANT-AUMENTADO
     por un descargo clinico), que es el primero ESPECIFICO DE SANIDAD.
  3. `exists()`: la puerta de existencia REPARADA. `c45`/`c46` prescribieron
     `curl -sI` sobre `raw`; este pase mide que eso prueba un FICHERO, no un REPO,
     y produjo 4 falsos negativos de 54 (7,4 %). El gate `g7` lo demuestra.
  4. `role_median()`: la mediana POR ROL, que es la reparacion de `47-P2`
     (sello refutado: predije mediana 0 y salio 2; por rol va de 0 a 95).

Regla `3047-R6` (de `3046-R7`): TODO gate ejecutable vive detras de
`if __name__ == "__main__"`. Este modulo se puede importar sin ejecutar nada.

uso:  python3 -I adherence.py --autotest
"""
import os
import sys
import statistics
import importlib.util

# --- 1. el normalizador NO se copia: se hereda -----------------------------

_P46 = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    '..', 'p46-continence', 'continence.py')


def inherit_cut(path=_P46):
    """Carga `cut` de `c46` por ruta. Si el fichero no esta, NO se improvisa una
    copia: se levanta. Una constante re-derivada con una receta REIMPLEMENTADA no
    es una reproduccion (leccion de `c46` sobre su propia 'reparacion')."""
    spec = importlib.util.spec_from_file_location('continence_p46', os.path.normpath(path))
    if spec is None or not os.path.exists(os.path.normpath(path)):
        raise FileNotFoundError(f'instrumento de c46 ausente: {path}')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.cut, mod


# --- 2. estados de licencia: el catalogo de esta KB ------------------------
#   c42-c44 : GRANT / AUSENCIA / NO-COMERCIAL-oculto-tras-NOASSERTION
#   c46     : STUB-CRAN (benigno) y PUNTERO
#   c47     : MANIFIESTO-SIN-GRANT  y  GRANT-AUMENTADO            <-- NUEVOS

LICENSE_STATES = (
    'grant',                 # fichero de licencia canonico, cae en la constante
    'ausencia',              # 0 ficheros y 0 manifiestos: NO adoptable
    'no-comercial-oculto',   # NOASSERTION que esconde una clausula NC (c43/c44/c45)
    'stub-cran',             # LICENSE de ~42-51 B + DESCRIPTION 'MIT + file LICENSE'
    'puntero',               # el fichero apunta a una URL en vez de otorgar
    'manifiesto-sin-grant',  # c47: package.json/DESCRIPTION declara, el arbol no otorga
    'grant-aumentado',       # c47: grant intacto + texto extra (descargo clinico)
)


def license_state(*, tree_files, manifest_license=None, body_bytes=None,
                  constant_bytes=None, pointer=False, stub=False):
    """Clasifica SIN adivinar el nombre del fichero: `tree_files` se ENUMERA con
    `git ls-tree` y se filtra por profundidad de ruta DESPUES (trampa de `c46`:
    `license.go`, `license.rs`).  Devuelve un estado de LICENSE_STATES."""
    # Filtrar por PROFUNDIDAD DE RUTA *y* por extension de codigo fuente ANTES de
    # decidir nada (trampa de `c46`: `internal/dto/license.go`, `src/license.rs`).
    # `g9` fallo contra la primera version de esta funcion: un fichero hondo
    # llamado `license.go` se clasificaba como `grant`. Un arreglo no es un
    # arreglo hasta que un gate ha fallado sin el (deuda 5 de `financial` 43).
    CODE_EXT = ('.go', '.rs', '.py', '.js', '.ts', '.java', '.c', '.h', '.cpp',
                '.rb', '.php', '.cs', '.kt', '.swift', '.tsx', '.jsx')
    shallow = [f for f in tree_files
               if f.count('/') == 0 and not f.lower().endswith(CODE_EXT)]
    if not shallow:
        return 'manifiesto-sin-grant' if manifest_license else 'ausencia'
    if stub:
        return 'stub-cran'
    if pointer:
        return 'puntero'
    if body_bytes is not None and constant_bytes is not None:
        if body_bytes == constant_bytes:
            return 'grant'
        if body_bytes > constant_bytes:
            return 'grant-aumentado'
    return 'grant'


def adoptable(state, spdx):
    """Lo que Globant puede construir encima. `manifiesto-sin-grant` se marca
    NO adoptable aunque el manifiesto diga MIT: una declaracion en un fichero de
    build no es una concesion de derechos, y la API informa NONE."""
    if state in ('ausencia', 'manifiesto-sin-grant', 'no-comercial-oculto', 'puntero'):
        return False
    return spdx in ('MIT', 'Apache-2.0', 'BSD-3-Clause', 'BSD-2-Clause', 'CC0-1.0', 'ISC')


# --- 3. la puerta de existencia, REPARADA ----------------------------------

def existence_channel(kind):
    """`raw/HEAD/<path>` prueba un FICHERO. `ls-remote --symref --exit-code`
    prueba un REPO. Confundirlos produjo 4 falsos negativos de 54 en este pase."""
    return {'raw-readme': 'fichero', 'ls-remote': 'repo', 'github-head': 'nada-403'}[kind]


def repo_alive(raw_code, ls_remote_rc):
    """Compuesta: viva si CUALQUIERA de los dos canales dice que si."""
    return raw_code == 200 or ls_remote_rc == 0


# --- 4. la mediana POR ROL (reparacion de 47-P2) ---------------------------

def role_median(rows):
    """rows: [(rol, estrellas)] -> {rol: (n, mediana, suma)}.
    `47-P2` sello 'la mediana del plano es 0' y salio 2. El fallo no fue el
    numero: fue suponer que UN plano tiene UNA mediana."""
    by = {}
    for rol, st in rows:
        by.setdefault(rol, []).append(st)
    return {r: (len(v), statistics.median(sorted(v)), sum(v)) for r, v in by.items()}


def spread(rows):
    """La cifra que `47-P2` deberia haber sellado: el RANGO de medianas por rol."""
    m = [v[1] for v in role_median(rows).values()]
    return min(m), max(m)


# --- fixtures medidos en este pase (no inventados) -------------------------

MIT_RAW_C47 = {  # bytes BRUTOS medidos por `curl -fsS` sobre raw, 2026-12-19
    'langcare/langcare-mcp-fhir': 1065, 'saad2134/dosezy': 1108,
    'KayvanMazaheri/pillo-reminder': 1072, 'oika/jahis-okusuri-unifier': 1061,
    'mhocquel/swift-medikationsplan': 1076, 'Utzel-Butzel/bmp-reader': 1056,
    'famutimine/pdcscore': 1079, 'AdejareFasiku/medication-image-recognition': 1070,
    'M-Luan-B-S/Smart_Pill_Box': 1067, 'wiqilee/ARIA': 1065,
    'jiantous/anfu-pill-reminder': 1792,
}
CONST_C46 = 1020          # re-derivada aqui, NO importada: 10 de 11 (90,9 %)
CONST_C46_HASH = 'b854c0b41057'
CONST_FINANCIAL_43 = 1020  # misma cifra, OTRO hash: el gate g6 lo vigila
HASH_FINANCIAL_43 = 'fe2a9817987f'
HASH_LEGAL_43 = '21a2121221d2'

ROLE_ROWS_C47 = [
    ('fiscalizador', 95), ('obligado', 80), ('obligado', 9), ('obligado', 7),
    ('consumidor', 47), ('consumidor', 34), ('consumidor', 19), ('consumidor', 17),
    ('analista', 33), ('analista', 26), ('analista', 7), ('analista', 0),
    ('analista', 0), ('analista', 0), ('analista', 0), ('analista', 0),
    ('normalizador', 20), ('normalizador', 3), ('normalizador', 2), ('normalizador', 1),
    ('normalizador', 0), ('normalizador', 0), ('normalizador', 0),
    ('implementador-de-norma', 3), ('implementador-de-norma', 2),
    ('implementador-de-norma', 2), ('implementador-de-norma', 0),
    ('analista-imagen', 5), ('analista-imagen', 1), ('analista-imagen', 0),
    ('analista-imagen', 0),
    ('absorbedor', 2), ('absorbedor', 1), ('absorbedor', 0),
]


def _autotest():
    f = 0

    def gate(name, cond, detail=''):
        nonlocal f
        if not cond:
            f += 1
            print(f'  FALLA {name}: {detail}')
        else:
            print(f'  ok    {name}')

    print('c47 autotest')

    # g1: la herencia es REAL, no una copia
    try:
        cut, m46 = inherit_cut()
        gate('g1 herencia por importlib', cut.__module__ == 'continence_p46',
             f'modulo={cut.__module__}')
        gate('g1b modos de c46 presentes', set(m46.MODES) >= {'c42', 'c45', 'c46'})
    except FileNotFoundError as e:
        gate('g1 herencia por importlib', False, str(e))
        cut = None

    # g2: la constante se RE-DERIVA, y se exige >=80 % (47-P6)
    if cut:
        mit = """MIT License\n\nCopyright (c) 2026 Nadie\n\nPermission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:\n\nThe above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.\n\nTHE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.\n"""
        b, h = cut(mit, 'c46')
        gate('g2 constante re-derivada', (b, h) == (CONST_C46, CONST_C46_HASH),
             f'{b} B / {h}')

        # g3: control NEGATIVO -- un grant MUTILADO no debe caer en la constante
        mutilado = mit.replace('AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER\n', '')
        bm, _ = cut(mutilado, 'c46')
        gate('g3 control negativo (grant mutilado)', bm != CONST_C46, f'{bm} B')

        # g4: un grant AUMENTADO sale POR ENCIMA, no por debajo (hallazgo c47)
        aumentado = mit + '\nDISCLAIMER\n\nThis software is NOT a medical device.\n'
        ba, _ = cut(aumentado, 'c46')
        gate('g4 grant aumentado > constante', ba > CONST_C46, f'{ba} B')
        gate('g4b el aumento se LOCALIZA', ba - CONST_C46 == len(' DISCLAIMER This software is NOT a medical device.'),
             f'delta={ba - CONST_C46}')

    # g5: REGRESION -- la constante de c46 NO es la de c45 (retirada 1032)
    gate('g5 c45 retirada', CONST_C46 != 1032)

    # g6: REGRESION (3047-R1 / 3043-R3) -- mismo BYTE, distinto HASH entre industrias.
    #     El byte NO distingue healthcare de financial; el hash SI. Prohibido
    #     comparar industrias por el byte solo.
    gate('g6 byte NO identifica industria', CONST_C46 == CONST_FINANCIAL_43)
    gate('g6b hash SI identifica industria',
         len({CONST_C46_HASH, HASH_FINANCIAL_43, HASH_LEGAL_43}) == 3)

    # g7: REGRESION del hallazgo de este pase -- raw/README no prueba el repo
    gate('g7 raw prueba fichero', existence_channel('raw-readme') == 'fichero')
    gate('g7b ls-remote prueba repo', existence_channel('ls-remote') == 'repo')
    gate('g7c vivo con raw 404 + ls-remote 0', repo_alive(404, 0) is True)
    gate('g7d muerto con los dos', repo_alive(404, 2) is False)

    # g8: estados de licencia nuevos
    gate('g8 manifiesto-sin-grant',
         license_state(tree_files=[], manifest_license='MIT') == 'manifiesto-sin-grant')
    gate('g8b ausencia real',
         license_state(tree_files=[], manifest_license=None) == 'ausencia')
    gate('g8c grant-aumentado',
         license_state(tree_files=['LICENSE'], body_bytes=1739,
                       constant_bytes=CONST_C46) == 'grant-aumentado')
    gate('g8d stub-cran', license_state(tree_files=['LICENSE'], stub=True) == 'stub-cran')
    gate('g8e puntero', license_state(tree_files=['LICENSE'], pointer=True) == 'puntero')
    gate('g8f manifiesto-sin-grant NO es adoptable',
         adoptable('manifiesto-sin-grant', 'MIT') is False)
    gate('g8g grant-aumentado SI es adoptable', adoptable('grant-aumentado', 'MIT') is True)

    # g9: la trampa de profundidad de ruta de c46 sigue vigilada
    gate('g9 license.go no cuenta como grant raiz',
         license_state(tree_files=['internal/dto/license.go'], manifest_license=None)
         != 'grant')

    # g10: 47-P2 -- la mediana del plano NO es 0, y por rol va de 0 a 95
    rm = role_median(ROLE_ROWS_C47)
    allst = sorted(s for _, s in ROLE_ROWS_C47)
    gate('g10 mediana global != 0', statistics.median(allst) != 0,
         f'mediana={statistics.median(allst)}')
    gate('g10b analista tiene mediana 0', rm['analista'][1] == 0)
    gate('g10c fiscalizador manda', rm['fiscalizador'][1] == 95)
    lo, hi = spread(ROLE_ROWS_C47)
    gate('g10d el rango de medianas es la cifra util', (lo, hi) == (0, 95), f'{lo}..{hi}')

    # g11: la masa NO sigue al benchmark (hallazgo central de 47-P1)
    masa_imagen = rm['analista-imagen'][2]
    masa_consumidor = rm['consumidor'][2]
    gate('g11 el rol CON benchmark tiene menos masa que el rol SIN benchmark',
         masa_imagen < masa_consumidor, f'{masa_imagen} vs {masa_consumidor}')

    print(f'\n{"FALLAS: %d" % f if f else "0 fallas"}')
    return f > 0


if __name__ == '__main__':
    if '--autotest' in sys.argv:
        sys.exit(1 if _autotest() else 0)
    print(__doc__)
