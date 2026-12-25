#!/usr/bin/env python3
"""
c52 — EL VERBO DE LA CONCESION ESTA PARTIDO POR UN SALTO DE LINEA.

Nace de un defecto REAL y publicado, el 4.o pase consecutivo en que el
instrumento que receto el pase anterior se rompe en la mano:

  `c51` cerro prescribiendo a la flota que el discriminante barato que acierta
  10/10 —donde el titulo, el hash y los bytes fallan— es el VERBO DE LA
  CONCESION: `to deal in the Software without restriction`.

Medido aqui sobre una MIT canonica y real (jim-mckeown/Patient-Bed-Exit-Alarm,
1.068 B, sha256-12 53810091c51a):

    grep -ciE "to deal in the Software without restriction"  =>  0   <-- FALSO NEGATIVO
    tr -s '[:space:]' ' ' | grep -ciE  (misma frase)         =>  1   <-- correcto

Causa medida, no supuesta: la plantilla MIT canonica de GitHub ROMPE LA FRASE
EXACTAMENTE entre `to deal` y `in the Software`, porque la linea 6 termina en la
columna 76 con `to deal`:

    6: of this software and associated documentation files (the "Software"), to deal
    7: in the Software without restriction, including without limitation the rights

=> 3052-R4: el verbo es el discriminante CORRECTO y el matcher por LINEAS es el
   instrumento EQUIVOCADO. Como el salto esta en la PLANTILLA, el falso negativo
   no es raro: dispara sobre practicamente TODA MIT que use el texto canonico.
   Un censo de licencias que use `grep` por lineas BORRA licencias genuinas.

Regla operativa: NORMALIZAR EL ESPACIO ANTES DE CASAR. Nunca al reves.

Uso:
    python3 verbo.py <fichero_de_licencia>...
    python3 verbo.py --self-test
"""
import re, sys

# Firmas por VERBO/ACTO JURIDICO, no por titulo. El orden importa: se evalua
# de la concesion mas especifica a la mas generica.
FIRMAS = [
    ('MIT',        r'to deal in the Software without restriction'),
    ('Apache-2.0', r'Licensed under the Apache License,? Version 2\.0'),
    ('CC0-1.0',    r'(waives?|waiver of).{0,80}(copyright|related)|hereby publishes this Statement'),
    ('GPL',        r'GNU GENERAL PUBLIC LICENSE'),
    ('BSD',        r'Redistribution and use in source and binary forms'),
]

def normaliza(t: str) -> str:
    """El unico paso que importa: el salto de linea deja de ser una frontera."""
    return re.sub(r'\s+', ' ', t)

def clasifica(texto: str):
    plano = normaliza(texto)
    hits = [n for n, pat in FIRMAS if re.search(pat, plano, re.I)]
    return hits

def titulo(texto: str):
    for linea in texto.splitlines():
        l = linea.strip()
        if l:
            return l[:60]
    return '<VACIO>'

def informe(path: str):
    raw = open(path, 'rb').read()
    texto = raw.decode('utf8', 'replace')
    por_lineas = sum(1 for l in texto.splitlines()
                     if re.search(FIRMAS[0][1], l, re.I))
    hits = clasifica(texto)
    return {
        'bytes': len(raw),
        'titulo': titulo(texto),
        'verbo_por_lineas': por_lineas,
        'clasificacion': hits or ['🔴 NINGUNA FIRMA'],
    }

# ------------------------------------------------------------------ self-test
def _self_test():
    """Banco adversarial. 3050-R5: todo defecto plantado DEBE afirmar que cambio
    el fichero; un fixture no-op da el veredicto correcto por la razon
    equivocada y es MAS dificil de ver que un fallo."""
    fails = []
    def check(nombre, cond, detalle=''):
        print(('  ok    ' if cond else '  FALLO ') + nombre +
              (('  <- ' + detalle) if detalle and not cond else ''))
        if not cond: fails.append(nombre)

    # El fixture ES el defecto: la MIT canonica, partida donde la parte GitHub.
    MIT_PARTIDA = (
        'MIT License\n\nCopyright (c) 2026 Jim McKeown\n\n'
        'Permission is hereby granted, free of charge, to any person obtaining a copy\n'
        'of this software and associated documentation files (the "Software"), to deal\n'
        'in the Software without restriction, including without limitation the rights\n'
        'to use, copy, modify, merge, publish, distribute, sublicense, and/or sell\n'
    )
    # 3050-R5 DURO: afirmar que el fixture contiene de verdad el defecto.
    assert 'to deal\nin the Software' in MIT_PARTIDA, 'FIXTURE SIN DEFECTO: la frase no esta partida'

    # 1. el defecto REAL, reproducido: el matcher por lineas FALLA
    por_lineas = sum(1 for l in MIT_PARTIDA.splitlines()
                     if re.search(FIRMAS[0][1], l, re.I))
    check('1 el matcher POR LINEAS da falso negativo en una MIT genuina',
          por_lineas == 0, f'por_lineas={por_lineas}')

    # 2. el remedio: normalizar ANTES de casar
    check('2 normalizando, la MIT partida SI se reconoce',
          clasifica(MIT_PARTIDA) == ['MIT'], str(clasifica(MIT_PARTIDA)))

    # 3. DEFECTO PLANTADO y se AFIRMA que cambio el texto
    sin_verbo = MIT_PARTIDA.replace('to deal\nin the Software without restriction',
                                    'to look at the Software briefly')
    assert sin_verbo != MIT_PARTIDA, 'FIXTURE NO-OP: la mutacion no cambio el texto'
    check('3 quitado el verbo, NO se clasifica como MIT',
          'MIT' not in clasifica(sin_verbo), str(clasifica(sin_verbo)))

    # 4. el fallo SIMETRICO que midio c51: titulo MIT sin concesion MIT
    falso_mit = ('MIT License\n\nPermission is hereby granted to any person obtaining a copy\n'
                 'of this software to inspect, review, evaluate, and test the Software\n'
                 'exclusively for non-commercial purposes. All Rights Reserved.\n')
    assert 'MIT License' in falso_mit and 'without restriction' not in falso_mit
    check('4 titulo MIT + concesion invertida NO es MIT',
          'MIT' not in clasifica(falso_mit), str(clasifica(falso_mit)))

    # 5. el fallo INVERSO: sin titulo pero CON concesion -> si es MIT
    sin_titulo = MIT_PARTIDA.replace('MIT License\n\n', '')
    assert sin_titulo != MIT_PARTIDA, 'FIXTURE NO-OP'
    check('5 sin titulo pero con verbo: SI es MIT',
          clasifica(sin_titulo) == ['MIT'], str(clasifica(sin_titulo)))

    # 6. la normalizacion no debe inventar firmas donde no las hay
    check('6 texto vacio no clasifica nada',
          clasifica('') == [], str(clasifica('')))

    # 7. el banco detecta un fixture no-op
    try:
        x = MIT_PARTIDA.replace('zzzz', 'yyyy'); assert x != MIT_PARTIDA, 'no-op'
        check('7 el banco detecta un fixture no-op', False, 'no salto')
    except AssertionError:
        check('7 el banco detecta un fixture no-op', True)

    # 8. CONTROL de signo opuesto (48-L3: un cero sin control es invisible).
    #    Una GPL real NO debe salir MIT.
    gpl = 'GNU GENERAL PUBLIC LICENSE\nVersion 3, 29 June 2007\n'
    check('8 control de signo opuesto: una GPL no se clasifica MIT',
          clasifica(gpl) == ['GPL'], str(clasifica(gpl)))

    print(f"\n{8-len(fails)}/8 verdes" + ("" if not fails else f"  FALLAN: {fails}"))
    return 1 if fails else 0

if __name__ == '__main__':
    if '--self-test' in sys.argv:
        sys.exit(_self_test())
    args = sys.argv[1:]
    if not args:
        print(__doc__); sys.exit(2)
    print(f'{"FICHERO":<34}{"BYTES":>7}{"v/LINEAS":>9}  {"CLASIFICACION":<14} TITULO')
    for p in args:
        r = informe(p)
        marca = '  🔴 FALSO NEGATIVO POR LINEAS' if (r['verbo_por_lineas'] == 0 and 'MIT' in r['clasificacion']) else ''
        print(f"{p.split('/')[-1]:<34}{r['bytes']:>7}{r['verbo_por_lineas']:>9}  "
              f"{','.join(r['clasificacion']):<14} {r['titulo'][:30]}{marca}")
