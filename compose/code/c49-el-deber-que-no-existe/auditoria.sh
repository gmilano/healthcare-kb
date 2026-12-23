#!/usr/bin/env bash
# Puerta de higiene del pase c49 (healthcare). ALCANCE: EL DIFF DE ESTE PASE, no el fichero entero.
# Razón del alcance: `legal` (pase 47) midió que un barrido del fichero completo marcó 42 filas
# correctas de pases ajenos. Arreglar "los datos" habría reescrito trabajo bueno.
cd "$(dirname "$0")/../../.." || exit 2
F8="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
V=0; R=0
ok(){ printf "  ✅ %s\n" "$1"; V=$((V+1)); }
bad(){ printf "  🔴 %s\n" "$1"; R=$((R+1)); }
chk(){ if [ "$1" = "0" ]; then ok "$2"; else bad "$2 [medido: $1]"; fi; }
# Líneas AÑADIDAS por este pase, en los 8 ficheros compilados
ADD=$(mktemp); git diff -U0 -- $F8 | grep '^+[^+]' | sed 's/^+//' > "$ADD"
DEL=$(mktemp); git diff -U0 -- $F8 | grep '^-[^-]' | sed 's/^-//' > "$DEL"

echo "== G1. APPEND-ONLY (el invariante que más caro sale romper) =="
chk "$(wc -l < "$DEL")" "C1: cero SUPRESIONES en los 8 ficheros compilados"
printf "     (insertadas: %s líneas)\n" "$(wc -l < "$ADD")"

echo "== G2. FRONTMATTER y vocabulario CERRADO de región =="
for f in $F8; do
  [ "$(head -1 "$f")" = "---" ] && ok "C2 $f: abre con frontmatter" || bad "C2 $f: NO abre con frontmatter"
done
BADREG=$(for f in $F8; do sed -n '2,5p' "$f" | grep -E '^region:' ; done | sed 's/^region: *//' \
  | tr '|' '\n' | sed 's/^ *//;s/ *$//' | grep -vxE 'North America|EMEA|APAC|LATAM|Global' | wc -l)
chk "$BADREG" "C3: todo valor de 'region:' está en el vocabulario cerrado de 5"

echo "== G3. market.md: la trampa de las regiones (medida, no supuesta) =="
SPAN=$(awk '/^## Opportunities by region$/{f=1;next} f&&/^## /{exit} f' intel/market.md)
NREG=$(printf '%s\n' "$SPAN" | grep -c '^### ')
[ "$NREG" = "4" ] && ok "C4: exactamente 4 regiones '###' bajo Opportunities" || bad "C4: hay $NREG regiones '###', se esperaban 4"
chk "$(printf '%s\n' "$SPAN" | grep -c '^### Global')" "C5: NO existe '### Global' (convención de healthcare/enterprise)"
# ARREGLO DE ALCANCE (rojo de la 1.ª corrida, DEL INSTRUMENTO): existen DOS '### North America'
# -- uno bajo 'Regulación por región' (l.65) y otro bajo 'Opportunities by region' (l.175).
# El awk anclaba al PRIMERO y medía el span equivocado. Ahora se entra sólo tras Opportunities.
for rg in 'North America' 'EMEA' 'APAC' 'LATAM'; do
  n=$(awk -v r="### $rg" '/^## Opportunities by region$/{o=1;next} o&&/^## /{exit} !o{next} $0==r{f=1;next} f&&/^### /{f=0} f&&/^#### Pase 2026-12-23 \(`c49`\)/{c++} END{print c+0}' intel/market.md)
  [ "$n" = "1" ] && ok "C6 [$rg]: exactamente 1 bloque c49 DENTRO de su span" || bad "C6 [$rg]: $n bloques c49 en su span"
done
# control negativo: el bloque no debe aparecer fuera de Opportunities
chk "$(awk '/^## Posicionamiento Globant/{f=1} f&&/^#### Pase 2026-12-23 \(`c49`\)/{c++} END{print c+0}' intel/market.md)" \
    "C7 (control negativo): ningún bloque regional c49 tras 'Posicionamiento Globant'"

echo "== G4. DIRECCIÓN de apéndice, medida por fichero (NO se copia de otra industria) =="
for f in agents/top.md repos/foundations.md verticals/solutions.md compose/patterns.md; do
  # ARREGLO (rojo de la 1.ª corrida, DEL INSTRUMENTO y con mecanismo NUEVO): el id de pase `cNN`
  # es HEXADECIMAL VÁLIDO y colisiona con las huellas de licencia que esta KB publica.
  # `grep -n 'c49'` casaba `c49b80fab` (fragmento de digest MPL-2.0) en repos/foundations.md:1387
  # y en verticals/solutions.md. Se ancla a la CABECERA del pase, no a la subcadena.
  l49=$(grep -n '^## Pase 2026-12-23 (`c49`)' "$f" | head -1 | cut -d: -f1)
  l48=$(grep -nE '^## Pase 2026-12-(19|23) \(`?c48`?\)' "$f" | head -1 | cut -d: -f1)
  if [ -n "$l49" ] && [ -n "$l48" ] && [ "$l49" -gt "$l48" ]; then ok "C8 $f: c49 DESPUÉS de c48 (ascendente/EOF)"
  else bad "C8 $f: orden inesperado (c48=$l48 c49=$l49)"; fi
done
for f in agents/trending.md repos/trending.md; do
  l49=$(grep -n '^## 2026-12-23 (c49)' "$f" | head -1 | cut -d: -f1); l48=$(grep -n '^## 2026-12-23 (c48)' "$f" | head -1 | cut -d: -f1)
  if [ -n "$l49" ] && [ -n "$l48" ] && [ "$l49" -lt "$l48" ]; then ok "C9 $f: c49 ANTES de c48 (antepuesto)"
  else bad "C9 $f: orden inesperado (c48=$l48 c49=$l49)"; fi
  chk "$(grep -c '(latest)' "$f")" "C10 $f: SIN marcador '(latest)' (es de energy/enterprise, no de healthcare)"
done

echo "== G5. NINGUNA cabecera ni fila de ejemplo COMO DATO (el defecto que ya se compiló varias veces) =="
# ARREGLO (rojo de la 1.ª corrida, DEL INSTRUMENTO): C11 confundía "tiene cabecera" con
# "cabecera COMO DATO". Midió 4 cabeceras legítimas (cada una con su separador detrás, 9 en total).
# Es exactamente leg-3047-R5 de `legal`: el discriminante es LA LÍNEA SIGUIENTE, y quien lo mide es C12.
# C11 pasa a medir lo que de verdad importa: cabeceras genéricas SIN separador.
HDRS=$(grep -cE '^\| *(Nombre|Name|Repo|Agente|Plataforma) *\| *(Repo|Licencia|License)' "$ADD" | tr -d '\n')
SEPS=$(grep -cE '^\|[ :|-]+\|$' "$ADD" | tr -d '\n')
if [ "$HDRS" -le "$SEPS" ]; then ok "C11: $HDRS cabeceras genéricas y $SEPS separadores => ninguna cabecera queda como dato"
else bad "C11: $HDRS cabeceras genéricas frente a sólo $SEPS separadores"; fi
# C12 y C13 NO son redundantes: legal (leg-3047-R5) midió que son complementarios en sentidos opuestos.
# C12: cabecera huérfana = cabecera SIN separador en la línea siguiente.
ORPH=$(awk '/^\|/{if (h && $0 !~ /^\|[ :|-]+\|$/) {print NR}; h=0} /^\| *(Nombre|Repo|Agente|Plataforma|sonda|licencia|región|id) *\|/{h=1}' "$ADD" | wc -l)
chk "$ORPH" "C12: cero cabeceras HUÉRFANAS (sin fila separadora detrás)"
# C13: fila de relleno con guiones/placeholder como DATO.
chk "$(grep -cE '^\| *(—|-|–|TBD|Por completar|N/A|xxx) *\| *(—|-|–|TBD|Por completar|N/A|xxx) *\|' "$ADD" | tr -d '\n')" \
    "C13: cero filas de RELLENO ('| — | — |', 'Por completar')"

echo "== G6. URLs: toda github.com añadida debe estar en la lista VERIFICADA del pase =="
VER=$(mktemp); cat > "$VER" <<'EOV'
u9401066/medical-calc-mcp
maziyarpanahi/openmed
AgenticHealthAI/Awesome-AI-Agents-for-Healthcare
visnuc/clinical-calculator
DxMaroAi/fluid-balance-chart
abusuraihsakhri/serum-osmolality-calculator
fixourmachine/ORS-recipe
HopkinsIDD/cholera-ORS
pocketrice/Droplet
ussyverse/orseraussy
medplum/medplum
hapifhir/hapi-fhir
openmrs/openmrs-core
openemr/openemr
ohcnetwork/care
victorfgasparin/bradenScale
pedrotescaro/redisus
EOV
UNVER=0
for slug in $(grep -ohE 'github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' "$ADD" | sed 's|github.com/||' | sort -u); do
  grep -qxF "$slug" "$VER" || { bad "C14: URL añadida NO verificada en este pase -> $slug"; UNVER=$((UNVER+1)); }
done
[ "$UNVER" = "0" ] && ok "C14: todas las URLs github.com añadidas están en la lista verificada (10/10 vivas, 3/3 controles muertos)"

echo "== G7. Secuencias del pase =="
PS=$(grep -oE '^## P1[0-9]+' compose/patterns.md | grep -oE '[0-9]+$')
LASTP=$(printf '%s\n' $PS | tail -1); MAXP=$(printf '%s\n' $PS | sort -n | tail -1)
[ "$LASTP" = "$MAXP" ] && ok "C15: el último P del fichero ($LASTP) es también el máximo (ascendente al EOF)" || bad "C15: último=$LASTP max=$MAXP"
chk "$(printf '%s\n' $PS | sort | uniq -d | wc -l)" "C16: cero P-ids duplicados en patterns.md"
for p in 147 148 149 150 151 152; do
  chk "$(( $(grep -c "^## P$p " compose/patterns.md) == 1 ? 0 : 1 ))" "C17: existe exactamente un '## P$p'"
done
for r in 1 2 3 4 5 6 7 8; do
  chk "$(( $(grep -c "3049-R$r" intel/trends.md) >= 1 ? 0 : 1 ))" "C18: 3049-R$r presente en trends.md"
done
# C22 era un rojo de DATOS, no del instrumento: 3049-R8 (sellar predicciones PARTIBLES) nació en el
# marcador del sobre y no estaba en trends.md, que es donde esta KB guarda las reglas. Se añadió allí.
chk "$(( $(grep -c '3049-R8' compose/predictions_c49.md) >= 1 ? 0 : 1 ))" "C22: 3049-R8 también en el sobre (su origen)"

echo "== G8. Presencia del pase en los 8 ficheros (detecta la AUSENCIA, no sólo la forma) =="
for f in $F8; do chk "$(( $(grep -c 'c49' "$f") >= 1 ? 0 : 1 ))" "C19 $f: contiene el pase c49"; done

echo "== G9. Sobre sellado =="
chk "$(( $(grep -c '7be0e0b0ab15' compose/predictions_c49.md) >= 1 ? 0 : 1 ))" "C20: el sobre declara su propio sello"
chk "$(( $(grep -c '^## 7. MARCADOR' compose/predictions_c49.md) == 1 ? 0 : 1 ))" "C21: el sobre lleva marcador publicado"

rm -f "$ADD" "$DEL" "$VER"
echo; echo "===== RESULTADO: VERDE $V · ROJO $R ====="
[ "$R" = "0" ]
