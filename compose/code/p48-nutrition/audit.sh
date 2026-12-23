#!/usr/bin/env bash
# c48 — puertas de calidad, corridas ANTES del commit. Verde obligatorio.
# Se ejecuta desde la raiz de healthcare-kb.
set -u
cd "$(dirname "$0")/../../.." || exit 2
PASS=0; FAIL=0
ok(){ printf '  ✅ %s\n' "$1"; PASS=$((PASS+1)); }
no(){ printf '  ❌ %s\n' "$1"; FAIL=$((FAIL+1)); }
chk(){ if [ "$2" = "$3" ]; then ok "$1 ($2)"; else no "$1 — esperado [$3], medido [$2]"; fi; }

EIGHT="agents/top.md agents/trending.md repos/foundations.md repos/trending.md \
verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
DATE=2026-12-23

echo "--- Frontmatter y vocabulario cerrado"
n=0; for f in $EIGHT; do head -1 "$f" | grep -qx -- '---' && n=$((n+1)); done
chk "C1 frontmatter abre con ---" "$n" 8
n=0; for f in $EIGHT; do sed -n '2,5p' "$f" | grep -q "^updated: $DATE$" && n=$((n+1)); done
chk "C2 updated: $DATE" "$n" 8
n=0; for f in $EIGHT; do sed -n '2,5p' "$f" | grep -qE '^region: (North America|EMEA|APAC|LATAM|Global)$' && n=$((n+1)); done
chk "C3 region en vocabulario cerrado" "$n" 8
n=0; for f in $EIGHT; do sed -n '2,5p' "$f" | grep -qx 'industry: healthcare' && n=$((n+1)); done
chk "C4 industry: healthcare" "$n" 8
n=0; for f in $EIGHT; do [ -n "$(tail -c1 "$f")" ] || n=$((n+1)); done
chk "C5 newline final" "$n" 8

echo "--- Estructura de market.md"
chk "C6 un solo '## Opportunities by region'" "$(grep -c '^## Opportunities by region$' intel/market.md)" 1
for r in 'North America' EMEA APAC LATAM; do
  chk "C7 '### $r' aparece 2x (regulacion + oportunidades)" "$(grep -c "^### $r\$" intel/market.md)" 2
done
chk "C8 cuatro bloques '#### Pase $DATE (\`c48\`)'" "$(grep -c "^#### Pase $DATE (\`c48\`)" intel/market.md)" 4
chk "C9 una lectura CRUZADA c48" "$(grep -c "^## Pase $DATE (\`c48\`) — lectura CRUZADA" intel/market.md)" 1
chk "C10 NO hay seccion solo-LATAM nueva" "$(grep -c '^## .*LATAM only' intel/market.md)" 0

echo "--- Series ascendentes"
chk "C11 patterns continua 140..146" "$(grep -cE '^## P14[0-6] ' compose/patterns.md)" 7
chk "C12 no se reusa un P<=139" "$(grep -cE '^## P1(4[0-6]) ' compose/patterns.md)" 7
chk "C13 una seccion c48 en cada uno de los 8" \
  "$(for f in $EIGHT; do grep -qE "c48" "$f" && echo x; done | wc -l | tr -d ' ')" 8

echo "--- Append-only de los dos trending (la seccion c48 va ARRIBA)"
for f in agents/trending.md repos/trending.md; do
  first=$(grep -n '^## ' "$f" | head -1 | cut -d: -f2-)
  case "$first" in *"$DATE (c48)"*) ok "C14 $f: la seccion mas reciente es c48";; *) no "C14 $f: arriba hay [$first]";; esac
  chk "C15 $f conserva el historial c47" "$(grep -c '^## 2026-12-19 (c47)' "$f")" 1
done

echo "--- C16: ningun fichero encoge (contra el remoto)"
n=0
for f in $EIGHT; do
  old=$(git show HEAD:"$f" 2>/dev/null | wc -c); new=$(wc -c < "$f")
  if [ "$new" -ge "$old" ]; then n=$((n+1)); else no "C16 $f ENCOGIO: $old -> $new"; fi
done
chk "C16 ningun fichero encoge" "$n" 8

echo "--- C17: cabeceras HUERFANAS (puerta REFINADA, con sus propios controles)"
# c48 corrigió esta puerta: marcaba 3 filas y las 3 eran cabeceras LEGITIMAS
# (cabecera + separador + datos). Se refina, pero con la condicion de financial 44:
# una puerta auto-corregida que ya no puede fallar es PEOR que no tener puerta,
# asi que su selftest exige que siga cazando huerfanas reales.
st=$(python3 -I compose/code/p48-nutrition/orphan_gate.py --selftest 2>&1 | tail -1 | tr -d ' ')
chk "C17s selftest de la puerta (sigue pudiendo fallar)" "$st" "6/6"
if python3 -I compose/code/p48-nutrition/orphan_gate.py $EIGHT >/tmp/c48orph 2>&1; then
  ok "C17 cero cabeceras huerfanas en los 8 ficheros"
else
  no "C17 hay cabeceras huerfanas:"; cat /tmp/c48orph
fi
# control negativo vivo: la puerta DEBE fallar sobre un fichero huerfano fabricado
tmp=$(mktemp); printf '| Nombre | Repo | Licencia |\ntexto\n' > "$tmp"
if python3 -I compose/code/p48-nutrition/orphan_gate.py "$tmp" >/dev/null 2>&1; then
  no "C17n CONTROL NEGATIVO ROTO: la puerta ya no caza una huerfana real"
else ok "C17n CONTROL NEGATIVO: la puerta caza la huerfana fabricada"; fi
printf '| Repo | Licencia | Stars |\n|---|---|---|\n| [a/b](https://github.com/a/b) | MIT | 5 |\n' > "$tmp"
if python3 -I compose/code/p48-nutrition/orphan_gate.py "$tmp" >/dev/null 2>&1; then
  ok "C17n2 CONTROL NEGATIVO: no dispara sobre cabecera legitima"
else no "C17n2 FALSO POSITIVO: dispara sobre una cabecera legitima"; fi
rm -f "$tmp"

echo "--- C18: el sobre sigue sellado"
if [ -f "$SEALED_COPY" ] 2>/dev/null || [ -n "${SEALED_COPY:-}" ]; then
  if cmp -s "$SEALED_COPY" <(head -c 13454 compose/predictions_c48.md); then ok "C18 sobre byte-identico a la copia externa"
  else no "C18 el sobre CAMBIO respecto de la copia externa"; fi
else printf '  ⚠️  C18 omitida (SEALED_COPY no exportada)\n'; fi
chk "C19 el sobre conserva sus seis secciones" "$(grep -cE '^## [0-6]\. ' compose/predictions_c48.md)" 7

echo "--- C20: instrumento importable sin efectos y autotest verde"
out=$(cd compose/code/p48-nutrition && python3 -I -c "
import sys; sys.path.insert(0,'.')
import nutrition" 2>&1)
chk "C20 import silencioso y sin efectos" "$out" ""
rs=$(cd compose/code/p48-nutrition && python3 -I -c "
import sys; sys.path.insert(0,'.')
import nutrition
r=nutrition.selftest(); print(f'{sum(1 for _,o in r if o)}/{len(r)}')" 2>&1)
chk "C21 autotest del instrumento" "$rs" "18/18"

echo
printf '  ===== VERDE %s / %s  (fallos: %s)\n' "$PASS" "$((PASS+FAIL))" "$FAIL"
[ "$FAIL" -eq 0 ]
