#!/usr/bin/env python3
"""
c51 — LA FRONTERA DE PALABRA ES UNA PROPIEDAD DEL LOCALE, NO DEL PATRON.

Nace de un defecto REAL y publicado: `c50` recetó `\\b` como remedio a la captura
de `HAC` por el verbo `hacer`. Ejecutado en `c51` sobre el termino central de la
nominacion, `\\bfall\\b` devolvio 51 hits en locale C y 3 en C.UTF-8: 48 de 51
(94,1 %) eran el verbo espanol `fallo`/`fallo`/`FALLO`.

Causa medida: en locale C los bytes >0x7F no son alnum, asi que `\\b` CASA justo
antes de la tilde y la sonda, que es PREFIJO de la palabra espanola, casa dentro.

Regla afinada (3051-R1): el defecto NO es "el acento". Es
  >>> la sonda ASCII es PREFIJO de una palabra que continua con un byte no-ASCII <<<
Clase medida en este repo: fall 17,0x · document 6,6x · confirm 6,3x · public 2,7x
y cost / complet / present con el 100 % de sus hits FALSOS.

Uso:
    python3 frontera.py <fichero>... --terms fall document public
    python3 frontera.py --self-test
"""
import re, sys, unicodedata

SAFE = 'strict'   # cuenta solo en modo UTF-8, aborta si no puede

def count_bytes_locale(text: str, term: str) -> int:
    """Reproduce el comportamiento de grep -E en locale C: \\b sobre BYTES."""
    bt = text.encode('utf8', 'replace')
    bterm = term.encode('utf8', 'replace')
    # en locale C la clase de palabra es [A-Za-z0-9_] sobre BYTES
    pat = rb'(?<![A-Za-z0-9_])' + re.escape(bterm) + rb'(?![A-Za-z0-9_])'
    return len(re.findall(pat, bt, re.IGNORECASE))

def count_unicode(text: str, term: str) -> int:
    """Frontera de palabra CORRECTA: letras unicode cuentan como palabra."""
    W = r'[^\W_]'   # con re.UNICODE, cualquier letra/digito
    pat = r'(?<!' + W + r')(?:(?<!_))' + re.escape(term) + r'(?!' + W + r')(?!_)'
    return len(re.findall(pat, text, re.IGNORECASE | re.UNICODE))

def audit(text, term):
    c = count_bytes_locale(text, term)
    u = count_unicode(text, term)
    ratio = (c / u) if u else (float('inf') if c else 1.0)
    return c, u, ratio

def captors(text, term):
    """Devuelve las palabras REALES que el locale de bytes captura de mas."""
    out = {}
    for m in re.finditer(re.escape(term) + r'\w*[^\W\d_]*', text, re.IGNORECASE | re.UNICODE):
        w = re.match(r'\S+', text[m.start():]).group(0).strip('.,;:()`*"\'')
        if w.lower() != term.lower():
            out[w] = out.get(w, 0) + 1
    return sorted(out.items(), key=lambda kv: -kv[1])[:5]

# ---------------------------------------------------------------- self-test
def _self_test():
    """Banco adversarial. 3050-R5: TODO defecto plantado DEBE afirmar que
    cambio el fichero; un fixture no-op da el veredicto correcto por la
    razon equivocada y es MAS dificil de ver que un fallo."""
    fails = []
    def check(name, cond, detail=''):
        print(('  ok   ' if cond else '  FALLO ') + name + (('  <- ' + detail) if detail and not cond else ''))
        if not cond: fails.append(name)

    base = "El canal fall\u00f3 y la sonda fall no es lo mismo."
    # 3050-R5 DURO: el fixture debe CONTENER el defecto, no parecerse a el.
    # Primera ejecucion de este banco: el fixture decia `fallo` SIN tilde, que es
    # ASCII puro y que el locale C NO captura. El instrumento acerto y el FIXTURE
    # mintio. De ahi esta assercion, que es la leccion hecha codigo.
    assert any(ord(ch) > 127 for ch in base), 'FIXTURE SIN DEFECTO: no hay byte no-ASCII'
    # 1. el defecto REAL, reproducido
    c, u, r = audit(base, 'fall')
    check('1 el locale de bytes sobrecuenta `fall` (captura `fall\u00f3`)', c == 2 and u == 1, f'C={c} U={u}')

    # 2. DEFECTO PLANTADO, y se AFIRMA que cambio el texto (3050-R5)
    mutated = base.replace('fall\u00f3', 'fracas\u00f3')
    assert mutated != base, 'FIXTURE NO-OP: la mutacion no cambio el texto'
    c2, u2, _ = audit(mutated, 'fall')
    check('2 al quitar el captor, los dos locales COINCIDEN', c2 == u2 == 1, f'C={c2} U={u2}')

    # 3. bidireccional: el locale de bytes tambien PIERDE
    bi = "la caida y la caida"
    assert 'caída' not in bi
    bi2 = bi.replace('caida', 'caída', 1)
    assert bi2 != bi, 'FIXTURE NO-OP'
    cb, ub, _ = audit(bi2, 'caída')
    check('3 UTF-8 encuentra el acentuado', ub == 1, f'U={ub}')

    # 4. la sonda que NO es prefijo de nada acentuado no se corrompe
    c4, u4, _ = audit("import importado importa", 'import')
    check('4 sonda sin captor acentuado: ratio 1,0', c4 == u4, f'C={c4} U={u4}')

    # 5. subcadena pura NO debe contar (el fallo de `HAC`/`hacer` de c50)
    c5, u5, _ = audit("hace hacia hacer HAC", 'HAC')
    check('5 `HAC` con frontera no cuenta `hace`/`hacia`', u5 == 1, f'U={u5}')

    # 6. el captor se NOMBRA, no solo se cuenta
    caps = captors(base, 'fall')
    # 3.a manifestacion de la MISMA causa raiz en mi propio banco: comparar una
    # palabra espanola con un literal ASCII falla aunque el instrumento acierte.
    # `'fall\u00f3'.lower()` NO contiene `'fallo'`. Se normaliza antes de comparar.
    deacc = lambda w: ''.join(c for c in unicodedata.normalize('NFD', w)
                             if unicodedata.category(c) != 'Mn').lower()
    check('6 el instrumento NOMBRA al captor', any('fallo' in deacc(w) for w, _ in caps), str(caps))

    # 7. no-op detectado: una mutacion que no muta DEBE reventar
    try:
        x = base.replace('zzzz', 'yyyy'); assert x != base, 'no-op'
        check('7 el banco detecta un fixture no-op', False, 'no salto')
    except AssertionError:
        check('7 el banco detecta un fixture no-op', True)

    # 8. CONTROL: cadena vacia no divide por cero
    try:
        audit('', 'fall'); check('8 cadena vacia no revienta', True)
    except Exception as e:
        check('8 cadena vacia no revienta', False, repr(e))

    print(f"\n{8-len(fails)}/8 verdes" + ("" if not fails else f"  FALLAN: {fails}"))
    return 1 if fails else 0

# ---------------------------------------------------------------- cli
if __name__ == '__main__':
    if '--self-test' in sys.argv:
        sys.exit(_self_test())
    if '--terms' not in sys.argv:
        print(__doc__); sys.exit(2)
    i = sys.argv.index('--terms')
    files, terms = sys.argv[1:i], sys.argv[i+1:]
    text = ''
    for f in files:
        text += open(f, encoding='utf8', errors='replace').read() + '\n'
    print(f'{"SONDA":<14}{"C(bytes)":>9}{"UTF-8":>8}{"RATIO":>8}   CAPTORES')
    for t in terms:
        c, u, r = audit(text, t)
        rs = 'inf' if r == float('inf') else f'{r:.1f}'
        cap = ', '.join(f'{w}({n})' for w, n in captors(text, t)) or '—'
        flag = '  <-- CORRUPTA' if (r == float('inf') or r >= 2) else ''
        print(f'{t:<14}{c:>9}{u:>8}{rs:>8}   {cap[:60]}{flag}')
