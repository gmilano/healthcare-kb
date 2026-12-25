---
industry: healthcare
region: Global
updated: 2026-12-24
---

# 🗺️ Mapa de mercado — Healthcare

> Key players, tamaño de mercado, regulación y oportunidades **colocadas por región**.
> Toda cifra lleva su fuente y su fecha. Donde las fuentes se contradicen, se dice.

## Tamaño de mercado — usar la dirección, no el punto

Las estimaciones de *agentic AI in healthcare* para 2026 difieren por un factor de 2×
entre firmas. Citar una sola como si fuera el dato es un error que un cliente detecta.

| Firma | 2026 | Horizonte | CAGR |
|-------|------|-----------|------|
| Fortune Business Insights | $1.83B | $19.71B (2034) | — |
| Towards Healthcare | $1.14B | $33.66B (2035) | — |
| Grand View Research | ~$1.08B | $17.29B (2033) | 48.6% |
| Globe Market Research | $0.9B | ~$24.8B (2035) | — |

**Lo que sí es consistente:** Norteamérica concentra entre el **45.5% y el 55%** del mercado
según la firma, y la documentación clínica ambiental es el segmento más grande y más disputado.

- Agentes de documentación clínica: **$1.95B en 2026**, CAGR 34.15% a 2035 (Precedence Research).
  Dentro de ese segmento, los agentes de documentación ambiental ya son el **46.0%** en 2026.
- Documentación ambiental en total: ~$2.5B global en 2026 → ~$17.6B en 2036 (Meticulous, vía fuente secundaria).

## Estructura real de la oferta open source — medida, no supuesta

Consulta a `search/repositories` el 2026-11-21:

| Consulta | total_count |
|----------|-------------|
| `healthcare agent created:>2026-08-01 stars:>=50` | **1** en todo el mundo |
| `medical agent created:>2026-08-01 stars:>=50` | 3 (uno de ellos sin licencia clara) |
| `clinical AI agent created:>2026-06-01 stars:>=100` | **0** |
| `FHIR mcp stars:>=30` | 11 |

**Conclusión:** no hay un boom de agentes sanitarios open source nuevos con tracción. Hay
**deuda de descubrimiento**: repos que ya existían y esta KB no tenía. Es exactamente el mismo
hallazgo estructural que los pases de *financial* y *legal* midieron de forma independiente.
Donde sí hay oferta real y permisiva es en la **capa MCP↔FHIR** (11 repos, la mayoría MIT/Apache),
y ahí es donde conviene construir.

## Players globales

| Empresa | Tipo | Fortaleza | Debilidad |
|---------|------|-----------|-----------|
| Epic | Incumbente EHR | >85% de sus clientes usando Epic AI; agentes propios (Art, Emmie, Penny) y *Agent Factory* para que el hospital construya | Riesgo de cierre del ecosistema a terceros; la integración de OpenAI con Epic es **solo lectura** (sin notas, órdenes ni códigos) |
| Microsoft | Plataforma | Dragon Copilot (linaje Nuance DAX) como incumbente en documentación ambiental; publica agentes de referencia bajo MIT | Dependencia de Azure en el discurso de producto |
| Abridge | Documentación ambiental | $550M levantados en 2025 (Series D $250M feb + Series E $300M jun); valuación reportada $5.3–5.71B; seleccionada por el VA junto a Knowtex | Categoría muy disputada; el techo de $775.7M del contrato VA se reparte entre adjudicatarios y **no es ingreso de Abridge** |
| OpenEvidence | Búsqueda clínica | $250M en ene-2026 a valuación de $12B con solo ~$735M levantados en total: de los resultados más capital-eficientes del sector | Las valuaciones reportadas se contradicen ($12B / $15B / $3.93B según fuente) |
| Ambience Healthcare | Documentación ambiental | Series C de $243M (jul-2025) | Estimaciones de valuación entre $1B y $2B, poco fiables |
| AWS | Plataforma | Amazon Connect Health disponible con agentes de documentación y codificación médica; servidor MCP de HealthLake open source | Lock-in de datos en HealthLake |

> **No citable:** una sola fuente de blog da cuotas de documentación ambiental
> (Nuance 33% / Abridge 30% / Ambience 13%). Ninguna otra fuente lo sostiene y no hay
> metodología publicada. **No usar en material de cliente.**

## Regulación por región — el estado medido

### North America
- La FDA había autorizado **1.430 dispositivos con IA** a marzo de 2026; históricamente el **97%**
  entró por la vía 510(k) (856 de 882 a mayo de 2024).
- **Discussion paper de la FDA sobre dispositivos con IA generativa (agosto 2026)**: pide input sobre
  evaluación premarket por competencias, monitorización post-market, foundation models y **agentic AI**.
  Es consulta, no norma: no hay aún un playbook de inspección que heredar.
- FDA y EMA publicaron **principios conjuntos de buenas prácticas de IA el 14 de enero de 2026**.
- No existe estatuto federal único: una función de IA puede caer a la vez bajo dispositivo médico (FDA),
  HIPAA, certificación ONC, FTC, deberes profesionales y leyes estatales.
- Los estados están llenando el vacío. La **Colorado AI Act está impugnada en tribunales por xAI y el DOJ**.
- CMS tiene un modelo de pago para cuidado crónico asistido por IA con **primera cohorte el 5 de julio de 2026**,
  con pagos por paciente muy por debajo del precio de mercado de productos comparables.
- ⚠️ **No verificado:** una fuente de prensa sectorial afirma que la FDA autorizó un dispositivo
  diagnóstico autónomo y que HHS emitió un RFI sobre agentes autónomos en octubre de 2026.
  Ninguna fuente primaria lo confirma. **No citar.**

- **(2026-11-22) Construir contra la fecha firme de CMS-0057-F.** La API de autorización previa
  es obligatoria el **1 de enero de 2027**; la guía Da Vinci PAS es solo *recomendada* (CMS lista
  STU 2.0.1 y 2.1.0). Vender «hay que cumplir Da Vinci» es frágil y un revisor lo detecta. Vender
  «hay que exponer una API en una fecha, y la única implementación de referencia permisiva que
  existe es Apache-2.0» es exacto y además cierto. Piezas:
  [HL7-DaVinci/prior-auth](https://github.com/HL7-DaVinci/prior-auth),
  [CRD](https://github.com/HL7-DaVinci/CRD), [dtr](https://github.com/HL7-DaVinci/dtr),
  [cqframework/clinical-reasoning](https://github.com/cqframework/clinical-reasoning).
- **(2026-11-22) La biblioteca CQL como activo del cliente.** Las reglas de necesidad médica
  escritas en CQL son el único artefacto del ciclo de ingresos que el cliente puede poseer, versionar
  y auditar sin tocar un conjunto de códigos propietario. Es el entregable con margen: el parser X12
  es gratis y el CPT no es nuestro, pero la regla sí.
- **(2026-11-22) Matiz de alcance sobre el hueco de ciclo de ingresos.** Rebaja la oportunidad de
  arriba: **no se puede entregar una plataforma de ciclo de ingresos «todo open source»**, porque su
  salida se expresa en CPT, propietario de la AMA. Se vende la capa de juicio sobre un conjunto de
  códigos que **el cliente ya licencia** para facturar.

### EMEA
- A marzo de 2026 los dispositivos médicos con IA se certifican **exclusivamente bajo MDR/IVDR**;
  las obligaciones de alto riesgo del AI Act **todavía no aplican** a ellos.
- El **Reglamento (UE) 2026/1744** (Digital Omnibus) desplaza el alto riesgo del **Anexo I**
  —donde caen los dispositivos MDR/IVDR— a **2 de agosto de 2028**. El Anexo III va a 2-dic-2027.
  El **Artículo 50** (transparencia) **ya aplica desde el 2 de agosto de 2026**.
- 🔄 **En movimiento legislativo:** hay una propuesta de la Comisión para sacar los dispositivos
  médicos con IA del AI Act y dejarlos solo bajo MDR/IVDR; el Parlamento votó a favor de mover
  MDR/IVDR de anexo el 26 de marzo por amplia mayoría, pero **faltan pasos del procedimiento**.
  Verificar contra el Diario Oficial antes de construir un argumento comercial sobre esta fecha.
- **EHDS**: es la vía regulada de acceso a datos para uso secundario, incluido entrenamiento y
  validación de algoritmos. **No es un atajo de cumplimiento**, y conviene no venderlo como tal.
- **gematik**, la agencia alemana de salud digital, publica sus especificaciones de API
  (e-receta, ePA, TI-Messenger, VZD) bajo **Apache-2.0**. Es una fuente oficial citable.

- **(2026-11-22) El hueco del NHS empeoró y eso lo hace vendible.** No es que no haya tooling FHIR
  oficial del NHS: **sí lo hay y no tiene licencia.**
  [NHSDigital/NHSEngland-FHIR-SCR-IPS](https://github.com/NHSDigital/NHSEngland-FHIR-SCR-IPS)
  existe (refs=61, push 2026-06) y **no contiene fichero de licencia**, verificado con 9 variantes de
  nombre. Sin licencia no hay derecho de uso, así que es inutilizable aunque sea público. Frente a
  gematik —que publica sus especificaciones en Apache-2.0— el contraste es directo y un cliente
  británico lo entiende en una frase.
- **(2026-11-22) Escalado antes que aprobación.** Solo **Alemania y Francia** tienen vías
  estructuradas de reembolso para escalar herramientas de IA; en España e Italia se aprueban
  herramientas que luego no tienen base presupuestaria. El riesgo real de un proyecto en el sur de
  Europa no es la aprobación regulatoria, es que no haya quien lo pague. Dimensionar en consecuencia.
- **(2026-11-22) Cuello de botella de organismos notificados.** Hay 51 organismos designados bajo MDR,
  pero la designación para AI Act exige competencias de IA adicionales. El calendario de evaluación
  es un riesgo de planificación, no un trámite.

### APAC
- **Singapur**: MOH y HSA publicaron las *AI in Healthcare Guidelines* en **marzo de 2026**. El enfoque
  asigna responsabilidad más que aprobar productos.
- **China**: la NMPA emitió las *Implementation Opinions on AI and Drug Regulation* el **2 de abril de 2026**,
  sobre una base en capas de PIPL, Cyber Security Law, Data Security Law y reglas de IA generativa.
- **Corea del Sur**: la *AI Framework Act* es el **primer estatuto integral de IA de la región**.
- **India**: DPDP Act en vigor desde 2025 con despliegue por fases; hay un proyecto de ley de IA
  (Ethics & Accountability) y guías éticas del ICMR para diagnóstico y tratamiento con IA.
- **Japón**: regulación sectorial, sin estatuto transversal.
- **Vietnam**: clasifica la IA sanitaria como **alto riesgo**, con evaluación y registro premarket.
- Adopción: IDC proyecta que **para 2030 el 33% de los hospitales de primer nivel** de Asia-Pacífico
  desplegarán agentes de IA. Hoy solo ~**30% de los pilotos** llegan a uso clínico, y el cuello de
  botella declarado es explicabilidad y validación local.

- **(2026-11-22) La guía de Singapur tiene nombre y versión: AIHGle 2.0** (MOH + HSA,
  **10 de marzo de 2026**). El ciclo 5 la registró sin nombre. Asigna deberes a desarrollador,
  institución y clínico a lo largo de todo el ciclo de vida: el entregable que la satisface es una
  matriz de responsabilidades por fase, no un informe de precisión del modelo.
- **(2026-11-22) Hueco nuevo y simétrico al del NHS: India.** La consulta
  `ABDM health India stars:>=10` devuelve **1** resultado (11★, 1 fork). India tiene una pila
  nacional de salud digital (ABDM) y prácticamente **ninguna herramienta permisiva** que la hable.
  Con una puerta regulatoria más ligera que Japón o China —sin ley específica de IA, aplicando el
  régimen de dispositivos— es la región donde un cliente llega antes a volumen clínico.
- **(2026-11-22) Diferenciar la puerta por país antes de prometer plazos.** China trata el software
  diagnóstico con IA como **Clase III** vía NMPA, y la adopción la deciden el precio provincial y la
  compra hospitalaria, no la aprobación. Japón se mantiene en principios (Ley de Promoción de la IA
  de 2025) con aprobación de producto por la ley de productos farmacéuticos y dispositivos. Mismo
  producto, tres calendarios.

### LATAM
- **Brasil — el hallazgo accionable de la región.** La **Resolución CFM 2.454/2026** entró en vigor el
  **10 de agosto de 2026** (180 días tras su publicación). Obliga a las instituciones a **clasificar cada
  sistema de IA por nivel de riesgo**, mantener **auditoría continua** y **documentar el uso de IA en el
  expediente del paciente**. Consecuencia comercial directa: la gobernanza de IA a nivel hospitalario
  ya funciona como **filtro de venta** en Brasil. Quien llega sin traza de auditoría no pasa.
- **México**: una reforma a la Ley General de Salud de enero de 2026 añadió un capítulo de salud digital,
  y una iniciativa de febrero de 2026 propone regulación integral, reconociendo que la adopción
  tecnológica superó al marco normativo. IMSS, ISSSTE y hospitales privados ya implementan IA.
- Adopción en Brasil: se cita que **18%** de los establecimientos de salud usan IA (**25%** en la red
  privada frente a **11%** en la pública). ⚠️ No pudo verificarse la fuente primaria de ese dato.
- El estado de **PL 2338/2023** (ley de IA brasileña) se reporta como aprobado en Senado y en trámite
  en Cámara; una fuente lo da como aprobado en 2025. ⚠️ Contradictorio, verificar antes de citar.
- Ningún mercado de la región ha adoptado marcos de **validación clínica específicos para IA**, y los
  despliegues se concentran en instituciones emblemáticas.

## Opportunities by region

### North America
- **Escribir el marco de control que no existe.** La FDA pide input sobre agentic AI pero no ha
  publicado norma; no hay playbook de inspección que heredar. Quien produzca ahora un marco de
  control defendible para agentes clínicos —clasificación de riesgo, traza por decisión,
  monitorización post-market— **fija el estándar de facto**. Es el mismo hueco que el pase de
  *financial* identificó en banca con SR 26-2, y se vende igual.
- **Benchmark honesto como entregable.** [MedAgentBench](https://github.com/stanfordmlgroup/MedAgentBench)
  (MIT) evalúa agentes contra FHIR real. Un informe de evaluación con números reproducibles vale más
  en una conversación clínica que una demo.
- **Ciclo de ingresos / denegación de claims**: la mayor línea de presupuesto de IA sanitaria en EEUU,
  y donde la oferta permisiva está vacía (ver gaps). Build-vs-buy abierto.


- **(2026-11-25) Empezar por imagen, porque es donde la vía regulatoria ya está trillada.** De las
  **1 614** entradas de la lista de dispositivos con IA habilitada de la FDA (actualizada
  2026-09-04), **1 230 son de radiología: el 76 %**, y de ellas **1 212 entraron por 510(k)**
  (9 De Novo, 9 PMA). Cardiovascular, segundo, tiene 154. La proporción es estable (76,3 % en
  2025, 75,0 % en el 1T de 2026), así que es estructura y no ruido. Traducción comercial: para un
  producto de imagen hay **más de 1 200 precedentes** que enseñar al comité clínico; para un
  agente clínico que no es dispositivo no hay ninguno. ⚠️ Cifras de análisis de terceros sobre la
  lista de la FDA, que la propia FDA declara no exhaustiva.
- **(2026-11-25) La demanda ya no es el problema; el gobierno del dato sí.** Una encuesta de la
  AMA de 2026 sitúa en **81 % los médicos que usan herramientas de IA profesionalmente**, más del
  doble que la primera vez que preguntó. Por tipo de organización, la adopción de herramientas
  específicas de dominio va a **27 % en sistemas de salud, 18 % en ambulatorio y 14 % en
  pagadores**. Con 81 % de uso individual y 27 % de adopción institucional, el hueco entre ambos
  **es «shadow AI»**, y el entregable que lo cierra es inventario, política y traza — no un modelo.
  ⚠️ Encuestas de sector; usar como dirección.
- **(2026-11-25) Riesgo de latigazo regulatorio, que hay que decirle al cliente.** La orden
  ejecutiva de diciembre de 2025 empuja un estándar federal «mínimamente gravoso» y crea un grupo
  de litigio del DOJ **contra leyes estatales de IA**, mientras 14 estados legislaron salud-IA en
  2025 y la guía borrador de la FDA de enero de 2025 sobre software de dispositivo con IA **sigue
  sin finalizarse**. Consecuencia de arquitectura: **la traza y la política deben ser
  parametrizables por jurisdicción**, porque el mapa va a cambiar durante la vida del proyecto.
- **(2026-11-25) Canadá, que llevaba varios pases sin material propio.** El scribe ambiental
  permisivo más completo del sector, [Berta](https://github.com/phairlab/berta-ai-scribe)
  (Apache-2.0), se desarrolló y evaluó en el contexto de Alberta Health Services, con artículo en
  JMIR Med Inform y **coste operativo publicado por debajo de 30 USD por médico y mes**. Es una
  referencia canadiense citable y una base técnica a la vez.
- **(2026-11-25 · c8) El nodo de uso secundario es el encargo que el calendario de EEUU no bloquea.**
  La regulación federal de IA sanitaria sigue sin cerrarse —la guía de la FDA sobre software de
  dispositivo con IA **no está finalizada**, y la regla de sistema de gestión de calidad entró en
  vigor el **2026-02-02**— mientras **CMS modela la adopción por la vía del pago**, no de la norma.
  Un nodo OMOP no es dispositivo: no entra en esa cola. Y hay dos anclas de contexto citables:
  Norteamérica fue el **44,5 % del mercado global de IA sanitaria en 2025**, y la brecha de
  adopción entre clínico e institución sigue abierta (**81 %** de médicos usando IA frente a
  **27 %** de sistemas de salud, **18 %** ambulatorio y **14 %** pagadores). ⚠️ Encuesta AMA 2026 y
  cifras Menlo Ventures citadas en prensa sectorial: dirección sí, punto ante un CFO no.
- **(2026-11-25 · c8) El entorno normativo estatal se ha vuelto un riesgo de proyecto, no sólo de
  cumplimiento.** 14 estados legislaron sobre IA sanitaria en 2025 y la orden ejecutiva de
  diciembre de 2025 creó una vía de litigio federal contra leyes estatales de IA. Para un
  entregable multiestado eso significa **que el conjunto de obligaciones puede cambiar durante el
  proyecto**: el diseño defendible es el que **parametriza** la regla por jurisdicción en lugar de
  codificarla. Es el mismo argumento que la biblioteca CQL del ciclo 6, aplicado a jurisdicción.

**[c9 · Investigación clínica] El único regulador del mundo cuyo oráculo es ejecutable y público.**
CORE v1.0 ([`cdisc-org/cdisc-rules-engine`](https://github.com/cdisc-org/cdisc-rules-engine),
MIT, 126★, push 2026-11-25) ejecuta reglas de conformidad **de la FDA** publicadas junto con sus
datos de prueba en [`cdisc-org/cdisc-open-rules`](https://github.com/cdisc-org/cdisc-open-rules)
(MIT). Es el caso más limpio de la ley del oráculo en las doce industrias: el regulador publica
la clave de respuestas, y encima hay 176 repos permisivos. **Oferta:** automatización agéntica
de la sumisión (SDTM/ADaM/Define) con CORE como juez — `SDTM agent LLM` devuelve 4 repos y
`ADaM automation LLM` devuelve 2, así que el hueco es cuantificado, no supuesto.
Activos federales en dominio público utilizables sin fricción: [`FDA/openfda`](https://github.com/FDA/openfda)
(CC0-1.0, 720★) y [`ncbi-nlp/TrialGPT`](https://github.com/ncbi-nlp/TrialGPT) (NCBI Public Domain Notice).
**Contexto de compra:** el 81% de los médicos encuestados por la AMA declara usar IA
profesionalmente (recogido en la guía Chambers *Healthcare AI 2026*), NA concentraba el 44,5%
del mercado global de IA sanitaria en 2025, y la política federal apunta a un estándar nacional
«minimally burdensome» (orden ejecutiva de diciembre de 2025) mientras **los estados legislan por
su cuenta** — es decir, el comprador necesita una arquitectura que sobreviva a 50 regímenes.

**c12 · Patología digital — el arnés sin cerebro, y aquí el regulador dejó un hueco grande**
- La regla de la FDA sobre **LDT** (*laboratory-developed tests*) fue **anulada judicialmente el
  2025-03-31** y la FDA la retiró del reglamento con efecto **2025-09-19**: la mayoría de las
  pruebas desarrolladas por el propio laboratorio **llegan al paciente sin revisión de la FDA**.
  Para un laboratorio de patología eso significa que el límite práctico no es la autorización del
  dispositivo sino **CLIA + su propia validación**. Quien entregue el **expediente de validación
  analítica reproducible** (conjunto de laminillas, deriva de escáner, normalización de tinción,
  trazabilidad por decisión) vende el artefacto que la regla habría exigido y que ahora nadie
  obliga a producir pero todo acreditador pide.
- La autorización de IA en patología está **concentrada en próstata**: Paige Prostate Detect (De
  Novo 2021, el primero), Ibex Prostate Detect, ArteraAI Prostate (De Novo ago-2025), ArteraAI
  Breast (may-2026), PathAI AISight Dx (510(k) jun-2025). El resto de órganos está sin cubrir: es
  el mismo patrón «aprobación concentrada + substrato permisivo» del pase c5, un plano más abajo.
- **El arnés es entregable y el modelo no.** Oferta defendible: tubería permisiva (OpenSlide LGPL +
  cucim/tiatoolbox + torchstain + STAMP) con el modelo como dependencia inyectada —pesos del
  cliente o API de proveedor autorizado—. Es un alcance que sobrevive a la revisión jurídica.
#### c13 · Vigilancia poblacional — la mejor licencia del mundo y el menor alcance

**La CDC es el mejor licenciador del plano, medido:** `org:CDCgov stars:>=30` → 16 repos, con
**Apache-2.0 y CC0-1.0 verificados por bytes**. Esto **corrige** el patrón de c11 («agencia
nacional que publica sin licenciar»: NHS, NHA, HHS/pillbox): la CDC es la segunda agencia que
lo hace bien y la primera que lo hace a escala.

| Activo | Licencia (bytes) | Señal | Oportunidad |
|---|---|---|---|
| [CDCgov/Rnssp](https://github.com/CDCgov/Rnssp) + [pynssp](https://github.com/CDCgov/pynssp) | Apache-2.0 (11.357 / 10.255 B) | 48★/19f · 11★/12f · push 11-03 y 11-04 | **El par R/Python del NSSP mantenido por la agencia**: envolver su detección de anomalías con una capa de narrativa es el encargo más corto del plano |
| [CDCgov/prime-reportstream](https://github.com/CDCgov/prime-reportstream) | **CC0-1.0** (6.554 B) | 84★/43f | Transporte laboratorio→salud pública en dominio público: base de un conector sin ninguna carga de licencia |
| [CDCgov/phoenix](https://github.com/CDCgov/phoenix) | Apache-2.0 | 113★/41f · push 11-24 | Pipeline de infección asociada a cuidados + AMR, permisivo y vivo |
| [cyanheads/cdc-health-mcp-server](https://github.com/cyanheads/cdc-health-mcp-server) | Apache-2.0 (10.773 B) | 5★/0f · push 11-28 | **Único MCP permisivo, vivo y del plano en el mundo.** Cinco estrellas: adoptar temprano o reimplementar |
| [MDHHS-Bioinformatics/corge](https://github.com/MDHHS-Bioinformatics/corge) | **MIT** (1.086 B) | 12★/1f · push 11-10 | Laboratorio estatal de Michigan: evidencia de que **el comprador real es el estado, no el federal** |
| [PHES-ODM/PHES-ODM](https://github.com/PHES-ODM/PHES-ODM) | CC BY-SA 4.0 (20.198 B) | 61★/18f · push 11-02 | Canadá · modelo de datos de aguas residuales. **ShareAlike: un esquema derivado hereda** |
| [Chicago/food-inspections-evaluation](https://github.com/Chicago/food-inspections-evaluation) | MIT (1.198 B) | 470★/130f | **El repo más estrellado de `topic:public-health`**, parado en 2019. Priorización de inspecciones: el caso municipal mejor documentado y sin sucesor |

**El límite:** toda esta herramienta es **específica de EE. UU.** (NSSP, NNDSS, HL7 local).
Sirve como referencia de arquitectura y es poco reutilizable fuera de NA.

**Dónde está el pagador aquí, y es lo que distingue a NA del resto del mundo en este plano:**
el departamento de salud **estatal o municipal** tiene presupuesto propio, a diferencia del
ministerio financiado por donantes del resto de regiones. `corge` (Michigan) y el modelo de
Chicago lo demuestran. **Es la única región donde este plano tiene comprador identificable.**

**Regulación:** enfoque federal desregulador frente a acción estatal — plan de acción de IA de
julio de 2025 y orden ejecutiva de diciembre de 2025 orientada a un marco nacional «mínimamente
gravoso»; **14 estados** promulgaron legislación de IA sanitaria en 2025 (recuento de la AMA);
la guía de la FDA sobre software de dispositivo con IA **sigue sin finalizar**; CMS actúa por
modelos de pago, no por norma. Adopción: **81%** de médicos encuestados usa IA (AMA 2026);
**22%** de organizaciones sanitarias con herramientas de dominio (Menlo 2025: sistemas 27%,
ambulatorio 18%, pagadores 14%). NA = **44,5%** del mercado global de IA sanitaria en 2025.


#### c14 — Salud conductual: vender todo lo que rodea al acto terapéutico, nunca el acto

**El límite legal es el diseño del producto, no una nota al pie.** Illinois (WOPR Act, vigente
desde agosto de 2025) prohíbe que una IA preste terapia o tome decisiones terapéuticas
independientes, con multas de hasta 10.000 USD por infracción, y **declara explícitamente
legales los usos administrativos**; Nevada (AB 406) prohíbe incluso *afirmar* capacidad de
atención profesional (hasta 15.000 USD). La FDA ha autorizado 1.200+ dispositivos con IA y
**ninguno de IA generativa para salud mental** (Digital Health Advisory Committee, 2025-11-06).

Oportunidades, en orden de menor a mayor riesgo regulatorio:

1. **Medición basada en evidencia (MBC) como infraestructura.** PHQ-9 y GAD-7 como
   `Questionnaire`/`QuestionnaireResponse` FHIR sobre **Medplum** (Apache-2.0) o **HAPI FHIR**
   (Apache-2.0), formulario construido con **phoenix** (MIT). Puntuar y graficar no es terapia
   en ninguna de las tres leyes estatales. Es la venta de entrada más limpia del plano.
2. **Cumplimiento 42 CFR Part 2, con fecha vencida y ejecución abierta.** La fecha de
   cumplimiento fue **2026-02-16**; desde entonces **cualquiera puede presentar una queja**.
   Trabajo concreto: segmentación de registros de uso de sustancias, gestión de consentimiento
   y reescritura de los Notices of Privacy Practices (combinables con el NPP de HIPAA si
   cubren todo lo que exige 42 CFR 2.22). ⚠️ Verificar antes el estado judicial de la regla
   (ver aviso en `intel/trends.md`).
3. **Producto con puerto seguro, modelo Utah.** HB 452 da la plantilla de un chatbot conductual
   *legal*: divulgación clara de que es software, publicidad restringida, límites de uso de
   datos. Diseñar contra Utah y se obtiene el máximo producto permitido sin tocar la terapia.
4. **Triaje y enrutado, no tratamiento.** Clasificar urgencia y derivar a un clínico humano con
   licencia; el agente nunca emite juicio terapéutico. Encaja con el único hueco que las tres
   leyes dejan abierto.
5. **Documentación conductual ambiental.** Nota de sesión y codificación; es administrativo por
   definición y Illinois lo exime nominalmente.

**No proponer:** terapeuta sintético, "AI therapist", diagnóstico autónomo de depresión, ni
nada que se *presente* como atención profesional de salud mental. En Nevada la afirmación por
sí sola es la infracción.


#### c15 · Plantilla clínica — el déficit es rural, y eso define dos productos distintos

- **Vender cobertura, no optimización.** HRSA (proyecciones de enfermería 2023-2038, publicadas en
  **diciembre de 2025**) proyecta para **2028** un déficit de **267.330** enfermeras registradas a
  tiempo completo, y sobre todo una asimetría de casi cinco a uno: **24 % de déficit en áreas no
  metropolitanas frente a 5 % en metropolitanas**. Para RN el hueco nacional pasa del 8 % en 2028
  al 3 % en 2038; el de enfermería práctica licenciada (LPN) **empeora hasta ~30 % en 2038**.
  → El hospital urbano de 800 camas es el problema del 5 %. La mayor parte del déficit está en
  **centros pequeños con plantillas de una cifra**, donde la restricción no es optimizar sino
  *cubrir* la guardia. Son dos propuestas distintas; proponer la urbana para un sistema rural es
  el error de encuadre más probable de este plano.
- **Adoptar el solver, construir el convenio.** `or-tools` (Apache-2.0, 14.474★) y
  `timefold-solver` (Apache-2.0, 1.887★) tienen push el día de este pase y traen el cuadrante de
  enfermería como caso de ejemplo definido sobre la **INRC 2010**. El diferencial facturable es
  traducir el convenio colectivo y las reglas de dotación del cliente a restricciones duras y
  blandas. **El oráculo es publicable**: el cliente verifica la implementación contra la instancia
  pública antes de darte sus datos, lo que acorta el ciclo de venta.
- **No prometer credencialización automática.** `provider credentialing` → 100 repos, **todos a
  0★**; `medical licensure` → **7 en el mundo**. La verificación en fuente primaria consulta
  registros cerrados (boards estatales, NPDB, FSMB): es un imposible de licenciamiento de datos,
  igual que CPT en el ciclo de ingresos. **Lo vendible es la orquestación encima del acceso que el
  cliente ya paga**: expedientes, caducidades, recertificaciones y evidencia de auditoría.
- **El directorio de profesionales como entrada barata.** `andrewallenbruce/provider` (**MIT**,
  32★, push 2026-11-21) y `cyanheads/npi-providers-mcp-server` (Apache-2.0) dan NPPES/NPI y
  especialidades NUCC ya resueltos, y el segundo **ya es un servidor MCP**. Es la pieza con menor
  coste de arranque del plano.
#### c16 · Cadena de suministro y trazabilidad (2026-12-01)

**La oportunidad mejor fechada de los dieciséis pases: el último tramo de la DSCSA venció el
2026-11-27, cuatro días antes de este pase.** La ley exige trazabilidad electrónica a nivel de
envase y su calendario escalonado ya terminó: fabricantes en mayo de 2025, distribuidores
mayoristas en agosto de 2025, grandes dispensadores en noviembre de 2025 y **pequeños
dispensadores el 2026-11-27**. La ley es **neutra en tecnología**: no impone producto, lo que deja
el espacio abierto a una implementación abierta.

- **Comprador identificable y privado**, a diferencia de c13: fabricante, distribuidor mayorista y
  dispensador. Los pequeños dispensadores (farmacia independiente, consultorio) son el cohorte que
  acaba de entrar y **el que menos capacidad interna tiene** — es ahí donde un encargo de
  implantación tiene demanda natural.
- **El cuello de botella reportado no es el modelo, es la integración** entre HCE, ERP y el pedido
  al proveedor, y la **preparación de la contraparte**. Eso es trabajo de integración, que es
  exactamente lo que un estudio vende.
- **Cero competencia abierta:** la sigla `DSCSA` en GitHub devuelve 56 repos de los que los dos
  primeros son **PowerShell Desired State Configuration** y el único real es un documento de 2★.
- **Oferta a construir:** la espina P38 (Apache-2.0 íntegra) + el agente de conciliación de
  excepciones, que es la función que hoy hace a mano un técnico.
- **Riesgo a declarar:** `ASHP-Software/drugShortagesDoc`, la fuente autorizada de
  desabastecimiento del país, **publica sin licencia**; el dato de escasez no se puede
  redistribuir sin permiso expreso.

#### c17-M-NA — el plano del registro civil: 39 jurisdicciones ya certificando contra un formato publicado

**Es el encargo mejor definido de este plano en toda la flota, y la razón es estructural: el
regulador publica el FORMATO, el código de referencia y el banco de pruebas.**

- **Deber y estado, medido:** el NCHS adoptó **HL7 FHIR R4** y la **VRDR Implementation Guide** para
  el intercambio bidireccional entre oficinas jurisdiccionales de registros vitales, **STEVE** y el
  NCHS. El boletín NVSS de **junio de 2026** reporta **39 jurisdicciones con la pre-certificación
  de mortalidad FHIR completada**; el segundo evento de pruebas trimestral de 2026 (1-2 de junio)
  reunió **12 jurisdicciones**; el de **marzo de 2026** anunció una **guía escrita del proceso de
  certificación**; hay otra ventana de pruebas señalada hacia el **7-8 de diciembre de 2026**.
- **El camino es explícito y por fases** —*pre-certificación → certificación completa → producción
  en vivo*— lo que significa que **cada jurisdicción es un encargo con criterio de aceptación
  público**, no una venta de visión.
- **Substrato permisivo y de primera mano:** `nightingaleproject` (MITRE) ofrece **Apache-2.0** en
  seis piezas: `vrdr-dotnet` (**push 2026-11-30**), `vital-records-dotnet` (**2026-11-24**),
  `VRDR_javalib`, `Reference-NCHS-API`, `vrdr-testbed` y **`canary`**, que es el *framework* de
  prueba para productores y consumidores. **El cliente no paga por la librería: paga por la
  integración con su EDRS y por pasar la certificación.**
- **Servicios auxiliares nombrados por el regulador:** **VIEWS** (validación médica en tiempo real
  hacia los EDRS) y **`nightingale`**, descrito como *prototipo* de EDRS — y éste **no tiene
  fichero de licencia** (0 de 11 nombres × 2 ramas): el prototipo del regulador **no es reutilizable**.
- **Oferta a construir:** (1) el **puente EDRS ⇄ VRDR** por jurisdicción con `canary` como puerta de
  aceptación dura; (2) el **conciliador de certificación** que demuestre, con instantáneas fechadas,
  en qué fase está cada jurisdicción; (3) el **asistente de codificación con límite explícito** —
  sugiere y ordena, **no firma** (ver `phantom-codes` en `agents/top.md`).
- **Riesgo a declarar:** la especificación [HL7/vrdr](https://github.com/HL7/vrdr) (251 ficheros)
  **no tiene fichero de licencia**. Se implementa con código Apache-2.0 contra una IG que **no
  concede derechos de redistribución**. Hay que resolverlo con HL7 por contrato, no por supuesto.


#### c18-M-NA — el plano de la ambulancia: el formato está TODO publicado y la transmisión sigue cerrada por certificación de proveedor
- **El hecho que define el encargo:** en EE. UU. el NEMSIS publica **el XSD, el Schematron de
  validación y el diccionario de datos**, y aun así **al repositorio nacional sólo pueden contribuir
  programas que hayan pasado la prueba de cumplimiento del NEMSIS TAC**, queden listados como
  *Compliant Software for EMS Agencies* y **vuelvan a certificarse en cada versión mayor**. Encima se
  apila una **segunda puerta estatal**: New Hampshire no acepta datos de software no conforme y exige
  prueba de compatibilidad propia; Alabama exige **≥90 % de paso de Schematron sobre 50 ePCR de
  prueba**; California sólo acepta v3.5 desde el 1-1-2024; Georgia obliga a cumplir **a la vez** el
  Schematron nacional y el de Georgia. **Fuente secundaria** (ver bloque de grado de fuente: `nemsis.org`
  no resuelve desde aquí).
- **La predicción y la medición coinciden, y la medición es del lado del código:**
  [Resgrid/Core](https://github.com/Resgrid/Core) es **el CAD abierto más grande del mundo**
  (240★, 95 forks, Apache-2.0, push 2026-11-30, C#) y **menciona `NEMSIS`, `ePCR` y `patient care
  report` CERO veces en su README** (medido con `grep -icE`, no inferido). Hace despacho, personal,
  turnos y AVL — **se detiene exactamente donde empieza la puerta del proveedor certificado.**
  Lo mismo [openises/TicketsCAD](https://github.com/openises/TicketsCAD) (16★, GPL-2.0, push
  2026-11-27) y [crowdcad/crowdcad](https://github.com/crowdcad/crowdcad) (9★, AGPL-3.0, push
  2026-11-30): los tres sirven a **bomberos y EMS VOLUNTARIOS**, es decir a las organizaciones que
  quedan **fuera de la economía del proveedor certificado**.
- **Lo único abierto que toca el dato nacional está del lado LECTURA, y además está racionado:**
  [Jython1415/zolltools](https://github.com/Jython1415/zolltools) (MIT 1.065 B `678e47b21a1f`)
  parsea el *Public-Release Research Dataset*, pero ese conjunto **no se descarga: se solicita** con
  formulario, **un solo año en la primera petición**, y viene desidentificado (sin paciente, agencia,
  hospital receptor ni estado). De ahí que zolltools tenga **1★ y 20 issues abiertos**: no se puede
  construir producto público sobre un dato que cada usuario debe pedir por su cuenta.
- **Oportunidad realista (y la cláusula que la hace vendible):** vender **el pre-vuelo de
  conformidad Schematron como servicio**, no un ePCR. El entregable es el banco de 50 ePCR de prueba,
  el informe de tasa de paso contra el Schematron nacional **y** el estatal, y el dictamen legible de
  por qué cada registro fallaría — es literalmente el artefacto que Alabama exige y que ningún repo
  abierto produce. **Cláusula obligatoria en el SOW: «el entregable no es software de recogida
  certificado y no transmite al repositorio nacional».** Quien transmite es el proveedor certificado.
- **Hueco declarado:** **no se ubicó NINGÚN repo abierto de ePCR que envíe a un estado.** Y el
  único registro de trauma abierto, [cmertz11/OpenTraumaRegistry](https://github.com/cmertz11/OpenTraumaRegistry)
  (5★, MIT 1.068 B `accd2c10286b`), **está sin push desde 2022-12-08**. Hueco, no cobertura.
#### 🆕 c19-M-NA — el plano del órgano: se rompió el monopolio operativo del OPTN, y el simulador oficial se RACIONA
- **El cambio con fecha y es estructural: EE. UU. pasó a contratación MULTI-PROVEEDOR por mandato del
  Congreso.** HRSA ejecuta la modernización del OPTN así: **UNOS retiene el sistema de matching** vía
  extensión contractual, y **seguridad del paciente, cumplimiento, membresía y soporte de comités
  SALIERON de su alcance** para competirse en 2026 (un *task order* de un año ya adjudicado para
  seguridad del paciente). **GDIT** fue seleccionado en 2024 para el IT de matching, y HRSA declara
  querer **unificar OPTN y SRTR**, hoy sistemas separados. ⇒ **Más proveedores y más costuras entre
  sistemas que antes estaban dentro de una sola organización. Eso es trabajo de integración y
  conciliación, y es el encargo realista de la región.**
- **La oportunidad con obligación vigente detrás (la forma que esta KB busca desde c16):**
  **42 CFR 486.330** exige a toda OPO un **sistema electrónico de gestión de información** con los
  datos médicos, sociales e identificativos de cada donante, **7 años de retención** y —la cláusula
  que crea el producto— **formato que pueda transferirse sin fricción a la OPO SUCESORA.** El único
  candidato abierto ubicado es
  [bochen2029-pixel/REGISTRAR](https://github.com/bochen2029-pixel/REGISTRAR) (**MIT** 1.064 B
  `75dff1b18b3e`, creado 2026-08-26), y **su propio README admite que NADA ha corrido dentro de una
  OPO**. ⇒ Encargo: **el migrador/validador de expediente de donante entre OPOs**, que es lo que la
  norma exige y nadie entrega.
- **El simulador oficial está racionado, igual que el dataset NEMSIS de c18.** **KPSAM**
  (Kidney-Pancreas Simulated Allocation Model) **no se descarga: se solicita** a SRTR, y los comités
  del OPTN lo usan vía petición formal. **Segunda vez en dos planos independientes que la
  jurisdicción con el registro más grande publica el formato y raciona el instrumento.** ⇒ Por eso el
  entregable de política en NA se construye sobre el simulador **canadiense** (abajo), no sobre el
  estadounidense.
- **La mejor base permisiva de la región, y es la capa que todo el mundo necesita:**
  [nmdp-bioinformatics/py-ard](https://github.com/nmdp-bioinformatics/py-ard) (**LGPL-3.0**, 7.652 B
  `e3a994d82e64` + `COPYING` 35.147 B, **20★/17f, push 2026-11-21**) hace la reducción ARD de HLA.
  **LGPL es enlazable desde producto cerrado**: es la mejor noticia de licencia de todo el plano.
  Y [jojal5/KidneyAllocation.jl](https://github.com/jojal5/KidneyAllocation.jl) (**MIT** 1.133 B
  `fac42fd27809`, push 2026-11-18) trae **el score combinado real de Transplant Québec** ⇒ **la única
  base de simulación de asignación con licencia permisiva del mundo medido.**
- **Capa de intercambio cruzado: sólida y COPYLEFT.**
  [JohnDickerson/KidneyExchange](https://github.com/JohnDickerson/KidneyExchange) (**GPL-2.0**
  18.376 B `07cb855f792a`, 17★/17f) con solvers *failure-aware* y *fairness-aware*, y
  [ndurvasula/OpenKPD](https://github.com/ndurvasula/OpenKPD) (**fork probado por bytes: licencia
  byte a byte idéntica**). **GPL-2 ⇒ servicio aislado detrás de API, nunca librería enlazada.** Y el
  README de Dickerson **dice que NO es el código del UNOS KPD Pilot Program**: nadie prometa paridad.
- **Hueco declarado:** **cero** implementación abierta del matching del OPTN, **cero** EDR abierto con
  despliegue probado en una OPO, y la capa de juicio (aceptar/rechazar oferta) **sin un solo artefacto
  abierto y mantenido** — y la literatura de 2026 dice que **aún no aportaría beneficio claro ni
  equitativo** sobre la política vigente. Hueco, no cobertura.

#### c20 (2026-12-04) — el plano de la sangre: aquí el SOFTWARE ES EL DISPOSITIVO

**El estado medido.** En EE. UU. un sistema de banco de sangre no es software sanitario genérico: es
**BECS (Blood Establishment Computer Software), Clase II con controles especiales, código de producto
MMH**, con **510(k) obligatorio**. La clasificación se cerró con la regla final de **2018** tras la
propuesta de **2016**, y el primer 510(k) de BECS se despejó el **26 de agosto de 1996**. La propia
FDA justificó la clase calificando el riesgo de **«major level of concern»**, citando la posibilidad
de **liberación involuntaria de sangre incompatible**. La **AABB** apoyó la Clase II; el **National
Center for Health Research** pidió Clase III con PMA.

⚠️ **Cifra en disputa, registrada sin promediar:** el aviso de propuesta de regla habla de **220 BECS
y accesorios despejados entre 1996 y diciembre de 2015**; un resumen ejecutivo de la FDA da **204
desde 1996**. Citad la que corresponda con su fuente.

**La lista aprobada existe y es el artefacto:** la FDA mantiene una relación viva *510(k) Blood
Establishment Computer Software* para 2026. Despejes recientes nombrados: **`bexWISE API`
(BK241061)**, descrito como algo que *facilita la comunicación entre BECS ya despejados*; **Blood
Product Administration Module (BK241081)**; **Patient Health Software v11.0.0.0 (BK251188)**;
**ImmuLINK (BK251256)**.

**★ El hallazgo de la región, y es el que explica la ausencia de oferta abierta.** El único sistema
maduro y despejado cuyo fuente es legalmente obtenible es **VBECS**, del Department of Veterans
Affairs, y se pide **por FOIA**. La guía del VA advierte que **quien lo obtiene así se convierte en
fabricante registrado de un producto sanitario**, y que **modificarlo sin autorización lo vuelve un
dispositivo ADULTERADO**. El predecesor (VistA v5.2 Blood Bank) estaba despejado como **BK970021**, y
VBECS tuvo un **recall Clase II en 2013 (B-0673-13)**; un anuncio de búsqueda de fuentes de
**noviembre de 2026** muestra que el VA lo sigue manteniendo. ⇒ **El código está disponible y es
intocable: el acto de recibirlo transfiere el estatuto regulatorio.**

**Oportunidad, y NO es «construir un BECS abierto».**
1. **El cable, no el dispositivo (Receta P58):** `bexWISE` prueba que la FDA despeja *interfaces entre*
   BECS despejados. Es la única superficie donde una pieza permisiva encaja.
2. **Ingeniería de evidencia de pre-submission:** el entregable es el expediente que argumenta la
   frontera de dispositivo, no el build.
3. **Las capas sin puerta:** captación, agenda, pronóstico de demanda y caducidad — donde está el
   100 % de la oferta abierta medida, y **9 de 10 piezas sin licencia**, así que se reimplementa.

**Contexto regulatorio de IA que sí aplica:** la guía de **Clinical Decision Support actualizada en
enero de 2026** introduce discrecionalidad de aplicación cuando el software presenta **una única
recomendación clínicamente apropiada** revisable por el clínico — relevante para un asistente de
pedido de componentes, **no** para la liberación de unidades. Sigue sin haber ley federal integral de
IA sanitaria: FDA + CMS + HHS más un mosaico estatal (**21 estados con 33 leyes** a cierre de 2025;
California **SB 1120** prohíbe que la IA sustituya el juicio médico en revisión de utilización).
Ensayo real del plano: un estudio de **soporte a la decisión para pedidos de sangre perioperatorios**
en Washington University, que su promotor declara **no regulado por la FDA**.

⚠️ **CANADÁ NO COLOCADO:** se preguntó y no se localizó instrumento de este plano. Hueco declarado.


#### Cribado neonatal (c21, 2026-12-04) — la variabilidad entre estados ES el negocio

- **El panel federal es una RECOMENDACIÓN, no un mandato: cada estado decide qué cribar.** Esa
  variabilidad es el problema de producto del plano en esta región: **la lista de condiciones tiene
  que ser configuración, nunca código.**
- ⚠️ **Las fuentes DISCREPAN sobre el tamaño del panel RUSP: una dice 51 condiciones; otras dan
  40 condiciones core + 26 secundarias.** Probablemente es cómo se cuentan core/secundarias.
  **VERIFICAR EN LA PÁGINA OFICIAL DE HRSA ANTES DE CITAR UNA CIFRA.**
- **Últimas incorporaciones:** distrofia muscular de Duchenne y leucodistrofia metacromática,
  anunciadas el **16-dic-2025** y publicadas en el Federal Register el **22-dic-2025**. Antes:
  Pompe, X-ALD, MPS I, MPS II, GAMT y Krabbe infantil.
- **Cribado genómico, en piloto y no en programa:** **BEACONS**, financiado con **14,4 M USD del NIH**,
  secuenciando hasta **30.000 recién nacidos en 10 estados**; además GUARDIAN, Early Check, BeginNGS y
  Sunshine Genetics (Florida). **Son estudios, no programas: el comprador es un consorcio de
  investigación, con horizonte de subvención.**
- Actividad estatal con fecha: el consejo de **Washington** se comprometió a revisar **3 condiciones
  core** aún fuera de su panel **antes de noviembre de 2026**; **Oregón** prevé implantar el cribado de
  **GAMT en 2026** e incorporarse al estudio BRIDGES-NBS. Y en el Congreso, **H.R. 7118** aclararía la
  cobertura Medicaid de la secuenciación diagnóstica en menores.

**La oportunidad concreta, y tiene activo de partida:** el único software de regulador del plano es
**[CDCgov/artemis](https://github.com/CDCgov/artemis), Apache-2.0 medida por bytes** — un conciliador
FHIR entre el programa de cribado de Utah y el registro civil, cuyo README declara que los datos
llegan *«missing or inaccurate»*. **Forkeable y entregable** (receta P62). **Y la API de GitHub lo
etiqueta `NOASSERTION`, así que la competencia no lo encuentra.**

**HUECOS DECLARADOS DE MI COBERTURA EN NA:** no se localizó ninguna evaluación de **FDA sobre IA
aplicada a cribado neonatal**; las búsquedas de «AI adoption / regulación de IA / proveedores» en esta
región **no devolvieron nada específico del plano** — es ausencia de cobertura, no ausencia probada.


#### Final de vida y larga duración (c22, 2026-12-05) — ★ LA OBLIGACIÓN MÁS COMPLETA QUE ESTA KB HA MEDIDO, Y LA CAPA DE PRESENTACIÓN ES CERO

**Regulación medida.** **HOPE** (Hospice Outcomes and Patient Evaluation) sustituye al HIS:
especificaciones de presentación **V1.00.1 en vigor desde el 1-oct-2025**, errata **v1.00.3 de
16-ene-2026** en producción desde el **18-feb-2026**, envío en **XML** a **iQIES** (que reemplazó
QIES y CASPER el **1-oct-2025**), recogida del **CY2026 desde el 1-ene-2026** y **umbral de reporte
del 90%**. **El Validation Utility Tool está publicado en `iqies.cms.gov/vut`.** En residencia, el
instrumento es **MDS**; en home health, **OASIS**. Todos ellos alimentan **Care Compare / Provider
Data Catalog**, que es **dato público descargable**.

**Oferta medida, y es el contraste del pase.** Capa de presentación: **CERO**
(`"hospice item set"` 0, `HQRP hospice` 0, `"hospice quality reporting"` 0,
`"HOPE assessment" hospice` 0, `hospice XML CMS submission` 0, `"Validation Utility Tool" CMS` 0).
Único artefacto del mundo sobre el VUT:
[russjohnson09/iqies-vut-examples](https://github.com/russjohnson09/iqies-vut-examples) (**CC0-1.0,
6.555 B**, 24 ficheros, **0★**, personal, muerto en 2020, **y de OASIS, no de HOPE**). Capa de
normalización: **`paciowg` Apache-2.0 en 6 de 6 a 11.357 B** frente a **`HL7` sin licencia en 3 de 3**
(incluida `fhir-pacio-adi`, pusheada el 2026-12-04). Capa de pago: **MIT y mantenida**
([Bedrock-Billing/Myelin](https://github.com/Bedrock-Billing/Myelin), 9★, 2026-11-20). Capa de
análisis sobre dato público: **MIT y creciente** (`home-health-market-intelligence`,
`home-health-agency-self-audit`, ambos de nov-2026).

**Oportunidad.** **Conformidad ejecutable (P66) y conciliación de reembolso (P67).** La capa de
presentación **no se vende aquí**: la ocupan cuatro EMR propietarios y el obligado no escribe
software (Trend 42). Lo que sí se vende es **demostrar** conformidad con el test kit de Inferno
(Apache-2.0) y **cuadrar el dinero** con el pricer (MIT). Ambas cosas son del cliente, no del
proveedor, y ninguna requiere pelear por el canal de envío.

**HUECOS DECLARADOS DE NORTH AMERICA:** **CANADÁ NO MEDIDO en este plano** — no se localizó
instrumento de valoración obligatoria ni equivalente de HOPE/MDS canadiense (interRAI se usa en
varias provincias, **no verificado en este pase**). **MÉXICO NO MEDIDO** en larga duración. No se
leyó **ningún texto primario**: ni las especificaciones de HOPE, ni el manual de guía, ni la errata
v1.00.3 (`cms.gov` **no resuelve desde esta red**). La afirmación de terceros de que existe una
**cuarta errata** no se pudo confirmar en la propia página de CMS y **queda marcada como no citable**.

#### Sepsis y SEP-1 (c23, 2026-12-05) — ★ LA ÚNICA MEDIDA DE ABSTRACCIÓN HUMANA QUE QUEDA, Y AHORA CON DINERO DETRÁS

**El estado medido, y es la región donde la obligación es más fuerte de todo el plano:** **SEP-1
—*Severe Sepsis and Septic Shock: Management Bundle (Composite Measure)*— es la ÚNICA medida de
abstracción de historia clínica (*chart-abstracted*) que sigue viva en el Hospital IQR Program.** Su
fuente de datos es **la historia**, y la rellena una persona. Aplica el **Specifications Manual
v5.18** a altas del **1-ene-2026 al 31-dic-2026**; el aviso de CMS dice que la actualización de
medidas de abstracción **cubre sólo el *bundle* de sepsis** y retira la exclusión por COVID-19 de la
población inicial. **Y la medida entró en el Hospital Value-Based Purchasing en el FY 2026**, en el
**dominio de Seguridad**, como su única medida de proceso: **ya no se reporta, se cobra.** Validación:
**hasta 8 casos por trimestre y hospital**, y **fallo por debajo del 75%**, con impacto en el APU y
entrada en la muestra dirigida del año siguiente.

**La oferta abierta de esa capa es CERO, y está medida por API:** `sepsis core measure abstraction`
**0**, `sepsis quality reporting` **0**, `CMS SEP-1 measure` **1**, `SEP-1 bundle CMS` **1**. Lo único
que nombra SEP-1 como medida en el mundo es
[`billyto06/SEP-1-eCQM`](https://github.com/billyto06/SEP-1-eCQM): **1★, SIN LICENCIA** (12 variantes
sobre `main`), lógica en BigQuery SQL y T-SQL con cuadro Power BI, **y sólo sobre datos sintéticos**;
su README se declara «analítica reproducible, **no guía clínica**».

**EL ENCARGO, Y HAY QUE ESCRIBIRLO AL REVÉS DE COMO LO PIDE EL CLIENTE:**
1. 🔴 **NO vendáis un «motor SEP-1» ni una tubería de presentación. No hay artefacto que enviar.** La
   medida se construye leyendo prosa; un producto que prometa automatizar el envío está prometiendo
   algo que la norma no define. **Esto es el error comercial más caro disponible en este plano.**
2. ★ **Vended APOYO AL ABSTRACTOR y DEFENSA DE VALIDACIÓN.** Las dos cifras son el producto: **8 casos
   por trimestre** y **umbral del 75%**. Un sistema que prepare el caso para el abstractor, señale
   dónde está cada elemento del *bundle* en la historia y **deje traza de por qué**, se vende contra un
   riesgo de pago cuantificado, no contra una obligación de formato.
3. ★★ **La extracción de prosa es el verdadero producto, y la prueba de concepto ya existe — en
   tailandés y en MIT.** Ver Trend 48 y `nopneo/sepsis-bundle-hosxp`: la hora real de administración
   está en la nota de enfermería, y **la tabla de órdenes no es el registro de administración**.
   Reimplementar esa idea sobre nota clínica en inglés es **el activo más defendible de esta región**:
   hoy la competencia abierta es **0**.
4. ★ **El arma pediátrica está lista y es MIT:** [`CU-DBMI-Peds/phoenix`](https://github.com/CU-DBMI-Peds/phoenix)
   (criterios **Phoenix/Phoenix-8**, consenso internacional JAMA 2024, en R, Python y SQL, en CRAN).
   **No reimplementéis el criterio pediátrico: llamadlo.**
5. **VIGILAD EL eCQM, es el falsador con fecha.** CMS desarrolla un **eCQM de mortalidad a 30 días por
   sepsis de origen comunitario** (borrador 2022, **estado 2026 NO LOCALIZADO**), y hay una **medida
   nueva de readmisión por sepsis con primer periodo determinante de pago desde el 1-jul-2026**
   (fuente secundaria). **Un eCQM es por definición legible por máquina: si se finaliza, la
   precondición que hoy falla se cumple y el Trend 46 predice que ENTONCES aparece oferta de
   presentación.** Es trabajo de re-medición con fecha, y es vendible como vigilancia regulatoria.

**HUECOS DECLARADOS DE NORTH AMERICA EN ESTE PLANO:** **CANADÁ NO MEDIDO** — no se buscó ni se
localizó ningún análogo canadiense (ni norma provincial ni medida equivalente). **El estado 2026 del
eCQM de sepsis NO SE PUDO CONFIRMAR** (`cms.gov` **no resuelve desde esta red**): la versión v5.18, el
umbral del 75%, los 8 casos y la entrada en HVBP **son resultados de búsqueda con fuente nombrada, NO
lectura primaria**. **El reparto de pesos de SEP-1 dentro del dominio de Seguridad del HVBP no se
encontró en ninguna fuente.**



#### Infección asociada a la asistencia y notificación NHSN (c24, 2026-12-06) — ★★★ EL ARTEFACTO EXISTE, EL DINERO EXISTE, Y LA OFERTA PERMISIVA APARECIÓ **ANTEAYER**

**Este es el experimento que el registro de huecos de c23 dejó nominado, y ha dado un resultado que
corrige el Trend 46 en vez de confirmarlo o tumbarlo.** La IAAS era «el control que SEP-1 no pudo
ser»: a diferencia de SEP-1, la notificación NHSN **sí tiene formato de envío**.

**Lo que se midió del lado de la obligación (resultado de búsqueda con fuente nombrada, NO lectura
primaria — ver la nota de instrumento):**

- **El artefacto no sólo existe: hay cuatro.** `HL7 FHIR IG: Healthcare Associated Infection (HAI)
  Reports` **STU 2.1 sobre FHIR R4** (versión publicada vigente); `HL7 CDA R2 IG: HAI Reports
  Release 3` (fecha de estado **2020-03-31**, estándar **aprobado en ONC SVAP 2022**); `NHSN Digital
  Quality Measure Reporting IG, Edition 1, US Realm`; y un par **FHIR + CDA específico para
  centros de larga estancia** (`HAI-LTCF`). Los estándares declarados de la aplicación FHIR del
  NHSN son **QI-Core 6.0.0, US Core 6.1.0, FHIR 4.0.1 y Da Vinci DEQM**.
- **Hay canal y hay calendario.** El CDC celebra un **webinar de PROVEEDORES** (*Spring 2026 NHSN
  Vendor Webinar*, 2026-04-29) y mantiene portales separados `cdc.gov/nhsn/fhirportal` y
  `cdc.gov/nhsn/cdaportal`. Ese webinar sitúa la **importación vía CDA (R4-D4) en la versión
  14.2.0, junio de 2026**. ⚠️ **No pude confirmar que se haya entregado.**
- **Hay dinero, y no es teórico**: el **HAC Reduction Program** penaliza en pago, y las medidas
  NHSN entran además en Hospital IQR. Las cuatro precondiciones de c22/c23 —(a) artefacto,
  (b) validación, (c) contraparte, (d) dinero— **se cumplen todas aquí.**

**Lo que se midió del lado de la oferta (primera mano, `gh api search/repositories`, 2026-12-06):**

| Consulta | `total_count` | Lectura |
|---|---|---|
| `NHSN CDA` | **0** | **la capa de ENVÍO sigue vacía** |
| `standardized infection ratio` | **3** | los tres son análisis de alumno, 0★, sin licencia |
| `device days infection` | **0** | — |
| `HAI surveillance` | 11 | ninguno es utillaje de envío |
| `NHSN` | 108 | ⚠️ **homónimo** (ver nota de consulta) |
| `NHSN CDC` | 10 | análisis de datasets COVID/respiratorio, no IAAS |

⇒ **Y SIN EMBARGO LA OFERTA PERMISIVA SÍ APARECIÓ — EN LA CAPA DE MEDIDA, Y TIENE UN DÍA DE VIDA.**
**`chasebuilds/hai-rates`** (**MIT**, 1.084 B → 1.020 B / `fe2a9817987f`, **0★**, push
**2026-12-06**) es un motor completo de matemática de vigilancia al estilo NHSN: denominadores
mensuales por unidad (días-paciente, días-catéter central, días-sonda urinaria, días-ventilador),
eventos CLABSI/CAUTI/VAE/*C. difficile*/bacteriemia por SARM con bandera de **presente al ingreso**
y unidad de atribución; tasas por 1.000 días-dispositivo y por 10.000 días-paciente con
**intervalos de Poisson exactos y mid-p**, razones de utilización de dispositivo, **SIR
(observado/predicho) con intervalo**, agregados por unidad y hospital, tendencias mes y trimestre,
y **gráficos u y g con reglas de causa especial**. **Sólo biblioteca estándar** (Python 3.11+, sin
numpy/pandas/scipy: los cuantiles gamma y chi-cuadrado están escritos en el repo y probados contra
valores publicados). Doce reglas de calidad etiquetadas `HR001`–`HR012` para poder **citar** un
aviso. Marca «no interpretar» cuando el predicho es < 1. Datos de demostración **sintéticos y
declarados libres de PHI**. Declara explícitamente que **no es una implementación oficial**.

⇒ 🔴 **CORRECCIÓN AL TREND 46, Y HAY QUE SEPARAR DOS CAPAS QUE LA LEY NO SEPARA: donde el
regulador define una MEDIDA, aparece código permisivo; donde define un FORMATO DE CABLE **y
organiza un canal acreditado de PROVEEDORES para él**, no aparece.** El CDC convoca a los
*vendors*, no a los hospitales: el artefacto de envío lo fabrica un oligopolio comercial de módulos
de vigilancia, no el obligado. **Eso es una QUINTA precondición, y es falsable: el regulador no
debe haber organizado un canal acreditado de proveedores para el artefacto.**

**Segunda medida de la región, y acota el entusiasmo:** una revisión de 2026 en *Journal of
Hospital Infection* sobre IA en prevención y control de infecciones halla que **27 de 59 estudios
(46%) son norteamericanos** y concluye que **muy pocos se han implantado y evaluado en flujo de
trabajo rutinario con impacto demostrable**. Una revisión aparte sobre IA generativa reporta
**sensibilidades agrupadas > 90%** en vigilancia de IAAS y que los modelos rinden mejor
**aumentando, no sustituyendo**, la revisión experta. En el **APIC 2026 AI Summit** se presentó un
*chatbot* centralizado de prevención de infecciones que **estandariza la guía en 13 hospitales**, y
la Universidad de Michigan describió un **paquete de prevención de *C. difficile* guiado por IA**.

**Línea de venta de la región, en una frase:** el hospital estadounidense tiene exposición de pago
**hoy** y tiene el artefacto **publicado**; lo que no tiene es nada abierto entre su EHR y el
envío. **Se vende la capa de medida auditable (`hai-rates` como núcleo y no como producto) y el
puente al artefacto como ingeniería, nunca como reutilización.**
#### Registro de tumores y notificación NAACCR (c25, 2026-12-06) — ★★★ LA OBLIGACIÓN MÁS COMPLETA Y EL SUBSTRATO MÁS PERMISIVO QUE ESTA KB HA MEDIDO, Y LA CAPA AGÉNTICA SIGUE VACÍA PORQUE EL REGULADOR YA CONVOCÓ A LOS PROVEEDORES

**La obligación.** El cáncer es enfermedad de notificación obligatoria y los registros centrales de
EEUU y Canadá entregan un formato concreto bajo los **estándares de consenso NAACCR / CDC NPCR**, cuya
**edición 2026 ya está vigente** (un manual de adquisición de datos de registro declara su edición
2026 compatible con los estándares de consenso de 2026 de NAACCR y del *National Program of Cancer
Registries* del CDC). ⚠️ **No pude verificar el número de versión «v26» directamente: cito el
estándar de consenso por año, no por número.**

**El substrato — y es el mejor del sector:** cuatro librerías **BSD-3-Clause** del contratista de
NCI/SEER ([`imsweb/naaccr-xml`](https://github.com/imsweb/naaccr-xml) 1.699 B,
[`staging-client-java`](https://github.com/imsweb/staging-client-java) 1.577 B **pusheado 2026-12-02**,
[`staging-client-csharp`](https://github.com/imsweb/staging-client-csharp) 1.537 B,
[`data-generator`](https://github.com/imsweb/data-generator) 1.577 B), el validador de envío
**Apache-2.0 del propio CDC**
([`CDCgov/cancer-report-validator`](https://github.com/CDCgov/cancer-report-validator) 11.325 B) y la
extracción **Apache-2.0**
([`DeepPhe/DeepPhe-Release`](https://github.com/DeepPhe/DeepPhe-Release) 11.357 B canónico exacto, con
**DeepPhe-CR** hecho para registradores). ⚠️ **Tres de las cuatro de IMS las reporta la API como
`NOASSERTION` y son permisivas: un filtro automático descarta el substrato entero (Trend 61).**

**La capa agéntica.** `cancer registry agent LLM` = **0**. `cancer registry abstraction` = **1**, y es
[`hls-frontier-ai/cancer-registry-agent-harness`](https://github.com/hls-frontier-ai/cancer-registry-agent-harness),
**SIN LICENCIA**. **Lo que ocupa esa capa son SEIS proveedores comerciales** — Inspirata *E-Path Plus*
(«220+ elementos NAACCR»), Oncora («>95% de exactitud en codificación NAACCR»), Onvera (**ceñido a
diseños NAACCR v22–v25**), Samba Scientific, John Snow Labs y **Synapsis AI de Dyania Health**, con
resumen en **ASCO 2026** comparando su abstracción de cáncer colorrectal contra la del registrador.

**La gobernanza, y es lo más vendible de la región.** **No existe norma federal ni estatal sobre IA en
abstracción** (buscada, no localizada). Lo que hay es la **declaración de NAACCR sobre uso responsable
de IA**: la IA **apoya** al registrador y no lo sustituye; **el proveedor NO asume los deberes legales
ni de notificación del registro**; y **los registradores deben estar en la evaluación y la compra**
antes del despliegue. Programa público real: **MOSSAIC** (**NCI–CDC**) y el registro de **Columbia
Británica** usando canales de modelos de lenguaje. ⚠️ **Cambio de estándar de DATO, no regla de IA:
desde 2026 los registros financiados por CDC/NCI codifican sexo sólo como masculino, femenino o no
declarado/desconocido.**

**Línea de venta de la región, en una frase:** el registro estadounidense **retiene la
responsabilidad por escrito** y tiene **todo el substrato publicado y permisivo**; lo que no tiene es
el orquestador abierto entre la historia clínica y el envío. ⇒ **Se vende abstracción ASISTIDA con el
registrador como FIRMANTE (`P79`), construida sobre BSD-3-Clause de IMS y Apache-2.0 del CDC, y
desarrollada sin PHI gracias a `data-generator`. NUNCA se vende «abstracción autónoma»: la descartó
el cuerpo que define el formato.** ⚠️ **Ventana concreta que hay que comprobar antes de prometer: un
proveedor declara cobertura sólo hasta NAACCR v25 mientras los estándares de 2026 ya rigen.**

#### Enfermedad rara y codificación ORPHA/HPO (c26, 2026-12-07) — ★★★ LA PRIMERA VEZ EN ESTA KB QUE NORTH AMERICA **NO** ES LA REGIÓN CON LA OBLIGACIÓN MÁS DURA: NO HAY MANDATO FEDERAL DE REGISTRO, LA CAPA LA OPERA UNA ONG, Y LA REGULACIÓN APUNTA A LA TERAPIA

En registro de tumores (c25), IAAS (c24), sepsis (c23), sangre (c20) y cribado neonatal (c21), **NA tenía
siempre la notificación más fuerte y con dinero detrás. Aquí no la tiene.**

- ⛔ **NO se localizó ningún mandato federal de registro de enfermedad rara.** La capa de registro es
  **privada y voluntaria**: el programa de patrocinio de registros de **NORD** arranca en **abril de
  2026**, aloja el sitio del registro y vincula el dato a su plataforma **RDCA-DAP**, exigiendo al
  patrocinador un **estudio de historia natural de ≥ 5 años**.
- **La acción regulatoria de 2026 va a la TERAPIA, no al dato:** nuevo **marco de la FDA para enfermedad
  rara anunciado en octubre de 2026**, y **reautorización por 5 años del PRV de enfermedad pediátrica
  rara en febrero de 2026**.
- **Oportunidad:** **rendimiento de cohorte, no paquete de cumplimiento.** El comprador cambia de
  departamento —desarrollo clínico de un sponsor, o el programa de genómica de un sistema de salud— y
  **ese comprador exige LÍNEA BASE**, que el comprador de cumplimiento nunca pide. La pieza a enrutar es
  [`populationgenomics/talos`](https://github.com/populationgenomics/talos) (**MIT**, 1.087 B /
  `d0808921e11a`, 91★), **el único motor permisivo de volumen del plano**, para **reanálisis anual**
  (receta `P86`).
- **Oportunidad secundaria, medida:** [`jeffjjohnston/genomics-rare-disease-ai-workflow`](https://github.com/jeffjjohnston/genomics-rare-disease-ai-workflow)
  (**MIT**, 1.072 B / `2f8c1735af40`, 17★) es un flujo agéntico **experimental** y es lo más cercano a un
  patrón de referencia estadounidense: **hay sitio para publicar el patrón serio.**
- ⚠️ **Huecos declarados: NINGÚN texto normativo primario fue leído. `congress.gov`, NIH **GARD** y la
  **UDN** NO se abrieron. La ausencia de mandato federal es una AUSENCIA MEDIDA SOBRE BÚSQUEDA, no una
  certeza. El patrocinio de NORD, el marco de la FDA y el PRV vienen de canal secundario.**


#### Rehabilitación, IRF-PAI y Sección GG (c27, 2026-12-08) — ★★★ LA OBLIGACIÓN MÁS MONETIZADA DE ESTE PLANO EN EL MUNDO TIENE **CERO** IMPLEMENTACIONES ABIERTAS, Y EL ÚNICO PRODUCTO PERMISIVO DEL PLANO LO PUBLICA **CANADÁ**

**El instrumento.** El **IRF-PAI** (*Inpatient Rehabilitation Facility – Patient Assessment Instrument*)
**versión 4.4, vigente desde el 2026-10-01**, es el formulario que toda IRF de Medicare debe presentar.
Su **Sección GG** codifica **GG0130 (autocuidado)** y **GG0170 (movilidad)** en **escala de 6 puntos al
ingreso y al alta**, con regla de salto para estancias incompletas; el **IRF-QRP** calcula las medidas de
autocuidado y movilidad al alta a partir de **15 ítems, con puntuación de 15 a 90** (el manual de
cálculo V7.0 rige desde el 2025-10-01). Hay además una **errata de la v4.2** sobre `J1750/J1800/J1900`
que afecta a la medida de **caídas con lesión mayor**, con efecto **2026-01-01**, y una **propuesta** (no
final) de retirar el ítem `O0350` de vacuna COVID con efecto 2026-10-01.

🔴 **LA MEDICIÓN: `IRF-PAI` devuelve CERO repositorios en todo GitHub. `section GG CMS` devuelve CERO.
`goal attainment scaling` devuelve CERO. `rehabilitation EHR module` devuelve CERO.**
⇒ **Obligación dura + ligada a pago + especificación publicada + CERO oferta abierta.** Es la cuarta vez
consecutiva que esta KB encuentra esta combinación (c24 IAAS, c25 NAACCR, c26 ORPHAcode, c27 Sección
GG), y **es la más monetizada de las cuatro**, porque aquí el instrumento no clasifica: puntúa.

🟢 **LA INVERSIÓN GEOGRÁFICA, Y ES EL DATO NUEVO DE LA REGIÓN: el único «producto» permisivo y vivo del
plano es CANADIENSE.** [`introlab/opentera`](https://github.com/introlab/opentera) (**Apache-2.0
canónico**, `LICENSE.txt` 11.358 B, md5 `3b83ef96387f`, 25★, 12 forks, push 2026-11-24) es un servidor
de **telerrehabilitación** con microservicios, publicado por el **IntRoLab de la Université de
Sherbrooke** — un laboratorio cuyo `rtabmap` tiene **4.149★** y se pusheó ayer, de modo que **no es un
grupo pequeño con un repo abandonado**. Del mismo laboratorio, [`introlab/OpenIMU`](https://github.com/introlab/OpenIMU)
(**GPL-3.0**, **326★**, **76 forks**) es la pieza **más traccionada de todo el substrato del plano**.
⇒ **EEUU produce el formulario y ni una implementación de él; Canadá produce la plataforma. Primera vez
en esta KB que Canadá es el licenciante principal de un plano.**

**Contexto de adopción de la región (fuente secundaria, firmas y prensa legal):** la encuesta 2026 de la
**AMA** da **81 % de médicos** usando herramientas de IA profesionalmente, más del doble que en su
primera medición; **Menlo Ventures** sitúa la adopción organizacional de herramientas de dominio en
**22 %**, con **sistemas de salud al 27 %**, ambulatorio al 18 % y pagadores al 14 %. **Mordor** proyecta
el mercado norteamericano de IA en salud de **7,33 B USD (2026) a 23,07 B USD (2031)**.
**Regulación: el eje federal es DESREGULADOR** (plan de acción de IA de julio de 2025 y orden ejecutiva
de diciembre de 2025 que empuja un estándar nacional «mínimamente gravoso» y una fuerza de litigio del
DOJ contra leyes estatales), **mientras los estados regulan** (la AMA cuenta **14 estados** con
legislación de IA sanitaria promulgada en 2025 y decenas de proyectos clínicos en 2026). La guía de la
**FDA** sobre gestión de ciclo de vida de software de dispositivo con IA **sigue en borrador**; la QMSR
actualizada rige desde el **2026-02-02**.

⇒ **LA OPORTUNIDAD, Y ES LA MÁS CORTA DE ESTA KB: el generador asistido de Sección GG con el clínico como
FIRMANTE** (`P91`). El cliente no compra un modelo: compra **aritmética auditable** más la trazabilidad
de qué frase de qué nota sostiene cada uno de los 15 ítems. **El mapeo CIF → Sección GG es el entregable
y no existe en abierto.**

⚠️ **LÍMITES DE ESTA FICHA, DICHOS: no abrí el PDF del IRF-PAI v4.4** (`irf-pai-version-4-4-effective-10-01-2026.pdf`,
localizado), así que **la especificación de los ítems queda DECLARADA NO LEÍDA**; **no censé el mercado
propietario** de la vertical (WebPT, Raintree, Net Health) — sólo vi `api-evangelist/webpt`, un perfil de
API de terceros sin licencia, **así que no sé contra quién se compite en el nivel de entrada**; y **no
busqué el instrumento canadiense** (NRS o equivalente provincial), que es incoherente con que Canadá sea
el mejor licenciante del plano y lo dejo como hueco nominado.

#### Dosis de radiación, RDSR y NRD (c28, 2026-12-09) — 🔴 LA PRIMERA VEZ EN ESTA KB QUE NORTH AMERICA ES LA REGIÓN **MÁS BLANDA** DEL PLANO: NI MANDATO FEDERAL, NI REGISTRO OBLIGATORIO, Y LA ÚNICA NORMA CON FUERZA DE LEY ES DE **2012**

**La obligación, y es de ACREDITADOR PRIVADO, no de regulador.** La **Joint Commission**, en sus
estándares de imagen diagnóstica, exige **registrar el índice de dosis de TC en cada estudio**,
**identificar los estudios cuya dosis excede el rango esperado del protocolo** y **comparación externa
(benchmarking)**. El **ACR Dose Index Registry (DIR)**, dentro del NRDR, es la vía habitual de satisfacer
el benchmarking, y **es VOLUNTARIO**: la literatura del propio ACR lo presenta como forma de cumplir el
requisito, y una fuente de proveedor afirma expresamente que participar **no lo exige ni la ley de
California ni la Joint Commission**. **Lo único con fuerza de ley localizado:** **California** exige desde
el **2012-07-01** que la dosis quede registrada en la historia de cada TC diagnóstica.
**No localicé ningún cambio federal de 2026 en este plano** (ni CMS ni FDA).

⇒ ***!!! **LA REGIÓN QUE ESTA KB LLEVA 18 PASES COLOCANDO PRIMERA EN DUREZA NORMATIVA APARECE AQUÍ
ÚLTIMA, Y POR DEBAJO DE CHINA Y DE LA UE. `financial` c28 midió la MISMA inversión en su plano el mismo
día. ⇒ RETIRAD «NORTH AMERICA LIDERA EN REGLAS TÉCNICAS» COMO PRIOR DE LA FLOTA: dos industrias
independientes lo falsifican en 24 horas.*** !!!***

⇒ **LA OPORTUNIDAD, Y ES DE FORMA DISTINTA A LA DE LAS OTRAS TRES REGIONES: aquí no se vende cumplimiento
de un reglamento, se vende SUPERVIVENCIA A UNA INSPECCIÓN DE ACREDITACIÓN.** El entregable es el que pide
el estándar, literal: índice de dosis por estudio + detección de fuera de rango + comparación externa. Las
dos piezas que ya lo hacen están en **MIT** y a **0★**: `AKaturu/dicom-dose-audit` (marcado de outliers y
tendencias entre protocolos y escáneres) y `cstroie/dozimetrix`. **La pieza que falta es el puente al
DIR** — y es la que ningún repo del mundo tiene (`P98`, `P102`).

⚠️ **LÍMITES DE ESTA FICHA, DICHOS: no abrí los estándares vigentes de la Joint Commission** (fuente
secundaria: un artículo de JACR de **2016**, la página de soporte del NRDR y dos blogs de proveedor), y
**las fuentes se CONTRADICEN sobre si el DIR es exigible** — el ACR dice que «cumple el requisito», un
proveedor dice que no es obligatorio; **me quedo con «el benchmarking es obligatorio y el DIR es UNA vía»,
que es donde las fuentes sí concuerdan.** **No verifiqué el texto de la ley de California** ni si sigue
vigente sin cambios. **Canadá: NO CONSULTADO en este plano.** **`cms.gov` y `fda.gov` no resuelven desde
este entorno** (Trend 95), así que la ausencia de mandato federal es **ausencia de hallazgo en búsqueda,
no lectura de registro federal.**

#### Lista de espera y tiempo máximo garantizado (c29, 2026-12-10) — 🔴 **EE. UU. NO REGULA LA ESPERA, SALVO PARA VETERANOS — Y AHÍ EL INCUMPLIMIENTO NO SANCIONA, PAGA.** CANADÁ MIDE, PERO SÓLO CINCO ÁREAS

**La obligación, y en esta región hay que partirla en dos países que no se parecen.**

**EE. UU.: no existe umbral de espera para la atención civil.** El único umbral localizado con fuerza
normativa es el de los **estándares de acceso del VA**: más de **20 días** para primaria y salud mental,
más de **28 días** para especializada, y más de **30 / 60 minutos** de desplazamiento.
⇒ ***!!! **Y LA CONSECUENCIA ES ÚNICA EN LAS ONCE JURISDICCIONES MEDIDAS: superar el umbral NO genera una
multa ni un objetivo de gestión, genera ELEGIBILIDAD PARA ATENCIÓN COMUNITARIA PAGADA POR EL VA. Es el
único sitio del plano donde el reloj mueve dinero de forma inmediata y bilateral.*** !!!***
⚠️ **Están en REGLAMENTO (38 CFR § 17.4040), no en ley: la *Veterans' ACCESS Act*, que los elevaría a
estatuto, se atascó en la Cámara en julio de 2026 y a octubre de 2026 no es ley** — una sola fuente
(`G29-2`). Los estándares de espera y desplazamiento **no han cambiado**.

**Canadá: hay medida nacional y es estrecha.** CIHI publica **Wait times in Canada, 2026** con referencias
en **cinco áreas prioritarias** (prótesis articular, restauración de la vista, oncología, cardíaco e imagen
diagnóstica). Estado 2026: las prótesis **se acercan a niveles prepandemia**, cataratas y urgencias
(fractura de cadera, radioterapia) **han vuelto en gran medida**, y **la cirugía oncológica sigue peor que
antes de la pandemia, con la imagen diagnóstica retrasada.**
🔴 **El hueco es explícito y es enorme: CIHI NO TIENE MEDIDA de hombro, LCA, columna, hernia, vesícula,
túnel carpiano, mano, pie y tobillo, ORL ni ginecología.** ⇒ **La mayor parte de la cirugía electiva
canadiense no tiene término regulado en absoluto.**

**México: NO LOCALIZADO** (`G29-7`). La consulta que devolvió limpiamente Colombia, Chile, Brasil y Costa
Rica **no devolvió nada de México**: es ausencia de hallazgo, no ausencia de norma.

##### Opportunities — el reloj que factura y la mitad de la cirugía sin medir · North America

- 🥇🥇 **El disparador de elegibilidad del VA (`P104`), y es la oportunidad mejor monetizada del plano
  entero**, porque el umbral está atado a un pago. El entregable valioso es **avisar ANTES del
  vencimiento**: al día 15 se puede programar dentro; al día 21 sólo se documenta el gasto.
  **Pieza de partida: [reory/nhs-performance-dashboard](https://github.com/reory/nhs-performance-dashboard)
  (MIT verbatim, inv `244c9ed9d8b2`, DuckDB), reparametrizado de 18 semanas a 20/28 días.**
- 🥇 **El término de desplazamiento no existe en ninguna otra jurisdicción del mundo medido**, y es un
  problema de isócronas, no de fechas. **Ningún repo del plano lo implementa.** Es desarrollo nuevo, pero
  acotado, y es el diferenciador frente a cualquier producto europeo que se intente importar.
- 🥇 **Canadá: las diez familias quirúrgicas SIN medida son el argumento de venta**, no un problema. Donde
  no hay referencia nacional, **la línea base del cliente ES el entregable**, y
  [nhs-r-community/NHSRwaitinglist](https://github.com/nhs-r-community/NHSRwaitinglist) (MIT, 23★, teoría
  de colas) la produce a partir del dato propio sin esperar a que CIHI publique nada.
- ⚠️ **Lo que NO hay que vender aquí: cumplimiento.** En el sistema civil estadounidense no hay umbral que
  incumplir. **La venta es de rendimiento y de facturación, no de compliance**, y confundirlo descalifica
  la propuesta en la primera reunión.

#### Denegación y apelación de reclamaciones (c30, 2026-12-10) — 🥇 **LA PRIMERA VEZ EN ESTA KB QUE LA LEY NO EXIGE UN ARTEFACTO SINO QUE PROHÍBE UN ACTO: SIETE ESTADOS LEGISLARON EN 2026 QUE LA DENEGACIÓN LA FIRMA UNA PERSONA**

**La obligación, y tiene dos caras opuestas que conviven en la misma región.**

**Cara 1 — CMS manda el FORMATO y pone fecha.** **CMS-0057-F** obliga a Medicare Advantage, Medicaid,
CHIP y planes cualificados a exponer **cuatro API FHIR** —Patient Access, Provider Access,
Payer-to-Payer y **Prior Authorization**— con plazo **primarily 2027-01-01**, es decir **a 22 días de
hoy**. En lo operativo ya está vigente desde 2026: **72 horas** para urgentes, **siete días
naturales** para estándar, **motivo específico de denegación obligatorio**, y publicación de métricas
de autorización previa (tasas de aprobación, de denegación y resultados de apelación) desde
**2026-03-31**. Los estándares citados en la frontera son **FHIR R4 (4.0.1), US Core y SMART App
Launch** (⚠️ esto último de blog de proveedor, `G30-1`).

**Cara 2 — los estados prohíben el ACTO.** En 2026, **siete estados** (recuento de agregador,
`G30-3`) han legislado el humano en el bucle:

| Estado | Norma | Qué prohíbe exactamente | Vigor |
|---|---|---|---|
| **Arizona** | **HB 2175** | El *medical director* debe revisar **individualmente** cada denegación por necesidad médica; **prohibido basarse sólo en otra fuente** | **2026-07-01** |
| **Iowa** | **HF 2635** | La IA **puede CRIBAR** una autorización previa; **sólo un humano puede denegar, retrasar o degradar**; denegación con explicación escrita que **nombre el criterio** | discutido (`G30-2`) |
| **Indiana** | **HB 1271** | La IA **no puede ser base única del *downcoding***; obligación de declarar cuándo la IA intervino | **2026-07-01** |
| **Georgia** | **SB 444** | Misma ola de humano en el bucle | 2027 |
| **Washington** | **SB 5395** | Misma ola | 2026 |

⚠️ **`G30-2`: las fuentes se contradicen sobre si el texto de HB 2175 nombra la IA explícitamente o
el efecto es indirecto. No leí ningún estatuto (`G30-1`).**

**La adopción del otro lado del mostrador.** Una recopilación cita a la **NAIC (mayo de 2025): 84 % de
93 aseguradoras encuestadas usan IA o aprendizaje automático**. Y el motivo declarado de la ola
legislativa son los informes de tasas de error altas en denegación automatizada: la demanda contra
**`nH Predict` de UnitedHealth alega un 90 % de error** por falta de revisión humana (⚠️ **es una
alegación judicial, no un hallazgo**). El **PHTI** concluyó que **no hay evidencia de que la IA
reduzca el coste por reclamación de autorización previa** una vez contado el coste de la propia IA.

**La oferta abierta, y es la asimetría del pase.** La capa que **lee** el veredicto es fuerte,
permisiva y viva: [jf-tech/omniparser](https://github.com/jf-tech/omniparser) **1.084★ MIT verbatim**,
[kputnam/stupidedi](https://github.com/kputnam/stupidedi) 294★ BSD-3, [azoner/pyx12](https://github.com/azoner/pyx12)
191★ BSD-2 por bytes, [xlate/staedi](https://github.com/xlate/staedi) 156★ Apache. La capa que
**actúa** sobre él tiene techo **21★ y sin licencia**
([bharathpenakaa/claim-denial-reason-classifier](https://github.com/bharathpenakaa/claim-denial-reason-classifier)),
y el mejor permisivo es de **12★** y lo publica Microsoft
([microsoft/RHAIL-Claims-Denial-Navigator](https://github.com/microsoft/RHAIL-Claims-Denial-Navigator)).
⚠️ **Y `"claim adjustment reason code"`, el nombre canónico del conjunto CARC, da 0 repos en el mundo.**

**Players.** Del lado suite: **Waystar, R1 RCM, Experian Health, Epic** como *denials intelligence*.
Del lado apelación: **Counterforce Health** (Carolina del Norte) con **~70 % de reversión alegada**
(⚠️ **fuente secundaria, no citable**). **Tamaño:** el nicho de denegación se dispersa **2,82×** entre
casas que dicen medir lo mismo — **0,85 / 1,35 / 1,49 / 2,40 mil millones USD para 2026** (el
agregado de *claims management* va a 30-32 mil millones). ⇒ **Usar la dirección, no el punto
(`G30-6`).**

**Línea de venta de la región, en una frase:** el pagador estadounidense tiene el artefacto
publicado, una fecha a 22 días y **una prohibición nueva sobre el acto central**. ⇒ **No se le vende
un agente que deniegue —eso es vender un incumplimiento— se le vende el EXPEDIENTE que prueba la
revisión humana que la ley de 2026 acaba de volver obligatoria, con el modelo degradado por diseño a
cribado y redacción.** Y al prestador se le vende lo contrario: **el agente de apelación, que es
legal porque apelar es ejercer un derecho propio.**

##### Opportunities — el acto prohibido, el expediente que lo prueba, y el puente de 22 días · North America

| Oportunidad | Por qué ahora | Pieza de partida (licencia por bytes) | Patrón |
|---|---|---|---|
| **El puente 835 → FHIR `ClaimResponse`** | CMS-0057-F a **22 días** y el veredicto viaja en X12, no en FHIR: `FHIR` 18.412 repos frente a **24** de `"X12 835"` | [jf-tech/omniparser](https://github.com/jf-tech/omniparser) **MIT verbatim** + [focuscarellc/visera-synthetic-835-examples](https://github.com/focuscarellc/visera-synthetic-835-examples) **MIT verbatim** + [hapifhir/hapi-fhir](https://github.com/hapifhir/hapi-fhir) **Apache** | 🥇 **`P110` — la ÚNICA del pase ejecutable hoy sin PHI ni credencial** |
| **El expediente de revisión humana por decisión** | Arizona exige revisión **individual** y alguien tiene que PROBARLA; ninguna suite lo entrega porque la obligación es de 2026 | ninguna pieza de dominio nueva: esquema que **impide** al modelo escribir el veredicto + credencial del firmante + log encadenado | 🥇 **`P112`** |
| **El asistente de apelación del prestador** | **Ninguna de las siete leyes regula APELAR**, y las dos mejores piezas del lado son una **sin licencia (21★)** y una **propietaria declarada** | [jamesrosing/your-procedure-is-denied](https://github.com/jamesrosing/your-procedure-is-denied) **Apache, concesión íntegra** + [jinger89/era](https://github.com/jinger89/era) **MIT verbatim** | **`P111`** |
| **Banco de pruebas sin PHI** | El plano se puede trabajar entero con datos sintéticos permisivos | [owgreen-dev/x12sdk](https://github.com/owgreen-dev/x12sdk) **Apache** + [tuva-health/synthetic-data-generator](https://github.com/tuva-health/synthetic-data-generator) **Apache** + [dustinevan/x12-835-parity-validator](https://github.com/dustinevan/x12-835-parity-validator) **CC0** | soporte de `P110` |
| ⚠️ **Lo que NO hay que vender aquí** | **Un agente que deniegue.** En AZ/IN/IA/GA/WA el acto está reservado a un profesional con licencia: **es vender un incumplimiento, y descalifica la propuesta en la primera reunión.** | — | — |


#### c31 · Cribado de retinopatía diabética — **el permiso ya está concedido y el mercado NO lo usa: 0,09 %**

**Lo medido:** la FDA autorizó el **diagnóstico autónomo sin médico** por **De Novo `DEN180001`**
(`IDx-DR`, **2018-04-11**) — primer dispositivo de IA autónoma de diagnóstico de **cualquier**
especialidad — más tres 510(k) en el mismo *product code*: `EyeArt v2.2.0` (`K223357`, 2023-06-16),
`AEYE-DS` (`K240058`, 2024-04-23), `iPredict-DR` (`K253704`, **2026-07-02**, ⚠️ `G31-9`). Existe
código propio, **`CPT 92229`**, para análisis autónomo de imagen retiniana **sin interpretación
médica**, y se paga. 🔴 **Uso: `0,09 %`** de los pacientes con diabetes (2021-2023, ⚠️ `G31-3`).

**La oportunidad, y no es un modelo:** el cuello de botella está **medido** y es el **bucle de
derivación y recitación** (`P119`), no el clasificador. Hay cuatro productos autorizados compitiendo
en gradar y **nadie entrega el circuito que convoca a la cohorte diabética, acusa recibo de la
derivación y recita a 12 meses**. El comprador ya reporta cobertura de cribado ocular como métrica de
calidad, así que **el presupuesto es operativo y ya existe**.

⚠️ **Lo que NO hay que vender aquí:** otro clasificador (el acto diagnóstico está regulado y
resuelto), ni cifras de reembolso — las fuentes dan ~$47 / «los $40» / $60 / $80-120 **sin origen**
(marcado no citable en `intel/trends.md` §c31).
#### c32 · Farmacovigilancia — 🔴 **la región más grande es la ÚLTIMA en estandarizar el formato: siete años por detrás de Japón**

⚠️ **Toda fecha de este bloque es de FUENTE SECUNDARIA** (`Trend 138`: `fda.gov` y `govinfo.gov`
devuelven 403 en `curl` y no resuelven en `WebFetch`). Direcciones fiables, precisión no verificada.

- **La obligación de segundo nivel, que es el hallazgo:** `21 CFR 314.80(g)(1)` exige que los
  informes de seguridad se envíen **electrónicamente** y **delega en una *guidance* el cómo**
  (método de transmisión, soportes, formatos, preparación y organización de ficheros). ⇒ **el
  contenido real del deber está en un documento formalmente NO VINCULANTE**, que es exactamente la
  trampa de nivel que `financial` `T240` predijo para este sector.
- **La *guidance* se movió hace cuatro días:** «Providing Submissions in Electronic Format —
  Postmarketing Safety Reports», con un borrador revisado citado en el Federal Register de
  **2026-12-07**. Un deber cuyo contenido cambia por borrador es un deber que hay que **vigilar**,
  no leer una vez.
- 🔴 **`G32-1` — la fecha de E2B(R3) está EN CONFLICTO entre secundarias:** un aviso del Federal
  Register citado como **2026-10-01** (con E2B(R2) aceptado hasta 2026-09-30) frente a páginas de la
  propia FDA y guías que citan **2026-04-01**. Si la primera es la correcta, **la transición cerró
  hace diez semanas** y todo sistema que siga emitiendo R2 está fuera de norma hoy.
- 🔴 **`G32-2` — el sistema cambió de NOMBRE:** varias fuentes indican que **FAERS pasó a llamarse
  AEMS** (*FDA Adverse Event Monitoring System*). **Esta KB tiene 10 menciones escritas con el
  nombre antiguo.** Sin verificar en fuente primaria.
- **Vías de envío:** ESG NextGen (directa) y el Safety Reporting Portal.
- **Contexto de IA clínica:** más de **240 proyectos de ley** sobre IA en salud en **43 estados** a
  mediados de 2026; TRAIGA (Texas) obliga a divulgar el uso de IA en diagnóstico o tratamiento; una
  orden ejecutiva de diciembre apunta a un marco federal que desplace a los estados.
- **Players:** Microsoft, IBM, NVIDIA, GE HealthCare, Google, Oracle, **IQVIA** (el integrador
  dominante de seguridad de fármacos), Medtronic, Philips, Siemens Healthineers, Tempus AI.

##### Opportunities — el vigilante del segundo nivel, y el emisor que ya no cumple · North America

1. 🥇 **Vigilancia de la *guidance*, no de la ley.** La consulta `"guidance document tracking"` da
   **0 repos en todo GitHub** (medido). El deber se define en documentos que cambian por borrador y
   **nadie vigila el instrumento que lo transporta**. Producto: un observador de *guidances* de la
   FDA con diferencias por versión y mapeo a campos E2B(R3) afectados. Quinta región/industria
   consecutiva en que la cláusula de inmedibilidad se cumple.
2. 🥇 **Auditoría «¿sigues emitiendo R2?».** Si `G32-1` se resuelve en **2026-10-01**, hay una
   población de emisores fuera de norma **ahora mismo**. Entregable de dos semanas: leer el tráfico
   ICSR del cliente con [UtkaarshS/e2br3](https://github.com/UtkaarshS/e2br3) (Apache-2.0) y
   certificar versión de formato. **Se vende contra una fecha, no contra una mejora.**
3. **Deduplicación con pieza institucional.** [vigiTwin](https://github.com/Uppsala-Monitoring-Centre/vigiTwin)
   (Apache-2.0, de la UMC) ataca el coste operativo más medible de un departamento de seguridad.
4. ⚠️ **No vender «IA que decide causalidad».** El propio pipeline de referencia del plano declara
   **no estar validado** contra ningún conjunto de ICSR etiquetado (`G32-7`: cero acciones de
   ejecución observadas, pero el riesgo clínico no es el regulatorio).


#### c33 · UDI — 🔴 **la región con el mandato MÁS ANTIGUO del planeta y, por eso, la que ya no tiene urgencia que vender**

**El deber está cerrado desde hace cuatro años.** La FDA escalonó UDI por clase de riesgo: los
implantables y de soporte vital debían estar en **GUDID el 2015-09-24**, y el último tramo —clase I
y no clasificados— cerró **etiquetado el 2022-09-24** y **presentación a GUDID el 2022-12-08**
(secundario, `G33-2`). **Todas las fechas UDI de EEUU han pasado.** No encontré ningún plazo UDI
nuevo en 2026.

⇒ 📌 **Consecuencia comercial, y es incómoda: en Norteamérica UDI NO es una venta de cumplimiento,
porque no queda fecha que meter miedo.** Es una venta de **calidad de dato y de reutilización**:
AccessGUDID es público y consultable, y la capa que lo lee tiene licencia limpia
([MedicalMundi/php-access-gudid-consumer](https://github.com/MedicalMundi/php-access-gudid-consumer),
MIT verificado por bytes; [ikmdev/gudid-data](https://github.com/ikmdev/gudid-data), Apache-2.0).

🔴 **Y el hallazgo de método que NA aporta al plano: es la región donde el corpus está más
contaminado.** De los 62 repos que `GUDID` devuelve, **25 no son el plano** (13 subcadena, 12 granja
generada, `Trend 139`/`Trend 140`). **La oferta estadounidense real son ~37 repos y su techo es de
2★.** Una propuesta que presuma de «decenas de proyectos open source» sobre este registro está
contando misiles de Unity y guías de senderismo.

**Lo que sí se mueve en NA, y es el contexto que paga:** la FDA llevaba **1.524 dispositivos con IA
autorizados** a mediados de 2026, ~3/4 en radiología; **ninguno de IA generativa**, aunque en marzo
de 2026 concedió designación *breakthrough* a una aplicación genAI de cara al paciente (RecovryAI) y
abrió expediente público sobre genAI el **2026-08-18**. El **QMSR** —la armonización del sistema de
calidad con ISO 13485— **entró en vigor el 2026-02-02**, y la guía final de ciberseguridad de
dispositivos salió en **febrero de 2026**. Canadá publicó guía final revisada de dispositivos con
aprendizaje automático en **abril de 2026**, con **PCCP** para que los cambios autorizados no
obliguen a enmendar la licencia. Todo secundario (`G33-2`).

##### Opportunities — el expediente de CALIDAD DE DATO sobre un registro ya obligatorio · North America

1. **Auditoría de coherencia GUDID ↔ etiqueta ↔ ERP del cliente.** El deber está cumplido sobre el
   papel desde 2022; **lo que nadie ha medido es si el registro sigue diciendo la verdad** cuatro
   años después de la carga inicial. Entregable: un informe de divergencias. Pila: `gudid-data`
   (Apache-2.0) + `php-access-gudid-consumer` (MIT) + `gs1-syntax-engine` (Apache-2.0, 54★) para
   validar el carrier.
2. **El tercer nivel cuesta 30 USD para un piloto.** Un GTIN suelto de GS1 US son **30 USD sin
   renovación**; el prefijo de empresa empieza en 250 USD + 50 USD/año (`Trend 142`, secundario
   `G33-4`). ⇒ **No hay excusa de coste para no construir el piloto con identificadores reales.**
3. ⛔ **Lo que NO hay que vender aquí: un agente que presente expedientes.** No tengo medida ninguna
   API pública de ESCRITURA (`G33-7`). Prometerlo es prometer un canal no verificado.
#### c34 · Acceso del paciente — 🥇🥇🥇 **la región donde el par controlado EXISTE: UN SOLO REGLAMENTO OBLIGA AL ARTEFACTO Y AL JUICIO, CON EL MISMO PLAZO — Y EL CÓDIGO ABIERTO SE FUE AL JUICIO**

**El deber-artefacto es el más sancionado del sector y el más pobre en oferta abierta.** El **HIPAA
Right of Access Initiative** de la OCR acumula **56 actuaciones** (la 56ª, *Shen Smiles, P.C.*,
**140.000 USD**, anunciada **2026-10-08**; la 55ª en septiembre de 2026), con plazo de entrega de
**30 días**. Es la iniciativa de sanción más sostenida que esta KB ha medido en cualquier industria.
A ello se suma el régimen de ***information blocking*** de la 21st Century Cures Act.

**Y aun así, los repos permisivos que implementan exactamente ese deber son TODOS de 0★**
(`Shourie37/fhir-patient-access`, `hrutishaa/PatientAccessAgent`,
`kogunlowo123/patient-access-agents`, `klaritylabs-us/klarity-exhibit-13-cms-0057-patient-access-map`).
El único con tracción, `oracle-samples/ignite-endpoints` (27★), **no sirve licencia en 21 rutas.**
⇒ 📌 **56 sanciones y techo 0★: la EXIGENCIA no genera oferta abierta** (`Trend 149`), igual que
`financial` `3034-R3` mostró que la EDAD tampoco.

**Lo que SÍ la genera, medido aquí:** **CMS-0057-F**, que obliga al **mismo pagador** a construir las
dos APIs con el **mismo plazo**:

| Provisión | Tipo de deber | Plazo | Oferta abierta medida |
|---|---|---|---|
| **Patient Access API** (+ datos de autorización previa) | **ARTEFACTO** | **2027-01-01** | pobre: techo 0★ entre los permisivos |
| **Prior Authorization API** (aprobado / **denegado con motivo específico** / falta info) | **JUICIO** | **2027-01-01** · reglas operativas ya **desde 2026-01-01** | 🥇 **49 repos, ≥12 permisivos, techo 20★ Apache-2.0** |

⇒ 🥇🥇🥇 **ÉSTE es el par controlado que rompe la ley del entregable de `financial` `3034-R1`**
(`Trend 147`): obligado constante, reglamento constante, plazo constante, **y el lado del JUICIO gana**.
La diferencia medible con el art. 22 del GDPR (3 repos, 2★) es que **aquí el juicio tiene una
especificación obligatoria —HL7 Da Vinci PAS/CRD/DTR— y una fecha** (`Trend 148`).

**La ventana es de 19 días.** Cumplimiento general **2027-01-01**; `pushed_at` del tier permisivo
concentrados en **noviembre y diciembre de 2026**, dos de ellos **hoy**. ⚠️ Fecha secundaria y con
variantes por tipo de pagador (Medicaid/CHIP por *rating period*, QHP de los FFE por *plan year*);
cita de Federal Register (**89 FR 8758**) obtenida de fuente secundaria (`G34-3`).

**Contexto de adopción y regulación (secundario):** la AMA reporta **81 %** de médicos encuestados
usando herramientas de IA profesionalmente en 2026, frente a **22 %** de organizaciones sanitarias con
IA específica de dominio implantada (Menlo Ventures 2025: sistemas de salud 27 %, ambulatorio 18 %,
**pagadores 14 %**). El marco federal es desregulador mientras **catorce estados** aprobaron
legislación de IA sanitaria en 2025; la guía de ciclo de vida de la FDA para software de dispositivo
con IA **sigue sin finalizar**. Mercado norteamericano proyectado de **7,33 B USD (2026) a 23,07 B USD
(2031)** — estimación de un único proveedor de informes.

##### Opportunities — el expediente del **PLAZO A 19 DÍAS**, y es el único del plano con urgencia real · North America

1. 🥇🥇🥇 **Cumplimiento de CMS-0057-F sobre substrato Apache-2.0, entregable en el trimestre.**
   `wso2/reference-implementation-cms0057f` (Apache-2.0, 20★, 37.107 LOC) cubre las dos APIs;
   `koolestasian/medverify-fhir` (Apache-2.0) aporta el **verificador determinista** de Da Vinci PAS;
   `BioDream-LLC/perfuse` (Apache-2.0) aporta **X12 270/271**, que ningún repo FHIR-puro trae.
   **Receta completa en `compose/patterns.md` → `P130`.** El reparto defendible: **el LLM redacta, el
   verificador determinista decide, una persona firma** — porque `c30` de esta KB midió que **siete
   estados prohibieron en 2026 que la denegación la firme una máquina**.
2. 🥇🥇 **El expediente del motivo de denegación, que ya es exigible (desde 2026-01-01) y no espera a
   2027.** La API debe emitir **motivo específico**. Es trabajo de ontología + trazabilidad, no de
   modelo, y se puede facturar hoy.
3. 🥇 **Auditoría de *information blocking* sobre dato público.**
   `fastenhealth/information-blocking-complaints` (**CC0-1.0**, 7.047 B) publica copias de las
   reclamaciones presentadas ante el ONC. **Es el único corpus del plano sobre quién NO cumple**, y
   CC0 permite usarlo sin restricción: un diagnóstico de exposición por proveedor sin pedir un dato a
   nadie.
4. ⚠️ **Lo que NO hay que vender aquí: una plataforma de «derecho de acceso del paciente».** 56
   sanciones en ocho años no han producido un solo repo permisivo con usuarios. El comprador de este
   deber **no compra producto, compra defensa**: encaje en el flujo existente y prueba de plazo.



#### Censo c35 (2026-12-13) — el plano del **HUB NACIONAL**: TEFCA es un CONTRATO, no un artefacto, y la regulación de IA fue HACIA ATRÁS

**Lo que se movió, y una de las dos cosas es un retroceso:**

- 🔴 **HTI-5 es final: publicado el 2026-10-28, con la mayoría de cambios efectivos el 2026-12-28.**
  **Elimina las *model cards* estandarizadas (divulgaciones de DSI predictivo) y los requisitos de
  gestión de riesgo del soporte a la decisión predictivo.** Mantiene **FHIR** como estándar de
  interoperabilidad a largo plazo. Y el resto de HTI-2 se retiró en diciembre de 2025.
  ⇒ 📌 **Norteamérica se movió HACIA ATRÁS en transparencia de IA clínica y HACIA ADELANTE en
  interoperabilidad, en el mismo reglamento.** Esto cambia qué se vende: **la *model card* dejó de ser
  obligación federal y pasó a ser diferenciador comercial** (y sigue siendo obligación en Colorado y
  Texas, que tienen ley propia de IA).
- **CMS-0057-F:** las cuatro APIs FHIR (Patient Access, Provider Access, Payer-to-Payer, Prior
  Authorization) vencen **generalmente el 2027-01-01**, con fecha exacta por tipo de pagador.
  **Faltan 19 días** desde este pase. Requisitos operativos ya vivos desde **2026-01-01** (plazos de
  respuesta y motivos de denegación) y **2026-03-31** (primer reporte público de métricas).
  **`CMS-0062-P` (abril de 2026) extendería la autorización previa electrónica a FÁRMACOS**, que
  `CMS-0057-F` excluye.
- **TEFCA: 11 QHINs designados** (Oracle Health fue el 11.º y el 4.º del año). **+10.600
  organizaciones vivas** en TEFCA a 2025-11-17. Participación **técnicamente voluntaria** a marzo de
  2026: casi todos entran como *Participant* o *Subparticipant* de un QHIN, no como QHIN.
- **CMS WISeR Model** (autorización previa con IA en Medicare Original) **en vigor desde enero de 2026**.

**El estate de código, medido — y es la fila que define la región:**

| Capa | Qué hay | Lectura |
|---|---|---|
| Hub (TEFCA) | `tefca` = **19 repos** totales, **~11 de los 19 fuera de plano** (incluido **`TEFCANTEEN`**, un sistema de gestión de **comedor**). `qhin` = 22, y **los dos primeros son un navegador de SO y un runner de jsHint** | 🔴 **TEFCA es un ACUERDO JURÍDICO, no un artefacto de software.** Los QHINs son empresas privadas (Epic, Oracle, Surescripts) y **no publican código** |
| Único artefacto utilizable | [CDCgov/dibbs-query-connector](https://github.com/CDCgov/dibbs-query-connector) — `CC0-1.0` (7.048 B / `a2010f343487`), **19★**, push **2026-12-08** | ✅ **El único repo de TEFCA con código vivo y licencia usable, y es del CDC** |
| Referencia normativa | [onc-healthit/ASTP-TEFCA-FHIR-Architecture-Prototype](https://github.com/onc-healthit/ASTP-TEFCA-FHIR-Architecture-Prototype) — `CC0-1.0`, **0★** | ⚠️ Evalúa la **etapa 3** del roadmap FHIR de TEFCA |
| 🔴 **Estate del regulador** | **`onc-healthit`: 69 repos, licencia modal `NONE` — 59,4 % SIN LICENCIA** | 🔴🔴 **Más de la mitad del estate de la ONC no se puede usar.** Sin licencia = todos los derechos reservados |

**Oportunidades, por orden de valor:**

1. 🥇 **El conector TEFCA para el lado *Participant*, que es donde está la demanda y donde no hay
   oferta.** 11 QHINs y +10.600 organizaciones conectadas, y **un (1) repo abierto con licencia
   usable**. Receta: `P35-1` con `CDCgov/dibbs-query-connector` como punto de partida.
2. 🥇 **19 días para CMS-0057-F ⇒ el encargo ya no es construir, es certificar y reportar.** La
   métrica pública de autorización previa (obligatoria desde 2026-03-31) es un entregable recurrente,
   no un proyecto.
3. **La *model card* como producto comercial, no como cumplimiento.** HTI-5 la eliminó a nivel
   federal y Colorado y Texas la mantienen por ley estatal ⇒ **un cliente multiestado la necesita
   igual, y ahora sin plantilla federal que copiar.**
4. ⚠️ **Lo que NO se puede prometer:** reutilizar el estate de la ONC (59,4 % sin licencia) ni el de
   los QHINs (privado). **Y `CDCgov/prime-reportstream`, citado por esta KB, está MUERTO** en las tres
   variantes de casing.
#### Censo c36 (2026-12-15) — el plano del **PUNTO DE CORTE**: 🥇 **la región del estándar DE PAGO produce CERO estrellas, y su deber de reporte es el más vinculante del mundo**

**El estándar de casa es el CLSI** (Wayne, Pensilvania) y su **M100 ED36:2026** es **un documento
comercial**. Resultado del censo: **el brazo CLSI-M100 tiene 10 repos on-plano y CERO estrellas
sumadas.** 🥇 **Es la única región de los 27 planos de esta KB cuyo estándar nativo no ha producido
ni una sola estrella de código abierto.**

**Y sin embargo es la región con el deber de reporte MÁS DURO y MONETIZADO del plano:**

| Instrumento | Estado medido (secundario, `G36-1`) |
|---|---|
| **NHSN AUR Module** (CDC) — módulo de uso y resistencia antimicrobiana | Vigente. **Vinculado a pago**: desde el periodo de reporte EHR **2024**, hospitales elegibles y de acceso crítico del **Medicare Promoting Interoperability Program** deben reportar AU y AR a NHSN |
| **Separación de medidas** | Desde **2025** la medida única AUR está **partida en dos** (AU Surveillance y AR Surveillance) y **cada una se puntúa por separado** |
| **AR Option ⇒ IG R4-D4** | **junio de 2026**: el AR Option pasa a la IG **R4-D4** (FHIR) ⇒ **el deber se vuelve FHIR-nativo** |
| **Detección molecular rápida** | Nueva funcionalidad para especímenes recogidos **desde 2026-07-01**; **opcional**. ⚠️ Los genes reportados como *«not detected»* **no se pueden enviar** |
| 🔴 **Nivel de localización** | **En 2026 es OPCIONAL**; pasa a ser lo esperado **en 2027** ⇒ **movimiento HACIA ATRÁS del año** (`36-P10`) |

⇒ 🥇 **La asimetría vendible de esta región, y es la más limpia del pase: el obligado NA tiene que
entregar datos AR interpretados, con puntuación por separado y dinero de Medicare detrás, y su propio
estándar de interpretación no tiene UNA SOLA implementación abierta con usuarios.** El obligado
compra, por fuerza, software cerrado o escribe el suyo. **Ese es el encargo**, y el encaje es
`P36`: motor GPL-2.0 en proceso separado + registro de auditoría por edición de tabla.

**Contexto de IA sanitaria de la región** (no del plano, pero enmarca el presupuesto): **81 % de los
médicos** encuestados por la AMA declara usar herramientas de IA; adopción por segmento **27 %
sistemas de salud, 18 % ambulatorio, 14 % pagadores**; **14 estados** aprobaron legislación de IA
sanitaria en 2025; la **QMSR de la FDA** entró en vigor el **2026-02-02**; y la guía de la FDA sobre
software de dispositivo con IA **sigue sin finalizar** — segundo vector hacia atrás. **Mercado
norteamericano proyectado de 7,33 B USD (2026) a 23,07 B USD (2031)**, cifra de consultora.
#### Censo c37 (2026-12-15) — el plano de la **ODONTOLOGÍA**: 🥇 **la región que EXCLUYÓ a la odontología de la certificación de EHR acaba de obligarla a exponer API FHIR — y el plazo YA VENCIÓ**

**El carve-out, en palabras del propio gremio.** La ADA declara que los sistemas de gestión dental
**«have largely evolved outside the ONC Health IT Certification Program»**, sin vía equivalente de
*Promoting Interoperability*, sin incentivo Medicaid de EHR y sin plataformas integradas de
e-prescripción médica. El beneficio va aparte: **≈ 2,5 M de personas en planes dentales
independientes frente a 21,4 M en planes médicos (2024)**; Nueva York **prohíbe** el dental empaquetado
dentro del plan médico en su Marketplace.

🔴 **Y sin embargo la regla de pagador SÍ los alcanza: los Dental MCP de Medi-Cal debían tener la
infraestructura de API FHIR de `CMS-0057-F` el 2026-01-01 — fecha VENCIDA el día de este pase.**
⇒ 🥇 **Ésta es la oportunidad más concreta y mejor fechada del plano: un pagador dental tiene que
cumplir una regla de interoperabilidad SIN haber tenido nunca debajo el andamiaje de EHR certificado
que el lado médico lleva quince años acumulando. El encargo no es la IA: es el sustrato que la regla
presupone y que en dental NO EXISTE.**

**Adopción, cifra del gremio y no de consultora (ADA, mediados de 2026):** **22,8 %** de los dentistas
usa IA para **imagen y diagnóstico**; **30,6 %** planea usarla para **fichas y notas** y **24,4 %**
para **tareas de seguro** antes de final de 2026; el uso mayoritario hoy es **agenda y eficiencia**, y
los dentistas **trazan la raya en la decisión clínica**. En febrero de 2026 la ADA respondió a un RFI
de HHS pidiendo **etiquetado estandarizado** y advirtiendo de que **«limited data standards and poor
interoperability»** limitan la fiabilidad de la IA dental. **Norma en curso: `ADA 1109:2025`**
(evaluación de sistemas de análisis de imagen dental con IA) y un estándar de **«AI model fact label»**
en desarrollo.

**Código de la región, con afiliación DOCUMENTADA dentro del repo:**
**`DCBIA-OrthoLab/SlicerAutomatedDentalTools`** (193★, push el día del pase) bajo la **3D Slicer
Contribution and Software License Agreement v1.0 de Brigham and Women's Hospital** — BSD-style **con
cláusulas de contribución**, no BSD liso. Y el **único** estate que toca la CDT con licencia limpia:
**`shoopeur-eng/realdentalcosts-*`** (MIT), precios dentales de EEUU y **Medicaid T-MSIS por código
CDT** — y **lleva identificadores sin la tabla** (`Trend 174`).

1. 🥇 **El entregable: la API FHIR del pagador dental sobre un sustrato que no existe.** Plazo vencido,
   obligado identificado, y **ningún EHR dental certificado debajo**.
2. **La capa de seguro es donde el propio gremio dice que irá** (24,4 % planea adoptarla) **y es la
   única donde la CDT es inevitable** ⇒ ver el riesgo de copyright de `Trend 174` antes de prometer.
3. ⚠️ **Lo que NO se puede prometer:** reutilizar `ToothGroupNetwork` (**351★, el mayor del plano, SIN
   licencia**) ni `dentned` (91★, sin licencia); ni leer `ada.org` en primario (**ENOTFOUND**,
   `G37-1`) ⇒ **la CDT no se pudo cotejar contra el original: la ausencia de descriptores se midió por
   FORMA, no por cotejo.**

#### Dermatología (`c38`, 2026-12-15) — 🥇 **la regulación va por DELANTE del substrato abierto, y el fallo clínico ya está publicado y fechado**

**El instrumento es de DICIEMBRE DE 2026 y es revisado por pares, no de consultora.** Un estudio
publicado en *Annals of Internal Medicine* y reportado el **2026-12-07** midió las apps de consumo de
detección de cáncer de piel: **sensibilidad del 42,2 % al 96,4 % y especificidad del 0 % al 80 %** para
lesiones premalignas y malignas. **El presidente de la American Academy of Dermatology declara que
estas apps no están a día de hoy evaluadas ni aprobadas por la FDA ni por ninguna otra agencia**, y los
investigadores piden **reclasificarlas como dispositivos de CLASE III** — la categoría más estricta.

**Dispositivos sí autorizados, con su límite escrito:**

- **DermaSensor** — primer dispositivo con IA para detección de cáncer de piel en atención primaria.
  🔴 **La propia FDA le puso límite: «should not be used as the sole diagnostic criterion nor to
  confirm a diagnosis of skin cancer»**, y le exigió estudios post-comercialización. ⚠️ **Las fuentes se
  contradicen en la VÍA**: unas dicen *de novo*, un blog sectorial dice 510(k). **Se publica la
  contradicción, no se elige.**
- **DeepX Diagnostics / DermoSight** — dermatoscopio digital autorizado para captura de imagen en
  teledermatología. 🔴 **La integración de IA es SEPARADA y la FDA todavía NO ha aprobado el uso
  comercial de la tecnología OTD con DermoSight.**

⇒ 📌 **El encargo norteamericano, y sale del cruce de esta sección con el código.** La regla de
mercado está clara (autorización de dispositivo + límite de uso + estudio post-market) y
**`intel/trends.md` de este pase demuestra que el substrato abierto no la puede satisfacer**: el 65,4 %
de la masa del plano no tiene licencia usable y **cero de los 10 repos de cabeza menciona un dataset de
piel oscura**. **Lo que un cliente norteamericano compra no es el modelo —hay diez en MIT— sino el
expediente: procedencia del dato, cobertura de fototipo, y el estudio post-market que la FDA exige.**

🪦 **Hueco declarado (`G38-1`): Canadá AUSENTE otra vez en este plano** (ni Health Canada ni
reguladores provinciales). **Un encargo canadiense no se puede presupuestar con esta sección.** Es el
mismo hueco que `financial` 40 declaró y sigue sin cerrarse.

#### `c39` — plano de la **AUDIOLOGÍA**: la única región del plano con **la puerta regulatoria YA CRUZADA y el listón de prueba PUBLICADO**

🥇🥇 **Éste es el hallazgo comercial más accionable que este plano produce en cualquier región, y es
NA.** La FDA **autorizó en septiembre de 2024 la primera «hearing aid software» de venta libre** (la
*Hearing Aid Feature* de Apple sobre AirPods Pro) **por la vía `de novo`, no por 510(k)** — adultos
≥ 18 años con pérdida percibida leve a moderada, **estrategia de auto-ajuste (*self-fitting*) sin
profesional**, sobre un **estudio clínico de 118 sujetos** en el que el auto-ajuste **igualó el
beneficio percibido del ajuste profesional**, sin eventos adversos.

📌 **Y lo que importa para vender no es la autorización: es lo que la FDA dejó detrás.** Al abrir la
categoría por `de novo`, **la FDA creó `special controls`**, de modo que **quien venga después entra
por 510(k)** si acredita: (a) **validación clínica de la estrategia de auto-ajuste**, (b) prueba de que
**el usuario previsto sabe operar el dispositivo**, y (c) el resto de controles especiales. ⇒ **El
listón de evidencia de este plano está ESCRITO y es REPETIBLE.** Compárese con la dermatología de
`c38`, donde la puerta existía pero el expediente había que inventarlo: **aquí el encargo es un
paquete de evidencia con forma conocida, que es exactamente lo que una consultora sabe presupuestar.**

**El brazo de CRIBADO, con documento primario.** El programa **EHDI** (*Early Hearing Detection and
Intervention*) opera bajo HHS con **HRSA fijando requisitos y CDC aportando datos**, contra el
*benchmark* nacional **1-3-6** (cribado al mes 1, diagnóstico al 3, intervención al 6). El informe
**GAO-25-106978** (enero de 2025, pedido por el Congreso bajo la *EHDI Act* de 2022) concluye que
**HRSA no podía determinar si los programas estatales reducían desigualdades de acceso porque no se
exigía a los estados fijar objetivos de desempeño** — y que **desde entonces sí se les exige**; en el
año fiscal 2024 HRSA añadió **medir resultados de adquisición del lenguaje**. **Casi universal al mes
1; el cuello de botella está en el diagnóstico a los 3 meses y la inscripción a los 6.**

🔴 **Y el cuello de botella que GAO nombra NO es tecnológico: es de PLANTILLA** — *«shortages in
experienced pediatric audiologists»*. ⇒ **El entregable que la región pide no es otro clasificador:
es el que convierte un audiólogo pediátrico en tres.** Triaje de reteste, seguimiento de la cohorte
1-3-6 y preparación del expediente de desempeño que HRSA ahora exige **son software de proceso, no de
señal — y el substrato abierto del plano es casi todo de señal** (`39-P2`: **66,6 %** de la masa).

**Substrato abierto atribuible a NA por afiliación DOCUMENTADA dentro del repo** (no por perfil de
dueño, que sigue denegado): **`nihospr01/OpenSpeechPlatform`** (BSD-2-Clause, 16★, *Real-time, Open,
Portable, Extensible Speech Lab*, **beca NIH/NIDCD** declarada en el linaje UCSD),
**`Tympan/Tympan_Library`** (**MIT**, 156★, push 2026-11-16, Arduino/Teensy para el audífono abierto
Tympan), **`SIP-Lab/Integrated-Hearing-Aid-App`** (**MIT**, 24★, **University of Texas at Dallas**
declarado en README) y **`google/carfac`** (Apache-2.0, 148★, **push 2026-12-16 — el día del pase**).

🪦 **Hueco declarado (`G39-1`): Canadá AUSENTE por TERCER plano consecutivo** (`G38-1`, `G37-4`).
No se localizó instrumento de Health Canada ni provincial sobre audiología o cribado auditivo.
**Un encargo canadiense no se puede presupuestar con esta sección.**

🪦 **Hueco declarado (`G39-2`): no se localizó instrumento de REEMBOLSO de audífono en NA** (ni
Medicare/Medicaid ni cobertura privada). **La exclusión histórica de Medicare para audífonos es
notoria en el sector pero NO se verificó en fuente primaria en este pase, así que NO se cita.**



#### Pase 2026-12-16 (c40) — diálisis: **la región donde el pagador define el entregable**

**El instrumento, y es el más explícito de la medicina:** la prestación de Medicare por **enfermedad
renal terminal (ESRD)**, vigente desde **1972**, es el único programa federal estadounidense que cubre
una enfermedad concreta **en todas las edades**. De ahí salen los tres números que importan:

| instrumento | dato medido | fecha |
|---|---|---|
| **ESRD PPS** (tarifa prospectiva por sesión) | **base CY2027 = 297,52 USD** frente a **CY2026 = 281,71 USD** | regla CY2026 final, nov. 2025; propuesta CY2027 en curso |
| **MedPAC** | margen Medicare FFS de diálisis proyectado **~4 % para 2026** | informe de marzo de 2026 |
| **USRDS** | **Annual Data Report 2026: capítulos completos publicados 2026-12-11** (entrega parcial previa a ASN Kidney Week) | 2026-12-11 |

🥇 **Y hay DATO ABIERTO de verdad, que en este plano es excepcional:** el **ESRD Quarterly Update** del
USRDS publica estadística descriptiva del *Medical Evidence Report* (**CMS 2728**) **descargable en CSV
y Excel**, con datos hasta **2026 Q1**; los *Standard Analysis Files* 2025 están disponibles bajo
solicitud (anuncio de **2026-03-27**). ⇒ **Es el único denominador externo y gratuito del plano en
cualquier región.** ⚠️ **Los recuentos trimestrales son preliminares; el ADR es la fuente cerrada.**

**La capa de IA llega con freno, y el freno es estatal, no federal:**
- **43 estados** introdujeron **más de 240 proyectos de ley** sobre IA en 2026; **14 estados** aprobaron
  legislación de IA sanitaria en 2025 (recuento de la AMA).
- **Washington SB 5395** prohíbe a aseguradoras y gestores de prestaciones **denegar, retrasar o limitar
  asistencia basándose ÚNICAMENTE en IA** en autorización previa.
- **Orden ejecutiva de diciembre de 2025** que restringe fondos federales a estados con leyes de IA
  divergentes y pide recomendaciones de preempción. **La actividad estatal no se frenó**: más de 50
  legisladores republicanos de 24 estados pidieron a la administración que deje de bloquear leyes
  estatales. **La ley de Colorado es el caso de prueba constitucional.**
- **FDA**: la *Quality Management System Regulation* entró en vigor el **2026-02-02**.

⇒ 📌 **El encargo de NA no es un modelo: es el EXPEDIENTE DE EVIDENCIA por sesión** (versión de fórmula,
entradas, resultado, **anulación humana**), porque con ~4 % de margen la documentación de calidad es
ingreso y porque SB 5395 obliga a demostrar que la decisión no fue sólo de la IA. Ver `P127`.

🥇 **`G39-1` SE CIERRA: Canadá aparece.** [`UBCECON567/Dialysis`](https://github.com/UBCECON567/Dialysis)
(**MPL-2.0**, 1★, push 2026-01-29), análisis econométrico de la industria de diálisis, atribuido a
**UBC** por handle institucional. **Es el primer activo canadiense que esta KB ubica en tres planos.**
🔴 **La atribución es por HANDLE, no por perfil (`gh api users/{login}` denegado, cuarto pase), y
tampoco se localizó instrumento de OSFI ni de Health Canada para diálisis: el hueco canadiense se
estrecha, no se cierra del todo.**

**Código on-plane atribuible a NA por organización documentada:**
[`HPIMS/COVID-Dialysis-Prediction`](https://github.com/HPIMS/COVID-Dialysis-Prediction) (GPL-3.0, 1★,
Hasso Plattner Institute for Digital Health at Mount Sinai) y `UBCECON567/Dialysis` (MPL-2.0).


#### Pase 2026-12-16 (c41) — plano de la **RADIOTERAPIA**: la región que tiene al FABRICANTE y, por primera vez en esta KB, su código MIT

**Regulación medida.** La FDA concedió un **510(k) a GE HealthCare para `MIM Contour ProtégéAI+ 2.0`**
(auto-contorneo con IA para planificación de radioterapia) el **2026-06-04**, con **PCCP
(Predetermined Change Control Plan)** incorporado: el PCCP permite actualizar el modelo —y añadir
regiones anatómicas y modalidades de imagen— **sin un 510(k) nuevo por cada cambio**.
📌 **El PCCP es el instrumento vendible de la región, y no es una nota al pie: convierte el
versionado del modelo en un procedimiento pre-aprobado en vez de un expediente.** La autorización
**exige revisión y edición del resultado por el clínico**.

🔴 **Y el hueco de reembolso es explícito: a 2026 NO existe código CPT ni HCPCS que describa el
auto-contorneo con IA**, y el coste queda absorbido en los códigos de planificación que la clínica ya
factura. ⚠️ **Fuente de baja autoridad (blog de un proveedor de facturación), se declara como tal y
NO se eleva a dato oficial** — pero concuerda con el hueco de código CPT que esta KB ya midió en el
ciclo 6 por otra vía.

**Código con afiliación DOCUMENTADA dentro del repo — 543★, la región líder:**

| repo | ★ | licencia (verificada por bytes) | afiliación DOCUMENTADA |
|---|---|---|---|
| [PortPy-Project/PortPy](https://github.com/PortPy-Project/PortPy) | 205★ | 🔴 **Apache-2.0 + Commons Clause** (`LICENSE.txt`, 1.181 B) | `mskcc` ×7 en README — **Memorial Sloan Kettering** (+ University of Edinburgh) |
| [SlicerRt/SlicerRT](https://github.com/SlicerRt/SlicerRT) | 159★ | **MIT** (`LICENSE.txt`, 1.065 B) | **Canadá** citado en README (+ España) |
| [VarianAPIs/PyESAPI](https://github.com/VarianAPIs/PyESAPI) | 101★ | **MIT** (`LICENSE`, 1.085 B) | 🥇 **«Copyright (c) 2018 Varian Medical Systems, Inc.» DENTRO DEL FICHERO DE LICENCIA** |
| [mghro/rad-collision](https://github.com/mghro/rad-collision) | 38★ | GPL-3.0 | **Massachusetts General Hospital** + Harvard en README |
| [Mayo-Clinic-RadOnc-Foundation-Models/Radiation-Oncology-NLP-Database](https://github.com/Mayo-Clinic-RadOnc-Foundation-Models/Radiation-Oncology-NLP-Database) | 28★ | **Apache-2.0** (11.357 B) | **Mayo Clinic** en el nombre de la organización |
| [microsoft/InnerEye-DICOM-RT](https://github.com/microsoft/InnerEye-DICOM-RT) | 12★ | **MIT** (`LICENSE`, 1.141 B) | «Microsoft Corporation» en la licencia |

🥇🥇🥇 **EL HALLAZGO REGIONAL DEL PASE, Y ES UN PRIMERO ABSOLUTO PARA ESTA KB: el FABRICANTE DEL
APARATO publica código MIT.** `VarianAPIs/PyESAPI` (101★) está bajo la organización del propio Varian
Medical Systems y su licencia lo dice en la línea de copyright. **Compárese con la diálisis
(`40-P6`): allí Fresenius, Baxter, B. Braun y Nipro daban CERO repos abiertos en todas las
regiones.** 📌 **Pero léase la letra pequeña arquitectónica: ESAPI es una API a software con
licencia de pago, no un lector del formato nativo. El fabricante abrió una INTERFAZ, no un FORMATO
— y usarla exige una plaza de Eclipse licenciada.** Ese matiz es la diferencia entre «hay substrato
abierto» y «hay un envoltorio abierto sobre substrato cerrado», y decide el presupuesto.

🔴 **G41-1 — Canadá aparece en CÓDIGO (SlicerRT lo nombra en su README) pero NO se localizó
instrumento de Health Canada para IA en radioterapia en este pase.** Es el mismo patrón que `G40-1`
en diálisis: **segundo plano consecutivo en que Canadá tiene código y no tiene instrumento citable.**
Un encargo canadiense NO se puede presupuestar con esta celda.

#### 🆕 `c43-M-NA` — el plano de la **FUNCIÓN RESPIRATORIA**: la región se lleva la cabeza del plano y está DESMANTELADA, y el encargo lo crea un cambio de ECUACIÓN

| dato | cifra | fuente |
|---|---|---|
| médicos que declaran usar IA profesionalmente | **81 %** (más del doble que en la primera medición de la serie) | encuesta AMA 2026 |
| adopción por segmento | sistemas de salud **27 %** · ambulatorio **18 %** · pagadores **14 %** | Menlo Ventures, citado en panorámica 2026 |
| cuota del mercado mundial de IA sanitaria | **44,5 %** del total en 2025 | informe de mercado |
| guía de la FDA sobre ciclo de vida de software de dispositivo con IA | borrador de enero de 2025 **AÚN SIN FINALIZAR** | análisis jurídico 2026 |
| orden ejecutiva de diciembre de 2025 | enfoque nacional **«mínimamente gravoso»**, con preempción de normas estatales | análisis jurídico |
| proyectos de ley de IA clínica | **~2 docenas de estados** legislando en 2026 | rastreo de bufete |

**Código on-plane de la región, con afiliación DOCUMENTADA dentro del repo:**
[`ResearchKit/AsthmaHealth`](https://github.com/ResearchKit/AsthmaHealth) — **96★ = 21,9 % de la masa
del plano**, copyright **Icahn School of Medicine at Mount Sinai**.
🔴 **Y es la cabeza del plano y está DESMANTELADA por declaración propia: su README dice que la subida
de datos está deshabilitada, los logos de las instituciones retirados y el consentimiento marcado como
EJEMPLO.** ⇒ **Un censo que cuente ★ sin leer READMEs presenta como líder del sector una app apagada.**

🥇 **Opportunities — el encargo NO lo crea la regulación, lo crea un cambio de ECUACIÓN DE REFERENCIA.**
ATS y ERS endosan las ecuaciones **GLI Global** (neutras en raza). El efecto medido del cambio:
**hasta un 19 % de fumadores negros se reclasifica a clases GOLD peores** (cohorte COPDGene) y se
identifica de **2 a 4 veces más niños negros** con función pulmonar reducida. **Todo laboratorio que
migra tiene que RECALCULAR su histórico** — y la única implementación GLI permisiva del mundo
(`Automate-Medical/gli2012`, MIT) **está abandonada desde noviembre de 2020**, mientras la única viva
(`rspiro`) es **GPL ≥ 2 y no se enlaza en un entregable cerrado.** ⇒ **Ése es el expediente: motor de
recálculo permisivo + informe de impacto por paciente.** Ver `P43-2`.

🔴 **Hueco declarado: CANADÁ.** No se recuperó instrumento canadiense de este plano (ni Health Canada ni
provincial), pese a que **THORASYS (tremoflo) es de Montreal** y su canal de formato nativo devuelve
**0 repos**. Un encargo canadiense NO se puede presupuestar con esta celda.

#### Pase `c42` (2026-12-16) — plano de la **ANESTESIA / CUIDADO PERIOPERATORIO**

**La región se lleva la REGULACIÓN y el ENSAYO, y casi nada de código.**

- **La FDA dice haber autorizado más de 1.600 dispositivos habilitados con IA a septiembre de 2026**,
  y en enero de 2026 publicó guía final sobre software de **soporte a la decisión clínica**: un producto
  que influya directamente en el juicio clínico o el manejo del paciente **requiere revisión o
  autorización**. La **QMSR sustituyó a la QSR el 2 de febrero de 2026**.
- 🔴 **Y aun así, la anestesia específicamente está casi vacía de autorizaciones.** Una revisión
  narrativa de 2026 constata que **los dispositivos de IA autorizados se concentran en imagen y
  monitorización, y los específicos de anestesia son escasos**. **Añade el dato que decide la venta:
  el anestesiólogo que usa una herramienta autorizada por la FDA sigue respondiendo por mala praxis
  ante un resultado adverso.** ⇒ **La autorización NO transfiere el riesgo, y por eso el comprador
  quiere trazabilidad, no autonomía.**
- **CMS:** el modelo **WISeR** aplica autorización previa asistida por IA en Medicare tradicional,
  **arrancando en seis estados el 1 de enero de 2026**. Ha recibido oposición: **resoluciones de
  desaprobación presentadas el 19–20 de mayo de 2026** y una medida de apropiaciones que prohibiría
  financiarlo.
- **Estados contra federación:** a cierre de 2025, **21 estados habían promulgado 33 leyes de IA
  sanitaria**; **California AB 3030** obliga a avisar en comunicaciones generadas por IA y **Texas tiene
  deber de divulgación sanitaria en vigor desde el 1 de enero de 2026**, mientras una orden ejecutiva de
  diciembre de 2025 empuja la **preempción** federal. ⇒ **El cumplimiento aquí es por estado, y el
  entregable es el aviso y el registro, no el modelo.**
- **Ensayo clínico real y fechado:** **NCT07223853** (Washington University), ensayo aleatorizado por
  conglomerados de **soporte a la decisión para gestión de sangre preoperatoria**, reclutando, con
  finalización primaria estimada en **diciembre de 2026**.

**Código on-plane de la región, con afiliación DOCUMENTADA dentro del repo:**
[`tgh-apil/TGH-PTE-Protocols`](https://github.com/tgh-apil/TGH-PTE-Protocols) (3★, protocolos de
**ecocardiografía transesofágica perioperatoria del Toronto General Hospital**) y
[`tgh-apil/LumbarSpinePhantom`](https://github.com/tgh-apil/LumbarSpinePhantom) (3★, GPL-3.0, fantoma
imprimible para **anestesia neuroaxial**); [`cja5553/LLMs_in_perioperative_care`](https://github.com/cja5553/LLMs_in_perioperative_care)
(6★) y [`BIAPT/Criticality_PCI_Anesthesia`](https://github.com/BIAPT/Criticality_PCI_Anesthesia) (4★).

🥇 **Canadá SÍ aparece en este plano, y es noticia: `c41` declaró a Canadá AUSENTE del plano de
radioterapia (ni OSFI ni reguladores provinciales, celda vacía).** Aquí **el Toronto General Hospital
publica dos activos y McGill (BIAPT) uno** ⇒ **un encargo canadiense SÍ se puede presupuestar con esta
celda**, al menos del lado del código. 🔴 **Del lado regulatorio sigue sin medirse: no se localizó
instrumento de Health Canada en este pase. Hueco declarado.**

#### Pase 2026-12-16 (c44) — plano de la **DEGLUCIÓN**: NA se lleva el **DATO** y la **REGLA**, y no tiene código

🥇 **NA es la única región que aporta DATOS PÚBLICOS a este plano, y lo hace por la vía de la ENCUESTA, no
de la imagen.** Los ficheros públicos *Sample Adult* del **NHIS (National Health Interview Survey,
CDC/NCHS) de 2022 y 2025** incluyen dificultad deglutoria autodeclarada, y **tres repos del censo están
construidos sobre ellos**: [`benlabeit/nhis-swallowing-2022-2025`](https://github.com/benlabeit/nhis-swallowing-2022-2025),
[`benlabeit/nhis2025-swallowing-loneliness`](https://github.com/benlabeit/nhis2025-swallowing-loneliness)
(push **2026-12-10**, el más fresco del plano) y
[`geroscience-ship-it/nhis-swallowing-care-use`](https://github.com/geroscience-ship-it/nhis-swallowing-care-use)
(**MIT**, 1.068 B → 1.020 B). **Ninguno declara afiliación institucional** ⇒ **la región se ubica por la
FUENTE DEL DATO, no por el autor, y se dice así.**

**Regulación medida este pase** (todo de rastreadores jurídicos y marcos publicados, no de prensa):
- **FDA:** el *Predetermined Change Control Plan* permite que un dispositivo de IA/ML **se actualice tras
  comercializar dentro de límites declarados** ⇒ es la pieza que hace presupuestable el reentrenamiento.
- **Los estados son la capa activa, no el federal:** **más de 240 proyectos de ley sobre IA sanitaria en 43
  estados hasta mediados de 2026** según el rastreador de Manatt (⚠️ **otro recuento del mismo despacho da
  46 proyectos en 27 estados con siete promulgados: la discrepancia se publica, no se promedia**).
  **Alabama, Colorado, Georgia y Minnesota** prohíben al pagador **denegar una autorización previa sólo con
  IA sin revisión humana**; **Maine** limita la IA en terapia; **Luisiana y Rhode Island** exigen avisar al
  paciente cuando la IA graba la consulta; **Texas (TRAIGA)** y **California (AB 489)** en vigor desde el
  **1 de enero de 2026**.
- **Acreditación:** la guía *Responsible Use of AI in Healthcare* de **The Joint Commission con CHAI** es
  **el primer marco formal de IA responsable de un organismo acreditador estadounidense**, con
  certificación voluntaria prevista.

🥇 **LA OPORTUNIDAD, Y ENCAJA CON LA ARQUITECTURA QUE EL PLANO OBLIGA:** el cribado deglutorio vive en la
**residencia asistida y el *skilled nursing facility***, donde la acreditación de The Joint Commission
muerde. **La arquitectura «el sistema propone y se ABSTIENE, el profesional firma»** —obligada por el 33 %
de infraclasificación peligrosa medido en `rayc0/iddsi-open`— **es exactamente lo que pide un marco de uso
responsable con revisión humana.** El entregable es el **expediente de evidencia por decisión** (versión de
modelo, entradas, resultado de abstención, firma del profesional) como artefacto auditable.

🔴 **HUECO DECLARADO — CANADÁ:** no se localizó instrumento de **Health Canada** ni de regulador provincial
específico de IA en disfagia, logopedia o cuidado de larga estancia en este pase. **Un encargo canadiense
NO se puede presupuestar con esta celda.**

#### Pase 2026-12-18 (`c45`) — plano de la **HERIDA CRÓNICA**: la región tiene **al único OPERADOR institucional** del plano, y el vocabulario de estadio ya es una medida de calidad federal

**Substrato colocado por afiliación DOCUMENTADA** (`gh api users/{login}` sigue denegado, noveno pase):
- [`VHAINNOVATIONS/GE-Pressure-Ulcer`](https://github.com/VHAINNOVATIONS/GE-Pressure-Ulcer) (**Apache-2.0**,
  4★) y [`VHAINNOVATIONS/VA-PUR`](https://github.com/VHAINNOVATIONS/VA-PUR) (**Apache-2.0**, 3★, muerto
  2018-12-29) — **US Dept. of Veterans Affairs. El único actor del plano que PUBLICA CÓDIGO Y ADEMÁS OPERA
  EL PROBLEMA** (la VA gestiona residencias y lesión medular, donde la úlcera por presión es endémica).
- [`uwm-bigdata/*`](https://github.com/uwm-bigdata/wound-segmentation) — **Univ. of Wisconsin-Milwaukee**:
  **cuatro repos**, el nº 1 del plano por ★ (57). ⛔ **ninguno con fichero de licencia.**
- [`HL7/CDA-ccda`](https://github.com/HL7/CDA-ccda) — HL7 International: **el campo `HighestPressureUlcerStage`**.

**Regulación (todo «según se informa»; no se leyó texto primario):** la política federal se inclina a la
**desregulación** — al *AI Action Plan* de julio de 2025 le siguió una **orden ejecutiva de diciembre de
2025** que busca un estándar nacional *«mínimamente gravoso»* y un grupo del DOJ para impugnar leyes
estatales de IA. **Los estados rellenan el hueco:** según el recuento de la AMA, **14 estados aprobaron
legislación de IA sanitaria en 2025** y en 2026 se presentaron decenas de proyectos de IA clínica. La guía
borrador de la FDA (enero 2025) sobre software de dispositivo con IA **sigue sin finalizar**, mientras su
**QMSR entró en vigor el 2026-02-02**. **Adopción: el 81 % de los médicos encuestados por la AMA en 2026
usa herramientas de IA**, y la región fue el **44,5 % del mercado mundial en 2025** (7.330 M$ en 2026 →
23.070 M$ en 2031, proyección Mordor).

🥇🥇 **LA PALANCA DE LA REGIÓN ES DE PAGO Y DE MEDIDA, NO DE SEGURIDAD — y la parte que no pude verificar se escribe como hueco.**
- **VERIFICADO:** existe una **eCQM de CMS para 2026** (`cms0826v3`, `ecqi.healthit.gov`) que cuenta
  hospitalizaciones de adultos que **desarrollan una úlcera por presión NUEVA de estadio 2, 3, 4, de tejido
  profundo (DTI) o *unstageable***. ⇒ 📌 **El vocabulario de salida de `P45-1` ES, literalmente, el
  vocabulario de una medida de calidad federal. Un estadificador correcto no produce un informe: produce un
  numerador reportable.**
- **VERIFICADO:** el **HAC Reduction Program** penaliza con **-1 % sobre TODAS las altas de Medicare FFS** a
  los hospitales por encima del **percentil 75** del *Total HAC Score*; **sin cambios sustantivos para FY 2026**.
- 🔴 **NO VERIFICADO Y DECLARADO COMO TAL:** **no pude confirmar que la úlcera por presión de estadio 3/4
  entre en el PSI 90 que alimenta el score del HACRP.** La eCQM es **medida de REPORTE, no la fórmula de
  pago**, y confundirlas sería exactamente el error que esta KB lleva 45 pases persiguiendo. **Queda como
  la primera comprobación de `c46` si retoma este plano** (fuentes: página HACRP de CMS y el PDF de
  metodología FY 2026).

**Oportunidad:** vender `P45-1` por **medida de calidad reportable**, que está verificado, y **no** por
ahorro de penalización, que no lo está.


#### Pase 2026-12-19 (`c46`) — plano de la **INCONTINENCIA**: 🥇🥇🥇 **el eslabón de pago queda CERRADO (deuda nº 1 de `c45`), y el ABSORBEDOR resulta publicar código — en CQL**

**Masa regional:** la región tiene **el 86 % de la masa estricta del plano** (`human-essentials` 602★ MIT +
`CDS-Library` 12★ + `pdx_diaper` 6★ + `PheKB` 6★ + `beantown-baby-diaper-bank` 4★ + `ECTA` 2★ +
`urogynScorer` 0★ + `coverage_determinations` 0★ + los modelos sobre NHANES). **Y el 85 % de esa masa es
TERCER SECTOR, no sanidad.**

🥇🥇🥇 **EL ESLABÓN DE PAGO, CERRADO Y CITABLE.** `c45` dejó sin confirmar si el estadio 3/4 entra en la
fórmula de pago. **Medido (AHRQ, especificaciones del compuesto PSI, v2024/v2025; Leapfrog Spring 2026):**

```
úlcera por presión estadio III/IV o unstageable adquirida en el ingreso
        → PSI 03 (Pressure Ulcer Rate)                  ← MAYOR peso de numerador del compuesto: 0,3080
        → PSI 90 (10 componentes: PSI 03,06,08,09,10,11,12,13,14,15)
        → Total HAC Score  (= PSI 90 + SIR de infecciones NHSN)
        → peor cuartil  ⇒  −1 % de TODO el pago Medicare del hospital
```

**La incontinencia es el factor de riesgo más directo de esa úlcera.** ⇒ 📌 **El caso de negocio de la
continencia en EEUU no se argumenta con calidad de vida: se argumenta con el −1 %.**
🔴 **Límites, declarados:** fuente **AHRQ** (primaria del indicador) + Leapfrog (secundaria);
**el *FY2026 IPPS final rule* NO se leyó** (`cms.gov` = `connect_rejected` 403, 26.º pase); **el período de
desempeño exacto del FY2026 NO está verificado**; una fuente secundaria sitúa el peso FINAL de PSI 03 en
~0,22 y agrupa PSI 03+11+12+13 ≈ 79 % del peso total — **las dos cifras se publican porque no coinciden**.

🥇🥇 **EL ABSORBEDOR PUBLICA, Y SÓLO SE VE EN EL CANAL DE CÓDIGO.** Tres artefactos del pagador, ninguno
visible a `search/repositories`:
[`CMSgov/ECTA`](https://github.com/CMSgov/ECTA) (`Pressure_Reducing_Support/templates/cqls/SupportSurfaceGroup.cql`,
**push de ayer, SIN licencia**), [`HL7-DaVinci/CDS-Library`](https://github.com/HL7-DaVinci/CDS-Library)
(`CRD-DTR/UrologicalSupplies/R4/files/UrologicalSuppliesPrepopulation-0.1.0.cql`, **sin licencia**) y
[`mettlesolutions/coverage_determinations`](https://github.com/mettlesolutions/coverage_determinations)
(**Apache-2.0**: NCD de **estimulación del nervio sacro para incontinencia urinaria**, **biofeedback** y
**bolsas de drenaje urinario** — muerto desde 2019). ⇒ **`3043-R1` de `financial` se afina: el absorbedor
publica su REGLA, en CQL, como fichero dentro de una guía, y casi siempre sin licencia.**

🥇 **CANADÁ APARECE, Y `c45` LO HABÍA DECLARADO NO ENCONTRADO.**
[`bcgov/moh-plr-fhir`](https://github.com/bcgov/moh-plr-fhir) (**Apache-2.0**, 6★, 2026-04-01), del
**Ministerio de Sanidad de la Columbia Británica**, lleva una entrada de incontinencia en el sistema de
códigos de su especificación FHIR del PLR. **Lo encontró `search/code`, no la búsqueda regional.**
📌 **Lección de método: «región no encontrada» puede significar «canal equivocado».**

**El dato público del plano es de esta región y es una ENCUESTA, no un challenge:** `NHANES 2021-2023`
alimenta `subha-subbiah/OveractiveBladder_DeepLearningModels` (3 arquitecturas + SHAP) **y a un bootcamp
español**. ⇒ ver `3046-R3` en `intel/trends.md`.

🔴 **Huecos ESCRITOS, no silenciados:** `MDS 3.0 nursing home` = **0** — **la sección H (vejiga e intestino)
del instrumento obligatorio de las residencias de EEUU no tiene NI UNA implementación abierta**, pese a ser
el formulario que todas rellenan. `ICIQ questionnaire` = **0**. Y la **única** implementación permisiva de
los instrumentos de la ICS (`mufflyt/urogynScorer`, MIT por bytes, 9 instrumentos, 11 tests) tiene **0★** y
**20 meses sin push**: existe, nadie la usa, y **el suelo de ★ de este propio pase estuvo a punto de
borrarla del informe** (`3046-R4`).


#### Pase 2026-12-23 (`c48`) — plano de la **NUTRICIÓN CLÍNICA**: 🥇🥇🥇 **la desnutrición es aquí un problema de FIRMA, no de nutrición — el dietista la diagnostica y no cuenta hasta que un médico la repite**

**Lo medido, con el fichero en la mano.** [`ajhcs/healthcare-agents`](https://github.com/ajhcs/healthcare-agents)
(58★, **Apache-2.0**, push 2026-12-12) trae 51 agentes `SKILL.md` de administración sanitaria de EE. UU.
`nutrition` aparece en **10 ficheros**, y el que lleva la carga es
`agents/clinical-documentation-improvement-specialist.md` (32.506 B). Sus filas, citadas literalmente:

> `| Malnutrition | Documented by dietitian but not confirmed by physician | Query attending to confirm/specify severity per ASPEN/AND criteria |`
> `| Protein-calorie malnutrition | BMI-only documentation | ASPEN criteria: inadequate intake, weight loss, muscle wasting, functional status |`
> `- Monitor AHA Coding Clinic quarterly — new guidance on sepsis, respiratory failure, malnutrition…`

⇒ **La única presencia agéntica abierta y permisiva de este plano en North America no cuida a nadie:
persigue al médico adjunto para que co-firme lo que el dietista ya escribió**, porque el diagnóstico del
dietista no mueve el DRG hasta que lo repite un médico. **`48-P6` se selló como «será de CODIFICACIÓN Y
REEMBOLSO» y el mecanismo real es más preciso y peor: es TRANSFERENCIA DE AUTORIDAD.** La misma forma
que `c47` midió aquí (la región que tiene el dinero define el entregable), pero un escalón más abajo:
aquí el dinero no define el entregable, **define quién tiene que teclear.**

**Y es invisible al canal normal:** `malnutrition coding CDI DRG` = **0**,
`clinical documentation improvement malnutrition` = **0**, `ICD-10 E44 malnutrition` = **0** en
`search/repositories`. **Sólo `search/code` acotado al repo lo ve.**

**El resto de la región, medido:** la cabeza absoluta del plano es
[`google-research-datasets/Nutrition5k`](https://github.com/google-research-datasets/Nutrition5k)
(**424★, SIN LICENCIA, muerto desde 2021-06-23**) — de Google Research, y es el **52,4 % de las estrellas
del plano entero**. El substrato de referencia muscular es
[`FintelmannLabDevelopmentTeam/MuscleReferenceValuesFHS`](https://github.com/FintelmannLabDevelopmentTeam/MuscleReferenceValuesFHS)
(3★, GPL-3.0, del Framingham Heart Study) y la aplicación oncológica es
[`AIM-KannLab/DeepSarcopenia`](https://github.com/AIM-KannLab/DeepSarcopenia) (7★, **sin licencia**).

**Contexto de industria (las búsquedas que el prompt exige):** la encuesta 2026 de la AMA reporta
**81 % de médicos usando IA profesionalmente**, más del doble que en su primera medición; Menlo Ventures
sitúa la adopción de IA de dominio en **22 %** de organizaciones sanitarias (sistemas 27 %, ambulatorio
18 %, pagadores 14 %). El cuadro regulatorio está **en tensión declarada**: desregulación federal contra
regulación estatal acelerada, una orden ejecutiva de diciembre de 2025 que busca un estándar nacional
«mínimamente gravoso», y **la guía de la FDA sobre software de dispositivo con IA SIGUE SIN FINALIZARSE**.
CMS actúa por **modelos de pago**, no por regulación directa — que es exactamente el canal por el que la
desnutrición entra en este plano.


#### Pase 2026-12-23 (`c49`) — plano de la **DESHIDRATACIÓN**: 🔴 **la penalización que este sobre dio por supuesta NO EXISTE, y se comprobó en el instrumento**

**Lo medido.** `49-P2` predijo que la región engancharía el plano a una **medida de calidad con penalización
en *long-term care***. **Medido: no hay ninguna medida de deshidratación.** CMS publicó la **v19.0 del MDS 3.0
Quality Measures User's Manual el 2026-12-01, vigente 2027-01-01**, y lo que hace es **RETIRAR 14 medidas**
(13 de vacunación + 1 de sujeción física), re-especificar *Falls with Major Injury* y actualizar los ficheros
de ajuste de riesgo de cuatro medidas de larga estancia. **Ninguna menciona deshidratación.** El único
mecanismo financiero del expediente es el **SNF Value-Based Purchasing**, y no cuelga de este plano.

- 🥇 **Por eso el sujeto de la región es el anciano institucionalizado y el artefacto es un MOCKUP.** El único
  hit de `dehydration elderly` en todo GitHub es [`pocketrice/Droplet`](https://github.com/pocketrice/Droplet)
  (2★, **sin fichero de licencia**, sin push desde 2023-12-05) y **se declara a sí mismo «app mockup»**.
  Con 2★, es el artefacto con más tracción que la región aporta al plano.
- **La pieza histórica, y está muerta:** [`HopkinsIDD/cholera-ORS`](https://github.com/HopkinsIDD/cholera-ORS)
  (GPL-2.0), vigilancia de cólera por ventas de SRO, **sin push desde 2015-12-07**.
- 🔧 **Oportunidad real, y es de gobernanza, no de producto:** la región sí tiene el **marco de cumplimiento**
  (AI Action Plan de julio de 2025 con ~90 recomendaciones; orden ejecutiva de diciembre de 2025 hacia un
  estándar nacional «mínimamente gravoso»; guía FDA sobre software de dispositivo con IA **todavía sin
  finalizar**). **Vender aquí es vender la TRAZA, no el cálculo** — y la traza es lo que un agente con
  *event log* por decisión produce por construcción.
- 📊 Contexto de adopción medido por terceros: **AMA 81 % de médicos** usando IA profesionalmente; Menlo
  Ventures **22 %** de organizaciones con IA de dominio (**sistemas 27 %**, ambulatorio 18 %, pagadores 14 %);
  Mordor sitúa el mercado norteamericano en **5,83 B USD (2025) → 23,07 B USD (2031)**.

#### Pase 2026-12-24 (`c50`) — plano de la **ÚLCERA / LESIÓN POR PRESIÓN**: 🥇🥇🥇 **la región tiene el obligado MÁS CARO que esta KB ha medido en 50 pases — y el plano sigue teniendo UN solo repo adoptable**

- **El deber es financiero, nominal y está cuantificado.** Programa **HAC Reduction** de CMS: los
  hospitales del **cuartil peor** sufren una reducción de **el 1 % de los ingresos totales de Medicare**.
  La úlcera por presión entra por el compuesto **PSI 90**, concretamente **`PSI 03` — *Pressure Ulcer
  Rate***. Un análisis vinculado a CMS cifra en **~24,96 % de los hospitales** los penalizados. La
  metodología de **FY 2026** se publicó en **agosto de 2025**.
- 🔑 **Y hay un instrumento NUEVO y electrónico:** la eCQM **`CMS826` «Hospital Harm – *Pressure Injury*»**,
  con **`v3` para el año de medición 2026** (`v1` en 2025, `v2` intermedia) en eCQI, más un
  **`Measure-CMS826HHPIFHIR.json`** en el registro FHIR. ⇒ **La región no pide un modelo: pide una MEDIDA
  CALCULADA SOBRE EL EHR con su artefacto FHIR.**
- ⚠️ **Corrección de este pase a su propio sobre:** `50-P4` dio por hecho que el obligado era
  *«programa HAC + sección M del MDS 3.0»* como si fueran un solo sistema. **No lo son.** La **sección M**
  es la de condición de la piel del **MDS 3.0 de residencias**, y **las penalizaciones hospitalarias de
  arriba NO se calculan con datos del MDS.** Son **dos obligados en dos sistemas de pago distintos**
  (agudos vs. larga estancia), y esta KB los había fundido en uno.
- 🔴 **Un reclamo de proveedor que NO se pudo verificar y se marca:** una fuente comercial afirma una
  penalización del **25 % del MBU** bajo el *Hospital IQR Program* desde **CY 2028**. **No se pudo
  contrastar contra CMS. No se publica como dato** (`3050-G4`).
- **Oportunidad — y es distinta de la que esta KB venía vendiendo.** Con un deber tan caro, la pregunta no
  es *«¿por qué no hay código?»* sino *«¿dónde se descarga el deber?»*. **Se descarga DENTRO de Epic y
  Oracle Health, que calculan la eCQM sobre su propio dato.** ⇒ **El encargo vendible no es un
  estadificador: es la CAPA DE EVIDENCIA de `CMS826` — trazar por qué el numerador contó, reconciliar la
  nota de enfermería con el estadio, y defenderlo en auditoría.** El modelo de imagen es la parte que ya
  existe y no es la que se paga.

#### Pase 2026-12-24 (`c51`) — plano de la **CAÍDA DEL PACIENTE HOSPITALIZADO**: 🥇🥇🥇 **la región pone la PENALIZACIÓN y el calendario, y su medida es la ÚNICA del plano que existe como artefacto legible por máquina**

- **El deber tiene nombre, versión y fecha: `CMS1017` — *Hospital Harm – Falls with Injury*.** eCQM de
  hospitalización, **reportable desde enero de 2026**, **voluntaria** (el hospital elige 8 eCQM de una
  lista y ésta está en ella), **riesgo-ajustada**, y **excluye del denominador la caída presente al
  ingreso**. Versión vigente **`CMS1017v2`**; **`v3`** ya listada para 2027.
- ⚠️ **`3051-G4`: que a partir de 2027 sea OBLIGATORIA para muchos hospitales, con efecto en *star
  ratings* y en pago, es afirmación de FUENTE COMERCIAL (ECRI) y NO se contrastó contra la regla final
  del IPPS FY 2027.** No se publica como dato.
- 🥇 **Y es el único plano reciente de esta KB cuyo substrato de cumplimiento es PERMISIVO Y OFICIAL:**
  `cqframework/ecqm-content-qicore-2025` y `cqframework/dqm-content-cms-2025` sirven el contenido en
  **CC0-1.0** (dominio público, **7.048 B `a2010f343487`, byte-idénticos**), y encima hay un registro
  **MIT** vivo (`FHIR-IQ/openquality`, 5★, push 2026-12-24) y un validador **Apache-2.0**
  (`projecttacoma/deqm-test-kit`).
- 🔑 **El encargo de la región NO es el predictor: es el REPORTE.** Ver `P157`.
- **Contexto de adopción:** **AMA — 81 %** de médicos usando IA profesionalmente; **Menlo — 22 %** de
  organizaciones con IA de dominio (**sistemas 27 %**, ambulatorio 18 %, pagadores 14 %); una estimación
  sitúa a la región en el **44,5 %** del mercado global de IA sanitaria (2025).
- **Y el marco se mueve en dos direcciones a la vez:** orden ejecutiva de **diciembre de 2025** hacia un
  estándar nacional *«mínimamente gravoso»* y *task force* del DOJ para impugnar leyes estatales, con la
  guía FDA de software con IA **aún sin finalizar** y la regla de sistema de calidad de dispositivos
  **en vigor desde el 2 de febrero de 2026**. **Desregulación federal contra regulación estatal
  acelerada** (Colorado AI Act como ejemplo).


#### Pase 2026-12-24 (`c52`) — plano de la **CONTENCIÓN FÍSICA / SUJECIÓN**: 🔴 **la región RETIRA la medida del plano en los DOS niveles y en el MISMO año — y el deber sobrevive a la medida**

**Lo medido.** Dos retiradas simultáneas, una firme y otra propuesta:

| nivel | instrumento | estado | fecha |
|---|---|---|---|
| Larga estancia | **MDS 3.0 QM Manual v19.0** retira **14 medidas**: 13 de vacunación + **1 de sujeción física** | **FIRME** | publicado 2026-12-01, vigente 2027-01-01 |
| Psiquiátrico de agudos | **`HBIPS-2`** / `HBIPS-3` (*Hours of Physical Restraint Use*) | endoso CBE **retirado**; eliminación **PROPUESTA** para pago FY 2028 | endoso 2026-03-31; regla FY 2027 IPF PPS de 2026-04-07 |

⚠️ **QualityNet SIGUE listando `HBIPS-2` bajo FY 2027**, lo que es coherente con una propuesta pendiente y
no con una eliminación consumada. **No se leyó la regla final.**
⚠️ La vigencia del manual MDS aparece como **enero 2026** en unas fuentes y **enero 2027** en otras; se
publica la segunda y **se marca como no contrastada contra el manual de CMS** (`3052-G2`).

🥇🥇🥇 **Y la consecuencia es la ley del pase: `42 CFR § 483.10` sigue dando al residente el derecho a no
ser sujetado por disciplina o conveniencia.** ⇒ **Se retira el ARTEFACTO MEDIBLE, no la OBLIGACIÓN.**

🔧 **Oportunidad, y es la inversión del encargo habitual.** `"restraint"` = **0** en toda la organización
`cqframework` (control positivo en el mismo lote: `"CMS826"` = **113**), así que **no hay ni habrá eCQM de
contención que implementar**. ⇒ **No se vende el cálculo de una métrica; se vende el EXPEDIENTE DE
EVIDENCIA del derecho**: orden médica, indicación, alternativas intentadas, intervalo de vigilancia,
retirada. Ver `P164`.
🥇 **Y el activo que la región SÍ aporta es de dominio público y llevaba 52 pases sin catalogar:**
[`cqframework/ecqm-content-qicore-2025`](https://github.com/cqframework/ecqm-content-qicore-2025) y
[`ecqm-content-cms-2025`](https://github.com/cqframework/ecqm-content-cms-2025), **CC0-1.0 (7.048 B,
`sha256-12 a2010f343487`, idéntico byte a byte en ambos)**, con el CQL autoritativo de `CMS1017` (caídas,
el cero de `c51`) y `CMS826` (úlcera, el cero de `c50`).

**El único repo que la región pone al plano:** [`mrbalikci/US-hospital-analysis`](https://github.com/mrbalikci/US-hospital-analysis)
— análisis Tableau de *Hours of Physical Restraint Use*, es decir **de `HBIPS-2`**: **0★, SIN FICHERO DE
LICENCIA en 22 grafías, sin push desde 2018-03-11.** Con 0★ es lo máximo que aporta North America.

### EMEA
- **Anclar el agente en la especificación oficial alemana.** [gematik/api-erp](https://github.com/gematik/api-erp)
  y [gematik/api-ePA](https://github.com/gematik/api-ePA) son Apache-2.0 y oficiales. Generar el cliente
  desde su spec en tiempo de build permite decirle al cliente *"está anclado en la spec de gematik, no
  en nuestra interpretación"*, y él lo verifica en dos minutos. No existe equivalente oficial en NHS.
- **Segunda pierna obligatoria para el discurso regulatorio.** El Anexo I se movió a 2-ago-2028 y hay
  una propuesta viva para sacar los dispositivos del AI Act. Cualquier propuesta cuya urgencia
  dependa de esa fecha es frágil. La pierna estable es **MDR/IVDR, que no se movió**, más el
  **Art. 50 que ya aplica desde ago-2026**.
- **EHDS como vía de datos**: posicionar acceso a datos para validación de algoritmos, siendo
  explícito en que no exime de MDR.


- **(2026-11-25) La intención de adoptar ya es casi universal; el cuello de botella es la
  competencia.** Un estudio de la Comisión publicado en marzo de 2026 recoge que el **94 % de los
  proveedores sanitarios ya usa IA o planea adoptarla**. La OCDE, en su capítulo sobre IA
  sanitaria en la UE, recomienda **consolidar la guía** que hoy se reparte entre GDPR, MDR y AI
  Act, y propone meter alfabetización en IA en los **estándares de acreditación hospitalaria**.
  Eso convierte la formación y el marco de competencias en **partida presupuestable**, no en
  cortesía: es un entregable con comprador.
- **(2026-11-25) El plazo del AI Act para dispositivos, con el mecanismo exacto.** El Digital
  Omnibus (propuesta de la Comisión del 2025-11-19) no fija una fecha nueva sin más: para IA
  **integrada en productos regulados**, como los dispositivos médicos, la aplicabilidad pasa a
  **12 meses después de que se confirmen las medidas de apoyo**, con tope duro en
  **2028-08-02** (la fecha original era 2027-08-02). Confirma además que **MDR/IVDR tiene
  precedencia** en la evaluación de conformidad de IA en dispositivos. ⚠️ Se informó de un acuerdo
  político provisional el 2026-05-07 pendiente de adopción formal, y **no se ha podido confirmar
  su publicación en el Diario Oficial** a fecha de hoy. Por tanto la regla del ciclo 6 sigue
  vigente y reforzada: **la pierna firme es MDR/IVDR más el Art. 50 ya aplicable desde
  ago-2026**; cualquier propuesta cuya urgencia dependa de la fecha del Anexo I es frágil.
- **(2026-11-25) Golfo y Norte de África: vender pilotos con criterio de salida.** La actividad de
  la región se describe como mayoritariamente **piloto**, con la **confianza** como barrera
  principal. Combinado con el 30 % de paso a producción medido en APAC, el entregable que
  desbloquea es el **criterio explícito de promoción de piloto a producción**, acordado antes de
  empezar el piloto.
- **(2026-11-25 · c8) EL ARGUMENTO DE VENTA MÁS FUERTE QUE LA KB HA MEDIDO EN EMEA, Y ES UNA
  FRASE DE LA PROPIA COMISIÓN.** El estudio de la Comisión Europea de marzo de 2026 reporta que
  **el 94 % de los proveedores sanitarios ya usan IA o planean adoptarla** y, en la misma
  página, que los sistemas sanitarios europeos **dependen de soluciones desarrolladas fuera de
  la UE**. Demanda casi universal + dependencia externa reconocida por el regulador = **el
  encargo es la alternativa soberana**, y el comprador ya tiene el argumento escrito por su
  propia Comisión. Es la mejor apertura disponible para el plano de uso secundario.
- **(2026-11-25 · c8) El EHDS da fechas firmes y NO da estándar técnico — ahí está el encargo.**
  Reglamento (UE) 2025/327, en vigor desde **2025-03-26**. Hitos: **2027-03-26** cada Estado
  miembro debe designar su **Health Data Access Body**; **2029-03-26** aplica el grueso del uso
  secundario; **2031-03-26** para **dato genético y de ensayos clínicos**. Pero el EHDS **no
  impone modelo de datos**: FHIR, OMOP CDM y openEHR siguen los tres en discusión y **no se
  espera un mandato formal**. Consecuencia directa y medida (ver sección de este pase más abajo):
  **un mandato sin artefacto no produce convergencia, produce fragmentación nacional**. Lo que se
  vende aquí no es «cumplir el EHDS»: es **el nodo que funciona con el modelo que acabe eligiendo
  tu Estado miembro**, con la capa de mapeo aislada. Vender certeza sobre el modelo sería vender
  una apuesta. ⚠️ Fechas de síntesis de despachos jurídicos; confirmar contra el texto del
  Reglamento antes de ponerlas en contrato.
- **(2026-11-25 · c8) Tres autoridades sanitarias nacionales, tres posturas de licencia — y eso
  decide qué se puede reutilizar.** Argumento de una frase para un cliente europeo, enteramente
  medido por esta KB: **gematik** (Alemania) publica sus especificaciones en **Apache-2.0**
  (ciclo 5); **Sundhedsdatastyrelsen** (Dinamarca) publica su National Contact Point en **MIT**
  ([Sundhedsdatastyrelsen/ehdsi](https://github.com/Sundhedsdatastyrelsen/ehdsi), 1078 B,
  refs=400, push 2026-11-25); el **NHS** publica tooling FHIR **sin fichero de licencia alguno**
  (hueco (b), sigue abierto). La consecuencia es operativa, no retórica: en Alemania y Dinamarca
  se parte del código oficial; en Reino Unido **hay que reimplementar**, y eso es presupuesto.
- **(2026-11-25 · c8) ⚠️ Trampa de nomenclatura que cuesta medio día: eHDSI ≠ EHDS.** El repo
  danés de arriba es **eHDSI** (*eHealth Digital Service Infrastructure*, MyHealth@EU):
  intercambio transfronterizo para **asistencia**, uso **primario**. El **EHDS** es el reglamento
  de uso **secundario**. Una letra de diferencia, dos cosas distintas, y buscar «EHDS» devuelve
  sobre todo el primero. La OCDE, por su parte, pide **guía consolidada** entre GDPR, MDR y AI
  Act — señal de que la carga de interpretación, hoy, la paga el integrador.

**[c9 · Investigación clínica] El plano con mandato y sin herramienta: 3 repos para todo CTIS.**
El EU CTR centralizó la sumisión de ensayos en **CTIS**, y el ecosistema permisivo que lo toca
cabe en una tabla: [`pipeworx-io/mcp-eu-ctis`](https://github.com/pipeworx-io/mcp-eu-ctis)
(MIT, **0★**, push 2026-11-09), [`JulHeg/euclinicaltrials.py`](https://github.com/JulHeg/euclinicaltrials.py)
(MIT, 7★, parado desde 2022) y, para el registro anterior,
[`PaulinCharliquart/eudract-py`](https://github.com/PaulinCharliquart/eudract-py) (MIT, 10★,
push 2026-11-04). Consulta `CTIS clinical trial EU` = **3 repos en total**; `EMA clinical trial
regulation tool` = **0**. **Oferta:** ser quien construya la capa CTIS, porque el mandato existe
y la herramienta no — es el patrón «segunda pierna regulatoria» (P9) con el hueco ya medido.
**Contexto:** un estudio de la Comisión de marzo de 2026 reporta que el 94% de los proveedores
sanitarios usa o planea usar IA; el AI Act impone a los sistemas de alto riesgo supervisión
humana, transparencia y documentación; y la OCDE pide explícitamente guía consolidada entre
GDPR, MDR y AI Act — esa fragmentación es el argumento de venta de una arquitectura única.

**c12 · Patología digital — la región con el despliegue público más avanzado del mundo**
- **NPIC** (National Pathology Imaging Co-operative, Leeds) opera la **primera plataforma nacional
  de patología digital del Reino Unido**: **15 centros del NHS en vivo** a julio de 2026, el
  decimoquinto el National Hospital for Neurology and Neurosurgery (UCLH). Su herramienta **TANGO**
  pasó a distribución internacional con **Epredia** (agosto de 2026), con integración en laminillas
  de laboratorio desde finales de 2026. Es el único programa del plano con escala nacional
  verificable, y es una referencia de licitación, no una promesa de mercado.
- El estudio de la Comisión Europea (marzo de 2026) sitúa en **94 %** los proveedores sanitarios
  que usan o planean usar IA, y señala el **diagnóstico** como la categoría más madura, con
  adopción proyectada cerca del **80 % en 2029**. La pierna regulatoria firme sigue siendo
  **MDR/IVDR** (sin cambios) más el Art. 50 del AI Act, ya aplicable desde agosto de 2026.
- **La oportunidad concreta:** NPIC demuestra que el cuello de botella no es el modelo sino la
  **red** —ingesta multi-escáner, identidad, cola de revisión, auditoría—. Eso es integración, es
  exactamente lo que caMicroscope (BSD-3) y el arnés permisivo cubren, y no choca con MDR/IVDR
  mientras el diagnóstico lo firme el patólogo. El substrato técnico del plano es además
  mayoritariamente europeo: tiatoolbox (Warwick), FAST (NTNU+SINTEF), STAMP (Dresde/Aquisgrán),
  torchstain (EIDOSLab, Italia), DeepSpot (ETH Zúrich), Sequencescape (Sanger).
#### c13 · Vigilancia poblacional — la región que escribió las plataformas, toda en copyleft

EMEA es donde se **construyeron** las dos plataformas de brote del mundo, y **ninguna es
permisiva**:

| Activo | Licencia (bytes) | Señal | Procedencia / oportunidad |
|---|---|---|---|
| [SORMAS-Foundation/SORMAS-Project](https://github.com/SORMAS-Foundation/SORMAS-Project) | **GPL-3.0** (35.147 B) | 333★/165f · push 11-27 | Alemania (financiación pública) · despliegues en África occidental. **La vertical más completa y más viva del plano** |
| [SORMAS-Foundation/SORMAS-DHIS](https://github.com/SORMAS-Foundation/SORMAS-DHIS) | GPL-3.0 (35.149 B) | 3★/8f | **El puente SORMAS↔DHIS2 ya existe y está abandonado desde 2023-04.** Es el hueco de integración más concreto de todo el pase |
| [INSaFLU/INSaFLU](https://github.com/INSaFLU/INSaFLU) | GPL-3.0 (35.149 B) | 44★/13f · push 11-26 | INSA (Portugal) · plataforma web instalable de vigilancia genómica |
| [genomicepidemiology/ARGprofiler](https://github.com/genomicepidemiology/ARGprofiler) | **Apache-2.0** | 33★/10f | DTU (Dinamarca) · **el permisivo del sub-plano AMR** |
| [pha4ge/hAMRonization](https://github.com/pha4ge/hAMRonization) | LGPL-3.0 (7.653 B) | 183★/37f · push 11-19 | Alianza internacional · normaliza salidas de predictores AMR |
| [sanger-pathogens/ariba](https://github.com/sanger-pathogens/ariba) | **GPL-3.0** (35.213 B) | 186★/61f | Wellcome Sanger (RU) · **parado 2023-10** · search decía NOASSERTION y es falso |
| [minvws/nl-covid19-data-dashboard](https://github.com/minvws/nl-covid19-data-dashboard) | **EUPL-1.2** (13.826 B) | 174★/43f | Ministerio neerlandés · **banda de licencia nueva en esta KB** |
| [cbg-ethz/cowwid](https://github.com/cbg-ethz/cowwid) | **CC BY-NC-SA 4.0** (19.128 B) | 9★/0f · push 11-16 | ETH Zúrich · **NonCommercial ⇒ NO adoptable**, y es el procedimiento, no el dato |
| [IDAS-Durham/JUNE](https://github.com/IDAS-Durham/JUNE) | GPL-3.0 | 58★/18f | Durham (RU) · ABM epidemiológico |

**Oportunidad principal de EMEA, y es de integración, no de modelo:** SORMAS es GPL-3 y la
derivada distribuida obliga, pero **desplegar y operar SORMAS para un cliente es perfectamente
legítimo**. El encargo con margen es el **puente SORMAS↔DHIS2** (abandonado hace tres años) y
la capa de narrativa sobre él, porque los países que usan SORMAS para brote usan DHIS2 para
rutina y hoy reconcilian a mano.

**África (dentro de esta región por vocabulario cerrado) — hueco medido y con nombre:**
`disease surveillance africa` → **15 repos**, el mejor con **3★**
([Saronzeleke/Africa_AGT](https://github.com/Saronzeleke/Africa_AGT), MIT, offline-first) y
[sarpong-md/africa-diseases-surveillance.github.io](https://github.com/sarpong-md/africa-diseases-surveillance.github.io)
(MIT, 2★); el resto 0–1★ y sin licencia. **El substrato africano no son repos de autoría
africana: son despliegues de DHIS2 y SORMAS.** La oportunidad es de implantación y
localización, no de producto.

**Regulación:** el **AI Act** es el ancla (alto riesgo: supervisión humana, transparencia,
documentación) junto al **EHDS**; estudio de la Comisión de marzo de 2026 sitúa el diagnóstico
como la tecnología más madura con adopción **hacia el 80% en 2029** y **94%** de proveedores
usando o planeando IA; informe de **WHO/Europa 2026** sobre preparación de la UE; la **OCDE**
recomienda vías de cumplimiento más claras entre GDPR, MDR y AI Act. **Consejo de venta
sostenido por quinto pase: apoyarse en MDR/IVDR y en el RSI, no en el instrumento nuevo.**
En el Golfo el estado es **piloto** («mucha experimentación», Mediclinic Middle East) y Egipto
avanza por casos de uso.

**No se localizó organización de GitHub del ECDC** (se probó `org:ECDC-Admin` y `org:EU-ECDC`,
y la consulta con `OR` entre cualificadores devolvió HTTP 422). Se registra como no medido, no
como ausencia.


#### c14 — Salud conductual: el hueco no biométrico del AI Act, y el español clínico abandonado

**Precisión regulatoria que cambia la propuesta:** la prohibición de reconocimiento de
emociones del **art. 5 del AI Act** cubre sólo **trabajo y educación**, y excluye los usos
médicos. El análisis especializado señala que el **análisis de sentimiento basado en texto**
—el de las apps y chatbots de salud mental— **queda fuera de la prohibición**, y que la
clasificación de alto riesgo (art. 6(2) + Anexo III 1(c)) alcanza a los sistemas de emociones
**sólo cuando usan datos biométricos**, con la salida del art. 6(3). Hay por tanto un espacio
real para sistemas **no biométricos**: ni prohibidos ni alto riesgo — con GDPR, MDR y derecho
de consumo aplicándose igual. ⚠️ Verificar en EUR-Lex el estado de la guía de la Comisión y
de las enmiendas del *digital omnibus* antes de fijar la clasificación en una propuesta.

Oportunidades:

1. **Diseñar la línea conductual como no biométrica a propósito.** Texto y escalas puntuadas en
   vez de voz, cara o fisiología. Es una decisión de arquitectura que mueve el producto de
   "alto riesgo" a "no clasificado", y es defendible documentalmente.
2. **Reanimar el español clínico.** `PlanTL-GOB-ES/lm-biomedical-clinical-es` (Apache-2.0) es
   **el único ancla permisiva en español** del plano y **lleva sin push desde 2022-11-16**.
   Fine-tuning y evaluación moderna sobre esa base, con licencia Apache limpia, es un activo
   diferencial para España y para toda la operación hispanohablante de Globant.
3. **Vía nórdica del formulario, bien resuelta.** `helsenorge/structor` (Norsk Helsenett) **no
   tiene licencia**; `StanfordBDHG/phoenix` (MIT) sí y declara el copyright original noruego.
   Para un cliente público europeo: usar phoenix, documentar la procedencia.
4. **Gobernanza y formación como entregable.** La Comisión reporta que **94 % de los proveedores
   sanitarios de la UE ya usan IA o planean usarla**, mientras Wolters Kluwer señala que la
   formación estructurada sigue siendo escasa y que algunos proveedores recurren a herramientas
   **no aprobadas ni validadas** ("shadow AI"). En conductual, con datos de categoría especial,
   ese desfase es el riesgo más vendible.
5. **MENA, fase temprana y declarada.** Un directivo de Mediclinic Middle East describe la
   adopción como "en fases muy tempranas" y el CIO de Cleopatra Hospitals sitúa la confianza
   como la barrera principal; los EAU anunciaron un marco nacional para despliegue de IA
   agéntica en la mitad de los sectores de gobierno en dos años. Entrada por piloto con
   gobernanza explícita, no por volumen.


#### c15 · Plantilla clínica — el reconocimiento es el cuello de botella, y tiene 16 oráculos en Alemania

- **El reloj del NHS es la oportunidad, y es de retención, no de reclutamiento.** El plan a 10
  años (julio de 2025) fija bajar el reclutamiento internacional del **34 % de las contrataciones
  a menos del 10 % para 2035**, y el *Long Term Workforce Plan* reconoce que la caída real no
  llega hasta **2030**: hasta entonces hay que **mantener el nivel actual**. Es decir, una década
  de presupuesto declarado para retención, productividad y formación propia. Nota de riesgo que
  conviene nombrar en la propuesta: sindicatos y colegios profesionales pidieron **pausar** el
  plan por considerar que depende demasiado de la IA — llegar con «IA que sustituye plantilla» es
  entrar por el lado en el que ya hay oposición organizada.
- **Alemania: vender gestión del reconocimiento, no del visado.** El cuello de botella declarado
  no es la inmigración sino el **reconocimiento de la titulación**, que es competencia de **cada
  Land**. Son **16 procedimientos distintos para la misma pregunta**, más el requisito de alemán
  en torno a B2. Es la forma canónica del oráculo no publicable (y la razón estructural de que no
  haya open source de credencialización), pero **sí** admite producto: seguimiento de expediente
  por Land, trazabilidad de plazos y preparación documental.
- **Anclar el directorio en la especificación oficial francesa.**
  [ansforge/IG-fhir-repertoire-offre-ressources-sante](https://github.com/ansforge/IG-fhir-repertoire-offre-ressources-sante)
  es **MIT y de la Agence du Numérique en Santé** — la guía FHIR del *Répertoire national de
  l'Offre et des Ressources en santé*. Mismo argumento que con gematik: *«anclado en la spec del
  Estado, no en nuestra interpretación»*, y el cliente lo verifica en dos minutos.
- **La obligación de reclutamiento ético no tiene software, y el obligado es el empleador.** El
  código de prácticas de Inglaterra incorpora como *red list* la lista de la OMS (**55 países** en
  la de 2023, con criterio publicado: densidad de médicos/enfermería/partería por debajo de la
  mediana de **49 por 10.000** y UHC SCI por debajo de **55**). Un empleador tiene que demostrar
  que no recluta activamente en esos países y hoy **lo hace a mano**. Aviso de temporalidad: el
  documento del Consejo Ejecutivo de la OMS de **marzo de 2026** presenta la metodología de la
  lista de 2026 con un resultado **en borrador de 36 países**, y al cierre de este pase la lista
  final **no estaba publicada**; el Reino Unido sigue aplicando la de 2023. **Construir contra la
  lista de 2023 y parametrizar la fuente**, no contra el borrador.
#### c16 · Cadena de suministro y trazabilidad (2026-12-01)

**Dos obligaciones vivas y una tercera con fecha en disputa.** EUDAMED pasó a obligatorio en
cuatro de sus seis módulos el **2026-05-28** (registro e identificación: fabricantes, importadores
y representantes autorizados necesitan número de registro único para poner producto en el
mercado), y los dispositivos ya comercializados debían registrarse antes del **2026-11-27** —
**la misma fecha que el último tramo de la DSCSA en EE.UU.** La FMD (medicamentos falsificados)
está en vigor desde 2019 y no se re-verificó en este pase.

- **Lo que NO se puede vender como fecha:** las obligaciones de alto riesgo del Reglamento de IA.
  Las fuentes **se contradicen** entre agosto de 2026 y, aparentemente más reciente, diciembre de
  2027 para sistemas autónomos y agosto de 2028 para IA embarcada en producto regulado tras el
  *Digital Omnibus*. ⇒ **se vende EUDAMED y FMD, que vencen; no el Reglamento de IA, que se mueve.**
- **El substrato se adelanta al instrumento, y es la primera vez en la KB:**
  `openepcis/openepcis-dpp-ready` (Apache-2.0, 15★) implementa **Pasaporte Digital de Producto**
  antes de que sea exigible. Para un cliente europeo es la pieza con la que se demuestra que la
  arquitectura no habrá que rehacerla.
- **Oportunidad específica:** `openregulatory/eudamed-api` (20★) es una referencia **no oficial** de
  la API de EUDAMED y **no tiene fichero de licencia** (push 2025-04). El hueco es un cliente de
  EUDAMED licenciado y mantenido — no existe.
- **Reino Unido aparte:** la MHRA creó en septiembre de 2025 una Comisión Nacional **no
  estatutaria** sobre regulación de la IA en salud, con marco previsto para 2026. No vinculante:
  es conversación, no obligación.

#### c17-M-EMEA — el plano del registro civil: un deber estatutario desde 2024 con CERO oferta abierta en la capa obligada

- **El deber existe y es duro:** desde el **9 de septiembre de 2024**, en **Inglaterra y Gales**
  toda muerte no derivada al *coroner* debe ser **revisada de forma independiente por un
  *medical examiner* o por el *coroner*** antes de poder registrarse. Se introdujo un **MCCD nuevo**
  (certificado médico de causa de muerte) y el plazo del informante pasó a contar **desde que el
  registrador recibe el MCCD del *medical examiner***, no desde la fecha de la muerte (cinco días).
  Base legal citada por las fuentes: *Medical Examiners (England) Regulations 2024*, *(Wales) 2024*,
  **Medical Certificate of Cause of Death Regulations 2024 (S.I. 2024/492)** y *National Medical
  Examiner (Additional Functions) Regulations 2024*.
- **Dos diseños de entrega en la misma jurisdicción:** Gales opera un **servicio centralizado**
  («All Wales Medical Examiner Service»); Inglaterra opera por **oficinas locales múltiples**. ⇒ un
  producto que asuma un solo punto de integración **no sirve para Inglaterra**.
- **Codificación:** **Iris** (Iris Institute / BfArM) lleva **más de 20 años** codificando
  mortalidad en ICD-10 y **está disponible para ICD-11 desde noviembre de 2025**, con dos modos
  (el usuario introduce códigos CIE-11 e Iris selecciona la causa básica, o Iris usa la **ICD-11
  Coding Tool API** de la OMS / un diccionario de texto a código).
- **La oferta abierta EXISTE pero está en las capas de al lado, no en la obligada.** Medido:
  [ONSdigital/crvs.pkg](https://github.com/ONSdigital/crvs.pkg) **MIT** (producción de estadística
  vital) y [HMPO/death-registration](https://github.com/HMPO/death-registration) **MIT**
  (*Crown Copyright*, 14 ficheros, delgado). **Ambos son del Estado británico y ninguno toca el
  escrutinio médico.** En la capa que la reforma de 2024 convirtió en obligatoria —la revisión por
  *medical examiner*— **no se localizó ningún repositorio abierto**.
- **Oportunidad, y es la más limpia de la región:** el *workflow* de escrutinio del *medical
  examiner* (cola de casos, evidencia de la revisión, interacción con el *coroner*, emisión del
  MCCD y traspaso al registrador) es **un deber estatutario de dos años de antigüedad, con dos
  topologías, sin incumbente abierto y con el Estado ya publicando en MIT a su lado**. El encargo
  es construir esa capa, y la licencia de la casa (MIT) ya está establecida por precedente propio.
- **⚠️ Cifra que NO debe venderse como adopción:** la ONS publica para **2025** que *6.141 muertes
  fueron certificadas por un medical examiner (**1,1 %** de todas las registradas)*, con **73,2 %**
  registradas en 14 días en Inglaterra y **54,3 %** en Gales. Ese 1,1 % **es incoherente con un
  deber universal de escrutinio** y lo más probable es que mida una categoría estrecha (el ME como
  *certificador*, no como *escrutador*). **Se imprime la discrepancia y no se usa como tasa de
  adopción.** No verificable aquí: `ons.gov.uk` y `legislation.gov.uk` no resuelven.


#### c18-M-EMEA — el plano de la ambulancia: Alemania tiene la oferta más densa de la región y la obtiene ESCUCHANDO LA RADIO, porque no hay API
- **El caso más revelador del pase, y es un modo de integración, no una licencia:**
  [Schrolli91/BOSWatch](https://github.com/Schrolli91/BOSWatch) (133★, 57 forks, GPL-2.0
  18.046 B `db296f2f7f35`) **decodifica el busca (POCSAG/FMS) del despacho alemán con `rtl_fm` y
  `multimon-NG`** — es decir, obtiene el dato operativo **por recepción de radio con un SDR**, porque
  del lado de la Leitstelle **no hay interfaz que un tercero pueda consumir**. Cuando la vía legítima
  de lectura no existe, la oferta abierta no desaparece: **se muda a la capa física.** Es el
  equivalente prehospitalario de la asimetría lectura/escritura que esta flota ya registró en legal.
- **El resto de la oferta alemana es real, mantenida y TODA de copyleft o contenido:**
  [jonas-koeritz/Taktische-Zeichen](https://github.com/jonas-koeritz/Taktische-Zeichen) (181★ —
  **el repo más estrellado del plano en toda la región** — CC-BY-4.0 18.649 B `95df2e956486`, push
  2026-11-18) y **no es software: son los signos tácticos en vectorial**;
  [abrain/einsatzverwaltung](https://github.com/abrain/einsatzverwaltung) (66★, GPL-2.0 18.026 B
  `39db8f9acf03`, push 2026-11-28) es un **plugin de WordPress para el informe PÚBLICO de
  intervenciones** — otra vez el lado lectura; y
  [SituationBoard/SituationBoard](https://github.com/SituationBoard/SituationBoard) (28★, AGPL-3.0
  34.523 B `0d96a4ff68ad`) es un **panel de alarma**, no un registro de paciente.
- **La única pieza regulatoria con artefacto abierto es la localización, no el registro clínico:**
  [erfurtjohn/advanced-mobile-location](https://github.com/erfurtjohn/advanced-mobile-location)
  (8★, GPL-3.0 35.149 B `3972dc9744f6`, sin push desde 2023-01-29) consume **AML** (Advanced Mobile
  Location), que el Código Europeo de Comunicaciones Electrónicas obliga a servir al 112. Un solo
  repo, un solo mantenedor, tres años sin tocar.
- **Reino Unido: el deber publica ESTADÍSTICA y la oferta abierta es su consumidora.** Todo lo
  ubicable analiza las series de NHS England —
  [etidojoseph/nhs-ambulance-handover-analysis](https://github.com/etidojoseph/nhs-ambulance-handover-analysis)
  (1★, **sin fichero de licencia**, retrasos de entrega en puerta de hospital) y
  [bairdj/ambstat](https://github.com/bairdj/ambstat) (R Shiny, sin licencia, sin push desde 2021).
  La especificación clínica existe pero **sólo como ESPEJO de un tercero**:
  [uk-gov-mirror/nhsdigital.FHIR-R4-AMBULANCE-DATA-SET](https://github.com/uk-gov-mirror/nhsdigital.FHIR-R4-AMBULANCE-DATA-SET)
  (0★, sin licencia) — el NHS **no mantiene la copia en GitHub**, la mantiene un espejo no oficial, lo
  que convierte cualquier dependencia en riesgo de procedencia.
- **Oportunidad realista:** vender **el conciliador de entrega en puerta** (*handover*) con evidencia
  fechada: el minuto de llegada, el minuto de traspaso de responsabilidad clínica y **la prueba de qué
  tramo del retraso es de la ambulancia y qué tramo es del hospital** — porque la serie pública mide
  la consecuencia y no reparte la causa, y ése es el dato por el que se discute el contrato.
- **Declarado vacío:** **cero** implementación abierta de un registro prehospitalario para Francia,
  España, Italia o Nórdicos en este pase; y `Utstein resuscitation registry` — la plantilla
  internacional de paro cardíaco — **devuelve CERO resultados en GitHub**. Hueco, no cobertura.
#### 🆕 c19-M-EMEA — el plano del órgano: la región tiene el mejor simulador del mundo, está validado, y NO TIENE LICENCIA
- **★★★ LA OPORTUNIDAD DE MENOR COSTE Y MAYOR RETORNO DE TODO ESTE PLANO, Y ES UN CORREO.**
  [hansdeferrante/Eurotransplant_ETKidney_simulator](https://github.com/hansdeferrante/Eurotransplant_ETKidney_simulator)
  implementa **ETKAS y ESP con las reglas vigentes desde 2021**, está escrito en Python 3.12, trae
  datos sintéticos (HLA generado de distribuciones haplotípicas alemanas en loci ABDR) y está
  **validado comparando resultados simulados contra los REALES de 2021-2024**, publicado en
  *Health Care Management Science* (`s10729-026-09799-x`). **Y NO TIENE LICENCIA NINGUNA** —
  verificado por bytes (escalera agotada en la raíz) y por el campo de la API (`NO-FIELD`).
  **El mismo autor SÍ licenció su simulador de hígado** (`Eurotransplant_ELAS_simulator`, **GPL-3.0**
  35.149 B `3972dc9744f6`, 2025-04). ⇒ No es un hueco de oferta: es **un hueco de gobernanza sobre
  oferta que ya existe y es de primer nivel mundial.** Acción: pedir el `LICENSE`. Mientras no exista,
  **leerlo como especificación** y reimplementar sobre base MIT (ver P54).
- **La fundación nacional suiza publica software clínico real, y la licencia manda en la
  arquitectura.** [Swisstransplant/EXAM](https://github.com/Swisstransplant/EXAM) (**AGPL-3.0**
  34.523 B `8486a10c4393`, push 2026-11-16) es un dashboard de **monitorización ex-vivo de injerto**
  (perfusión hipotérmica en riñón de donante fallecido) publicado en *PLOS Digital Health*, y
  [Swisstransplant/swt](https://github.com/Swisstransplant/swt) (**GPL-3.0** 35.149 B `3972dc9744f6`)
  **lee los datos crudos binarios/ASCII de las máquinas LifePort**. ⇒ **Es el mejor punto de entrada
  de la región para calidad de injerto, con una cláusula dura: AGPL ⇒ si lo ofrecéis COMO SERVICIO,
  el código va con él.** Decidlo en la primera reunión, no en la due diligence.
- **Dónde está el detalle de regla que genera trabajo:** en el **ESP** (European Senior Program) los
  riñones de donante ≥65 van a receptores ≥65 y **NO se usa tipaje HLA del donante**; en Alemania el
  receptor ≥65 **debe elegir ESP o ETKAS, son mutuamente excluyentes**; desde **marzo de 2021** los
  riñones ESP no colocados pasan a **asignación no estándar sobre la match list ESP sin filtrar**; y
  en **rescue allocation las ofertas son competitivas: se lo lleva el primer centro que responde.**
  ⇒ Cuatro reglas que un motor de asignación debe modelar y que **un estudio de mayo de 2026 ya usó
  para simular la eliminación del ESP** (mejoraba la espera de adultos jóvenes y empeoraba el acceso
  de mayores). **Ése es exactamente el informe que se vende** (P54).
- **El líder mundial no publica código.** España encadena **34 años** como líder en donación
  (**52,6 donantes pmp en 2024**, **6.335 trasplantes en 2025**, récord de **390 corazones**), con un
  presupuesto de la ONT de **~7 M€** y un modelo que la propia organización atribuye a **coordinación
  hospitalaria, formación y confianza pública, no sólo a la ley**; es además **el único país que ha
  trasplantado todos los tipos de órgano de donante en asistolia** (perfusión regional normotérmica).
  **Y no se ubicó ni una línea de código abierto de la ONT.** ⇒ El activo exportable de España es
  **el modelo organizativo**, y eso se instrumenta: cuadro de mando de coordinación hospitalaria y
  detección de donante potencial. **Hueco de oferta, no de demanda.** (Cifras vía publicación de la
  ONT recogida por terceros; `ont.es` **no resuelve** desde esta sesión.)
- **Substrato de intercambio cruzado del RU:**
  [jamestrimble/kidney_solver](https://github.com/jamestrimble/kidney_solver) (**GPL-2.0** 18.049 B
  `f148a40cd03c`, 9★/**12f** — más forks que estrellas, señal de reutilización) es **el matching que
  otros repos declaran reutilizar**. Y los índices británicos están en
  [johnasher/transplantr](https://github.com/johnasher/transplantr) (**GPL-3.0**, UK-KDRI 2012/2019,
  UK-KRRI) — **sin push desde 2022-06-01: fijad commit y copiad los tests.**
- **Hueco declarado:** **cero** código publicado por Eurotransplant, ONT, NHSBT o cualquier organismo
  asignador de la región como institución. Todo lo abierto es **de investigador o de fundación**,
  nunca del asignador. Hueco, no cobertura.

#### c20 (2026-12-04) — el plano de la sangre: la obligación con fecha, y el deber de un código que el Reglamento NO nombra

**El instrumento.** El **Reglamento (UE) 2024/1938 (SoHO)** sustituye a la Directiva de sangre
**2002/98/CE** y a la de tejidos y células **2004/23/CE**. **Se aplica desde el 7 de agosto de 2027**,
con provisiones anteriores (actos delegados **6-ago-2024**, Consejo de Coordinación SoHO
**7-ago-2024**) y posteriores (**sanciones 7-ago-2028**); el texto consolidado incluye un plazo de
cumplimiento de **8 de noviembre de 2027** para ciertas entidades, y la SoHO ya almacenada antes del
7-ago-2027 puede quedar exenta de ciertas obligaciones si se libera y distribuye antes del
**8 de agosto de 2029**.

**Los órganos están EXCLUIDOS, y eso fija la frontera con c19 por derecho:** el art. 2 excluye
«*organs intended for transplantation within the meaning of Article 3, points (h) and (q), of
Directive 2010/53/EU*», con el considerando 26 razonándolo por la **isquemia**; los **aloinjertos
vasculares compuestos (manos, caras)** cuentan como órganos. **Pero no es un muro:** las autoridades
SoHO deben enlazar la notificación de **SAR/SAE** con el sistema del **art. 11 de la Directiva
2010/53/UE** cuando un donante de SoHO **haya donado también órganos** ⇒ **Receta P61**.

**★★ LA CUÑA COMERCIAL DE LA REGIÓN, EN UNA FRASE.** El Reglamento obliga a aplicar un código de
trazabilidad **«unique within the Union and machine-readable where feasible»** y **NO NOMBRA ISBT 128**.
⇒ **La UE crea el deber y el único estándar maduro que lo satisface es de pago, con secreto comercial
y con cuota anual también para los FABRICANTES DE SOFTWARE.** El hueco no es técnico, es de licencia.

**La plataforma la corre el regulador y no publica código.** La Comisión «*shall establish, manage and
maintain a digital platform*» (**EU SoHO Platform**); el **Reglamento de Ejecución (UE) 2025/1467**
fija sus especificaciones técnicas; en los Estados miembros que la usen para registro, las entidades
**se registran directamente en ella**; se tratan datos personales incluidos **datos de salud,
pseudonimizados cuando sea necesario**, bajo el art. 76(1)-(5), y el público puede ver el subconjunto
publicable. **A diferencia de HMRC en enterprise 36 (diez repos Apache-2.0), aquí el regulador
construye y NO publica implementación de referencia** ⇒ ventana de servicio de integración.

⚠️ La afirmación de **retención de 30 años** circula en **una página de proveedor** y **NO se verificó:
no citarla.**

**Reino Unido.** El único código ISBT 128 abierto del mundo salió de aquí y de un solo servicio:
`DennisTsiang/BCPrinter` (MIT), hecho para el departamento de transfusión del **Royal Papworth
Hospital**, y sólo el **carácter de control**. ICCBBA mantiene un documento técnico **TB-007 «ISBT 128
and the Single European Code»**, señal de que la convivencia entre el código europeo y el estándar de
pago es un problema reconocido. En septiembre de 2026 la **National Commission on AI in healthcare**
británica emitió **44 recomendaciones** sobre aprobación y seguimiento de dispositivos de IA.

⚠️ **Calendario de IA de la UE EN CONFLICTO, no resuelto:** un «Digital Omnibus on AI» de julio de 2026
se reporta desplazando las obligaciones de alto riesgo a **diciembre de 2027** (sistemas autónomos) y
**agosto de 2028** (IA embebida en productos regulados, dispositivos médicos incluidos), mientras otras
fuentes mantienen **agosto de 2026**. **No presentar ninguna como firme.** El **EHDS** empezó a
aplicarse en **marzo de 2026** de forma escalonada. Los dispositivos de IA siguen sujetos al AI Act
**además** de MDR/IVDR.

**Oportunidad EMEA:** encargo de **VENTANA** — quedan ~8 meses hasta el 7-ago-2027 y ~20 hasta las
sanciones. Lo vendible: (a) el **puente SoHO↔órganos** (P61), que nadie cubre; (b) la decisión
*licenciar ISBT 128 vs. código propio conforme al deber de unicidad*, que es una decisión de coste
documentable; (c) integración contra la EU SoHO Platform sin SDK público.


#### Cribado neonatal (c21, 2026-12-04) — la región que tiene el programa genómico más grande del mundo Y la oferta abierta del plano

- **Generation Study (Genomics England), el activo regulatorio-científico más grande del plano:**
  secuenciación de genoma completo de **100.000 recién nacidos** en el NHS. Reclutamiento **hasta
  final de diciembre de 2026** y devolución de resultados **hasta final de marzo de 2027**; protocolo
  **v10.0 de 18-sep-2026**. A **31-ago** se habían devuelto resultados de **más de 64.000** recién
  nacidos, **225 positivos**; en marzo de 2026 eran 52.000 reclutados y 36.000 resultados con 128
  posibles condiciones. Rendimiento citado: **~1 de cada 200 bebés** con un hallazgo accionable.
  ⚠️ **Son cifras intermedias y NO hay artículo de resultados revisado por pares: no presentarlas como
  resultado final del estudio.**
- **Marco de IA, con la fecha movida:** el **Reglamento de IA** es de aplicación general desde el
  **2-ago-2026**, pero **tras el acuerdo del «omnibus» de simplificación las obligaciones de alto
  riesgo del Anexo III pasan al 2-dic-2027** (y a ago-2028 las de sistemas embebidos en productos
  regulados). ⇒ **un clasificador de cribado tiene MÁS margen del que el calendario original sugería,
  y eso cambia la secuencia de inversión.**
- **European Health Data Space, Reg. (UE) 2025/327**, en vigor desde marzo de 2025: abre una vía
  gobernada de acceso a datos sanitarios **pseudonimizados** para entrenar y validar IA. **Es la pieza
  que compensa la falta de dataset público del plano** (ver Trend 39) — y por tanto **la palanca
  regional más importante de este plano en EMEA.**
- Además: **plan de trabajo NDSG 2026-2028 de la EMA** sobre datos e IA; marco de la **MHRA** para IA y
  dispositivos; y la **ley italiana 132/2025**, que exige responsabilidad clínica humana y
  comunicación al paciente cuando se usa IA. ⚠️ El estado de los nodos de la **Genomic Data
  Infrastructure** es **CONTRADICTORIO** entre fuentes (15 nodos vivos vs «en camino para finales de
  2026»): **no citar sin verificar.**
- **Suministro: EMEA es la región que escribe el código de este plano.** Los tres repos `nf260/*` de
  calidad de gota de sangre seca (GPL-3.0, activos en oct-nov 2026, del estudio de Cardiff),
  **[crs4/hl7apy](https://github.com/crs4/hl7apy)** (MIT, 284★, el parser HL7 v2 del plano) y
  **[mljadama/maternal-health-risk-alert](https://github.com/mljadama/maternal-health-risk-alert)**
  (BSD-3-Clause). Fuera de la UE, el dataset CTU-UHB que sostiene los 275 repos de CTG es checo.
- Cobertura citada por la OMS en la región: **Egipto** criba hipoacusia e hipotiroidismo congénito.

**HUECOS DECLARADOS DE MI COBERTURA EN EMEA:** ⚠️ **NO SE PUDO LEER NINGÚN TEXTO REGULATORIO PRIMARIO**
(ver la nota de instrumento del pase c21). No se localizó un **programa de cribado neonatal de ámbito
UE** — el cribado es competencia nacional, y **no se midieron los paneles nacionales uno a uno**.


#### Final de vida y larga duración (c22, 2026-12-05) — CUATRO PAÍSES PUBLICAN EL MEJOR ACTIVO DE SU PLANO Y TRES DE LOS CUATRO LO HACEN SIN LICENCIA

**Regulación medida.** No hay un instrumento europeo único equivalente a HOPE. El marco transversal
es el **Reglamento de IA de la UE**, *progresivamente vinculante* y con el cumplimiento demostrado
**en gran medida por autoevaluación**. El informe de **la OMS/Europa de 2026** —primera foto de la
IA sanitaria en los 27— halla que **los 27 reconocen la mejora de la atención como motor**, que
**menos de la mitad de los Estados miembros ha creado puestos de IA y datos** en sanidad, y que
**sólo el 43% de los profesionales declara uso real**. ⚠️ **La búsqueda específica de regulación
europea de paliativos y larga duración NO devolvió nada utilizable: hueco declarado, no rellenado.**

**Oferta medida, y el patrón es de licencia, no de capacidad.** Cuatro activos nacionales, **tres sin
derecho de redistribución**:
[IKNL/PZP-FHIR-R4](https://github.com/IKNL/PZP-FHIR-R4) (**sin licencia**) es la **IG FHIR nacional
de planificación anticipada de cuidados de Países Bajos**, del instituto del cáncer;
[nuts-foundation/application-on-nuts-acp-pzp](https://github.com/nuts-foundation/application-on-nuts-acp-pzp)
(**sin licencia**) su aplicación sobre Nuts;
[jokkehasathl/icare4old_crosswalks](https://github.com/jokkehasathl/icare4old_crosswalks)
(**sin licencia**) es el crosswalk **MDS ↔ interRAI** del proyecto **I-CARE4OLD** de Horizonte
Europa; y **★ [connexiadev/Vodamep](https://github.com/connexiadev/Vodamep)** (**sin licencia**,
vivo en 2026-02-11) es la *Vorarlberger Datenmeldung Pflege*, **el ÚNICO repo del mundo que
implementa una presentación regulatoria real de este plano** — y está en un Land austríaco de
400.000 habitantes.

**Las dos excepciones con licencia limpia son instructivas:**
[RegioneUmbria-RCB/SISO](https://github.com/RegioneUmbria-RCB/SISO) (**EUPL-1.2, 13.865 B**, 0★), un
gobierno regional italiano publicando su sistema de servicios sociales, y
[clarvia-org/clarvia-graph](https://github.com/clarvia-org/clarvia-graph) (**EUPL-1.2, 13.827 B**,
13★, **pusheado el 2026-12-04**), que cubre los **trámites posteriores al fallecimiento en 196
países**. **Las dos son EUPL-1.2: en EMEA el licenciante público elige EUPL, y eso significa
desplegar y modificar sí, empotrar en cerrado no.** El multiagente del plano es alemán y
**sin licencia** ([goldikolb/Pflegeheim_Ernaehrungsmanagement_Crew](https://github.com/goldikolb/Pflegeheim_Ernaehrungsmanagement_Crew),
CrewAI, enfermera + médico + dietista en residencia).

**Oportunidad.** **Pedir licencia antes de construir: es la acción de mayor retorno de la región.**
`Vodamep` es el precedente exacto de lo que el resto del plano necesita y el bloqueo es
administrativo. Después, **P68 con el crosswalk MDS↔interRAI reimplementado** (no redistribuido), que
es la pieza que haría comparables Europa y EEUU y que hoy no se puede entregar.

**HUECOS DECLARADOS DE EMEA:** **Reino Unido, Francia, España, Nórdicos y Polonia NO LOCALIZADOS** en
la capa de oferta de este plano (`"soins palliatifs"` **4**, `palliatieve` **3**,
`"cure palliative"` **1**; `palliativ` da 353 brutos dominados por la colisión alemana de
*Palliativ-* en literatura y por `Pflege`=cuidado en contextos no sanitarios). **No se midió
Oriente Medio ni África.** No se leyó el texto primario de ninguna norma, ni el informe de la
OMS/Europa de 2026 (**`who.int` no resuelve desde esta red**).

#### Sepsis (c23, 2026-12-05) — LA REGIÓN TIENE EL MEJOR *BUNDLE* DEL MUNDO Y CASI NINGÚN CÓDIGO, Y ALEMANIA ESTÁ EN CERO

**Lo que la región aporta al plano es el CRITERIO, no el software.** El **Sepsis Six** británico es el
*bundle* más usado del plano fuera de Estados Unidos —es el que implementa el único sistema permisivo
real del mundo, y lo implementa **en Tailandia**— y el **NEWS2** del *Royal College of Physicians* es
la escala de deterioro de referencia. **Medido: `sepsis six` 15 repos, y el único vivo y permisivo que
calcula NEWS2 según la especificación del RCP es
[`Eddiegah/harbinger`](https://github.com/Eddiegah/harbinger) — MIT verificada por bytes (1.072 B →
1.020 B / fe2a9817987f), 2026-09-02, 1★.** Es poco, pero es correcto y es adoptable.

**Y el dato que ordena la región: ALEMANIA, su mayor mercado sanitario, está en CERO.** `Sepsis-Leitlinie`
**0** y `Sepsis Bundle Deutschland` **0**. **España tiene tres** (`Código Sepsis` **3**), que es el
nombre del programa español, y la academia europea aporta los dos modelos de referencia
([`BorgwardtLab/mgp-tcn`](https://github.com/BorgwardtLab/mgp-tcn) BSD-3, 71★, y
[`mmr12/MGP-AttTCN`](https://github.com/mmr12/MGP-AttTCN) MIT, 25★) — **los dos parados**.
`NICE sepsis NG51` **0**.

**EL ENCARGO:**
1. ★ **El activo regional es el CRITERIO FORMALIZADO, y nadie lo ha empaquetado.** Sepsis Six y NEWS2
   están publicados y son estables; **no hay librería de referencia mantenida de ninguno de los dos**
   (frente al pediátrico, donde `phoenix` sí existe). **Una librería NEWS2 + Sepsis Six, permisiva,
   probada y versionada contra la especificación del RCP es un activo pequeño, barato y sin
   competencia abierta** — y es reutilizable en todos los encargos del plano, incluidos los de otras
   regiones, porque el *bundle* viajó.
2. **Alemania es el encargo greenfield de la región**, y hay que entrar por el criterio, no por el
   producto: cero oferta abierta, mercado grande, y una vía de entrada clara vía las guías de la AWMF
   (**no leídas**, ver huecos).
3. ⚠️ **NO fechéis el AI Act en material de cliente.** Las fuentes de este pase **se contradicen**: la
   aplicación general del Reglamento de IA es el **2-ago-2026**, varios boletines dan por efectivas las
   obligaciones de alto riesgo sanitario en esa fecha, **y una guía posterior (9-sep-2026) sostiene que
   el Digital Omnibus las desplazó al 2-dic-2027 (Anexo III) y al 2-ago-2028 (Anexo I, producto
   sanitario)**. **Conflicto sin resolver, y lo dejo como conflicto.** El EHDS está en vigor desde
   marzo de 2025 y se solapa con MDR y AI Act.

**HUECOS DECLARADOS DE EMEA EN ESTE PLANO:** **no se leyó NINGÚN texto primario** — ni NICE NG51, ni
las guías de la AWMF alemanas, ni el programa Código Sepsis español, ni el *Sepsis Six* original del UK
Sepsis Trust (**ninguno de esos hosts resuelve desde esta red**). **FRANCIA, ITALIA, NÓRDICOS, PAÍSES
BAJOS, POLONIA Y ORIENTE MEDIO Y ÁFRICA: NO MEDIDOS.** **Consultas en alemán, francés, italiano y
neerlandés: NO EJECUTADAS salvo `Sepsis-Leitlinie` y `Sepsis Bundle Deutschland`** — y dado que la
oferta alemana midió 0 con dos consultas, **ese 0 es débil y hay que reconfirmarlo con terminología
clínica alemana real antes de venderlo como greenfield.**



#### Infección asociada a la asistencia y vigilancia IAAS (c24, 2026-12-06) — LA REGIÓN PIDE AUTOMATIZAR POR ESCRITO Y NO TIENE **NADA** ABIERTO: EL CONTROL SIN DINERO

**EMEA es el contraste limpio de Norteamérica en esta plano, y lo es por una variable sola: hay
mandato de MÉTODO pero no hay palanca de PAGO.**

**Lo que existe del lado de la obligación (resultado de búsqueda con fuente nombrada):**

- El **ECDC** publicó el **2026-05-05** una **propuesta de guía de la UE para el establecimiento y
  la implementación de programas de prevención y control de infecciones** en asistencia sanitaria.
  Un resumen de esa guía sostiene que coloca la **vigilancia de IAAS en el centro** del PCI y
  **reclama más digitalización, más automatización y acceso oportuno a datos de calidad**.
  ⚠️ **Ese resumen es un blog de tercero: la guía primaria NO se pudo leer desde esta red** (ver
  el bloque de no citables).
- La red de vigilancia es **HAI-Net**, junto a ESAC-Net, EARS-Net y EURGen-Net. **La encuesta de
  prevalencia puntual (PPS) de hospitales de agudos más reciente que se localizó cubre 2022-2023 y
  se publicó en mayo de 2024; NO se localizó una ronda de 2026.**
- El ECDC mantiene **`hyFive`**, herramienta digital de monitorización de higiene de manos.
- ⚠️ **La fecha de aplicación del AI Act a sanidad sigue siendo un conflicto de fuentes sin
  resolver, heredado de c23. NO SE DATA EN MATERIAL DE CLIENTE.**

**Lo que existe del lado de la oferta (primera mano, 2026-12-06):**

| Consulta | `total_count` |
|---|---|
| `HAI-Net ECDC` | **0** |
| `ECDC surveillance infection` | **1** |
| `Krankenhausinfektion Surveillance` | **0** |
| `KISS Surveillance Krankenhaus` | **0** |
| `Hygiene Surveillance Klinik Infektion` | **0** |
| `infection nosocomiale surveillance` | **1** |
| `WHO infection prevention control` | **1** |

**Los dos únicos activos regionales localizados, y hay que decir lo que son:**

- **`UKHSA-Internal/coronavirus-hospital-onset-dashboard`** — **MIT**, leído por bytes (1.078 B →
  1.020 B / `fe2a9817987f`), 3★, rama `master`, **push 2020-09-03**. Panel R Shiny que produce
  recuentos **a nivel de *Trust*** de COVID de inicio hospitalario. ⚠️ **Es el único repo de
  agencia sanitaria europea con licencia permisiva del plano, y está PARADO desde 2020.** Es
  precedente de método y de licencia, **no base de código viva**.
- **`dplachouras/HAINET-ICU-surveillance-analysis`** — el único repo del mundo que nombra
  **HAI-Net** en su título. **SIN LICENCIA** (14 variantes probadas en la rama por defecto
  verificada `main`), 0★, push 2026-10-15. ⛔ **No adoptable.**

**Y el que parecía serlo y NO lo es — ⚠️ corrección de instrumento de esta región:**
**`areedv/epivakt`** (Noruega, «el objetivo de epivakt es apoyar el análisis en vigilancia de
IAAS») aparece como `NOASSERTION` y **tiene `DESCRIPTION`**, que es exactamente donde c23 enseñó a
buscar la concesión en los paquetes de R. **Se leyó, y lo que hay dentro es el ESQUELETO SIN EDITAR
de `usethis`:** `License: \`use_mit_license()\`, \`use_gpl3_license()\` or friends to pick a license`,
con el `Title` todavía en `What the Package Does (One Line, Title Case)`. ⇒ ⛔ **No concesión. Es
un paquete sin empezar.**

**Línea de venta de la región, y es distinta de la de Norteamérica:** aquí nadie paga una multa por
no notificar, así que **el argumento no es exposición financiera, es coste de PPS**. La región mide
por **encuestas de prevalencia puntual**, que son campañas manuales periódicas; el producto que
compra un hospital europeo es el que **convierte una campaña de PPS en vigilancia continua con el
mismo personal**. El regulador ya lo pidió por escrito en mayo de 2026 — **se cita la petición del
ECDC, no una penalización que no existe.**
#### Registro de tumores, mCODE y EHDS (c25, 2026-12-06) — LA REGIÓN TIENE EL MARCO DE DATOS MÁS AMBICIOSO DEL MUNDO, SU ÚNICA PIEZA PERMISIVA DEL PLANO LLEVA TRES AÑOS PARADA, Y LA RED DE REGISTROS NO PUBLICA CÓDIGO

**La oferta abierta del plano en EMEA es UNA pieza y está muerta de actividad:**
[`ExaNLP/sket`](https://github.com/ExaNLP/sket) (**MIT** 1.063 B → 1.020 B / `fe2a9817987f`, **13★**),
extracción semántica de informes de **patología** del proyecto europeo **ExaMode** — **sin push desde
2023-04-18.** ⇒ **Una sola pieza, permisiva, de un consorcio europeo financiado, y parada hace más de
tres años: la región aportó el método y no lo mantuvo.**

⛔⛔ **AUSENCIA MEDIDA Y DECLARADA, PORQUE UN HUECO INFORMADO VALE MÁS QUE EL SILENCIO:
`ENCR cancer registry europe` devuelve **0 repositorios**. La **European Network of Cancer
Registries** —el cuerpo que coordina los registros del continente— **no tiene presencia de código
localizable en GitHub.** Y `cancer registry` restringido a instrumentos europeos no devolvió ninguna
agencia nacional con herramienta publicada. ⇒ **La región que más regula el dato sanitario es la que
menos código de registro publica.**

**El marco regulatorio, con las fechas EN CONFLICTO LISTADAS Y NO PROMEDIADAS:**

- **EHDS (Espacio Europeo de Datos Sanitarios):** **en vigor el 26 de marzo de 2025.** Una fuente dice
  que **empezó a aplicarse en marzo de 2026** con calendario escalonado «que se extiende a la próxima
  década»; otra sitúa la obligación de compartir para **uso secundario desde 2029**. ⚠️ **Tres
  lecturas, ninguna reconciliada. NO SE CODIFICA UNA FECHA.**
- **«Digital Omnibus on AI»: en vigor en julio de 2026, y APLAZA los requisitos de alto riesgo** —
  sistemas autónomos a **diciembre de 2027**, IA dentro de productos regulados como los **dispositivos
  médicos** a **agosto de 2028**.
- **Cancer Image Europe:** acceso previsto a **60 millones de imágenes de cáncer para finales de
  2026** como recurso transfronterizo. ⚠️ **Fuente secundaria (boletín), sin confirmar contra material
  de la Comisión.**
- La **European Cancer Organisation** pide por escrito **acceso estandarizado a datos entre registros
  de cáncer**; y una declaración de posición sobre IA en cáncer de pulmón sitúa la IA aún en fase
  temprana **porque el dato está protegido y repartido entre clínicas y países**.

**Línea de venta de la región, en una frase:** el aplazamiento del Omnibus **da una ventana de
ingeniería, no una excusa**. ⇒ **Se vende conformidad mCODE sin redistribuir la norma (`P83`): perfiles
propios del cliente generados desde la especificación, `mcode-coverage-checker` (Apache-2.0) como
puerta en CI, y diseño para uso secundario desde el primer día.** ⚠️ **Y el aviso de licencia que en
esta región es decisivo: la IG de mCODE NO TIENE LICENCIA (Trend 64), así que el artefacto conforme
tiene que ser del cliente, no una copia de la norma. En Alemania esta KB puede anclar en `gematik`
porque su spec es Apache-2.0; aquí NO existe ese ancla.**

⚠️ **HUECOS DE ESTA REGIÓN QUE DECLARO SIN RESOLVER: África no medida (TERCER pase consecutivo de la
flota); Alemania, Francia e Italia no medidas por separado en este plano; y queda sin buscar si algún
registro nacional europeo (los nórdicos son los candidatos obvios por su tradición de registro
poblacional) publica su conector como open source.**

#### Enfermedad rara, ORPHAcode y EHDS (c26, 2026-12-07) — ★★★ LA REGIÓN TIENE LA INFRAESTRUCTURA DE CODIFICACIÓN MÁS COMPLETA DEL MUNDO Y **NO** TIENE EL MANDATO, Y SU ACTIVO MÁS INFRAVALORADO ES UN CÓDIGO PARA «SIN DIAGNÓSTICO»

- **Lo que SÍ hay, medido:** los **ORPHAcodes** están en los elementos de dato comunes de **todos los
  registros de las European Reference Networks**; los conjuntos de códigos se incorporaron al
  **My Health@EU Master Value Sets Catalogue**, lo que *«sienta las bases»* para el futuro **EHDS**; el
  proyecto **OD4RD**, cofinanciado por **EU4Health**, promueve la implantación de ORPHAcodes en
  hospitales con centros miembros de ERN.
- ⛔ **Lo que NO hay: el ORPHAcode NO está en el texto legal del EHDS.** La encuesta del proyecto
  **JARDIN** dice que integrarlo en el marco legal del EHDS *«permitiría»* la captura consistente en el
  punto de atención —formulación que implica que **aún no está**— y añade que **muchos carecen de
  mandatos nacionales exigibles**.
- 🥇 **EL ACTIVO QUE NADIE USA: `ORPHA:616874`**, el código que **RD-CODE** recomienda para el trastorno
  raro **sin diagnóstico determinado tras investigación completa**, con la advertencia de que **hacen
  falta guías para su uso homogéneo**. Sus ficheros están en
  [`orphanet-rare-diseases-issues/RD-CODE`](https://github.com/orphanet-rare-diseases-issues/RD-CODE)
  bajo **CC BY 4.0 verificada por bytes** (376 B / `f0d3734b6fa3`) **mientras la API dice `NOASSERTION`:
  un filtro automático habría tirado el único artefacto redistribuible del plano en la región.**
  ⇒ **Un código para «aún no sabemos» CREA EL DENOMINADOR DEL NEGOCIO: hasta que existe, el paciente sin
  diagnóstico es invisible a cualquier consulta y no se puede cuantificar ni priorizar. Esa guía de uso
  es un entregable que no existe, con licencia redistribuible y comprador identificado (hospitales ERN
  vía OD4RD).**
- ⛔ **Y la pieza de licencia que hay que evitar EN ESTA REGIÓN: [`BIH-CEI/rarelink`](https://github.com/BIH-CEI/rarelink)
  (Berlin Institute of Health / Charité) presenta un «Apache-2.0» con la **4(d) reescrita**, la frase del
  `NOTICE` **borrada** y una **subcláusula (e) inventada**. NO es Apache-2.0.** 🟢 **Su hermano
  [`BIH-CEI/rd-cdm`](https://github.com/BIH-CEI/rd-cdm) **SÍ** es MIT limpio (1.121 B / `c9359cbff49a`):
  misma organización, usa el segundo y no el primero.**
- ⚠️ **Huecos declarados: varias fuentes son de hace más de 1.000 días y ninguna es texto legal vigente.
  El estado 2026 del EHDS respecto al ORPHAcode queda NO VERIFICADO. Francia, España, Italia, Alemania y
  los nórdicos NO se midieron por separado en este plano, y ÁFRICA Y EL GOLFO SIGUEN SIN ALCANZAR.**


#### Rehabilitación, CIF y § 37 SGB IX (c27, 2026-12-08) — ★★★ ALEMANIA OBLIGA A **CERTIFICAR** UN SISTEMA DE CALIDAD ORIENTADO A LA CIF **SIN PRESCRIBIR NINGÚN FICHERO**, Y ESA ES LA CASILLA MÁS LIMPIA DEL PASE

**El deber alemán, que es el más cerca que está el mundo de una obligación de CIF utilizable.** El
**§ 37 Abs. 1 SGB IX** obliga a los `Rehabilitationsträger` a acordar **recomendaciones conjuntas** para
asegurar y desarrollar la calidad de las prestaciones de participación **y a realizar ANÁLISIS
COMPARATIVOS DE CALIDAD**. El **§ 37 Abs. 3** obliga a las instalaciones de rehabilitación con ingreso a
**operar y CERTIFICAR un sistema interno de gestión de calidad**. El acuerdo **QS-Reha** (versión de
2025) lista como indicador de calidad los **conceptos orientados a la CIF y a la participación**, y la
documentación de la **BAR** define la calidad de las prestaciones de participación como orientada al
**modelo biopsicosocial de la OMS (CIF)**.

🔵 **EL HALLAZGO VENDIBLE, Y ES UNA FORMA DE DEBER QUE ESTA KB NO HABÍA MEDIDO: la CIF está NOMBRADA
dentro de una obligación CERTIFICADA, pero NO ENCONTRÉ regla de reporte estructurado ni formato digital.
Es un deber de SISTEMA, no de FICHERO.** ⇒ **Donde el deber no tiene formato, el FORMATO ES EL
PRODUCTO.** Y el § 37 Abs. 1 pide además **análisis comparativos**, es decir, un cliente que por
definición necesita datos comparables entre instalaciones — que hoy no lo son.

🟢 **Y eso explica la forma de la oferta alemana, que de otro modo parecería un accidente:** la pieza
alemana del plano **no es un generador de instrumento, es un DATASET** —
[`mad-lab-fau/gaitmap-datasets`](https://github.com/mad-lab-fau/gaitmap-datasets) (**MIT**, 1.072 B,
12★, MaD-Lab de la FAU Erlangen). **Donde el deber no tiene formato, la ingeniería se va al dato.**
Es el mismo razonamiento estructural que c22 aplicó al final de la vida, con el signo invertido.

**El resto de la oferta permisiva de la región, toda verificada por bytes en este pase:**

| Repo | Licencia (bytes) | ★ | Origen | Nota |
|---|---|---|---|---|
| [knowledge-ukraine/medlocalgpt](https://github.com/knowledge-ukraine/medlocalgpt) | **BSD-3-Clause-Clear** (1.687 B, «The Clear BSD License», © 2023 Kyrylo Malakhov) | 15 | **Ucrania** | Agentes LLM para rehabilitación física y telerrehabilitación. ⚠️ **La variante *Clear* NIEGA EXPLÍCITAMENTE la concesión de patentes: no es la BSD-3 corriente y hay que decírselo al cliente.** |
| [cltl/aproof-icf17-classifier](https://github.com/cltl/aproof-icf17-classifier) | **MIT** (1.103 B, © 2021 CLTL) | 0 | **Países Bajos** (VU Amsterdam) | **El único del plano que ataca la NOTA CLÍNICA REAL**, en neerlandés, y asigna nivel de funcionamiento CIF |
| [cltl-students/Susana_Chen…ICF_Classification](https://github.com/cltl-students/Susana_Chen_From_9_to_17_Categories_Weakly_Supervised_Sentence-Level-ICF_Classification) | **MIT** (1.103 B) | 0 | **Países Bajos** | Escalado de 9 a 17 categorías CIF, débilmente supervisado, a nivel de frase |
| [UCL/AstroBalance](https://github.com/UCL/AstroBalance) | **MIT** (1.082 B, © 2025 **University College London**) | 1 | **Reino Unido** | Exergames de rehabilitación **vestibular pediátrica**. **Licenciante institucional ⇒ citable ante un comité clínico** |
| [MITEL-UNIUD/icf-model](https://github.com/MITEL-UNIUD/icf-model) | 🔴 **SIN LICENCIA** | 1 | **Italia** (Udine) | Modelo OWL de la CIF con artículo en PMC. **Parado 5 años y sin concesión** |

⇒ **EMEA aporta la mejor oferta de LECTURA del plano (dos clasificadores MIT sobre nota clínica real) y
CERO oferta de ESCRITURA de instrumento**, que es coherente con que su deber no tenga fichero.

**Contexto de adopción (fuente secundaria):** un estudio de la Comisión Europea de marzo de 2026 reporta
que el **94 % de los proveedores sanitarios** ya usa o planea adoptar soluciones de IA, y proyecta
diagnóstico con IA cerca del **80 % en 2029**; su mapeo de mercado identifica **690 proveedores de salud
digital, de los cuales 196 con sede en la UE27 y 345 en EEUU**. La OMS Europa publicó en 2026 un informe
de preparación nacional, y cita que **cerca de tres cuartos de los países de la UE** declaran usar
diagnóstico asistido por IA con formación estructurada aún limitada. El **AI Act** impone a los sistemas
de alto riesgo supervisión humana, transparencia y documentación.

⚠️ **LÍMITES: no leí el texto del § 37 SGB IX ni el acuerdo QS-Reha** — todo viene de comentario
(`reha-recht.de`, BAR, `qs-reha.de`). **No busqué si algún `Rehabilitationsträger` publica su
instrumento de QM como open source.** **Reino Unido (más allá de UCL), Nórdicos, Francia e Italia no se
censaron en consulta propia.** Y **no se corrió consulta en alemán ni en francés clínico sobre este
plano**, que es el mismo hueco que c26 declaró para la enfermedad rara.

#### Dosis de radiación, Euratom y NRD (c28, 2026-12-09) — ★★★ LA OBLIGACIÓN **MÁS ANTIGUA Y LA ÚNICA VINCULANTE** QUE ESTA KB HA MEDIDO (27 ESTADOS), Y LO QUE LA COMISIÓN PUBLICÓ EN 2026 ES UNA **RECOMENDACIÓN SIN FECHA**

**El instrumento duro:** Directiva **2013/59/Euratom** (refundición de un régimen de exposiciones médicas
que arranca en 1997), **art. 7** — los Estados aseguran *el establecimiento, la revisión periódica y el
uso* de **niveles de referencia para diagnóstico** — y **art. 56** — cuando los NRD se superan **de forma
sistemática**, hay **revisión local** y **acción correctora sin demora indebida**. **Vinculante por
TRANSPOSICIÓN en los 27**, con la consecuencia práctica de siempre: **la obligación concreta la escribe
cada Estado**, y por eso el entregable se bifurca por país.

**Lo nuevo de 2026, y es blando:** **Recomendación (Euratom) 2026/403 de la Comisión, de 23 de febrero de
2026**, relativa al **establecimiento, la revisión y la utilización de NRD en los exámenes de
radiodiagnóstico y los procedimientos de radiología INTERVENCIONISTA**. Se apoya en **ICRP 135** y hace
notar que el concepto de NRD **no incluía explícitamente la radioterapia guiada por imagen (IGRT)**.
🔴 **ES UNA RECOMENDACIÓN: NO VINCULANTE Y SIN PLAZO.** ⇒ **Tercera confirmación del patrón de esta KB:
cuando el regulador quiere movimiento rápido publica método, no obligación.**

**Reino Unido, que es donde está el dinero visible:** **IR(ME)R 2017**, **anexo 2(e)** — el empleador debe
tener **procedimiento de evaluación de dosis al paciente**; la **CQC** inspecciona; **auditoría de dosis
cada ~3 años** (dato de fuente secundaria, `G28-2`).

🥇 **Y EL DATO DE COMPRA DEL PASE ESTÁ AQUÍ, EN UN PLIEGO:** un anuncio de licitación del **NHS** de 2025
contrata a un proveedor de **física médica** para entregar un **«annual dose survey — data extraction,
analysis and report»** y **asistir a las visitas de la CQC**, con contrato del **2026-01-01 al
2028-12-31.** ⇒ ***!!! **EL OBLIGADO NO ESTÁ COMPRANDO SOFTWARE: COMPRA HORAS DE EXPERTO CON ENTREGABLE DE
INFORME ANUAL. Primera vez en esta KB que el presupuesto de un plano aparece en un documento de
contratación en vez de en un informe de mercado — y cambia el producto: extracción + análisis + informe,
recurrente, no una licencia.*** !!!***

⇒ **LA OPORTUNIDAD: el informe anual de dosis como servicio (`P98`), con la tabla de equivalencia por país
como extra (`P102`), montado sobre `dozimetrix`/OpenREM + `AKaturu/dicom-dose-audit` (MIT) + la capa de
presentación de `nabihah-rahman/rdsr-project` (MIT).** 🟢 **Y el argumento de entrada que ningún
competidor tiene: la objeción Highcharts contra OpenREM está muerta desde 2025-12-02 y lo verifiqué en el
`requirements.txt` (Trend 94); lo que sí hay es Django 3.2 EOL, que es presupuestable.**

⚠️ **ORIENTE MEDIO — PRIMER DATO EN SEIS PASES Y ES INDIRECTO:** los NRD de **SFDA (Arabia Saudí)**,
**FANR (EAU)** y **GAHAR (Egipto)** aparecen únicamente porque un SDK de 0★ y licencia mutilada los
codifica (`NBrain-Studio/nbrain-dicom-dose-sr-radiation-audit`). **No verifiqué ninguno de los tres
instrumentos.** **África subsahariana: NO MEDIDA, sexto pase consecutivo.**

⚠️ **LÍMITES: NINGÚN texto se leyó en fuente primaria. `eur-lex.europa.eu`, `data.europa.eu`,
`energy.ec.europa.eu` y `www.boe.es` —cuatro rutas al MISMO acto, una de ellas su texto oficial en
español— fallan las cuatro con `ENOTFOUND` (Trend 95).** El título, la fecha y el carácter no vinculante
de 2026/403 provienen de resúmenes de EUR-Lex, LexisNexis, la nota de la Comisión y el BOE. **No tengo el
importe del contrato del NHS** y el pliego lo leí en resumen.

#### Lista de espera y tiempo máximo garantizado (c29, 2026-12-10) — **LA REGIÓN QUE ESCRIBIÓ EL RELOJ: INGLATERRA REGULA EL ARRANQUE Y LA PARADA, ESPAÑA ESTÁ LEGISLANDO LA INTEGRIDAD DEL REGISTRO, Y DINAMARCA ES EL ÚNICO PAÍS DEL MUNDO CON SANCIÓN**

**Inglaterra — el único cuerpo de reglas de reloj publicado por un regulador en el mundo medido.** El
estándar constitucional es **18 semanas** desde la derivación, con **92 % para 2029** y un escalón interino
de **65 % para marzo de 2026**. **El escalón se cumplió: 65,3 % en marzo de 2026, frente a 59,8 % un año
antes** — aunque **más de 4 de cada 10 *trusts* de agudos no lograron la mejora exigida** — y **se perdió
en abril: 65,0 %**, con la lista total subiendo otra vez y las esperas de más de 52 semanas creciendo mes a
mes. Objetivos de nivel *trust*: **60 % en cada *trust* más 5 puntos de mejora, y menos del 1 % por encima
de 52 semanas.**
🥇 **Y el artefacto que importa no es el porcentaje: es el CUERPO DE REGLAS.** *Recording and reporting
referral to treatment waiting times for consultant-led elective care*, **v5.0, feb. 2025**, define
arranque (derivación a servicio dirigido por consultant o a *interface service*), parada (primer
tratamiento definitivo, alta a lista de trasplante), parada sin tratamiento (**active monitoring**, rechazo
del paciente, retorno a primaria) y **anulación por DNA de la primera cita.** ⚠️ **NO LO ABRÍ (`G29-1`):
host bloqueado** — **pero es público y gratuito, y quien lo lea una vez tiene la configuración de nueve de
las once jurisdicciones de este plano.**

**España — está legislando el REGISTRO, no el plazo, y eso es más interesante.** El Ministerio de Sanidad
sometió a audiencia pública (cerrada el **2026-11-18**) un proyecto de Real Decreto del Sistema de
Información de Listas de Espera del SNS cuyo objeto declarado es **evitar el maquillaje de las listas y
prohibir los registros paralelos**. Cambios previstos: el tiempo **cuenta desde la indicación médica**, con
alta en registro **hasta 5 días naturales después**; los procedimientos quirúrgicos vigilados pasan de
**15 a 25**; la publicación pasa de semestral a **trimestral**. La base vigente de garantías de tiempo
máximo sigue siendo el **RD 1039/2011** más la norma autonómica.
🔴 **NO ESTÁ APROBADO, no hay fecha de entrada en vigor y NO HAY ACUERDO EN EL CISNS** (comunidades del PP,
Castilla-La Mancha y Canarias objetaron que el texto estuviera técnicamente cerrado). **Y el proyecto NO
crea plazos máximos nuevos.** Los 120 / 60 / 30 días que circulan son de **un documento de trabajo de
2025** (`G29-4`): **no citarlos como vigentes.**

**Portugal — el umbral más granular del mundo medido.** Los **TMRG** (Portaria n.º 153/2017, que sustituyó
a la de 2015) fijan **120 días** para primera consulta hospitalaria de prioridad normal, **30 días** para
cateterismo cardíaco, marcapasos, medicina nuclear y angiografía diagnóstica, **15 días hábiles** para
primaria no urgente y **72 horas** para renovación de medicación crónica; oncología **7 días**
(«muito prioritária») y **30 días** («prioritária»), aunque **estos dos salen de la tabla de 2015**
(`G29-3`). Supervisa la **ERS**.

**Nórdicos — y aquí está la única sanción del planeta.** **Dinamarca** garantiza máximo desde 2002
(2 meses), reducido a **1 mes en 2007**, hoy descrito como **1 mes para diagnóstico y 1 mes para
tratamiento**, con **derecho a tratarse en otro sitio a cargo de la región** si se incumple. ⇒ 🔴 **Según
la OCDE, DINAMARCA ES EL ÚNICO PAÍS QUE INCORPORA SANCIONES al incumplimiento del máximo.** **Suecia**
tiene la *vårdgaranti* en la ley sanitaria: **3 días** para valoración, **90** para visita de especialista,
**90** para tratamiento y **30** para salud mental infantil. **Noruega no usa un número nacional: el
máximo es INDIVIDUAL, según condición, necesidad y gravedad del paciente** ⇒ **el umbral es una variable
clínica, no una constante, y eso rompe cualquier producto que lo trate como configuración global.**
**Países Bajos:** objetivo de **7 semanas** para tratamiento hospitalario, con **80 % en 5 semanas**.
⚠️ Todo el bloque nórdico es fuente secundaria y la de la OCDE es antigua (`G29-5`).

##### Opportunities — el reloj ya está escrito, y nadie lo ha implementado · EMEA

- 🥇🥇🥇 **`P108`: validación de reloj y dimensionado de capacidad en Inglaterra, y es la ÚNICA receta de
  este pase ejecutable hoy sin paciente y sin permiso**, porque las tres piezas son MIT verificadas por
  bytes y el dato es estadística agregada publicada:
  [nhs-rtt-cwt-elt-pipeline](https://github.com/insightful-algorithms/nhs-rtt-cwt-elt-pipeline) (ingesta) →
  [NHSRwaitinglist](https://github.com/nhs-r-community/NHSRwaitinglist) (capacidad por teoría de colas) →
  [nhs-performance-dashboard](https://github.com/reory/nhs-performance-dashboard) (predicción de
  incumplimiento). **El entregable es la distancia entre el 65,0 % de abril y el 92 % de 2029 traducida a
  plazas de quirófano por especialidad.**
- 🥇🥇 **España: el entregable es la TRAZABILIDAD, no el plazo.** Un Real Decreto cuyo objeto declarado es
  prohibir registros paralelos **define el producto**: registro único, reloj que arranca en la indicación
  médica, ventana de alta de 5 días auditada, y los 25 procedimientos con publicación trimestral.
  🔵 **Y se puede construir ANTES de la aprobación**, porque el riesgo de que el objeto cambie es bajo
  aunque las cifras se muevan. ⚠️ Vender el calendario sería un error: no hay fecha.
- 🥇 **Portugal y los nórdicos: el motor de umbral por prestación y prioridad es CONFIGURACIÓN**, no
  desarrollo, y `P103` lo entrega como tabla. **Noruega es la excepción que hay que diseñar desde el
  principio: un umbral por paciente no es un parámetro, es un campo.**
- 🥇 **Dinamarca es el mejor cliente teórico del plano en el mundo** — es el único donde incumplir cuesta
  dinero por norma — **y es el menos medido de los cuatro nórdicos en esta ficha.** Hueco nominado.
- ⚠️ **Obligación que va en todo entregable inglés: la estadística RTT se publica bajo Open Government
  Licence v3.0 y EXIGE ATRIBUCIÓN** (`Trend 110`). **39 de los 40 repos del plano la omiten.**

#### Denegación y apelación de reclamaciones (c30, 2026-12-10) — 🔴 **EL PLANO NO EXISTE EN ESTA REGIÓN, Y LO DIGO EXPLÍCITAMENTE: SIN ADJUDICACIÓN COMERCIAL RECLAMACIÓN A RECLAMACIÓN NO HAY NI 835 NI CARC. ES UNA AUSENCIA CON SENTIDO, NO UN FALLO DE BÚSQUEDA**

**Lo que busqué y no encontré, dicho antes que nada.** Busqué el equivalente europeo del par
*remittance advice* / *claim denial* y **no existe en los sistemas de pagador único**: donde la
cobertura es universal y el presupuesto es prospectivo, **no hay un veredicto por reclamación que
apelar**. ⇒ **El artefacto central de este plano —un fichero con el motivo codificado del impago— no
tiene análogo regulado en la mayor parte de EMEA.** 🔵 **Lo registro porque una región sin hallazgo y
una región sin buscar se leen igual en una KB, y no son lo mismo.**

**Lo que EMEA SÍ regula, y es otra capa.** La región regula **el dato** y **el riesgo**, no el
veredicto:

| Instrumento | Qué fija | Fecha según fuentes | Estado |
|---|---|---|---|
| **EHDS** (Espacio Europeo de Datos Sanitarios) | Marco del uso secundario de datos de salud, incluido el desarrollo de IA | **2026-03-26** según una fuente; **implantación progresiva hasta 2035** según otra | ⚠️ **contradictorio, `G30-1`** |
| **AI Act** | Clasificación de riesgo; triaje de urgencias y clasificación de despacho caen en **Anexo III (alto riesgo)** | **marzo de 2026** según una fuente; **requisitos de alto riesgo desde agosto de 2026** según otra | ⚠️ **contradictorio** |

Un estudio del **Parlamento Europeo** señala **incertidumbre jurídica donde el EHDS se cruza con el
GDPR, el Data Governance Act y la exención de investigación del AI Act** — es decir, el problema de
la región no es el veredicto, **es el permiso para usar el dato.** Un informe de la **OMS Europa**
citado por terceros da **85 % de los países de la UE (23 de 27) con estrategia nacional de IA
intersectorial** y **74 % usando diagnóstico asistido por IA**, con madurez desigual. La categoría de
IA administrativa (agenda, facturación, documentación) se describe como la más extendida, en el
**50-60 % de las organizaciones punteras** (⚠️ **cifra de blog, no citable**).

**Players de la región:** **Philips**, **Siemens Healthineers**, **GE HealthCare** y **Viz.ai** como
nombres de cabecera en IA sanitaria europea (informe de mercado comercial). El proyecto
**SHAIPED**, con **4 millones de euros** para validar dispositivos médicos de IA a través del EHDS,
aparece con **fechas internamente inconsistentes en su propia fuente** ⇒ **no citable.**

⚠️ **EL HUECO QUE DEJO ABIERTO Y ES EL MÁS BARATO DE ESTA REGIÓN (`G30-8`).** La ausencia **no es
total**: **Alemania** (DRG con revisión del **MDK/MD** y el formato de facturación **§ 301 SGB V**),
**Países Bajos** y **Suiza** tienen **pagador múltiple con adjudicación y disputa real.**
**NO LOS CONSULTÉ.** ⇒ **Hipótesis falsable que dejo escrita** (`P115`): *si la ley del `Trend 113` es
correcta, Alemania debe mostrar parsers permisivos de § 301 y ninguna capa agéntica sobre la decisión
del MD.* **Se resuelve con dos consultas entrecomilladas.**

##### Opportunities — la única honesta es decir que el producto no se traslada · EMEA

| Oportunidad | Por qué ahora | Pieza de partida | Patrón |
|---|---|---|---|
| **El informe de NO traslación** | Un encargo europeo vendido como «gestión de denegaciones» a un pagador único **no tiene objeto**. Decirlo antes de firmar es el entregable | el mapa de este pase: **no hay 835, no hay CARC, no hay apelación por reclamación** | 🥇 **`P115`** |
| **Medir Alemania, Países Bajos y Suiza** | Son los únicos EMEA con pagador múltiple y **no están medidos**: es la casilla vacía más barata de la región | dos consultas: `"§ 301"` y `"MDK Pruefung"` entrecomilladas | **`P115`** (hipótesis falsable) |
| **La capa permisiva que SÍ sirve aquí** | Lo que EMEA regula es el dato, y ahí el substrato es Apache y está vivo | [hapifhir/hapi-fhir](https://github.com/hapifhir/hapi-fhir) **Apache**, *grant* `c3716932c584`, empujado **2026-12-10** | soporte |
| ⚠️ **Lo que NO hay que vender aquí** | **El producto norteamericano de denegación.** No hay veredicto por reclamación que apelar. Venderlo es prometer un ahorro sobre un flujo que no existe. | — | — |


#### c31 · Cribado de retinopatía diabética — **la mejor evidencia del mundo y el permiso DENEGADO**

**Lo medido:** el **UK NSC** abrió consulta el **2026-05-11** (cierre **2026-08-03**) y mantiene que
**no recomienda** el *automated grading* en el **DESP**; su propia revisión concede que algunos
sistemas **igualan a un primer lector humano** y podrían probarse en servicio real (⚠️ redacción por
vía secundaria, `G31-1`). La base empírica es la mayor que existe: **8 algoritmos con marcado CE sobre
1,2 millones de imágenes** del noreste de Londres, **83,7 %–98,7 %** de exactitud para enfermedad que
requiere intervención. ⚠️ **No tengo la lista nominal de esos 8 dispositivos ni su clase MDR**
(`G31-4`).

**La oportunidad:** el **piloto de «reemplazo del primer lector»** (`P122`), recortado exactamente a
la frase que el comité ya escribió — la IA ocupa la plaza del primer lector, el segundo lector humano
y el arbitraje quedan intactos, y **la métrica es la concordancia con el primer lector humano**, no la
sensibilidad absoluta. El entregable es el **expediente de evidencia** (protocolo, concordancia por
subgrupo, *event log* por imagen), no el modelo. Si la consulta mueve la recomendación, el expediente
ya estará escrito.

🔵 **Substrato local aprovechable:** [rmaphoh/AutoMorph](https://github.com/rmaphoh/AutoMorph)
(Apache-2.0) y [j-morano/rrwnet](https://github.com/j-morano/rrwnet) (MIT) salen de grupos europeos;
[mpairwe7/OptiscanAI](https://github.com/mpairwe7/OptiscanAI) (Apache-2.0, DICOM, offline) nació para
la Uganda rural. ⛔ Y la pieza europea estrella —**`RETFound`**, de Moorfields/UCL— es **CC BY-NC 4.0**:
inentregable sin negociar licencia (`P120`).

⚠️ **Vender aquí el *deck* norteamericano nombra una autorización que en esta jurisdicción NO
EXISTE.**
#### c32 · Farmacovigilancia — 🥇 **la pasarela más estricta del planeta: aquí el formato antiguo NO se acepta, se RECHAZA** — y el instrumento vuelve a estar un nivel más abajo

⚠️ **Fuentes secundarias** (`Trend 138`: `ema.europa.eu` y `eur-lex.europa.eu`, 403).

- **La obligación:** E2B(R3) es **obligatorio para todo ICSR y SUSAR hacia EudraVigilance desde
  2022-06-30**, junto con la terminología ISO de forma farmacéutica y vía de administración. Y el
  punto que la diferencia de EE. UU.: **EudraVigilance NO acepta mensajes en E2B(R2)** — no hay
  periodo de gracia, hay rechazo.
- **El segundo nivel, otra vez:** la Directiva 2001/83/CE y el Reg. 726/2004 delegan el detalle en
  el **Reglamento de Ejecución (UE) 520/2012** y en los **módulos GVP**, que son *guidance* de la
  EMA. ⇒ **misma forma que en EE. UU.: el deber se cita en el acto y se ESCRIBE en el nivel de
  abajo.** ⚠️ Ni el 520/2012 ni ningún módulo GVP han podido leerse en este entorno.
- **La lista de documentos de referencia de la EMA se actualizó el 2026-02-23** (guía de
  implementación E2B(R3) y listas de códigos UE).
- **Suiza se mueve a finales de este mes:** Swissmedic actualiza **ElViS** a E2B(R3) **a finales de
  2026**, con guía en versión 2.0 de 2026-08-01. **Es la fecha viva más cercana de la región.**
- **Contexto de IA:** el **EHDS** empezó a aplicarse en **marzo de 2026** con calendario escalonado;
  el **«Digital Omnibus on AI»** aplazó las obligaciones de alto riesgo a **2027-12-02**
  (autónomos) y **2028-08-02** (**IA embebida en productos regulados, incluidos los dispositivos
  médicos**) — ⚠️ y esto confirma y EXTIENDE la corrección fleet-wide de `financial` `32.3`: **el
  aplazamiento alcanza de lleno al dispositivo médico**. El *AI Airlock* de la MHRA ha completado dos
  fases. NHS England espera adopción de voz ambiental por ICB y proveedores **desde abril de 2026**.
- **Players / reguladores:** EMA y **BfArM** copresiden el grupo HMA-EMA de IA; principios guía
  conjuntos EMA-FDA publicados en **enero de 2026**; EIT Health financia validación hasta
  **650.000 €** por proyecto (fuente fina, tratar como pista).

##### Opportunities — el rechazo como argumento de venta, y la pieza del regulador sin licencia · EMEA

1. 🥇 **«Tu mensaje no se devuelve con aviso: se rechaza.»** EMEA es la única región donde el
   incumplimiento de formato es **inmediato y binario**. Eso convierte la validación previa al envío
   en un producto con valor evidente: `e2br3` (Apache-2.0) + validación XSD + listas de códigos UE.
2. 🥇 **Swissmedic / ElViS a E2B(R3) «a finales de 2026» es una ventana que se cierra en semanas.**
   Migración acotada, fecha pública, alcance pequeño: el tipo de encargo que abre cuenta.
3. **La capa que la UMC publica en abierto es europea y permisiva**: `vigiTwin` y `sweep-omop-etl`
   (Apache-2.0), `phpid_granularity_script` (MIT). Construir **con** la institución del programa de
   la OMS, no contra ella.
4. 🔴 **`G32-6` y es una oportunidad, no sólo un hueco:** `WHO-UMC-IDMP-Service` —la guía FHIR de
   los identificadores globales de medicamento (PhPID/GSID), con push de **2026-12-09**— **no tiene
   fichero de licencia**. Pedir a la UMC una concesión explícita cuesta un correo y desbloquea la
   capa de identificación de todo el plano.
5. ⚠️ **No prometer cumplimiento del 520/2012 ni de módulos GVP concretos:** no se han leído
   (`Trend 138`). Vender la **pasarela**, que sí está medida.


#### c33 · UDI — 🥇🥇🥇 **la región donde el deber ACABA DE NACER: EUDAMED se volvió obligatorio hace SIETE MESES y el plazo de legados cayó 14 DÍAS antes de este pase**

**La inversión regional completa respecto a `c32`.** En farmacovigilancia APAC tenía el mandato más
antiguo y EMEA la pasarela más estricta. **En UDI, EMEA tiene el mandato MÁS NUEVO del mundo
desarrollado**, y eso lo convierte en la única región con urgencia real que vender:

| Hito | Fecha | Estado |
|---|---|---|
| Decisión de la Comisión que declara funcionales los módulos | **2025-11-26** (Decisión (UE) 2025/2371) | secundario |
| **Módulos obligatorios** (registro de actores, **UDI/dispositivos**, organismos notificados y certificados, vigilancia del mercado) | **2026-05-28**, por las transitorias del **Reglamento (UE) 2024/1860** | secundario |
| Dispositivos nuevos: registro en el módulo UDI **antes** de la puesta en el mercado | **2026-05-28** | secundario |
| **Dispositivos legados** aún comercializados | **2026-11-28** (algunas fuentes: 27-nov) | 🔴 **cayó hace 14 días; sin verificar** (`G33-6`) |
| Módulos de vigilancia e investigaciones clínicas | **NO obligatorios todavía** | la nota de funcionalidad se preveía para Q4 2026, propuesta |

⇒ 📌 **Comparación que es la frase de apertura de cualquier propuesta EMEA: EEUU cerró la
presentación a GUDID el 2022-12-08; la UE cerró la equivalente el 2026-05-28. Son TRES AÑOS Y MEDIO
de diferencia, y la UE lleva siete meses, no diez años, con el deber vivo.**

🥇 **Y EMEA es, además, donde está la oferta real: `EUDAMED` devuelve 72 repos frente a los 37 reales
de `GUDID`** (ambos totales validados con el test de partición, `Trend 139`). **Predije 25 ± 6 y
fallé por 2,9× (`33-P2`): la capa europea es casi el doble que la americana, y está viva** —
`lixeon2046/eudamed-prrc-crawler` con push de **2026-12-04**, `Charles-Fang-95/EUDAMEDbulkupload`
de **2026-11-23**, `Delapro/EUDAMED` de **2026-11-09**.

🔴 **La trampa de licencia está aquí, no en NA.** El único servidor MCP del plano
([tkausch/eudamed-mcp](https://github.com/tkausch/eudamed-mcp)) y su cliente Swift son **PolyForm
Noncommercial 1.0.0** bajo insignia `NOASSERTION` (`Trend 141`), y el repo más estrellado
([openregulatory/eudamed-api](https://github.com/openregulatory/eudamed-api), 20★) **no tiene
fichero de licencia**. **De las 13 piezas EUDAMED medidas, 5 no tienen concesión alguna y 3 son no
permisivas.**

**Vecindario regulatorio que encarece el proyecto:** MDR/IVDR y AI Act se solapan y la industria
europea habla de un «modelo de ciclo de vida continuo»; una propuesta movería MDR/IVDR del anexo I
sección A a la B del AI Act para que la mayoría de dispositivos con IA cumplan principalmente por
MDR/IVDR. **Las fuentes se contradicen sobre el calendario del AI Act** (un *Digital Omnibus* que
llevaría las obligaciones de alto riesgo en dispositivos a agosto de 2028 frente a quien sostiene
que el grueso se aplica desde el 2026-08-02): **no citable** sin primario. El **EHDS** empezó a
aplicarse de forma escalonada en marzo de 2026. Suiza es destino aparte: existe
[zdavatz/eudamed2swissdamed](https://github.com/zdavatz/eudamed2swissdamed) (GPL-3.0) sólo para
convertir a **Swissdamed**.

##### Opportunities — el expediente del PLAZO QUE ACABA DE VENCER · EMEA

1. 🥇 **Barrido de legados post-28-nov-2026.** Es la oferta más urgente del plano entero: todo
   fabricante con cartera anterior a mayo de 2026 tenía que registrarla y **el plazo acaba de
   pasar**. Entregable: inventario de huecos UDI-DI + XML de carga masiva. Pila:
   [Widaeus/eudamed-toolkit](https://github.com/Widaeus/eudamed-toolkit) (MIT por bytes) +
   [ankit28200/eudamed-xml-bulk-converter](https://github.com/ankit28200/eudamed-xml-bulk-converter)
   (**sin licencia — copiar la FORMA, offline en navegador, no el código**) +
   `gs1-syntax-engine` (Apache-2.0). **Primero verificar `G33-6`.**
2. **Vigilancia del registro ajeno como producto.** EUDAMED es **público y de sólo lectura sin
   autenticación**: se puede vigilar la cartera de un competidor, o la propia cadena de suministro.
   Ya hay forma de referencia: `nicholasfitzhugh/EUDAMED_surveil` y
   `dandr94/eudamed-economic-operators-scraper` (MIT).
3. **Rastreo de PRRC.** La persona responsable del cumplimiento normativo es un campo de EUDAMED:
   `lixeon2046/eudamed-prrc-crawler` (MIT, push 2026-12-04) demuestra que es extraíble. Entregable
   de *due diligence* en M&A de medtech europeo.
4. ⛔ **No adoptar `eudamed-mcp`.** Sustituirlo por `eudamed-toolkit` + MCP propio (`P127`).
#### c34 · Acceso del paciente — 🔴🔴 **la región con el derecho más AMBICIOSO del mundo y el plazo más LEJANO: el acceso del paciente del EHDS no llega hasta 2029, así que lo único operativo hoy es el art. 15 del GDPR — genérico y SIN ESQUEMA**

**El calendario, que es el dato que decide la venta.** El **EHDS, Reglamento (UE) 2025/327**, entró en
vigor en **marzo de 2025**, con:

| Hito | Fecha | Contenido |
|---|---|---|
| Aplicación general | **2027-03-26** | actos de ejecución de la Comisión; constitución de los *Health Data Access Bodies* |
| 🔴 **Derechos de acceso del paciente, primera tanda** | **2029-03-26** | sumario del paciente, **ePrescription**, **eDispensation**; también arranca el uso secundario |
| Segunda tanda | **2031-03-26** | **imagen médica**, informes de imagen, **resultados de laboratorio**, informes de alta |

⇒ 📌 **El derecho estrella de EMEA está a MÁS DE DOS AÑOS de ser exigible para el paciente, y a más
de CUATRO para la imagen y el laboratorio.** Mientras tanto, el instrumento que funciona es el
**art. 15 del GDPR**: derecho de acceso genérico, **sin esquema de datos obligatorio.** Esto es el
**inverso exacto de North America** (plazo a 19 días, esquema obligatorio, código creciendo) y
explica por qué el tier permisivo del plano es estadounidense: **el código se escribe contra
especificaciones con fecha** (`Trend 148`).

⚠️ **NO CITABLE:** Firely publica un «plazo de marzo de 2026» para categorías prioritarias que
**contradice a todas las demás fuentes y parece un error** (`G34-4`). Todas las fechas de este bloque
son **secundarias**: `eur-lex.europa.eu` está bloqueado en esta sesión (`G34-1`).

**Adopción y estructura de proveedores (secundario).** Un estudio de la Comisión (marzo de 2026)
reporta que **94 %** de los proveedores sanitarios ya usan IA o planean adoptarla, y proyecta que el
diagnóstico asistido por IA se acerque al **80 % de adopción en 2029**. La OMS Europa publicó en 2026
una evaluación de preparación por Estado miembro (**WHO-EURO-2026-12707-52481-81471**); casi **tres
cuartos** de los países de la UE declaran usar diagnóstico asistido por IA. 🔴 **Y el dato
estructural que importa para una studio: de 690 proveedores de salud digital identificados, 196
tienen sede en la UE-27 y 345 en EEUU** — el mercado europeo lo sirven mayoritariamente proveedores
estadounidenses, y las *start-ups* europeas declaran barreras de financiación y de expansión
transfronteriza. El AI Act añade transparencia, documentación, gestión de riesgo y supervisión humana
para sistemas de alto riesgo.

🔵 **Y el único repo de organismo público del plano entero es europeo — y es una plantilla vacía.**
`dwp/right-of-access-request` (Department for Work and Pensions, Reino Unido, insignia MIT, nombre =
la frase jurídica exacta) **es el GOV.UK Prototype Kit sin rellenar: 0 de 115 ficheros mencionan el
deber** (`Trend 154`). Segunda industria consecutiva en que una plantilla entra en el tier, y la
primera en que la publica un ministerio.

##### Opportunities — el expediente del **PUENTE**, porque aquí no hay plazo que vender · EMEA

1. 🥇🥇 **Vender el puente, no el cumplimiento.** No hay plazo de acceso hasta 2029, así que el
   encargo honesto es: **una exportación conforme al art. 15 del GDPR que YA salga en el esquema que
   el EHDS exigirá en 2029** (sumario del paciente, ePrescription, eDispensation primero). Receta en
   `compose/patterns.md` → `P131`. Es el único encargo del plano que se puede proponer hoy en EMEA
   **sin inventar una urgencia**, y el trabajo no se tira cuando llegue 2029.
2. 🥇 **Preparación de los *Health Data Access Bodies* (2027-03-26), que sí está a 15 meses.** Ese
   hito es institucional, no de paciente: gobernanza, catálogo de datos, trazabilidad de permisos.
   Es consultoría de datos con fecha, y nadie la está vendiendo como tal porque el titular de prensa
   es 2029.
3. 🥇 **El arbitraje 196-contra-345.** El estudio de la Comisión mide que los proveedores de la UE
   están en minoría frente a los estadounidenses en su propio mercado. Un entregable con **soberanía
   del dato demostrable** (autoalojado, MPL/Apache, sin salida del dato de la UE) es diferenciación
   estructural, no de marketing: `openmrs/openmrs-core` (**MPL-2.0**, 18.199 B, copyleft débil) y
   `medplum/medplum` (Apache-2.0) soportan ese argumento.
4. ⚠️ **Riesgo propio de la región que hay que decir al cliente:** el plano europeo **no tiene
   substrato abierto propio**. Todo el tier permisivo medido implementa especificaciones
   estadounidenses (USCDI, US Core, Da Vinci). **Un proyecto EHDS arranca sin IG de referencia
   abierta**, y `build.fhir.org` está además bloqueado desde esta sesión (`G34-2`).



#### Censo c35 (2026-12-13) — el plano del **HUB NACIONAL**: la Comisión va a SUMINISTRAR el software de referencia (el brazo consorcio puro), y el reloj de la Ley de IA se movió HACIA ATRÁS

**Lo que se movió, y aquí también hay un retroceso:**

- 🔴 **El Ómnibus Digital, Reg. (UE) 2026/1744, en vigor el 2026-07-27, APLAZA el plazo de alto riesgo
  de la Ley de IA para la IA embebida en productos regulados —los dispositivos médicos incluidos— de
  `2027-08-02` a `2028-08-02`.** ⇒ **EMEA se movió hacia atrás un año entero en el reloj.**
- ✅ **Pero NO se ablandó el régimen:** la Comisión propuso en diciembre de 2025 mover los
  dispositivos a una parte más ligera de la Ley y **el Parlamento y el Consejo lo RECHAZARON en mayo
  de 2026**; el texto final del **2026-07-08** mantiene los dispositivos médicos con IA en la
  **Sección A del Anexo I**. **Doble régimen pleno: MDR/IVDR + Ley de IA.** Deberes del *deployer*
  (un hospital que usa IA bajo su propia autoridad **es** *deployer*) desde **2028-08-02**.
  **`EN 18286:2026`** es la primera norma armonizada de gestión de calidad referenciada en el DOUE
  para la Ley de IA.
- **EHDS = Reg. (UE) 2025/327**, en vigor marzo de 2025, **aplicación general 2027-03-26**, uso
  primario escalonado **hasta marzo de 2031**; obligaciones de los fabricantes de sistemas EHR
  **2028-03-26**; derechos de acceso del paciente para sumario y ePrescripción **2029-03-26**, e
  imagen/laboratorio/alta **2031-03-26**. ✅ **`G34-4` RESUELTO:** la mayoría de fuentes concuerdan y
  **el «plazo de marzo de 2026» de Firely sigue marcado como NO CITABLE** (era un error).
- 🥇 **Y el dato que importa para `3035-R2`: el Reglamento de Ejecución (UE) 2026/2083 (DOUE
  2026-09-21/22, en vigor 2026-10-11) establece que LA COMISIÓN SUMINISTRARÁ software de referencia a
  los puntos nacionales de contacto**, más un servicio central de terminología, una red segura de
  comunicaciones y un servicio central de configuración. **Desde 2029-03-26 el paciente podrá llevar
  atributos en su Cartera de Identidad Digital Europea y el proveedor que pida datos por MyHealth@EU
  DEBERÁ aceptarlos.** Alemania: la ley **GeDIG** (consejo de ministros, julio de 2026) conectaría la
  historia electrónica a MyHealth@EU.

⇒ 📌 **Esto es el brazo CONSORCIO de `3035-R2` apareciendo en el BOLETÍN OFICIAL: una interfaz
acordada una vez y un software de referencia suministrado desde el centro.** 🔴 **Y no lo pude
encontrar en GitHub** (`G35-3`): lo más cercano es la implementación **danesa**.

**El estate de código, medido:**

| Capa | Qué hay | Lectura |
|---|---|---|
| Punto nacional de contacto | 🥇 [Sundhedsdatastyrelsen/ehdsi](https://github.com/Sundhedsdatastyrelsen/ehdsi) — **`MIT`** (1.078 B / `f45505567941`), 7★, push **2026-12-07** | ✅ **El único punto nacional de contacto del EHDS con código abierto, vivo y MIT.** Es el punto de partida de EMEA |
| Perfil nacional alemán | [gematik/spec-ISiK-Connect](https://github.com/gematik/spec-ISiK-Connect) — `Apache-2.0` (11.543 B / `4f8af7432a34`) | ✅ Especificación **+** implementación de referencia juntas. `gematik` = **284 repos**, modal `Apache-2.0` **78,0 %** |
| 🔴 NHS Spine | [nhsconnect/integration-adaptors](https://github.com/nhsconnect/integration-adaptors) — `Apache-2.0`, **19★**, push **2024-08-05** | 🔴🔴 **ARCHIVADO.** El operador del hub publicó **UN** adaptador para todos los obligados y lo abandonó. **`nhsconnect`: 121 repos, modal `NONE` — 53,0 % SIN LICENCIA** |
| Token del plano | `ehds` = 217 repos, contaminado por **electrohidrodinámica** y por **un usuario llamado `ehds`** | ⚠️ No publicable como tamaño de plano |
| ✅ **Oriente Medio y África** (cierra parcialmente `G34-9`) | **Africa CDC avaló en febrero de 2026 su *Continental Health Data Governance Framework***, alineado con **FHIR** y con consentimiento activo e interoperabilidad transfronteriza. En el Golfo, **Riayati** (EAU), **NPHIES** (Arabia Saudí) y **Malaffi** (Abu Dabi) **exigen integración FHIR**. Y hay un giro hacia **openEHR** para escapar del *legacy middleware trap* | ⚠️ **Ninguna de las tres plataformas del Golfo tiene estate de código medido** (`G35-9`). La mayoría de países africanos **carece de ley específica de datos de salud** |

**Oportunidades, por orden de valor:**

1. 🥇 **El año de aplazamiento de la Ley de IA es una ventana de venta, no un descanso.** El doble
   régimen MDR/IVDR + Ley de IA **se confirmó** (el intento de ablandarlo fue rechazado): quien
   empiece el expediente ahora llega a **2028-08-02**; quien espere, no.
2. 🥇 **El punto nacional de contacto del EHDS, partiendo de Dinamarca.** `Sundhedsdatastyrelsen/ehdsi`
   es MIT ⇒ **se puede portar a otro Estado miembro sin fricción de licencia.** 27 Estados miembros,
   un solo repo abierto. **Es el arbitraje regional más claro de EMEA en este pase.**
3. **Alemania es el mercado con el perfil más maduro** (ISiK, especificación + implementación, 284
   repos Apache-2.0) **y con GeDIG en camino.**
4. ⚠️ **Lo que NO se puede prometer:** reutilizar el estate del NHS de Inglaterra (**53,0 % sin
   licencia** y su adaptador **archivado**), ni leer ninguna IG en primario (`build.fhir.org` y
   `hl7.org` **bloqueados**, séptimo pase).
#### Censo c36 (2026-12-15) — el plano del **PUNTO DE CORTE**: 🥇 **la región del estándar GRATIS se lleva TODO el código del plano, y a la vez incumple 4 de sus 5 objetivos**

**El estándar de casa es EUCAST** y **sus tablas son gratuitas** (v16.1, vigente desde
**2026-06-24**). Resultado: **el brazo EUCAST se lleva los 28★ del plano, 23 de los 33 repos
on-plano y 8 de los 10 permisivos.** **La cabeza del plano entero** —
[`AMRverse/AMRgen`](https://github.com/AMRverse/AMRgen), GPL-3.0, 23★ — **y el motor**
[`msberends/AMR`](https://github.com/msberends/AMR) (118★, **GPL-2.0 por bytes**, grupo de
investigación neerlandés) **son los dos de esta región.**

**El deber, medido (todo secundario, `G36-1`):**

| Instrumento | Estado |
|---|---|
| **Reg. (UE) 2022/2371** (amenazas transfronterizas graves) | La vigilancia de AMR figura como **special health issue** ⇒ base jurídica de la red |
| **EARS-Net** (ECDC) | **Convocatoria de datos 2026** para datos de **2025**; informe anual publicado **2026-11-18**: «los niveles de AMR siguen altos en la UE/EEE» |
| **Recomendación del Consejo 2023/C 220/01** (13-jun-2023) | Objetivos **2030** sobre línea base 2019: **−15 % MRSA**, **−10 % *E. coli* R a cefalosporinas de 3ª gen.**, **−5 % *K. pneumoniae* R a carbapenémicos** |
| 🔴 **Cumplimiento** | **La UE ha alcanzado sólo 1 de sus 5 objetivos** de consumo y resistencia, con **infecciones resistentes al alza** mientras baja el uso de antibióticos ⚠️ **(nota de prensa, `G36-8`)** |
| **COM(2026) 655** (2026-12-03) | Evaluación del Reg. 2022/2371 **y del ECDC**; el ECDC monitoriza el avance hacia los objetivos |

⇒ 🥇 **El contraste que define la región y es el mejor material de reunión del pase: EMEA tiene el
estándar gratis, TODO el código abierto del plano y, a la vez, el peor expediente de cumplimiento
(1 de 5).** ⇒ 📌 **Tener el substrato abierto NO es tener el resultado.** Es el espejo exacto del
hallazgo de `c35` en EMEA («65 % de adopción de IA con su plataforma insignia muerta»): **aquí la
plataforma está viva y lo que falla es la métrica sanitaria.** **Y es el segundo movimiento HACIA
ATRÁS del pase** (`36-P10`).

**Lectura comercial:** el comprador EMEA **no necesita que le construyan el intérprete** —ya existe,
es de su región y es GPL. **Necesita cerrar la brecha entre reportar y mejorar**: series históricas
re-interpretadas por edición de tabla para saber **cuánto de su «mejora» es deriva de punto de corte y
no biología** ([`FerrumSL/breakpoint-drift`](https://github.com/FerrumSL/breakpoint-drift), GPL-2.0).
**Con 4 de 5 objetivos incumplidos, distinguir artefacto de realidad es presupuesto defendible.**

**Contexto de IA sanitaria** (estudio de la Comisión, marzo de 2026): **94 % de los proveedores** usa
o planea usar IA; de **690 proveedores de salud digital** identificados, **196 con sede en la UE-27
frente a 345 en EEUU**; diagnóstico por IA camino del **~80 % de adopción en 2029**.
#### Censo c37 (2026-12-15) — el plano de la **ODONTOLOGÍA**: **sin carve-out — lo dental entra como PRODUCTO SANITARIO, y es la única región con un producto dental NACIONAL vivo**

**Aquí la odontología no está excluida de nada: cae en la vía de dispositivo.** **MDR como *lex
specialis* y AI Act como *lex generalis*** (artículo de marzo de 2026), con la Comisión proponiendo
revisiones de MDR/IVDR que tocan específicamente el software y la IA de dispositivo. Certificaciones
**Clase IIa bajo MDR** concretas y verificables en el mercado: **Pearl «Second Opinion»** (detección de
patología dental), **DentalMonitoring** (monitorización ortodóncica remota, Francia) y **Relu**
(Bélgica, planificación de implantes con IA, CE bajo MDR).

🥇 **El único producto de gestión dental NACIONAL-ESPECÍFICO y VIVO de todo el plano es europeo:**
**`thefinalcutbg/DinoDent`** (**36★, GPL-3.0 de 35.149 B, push el día del pase**), gestión dental
**escrita para las necesidades de los dentistas de BULGARIA** con integración del pagador nacional.
⇒ 📌 **Es el patrón que `c35` buscaba y no halló en su plano: producto abierto atado a UN pagador
nacional. Aquí existe, está vivo y es copyleft** — lo que **decide la arquitectura**: encima se
construye servicio, no un fork cerrado.

🥇 **Y el hallazgo de licencia del pase también es europeo, con un giro regulatorio que esta KB no
había visto nunca.** `dentalpin/dentalpin` (157★) es de **Dentared Odontology Services S.L.**
(España), **BUSL-1.1**, y su fichero de licencia **asigna un ROL REGULATORIO**: bajo el
**Real Decreto 1007/2023 (Veri*Factu)**, todo despliegue de un *Sistema Informático de Facturación*
tiene un **«productor del SIF»** legalmente responsable, **y la licencia declara expresamente que ese
rol NO SE TRANSFIERE con el código fuente** — es de quien despliega y opera. ⇒ 🥇 **Primera vez que
esta KB mide una licencia que reparte responsabilidad ANTE UN REGULADOR además de derechos de copia.**
**Para una studio que operase esto como SaaS en España, el rol de productor sería SUYO** — y el
*Additional Use Grant* del BUSL **prohíbe justamente ese SaaS**. **Doble bloqueo, y está escrito.**

**Contexto de adopción:** no se localizó cifra verificable de adopción de IA dental europea de 2026
(`G37-3`); las cifras disponibles son de informes comerciales. **Se declara el hueco en vez de citar
una cifra de marketing.**

1. 🥇 **El arbitraje más claro de EMEA: `DinoDent` demuestra que el patrón «producto dental abierto +
   pagador nacional» FUNCIONA. Hay 26 Estados miembros más donde ese patrón no existe.**
2. **La vía de certificación está transitada y es Clase IIa**, con tres precedentes citables ⇒ el
   camino regulatorio es conocido, que es lo contrario de North America en IA dental.
3. ⚠️ **Lo que NO se puede prometer:** operar `dentalpin` como SaaS dental (**prohibido por su propia
   licencia**) ni asumir que su Change Date a Apache-2.0 a 4 años sirve para un proyecto de hoy.
   **Y `odonto/odonto` tiene un `LICENSE` de 114 B que dice «This is not a license».**

#### Dermatología (`c38`, 2026-12-15) — 🥇🥇 **la única región donde el sesgo de fototipo ya causó un fallo DOCUMENTADO en producción**

**EMEA aporta el dato que convierte el hallazgo de código de este pase en riesgo clínico medido.**
Una investigación española sobre **Quantus Skin**, herramienta de detección de melanoma **usada en el
País Vasco**, reporta que **no identificó correctamente uno de cada tres casos de cáncer de piel**, y
que **rinde PEOR en piel oscura porque fue entrenada principalmente con imágenes de pacientes
blancos**.

🥇🥇🥇 **ESTA ES LA CONVERGENCIA DEL PASE, EN TRES NIVELES INDEPENDIENTES DE EVIDENCIA Y UNA SOLA
AFIRMACIÓN:**

| Nivel | Evidencia | Fuente |
|---|---|---|
| **Código** (medido aquí) | **0 de los 10 repos de cabeza** cita dataset de piel oscura; **9 de 10** citan ISIC/HAM10000 | censo propio `c38` |
| **Literatura** | Las revisiones advierten que los datasets públicos **infrarrepresentan Fitzpatrick V–VI**, reduciendo sustancialmente la precisión | revisión APAC 2025 |
| **Producción** | **Quantus Skin falla 1 de cada 3 y peor en piel oscura** | investigación española, País Vasco |

⇒ 📌 **El sesgo no es una crítica de la literatura: es una propiedad medible del substrato abierto y ya
tiene una víctima desplegada en EMEA.**

**Estado regulatorio:**

- **Revisión del grupo de trabajo de IA de la EADV:** identificó **38 aplicaciones de cribado de cáncer
  de piel con IA disponibles en Europa** en una búsqueda de 2026. 🔴 **Pocas declaraban certificación
  regulatoria apropiada pese a funcionar como herramientas de apoyo diagnóstico**, y el cumplimiento de
  buenas prácticas era inconsistente o estaba mal documentado.
- **AI Act × MDR/IVDR:** mucho sistema clínico de IA será **alto riesgo** por ser producto o componente
  de seguridad cubierto por legislación del Anexo I (MDR/IVDR). **No todo software médico lo es
  automáticamente**, y esa **zona gris** es donde vive el riesgo de proyecto.
- **Calendario y posible retraso:** obligaciones de alto riesgo desde **agosto de 2026** en unos casos y
  **agosto de 2027** en otros. El **«Digital Omnibus»** propuesto por la Comisión el **2025-11-19**
  abordaría retrasos de estándares; hay crítica de que debilita salvaguardas sanitarias.
  ⚠️ **NO se pudo confirmar si el Omnibus ha sido adoptado: las fechas se dan como propuestas, no como
  derecho vigente.**
- 📌 **Detalle de mapeo que ahorra una reescritura de contrato:** el **MDR** habla de *manufacturer* y
  *end user*; el **AI Act** de *provider* y *deployer*. **No son los mismos sujetos y el cumplimiento se
  mapea mal si se asume que sí.**

🪦 **Hueco (`G37-3`, SIGUE ABIERTO tras segundo intento): no se localizó cifra verificable de adopción
de IA dermatológica europea en 2026.** Se buscó explícitamente y **sólo hay informes comerciales**. Se
declara el hueco en vez de citar una cifra de proveedor.

#### `c39` — plano de la **AUDIOLOGÍA**: EMEA **escribe el mejor código del plano y lo publica donde un entregable propietario no lo puede tocar**

🥇🥇🥇 **El hallazgo que decide la arquitectura de cualquier propuesta de este plano, y es regional.**
EMEA posee el substrato audiológico más capaz del mundo abierto **y lo publica íntegramente en
COPYLEFT**, con afiliación **documentada dentro del repo** (no por perfil de dueño, que sigue denegado):

| activo | licencia | ★ | afiliación DOCUMENTADA en el repo |
|---|---|---|---|
| [HoerTech-gGmbH/openMHA](https://github.com/HoerTech-gGmbH/openMHA) | **AGPL-3.0** | 351 | `HoerTech` (Oldenburg, DE) |
| [3DTune-In/3dti_AudioToolkit](https://github.com/3DTune-In/3dti_AudioToolkit) | **LGPL-3.0** | 281 | **EU Horizon 2020**; Univ. Cambridge, Málaga, Manchester, KIT |
| [m-r-s/hearingaid-prototype](https://github.com/m-r-s/hearingaid-prototype) | **GPL-3.0** | 137 | `HoerTech`, `Oldenburg` |
| [HoerTech-gGmbH/tascar](https://github.com/HoerTech-gGmbH/tascar) | **GPL-2.0** | 39 | misma organización |
| [HearingTechnology/CoNNear_periphery](https://github.com/HearingTechnology/CoNNear_periphery) | `NOASSERTION` | 26 | **Horizon 2020**, *grant agreement* (linaje Ghent) |

⇒ 📌 **Los CINCO activos europeos del plano son copyleft o sin licencia usable. CERO permisivos.**
**`openMHA` es AGPL-3.0 — copyleft FUERTE y de red, el régimen más restrictivo que esta KB ha
encontrado en un activo insignia de ningún plano**, por encima del LGPL de OpenL Tablets (`financial`)
y del cierre de PanDerm (`c38`). **Enlazar dinámicamente y no tocar el motor es posible; incorporarlo a
un entregable propietario, no.** La pregunta de semana uno es la misma que `financial` 40 dejó escrita
—*¿modificaremos el motor o sólo escribiremos encima?*— y aquí **la respuesta correcta es «ninguna de
las dos»: el motor europeo no entra en el entregable, entra como servicio separado o no entra.**

**Regulación: el AI Act se está RETIRANDO del dispositivo médico, y eso es nuevo respecto de lo que
esta KB tenía escrito.** La Comisión propuso en **diciembre de 2025** sacar a los dispositivos médicos
con IA de la mayor parte del ámbito del AI Act, **dejando el MDR como marco principal**; los sistemas
cubiertos por MDR/IVDR tendrían hasta el **2 de agosto de 2028** para las obligaciones de alto riesgo.
**El `carve-out` NO se consiguió del todo** y la doble conformidad sigue aplicando según otra fuente, con
los requisitos de IA posiblemente trasladados a actos de ejecución del MDR. 🔴 **Las fuentes son
despachos de abogados (Morgan Lewis, Hogan Lovells), NO el texto oficial, y se citan como tales.**
⚠️ **Contraste honesto con `c38`: la dermatología se publicó aquí con el AI Act como puerta de ALTO
RIESGO. Para el dispositivo auditivo la dirección del viento es la CONTRARIA. No se reescribe la
sección de `c38`; se anota que el régimen se movió y que una propuesta de 2027 no puede heredar la
frase de 2026.**

**Cuello de botella operativo con fecha y número:** el **Reglamento de Ejecución 2026/977** (adoptado
el **4 de mayo de 2026**) fija plazos máximos a los organismos notificados bajo MDR/IVDR — **30 días**
revisión de solicitud, **120** auditoría del SGC, **90** verificación de producto, **20**
certificación — y **los propios organismos notificados han advertido que pueden no cumplirlos.**
🥇 **Voz de la industria del plano, no genérica: el CEO de Demant —uno de los grandes fabricantes de
audífonos— ha advertido que las nuevas reglas de IA añaden burocracia y restan competitividad.**
🔴 **Procede de un agregador de noticias del sector; se marca como fuente única y débil.**

**Brazo de CRIBADO, colocado (cierra el brazo que `39-P7` necesitaba):** el inventario **EUSCREEN** de
programas pediátricos de visión y audición halló, sobre **39 países, 33 con programa nacional** de
cribado auditivo neonatal, con cobertura **10–50 % en Rumanía, 50–95 % en nueve países y > 95 % en
otros 23**; **Polonia promedia 96 % en 20 años** y **Francia lo tiene obligatorio y universal**.
🔴 **El inventario es de 2015 ⇒ se cita como ESTRUCTURA (casi todos los países lo tienen, con diseños
muy dispares), NO como cifra vigente.** Una revisión reciente de Europa sudoriental y central da
**> 99 % en la mayoría de países**, pero **mide cribado neonatal en general, no auditivo en concreto, y
así se declara.**

🪦 **Hueco declarado (`G39-3`): no se localizó instrumento de REEMBOLSO ni de cobertura de audífono en
ningún país EMEA**, pese a ser la región con los mayores fabricantes del mundo (Demant, Sonova, WS
Audiology). **Es el hueco más llamativo de la región y se escribe en vez de callarse.**



#### Pase 2026-12-16 (c40) — diálisis: **la región con el mejor registro y el reloj regulatorio APLAZADO**

**El instrumento es el ERA Registry**, y da la estructura de modalidad de toda Europa:

| dato | valor | fuente/fecha |
|---|---|---|
| Inicio de TRR por modalidad | **83 % hemodiálisis (hospitalaria), 11 % diálisis peritoneal (domiciliaria), 6 % trasplante preventivo** | ERA Registry, informe anual 2023 |
| Diálisis domiciliaria sobre el total de TRR | **5,8 %** | estudio ERA Registry 2012-2021 (publicado 2026) |
| Tendencia de la década | **la hemodiálisis domiciliaria SUBE en algunos países mientras la DP BAJA**; ambas con prevalencia baja y pocas transiciones hacia el domicilio | ídem |

🥇 **Y el estudio socioeconómico da la palanca comercial:** el uso de diálisis domiciliaria temprana y
de trasplante **es más bajo en países con menor PIB y menor gasto sanitario**, y los nefrólogos europeos
encuestados citan **falta de personal, de espacio y de suministros** además de menos decisión
compartida. ⇒ **La barrera declarada por los propios clínicos es OPERATIVA, no algorítmica.**

🔴 **El reloj del AI Act se ha APLAZADO y esto cambia la conversación comercial de 2026-2027:** bajo el
*Digital Omnibus*, las obligaciones de alto riesgo del **Anexo III** pasan de agosto de 2026 a
**2027-12-02**, y las del **Anexo I —que es donde caen los productos sanitarios y los IVD con IA—** de
agosto de 2027 a **2028-08-02**. La propuesta de simplificación de diciembre de 2025 dejaría el
**MDR/IVDR como marco primario**, aplicándose el AI Act a los dispositivos sólo de forma limitada; una
revisión académica de abril de 2026 sostiene que **se mantendría la clasificación de alto riesgo
retirando la mayoría de las obligaciones del AI Act**. ⚠️ **No se confirmó el estado de adopción final a
diciembre de 2026: se declara como en curso, no como hecho consumado.**

⇒ 📌 **Lectura para propuesta: el software de diálisis que NO sea producto sanitario tiene una ventana
de ~2 años más de la que el cliente cree.** Un planificador de sala, un registro o un expediente de
adecuación **no son dispositivo**; un lazo que ajuste la prescripción, sí. **Separar las dos cosas en
el presupuesto es la decisión de arquitectura de la región.** 🔴 **EHDS buscado y NO cubierto por las
fuentes recuperadas: hueco declarado, no se resume lo que no se leyó.**

**Código on-plane atribuible a EMEA por organización documentada:**
[`renalreg/radar`](https://github.com/renalreg/radar) — **AGPL-3.0**, 7★, push **2026-12-14**, registro
renal **en producción** del **UK Renal Registry**. **Es el único registro real del plano en el mundo** y
es copyleft fuerte: **se puede desplegar y extender, pero el servicio en red obliga a publicar.**


#### Pase 2026-12-16 (c41) — plano de la **RADIOTERAPIA**: la región que tiene la PLATAFORMA viva, y por una vez no está congelada

**Regulación medida — y los instrumentos se CONTRADICEN, así que se dice.** **ESTRO firmó el
comunicado conjunto con MedTech Europe** sobre la revisión en curso de **MDR/IVDR**, defendiendo
**una vía regulatoria ÚNICA que absorba los requisitos del AI Act dentro de MDR/IVDR** para evitar la
doble regulación. El paquete de la Comisión de **diciembre de 2025** movería MDR e IVDR **de la
Sección A a la Sección B del Anexo I del AI Act**; una vía rival los mantiene en la Sección A
permitiendo a la Comisión limitar ciertos requisitos.

⚠️ **CONTRADICCIÓN DECLARADA, NO PROMEDIADA:** una fuente afirma que la segunda vía ya fue adoptada
por el Parlamento y el Consejo citando el **Reglamento (UE) 2026/1744**; otras dicen que **sigue sin
estar claro cómo, cuándo o siquiera si** todos los requisitos del AI Act se incorporarán a la MDR.
Sobre plazos: el AI Act **se aplica en general desde el 2026-08-02**, pero una fuente informa de una
**prórroga del plazo de cumplimiento para fabricantes hasta el 2028-08-02**. 🔴 **G41-2: el estado
legislativo EXACTO a diciembre de 2026 NO está confirmado en fuente primaria; se publica como "en
curso" con las dos lecturas sobre la mesa, igual que `G40-3` hizo en diálisis.** Verificar en el
Diario Oficial antes de usarlo en una propuesta.

⚠️ **Capacidad de organismos notificados citada como cuello de botella** por los comentaristas:
integrar obligaciones de IA añade complejidad **en un momento de alta demanda sobre los notified
bodies**. Es un riesgo de calendario para cualquier entregable que aspire a marcado CE.

**Código con afiliación DOCUMENTADA dentro del repo — 429★:**

| repo | ★ | licencia (verificada por bytes) | afiliación DOCUMENTADA |
|---|---|---|---|
| [e0404/matRad](https://github.com/e0404/matRad) | **298★** | **BSD-3-Clause** (`LICENSE.md`, 1.891 B, con sección DISCLAIMER y excepciones de terceros) | **DKFZ / German Cancer Research Center / Heidelberg** en README |
| [dicom/raystation-scripts](https://github.com/dicom/raystation-scripts) | 71★ | GPL-3.0 | **Norway** en README |
| [e0404/pyRadPlan](https://github.com/e0404/pyRadPlan) | 60★ | **BSD-3-Clause** (`LICENSE`, 1.496 B) | 🥇 **«Copyright (c) 2024-2026, DKFZ» DENTRO DE LA LICENCIA** |

🥇 **EMEA se lleva la capa de PLATAFORMA otra vez —como en seguros con APOSIN— PERO ESTA VEZ ESTÁ
VIVA, y es la primera vez que esta KB puede decirlo.** `matRad` tuvo push **el día mismo del pase
(2026-12-16)** y `pyRadPlan` el **2026-12-15**. 📌 **Contraste publicado explícitamente contra el
precedente de `financial`: allí `aposin/openinsuranceplatform` (94★, Viena) llevaba muerto desde
2019 mientras la región declaraba 65 % de adopción de IA generativa. Aquí la plataforma insignia de
la región se toca a diario.** ⇒ **«EMEA hace plataformas y las abandona» NO es una ley: es lo que
pasó en UN plano. Aquí se rompe.**

🥇 **Y hay un segundo activo específicamente europeo que no es código sino REGISTRO:
[`dlinrt.eu/products`](https://dlinrt.eu/products) cataloga productos de IA para radioterapia.** Es
exactamente el «registro centralizado» que pide la revisión de 2026 en *Radiotherapy and Oncology*
(ver `intel/trends.md`), y **existe ya para el lado COMERCIAL mientras el lado abierto no lo tiene.**

#### 🆕 `c43-M-EMEA` — el plano de la **FUNCIÓN RESPIRATORIA**: la región concentra a TODOS los fabricantes y no produce ni un lector

| dato | cifra | fuente |
|---|---|---|
| proveedores sanitarios que usan IA o planean adoptarla | **94 %** | estudio de la Comisión Europea, marzo de 2026 |
| mapa de proveedores de salud digital | **690 identificados: 196 con sede en la UE-27 frente a 345 en EEUU** | Comisión Europea |
| mercado de salud digital de la UE | **11.000 M€ (2023) → 61.200 M€ (2035)** | Comisión Europea |
| países de la UE que declaran diagnóstico asistido por IA | **cerca de tres cuartas partes** | informe de preparación de la OMS Europa, 2026 |
| marco vinculante | deberes de transparencia, documentación, gestión de riesgo y supervisión humana para alto riesgo | Reglamento de IA de la UE |

🥇🥇 **El hecho estructural de la región, y es una paradoja medida: EMEA es donde viven CASI TODOS los
fabricantes de espirometría del mundo —ndd (Zúrich), MIR (Roma), COSMED (Roma), Vitalograph (Ennis,
Irlanda), Schiller (Suiza)— y la región NO PRODUCE NI UN LECTOR DE FORMATO NATIVO.** Los seis canales de
marca (`sentrysuite`, `winspiro`, `easyone spirometer`, `cosmed spirometry`, `spirotrac`, `tremoflo`)
suman **cero** repos útiles. ⇒ **`Trend 199` («el código se concentra donde está el fabricante») no se
sostiene aquí: los fabricantes están, el código no.**

🥇 **Y lo que la región SÍ produce, verificado en fuente:**
[`drci-foch/OCR_EFR`](https://github.com/drci-foch/OCR_EFR) — **4★, MIT (1.020 B verificados)**, OCR de
informes de **EFR** (*épreuves fonctionnelles respiratoires*), del **DRCI del Hôpital Foch** (Francia);
[`snousias/avatree`](https://github.com/snousias/avatree) — 20★, modelado de árbol de vía aérea
anatómicamente válido, **Universidad de Patras** (Grecia) según la cita de *PLoS ONE* 2020, **sin
fichero de licencia**; y [`pefura/lung-function`](https://github.com/pefura/lung-function) — GPL-3.0,
push 2026-08-05, **índices espirométricos previstos, LLN y z-score para CAMERUNESES y otros africanos
negros**, que es la única pieza de todo el plano que ataca de frente el problema de la ecuación de
referencia fuera de las poblaciones de la GLI.

🥇 **Opportunities — el AI Act juega A FAVOR en este plano concreto, y conviene decirlo:** la
interpretación de una prueba funcional es **apoyo a la decisión diagnóstica**, con deberes de
documentación y supervisión humana, **pero el cuello de botella medido por la Comisión no es la norma:
es que el 50 % de los proveedores de salud digital del mapa son estadounidenses.** ⇒ El argumento de
venta europeo es **soberanía del dato y despliegue local** — y para eso
[`maziyarpanahi/openmed`](https://github.com/maziyarpanahi/openmed) (Apache-2.0, 6.245★, corre en
hardware propio) es el chasis, no un servicio gestionado fuera de la UE.
🔴 **El utillaje de formato nativo que existió, existió aquí y está muerto:**
[`cghr/spirotrac-util`](https://github.com/cghr/spirotrac-util) (Vitalograph Spirotrac) — **0★, sin
licencia, último commit 2014-11-18.**

#### Pase `c42` (2026-12-16) — plano de la **ANESTESIA / CUIDADO PERIOPERATORIO**

**EMEA GANA ESTE PLANO EN CÓDIGO, Y NO ESTÁ CERCA — y por primera vez en esta KB quien lo gana es el FABRICANTE.**

[`Draegerwerk/sdc11073`](https://github.com/Draegerwerk/sdc11073) (**58★, MIT, push 2026-12-11**),
[`Draegerwerk/SDCcc`](https://github.com/Draegerwerk/SDCcc) (14★) y
[`Draegerwerk/microSDC`](https://github.com/Draegerwerk/microSDC) (8★, **BSD-3-Clause**, push
2026-09-18) suman **80★ con afiliación documentada en el propio fichero de licencia**
(`Copyright (c) 2026 Draeger`; Drägerwerk AG, Lübeck). **Es el 85 % de toda la masa regional
documentada del plano y el 75 % de todo lo permisivo-y-mantenido que tiene la anestesia abierta
entera.**

🥇 **El hallazgo comercial: Dräger abre bajo MIT la capa de INTERCAMBIO (ISO/IEEE 11073 SDC) y mantiene
CERRADO el REGISTRO (Innovian).** ⇒ **La integración de dispositivo no se construye: se adopta. Lo que
se construye es el acta anestésica encima.** 🔴 **Y la plataforma de referencia de la competencia está
MUERTA o lisiada:** [`signove/antidote`](https://github.com/signove/antidote) (51★, pila
IEEE 11073-20601) **lleva sin push desde 2021-05-14**, y [`surgitaix/sdclib`](https://github.com/surgitaix/sdclib)
(26★, GPL-3.0, **SurgiTAIX, Herzogenrath**) **se declara en su propio README «no longer maintained» y
«not suitable for commercial products, medical devices, or any production environment»** pese a marcar
push 2026-10-27 (`Trend 205`).

**Regulación — el estado medido, y el calendario se movió a favor:**

- **Doble cumplimiento confirmado:** la guía conjunta del MDCG y el Consejo Europeo de IA
  (**MDCG 2025-6**, junio de 2025) estableció que un sistema de IA que sea producto sanitario cumple
  **MDR/IVDR y AI Act a la vez**.
- 🥇 **El plazo se retrasó un año: el *Digital Omnibus* sobre IA, Reglamento (UE) 2026/1744, aplazó las
  obligaciones de alto riesgo para productos sanitarios del 2 de agosto de 2027 al 2 de agosto de
  2028.** ⇒ **Un encargo que arranque hoy tiene una ventana real.**
- 🔴 **Pero la exención NO ocurrió.** La Comisión propuso en diciembre de 2025 sacar los productos
  sanitarios del régimen pleno de alto riesgo; el acuerdo político del **7 de mayo de 2026** y el texto
  del **8 de julio de 2026** los **mantienen en la Sección A del Anexo I**. **MedTech Europe respondió
  que «this is not the outcome MedTech Europe sought».**
- 🥇🥇 **El cuello de botella REAL no es la norma, es la capacidad de certificar: la 18.ª Encuesta de
  Organismos Notificados de la Comisión (publicada en marzo de 2026, datos a 31 de octubre de 2025)
  registra 33.175 solicitudes de producto sanitario frente a 17.549 certificados emitidos.** ⇒ **Vender
  en EMEA lo que NO es dispositivo —simulación, formación, el acta, la analítica retrospectiva— es la
  jugada de baja fricción, y conviene separarla en otro presupuesto de lo que sí requiere certificado.**

#### Pase 2026-12-16 (c44) — plano de la **DEGLUCIÓN**: EMEA aporta **un** activo, es de estudiantes, y la regulación acaba de regalar un año

🔴 **Todo el código EMEA on-plane de este plano es UN repositorio:**
[`IEEE-EMBS-E-JUST-SBC/DysphagiaGuard`](https://github.com/IEEE-EMBS-E-JUST-SBC/DysphagiaGuard)
— **Apache-2.0** (11.357 B canónico), **1★**, push **2026-08-28**. **Afiliación DOCUMENTADA dentro del
README: *Mechatronics Engineering, Egypt-Japan University of Science and Technology (E-JUST)*** ⇒ es la
única ubicación EMEA del plano probada en repo, y es **un capítulo estudiantil de la IEEE EMBS**, no una
empresa ni un organismo de norma. **EMEA es, en este plano, un trabajo de universidad.**

**Regulación medida — y la medición cambió respecto a lo que esta KB tenía:**
- 🥇 **El *Digital Omnibus on AI* (Reglamento (UE) 2026/1744) entró en vigor el 27 de julio de 2026 y
  RETRASÓ las obligaciones de alto riesgo.** Para la IA **embebida en productos regulados — los productos
  sanitarios con IA entre ellos — la fecha pasa del 2 de agosto de 2027 al 2 de agosto de 2028.** Los
  sistemas autónomos de alto riesgo del Anexo III pasan del **2 de agosto de 2026 al 2 de diciembre de
  2027**. ⚠️ **Parte de las fuentes recuperadas describe la PROPUESTA previa a la adopción; las fechas hay
  que contrastarlas contra el Diario Oficial antes de escribirlas en un contrato.**
- **Lo que YA aplica:** deberes de transparencia del **artículo 50 desde el 2 de agosto de 2026**,
  obligaciones de proveedor de IA de propósito general desde agosto de 2025, prohibiciones del artículo 5
  desde febrero de 2025.
- **Alcance:** la IA que **es** producto sanitario o va embebida en uno bajo **MDR/IVDR es automáticamente
  de alto riesgo** (MDR clase IIa, IIb y III, y clase I estéril o con función de medición). **Solapamiento
  MDR/AI Act: lo ya evaluado bajo MDR no debería exigir una evaluación de conformidad específica de IA si
  los requisitos equivalentes ya se valoraron.**

🥇 **LA JUGADA, Y ES DE ENCUADRE:** un sistema que **propone y se abstiene**, con el nivel IDDSI **firmado
por un profesional** y el *flow test* físico como autoridad, **se defiende mejor como herramienta de apoyo
que como dispositivo de diagnóstico**; un clasificador que emite el nivel por sí solo cae de lleno en el
alto riesgo. **Y el aplazamiento a 2028 es la ventana comercial: hay un año más de margen del que esta KB
tenía apuntado.** 📌 **Separar en el presupuesto lo que es apoyo de lo que requiere certificado, como ya se
concluyó para radioterapia en EMEA.**

🔴 **HUECO DECLARADO:** no se localizó ningún instrumento europeo específico de **disfagia, logopedia o
textura de dieta** (ni norma, ni guía de agencia, ni registro). La **ESSD** (sociedad europea del tema)
**no aparece con activo abierto alguno en GitHub** en el censo de cuerpo de norma de `44-P3`.

#### Pase 2026-12-18 (`c45`) — plano de la **HERIDA CRÓNICA**: 🥇🥇🥇 **EMEA GOBIERNA EL PATRÓN DE ORO DEL PLANO, Y LO HACE SIN QUE NINGUNA NORMA SE LO EXIJA**

**El hallazgo regional del pase, y corrige dos pases previos de esta misma KB.** `c43` escribió que EMEA
*«concentra a TODOS los fabricantes y no produce ni un lector»*; `c44`, que aporta *«un activo, y es de
estudiantes»*. **Aquí EMEA no aporta un activo: aporta el BENCHMARK CONTRA EL QUE ENTRENA TODA LA CAPA ML
DEL PLANO.**

**Comité del Diabetic Foot Ulcer Challenge, leído DENTRO del repo**
([`dfu-challenge/dfu-challenge.github.io`](https://github.com/dfu-challenge/dfu-challenge.github.io),
push **2026-12-14**):

| afiliación documentada | región | peso |
|---|---|---|
| **Manchester Metropolitan University (UK)** | EMEA | 4 personas, **incluidos los dos *technical chairs*** (Connah Kendrick, Bill Cassidy) |
| **University of Manchester + Manchester Royal Infirmary (UK)** | EMEA | cátedra de Medicina |
| **Fachhochschule Dortmund (Alemania)** | EMEA | 3 personas |
| National Tsing Hua · Yang Ming Chiao Tung (Taiwán) · Sogang (Corea) | APAC | 3 |
| University of Southern California (EE. UU.) | North America | **1** |

⇒ 📌 **LEY EXTENDIDA.** `financial` 41 formuló: *«la oferta abierta sigue al que debe OPERAR un expediente,
no al que debe OBEDECER una regla.»* **Este plano añade un tercer sujeto, y es el más productivo de los
tres: EL QUE CONVOCA EL CONCURSO.** No hay mandato que obligue a DFUC — **hay un congreso** — y produce más
substrato on-plane que cualquier deber estatutario censado en 45 pases.

**Regulación (según se informa):** las disposiciones principales del Reglamento de IA se aplican desde el
**2026-08-02**, y **los requisitos específicos para productos sanitarios con IA desde el 2027-08-02**
(Deloitte). 2026 es la **fase de integración** con MDR/IVDR, con el objetivo declarado de **evitar el doble
ensayo** en la evaluación de conformidad (Taylor Wessing), aunque la industria **está dividida** sobre si
encajará: el MDR habla de *fabricante* y *usuario final* y el Reglamento de IA de *proveedor* y
*responsable del despliegue* (RAPS), y hay voces pidiendo **mover los requisitos de alto riesgo al propio
MDR/IVDR**. **Italia aprobó la primera ley nacional de IA integral de la UE (Ley 132/2025)**, con potestad
sancionadora prevista para **octubre de 2026** (HealthAI). Austria regula por MDR + *Medizinproduktegesetz*.

**Adopción:** en DACH y Nórdicos el foco pasó de experimentar a **implantación gobernada y escalable**, con
**formación estructurada aún escasa** y uso de herramientas **no aprobadas ni validadas** (Wolters Kluwer).

**Oportunidad:** la región **convoca el benchmark y regula el despliegue, pero no tiene producto**. Un
estudio que llegue con `P45-1` **ya alineado al vocabulario DFUC y a la cadena MDR+AI Act** vende
**conformidad y patrón de oro a la vez** — y es el único sitio del plano donde esas dos cosas coinciden.
🔴 **Hueco declarado:** no encontré **cifras de adopción 2026 para EMEA en conjunto**, sólo DACH/Nórdicos.
🔴 `eur-lex` **rechazado por política de red (25.º pase consecutivo)**: las fechas son de fuente secundaria.


#### Pase 2026-12-19 (`c46`) — plano de la **INCONTINENCIA**: 🥇🥇 **la región gobierna la NORMA por segundo pase consecutivo, pone el único dataset del plano, y aun así entrena sobre datos americanos**

**Masa regional:** 66★ (openEHR 60 + hl7-be 2 + PFUS1 3 + ANS 1 + bootcamp 1) — **el 9,2 % de la masa
estricta**, pero **el 100 % de los instrumentos normativos del plano**.

🥇🥇 **LA NORMA ES DE AQUÍ, Y ES LA SEGUNDA VEZ SEGUIDA.** `c45` halló que el comité del Diabetic Foot Ulcer
Challenge es británico. `c46` halla que **el ICIQ-UI SF publicado como arquetipo vive en
[`openEHR/CKM-mirror`](https://github.com/openEHR/CKM-mirror) bajo el espacio `uk.org.clinicalmodels`**
(⛔ **CC BY-SA 4.0** leído por bytes; la API decía `NOASSERTION`), y que **los dos únicos fiscalizadores que
publican algo del plano son europeos**:
- [`ansforge/IG-fhir-medicosocial-transfert-donnees-dui`](https://github.com/ansforge/IG-fhir-medicosocial-transfert-donnees-dui)
  — **la Agence du Numérique en Santé francesa**, **MIT**, **push de ayer**, con
  `TDDUIQuestionnaireSituationSSIADDefinition.fsh`: el cuestionario de situación del **SSIAD**
  (servicio de enfermería a domicilio). **Es el equivalente francés de lo que `gematik` es para Alemania en
  esta KB, y aparece por primera vez.**
- [`hl7-be/patient-monitoring`](https://github.com/hl7-be/patient-monitoring) — **HL7 Bélgica**, licencia
  **CC0 / FHIR de HL7** por bytes, con `example-incontinence-score.fsh`.

🥇 **Y EL ÚNICO DATASET DEL PLANO TAMBIÉN ES DE AQUÍ:**
[`dasolma/pfus1`](https://github.com/dasolma/pfus1) — **PFUS1, el primer dataset de segmentación de
ecografía de suelo pélvico** (110 pacientes, 9 órganos), **financiado por MCIN/AEI (Agencia Estatal de
Investigación, España)** y con autoría documentada en el propio repo (Solís-Martín, Sainz, Galán-Páez).
⚠️ **Con la inversión de licencia del plano: datos CC BY en Zenodo, código SIN fichero de licencia.**

🔴 **LA PARADOJA DE LA REGIÓN, MEDIDA:** teniendo norma y dataset propios, **el modelo que alguien de aquí
entrena usa datos de EEUU**: [`isrodam/FemHealth-UI-ML-Classifier`](https://github.com/isrodam/FemHealth-UI-ML-Classifier)
(bootcamp **Factoría F5**, España, afiliación documentada en el README) clasifica el tipo de incontinencia
femenina **sobre NHANES 2021-2023**. ⇒ 📌 **No hay encuesta europea equivalente reutilizable en abierto, y
eso es un hueco de DATO, no de modelo.**

**Regulación (fuentes secundarias, «según se informa»):** 2026 es el año de **integrar AI Act ↔ MDR/IVDR ↔
EHDS** para no duplicar la evaluación de conformidad; el **Digital Omnibus** podría alterar el tramo de alto
riesgo de producto sanitario, con negociación hasta finales de 2026; **51 organismos notificados** bajo MDR,
y la designación bajo AI Act exige competencias adicionales; el EHDS condiciona el acceso a categorías
especiales de dato a entornos seguros que demuestren cumplimiento GDPR+AI Act; **sólo Alemania y, en menor
medida, Francia tienen vía estructurada de reembolso**.

🔴 **Huecos declarados:** **ningún** artefacto del plano hallado de **Alemania, Países Bajos, Nórdicos,
Italia, Polonia ni Oriente Medio/África**. `gematik` —la agencia que esta KB cita desde `c32`— **no publica
nada de continencia**. Y la búsqueda regional **no encontró a `ansforge` ni a `hl7-be`: los encontró
`search/code`**.


#### Pase 2026-12-23 (`c48`) — plano de la **NUTRICIÓN CLÍNICA**: 🥇 **la región tiene EL FORMULARIO —dentro de un EMR del NHS— y lo tiene MUERTO Y EN AGPL**

**Lo medido.** [`IMS-MAXIMS/openMAXIMS`](https://github.com/IMS-MAXIMS/openMAXIMS) (64★, **AGPL-3.0**,
último push **2020-07-31**) es el PAS/EPR británico abierto, y **es el único EMR del censo que trata el
cribado nutricional como objeto de primera clase**: `Nursing/src/ims/nursing/forms/nutritionalriskassessment`
y `Nursing/src/ims/nursing/domain/impl/Nutritional…`. **Lo encontró `search/code` por la RUTA**, no por
ninguna búsqueda de nutrición. ⇒ **la región que mejor resolvió el problema lo dejó en una licencia que
contamina el entregable y en un repositorio sin push desde hace seis años.**

El tier de imagen clínica también es de aquí y también está sin conceder:
[`fk128/sarcopenia-ai`](https://github.com/fk128/sarcopenia-ai) (**34★ — el activo clínico más estrellado
del plano**, `NOASSERTION`, 2023-05-26) y [`neuromath/SpinoSarc`](https://github.com/neuromath/SpinoSarc)
(3★, `NOASSERTION`, 2026-08-24). **El techo clínico del plano es europeo y no se puede reutilizar.**

🔴 **Y los cuerpos de norma europeos del plano no publican nada: `ESPEN nutrition` = 2 hits, los dos de
0★ y sin licencia** (uno son **pósters**); `BAPEN nutrition` = **0**. El `MUST`, que es el instrumento de
cribado estándar del Reino Unido, **no está implementado en las 100 calculadoras de
[`u9401066/medical-calc-mcp`](https://github.com/u9401066/medical-calc-mcp)** — que sí trae NRS-2002
(europeo, de la ESPEN) y MNA. **La región cuyo instrumento es más usado es la única cuyo instrumento no
está codificado.**

**Contexto de industria.** Un estudio de la Comisión Europea de marzo de 2026 reporta que el **94 % de
los proveedores sanitarios ya usa IA o planea adoptarla**, y que de **690 proveedores de salud digital
identificados, 196 están en la UE-27 frente a 345 en EE. UU.** — con los europeos concentrados en IT
sanitario y administración y **presencia limitada justamente en IA**. La OMS Europa reporta que **cerca
de tres cuartas partes de los países de la UE ya usan diagnóstico asistido por IA**, con formación
estructurada escasa. El AI Act es el motor regulatorio; el cuello de botella declarado es **gobernanza y
plantilla**, no permiso.


#### Pase 2026-12-23 (`c49`) — plano de la **DESHIDRATACIÓN**: 🥇🥇🥇 **la región escribió el deber de nutrición y BORRÓ el de hidratación entre el borrador y la publicación**

**Lo medido.** El instrumento de la región es **NICE CG32, *Nutrition support for adults*** (publicada
2006-02-22, última actualización 2017-08-04). Obliga a **cribar a TODO paciente ingresado al ingreso** y a
**todo externo en su primera consulta**, repitiendo **semanalmente** en planta, y exige que **todo trust
hospitalario de agudos emplee al menos 1 enfermera especialista en soporte nutricional**. **No existe una
guía NICE de «nutrición e hidratación» para adultos hospitalizados.**

- 🥇🥇🥇 **Y aquí está el hallazgo de la región:** **un borrador de 2005 de esa misma guía SÍ trataba la
  hidratación** —sus apéndices recogían los factores a considerar antes de modificar los métodos de
  *«nutrition and hydration»*— **y la versión publicada no la lleva como tema propio.** ⇒ **no es que el
  regulador europeo no se haya ocupado del plano: es que se ocupó y lo RETIRÓ.** Es una ausencia **activa**,
  no un hueco por descuido, y cambia por completo el argumento de venta: no se le puede decir al cliente
  «esto aún no está regulado», hay que decirle «esto se desreguló».
- **El artefacto de la región nació esta semana:**
  [`DxMaroAi/fluid-balance-chart`](https://github.com/DxMaroAi/fluid-balance-chart) — **MIT (1.070 B leídos
  por bytes), 0★, push 2026-12-23**. Hoja de 24 h de ingesta oral e IV, orina y drenajes. **Es el único
  resultado de la perífrasis `fluid balance chart nursing` (1 hit) en todo GitHub.**
- **Mercado y estructura, medidos por la Comisión:** el estudio de marzo de 2026 dice que **94 % de los
  proveedores sanitarios usan o planean usar IA**, y mapea **690 proveedores de salud digital: 196 con sede en
  la EU27 frente a 345 en EE. UU.** 🔴 **Los proveedores europeos están en health IT nuclear y administrativo,
  y poco presentes en IA, genómica y biosensores.** La OMS añade que **~3/4 de los países de la UE** ya
  declaran diagnóstico asistido por IA.
- 🔧 **Oportunidad:** el cuello de botella declarado por las fuentes **no es el modelo, es la gobernanza, la
  plantilla y la integración**, con *shadow AI* (herramientas no aprobadas ni validadas) citado explícitamente.
  **El AI Act empuja al comprador hacia documentación, gestión de riesgo y supervisión humana** ⇒ lo vendible
  es el expediente, y el plano de la hidratación es un buen primer caso porque **no hay nada que migrar**.

#### Pase 2026-12-24 (`c50`) — plano de la **ÚLCERA / LESIÓN POR PRESIÓN**: 🥇🥇 **la región gobierna la NORMA del plano — y la norma se lee gratis y NO se puede reimprimir**

- **La guía internacional es el cuerpo de norma del plano y EPUAP lo cogobierna:** *Prevention and
  Treatment of Pressure Ulcers/Injuries: Clinical Practice Guideline*, **4.ª edición (2026)**, de
  **EPUAP + NPIAP + PPPIA**, con **240+ expertos**, metodología **GRADE** y glosario fechado
  **2026-09-01**. ⚠️ **Matiz honesto que esta KB debe anotar: la dirige la profesora Janet Cuddigan, que
  es del NPIAP —norteamericano—, así que la región NO posee la norma: la COGOBIERNA.** El sobre
  (`50-P10`) dijo «EMEA pone la norma» y la realidad es un comité tripartito.
- 🔑 **El régimen de uso es el hallazgo:** descarga **gratuita**, y **reimprimir la guía completa o la
  Quick Reference Guide NO está permitido**; sí está permitido **usar las declaraciones con su designación
  de categoría**. ⇒ **Una norma de acceso abierto y reutilización prohibida.** Para un engagement:
  **se puede citar el estadio, no empotrar el texto.**
- **La guía ABANDONA el término por el que esta KB midió el plano durante 49 pases:** usa *«injury»* en vez
  de *«ulcer»* *«por el creciente reconocimiento internacional»*.
- **Contexto de adopción, medido:** el estudio de la Comisión Europea (marzo 2026) da **94 % de proveedores
  usando o planeando IA** y proyecta diagnóstico por IA cerca del **80 % en 2029**; la OMS-Europa publica
  en 2026 un informe de preparación (estrategias nacionales, gobernanza del dato, fuerza de trabajo) y
  cerca de **tres cuartos de los países de la UE** ya declaran diagnóstico asistido por IA. El cuello de
  botella declarado es **gobernanza, plantilla e integración**, con *shadow AI* como riesgo explícito.
- **Oportunidad — el hueco es de OFERTA, y este plano lo enseña en bruto.** La Comisión mapea **690
  proveedores de salud digital: 196 en la EU27 frente a 345 en EE. UU.**, con los europeos concentrados en
  health IT nuclear y administrativo y **poco presentes en IA**. **En este plano la región aporta
  exactamente DOS repos y ninguno llega a 2★** (`mahyarmohammadlou`, MIT 1.075 B; `ajlarasljanin`, sin
  licencia). ⇒ **Quien ponga la implementación de referencia de la 4.ª edición —con la designación de
  categoría citada y el texto NO empotrado— no compite contra nadie.**

#### Pase 2026-12-24 (`c51`) — plano de la **CAÍDA DEL PACIENTE HOSPITALIZADO**: 🥇🥇🥇 **la región gobierna la norma del plano Y LA USA PARA APAGAR EL ARTEFACTO — primera vez en esta KB que una guía JUBILA el instrumento de medida**

- 🔴 **NICE `NG249` (2025), recomendación `1.2.1.1`: NO USAR herramientas de predicción de riesgo de caída
  para predecir el riesgo de caer en el hospital** en pacientes ingresados. La `1.1.1` lo generaliza a
  cualquier persona. **La base de evidencia citada es específicamente la Morse Fall Scale**, que un estudio
  británico halló *«no satisfactoria para predecir caídas en el hospital»*.
- **Lo que la guía manda EN SU LUGAR:** valoración multifactorial de factores **modificables** para **todo**
  ingresado de **≥65**, y para **50–64 con ≥1 factor de riesgo**. ⇒ **sustituye la PUNTUACIÓN por la
  PRECAUCIÓN UNIVERSAL.**
- 🔑 **Consecuencia comercial directa, y es lo más vendible del pase:** en esta región **un predictor de
  caídas es un PASIVO**, no un producto. Ver el anti-patrón `P159`.
- 🥇 **La región tiene además el ÚNICO registro nacional continuo del plano en el mundo:** el **National
  Audit of Inpatient Falls (NAIF)**, del Royal College of Physicians bajo el programa **FFFAP**, auditoría
  web continua de Inglaterra y Gales sobre *acute*, salud mental, comunitarios y especializados. El informe
  de **2025** cubrió **1.628 de 1.894 = 86 %** de las fracturas de fémur intrahospitalarias de 2024, y
  **en 2026 amplió el alcance más allá de la fractura de cadera** a otras lesiones.
- **Pero la oferta europea del plano es pobre y eso reproduce el hueco estructural:** la región aporta
  **2 de los 4** activos permisivos y vivos (`TheodoreIoannidis/FallGuard` MIT 4★, `banzaicolo/Somnia`
  MIT 2★) y **ninguno es de puntuación**: los dos son de **detección**. **La norma empujó y la oferta se
  movió.**
- **Contexto:** la Comisión proyecta el diagnóstico con IA **cerca del 80 % de adopción en 2029**; el
  cuello de botella declarado es **gobernanza, plantilla e integración**, con el cumplimiento todavía
  demostrado por **autoevaluación y expediente en papel**; el AI Act trata como alto riesgo buena parte de
  la IA clínica vía MDR/IVDR.


#### Pase 2026-12-24 (`c52`) — plano de la **CONTENCIÓN FÍSICA / SUJECIÓN**: 🥇🥇 **la región pone la norma que RESTRINGE el acto y el único RELOJ CORTO del mundo — 30 minutos — y su código del plano es copyleft y está muerto**

**Lo medido.** `52-P10` predijo que EMEA pondría la **NORMA**. ✅ **Confirmado**, y con tres capas:

- **NHS England — *Identifying Restrictive Practice* (2025)**, adoptada por políticas de *trust* de 2026.
  🥇 Su aportación conceptual es la más útil del plano: reconoce que **la práctica restrictiva ocurre de
  formas que no siempre se registran como contención**. ⇒ **El problema de datos no es medir la
  contención declarada, es que una parte no se declara.**
- **Irlanda (HSE)** — el periodo continuo de contención física **nunca debe superar los 30 minutos**.
  **Es el reloj más corto medido en cualquier región de este plano.**
- **España (Madrid)** — prescripción médica, límite temporal y revisión periódica obligatorios; la
  literatura de 2026 trata la reducción de contenciones como **indicador de calidad y humanización**.

⚠️ **`3052-G3`: NO se encontró ninguna guía NICE ni norma paneuropea nueva de 2026 para este plano.** La
búsqueda devolvió sobre todo política hospitalaria y literatura descriptiva. **Es un hueco declarado, no
una cobertura.** `52-P9`: ningún texto normativo primario de esta región fue leído.

🔴 **El código de la región, y es la fila más honesta del censo:**
[`NAM-Beyond/Decompte-isocon`](https://github.com/NAM-Beyond/Decompte-isocon) — **el ÚNICO repo clínico del
plano en todo GitHub con fichero de licencia**: contador de tiempo acumulado de **aislamiento y
contención** en psiquiatría, de origen francés (*isolement/contention*). **GPL-3.0 verificada por bytes
(35.149 B), 1★, sin push desde 2021-07-30.**
⇒ **Copyleft fuerte: se puede desplegar, NO se puede incorporar a un producto cerrado.** Y la región que
pone el reloj de 30 minutos **no pone ni un repo permisivo para cumplirlo.**

🥇 **El captor léxico de la región, medido y nombrado:** las 180 coincidencias de `"sujeción mecánica"` en
`search/code` son **al 100 % volcados del BOE español** (`legalize-dev/legalize-es`). ⇒ **El sustrato en
castellano de este plano es NORMA ESPAÑOLA, no código latinoamericano** — lo contrario de lo que una sonda
en español sugeriría, y la razón por la que la colocación regional se hace por afiliación documentada.

🔧 **Oportunidad:** la región tiene **norma + reloj + ningún instrumento permisivo**. El encargo natural es
el **temporizador de contención con umbral por jurisdicción** (`P168`) y, sobre todo, el problema que la
propia NHS England nombra: **detectar la práctica restrictiva NO REGISTRADA COMO TAL.**

### APAC
- **Terminología como columna vertebral.** [Taiwan-Health-MCP](https://github.com/healthymind-tech/Taiwan-Health-MCP)
  (MIT, 73 herramientas) ya resuelve ICD-10-CM/PCS, SNOMED CT, LOINC y fármacos TFDA. Es la base
  más avanzada de la región para un agente que debe codificar correctamente.
- **Vender validación local, no el modelo.** Con ~30% de pilotos llegando a producción y la
  explicabilidad como cuello de botella declarado, el entregable que desbloquea presupuesto es el
  **protocolo de validación local**, no un modelo más.
- **Sustituibilidad de proveedor como requisito.** Donde la responsabilidad recae en la institución
  (Singapur) o la IA sanitaria es alto riesgo (Vietnam), la abstracción de proveedor de modelo es
  requisito de arquitectura y por tanto trabajo presupuestable.


- **(2026-11-25) El número que hay que llevar a toda conversación de APAC: sólo ~30 % de las
  pruebas de concepto llegan a producción clínica.** Y encaja con el resto de lo medido: una
  encuesta de HIMSS a 200 clínicos y responsables de TI en **13 mercados** de la región encuentra
  que el **46 %** empezó su programa de IA en los últimos 12 meses y que el obstáculo principal
  es el **coste (67 %)**; IDC añade que **75 %** de los proveedores de la región cree que lo
  agéntico rinde más que la IA generativa. Un mercado que acaba de empezar, con expectativa alta
  y mortalidad de pilotos del 70 %. **El entregable que se vende aquí es el que sobrevive a esa
  mortalidad: validación local, criterio de promoción y coste por caso**, no un modelo más.
  ⚠️ Encuestas de proveedor y de analista; dirección, no punto.
- **(2026-11-25) Corea del Sur, regulación nueva y concreta que el ciclo 6 no tenía.** La **AI
  Basic Act surtió efecto el 2026-01-22** y nombra explícitamente como alto impacto la
  **operación del sistema sanitario** y el **desarrollo y uso de dispositivos médicos**. El deber
  central del operador de alto impacto es la **supervisión humana**, más transparencia y
  evaluación de impacto; y **aplica extraterritorialmente** a actividades que afecten al mercado
  o a usuarios coreanos aunque ocurran fuera. Para Globant esto es directamente presupuestable:
  el artefacto que la satisface es una **matriz de supervisión humana por fase** —el mismo
  entregable que exige AIHGle 2.0 en Singapur— y no un informe de precisión. ⚠️ Las fuentes
  discrepan sobre el Decreto de Aplicación (enero de 2026 frente a una modificación de julio de
  2026) y la prensa local recoge quejas por vaguedad de los términos: verificar el texto vigente
  antes de comprometer alcance.
- **(2026-11-25) India: el encargo es «adoptar y mantener», no «construir».** Medido por
  organización en lugar de por palabras clave, la National Health Authority **sí publica** tooling
  permisivo —[NHA-ABDM/ABDM-wrapper](https://github.com/NHA-ABDM/ABDM-wrapper) es **Apache-2.0**
  y existe con refs=37, aunque `search` no lo liste— pero el resto de la organización está
  **parado desde 2024** y parte no tiene licencia. Con la puerta regulatoria más ligera de APAC,
  **sigue siendo el mejor par riesgo/recompensa de la región**, y ahora con un alcance más
  pequeño y más defendible que el que el ciclo 6 suponía.
- **(2026-11-25 · c8) APAC está POR DELANTE de LATAM en uso secundario, al contrario que en los
  planos de imagen y scribes — y hay nombres y escalas concretas.** El ecosistema OMOP tiene aquí
  su implantación más profunda: en **Corea** las reclamaciones nacionales de **HIRA** están
  mapeadas al CDM **para toda la población** (serie 2010-2019), **KIDSNet** declara una red de
  **7 hospitales y 1,69 M de pacientes pediátricos** (julio de 2026), y **Australia** tiene
  **AHDEN** para adopción nacional. El **Simposio OHDSI APAC 2026** se celebró el **13-15 de
  noviembre en la Universidad Yonsei, Seúl**. **Japón es el menos maduro de los grandes**: el
  mapeo del vocabulario de fármacos sigue en curso. Lectura comercial: en Corea y Australia se
  vende **capa analítica y agéntica sobre un nodo que ya existe**; en Japón e Indonesia se vende
  todavía **el ETL y el vocabulario**. Preguntar primero si hay nodo, nunca presuponerlo.
  ⚠️ Cifras de material de la propia comunidad OHDSI (slides de community call).
- **(2026-11-25 · c8) Corea añade obligación dura en enero de 2026 — segundo régimen APAC con
  nombre.** La **AI Basic Act** coreana, **en vigor desde enero de 2026**, impone obligaciones de
  gestión de riesgo a sistemas de **alto impacto**, sanidad incluida. Junto a AIHGle 2.0 de
  Singapur (ciclo 7), son los dos marcos de la región que ya exigen **artefactos**, no intenciones.
  Y encaja con el dato que esta KB viene usando para APAC: **sólo ~30 % de las pruebas de concepto
  llegan a producción clínica**. El entregable que desbloquea sigue siendo el **expediente de
  gestión de riesgo y el criterio de promoción**, acordados antes del piloto.
- **(2026-11-25 · c8) El dato que ordena la conversación agéntica en APAC:** IDC reporta que
  **el 75 % de los proveedores sanitarios de Asia-Pacífico espera más ganancia de productividad
  de la IA agéntica que de la GenAI sin agentes**. Es la región donde el discurso agéntico tiene
  mejor recepción declarada, con la barrera de **coste al 67 %** (HIMSS, 13 mercados). Es decir:
  **la objeción no es de concepto, es de precio** — argumentar con coste autoalojado publicado
  (ver el patrón de scribe del pase de la mañana) y con substrato Apache-2.0 que no añade licencia.

**[c9 · Investigación clínica] Mandato CDISC sin tooling regional: 0 repos.**
Las consultas `PMDA CDISC submission` y `NMPA clinical data` devuelven **0 repos** en el canal de
precisión. Japón exige sumisión electrónica en estándares CDISC para registro de nuevos fármacos
(requisito establecido desde la segunda mitad de la década pasada; **el hecho normativo es
conocido, pero esta KB no lo ha verificado en fuente primaria este pase — tratar como pendiente
de verificación, no como cita**), y aun así el tooling abierto específico de la región no existe:
se usa el del plano global (pharmaverse/CDISC), en inglés. **Oferta:** aseguramiento y validación
de sumisión sobre CORE para sponsors regionales, que es exactamente lo que el mercado dice
necesitar: Roche reporta que sólo ~30% de las PoC de IA sanitaria en APAC llegan a producción
clínica, y HIMSS (13 mercados) sitúa el coste como barrera principal para el 67%. IDC añade que
el 75% de los proveedores de la región considera que la IA agéntica rinde más que la generativa.
**Regulación que ayuda a vender aseguramiento:** la guía nacional de Singapur de 2026 está
orientada a **asignar responsabilidad** más que a aprobar producto, y la *AI Basic Act* de Corea
del Sur está en vigor desde enero de 2026 con obligaciones de gestión de riesgo para sistemas de
alto impacto. Donde la norma asigna responsabilidad, el entregable es la evidencia.

**c12 · Patología digital — el primer Clase III de IA generativa del mundo salió de aquí**
- **NMPA (China):** el software de IA que sólo asiste al clínico es **Clase II**; el que emite
  diagnóstico autónomo exige **Clase III** con ensayo clínico. En **mayo de 2026** Deshi Bio obtuvo
  el **primer certificado NMPA Clase III para un software de diagnóstico de cariotipo cromosómico
  basado en LLM**. Es el dato que rompe la narrativa de que lo generativo no cruza puertas
  regulatorias: cruzó, en diagnóstico de laboratorio, y en esta región.
- **India:** CDSCO publicó su guía vigente de *Medical Device Software* el **2026-07-21**.
  **Corea del Sur:** la *AI Basic Act* está en vigor desde **enero de 2026**, con obligaciones de
  gestión de riesgo para sistemas de alto impacto, sanidad incluida.
- **El cuello de botella medido no es el modelo: es el paso a producción.** Roche sitúa en **~30 %**
  los PoC de IA sanitaria de APAC que llegan a uso clínico real; HIMSS mide que el **46 %** de las
  organizaciones arrancó su programa de IA en los últimos 12 meses y que el **67 %** señala el
  coste como obstáculo principal; IDC reporta que el **75 %** de los proveedores de la región
  atribuye más productividad a lo agéntico que a lo generativo. La oferta que encaja es **cruzar el
  PoC**: validación, integración con el LIS y expediente Clase II/III, no otro piloto.
#### c13 · Vigilancia poblacional — la herramienta AMR más usada del mundo es australiana

| Activo | Licencia (bytes) | Señal | Procedencia / oportunidad |
|---|---|---|---|
| [tseemann/abricate](https://github.com/tseemann/abricate) | GPL-2.0 | **525★/106f** · push 11-17 | Melbourne (Australia) · **la pieza AMR más estrellada del mundo**, y es de un solo autor |
| [tseemann/nullarbor](https://github.com/tseemann/nullarbor) | GPL-2.0 | 145★/38f · push 2025-12 | «Reads to report» para salud pública · mismo autor |
| [liampearson/nndss](https://github.com/liampearson/nndss) | **SIN FICHERO DE LICENCIA** | **0★** | Sistema australiano de notificación obligatoria. **Cero estrellas y sin licencia** |
| [docligot/aedesproject](https://github.com/docligot/aedesproject) | CC BY-SA 4.0 | 22★/7f | Filipinas · predicción temprana de dengue · parado 2020-10 |

**El dato estructural de APAC en este plano:** la región tiene **la cabeza del sub-plano AMR**
(abricate, 525★) y **nada institucional**. Es el espejo exacto de NA: allí la agencia licencia
bien y la herramienta es local; aquí la herramienta es mundial y **el respaldo institucional no
existe en GitHub**. El riesgo de concentración es real: abricate y nullarbor son del **mismo
mantenedor individual**.

**Oportunidad:** `abricate` es **GPL-2.0** — se ejecuta como herramienta externa sin contaminar
nada (invocación por proceso, no enlazado), así que es seguro componerla bajo un orquestador
propietario. Combinada con `hAMRonization` (LGPL-3.0) para normalizar salidas, da la **tubería
AMR más barata del mundo**: dos piezas, ambas copyleft, ninguna de las dos contaminante por
invocación.

**Vietnam es el país vendible del plano en APAC:** su Ministerio de Salud ya publicó el **plan
nacional de RAM 2026–2030** (fuente OMS), que incluye explícitamente **reforzar los sistemas de
vigilancia de resistencia, uso y consumo de antimicrobianos** en salud humana. Es una
obligación **fechada, nacional y con presupuesto de Estado**, es decir el caso más cercano a un
comprador real que este plano ofrece fuera de NA.

**Regulación:** no hay marco regional. **Ley Marco de IA de Corea del Sur en vigor desde enero
de 2026** (obligaciones de gestión de riesgo para sistemas de alto impacto, salud incluida);
**Singapur** actualizó sus guías de IA sanitaria centrándose en **asignar responsabilidad** más
que en aprobar producto, y KPMG describe el paso de piloto a **despliegue sistémico para final
de 2026**; **Japón añadió análisis de riesgo para agentes de IA a sus directrices empresariales
en marzo de 2026** (ya registrado en c11, sigue siendo la única directriz APAC que menciona
*agentes*); China codifica cada vez más IA médica y hace de la healthtech prioridad de su 15º
plan quinquenal. Adopción (HIMSS, 200 respuestas en 13 mercados): **46%** inició programas en
los últimos 12 meses y **67%** señala el coste como barrera principal; Roche estima que sólo
**~30%** de las pruebas de concepto APAC llegan a producción clínica.


#### c14 — Salud conductual: la única región que produce el agente, y por qué eso es un activo y un riesgo

**Dato estructural del pase: la cabeza agéntica permisiva del plano es APAC-académica.**
EmoLLM (MIT, 1799★), SoulChat (Apache-2.0, 776★), SoulChat2.0 (Apache-2.0, 262★, "gemelo
digital del consejero"), SoulChat-R1 (Apache-2.0, dataset de cadena de pensamiento),
MindChat (GPL-3.0, 721★ — copyleft). Es la primera vez en catorce pases que Norteamérica no
lidera la capa de agente.

Oportunidades:

1. **Usar APAC como fuente de modelo, con revalidación explícita.** Las licencias (MIT,
   Apache-2.0) permiten el uso comercial; lo que no viaja es la validación clínica: están
   entrenados en chino y sobre práctica clínica china. El entregable vendible es precisamente
   **el trabajo de revalidación y adaptación**, no el modelo.
2. **Corea: obligaciones ya vigentes.** La **AI Basic Act** coreana entró en vigor en **enero de
   2026** e impone obligaciones de gestión de riesgo a los sistemas de alto impacto, salud
   incluida. Hay demanda de cumplimiento con fecha pasada, igual que Part 2 en EE. UU.
3. **Singapur: responsabilidad antes que producto.** La actualización 2026 de las *AI in
   Healthcare Guidelines* se describe como menos centrada en aprobar productos y más en
   **asignar responsabilidad**. Encaja con vender gobernanza y trazabilidad, no un modelo.
4. **El hueco de ejecución, cuantificado.** Sólo ~**30 %** de las pruebas de concepto de IA
   sanitaria en APAC llegan a producción clínica (Roche); el **67 %** cita el coste como
   obstáculo principal y **46 %** de las organizaciones empezaron su programa de IA en el
   último año (HIMSS, 200 clínicos y responsables de TI en 13 mercados). IDC añade que **75 %**
   de los proveedores de la región espera más productividad de la IA agéntica que de la GenAI
   sin agentes. El producto es **llevar el piloto a producción**, no iniciar pilotos.
5. **China, con cautela.** Se reporta endurecimiento de reglas sobre IA médica, privacidad y
   responsabilidad de plataforma, en un panorama descrito como dinámico y poco transparente.
   Fuente de modelos sí; jurisdicción de despliegue, sólo con asesoría local.


#### c15 · Plantilla clínica — la región es el origen de la migración, y el software está en el destino

- **Filipinas es el mayor exportador de enfermería del mundo, y paga un déficit propio.** Las
  fuentes del pase reportan más de **3.000** enfermeras y cuidadoras desplegadas a **Japón** bajo
  el JPEPA —esquema que exige aprobar el examen nacional japonés **en japonés**, una barrera
  sustancial— y del orden de **10.000** profesionales sanitarios filipinos en **Australia**.
  El coste doméstico se proyecta en un déficit propio de **90.000** enfermeras para 2028.
  → El producto no es reclutar: es **gestionar la cola de cualificación** (idioma, examen,
  evaluación de competencias) que hoy se lleva en hojas de cálculo.
- **Australia: la vía de registro es el proceso, y es nombrable.** Filipinas no está entre los
  países aceptados en la *Full Skills Assessment* de ANMAC, de modo que el candidato pasa por el
  registro ante la NMBA vía **Ahpra** (vía de cualificados internacionales) y después por una
  *Modified Skills Assessment*. Es un flujo multi-organismo con estados y plazos — exactamente la
  forma de problema que un agente de orquestación resuelve bien. *Verificar los requisitos
  vigentes de idioma y evaluación con Ahpra antes de comprometerlos en una propuesta: las fuentes
  de este pase son secundarias y cambian.*
- **El directorio australiano ya está publicado y es MIT.**
  [hl7au/au-fhir-pd](https://github.com/hl7au/au-fhir-pd) (HL7 Australia, **push el día de este
  pase**) da los perfiles FHIR de directorio de profesionales. Es el ancla oficial de la región
  para la capa de «¿quién es y qué puede hacer?».
- **Corea, con fecha en vigor.** La *AI Basic Act* entró en vigor en **enero de 2026** e impone
  obligaciones de gestión de riesgo a sistemas de alto impacto, **sanidad incluida**. Un sistema
  de dotación de personal que decide turnos de enfermería cae plausiblemente en ese perímetro:
  llevar la traza por decisión desde el diseño, no como añadido.
- **La última milla india: volumen permisivo sin durabilidad.** Más de **un millón** de
  trabajadoras ASHA y una oferta de escala hackathon (`Intelli-Asha` MIT 4★, `Saasthi` MIT 2★,
  `SanRaksha` Apache-2.0 4★, una decena a 0★). Lo desplegado de verdad es `medic/cht-core`
  (**AGPL-3.0**, 565★, 438 forks). Oportunidad real y riesgo real en la misma frase: hay hueco de
  plataforma, y la plataforma existente contagia si se incorpora.
#### c16 · Cadena de suministro y trazabilidad (2026-12-01)

**Es la única región donde la obligación de trazabilidad ya está RECOGIENDO DATOS de forma
rutinaria, y a la vez la vía de pago está cerrada.** La NHSA china inició el despliegue nacional
de códigos de trazabilidad de medicamentos en 2024, y la **recogida obligatoria de datos de
trazabilidad para los proveedores sanitarios designados rige desde el 2026-01-01**.

- **La NMPA publicó Opiniones de implementación sobre IA y regulación de medicamentos** en marzo o
  abril de 2026 (**las fuentes discrepan en el mes**), con objetivo de un sistema integrado de
  regulación de medicamentos e IA **para 2030**, y mencionan expresamente la supervisión
  inteligente **de toda la cadena, desde I+D hasta distribución**. Exigen además trazabilidad,
  controlabilidad y supervisión humana de los modelos.
- **La contradicción que define la región:** demanda regulatoria alta y **ningún producto de IA
  sanitaria reembolsado** por el sistema público chino, sin ley unificada de IA sanitaria. ⇒ el
  comprador no es el sistema público: es el **fabricante o el distribuidor** que debe cumplir.
- **India:** códigos QR en envases de API (principios activos). La cobertura de seguimiento de
  producto de especialidad que citan las fuentes (~60 %) es de **blog comercial y no se considera
  citable**.
- **Singapur:** directrices MOH/HSA de IA en salud de marzo de 2026, útiles como marco de buenas
  prácticas aunque **no cubren fabricación farmacéutica**.
- **Riesgo de concentración, igual que el que c13 midió en AMR:** la implementación de EPCIS más
  estrellada de la región, `JaewookByun/epcis` (Oliot, Apache-2.0, 51★, 57 forks), es de **un
  autor académico** y lleva **once meses sin push** (2026-01-15).

#### c17-M-APAC — el plano del registro civil: India manda digitalizar y el cuello de botella es el PORTAL, no la norma

- **India, y es el diseño más agresivo de la región:** la **Registration of Births and Deaths
  (Amendment) Act, 2023**, con fecha de efecto citada de forma concordante como **1 de octubre de
  2023**, obliga a los estados a registrar nacimientos y defunciones en el **portal CRS** central y
  a transmitirlos al *Registrar General of India*. Desde entonces, **el certificado digital generado
  en el CRS es la prueba única**; los registros anteriores conservan su certificado en papel. La base
  alimenta además el **National Population Register** y otros padrones.
- **El deber alcanza al sistema de salud:** las instituciones médicas deben entregar el
  **certificado de causa de muerte** al registrador, con copia al familiar más cercano. (Una guía
  señala además que el certificado de defunción del art. 17 **no muestra la causa**: son dos
  documentos distintos, no una contradicción.)
- **Y el fallo reportado NO es de cumplimiento sino de plataforma:** hay reportes de **congelamientos
  del CRS, retardos de OTP y certificados demorados**, con **Bihar, Nagaland y Uttar Pradesh** entre
  los más afectados, y un conteo de **23 estados y 6 territorios de la Unión** migrados al portal
  nuevo. ⇒ **Esto engancha con el patrón que automotive midió en VAHAN:** cuando el regulador publica
  **un portal** en vez de **un formato**, la conformidad cuelga de la disponibilidad del portal y
  **no hay esquema contra el que escribir código**. Resultado medido aquí: **cero implementaciones
  abiertas del CRS**. Lo que existe es *lado análisis* y de un solo autor:
  [hssling/india-crs-registration-timeliness](https://github.com/hssling/india-crs-registration-timeliness)
  (**MIT**, 0★, push 2026-11-10), que mide **completitud y oportunidad** del registro — es decir,
  mide el fallo, no lo arregla.
- **Resto de la región, declarado con precisión:**
  - **Filipinas:** [panukatan/talaan](https://github.com/panukatan/talaan) (**GPL-3.0**, 34.904 B
    `585e25ef8f59`) — interfaz a los datos de CRVS filipinos; existe literatura revisada sobre
    **codificación automatizada de mortalidad** en el país. Único caso APAC con artefacto *y*
    evidencia de codificación automática.
  - **Bangladesh:** [johirxofficial/birthdex](https://github.com/johirxofficial/birthdex) (**MIT**,
    push 2026-11-17) — verificación *self-hosted* contra **BDRIS**. Es un verificador de terceros,
    **no** el registro.
  - **Corea del Sur:** la **AI Basic Act entró en vigor en enero de 2026** e impone gestión de riesgo
    a sistemas de alto impacto, salud incluida. **No se ubicó** instrumento específico de registro
    de defunciones.
  - **Japón y China:** **BUSCADO Y VACÍO** en este pase para el deber de registro de defunción y
    formato de causa de muerte. **Se declara el hueco; no es cobertura.**
- **Oportunidad realista:** no vender «plataforma de registro» contra el CRS (el portal es del
  Estado y es obligatorio), sino **la capa de notificación y conciliación del lado del hospital**:
  generar el certificado de causa de muerte, empujarlo al CRS con reintentos idempotentes y
  **demostrar con evidencia fechada qué quedó sin transmitir cuando el portal no respondió**. El
  alcance es **por estado**, no por país, como ya obligó el plano de automotive en India.


#### c18-M-APAC — el plano de la ambulancia: la región produce PREDICCIÓN publicable, no operación, y una cohorte académica explica casi toda la señal
- **Corea es, por recuento, el cluster más activo del plano en el mundo — y hay que decir lo que
  es.** Cinco repos, cuatro MIT leídos por bytes, todos de 2025-2026:
  [ohnaeun111/Pre_hospital_mortality](https://github.com/ohnaeun111/Pre_hospital_mortality)
  (18★, MIT 1.067 B `00349037bb05`, mortalidad en urgencias de trauma **con sólo datos
  prehospitalarios**),
  [yunjngchoi/concept-drift-pre-hospital-mortality](https://github.com/yunjngchoi/concept-drift-pre-hospital-mortality)
  (13★, MIT, **deriva temporal de concepto** en ese mismo modelo),
  [dowon-1/CPR_Clustering](https://github.com/dowon-1/CPR_Clustering) (13★, MIT 1.064 B
  `23fc97542120`),
  [ohnaeun111/Patient-Adaptive-Information-Acquisition...](https://github.com/ohnaeun111/Patient-Adaptive-Information-Acquisition-for-Prehospital-Mortality-Prediction-Reinforcement-Learning)
  (12★, MIT 1.067 B `831dccd84052`, **RL para decidir qué dato pedir a continuación** — el único repo
  del plano que modela la adquisición de información como decisión) y
  [MinkyeongKim28/Prehospital_EMS_Slotfilling](https://github.com/MinkyeongKim28/Prehospital_EMS_Slotfilling)
  (12★, **sin fichero de licencia**, NLU sobre la llamada).
- **⚠️ SEÑAL DE TRACCIÓN QUE NO HAY QUE REVENDER:** las razones ★/forks son **18/17, 13/12, 13/12,
  12/12** — cuatro repos con forks ≈ estrellas. Por la regla que esta flota ya fijó en legal, eso es
  **una cohorte de curso o laboratorio, no adopción**. Se tabulan como **substrato metodológico
  citable**, y **no** como prueba de mercado. El valor real es que **el método de deriva de concepto
  está publicado con licencia permisiva**, que es exactamente lo que un modelo de triage necesita
  para ser auditable.
- **Nueva Zelanda aporta la única pieza de ingeniería de sistemas con licencia permisiva:**
  [uoa-ems-research/JEMSS.jl](https://github.com/uoa-ems-research/JEMSS.jl) (18★, Apache-2.0
  11.357 B `c71d239df917`, Universidad de Auckland) simula despacho y ubicación de ambulancias. **Es
  simulación, no operación** — tercera capa sin guardián donde se refugia la oferta abierta.
- **India: el deber existe, el artefacto nació hace cuatro días y no tiene licencia.** Las dos
  piezas del servicio 108 son de finales de noviembre de 2026 y **ambas sin fichero de licencia**:
  [YuvrajDaga/sirenvaani](https://github.com/YuvrajDaga/sirenvaani) (*voice-first ambulance handover
  co-pilot for India's 108 crews*, push 2026-11-29) y
  [Pratik00531/108-saathi](https://github.com/Pratik00531/108-saathi) (consola de despacho asistida,
  **autodeclarada «safety-bounded prototype»** con datos simulados, push 2026-11-30). Son señal de
  intención, **no base de entrega**: sin licencia no hay derecho de uso.
- **Japón y China: sólo lectura, y en Japón es literalmente un mapa.**
  [yamazakikeisuke/Emergency_transport_time_dashboard](https://github.com/yamazakikeisuke/Emergency_transport_time_dashboard)
  y [yamazakikeisuke/ET_time](https://github.com/yamazakikeisuke/ET_time) (0★, sin licencia) mapean
  **el tiempo de traslado por cuerpo de bomberos** a partir de la estadística publicada; en China
  [geoff-hinton/OpenAED](https://github.com/geoff-hinton/OpenAED) (0★, sin licencia) gestiona
  **ubicación de DEA**, y [chris64233/cc-ambulance-dispatch](https://github.com/chris64233/cc-ambulance-dispatch)
  (0★) es un esqueleto de servicio. Ninguno escribe en un registro oficial.
- **Oportunidad realista:** en Corea y Nueva Zelanda, vender **el modelo de triage auditable**
  —entrenado sobre el substrato MIT ya publicado— **con el monitor de deriva de concepto incluido como
  entregable de primera clase**, porque ya existe la referencia metodológica abierta para medirla. En
  India, el encargo no es el copiloto: es **la licencia y la gobernanza** que esos prototipos no tienen.
- **Declarado vacío:** **cero** oferta abierta del lado ESCRITURA para Japón, China, Singapur y
  Australia en este pase. Hueco, no cobertura.
#### 🆕 c19-M-APAC — el plano del órgano: un portal nacional unificado sobre reglas NO unificadas, y la caída que prueba el argumento de continuidad
- **India, y tiene fecha exacta: 2026-08-03.** NOTTO lanzó **e-Pratyaropan**, portal y app nacionales
  **en tiempo real**, presentados en el 16º Día de la Donación de Órganos: **lista de espera
  unificada** y **promesas de donación vinculadas a Aadhaar** (identidad digital verificada), para
  sustituir el registro fragmentado por hospital y por estado. **El límite está declarado y es LA
  oportunidad: la asignación sigue siendo ESTATAL y NOTTO no tiene potestad para imponer criterios
  uniformes a todos los estados.** ⇒ Un portal unificado montado sobre reglas heterogéneas. El
  encargo no es el portal: es **el motor de reglas de asignación por estado** —con su batería de
  conformidad y su trazabilidad de qué regla se aplicó a cada oferta— porque es la pieza que la
  unificación necesita y que la norma **no puede** imponer.
- **Corea: el argumento de continuidad de negocio mejor documentado del plano, y no es hipotético.**
  Un incendio en el centro de datos gubernamental de **Daejeon** dejó **KONOS fuera de servicio**, y
  la prensa recogió que durante la caída **algunos pacientes adelantaron posición en la lista**.
  Expertos piden reclasificar el sistema de **nivel 3 («no esencial para la seguridad pública») a
  nivel 1**. ⇒ Para una propuesta: **el modo degradado auditable** —cómo se asigna cuando el sistema
  nacional no está, y cómo se reconcilia la cola después sin perder la prioridad clínica. Nadie vende
  eso y acaba de demostrarse que hace falta. (**Duración «20 días» y fecha: NO verificadas.**)
- **Las reglas coreanas están publicadas y son modelables:** KONOS pondera **tiempo de espera,
  compatibilidad inmunológica, donación viva previa, proximidad regional al hospital donante y
  estatus pediátrico** para riñón, y **urgencia médica** para hígado, pulmón y corazón; además **da
  prioridad a candidatos vinculados a una HOPO** (organización de procura hospitalaria) o al hospital
  de recuperación. ⇒ Hay especificación suficiente para un simulador regional (P54) **sin** tocar el
  sistema nacional.
- **Y el marco de IA de la región ya exige lo que este plano produce.** La **AI Basic Act** de Corea
  está **en vigor desde enero de 2026** e impone obligaciones de gestión de riesgo a sistemas de alto
  impacto, **salud incluida**; la actualización 2026 de la guía de IA en salud de **Singapur** va
  **menos de aprobar producto y más de asignar responsabilidad**. ⇒ En APAC el entregable que se
  compra es **el expediente de responsabilidad** (P56), no el clasificador.
- **⛔ HUECO DE OFERTA TOTAL Y SE DICE ASÍ: CERO artefactos abiertos del plano del órgano ubicados en
  TODA la región.** Ni de NOTTO (India), ni de KONOS (Corea), ni de **JOTNW (Japón)** —cuyo marco
  sigue siendo la **Ley de Trasplante de Órganos de 1997** y del que **no se ubicó ningún cambio de
  reglas de 2026**—, ni de China, Singapur o Australia. Es el **único plano de esta KB donde una
  región entera no aporta ni un repo**, y conviene leerlo con la cautela que la flota ya estableció:
  **las búsquedas fueron en inglés**, así que esto es **límite del canal además de escasez real**
  (harían falta fuentes en japonés, coreano y chino). **Hueco declarado, no cobertura.**

#### c20 (2026-12-04) — el plano de la sangre: la ÚNICA región con fecha dura sobre la ETIQUETA, y hay DOS simbologías en la misma nevera

**★ Australia — el plazo más concreto de todo el plano.** La DataMatrix 2D de ISBT 128 se introdujo
**según plan el 30 de noviembre de 2025**; la retirada del código **Codabar** de transición, prevista
para esa misma fecha, **se retrasó al 31 de marzo de 2029** para dar tiempo a **NSW Health Pathology**
a actualizar sus sistemas de laboratorio. Ese mismo día **la etiqueta se reduce a 100 mm × 100 mm**.
Las instalaciones son **responsables de actualizar su LIS, su infraestructura y sus lectores**. Se
puede usar el **ISBT 128 lineal sin** la DataMatrix 2D.

**★★ Y el detalle de arquitectura que ningún informe de mercado da:** la especificación nacional aplica
**ISBT 128 DataMatrix a los productos frescos** (concentrado de eritrocitos, plaquetas, plasma fresco
congelado clínico, crioprecipitado, plasma criodepletado y colirio de suero), mientras los
**derivados plasmáticos, recombinantes y diagnósticos usan GS1 DataMatrix**. ⇒ **DOS ESTÁNDARES DE
CÓDIGO DE BARRAS EN LA MISMA NEVERA, SEPARADOS POR CLASE DE PRODUCTO: el modelo de datos NO se puede
cimentar sobre una sola simbología.**

**India — el nivel de entrada lo da el Estado, gratis.** El NIC provee un **BBMIS gratuito** a los
bancos de sangre públicos, integrado con **eRaktKosh**. Una revisión del Ministerio de Salud de la
Unión insiste en **onboarding del 100 % y actualización en tiempo real** en eRaktKosh/BBMS, con
**objetivo a nivel de distrito en diciembre de 2026 — a semanas de este pase**. India tiene programa
nacional de hemovigilancia (**Haemo-Vigil**, desarrollado internamente por el NIB) y, de forma
notable, **el único relato público de cruzar el paywall**: un artículo revisado por pares (PMC) que
documenta paso a paso la implantación de ISBT 128 en un centro de sangre indio integrándolo con la
regulación local.

⚠️ **NO CITAR COMO LEY:** la afirmación de que **CDSCO obliga legalmente** a subir disponibilidad en
tiempo real a eRaktKosh proviene de **una página comercial de proveedor** y **no se pudo confirmar**
contra CDSCO ni Gazette. Lo confirmado es el **empuje de política y el objetivo**, no un deber
sancionable.

**Japón — sangre artificial, y conviene decirlo con precisión.** La Universidad Médica de Nara
desarrolla un sustituto a partir de **hemoglobina recuperada de bolsas de sangre caducadas**, con
objetivo de **aprobación regulatoria hacia 2030**. «Universal» es un **objetivo de diseño validado en
ensayos tempranos, NO una conclusión regulatoria**. ⚠️ La afirmación de que el Ministerio lo somete a
**«revisión regulatoria acelerada»** **no se pudo confirmar en fuente primaria: no usarla.**

**Corea del Sur:** la **AI Framework Act** entró en vigor en **enero de 2026** —primer estatuto
integral de IA de la región— y alcanza la IA sanitaria de alto impacto.

**Suministro APAC:** es la región de origen de casi todo el enjambre de captación/pronóstico medido
(India sobre todo), **y de las nueve piezas sin licencia, la mayoría salen de aquí**. ⇒ ideas sí,
redistribución no.

⚠️ **HUECOS APAC DECLARADOS:** no se localizó instrumento específico de sangre para **Hong Kong,
China, Indonesia ni Singapur**. Es un hueco de cobertura en inglés, **no una ausencia probada de
norma** — el mismo límite que registraron los pases 18, 19 y 20 de la flota.

**Oportunidad APAC:** Australia es un encargo de **MIGRACIÓN CON FECHA** (LIS + lectores + modelo de
datos de doble simbología, con el 31-mar-2029 como ancla y el cliente obligado a pagarlo). India es un
encargo de **CALIDAD DEL DATO Y COBERTURA** encima de un sistema estatal gratuito, no de reemplazo.


#### Cribado neonatal (c21, 2026-12-04) — los programas son maduros y la restricción es DÓNDE PUEDE VIVIR EL DATO

- **Japón: el programa más veterano del plano.** Cribado neonatal de masas **desde 1977**, con una tasa
  de aceptación reportada **del 100%**. ⇒ **no hay nada que vender en «implantar el cribado»: lo que se
  vende es modernizar lo que lleva 49 años funcionando.**
- **China: el régimen más vinculante de la región, y es el que DISEÑA LA ARQUITECTURA.** Reglas sobre IA
  generativa y gobernanza del dato sanitario, **con límites estrictos a la transferencia transfronteriza
  de datos genéticos, clínicos y biométricos.** ⇒ **para cribado genómico neonatal esto no es un
  detalle de cumplimiento: obliga a inferencia y almacenamiento EN PAÍS, y descarta de entrada
  cualquier diseño que mande la muestra o el genoma fuera.** Es también, según informes comerciales, el
  mercado dominante de cribado neonatal de la región (**fuente de proveedor: evidencia débil**).
- **India:** guía de IA sanitaria del **ICMR**, y ⚠️ **las fuentes DISCREPAN** sobre su severidad (un
  marco pro-innovación basado en riesgo vs una renuncia explícita a regular mientras madura el
  ecosistema). **No citar un grado de exigencia concreto.**
- **Sandboxes regulatorios** abriéndose a dispositivos con IA en **Japón, India, Singapur y Corea**:
  es la vía de entrada de un clasificador de cribado en la región.
- **Nueva Zelanda:** **Newborn Genomics Programme** (NCT06081075, Liggins Institute) — el análogo
  regional del Generation Study, a escala de estudio.
- **Sri Lanka:** cobertura reportada de **~80%** de los recién nacidos a través del programa nacional
  de salud materno-infantil (cita de la OMS vía prensa secundaria).
- **Suministro: APAC tiene la cabeza de tracción del plano y NO ES REDISTRIBUIBLE.**
  `whitewolfkhan/Mago-AI` (acompañante materno-neonatal bilingüe para Bangladesh) es el **repo más
  estrellado de todo el plano con 5★** y **no tiene ningún fichero de licencia**.

**HUECOS DECLARADOS DE MI COBERTURA EN APAC:** **no se encontró ninguna fuente que describa uso de IA
dentro de programas de cribado neonatal en China o India** — buscado explícitamente. No se localizaron
los paneles de condiciones de Japón, Corea ni Singapur, ni normativa de plazos equivalente a la
colombiana.


#### Final de vida y larga duración (c22, 2026-12-05) — ★ LA MAYOR OFERTA DEL PLANO ESTÁ AQUÍ, ERA INVISIBLE EN INGLÉS, Y CASI TODA SIN LICENCIA

**Regulación y política medidas, y es la región donde el pagador ya existe.** **China**: el seguro
de larga duración **cubre a más de 300 millones de personas**, se gestiona con plataformas de
macrodatos, y las autoridades **están explorando incluir servicios de cuidado inteligente y
dispositivos de asistencia** en la cobertura. **Japón**: en **2026 amplió las subvenciones a robots
de cuidado, con programas que cubren hasta el 75% del coste de compra**, mientras **no se han
establecido normas específicas bajo su ley de seguro de larga duración para robots autónomos** de
limpieza y transporte — hueco de seguridad y responsabilidad abierto. **Corea**: reforma de
**cuidado integrado de 2026**, que convierte las residencias en centros comunitarios conectando
sanidad, larga duración y apoyo local; existe un **programa de IA-IoT para personas mayores**.
**Taiwán**: **Long-Term Care 3.0**, que refuerza la unión entre sanidad y larga duración incluyendo
cuidado inteligente. Una revisión comparada describe tres vías distintas: **tecnología
suplementaria en Japón, integración dirigida por el Estado en Corea, y co-evolución exploratoria en
China**. Y a nivel global, **la OMS ha publicado un borrador de consulta de normas de larga
duración, descrito como el primer plano operativo específico para este sector.**

**Oferta medida, y es el hallazgo de método del pase.** **La cabeza del plano NO está en inglés.**
`palliative` tiene cabeza en **12★**; `"elderly care"` la tiene en **205★**:
[Tang1705/Intelligent-Elderly-Care](https://github.com/Tang1705/Intelligent-Elderly-Care)
(**SIN LICENCIA**, visión por computador para caídas, emociones e intrusiones en residencia), con
[marspal-ai/smart-elderly-care](https://github.com/marspal-ai/smart-elderly-care) (24★,
**sin licencia**),
[zongjixiaoai66/CommunityElderlyCareServiceSystem](https://github.com/zongjixiaoai66/CommunityElderlyCareServiceSystem)
(21★, **MIT, 1.073 B**),
[Mareep-YANG/ws63-elderly-care-system](https://github.com/Mareep-YANG/ws63-elderly-care-system) (8★,
**Apache-2.0, 11.357 B**) y decenas de gestores de 养老院 en Spring Boot. **Es la población más
grande del plano en el mundo y la peor licenciada.**

**Y el reparto por término desmiente la lectura fácil:** `安宁疗护` **10**, `临终关怀` **11**,
`緩和ケア` **4**, `호스피스` **2**. ⇒ **En APAC hay larga duración, no final de vida.** Activos
permisivos y vivos de la región: [YuriCrystal/caretaiwan](https://github.com/YuriCrystal/caretaiwan)
(**MIT, 1.080 B**, 10★, PWA + bot de LINE **para cuidadoras migrantes en Taiwán**),
[bylmdada/changfu-attendance-system](https://github.com/bylmdada/changfu-attendance-system)
(**MIT, 1.065 B**, 2026-11-25), [45678XYZ/e-Hakka-Care](https://github.com/45678XYZ/e-Hakka-Care)
(5★, **sin licencia**, compañero en mandarín y **hakka** con sistema de memoria), y en Corea
`dlthdl321-rgb/long-term-care-resource-allocation-simulation` (**sin licencia**, brecha de oferta de
76 condados sobre datos públicos). **India aporta el único sistema de programa de paliativos abierto
del mundo**: [Coronasafe/arike](https://github.com/Coronasafe/arike) (**MIT, 1.075 B**, 456 ficheros,
Kerala) ⚠️ **parado desde 2023**.

**Oportunidad.** **El diferenciador en APAC no es la funcionalidad —está construida veinte veces—
sino la ADOPTABILIDAD LEGAL.** La receta es tomar la forma de producto que la región ya validó
(gestión de residencia y de cuidado domiciliario) y entregarla con licencia limpia, medida por bytes,
más la capa agéntica que esa población no tiene. Puerta de entrada: **el seguro de larga duración**,
no el hospital. Y en Japón, el **hueco normativo de los robots autónomos** es trabajo de seguridad y
responsabilidad que alguien tendrá que hacer.

**HUECOS DECLARADOS DE APAC:** **Australia y Nueva Zelanda se tratan abajo con su propia obligación**
(tienen la mejor del plano después de EEUU). **No medidos: Indonesia, Filipinas, Tailandia, Vietnam,
Malasia, Singapur y Hong Kong.** No se leyó **ningún texto primario**: ni la ley japonesa de seguro
de larga duración, ni la reforma coreana de 2026, ni Long-Term Care 3.0, ni el borrador de la OMS.
**El japonés y el coreano del paliativo están medidos y son casi cero; el chino de la larga duración
NO se agotó** — `养老` devuelve ruido político masivo y hay que censarlo con términos compuestos.

#### Australia y Nueva Zelanda (c22, 2026-12-05) — EL SEGUNDO CONTROL LIMPIO DEL TREND 42, Y CONFIRMA

**Regulación medida.** La **Aged Care Act 2024** sustituye a la de 1997 ⚠️ **(las fuentes discrepan
sobre la entrada en vigor: 1-jul-2025 frente a 1-nov-2025 — VERIFICAR en legislation.gov.au antes de
cotizar)**. Las **Aged Care Rules 2025** obligan al proveedor registrado a **entregar un informe de
indicadores de calidad al System Governor cada periodo de reporte** (periodo definido en la
s.166-115). **AIHW GEN publica el resultado trimestralmente**: en **abr-jun 2026** la fecha de envío
fue el **21-jul-2026** y el dato disponible cubrió el **99,8% de las 2.569 residencias**
subvencionadas. En **ene-mar 2026**: **70%** cumplió el objetivo de minutos totales de cuidado,
**81%** el de minutos de enfermera registrada y **94%** declaró cobertura de enfermera 24/7.

**Oferta medida: la misma forma que EEUU.** Capa de presentación **vacía**. Capa de análisis
**poblada, diminuta, universitaria y sin licencia**:
`setsuna-214/Aged_Care_Australia_Prediction_Model`, `Alexandro2999/dvn-at3-aged-care-gap` (cuadro de
brecha de calidad y acceso), `Kewdayz` (predictor de centros), `setsuna-214/Matilda_Viz_Competition`.
El repo con más estrellas de `"aged care"` es [print-hi/rit](https://github.com/print-hi/rit) (9★,
**SIN LICENCIA**) y es **actuarial, no clínico**.

**Por qué importa.** Australia mantiene constantes obligación, ingestor **y dato público**, y publica
notas técnicas. **La capa de presentación sigue vacía igualmente.** Dos jurisdicciones independientes
(EEUU y Australia), misma forma, misma causa: **el obligado no escribe software.** ⇒ **Oportunidad:
P68, porque todo el análisis existente es académico y sin licencia, y el proveedor necesita el ANTES
del envío, no el envío.** **NUEVA ZELANDA: NO MEDIDA** (usa interRAI de forma generalizada según
fuentes secundarias, **no verificado**).

#### Sepsis (c23, 2026-12-05) — ★★★ LA ÚNICA IMPLEMENTACIÓN REAL DEL MUNDO ESTÁ AQUÍ, ES MIT, Y LA ESCRIBIÓ UNA PERSONA EN UN HOSPITAL DE DISTRITO

**Esta región se lleva el hallazgo del pase, y es una inversión completa del mapa de incentivos.**
Estados Unidos tiene la obligación, el dinero y la validación con umbral; **y el único sistema abierto
del mundo que de verdad mide un *bundle* de sepsis sobre datos clínicos reales está en Tailandia, en
un hospital de distrito, bajo MIT, con 1 estrella**:
[`nopneo/sepsis-bundle-hosxp`](https://github.com/nopneo/sepsis-bundle-hosxp) (1.172 B → **1.020 B /
fe2a9817987f**, empujado **2026-11-24**). Hace lo que la medida estadounidense necesita y nadie ha
escrito en inglés: **recupera la hora de administración real parseando la nota de enfermería en texto
libre**, corrige la hora cero contra las constantes vitales vía SOS Score, extrae lactato,
hemocultivo, antibiótico y fluidos de donde realmente están en el esquema, **avisa por LINE vía MOPH
Notify**, y **documenta sus propios límites contra datos reales de oct-2026** (incluido que `ipd_mar`
es tabla de órdenes y no registro de administración). Detalle completo en `intel/trends.md`, Trend 48.

**Y existe porque existe el punto de integración, no porque exista una norma:** **`HOSxP` devuelve 121
repos** de utillaje abierto alrededor del EMR dominante de los hospitales públicos tailandeses, con
piezas vivas como [`ratchanonnoknoy/hosxp-schema-explorer`](https://github.com/ratchanonnoknoy/hosxp-schema-explorer)
(**2026-12-04**, sin licencia) y [`suradet-ps/med-recon`](https://github.com/suradet-ps/med-recon)
(**MIT canónica**, 2026-11-28).

**El resto de la región, medido y pequeño:** `脓毒症` **13** y `敗血症` **6** —con colisión brutal: el
primer resultado de ambas es un repo irrelevante de 26.938★ y 45★ respectivamente— y **los reales son
de 0-3 estrellas y NINGUNO tiene licencia** (`2143616/sepsis_yolo`, detección morfológica con YOLOv8;
`junf15june84-afk/phoenix-sepsis-score`, «フェニックス敗血症スコア2024»;
`mantour/pssc-qps4-demo`, cribado pediátrico en chino tradicional). **Corea: `세프시스 패혈증` 0.**
La región aporta además el **ensayo controlado** [`BenchCouncil/AI.vs.Clinician`](https://github.com/BenchCouncil/AI.vs.Clinician)
(**Apache-2.0 byte-idéntica al canónico, 11.357 B / c71d239df917**) y el banco **SOFA-2 vs SOFA-1**
[`wzwxh2023/SaAki_Sofa_benchmark`](https://github.com/wzwxh2023/SaAki_Sofa_benchmark) (MIT, 2026-07-02).
Y el agente más estrellado del plano, [`FreedomIntelligence/SepsisAgent`](https://github.com/FreedomIntelligence/SepsisAgent)
(36★), **es de la región y NO TIENE LICENCIA.**

**EL ENCARGO:**
1. ★★★ **LA ACCIÓN DE MAYOR RETORNO POR CORREO ENVIADO DE TODO EL PASE: hablar con el autor de
   `nopneo/sepsis-bundle-hosxp`.** Ya es MIT, así que **no hay que pedir licencia: hay que pedir
   COLABORACIÓN.** Es el único diseño validado contra datos reales del problema que la medida
   estadounidense no sabe automatizar, y su autor ya documentó los modos de fallo. **Portarlo a nota
   clínica en inglés es un producto con cero competencia abierta.**
2. ⚠️ **Y decirlo honestamente en la propuesta: es la obra de UNA PERSONA en UN hospital.** Excelente
   activo técnico, riesgo de continuidad evidente. No se vende como «ecosistema».
3. **Tailandia como puerta de entrada regional de pleno derecho:** 121 repos alrededor de HOSxP
   significan integradores locales y esquema conocido. Es el mercado donde un módulo de *bundle* se
   despliega sin pelear con un oligopolio de EMR.
4. **Australia es el control del pase y NO SE PUDO MEDIR BIEN** (ver huecos): su **Sepsis Clinical Care
   Standard sigue siendo el de 2022** según las fuentes localizadas, con indicadores de implementación
   y un **National Sepsis Program**, y **existe una página de la standard en un portal de
   DESARROLLADOR de salud digital** — lo que haría de Australia el primer caso del plano con artefacto
   digital publicado. **No se pudo abrir.** 🔴 **Es la comprobación más valiosa que dejo abierta en
   esta región: si ese portal publica perfiles FHIR o conjuntos de valores del estándar de sepsis,
   Australia pasa a ser el caso donde (a) se cumple SIN obligación de pago, y el Trend 46 gana su
   control limpio.**

**HUECOS DECLARADOS DE APAC EN ESTE PLANO:** **`developer.digitalhealth.gov.au` NO RESUELVE desde esta
red** (ENOTFOUND, un solo intento, no reintentado) ⇒ **el estado machine-readable del estándar
australiano es DESCONOCIDO, no ausente.** **JAPÓN, CHINA, INDIA, SINGAPUR, COREA Y NUEVA ZELANDA: sin
medición regulatoria específica de sepsis** — lo localizado es marco general de IA (CDSCO 21-jul-2026
para software sanitario en India; PMDA en Japón; 12 servicios diagnósticos en el catálogo del seguro
chino en abr-2026; Ley Marco de IA coreana vigente ene-2026; AIHGle 2.0 de MOH/HSA en Singapur en
mar-2026), **nada de ello específico de sepsis**. **Consultas en tailandés: NO EJECUTADAS** — y dado
que el activo central del plano es tailandés, **ese es el hueco de idioma más probable de toda la
flota en este plano.**



#### Infección asociada a la asistencia, JANIS y 院感 (c24, 2026-12-06) — ★★★ LA REGIÓN NO TIENE DINERO EN LA OBLIGACIÓN Y TIENE **LOS DOS ÚNICOS GENERADORES PERMISIVOS DE FORMATO REGULATORIO DEL MUNDO**

**Este es el hallazgo que invierte el argumento del dinero, y se midió en dos países distintos.**

**Japón — la obligación es VOLUNTARIA y aun así produjo el artefacto.** **JANIS** (*Japan
Nosocomial Infections Surveillance*) lo opera el **MHLW** desde **2000**; la participación es
**voluntaria** y el sitio del programa declara **más de 2.000 hospitales** miembros. Divisiones:
laboratorio clínico (CL), infección por bacterias resistentes (ARBI) y UCI, más SSI y NICU. El
informe de retorno (*Feedback Report*) **se entrega sólo a los hospitales miembros que han enviado
datos** — es decir, **el incentivo es el dato devuelto, no el pago**. Existe extensión regional:
**ASIARS-Net**, sistema web de vigilancia de RAM **basado en JANIS**. El **Nippon AMR One Health
Report (NAOR) 2025**, publicado el **2026-07-10**, toma de JANIS sus datos del ámbito humano.

⇒ **`genkidesu7/agentic-star-hospital-infection-control-outbreak-investigation-report-agent`** —
**MIT** leída por bytes (1.071 B → 1.020 B / `fe2a9817987f`), **0★**, push **2026-09-24**. Genera
**informes de investigación de brote en FORMATO MHLW** a partir de datos de brote estructurados y
sin PII: calcula el resumen epidemiológico (tasa de ataque, cronología, análisis de exposición),
**clasifica el patógeno bajo la taxonomía 感染症法/JANIS**, recupera medidas de control específicas
de una base de conocimiento **alineada con NIID/JANIS**, y redacta con LLM el informe estructurado,
**purgando identificadores en un nodo explícito OBLIGATORIO** antes de un paso de salida con
compuerta que añade descargo. ⚠️⛔ **PERO NO SE EJECUTA SOLO — ver el Trend 54: exige la plataforma
comercial AGENTIC STAR de SoftBank y levanta `PlatformRequired` sin ella. Se adopta como DISEÑO,
no como software.**

**China — y aquí está el activo más completo del plano, invisible en inglés.** La consulta
`院感 监测` devuelve **8** repos y **seis están en el plano**; `infection control` devuelve 437 y
**ninguno de estos seis aparece**. El mejor:

- **`nexorin9/ssi-surveillance-review`** (手术部位感染监测判定系统) — **MIT** leída por bytes
  (1.093 B → 1.020 B / `fe2a9817987f`), **0★**, push **2026-11-17**. Herramienta de **juicio y
  de 填报 (CUMPLIMENTACIÓN Y ENVÍO)** para el 感控科 (servicio de control de infecciones), con el
  criterio implementado desde **tres instrumentos nacionales nombrados**: 《医院感染诊断标准（试行）》
  **卫医发〔2001〕9号**, 《医院感染监测标准》 **WS/T 312—2023 附录B** y 《医疗机构感染监测基本数据集》
  **WS 670—2021**. Residente en un PC del hospital, barre a diario altas quirúrgicas nuevas y
  ventanas de seguimiento vencidas. Por intervención devuelve **infección sí/no, clase, índice de
  riesgo, puntuación de juicio, INCERTIDUMBRE y los registros en que se apoya**, y **ordena lo más
  dudoso primero** para concentrar la revisión humana en las decenas de casos con más riesgo de
  error. **La evidencia que falta es una COLUMNA PROPIA y NO cuenta como «no infectado»**: las
  ventanas vencidas sin evidencia van a una cola de «no seguidos» y no entran como negativos en el
  denominador. **La escritura está con compuerta**: el resultado queda en borrador confirmado y
  sólo 「确认上报」 lo escribe en el registro de vigilancia, sin duplicar. **El error se corrige sin
  borrar**: genera registro de corrección, marca el original como corregido y realimenta el caso.
  **Si el modelo no está disponible, degrada a la línea base de reglas y LO DECLARA**, dejando el
  caso pendiente en vez de pasarlo en silencio. **Cada juicio cita la cláusula del estándar, el
  lugar del código y el test correspondiente**, con tabla de correspondencia para re-verificar
  cláusula a cláusula cuando la norma cambie. Informes: tasa por estrato de índice de riesgo, por
  clase de incisión, **tasa específica por cirujano**, **tasa de subnotificación** y lista de no
  seguidos. Stack: Python 3.11+, PySide6, integración HIS/EMR/LIS/PACS, credenciales sólo por
  variable de entorno, endpoint de modelo compatible con OpenAI.
- **`cailanga/dcims`** — **Apache-2.0** leída por bytes (11.357 B → 10.178 B / `0649bc87ac07`),
  1★, rama `master`, push 2024-03-22. Sistema completo de monitorización de información de
  infección hospitalaria (SpringBoot + Vue + ElementUI, Redis, Solr) con manual de operación. **Es
  un proyecto de fin de carrera y lleva dos años sin tocarse** — se cita como prueba de que la
  arquitectura de módulo 院感 está escrita en abierto, no como base viva.
- **⛔ Y el mismo autor dejó CUATRO sin licencia** (14 variantes cada uno en `main` verificado):
  `nexorin9/nosocomial-infection-warning` (aviso en tiempo real desde LIS de cultivos y
  antimicrobianos, motor de reglas configurable con niveles R1–R4),
  `nexorin9/infection-spc-monitor` (SPC para UTI/CLABSI/VAP por servicio),
  `nexorin9/hand-sanitizer-spc-monitor` (adherencia de higiene de manos por **consumo de solución
  hidroalcohólica** con reglas Western Electric, correlacionado con el cuadrante de turnos) y
  `nexorin9/infection-contact-chain-visualizer` (cadena de contacto intrahospitalaria **al estilo
  de un plano de metro** desde los traslados del HIS). ⇒ **Un solo autor escribió cinco
  herramientas del plano y licenció EXACTAMENTE LA QUE TOCA AL REGULADOR.**

**Resto de la región, medido y vacío:** `JANIS infection` **2** (el agente MIT y una comparación
GLASS–JANIS de 2020 sin licencia); `의료관련감염 감시` (coreano) **0**;
`การติดเชื้อในโรงพยาบาล` (tailandés) **0**; `院内感染 サーベイランス` (japonés) **0**.
⚠️ **Los ceros de japonés y tailandés son reales pero ENGAÑOSOS: el activo japonés del plano
existe y está nombrado EN INGLÉS.** No se puede concluir ausencia de un idioma sin consultar
también el inglés con el término regulatorio local.

**Línea de venta de la región:** APAC es el único sitio donde ya hay **referencia de formato
regulatorio en abierto** — y en dos jurisdicciones. **Se vende la adaptación de una arquitectura
ya probada contra una norma nacional**, con el aviso de que el activo japonés es cautivo de
plataforma y el chino está en chino, sin estrellas y con un solo autor.
#### Registro de tumores, 肿瘤登记 y がん登録 (c25, 2026-12-06) — ★★★ LA REGIÓN TIENE EL MAYOR SISTEMA DE REGISTRO DEL MUNDO Y EL ÚNICO ARTEFACTO PERMISIVO DEL PLANO, Y EL IDIOMA QUE NO DEVUELVE NADA ES EL JAPONÉS

**La medida que ordena la región:** China opera, según fuente secundaria, **2.806 registros
poblacionales de cáncer que cubren más del 98% de la población** a 2025. **Es, con diferencia, el
mayor despliegue de registro del plano en el mundo.**

**Y el único artefacto permisivo del plano también es chino y es de UN AUTOR:**
[`nexorin9/tumor-registry-sync`](https://github.com/nexorin9/tumor-registry-sync) (**MIT canónico
palabra por palabra**, 1.094 B → 1.020 B / 162 palabras / `fe2a9817987f`, 2026-11-17): diff campo a
campo contra el FHIR autoritativo del hospital por índice maestro de registro y **escritura
idempotente sólo del delta tras confirmación humana**, con interfaz de **macro de Excel/WPS**.
★★★ **ES EL MISMO AUTOR QUE c24 DEJÓ COMO ACCIÓN ABIERTA Nº1 EN EL PLANO DE LA IAAS (Trend 68).**
Junto a él, la plataforma provincial completa
[`yeeeeeehhh/jiangxi-tumor-platform-new`](https://github.com/yeeeeeehhh/jiangxi-tumor-platform-new)
(江西肿瘤登记平台: vigilancia, alerta, QC, informe anual, compartición) — **sin licencia**, pusheada
**2026-11-30**.

⛔ **JAPÓN: EL HUECO MÁS LLAMATIVO DE LA REGIÓN, Y ESTÁ MEDIDO EN SU PROPIO IDIOMA.** Japón tiene
registro nacional **obligatorio** desde la **Ley de Promoción del Registro de Cáncer
(がん登録推進法)**, y su base de datos de registro figura entre las **nueve bases públicas** del país
(junto a NDB y KDB); una revisión de **diciembre de 2025** de la ley marco de prestación sanitaria
refuerza la infraestructura de datos médicos. **Y `がん登録` devuelve 38 repositorios de los que
NINGUNO es del plano**: todos son 登録 en su sentido genérico de «alta/registro» (reseñas de
mandarinas, sitios de chat, un bot de Discord). ⇒ ***!!! **c24 concluyó «el código permisivo lo
escriben Japón y China»; EN ESTE PLANO SÓLO LO ESCRIBE CHINA. La conclusión de c24 era del PLANO, no
de la REGIÓN** !!!***

⚠️⚠️ **LA RESTRICCIÓN QUE DECIDE LA ARQUITECTURA EN APAC NO ES DE LICENCIA, ES DE REGULADOR: la
**PMDA** japonesa **prefiere algoritmos BLOQUEADOS frente a los de aprendizaje continuo**, y pide
datos clínicos locales con **vigilancia post-comercialización de todos los casos** cuando el dato
local es escaso. ⇒ Un agente que reaprende en producción NO se vende en Japón; uno con modelo
congelado y versionado, sí.** China añade **localización de datos**, responsabilidad algorítmica y
**registro de sistemas de alto riesgo**, y la **NMPA** trata el software diagnóstico con IA como
**Clase III** con dato clínico en país — **una autorización extranjera no viaja**. India: la **DPDP
Act** en vigor desde 2025 por fases, y **CDSCO** finalizó su guía de software como dispositivo
(**CDSCO/MD/GD/MDSW/01/2026**) que formaliza un **protocolo de cambio de algoritmo** para IA/ML.

**Línea de venta de la región, en una frase:** China tiene la escala y el artefacto; Japón tiene la
obligación y cero código. ⇒ **Se porta el DISEÑO de `tumor-registry-sync` (`P81`), que es
redistribuible y además satisface la preferencia de la PMDA por lo bloqueado porque quien decide es
una persona sobre un diff, no un modelo que reaprende.** ⚠️ **HUECOS DECLARADOS: India — `NCRP`
(National Cancer Registry Programme) buscado y NO localizado como fuente; no cito cifra. Corea
(KCCR), Taiwán, Hong Kong y ASEAN sin capa open source medida. Y `CaRDO` (Australia) queda fuera por
NonCommercial.** Una síntesis publicada en ASCO señala que **persisten huecos de interoperabilidad
entre registros de cáncer de APAC.**

#### Enfermedad rara, 指定難病 y 희귀질환 (c26, 2026-12-07) — ★★★ EL ÚNICO DEBER DURO DEL PLANO EN EL MUNDO ES JAPONÉS, CORRE SOBRE UNA RED CERRADA DE GOBIERNO, Y EL CENSO EN JAPONÉS DA **CERO** POR SEGUNDO PLANO CONSECUTIVO

- 🥇 **Japón — el instrumento más fuerte del plano, medido EN JAPONÉS y en fuente institucional:** el
  **指定難病患者データベース** del **MHLW**, en el que el **指定医** crea y registra en línea el
  **臨床調査個人票** y el **医療意見書**, con **consentimiento explicado del paciente**. Manual de
  administraciones **v2.50 (septiembre de 2026)**; de centros sanitarios **v2.40 (agosto de 2025)**.
- 🔴🔴 **Y EL DATO QUE REENCUADRA LA REGIÓN: EL CANAL EXIGE `LGWAN`**, la red administrativa cerrada de
  las entidades locales japonesas. ⇒ ***NINGÚN AGENTE EN NUBE PUEDE ALCANZARLO. La arquitectura obvia
  —un agente que redacta y envía— ESTÁ PROHIBIDA POR LA TOPOLOGÍA DE RED, NO POR LA NORMA.*** Es la forma
  de `c18` (el derecho a transmitir cerrado) **con un guardián aún menos negociable: una RED.**
  **El entregable vendible es la PREPARACIÓN DEL BORRADOR del lado limpio, con la persona cruzando la
  frontera** (receta `P89`).
- 🔴 **`難病` → 12 ingenuos y CERO REALES** (los aciertos son una lista de libros de 27.026★, manifiestos
  políticos chinos y prosa taiwanesa con 難 y 病 separados). **SEGUNDO PLANO CONSECUTIVO con el japonés en
  0 real** (c25 lo midió igual). ⇒ **Es la forma MÁS AFILADA del patrón «adelantado en la norma, vacío en
  el código» de toda esta KB: el país con el ÚNICO mandato nominal del mundo tiene CERO líneas abiertas
  encima — y la causa medida es la red cerrada, que hace que no tenga sentido escribirlo en abierto.**
- **`罕见病` (chino) → 52 ingenuos y UNO REAL:** [`openrd-io/OpenRD-web-server`](https://github.com/openrd-io/OpenRD-web-server)
  (3★, **sin fichero de licencia**, canal controlado), la comunidad china de código abierto del plano.
- 🆕 **COREANO — CIERRO UN HUECO QUE c25 DECLARÓ NO CORRIDO. `희귀질환` → 6 resultados y 6 REALES, la mejor
  tasa de acierto de cualquier idioma del plano, pero TODOS 0★ y TODOS sin licencia.**
  `SNUH-BMI-LAB-Web-Project/care-diary-*` (Hospital Universitario Nacional de Seúl) **extrae estado
  mental y determinantes sociales con un LLM desde diarios de cuidado escritos por el paciente**
  (2026-11-04); `1000hae1/yakdotbogi` (**2026-12-06**) es un buscador de precauciones de medicación
  **cuyo diseño declara que el VEREDICTO lo da el texto original del MFDS y la IA sólo resume en lenguaje
  llano**. ⇒ ***ESA SEPARACIÓN —FUENTE OFICIAL DECIDE, IA SÓLO EXPLICA— ES LA MISMA QUE c25 DEDUJO DE LA
  DECLARACIÓN DE IA DE NAACCR, Y AQUÍ LA IMPLEMENTA UN ESTUDIANTE SIN QUE NINGUNA NORMA LA EXIJA: CUANDO
  LA MISMA ARQUITECTURA APARECE POR OBLIGACIÓN EN UN PLANO Y POR SENTIDO COMÚN EN OTRO, ES LA CORRECTA Y
  NO UNA CONCESIÓN REGULATORIA.***
- **Oferta permisiva de la región, y es real:** [`populationgenomics/talos`](https://github.com/populationgenomics/talos)
  (**MIT**, 91★, Australia) y [`EclipseCN/PhenoBERT`](https://github.com/EclipseCN/PhenoBERT) (**MIT**,
  1.066 B / `5d8aadd6264a`, 29★, China). ⛔ **[`SDH-Lab/Evo-RAD`](https://github.com/SDH-Lab/Evo-RAD)
  (10★) es agéntico, es del plano retiniano raro y NO TIENE LICENCIA: no adoptable.**
- ⚠️ **Huecos declarados: India, Singapur y Hong Kong sin alcanzar en este plano. Los manuales japoneses
  se LOCALIZARON pero NO SE LEYERON. El conflicto de fechas 令和5年10月 vs 令和6年4月 queda SIN RESOLVER.**


#### Rehabilitación, 回復期リハビリテーション病棟 y el 実績指数 (c27, 2026-12-08) — ★★★ EL ÚNICO DEBER DEL MUNDO QUE FIJA EL PRECIO DE LA CAMA CON UN **COCIENTE**, Y EL ÚNICO REPO QUE TOCA SU NUMERADOR TIENE **CERO ESTRELLAS**

**El instrumento, y es de una naturaleza distinta a la de las otras tres regiones.** En Japón, el
**回復期リハビリテーション病棟入院料** (tarifa de ingreso en sala de rehabilitación de fase de
recuperación) condiciona el nivel tarifario —y por tanto **el precio de la cama**— al **実績指数**
(«índice de resultado»), que **no es una etiqueta ni un formulario: es una CUENTA**:

```
実績指数 = Σ (ganancia de ítems MOTORES del FIM por paciente)
           ───────────────────────────────────────────────────────
           Σ (días de estancia ÷ días tope de la sala, por paciente)
```

**Lo que cambió en la revisión tarifaria de 2026 (診療報酬改定), según comentario de practicantes:**

| Parámetro | Antes | **2026** | Efecto |
|---|---|---|---|
| Umbral 入院料1 | 40 | **≥ 42** | sube el listón |
| Umbral 入院料2 | — | **≥ 32** (nuevo) | **extiende el deber a salas antes exentas** |
| Umbral 入院料3 | 37 | **≥ 37** | sin cambio |
| Umbral 入院料4 | — | **≥ 32** (nuevo) | **extiende el deber** |
| 入院料5 | sin requisito | sin requisito | **única salida** |
| **Tope de exclusión de pacientes** | 30 % | 🔴 **20 %** | menos margen para descartar casos difíciles |
| **Exclusión por ítems COGNITIVOS del FIM** | 24 puntos | 🔴 **14 puntos** | endurecimiento grande |
| Nuevo 加算 | — | **実績指数 ≥ 48** | premio por encima del umbral |

🔴 **LA LECCIÓN DE MÉTODO, Y VIENE DE OTRA INDUSTRIA DE ESTA FLOTA: `energy` 37 estableció que «un deber
con forma de COCIENTE hay que censarlo TÉRMINO A TÉRMINO», y aquí se confirma en salud.** Los dos
términos **tienen dueños distintos dentro del hospital** — el numerador es **clínico** (ganancia FIM, lo
produce terapia) y el denominador es **administrativo** (estancia y tope de sala, lo produce admisión) —
y **el tope de exclusión del 20 % es un TERCER término que no está ni arriba ni abajo y que mueve el
resultado más que ninguno de los otros dos.** ⇒ **Quien automatice esto sin modelar la regla de
exclusión produce un número que el pagador no reconoce.**

🟡 **LA OFERTA, Y ES UNA SOLA PIEZA DE 0★:** [`bodyworkself/-ADL-`](https://github.com/bodyworkself/-ADL-)
(**MIT**, `LICENSE` 1.069 B verificado, **0★**, TypeScript, push 2025-10-15) —
«脳卒中リハビリにおけるFIMの予後予測アプリ», app de predicción de pronóstico **FIM** en rehabilitación de
ictus— **es el ÚNICO repositorio del mundo que toca el numerador de este instrumento.**
**Cero estrellas frente a un deber que fija el precio de la cama en la tercera economía del mundo.**
`IRF-PAI`-equivalente japonés en abierto: **CERO**.

**Regulación de IA de la región (fuente secundaria):** la **AI Basic Act de Corea del Sur entró en vigor
en enero de 2026** e impone obligaciones de gestión de riesgo a sistemas de alto impacto, salud incluida;
**Singapur** actualizó en 2026 sus guías de IA sanitaria con un enfoque de **asignación de
responsabilidad** más que de aprobación de producto; **China** sigue codificando IA médica, privacidad y
responsabilidad de plataforma. **Adopción:** una encuesta **HIMSS** de 200 respondientes en 13 mercados
APAC da **46 %** de organizaciones que arrancaron programas de IA en los últimos 12 meses, con el
**coste** como barrera principal (**67 %**); **Roche** reporta que sólo alrededor del **30 %** de las
pruebas de concepto de IA sanitaria en APAC cruzan a producción clínica.

⇒ **LA OPORTUNIDAD: la calculadora auditable del 実績指数 con los TRES términos separados** (`P92`), con
un guardarraíl explícito — **el producto audita y explica el índice, NO lo maximiza.** Un sistema que
recomiende a quién excluir para subir el índice es manipulación de un indicador de pago, y esa capacidad
se entrega **deliberadamente ausente**, por escrito.

⚠️ **GRADO DE FUENTE, Y ES EL MÁS DÉBIL DE LAS CUATRO REGIONES DE ESTA FICHA: NO LEÍ NI UN 告示 NI UNA
通知 DEL 厚生労働省.** Todos los umbrales vienen de prensa especializada y blogs de terapeutas
(`gemmed.ghc-j.com`, `jmedj.co.jp`, `rehabilikunblog.com`, `otbiyori.hatenablog.com`). **Y medí un
conflicto real: el cartel público de un hospital seguía mostrando el umbral 40** para abr–jun de 2026,
que es base pre-revisión. ⇒ **Los umbrales de la tabla quedan DECLARADOS NO VERIFICADOS contra fuente
primaria, y en `P92` van parametrizados por eso.** **China, Corea e India no se censaron en su propio
idioma en este plano** (el japonés sí, vía 回復期リハビリ y FIM).

#### Dosis de radiación, NRD pediátricos y WS/T (c28, 2026-12-09) — ★★★ **CHINA ES EL REGULADOR MÁS PRESCRIPTIVO DEL MUNDO EN ESTE PLANO**, Y ES EL ÚNICO QUE EXIGE POR ESCRITO LO QUE SÓLO UN SISTEMA PUEDE HACER: CONSERVAR Y REVISAR CADA AÑO

**China — y la cita importa porque es el requisito de software del plano entero:** **WS/T 851—2025**,
estándar sanitario de la **Comisión Nacional de Salud (NHC)**, fija **NRD de TC PEDIÁTRICA** de recién
nacido a **menos de 15 años** para cabeza, tórax y abdomen; **emitido en febrero de 2025** y **en vigor
desde julio de 2025**; y **obliga al hospital a CONSERVAR los informes de dosis del paciente y a realizar
una REVISIÓN RETROSPECTIVA ANUAL de dosis.** A su lado: **WS/T 908—2026** (protección radiológica y dosis
en la práctica de radiodiagnóstico, con tablas de NRD de radiografía y TC de adulto **y** TC pediátrica;
prescribe las magnitudes — producto kerma-área o kerma en aire de entrada en radiografía convencional,
y kerma incidente, kerma de entrada o **dosis glandular media** en mamografía) y **WS/T 637—2018**
(NRD de TC de adulto, definidos por percentiles de la dosis encuestada).

**Japón — el mejor dato numérico y el carácter jurídico sin establecer:** **Japan DRLs 2025** de
**J-RIME** (QST), publicados **2025-07-07**, material de referencia revisado **2025-11-28**, Q&A
actualizado **2026-04-23**; añaden por primera vez NRD de **TC de planificación de tratamiento**.
Cifras citadas: TC de cabeza adulto **CTDIvol 67 mGy / DLP 1.260 mGy·cm**; tórax **11 mGy /
430 mGy·cm**; mamografía **dosis glandular media 1,4 mGy**; cateterismo diagnóstico **Ka,r 520 mGy /
PKA 47 Gy·cm²**. **Su carácter vinculante NO lo pude establecer: J-RIME es un consorcio de sociedades,
no un regulador.**

⇒ ***!!! **LA ASIMETRÍA DEL PLANO, Y ES LA INVERSA DE LA TESIS ACUMULADA DE ESTA KB: LO QUE CHINA MANDA
—RETENER INFORMES Y REVISARLOS CADA AÑO, ESTRATIFICADO POR EDAD— **ES LITERALMENTE UNA ESPECIFICACIÓN DE
PRODUCTO**, mientras que lo que la Comisión Europea publicó en 2026 es una recomendación sin fecha y lo que
rige en EE. UU. es un estándar de acreditador privado con registro voluntario. **LA OBLIGACIÓN MÁS
ACCIONABLE DEL MUNDO EN ESTE PLANO ESTÁ EN APAC.*** !!!***

⇒ **LA OPORTUNIDAD, Y TIENE UNA COINCIDENCIA QUE NO ES CASUAL (`P99`): la única pieza MIT canónica y viva
del plano, `cstroie/dozimetrix` (creada 2026-11-21, pusheada 2026-12-08), se describe a sí misma como
**«paediatric-first DRLs»** y construye mediana/boxplot/histograma/tendencia por protocolo, procedimiento
y equipo **para sostener NRD**. Es exactamente la forma de WS/T 851—2025.** El entregable es el
**expediente de revisión anual por banda de edad con el percentil del centro frente a la tabla nacional**.
⚠️ **Pero su propio README dice «early design phase»: se propone como base de desarrollo, no como producto
desplegable.**

⚠️ **LÍMITES, Y UNO ES UNA AUSENCIA CON SENTIDO: `www.nhc.gov.cn` NO RESUELVE desde este entorno** (Trend
95), así que **las tres normas WS/T están citadas por fuente secundaria y sus tablas numéricas NO las he
visto**; de Japan DRLs 2025 las cifras vienen de una extracción de texto que la propia búsqueda califica
de «messy» (`G28-3`). 🔴 **COREA DEL SUR: BUSCADA Y NO ENCONTRADA — la misma consulta devolvió limpiamente
las tres normas chinas y Japan DRLs y NO devolvió nada de KINS ni del MFDS, lo que hace la ausencia
significativa.** **India (AERB), Australia (ARPANSA) y Taiwán: NO CONSULTADOS** (`G28-6`).

#### Lista de espera y tiempo máximo garantizado (c29, 2026-12-10) — **APAC NO ES UNA REGIÓN EN ESTE PLANO: SON DOS PAÍSES QUE MIDEN Y TRES QUE NO CONSIDERAN QUE EXISTA EL PROBLEMA** — Y NUEVA ZELANDA **BORRÓ SU PROPIO INSTRUMENTO DE MEDIDA**

**Australia — el umbral más limpio del mundo y la puerta de entrada más blanda.** Tres categorías de
urgencia con máximos recomendados **nítidos: Categoría 1 = 30 días, Categoría 2 = 90 días, Categoría 3 =
365 días.** **La asignación la hace el clínico tratante**, y una tesis de la QUT sobre priorización
dinámica de listas quirúrgicas señala que **los criterios de asignación siguen mal estandarizados.**
⇒ ***!!! **AUSTRALIA REGULA LA PRIORIDAD, NO EL PLAZO: el 30/90/365 se puede cumplir MOVIENDO LA
CATEGORÍA, sin tocar ni capacidad ni espera. Es el espejo exacto de Inglaterra, que regula el reloj y deja
la prioridad fuera del umbral.*** !!!***
⚠️ **El cuadro de mando de cirugía electiva del AIHW llevaba unos 380 días sin actualizarse** cuando lo
consulté: la referencia nacional está vieja.

**Nueva Zelanda — la primera vez que esta KB ve a un regulador RETIRAR la métrica en vez de incumplirla.**
El objetivo vigente es **cuatro meses, 95 % para 2030**, con escalones **63 % (2024/25), 67 % (2025/26) y
71 % (2026/27)**, y aplica también a la primera valoración por especialista. **A marzo de 2026: 64,9 %,
desde 57,3 % un año antes**, con el estado del objetivo pasando de «Feasible» a «Probable» — es decir,
**por debajo de su propio escalón de 67 % para 2025/26.**
🔴 **Y los ESPI (*Elective Services Patient Flow Indicators*) desaparecieron: la página de Health New
Zealand que los explicaba fue retirada y los resultados ESPI ya no aparecen en el informe trimestral que
sustituyó al anterior.** ⚠️ **La dispersión regional que el agregado esconde es enorme: Wairarapa y
MidCentral en 95 %, Northland y Southern con más del 40 % de pacientes por encima del umbral.**

**Japón, Corea del Sur y Singapur — ausencia CON SENTIDO, no silencio** (`G29-6`). La OCDE clasifica a
**Japón y Corea** entre los países donde **la espera no se considera un problema de política pública**; el
único dato de experiencia citado para Japón es una encuesta de 2017 en la que **el 56 % de los pacientes
ingresó dentro de una semana** desde la derivación. De **Singapur** no hay objetivo nacional localizable, y
un documento de trabajo de la NUS afirma que allí se espera menos que en los otros dos sistemas comparados.
⇒ **Tres de los cinco mercados sanitarios más sofisticados de APAC no tienen término regulado porque no
tienen el problema.** 🔴 **CHINA E INDIA: NO CONSULTADAS. Hong Kong y Taiwán: tampoco.**

##### Opportunities — auditar la categoría y reconstruir el indicador que el regulador borró · APAC

- 🥇🥇🥇 **`P106`: auditor de consistencia de CATEGORÍA en Australia, y no existe en el mundo abierto.**
  `"waiting list" prioritisation health` devuelve **0 repositorios**. El producto no es un reloj: es un
  **detector de deriva** que compara la distribución de categorías asignadas por procedimiento, servicio y
  clínico contra la de sus pares. **Armazón: [reory/nhs-performance-dashboard](https://github.com/reory/nhs-performance-dashboard)
  (MIT verbatim) + DuckDB.** 🔴 **Y el límite va escrito en el entregable: mide VARIACIÓN, no intención.**
- 🥇🥇 **`P107`: Nueva Zelanda — la DEFINICIÓN es el entregable**, porque el objetivo de resultado se quedó
  y la especificación de proceso desapareció. Se ancla al cuerpo de reglas de NHS England —la única
  comparable publicada— **y se declara explícitamente como derivada y no oficial.** El argumento de venta
  es la dispersión: **95 % en dos distritos y más del 40 % de incumplimiento en otros dos** es un sistema
  de dos velocidades que el agregado nacional oculta.
- 🥇 **Australia: la línea base hay que construirla con el dato del cliente**, porque la referencia del
  AIHW está a ~380 días. [NHSRwaitinglist](https://github.com/nhs-r-community/NHSRwaitinglist) (MIT, 23★)
  la produce sin esperar a que se publique nada.
- ⚠️ **Lo que NO hay que intentar vender: cumplimiento de espera en Japón, Corea o Singapur.** No es que
  esté mal medido: **es que no es un problema de política allí**, y proponerlo señala que no se ha hecho el
  trabajo. 🔵 **El ángulo APAC correcto para esos tres mercados es otro plano, no éste.**

#### Denegación y apelación de reclamaciones (c30, 2026-12-10) — 🔴 **HUECO DECLARADO: TENGO LA REGULACIÓN DE IA SANITARIA DE TRES PAÍSES Y NI UNA SOLA MEDIDA DEL PLANO. NO CONCLUYO AUSENCIA; DECLARO NO MEDIDO**

**Lo que NO hice, dicho primero y sin adornos (`G30-9`).** No corrí **ni una sola consulta** sobre
denegación, glosa, apelación o remesa en **China, Japón, Corea, Australia o India**. ⇒ **No digo que
el plano no exista en APAC: digo que este pase no lo midió.** 🔵 **Es el sexto pase consecutivo en que
APAC queda sin cobertura real del plano del pase, y lo registro como defecto del pase, no de la
región.**

**Lo que SÍ tengo es la capa de arriba: cómo regula APAC la IA sanitaria**, que condiciona cualquier
agente que se despliegue sobre este plano:

| País | Enfoque | Hitos de 2026 |
|---|---|---|
| **Japón** | Sectorial, guía antes que ley vinculante; la IA sanitaria cae bajo normas existentes | **Basic AI Act en vigor 2026-01-22**; **AI Basic Plan adoptado por el Gabinete 2026-07-14**; **PMDA publica puntos de revisión en borrador para dispositivos de IA generativa 2026-09-18** |
| **China** | 🔴 **El más estricto del mundo: único que exige preaprobación integral**, con reglas detalladas de IA generativa y gobernanza de datos de salud, y **restricción de transferencia transfronteriza** de datos genéticos, clínicos y biométricos | **borrador de revisión de las guías de registro de dispositivos de IA, septiembre de 2026**; marco nacional de IA-salud de noviembre de 2025 |
| **India** | El más ligero de los tres; **declinó explícitamente regular con dureza** mientras madura el ecosistema; la IA sanitaria cae bajo normas de dispositivos | **MoHFW lanza SAHI**, marco de gobernanza y hoja de ruta, **febrero de 2026**; **CDSCO cierra su guía de software de dispositivo médico, julio de 2026** |

**El matiz que importa para vender, y viene de una fuente de proveedor:** *la autorización no es
adopción.* En **China** el despliegue lo deciden **el precio provincial y la compra hospitalaria**; en
**India**, la puerta regulatoria más ligera **permite llegar a volumen clínico antes** que en Japón o
China. Densidad de *startups* de IA sanitaria por país en un ranking citado: **Corea del Sur 14,
Japón 10, Singapur 9, India 6, Australia 5** (⚠️ **ranking de tercero sin metodología**).

⚠️ **NO CITABLE de esta región:** las fechas y el carácter vinculante del enfoque japonés, que las
fuentes describen de dos maneras; el ranking de densidad; y **cualquier afirmación sobre denegación o
apelación en APAC, porque no hay ninguna medida detrás.**

##### Opportunities — la honesta es cerrar el hueco, y las dos reales son de gobernanza · APAC

| Oportunidad | Por qué ahora | Pieza de partida | Patrón |
|---|---|---|---|
| 🥇 **Medir el plano en APAC, por fin** | Sexto pase sin cobertura. **Australia e India son las entradas más probables**: ambas con seguro privado y disputa de reclamaciones real | consultas entrecomilladas por término local, **nunca el token único** (`Trend 121`) | hueco `G30-9` |
| **El expediente de revisión humana, exportado a China** | China exige **preaprobación integral** de sistemas de IA: el expediente de `P112` es **exactamente la evidencia que una preaprobación pide** | `P112` sin cambios de dominio | **`P112`** |
| **Arquitectura con dato residente** | China restringe la transferencia transfronteriza de datos clínicos y biométricos ⇒ el agente **tiene que correr donde está el dato** | substrato permisivo autoalojable: [jf-tech/omniparser](https://github.com/jf-tech/omniparser) **MIT**, [xlate/staedi](https://github.com/xlate/staedi) **Apache** | soporte de `P110` |
| ⚠️ **Lo que NO hay que vender aquí** | **Nada específico de este plano, todavía.** No hay una sola medida de APAC detrás. Vender sobre esta casilla sería vender sobre la nada. | — | — |


#### c31 · Cribado de retinopatía diabética — **el triaje SEMIautomático desplegado, que es la plantilla que EMEA aceptará**

**Lo medido:** `SELENA+` integrado en el **`SiDRP`** de Singapur en **triaje semiautomático**:
sensibilidad **94,7 %** / especificidad **82,2 %** para RD referible, frente a **98,9 % / 97,2 %** de
los lectores humanos; >**100.000** cribados/año y ahorro modelado ~**20 %** (⚠️ «nacional» vs «piloto»
según la fecha de la fuente, no resuelto). China: **Clase III del NMPA** a `CARE`, `EyeWisdom`,
`VoxelCloud Retina`, `AIDRScreening`, `Smart Eye Sugar Net`, `AI-100`, con `Airdoc` el primero
(⚠️ revisión de 2025, `G31-8`). India: **CDSCO** a `Medios AI` (Remidio). `ARDA` (Google/Verily):
>**1 millón** de cribados en India, Tailandia y Australia, ancla en **Aravind Eye Care** (Madurai).

**La oportunidad:** APAC es donde está **la arquitectura de referencia** del plano —la IA filtra, el
humano confirma— y donde hay **dos precedentes de volumen en recursos limitados**. El activo
exportable es el **diseño del triaje**, reutilizable en el piloto EMEA (`P122`) y en LATAM.

🔵 **Substrato local permisivo, inusualmente bueno:** el **único modelo fundacional retiniano
permisivo y vivo** del campo entero es [yukkai/UrFound](https://github.com/yukkai/UrFound) (MIT, 27★),
y [HUANGLIZI/VisionUnite](https://github.com/HUANGLIZI/VisionUnite) (MIT, 63★) aporta la capa
conversacional. Ambos de grupos APAC. ⛔ En cambio [sStonemason/RET-CLIP](https://github.com/sStonemason/RET-CLIP)
(74★, 2.º del campo) **no tiene fichero de licencia**: inusable.
#### c32 · Farmacovigilancia — 🥇🥇 **APAC TIENE EL MANDATO MÁS ANTIGUO DEL MUNDO, Y ESO INVIERTE EL RELATO HABITUAL DE LA REGIÓN**

⚠️ **Fuentes secundarias** (`Trend 138`: `pmda.go.jp`, 403).

- 🥇 **Japón obliga a E2B(R3) desde 2019-04-01** (con aceptación transitoria desde abril de 2016),
  con notificación a **JADER** en **7 o 15 días naturales** según gravedad y previsibilidad.
  ⇒ 📌 **Japón llevaba SIETE AÑOS con el formato obligatorio cuando Estados Unidos cerró su
  transición en 2026.** La región que suele describirse como «mosaico regulatorio en desarrollo» es
  la que lleva más tiempo con el instrumento cerrado.
- **China (NMPA):** `G32-5` — contradicción no resuelta entre fuentes. Una da **ADR post-comercial
  obligatorio desde 2022-07-01** y SUSAR de IND desde mayo de 2019; otra describe la red nacional
  (NCADRM) operando en **E2B(R2)** con plazo de **24 horas**. **24 horas sería el plazo más corto
  medido en cualquier región por esta KB** — y precisamente por eso no debe citarse sin verificar.
- **Contexto de IA, denso en 2026:** Singapur revisó sus directrices de IA en salud en **marzo de
  2026** (responsabilidades separadas para desarrollador, organización que despliega y clínico, y
  ciclo de vida completo hasta la retirada) y lanzó un marco de gobernanza de **IA agéntica en enero
  de 2026**; la **Ley Marco de IA de Corea del Sur** rige desde **enero de 2026** con obligaciones
  de gestión de riesgo para sistemas de alto impacto, incluida la salud; **Vietnam** clasifica la IA
  sanitaria como alto riesgo con evaluación y registro previos, por fases desde 2026; **Taiwán**
  tiene su primera ley nacional de IA desde **enero de 2026**; India finalizó en 2026 su guía de
  software como dispositivo, **con protocolo de cambio de algoritmo**.
- **Players:** Harrison.ai (Australia), VUNO (Corea; su línea LungCT pasó a Coreline Soft a
  principios de 2026), Helixon (China), GE HealthCare. El ministerio coreano seleccionó **seis
  consorcios en agosto de 2026** para acelerar comercialización de dispositivos médicos con IA.

##### Opportunities — vender la plantilla japonesa, y el protocolo de cambio de algoritmo · APAC

1. 🥇 **Japón es la referencia de madurez, y se puede vender a EMEA y a NA como plantilla.** Siete
   años de operación E2B(R3) con plazos de 7/15 días es el único cuerpo de experiencia real del
   plano. **Posicionamiento: «el proceso que Japón ya tiene, aplicado a tu transición».**
2. 🥇 **El protocolo de cambio de algoritmo de India es el producto que ninguna otra región pide
   todavía.** Un sistema de IA que se reentrena necesita un expediente de cambio; India lo exige por
   escrito. Entregable: expediente de cambio automatizado (versión de modelo → evidencia → impacto).
   **Se construye una vez y sirve para el MDR europeo cuando llegue en 2028.**
3. ⚠️ **Si el plazo de 24 h de China se confirma (`G32-5`), define la arquitectura, no el calendario
   del proyecto:** 24 horas excluye cualquier cola de revisión manual y obliga a triaje automático
   con escalado. **Verificarlo antes de dimensionar.**
4. ⚠️ **Singapur separa responsabilidades por ROL.** Una propuesta que no diga qué responsabilidad
   asume Globant como «desarrollador» frente a la del «deployer» no es evaluable allí.


#### c33 · UDI — 🥇 **la región que todavía tiene plazos POR VENIR, y la única donde el emisor del identificador puede no ser GS1**

**Es la única región del plano con fechas futuras**, y por tanto la única donde la venta de
cumplimiento sigue abierta por años:

| País | Estado medido (secundario, `G33-2`) |
|---|---|
| **China (NMPA)** | Despliegue escalonado. En **marzo de 2026** NMPA + Comisión Nacional de Salud + Administración de Seguridad Sanitaria anunciaron fases adicionales para el resto de **clase II** y los **IVD de clase I**. Una fuente da **junio de 2026** para clase II + IVD clase I y **junio de 2029** para toda la clase I; otra titula «expansión 2027/2029». 🔴 **CONTRADICCIÓN SIN RESOLVER (`G33-3`): no citar fecha china** |
| **Japón (MHLW/PMDA)** | Requisitos de código de barras **en vigor desde 2022-12-01**, con excepciones por tipo. Usa **estándares GS1** y base de registro (**J-Med Net**) |
| **Corea del Sur (MFDS)** | UDI y trazabilidad **operativos** |
| Taiwán, Arabia Saudí | Wikipedia los lista con sistema UDI; **no verificado** (`G33-9`) |

🥇 **La particularidad que sólo APAC tiene, y que rompe un supuesto que una propuesta daría por
hecho: en China las agencias emisoras acreditadas incluyen CIIA y ZIIA además de GS1.** ⇒ 📌 **El
tercer nivel de `Trend 142` no es «GS1» — es «la agencia emisora acreditada en esa jurisdicción».**
Un diseño que codifique GTIN/GS1 como única fuente de identificador **no entra en China.** Esa es la
diferencia de arquitectura, no de configuración, y es el tipo de hallazgo que hay que poner en la
primera página de un proyecto multirregión.

🔴 **Y el contraste de oferta: APAC tiene el mandato más largo por delante y la capa de código más
delgada del plano.** La única pieza APAC-origen que medí es
[pitang1965/gudid-search](https://github.com/pitang1965/gudid-search) (japonés, consulta openFDA
por nombre de empresa) — **1★ y SIN FICHERO DE LICENCIA**. No encontré ninguna pieza open source
para NMPA UDI ni para J-Med Net. **Mandato vivo, oferta ausente: el hueco de producto más grande
del plano está aquí.**

##### Opportunities — el expediente MULTI-EMISOR, que es un problema de diseño · APAC

1. 🥇 **Capa de abstracción de agencia emisora.** Un cliente con cartera global necesita emitir
   GS1 en EEUU/UE/Japón y **CIIA/ZIIA en China**. Entregable: un adaptador con el emisor como
   parámetro. Pila: `gs1-syntax-engine` (Apache-2.0) para el lado GS1 + un resolutor propio.
   **Vender el diseño, no la configuración** (`P128`).
2. **El plazo chino como ancla temporal, con la fecha abierta.** Hay fases para el resto de clase II
   e IVD clase I y un horizonte de 2029 para clase I. **Resolver `G33-3` contra el texto NMPA antes
   de poner una fecha en una diapositiva.**
3. **Japón es el único con base y estándar estables desde 2022**: es el mejor sitio para construir
   la referencia y portarla, igual que `c32` recomendó vender la plantilla japonesa de E2B(R3).
#### c34 · Acceso del paciente — 🥇🥇 **la región que construyó la INFRAESTRUCTURA sin conceder el DERECHO, y la única del mundo que obliga a SUBIR el dato en vez de a entregarlo**

**Australia es el caso categórico del plano: invierte la dirección del deber.** La
*Health Legislation Amendment (Modernising My Health Record — **Sharing by Default**) Act 2025*
(asentimiento **2025-02-14**) no obliga a **entregar** el historial al paciente cuando lo pide:
obliga al **proveedor a SUBIRLO por defecto**. Las primeras reglas entraron en vigor el
**2026-07-01**, y aplican a **patología e imagen diagnóstica** — los informes autorizados por un
patólogo o radiólogo deben subirse a My Health Record por defecto, salvo excepción o extensión. Una
de las excepciones es que la persona haya indicado que **no** se suba.

🥇 **Y las cifras del propio regulador son las mejores del plano en cualquier región:** subidas
**+105 %**, superando **5 millones semanales**, y consultas de los ciudadanos **+433 %**, a
**2026-06-07**. ⚠️ Son del organismo que promueve la política (Australian Digital Health Agency), no
de un tercero. **Siguiente categoría anunciada (enero de 2026): la información de medicación de los
servicios de prescripción en línea**, con consulta abierta que pregunta expresamente **si el marco
legislativo actual basta o hace falta reformar la ley primaria.**

⇒ 📌 **La lección transferible, y es nueva para esta KB: «subir por defecto» produce uso medible
(+433 %) donde «entregar a petición» produce 56 sanciones y 0★** (comparar con North America). **El
deber que se cumple SIN que la persona tenga que pedir nada es el que funciona** — y es un argumento
de diseño, no de cumplimiento.

🔵 **India construyó la infraestructura más grande del mundo y el derecho de exportación NO está
acreditado.** ABDM es por **consentimiento**, con flujo entre *Health Information Providers* y
*Health Information Users* aprobado por el paciente desde la app vinculada a su **ABHA**, y **no
almacena datos de forma centralizada**. La National Health Authority reportó **más de 100 crore
(1.000 millones) de registros vinculados a ABHA** en mayo de 2026. **Pero:** las obligaciones
principales del **DPDP** para hospitales se reportan exigibles **desde mayo de 2027**; las
disposiciones del *Data Protection Board* entraron en vigor **2025-11-13** y **a finales de noviembre
de 2026 el Board seguía sin presidente ni miembros**; y **no hay fuente que establezca un derecho de
PORTABILIDAD del DPDP aplicado a registros ABDM** (`G34-5`). Tampoco se había anunciado, a
**2026-12-02**, si el gestor de consentimiento de ABDM se registrará como *Consent Manager* del DPDP.
⇒ **India: el artefacto existe a escala de mil millones de registros; el derecho a exportarlo, no
está acreditado.** Es el mismo patrón que `financial` midió en APAC para el dato bancario.

**Adopción y regulación regional (secundario).** Una encuesta de HIMSS (200 clínicos, responsables de
TI y directivos en **13 mercados APAC**) halla que **46 %** iniciaron programas de adopción de IA en
los últimos 12 meses, con el **coste** como barrera principal (**67 %**). 🔴 **Sólo ~30 % de las
pruebas de concepto sanitarias de la región llegan a producción clínica.** IDC: **75 %** de los
proveedores de Asia-Pacífico dicen que la IA agéntica da más productividad que la GenAI. Bain (6.300
consumidores, 9 mercados): cerca del **70 %** ha usado IA generativa para entender un diagnóstico o
un tratamiento. Regulación: la **AI Basic Act de Corea del Sur entró en vigor en enero de 2026** con
obligaciones de gestión de riesgo para sistemas de alto impacto, **sanidad incluida**; la
actualización de 2026 de las guías de IA sanitaria de **Singapur** se centra en **asignar
responsabilidad** más que en aprobar productos; **China** codifica progresivamente IA médica,
privacidad y responsabilidad de plataforma. El freno citado de forma más consistente es el **miedo a
la responsabilidad** en jurisdicciones de marco ambiguo.

##### Opportunities — el expediente de la **SUBIDA POR DEFECTO**, que es un problema de integración, no de derechos · APAC

1. 🥇🥇🥇 **Australia: el encargo es la tubería de subida por defecto, y la siguiente categoría ya
   está anunciada.** Patología e imagen rigen desde **2026-07-01**; **medicación de prescripción en
   línea** es la siguiente y está en consulta. El trabajo es integración + gestión de excepciones +
   trazabilidad del consentimiento de exclusión, sobre volumen de **5 millones de subidas
   semanales**. Substrato: `hapifhir/hapi-fhir` (Apache-2.0) y **`aehrc/fhir-bulk-java`
   (Apache-2.0), que es del CSIRO australiano** — hay afinidad local demostrable.
2. 🥇🥇 **Australia: el expediente de la EXCEPCIÓN, que nadie está construyendo.** La ley permite al
   ciudadano impedir la subida. **Un sistema de «subida por defecto» necesita una máquina de
   excepciones auditable**, y es justo la parte que una integración rápida se salta. Es el riesgo
   regulatorio concentrado del modelo australiano.
3. 🥇 **India: el puente de consentimiento, con el reloj de mayo de 2027.** Las obligaciones DPDP
   para hospitales se reportan exigibles entonces, y existe **arbitraje abierto** sobre si el gestor
   de consentimiento de ABDM contará como *Consent Manager* del DPDP. ⇒ **Construir contra la
   ABSTRACCIÓN «gestor de consentimiento acreditado», no contra ABDM**, exactamente como `c33`
   `P128` prescribió para la agencia emisora de UDI. **El mismo patrón de abstracción, segundo plano
   consecutivo en que paga.**
4. ⚠️ **El dato que debe moderar cualquier propuesta en la región: 30 % de las PoC llegan a
   producción.** Un entregable que empieza por la tubería de integración (oportunidades 1 y 2) está
   del lado correcto de esa estadística; uno que empieza por un modelo, no.
5. 🪦 **Hueco declarado:** no medí **China, Japón, Corea ni el sudeste asiático** en el eje del acceso
   del paciente, sólo en el de adopción de IA. **No hay fila regional para ellos y no la invento.**



#### Censo c35 (2026-12-13) — el plano del **HUB NACIONAL**: 🥇 **APAC GANA EL PLANO**, y el mayor estate de conector de hub del mundo es INDONESIA y es MIT

**El hallazgo regional del pase está aquí.** De los seis hubs nacionales obligatorios medidos,
**el único con un estate de código grande, vivo, permisivo y con publicadores independientes es
SATUSEHAT (Indonesia)** — por delante de EEUU, de la UE y de Inglaterra.

| | Medido |
|---|---|
| Token `satusehat` | **245 repos**, y 🥇 **10 de los 12 primeros son del plano: CERO contaminación** (el único token limpio de los seis — ver `R35-2`) |
| Cabeza | [ahmadfauzirahman99/simrs-api](https://github.com/ahmadfauzirahman99/simrs-api) — **`MIT`** (1.121 B / `2b9be45c1c00`), **150★**, push **2026-12-08**. Gateway SIMRS⇄BPJS Kesehatan⇄SATUSEHAT con tester de API |
| Segundo y tercero | [ivanwilliammd/satusehat-integration](https://github.com/ivanwilliammd/satusehat-integration) `MIT`, **88★** · [bofandra/satusehat-integration-sdk](https://github.com/bofandra/satusehat-integration-sdk) `Apache-2.0`, **36★** |
| Cliente JS | [ssecd/ihs](https://github.com/ssecd/ihs) — `MIT`, 18★ |
| Mandato | **Permenkes 24/2022** (registro clínico electrónico obligatorio), **Permenkes 6/2026** (conexión hospitalaria a SATUSEHAT; efecto **2026-06-12** según fuente secundaria), **Ley 17/2023**. **SATUSEHAT EMR** lanzado ~**2026-09-01**, por fases (primero RSUP Dr. Wahidin Sudirohusodo en Makassar y RS PON en Yakarta) |

⇒ 📌 **Tres publicadores independientes con 150/88/36★ es señal de TIER REAL, no de autor único.** Es
la forma «por obligado» de `3035-R2` en su estado más puro, y es la que está viva.

**India — ABDM, la mayor escala de identidad sanitaria del planeta:**

- **97,61 crore (≈976 M) cuentas ABHA** a **2026-09-17** (96,43 crore a 2026-08-12; 94,87 crore a
  2026-07-20). **Más de 100 crore (≈1.000 M) registros clínicos vinculados** desde mayo de 2026.
  **5,36 lakh instalaciones** en el Health Facility Registry a 2026-07-20.
- Incentivos del **Digital Health Incentive Scheme** pagados: **>₹107 crore** a hospitales,
  **>₹26 crore** a empresas de soluciones digitales, **₹2,95 crore** a diagnóstico, laboratorios y
  farmacias.
- **Bain & Company 2026:** **78 % de los consumidores indios usan GenAI para entender diagnósticos**,
  73 % para preparar la consulta, 72 % para navegar el sistema. ⚠️ **Pero India va por DEBAJO de la
  media APAC en adopción de sitios alternativos de atención: 42 % vs 57 %.**
- Estate: [NHA-ABDM/UHI](https://github.com/NHA-ABDM/UHI) `CC0-1.0`, **165★** — **la cabeza del tier
  del hub mundial** — ⚠️ **sin push desde 2024-09**. Capa permisiva viva:
  [NirvyaLabs/krama-core](https://github.com/NirvyaLabs/krama-core) `Apache-2.0`.

**Australia — el mandato más duro del mundo, y funcionó:**

- 🥇 **«Compartir por defecto» EN VIGOR desde el 2026-07-01** (*Health Legislation Amendment
  (Modernising My Health Record — Sharing by Default) Act 2025*): patología e imagen **deben**
  subirse a My Health Record salvo excepción. **Las imágenes en sí quedan excluidas; los informes, no.**
- 🥇 **El mecanismo de cumplimiento es FINANCIERO, no sancionador: el beneficio de Medicare sólo se
  paga si la información se subió.** (También hay sanciones civiles.) **Excepción si el paciente dice
  que no se suba.**
- **Resultado medido a 2026-06-07: las consultas de informes por parte de los ciudadanos subieron
  un 433 % y las subidas por parte de los proveedores un 105 %.**
- **Siguiente tanda: medicación de servicios de prescripción electrónica** (anuncio de enero de 2026,
  en consulta pública). ⚠️ **$47,5 M en el presupuesto 2026-27 — NO verificado contra documento oficial.**
- Estate: **`AuDigitalHealth`: 69 repos, y la licencia modal es `NOASSERTION` — 78,3 % con texto
  propio NO SPDX.** Ejemplo: [AuDigitalHealth/mhr-fhir-client-dotnet](https://github.com/AuDigitalHealth/mhr-fhir-client-dotnet).

⇒ 📌 **Australia replica el patrón de `financial` `3035-R3`: el despliegue más exigente del mundo con
la concesión de licencia más débil.** Cada reutilización necesita lectura jurídica individual.

**Oportunidades, por orden de valor:**

1. 🥇🥇 **Indonesia es el mejor punto de entrada de la flota en este plano: mandato vivo, estate MIT,
   245 repos y un gateway de 150★ con push de hace 5 días.** Receta `P35-1` + `P35-2`.
2. 🥇 **El «MCP nacional» taiwanés (`Taiwan-Health-MCP`, MIT, 175★) es el techo agéntico mundial y es
   una plantilla portable.** APAC es a la vez el mejor mercado y el mejor proveedor de patrón.
3. 🥇 **Australia: el incentivo es Medicare, no la multa.** Eso convierte el cumplimiento en un caso
   de negocio con ROI calculable por informe subido — **el argumento comercial más limpio de las
   cuatro regiones.**
4. **India: el hueco es la capa de consentimiento permisiva.** `UHI` (165★) está dormido desde 2024 y
   `krama-core` (Apache-2.0) tiene 3★. **Hay sitio para una pieza de referencia.**
5. ⚠️ **Lo que NO se puede prometer:** la cifra de incumplimiento indonesia (`G35-5`), ni reutilizar
   el estate australiano sin lectura jurídica (78,3 % no SPDX).
#### Censo c36 (2026-12-15) — el plano del **PUNTO DE CORTE**: **13 redes nacionales en un solo país y CERO código propio del plano**

**La región con más infraestructura de vigilancia declarada del mundo y sin estate de interpretación
propio.**

| País | Instrumento medido (secundario, `G36-1`) | Estate abierto del plano |
|---|---|---|
| **China** | 🥇 **13 redes nacionales de vigilancia AMR** (revisión en *Lancet Reg. Health WP*, abril de 2026, enfoque One Health). Las dos humanas principales, **CHINET y CARSS, ambas de 2005**. **Preparando su incorporación a GLASS** | 🔴 **ninguno localizado** |
| **India** | **`i-AMRSS`**, plataforma declarada **open source** con **+100 sitios centinela**; centro colaborador de la OMS en el One Health Trust (Bangalore) | 🔴 **NO IDENTIFICADO en GitHub** (`i-AMRSS`=0, `iAMRSS`=1, `AMRSS in:name`=5) ⇒ `G36-5` |
| **Vietnam** | — | [`ngoc220700-vietnam/bmx-support-hub`](https://github.com/ngoc220700-vietnam/bmx-support-hub) (⛔ sin licencia, **push el día del pase**): soporte de instrumento bioMérieux **con CLSI/EUCAST** |
| **Corea del Sur** | **AI Basic Act en vigor desde enero de 2026**: deberes de gestión de riesgo sobre sistemas de alto impacto, sanidad incluida | — |
| **Singapur** | Actualización de guía **2026**: **asigna responsabilidad** más que aprobar productos | — |

🔴 **El hueco que esta región define, y es el más caro del plano en términos de oportunidad:**
**China declara 13 redes nacionales y la literatura de su propia revisión dice que persisten brechas
en estandarización metodológica e integración intersectorial.** ⇒ **Trece redes que no comparan igual
no son trece fuentes: son trece dialectos.** **La armonización de interpretación entre redes es un
encargo de integración puro**, y es exactamente lo que `msberends/AMR` resuelve técnicamente
(CLSI **y** EUCAST **y** ECOFFs en un motor) **sin que nadie en la región lo haya empaquetado.**

⚠️ **`i-AMRSS` es el caso declarado del pase:** una plataforma **descrita como abierta**, con **+100
sitios centinela**, que **no pude localizar**. No afirmo que no exista; afirmo que **tres consultas
no la encontraron** y que **un encargo indio no se puede presupuestar sobre esta fila** (`G36-5`).

**Contexto de IA sanitaria:** HIMSS (200 respuestas, 13 mercados) ⇒ **46 %** inició programas de IA en
los últimos 12 meses y **67 %** cita el **coste** como obstáculo principal; **sólo ~30 % de las
pruebas de concepto llegan a producción clínica**; IDC ⇒ **75 %** de los proveedores de Asia-Pacífico
dice que la IA agéntica rinde más que la generativa.
#### Censo c37 (2026-12-15) — el plano de la **ODONTOLOGÍA**: **la única región que mete la odontología DENTRO del stack nacional, y la que aporta la mejor base MIT desplegable**

🥇 **El movimiento regulatorio es el CONTRARIO al de North America y LATAM.** La **National Dental
Commission** de India emitió el **2026-11-13** un aviso instando a profesionales e instalaciones
dentales a **registrarse en ABDM**, señalando el portal de ABDM como sitio designado para **HPR**
(profesionales) y **HFR** (instalaciones). ⇒ **Donde EEUU excluyó lo dental de la certificación y
Brasil lo excluyó de la RDC 15/2012, India lo está ARRASTRANDO HACIA DENTRO de la red
interoperable nacional.** 📌 **Misma pregunta, cuarta respuesta distinta: ése es el hallazgo regional
del pase.**

🥇 **Y la región aporta la base permisiva más fuerte del brazo de gestión:**
**`abinauv/dental-erp`** (**62★, MIT verificado 1.073 B → 1.020 B, push 2026-12-14**), gestión
hospitalaria dental **escrita para India** con **facturación GST** — afiliación **documentada dentro
del repo** (el GST es un impuesto indio; no se infiere del perfil del dueño, que `gh api users/{login}`
no deja leer). **Ya se declara «AI-powered»** ⇒ **es el punto de partida por defecto para un encargo
dental en APAC, y no hay equivalente MIT en ninguna otra región.**

**Despliegue comercial, fechado:** **ScanO** declaraba **1.000 clínicas y centros dentales** asociados
en **febrero de 2026**; **Laxmi Dental** (Bombay) lanzó **i Scope360**, ecosistema conectado de
monitorización dental remota (alineadores, evaluación de salud oral, videoconsulta); la **Indian Dental
Association** opera **TeleDent**, con flujo *imagen escaneada ⇒ informe de IA ⇒ verificación por agente
de cuidados ⇒ videoconsulta con dentista*. **El motor del caso de uso es el acceso rural**, no la
eficiencia de consulta: una revisión de 2026 lo nombra como la limitación central.

🔴 **Hueco declarado y NO medido: China (NMPA) y Japón (PMDA/厚生労働省) no devolvieron NADA sobre
aprobación o regulación de IA dental en este pase** (`G37-4`). **El plano de iData describe APAC como
un mosaico de ecosistemas digitales distintos que obliga a comprobar autorizaciones mercado por
mercado, y esta sección NO puede presupuestar un encargo chino ni japonés.** Se declara el desierto en
vez de dejarlo en silencio.

1. 🥇 **`dental-erp` + el mandato ABDM es la combinación más limpia del pase:** base MIT viva **y** una
   obligación de registro nacional fechada hace cinco semanas.
2. **El comprador es la cadena, no la consulta suelta** (ScanO 1.000 clínicas, Laxmi) ⇒ **el canal es
   B2B2C de red dental.**
3. ⚠️ **Lo que NO se puede prometer:** nada en China ni Japón (`G37-4`), ni ubicar por perfil del dueño
   ningún repo (`gh api users/{login}` **DENEGADO**, como en `financial` 40).

#### Dermatología (`c38`, 2026-12-15) — 🥇 **la región que RECHAZA el dataset público, y con ello pone condición a una ley de esta flota**

**China queda bien cubierta y `G37-4` se cierra PARCIALMENTE.** `c37` registró **cero resultados** sobre
IA dental para NMPA y PMDA; en dermatología **China sí responde** (Japón e India no — ver hueco).

- **Vía regulatoria:** la IA diagnóstica necesita **registro NMPA** cuando el uso previsto incluye
  diagnóstico, recomendación de tratamiento, monitorización o pronóstico, con clasificación según riesgo
  e indicación reclamados. **Primer documento de registro de software de dispositivo médico en 2015**,
  actualizado en **2022** con un programa de salud digital. 🔴 **China NO tiene ley unificada de IA
  sanitaria.**
- **Señal de viabilidad comercial, que es lo que distingue a esta región:** una directiva regional
  **vinculó dispositivos médicos de IA innovadores al PAGO POR SEGURO MÉDICO**, y Lianying Intelligence
  obtuvo **certificado Clase III** y entró en el **«canal verde»** de la NMPA para IA multimodal
  compleja de TC de tórax. ⇒ **APAC es la única región de este plano con una vía explícita de
  REEMBOLSO, que es lo que convierte una autorización en un negocio.**

🥇🥇 **EL HALLAZGO QUE PONE CONDICIÓN A `H-F`.** Una revisión de 2025 sobre IA dermatológica china
declara que revisó estudios con **datasets CLÍNICOS** y comparó IA contra dermatólogos **porque los
datasets públicos pueden no representar los escenarios clínicos de China**. ⇒ 📌 **`38-P1` midió que
9 de 10 repos de cabeza NACEN de dataset público. Esta región dice EXPLÍCITAMENTE que no los usa.**
**La ley `H-F` («el código nace del dataset público») tiene una condición de contorno regional: vale
donde el dataset público REPRESENTA a la población local, y se rompe donde no.** **Es la primera vez
que esta KB le pone un límite geográfico a `H-F` en vez de un número.**

**Y el límite clínico, dicho por la propia revisión:** la IA da resultados comparables a expertos pero
**no puede sustituir al dermatólogo**, por límites de generalización e interpretabilidad. La misma
revisión señala la **infrarrepresentación de Fitzpatrick V–VI** en los datasets públicos (segundo nivel
de la convergencia documentada en el bloque EMEA).

🪦 **Hueco (`G38-2`, heredero parcial de `G37-4`): JAPÓN (PMDA) e INDIA siguen sin resultado** sobre
IA dermatológica, y **no se localizó comparativa regional APAC** de reglas de IA para cáncer de piel.
**China cierra; Japón e India NO. Un encargo japonés o indio no se presupuesta con esta sección.**

#### `c39` — plano de la **AUDIOLOGÍA**: APAC es **el mercado**, y es la única región donde la adopción de IA se describe como **dirigida por política, no por autonomía clínica**

**China.** Un estudio cualitativo (Springer, **abril de 2026**) sobre la percepción de los audiólogos
chinos ante la IA sostiene que **la transformación digital impulsada por política puede llevar la
adopción de IA por una trayectoria distinta a la occidental, donde el audiólogo goza de mayor
autonomía.** 📌 **Es el único dato de este plano, en cualquier región, que habla del MECANISMO de
adopción y no de su volumen** — y tiene consecuencia comercial directa: **en China el comprador del
agente no es el clínico, es el programa.** El **China Hearing Health Congress de 2026** se centró en
innovación dirigida por IA **y estándares de industria**, con programa sobre **cribado, diagnóstico y
rehabilitación auditiva**; la siguiente edición está anunciada para **abril de 2027 en Shanghái**.

**India.** Una revisión narrativa de 2026 en el *Indian Journal of Otolaryngology* describe
herramientas de cribado y diagnóstico potenciadas por IA **y nombra las barreras: calidad del dato,
interpretabilidad del modelo, obstáculos regulatorios y sesgo/privacidad.** La restricción estructural
es de **plantilla**: un informe de mercado señala que **en países como India y Brasil la ratio de
audiólogos por habitante está por debajo del estándar global recomendado.** 🥇 **Y eso hace de la
audiología el PRIMER plano de esta KB en el que el mismo cuello de botella —falta de profesional— se
documenta en TRES regiones a la vez (NA vía GAO, APAC e India/Brasil vía mercado, LATAM vía SUS):
la escasez de audiólogo es el hecho más reproducido del plano y es el caso de negocio.**

**Mercado — la dirección, no el punto.** Previsiones del sector sitúan **APAC como la región de mayor
crecimiento** en audífonos, con **China e India como probables líderes** y un **CAGR citado del 8,5 %**,
dentro de un mercado global proyectado a **15,3 mil millones USD para 2031** con *«AI-enabled devices,
OTC access and Asia-Pacific growth»* como motores declarados. 🔴 **Todas estas cifras son de
proveedores de informes de mercado (Fortune Business Insights, Grand View, GlobeNewswire). NINGUNA
viene de un supervisor declarando marco muestral — el MONOCULTIVO DE EVIDENCIA que `financial` 40
documentó se reproduce aquí y se declara en la propuesta.** Lanzamientos de 2026 citados: **Starkey
Omega AI+** y **Sonova Phonak Audéo EON**; **Hearzap** completó la adquisición del negocio indio de
audífonos de **Amplifon**.

**Substrato abierto atribuible a APAC:** no se pudo atribuir **ningún** repo del censo a APAC por
afiliación documentada dentro del repo. 🔴 **Y la causa es instrumental, no de ausencia:
`gh api users/{login}` está DENEGADO (`39-P13`, tercer pase) ⇒ la atribución regional sólo puede
apoyarse en lo que el repo declara de sí mismo, y los repos pequeños no declaran afiliación.**
Candidatos on-plane con pista textual pero **SIN prueba**, publicados como NO ATRIBUIDOS:
[Rumeshandcoke/sohum-dashboard-v1](https://github.com/Rumeshandcoke/sohum-dashboard-v1) (*Sohum
hearing screening dashboard* — **SOHUM es un dispositivo indio de cribado auditivo neonatal, pero el
repo no lo declara**) y
[2k25adityasharma/SONIQX_Ai](https://github.com/2k25adityasharma/SONIQX_Ai) (cribado tonal digital).

🪦 **Hueco declarado (`G39-4`, heredero de `G38-2`): NO se localizó norma de la NMPA china ni de la
CDSCO/India específica de dispositivo auditivo con IA, ni programa nacional de cribado neonatal
auditivo de ninguno de los dos países, ni nada de JAPÓN (PMDA).** **China cierra por congreso y
estudio de adopción, NO por norma.** **Un encargo japonés no se puede presupuestar con esta sección y
se dice: es el TERCER plano consecutivo en que Japón sale vacío.**



#### Pase 2026-12-16 (c40) — diálisis: **la región con MÁS diálisis del mundo y el registro más profundo**

🥇 **`G39-4` se corrige en su parte japonesa: JAPÓN, vacío en tres planos consecutivos, entra con el
instrumento más sólido de este pase.** El **JSDT Renal Data Registry** (Japanese Society for Dialysis
Therapy) publica censo anual:

| dato | valor | año |
|---|---|---|
| Pacientes en diálisis | **343.508** | cierre de 2023 |
| Prevalencia | **2.762,4 por millón de habitantes** | cierre de 2023 |
| Tendencia | **primer DESCENSO de la serie histórica** (el informe de 2022 registró la primera caída; 2021 estaba en 2.786 pmp) | 2022-2023 |
| Enfermedad primaria dominante | **nefropatía diabética, 39,5 %** | prevalentes |
| Hemodiafiltración | **191.492 pacientes = 55,1 % del total** | cierre de 2022 |

⇒ 🥇 **Japón es el único sitio del mundo donde la HDF es ya la modalidad MAYORITARIA (55,1 %)**, frente
al 7,1 % de Brasil y al 11 % de DP europea. 📌 **Un producto de diálisis diseñado contra el supuesto
«hemodiálisis convencional» no encaja en el mayor mercado por prevalencia de APAC.** 🔴 **No se
localizaron cifras JSDT de 2024-2026: el dato más reciente es de cierre de 2023 y se cita con su año.**

**Regulación: un mosaico, y así lo llaman las propias fuentes del sector.**
- **China:** la IA sanitaria cae bajo una pila de leyes —**PIPL, Ley de Ciberseguridad, Ley de Seguridad
  de Datos**— más reglas específicas de IA generativa, síntesis profunda y producto sanitario, con
  **localización de datos, responsabilidad algorítmica y registro de sistemas de alto riesgo**.
- **India:** la **DPDP Act** entró en vigor en 2025 con despliegue por fases; **Ayushman Bharat Digital
  Mission** e **IndiaAI** son la base, y un informe sectorial identifica **tres huecos: datos sanitarios
  listos para IA, regulación por ciclo de vida, y mecanismos de compra y reembolso**. La penetración de
  EMR sigue por detrás de EE. UU. y Reino Unido.
- **Corea del Sur:** estrategia nacional para escalar IA en todo el sistema sanitario.
- **Región:** la demanda de pacientes y clínicos es alta pero **la infraestructura de seguridad y
  rendición de cuentas no está completa**, y en jurisdicciones ambiguas **el miedo a la
  responsabilidad** es la barrera principal (Roche, septiembre de 2026).

🔴 **Monocultivo de evidencia, declarado: salvo el JSDT y las leyes nombradas, el resto de esta sección
es consultoría y despacho (KPMG, Hogan Lovells, Bain, Roche). No es razón para descartarlo; es razón
para decirlo en la propuesta.** 🔴 **Y no se localizó NINGÚN instrumento APAC específico de IA en
diálisis: ni NMPA ni CDSCO con norma dedicada. Hueco declarado.**

**Código on-plane atribuible a APAC por organización documentada:**
[`virtual-labs/exp-haemodialysis-machine-coep`](https://github.com/virtual-labs/exp-haemodialysis-machine-coep)
— **AGPL-3.0**, 0★, **laboratorio virtual de máquina de hemodiálisis** del **College of Engineering
Pune** dentro de *Virtual Labs* (iniciativa del Ministerio de Educación de India). ⚠️ **Push 2022-05-04:
existe y está atribuido, pero no está vivo.** Por idioma (no por organización) el plano suma además
`jjoehimself/Dialysis-Scheduler` (MIT, 4★, chino simplificado), `rtangy/Hemodialysis` (4★, interfaz de
*upper computer* de máquina de hemodiálisis), `liangRXdev/kdigo-aki-stage` (2★, chino tradicional) y
`tommy880422/dialysis-fluid-monitor` (1★, push **2026-12-15**).


#### Pase 2026-12-16 (c41) — plano de la **RADIOTERAPIA**: la región que tiene el DÉFICIT de máquina Y el repo líder del mundo

**El déficit, con denominador visible.** Un análisis de *The Lancet Oncology* (2023) estima que
Asia-Pacífico tiene **sólo el 43,9 % de las máquinas de megavoltaje que necesita**, con un rango de
**9,9–40,5 % en países de renta media-baja frente al 67,9 % en los de renta alta**. Un preprint que
usa una exportación **IAEA DIRAC de octubre de 2026** sitúa a **Asia Oriental y el Pacífico en el
44 % del déficit mundial** y al **Sur de Asia en el 18 %**, con **China e India solas en el 45 %**
(1,1 y 0,6 millones de pacientes/año), y clasifica a **Reino Unido, China y Japón como
"capacity-constrained"**: centros bien distribuidos pero sin capacidad suficiente.
⚠️ **El preprint es arXiv sin revisión por pares y se declara como tal.** Proyección IAEA a 2035 para
países de renta baja y media: **12.600 máquinas de megavoltaje**, más **30.000 oncólogos
radioterápicos, 22.000+ físicos médicos y casi 80.000 técnicos**.

**Regulación medida — y APAC gana el instrumento MÁS CONCRETO del pase:**

| país | instrumento | fecha | qué dice |
|---|---|---|---|
| **Japón** | **Aprobación Clase III (PMDA + aprobación ministerial) a `RatoAI` de AiRato**, software de soporte a la **planificación de tratamiento** de radioterapia | **2026-06-24** | 🥇 **La propia empresa se declara la PRIMERA startup japonesa con Clase III para un SaMD.** `dlinrt.eu` registra con la MISMA fecha una aprobación Clase III de auto-contorneo basado en RM |
| **China** | **GB/T 47941.1-2026**, primera **norma nacional** de dispositivos médicos con IA | 2026 | La NMPA aprobó más dispositivos Clase III con IA este año, **pero los ejemplos citados son patología, endoscopia y navegación quirúrgica — NO contorneo** |
| **China** | Reglas NMPA que **distinguen el software de contorneo CON IA del que no la usa** | — | distinción regulatoria explícita del artefacto de este plano |
| **India** | **CDSCO, Guidance Document on Medical Device Software (final)**, cubre software con IA | **2026-07-21** | 🔴 **NO se localizó ninguna autorización específica de auto-contorneo** |

**Código con afiliación DOCUMENTADA — 374★ en UN SOLO repo, y es el mayor del plano entero:**

| repo | ★ | licencia (verificada por bytes) | afiliación DOCUMENTADA |
|---|---|---|---|
| [pymedphys/pymedphys](https://github.com/pymedphys/pymedphys) | **374★** | **Apache-2.0** (`LICENSE`, 11.357 B) · push **2026-12-15** | **Riverina Cancer Care Centre** ×3 y **University of New** (South Wales/Newcastle) ×2 en `README.rst` |

🥇🥇 **APAC posee el repo más grande del plano y es el que mata la hipótesis de este pase por sí
solo** (ver `41-P7` en `intel/trends.md`): **un 27,7 % de toda la masa de ★ con afiliación
documentada está en una región que NO fabrica el acelerador.** 📌 **Y la ironía es medible y
vendible: la región con el 44 % del déficit mundial de máquinas publica la librería de física médica
de referencia del mundo. El déficit de HARDWARE y la abundancia de SOFTWARE coexisten en la misma
región — son presupuestos distintos, y confundirlos es el error de encuadre más caro de este plano.**

🔴 **G41-3 — `didymo/OnkoDICOM` (74★, LGPL-2.1, push 2026-12-14) es notoriamente australiano, pero su
README NO declara afiliación y `gh api users/{login}` sigue denegado ⇒ NO se le asigna región.**
Esta celda **decide el veredicto de `41-P7`** (72,0 % con la regla de documentación, 68,3 % sin ella)
y por eso se escribe en vez de callarse.

#### 🆕 `c43-M-APAC` — el plano de la **FUNCIÓN RESPIRATORIA**: la región gana el plano EN CÓDIGO y lo gana con una licencia que no se puede usar

| dato | cifra | fuente |
|---|---|---|
| Corea del Sur | **Ley Marco de IA en vigor desde enero de 2026**: deberes de gestión de riesgo sobre sistemas de alto impacto, sanidad incluida | análisis jurídico 2026 |
| Singapur | actualización 2026 de las **Guías de IA en Sanidad**, centrada en **asignar responsabilidad** más que en aprobar productos | síntesis Roche |
| China | codificación en curso de IA médica, privacidad de datos y responsabilidad de plataforma | Hogan Lovells, *LSHC Horizons 2026* |
| adopción | **46 %** de las organizaciones arrancaron su programa **en los últimos 12 meses**; coste como barrera principal (**67 %**) | HIMSS APAC 2026, 200 respuestas en 13 mercados |
| expectativa agéntica | **75 %** de los proveedores esperan más productividad de la IA agéntica que de la generativa sola | IDC, febrero de 2026 |
| 🔴 realidad del despliegue | **sólo ~30 %** de las pruebas de concepto de IA sanitaria en APAC llegan a producción clínica | síntesis Roche |

🥇🥇 **APAC gana el plano en código y no está cerca.** El activo agéntico más avanzado que existe es
[`yudaleng/SpiroLLM`](https://github.com/yudaleng/SpiroLLM) — **18★, push 2026-04-21**, un LLM afinado
para leer series temporales de **espirograma** y redactar informe de EPOC, con validación clínica y
afiliación **DOCUMENTADA EN EL PROPIO README**: *Xidian University*, *Tianjin University of Technology*,
*Second Hospital of Tianjin Medical University* y *Chinese PLA General Hospital*. A su lado,
[`wangzlab/COPD_multiomics`](https://github.com/wangzlab/COPD_multiomics) (35★) es el mayor repo de
cohorte del plano (afiliación **no documentada** en el repo ⇒ no se afirma región para él).

🔴 **Y la región gana con una licencia que no se puede usar: `SpiroLLM` es CC BY-NC-SA 4.0** —la API de
GitHub dice `NOASSERTION`— **y la cláusula NO COMERCIAL lo excluye de cualquier entrega de cliente.**
⇒ **El mejor activo del plano existe, está vivo, está validado y es legalmente inincorporable.**

🥇 **El segundo hecho de la región, y reordena una tesis de la flota: el ÚNICO fabricante del mundo con
código abierto a su alrededor es CONTEC (Qinhuangdao, China)**, el de gama baja —
[`Navneet2103/sp10-spirometer-sdk`](https://github.com/Navneet2103/sp10-spirometer-sdk) (2★),
[`tikhonp/contec-spirometer-ios-app`](https://github.com/tikhonp/contec-spirometer-ios-app) (1★),
[`MartinRaSt/Spirometer_Contec_SP80B`](https://github.com/MartinRaSt/Spirometer_Contec_SP80B) (push
**2026-12-12**), **los tres vivos** en un plano donde sólo el 10 % de la masa lo está.
📌 **Lo que predice dónde aparece código de dispositivo no es la sede del fabricante ni su parque
instalado: es el PRECIO DEL APARATO.** Un SP10 cabe en el presupuesto de un aficionado; un COSMED Omnia
no. ⇒ **Para un piloto de captura de señal, el banco de pruebas es un Contec.**

🥇 **Opportunities — el hueco de la región es el PASO A PRODUCCIÓN, no el modelo.** Con el 46 % de los
programas arrancados en 12 meses, el 67 % citando coste y **sólo el 30 % de las PoC llegando a
producción**, lo que falta no es un modelo mejor: es el andamiaje de validación, trazabilidad y coste
por estudio que convierte una PoC en servicio. **Y la pieza que lo bloquea está identificada: el único
LLM del dominio es NC**, así que el encargo incluye escribir el sustituto permisivo, y por eso se
escribe en vez de callarse.

#### Pase `c42` (2026-12-16) — plano de la **ANESTESIA / CUIDADO PERIOPERATORIO**

**La región se lleva la NORMA DE DISPOSITIVO con IA, y es la única que ya la tiene escrita como norma técnica nacional.**

- 🥇 **China publicó el 30 de julio la `GB/T 47941.1-2026`, su primera norma nacional de productos
  sanitarios con IA**, y la **NMPA** sacó borrador de puntos de inspección para esos productos; el
  **TC260** abrió el 7 de julio de 2026 convocatoria de guía de seguridad de IA sectorial que cubre
  sanidad. ⇒ **Es el único sitio del mundo donde un encargo puede apuntar a un número de norma
  nacional de IA sanitaria, no a una guía.**
- **Japón** sigue tratando la IA clínica como **software como producto sanitario bajo la Ley PMD**;
  en 2026 la **PMDA** publicó borrador sobre productos sanitarios de **IA generativa** y el Gabinete
  adoptó un nuevo **Plan Básico de IA**, con la Ley de Promoción de IA de 2025 como marco de
  principios.
- **India:** la **CDSCO** publica en julio de 2026 la guía final de **software como producto sanitario
  bajo MDR-2017**, que **formaliza un protocolo de cambio de algoritmo** para IA/ML — la pieza que más
  falta en el resto del mundo. El **MoHFW** lanzó **SAHI** (marco de gobernanza y hoja de ruta
  nacional) y **BODH** (plataforma de *benchmarking* para probar soluciones de IA antes de desplegarlas).
- **Singapur** va por derecho blando: **MOH y HSA publicaron AIHGle 2.0 el 10 de marzo de 2026**,
  repartiendo deberes entre desarrollador, institución y clínico a lo largo del ciclo de vida.
  **Corea del Sur y Vietnam son las excepciones de la región con ley específica de IA en 2026.**

**Código on-plane de la región:** [`vitaldb/tivatci`](https://github.com/vitaldb/tivatci) (2★, **MIT**,
PK/PD y TCI con **modelo de Schnider para propofol**, `pip install tivatci`),
[`HyeonhoonLee/AIVE`](https://github.com/HyeonhoonLee/AIVE) (4★, aprendizaje por refuerzo para
ventilación, con artículo publicado), [`YOUDIANxiaoshai/shuwen_cmekg`](https://github.com/YOUDIANxiaoshai/shuwen_cmekg)
(3★, asistente de recogida preanestésica) y
[`pbcn2/2023-HW-SYSU_ISE-PID-control-in-blood-pressure-control-in-anesthesia-process`](https://github.com/pbcn2/2023-HW-SYSU_ISE-PID-control-in-blood-pressure-control-in-anesthesia-process)
(2★, GPL-3.0, **la única afiliación documentada de la región: `SYSU` = Universidad Sun Yat-sen, en el
propio nombre del repo**).

🔴 **Y aquí la regla de documentación cuesta una celda real, y se dice en vez de maquillarse:
`vitaldb` es públicamente el proyecto de datos perioperatorios del Hospital Universitario Nacional de
Seúl, pero su repositorio NO declara afiliación y `gh api users/{login}` lleva SEIS pases denegado**
(`42-P10`). ⇒ **Queda SIN UBICAR en la aritmética regional, pese a ser el activo PK/PD más limpio del
plano.** **Es el coste de la regla, pagado a la vista.**

#### Pase 2026-12-16 (c44) — plano de la **DEGLUCIÓN**: 🥇🥇🥇 **APAC gana el plano en sustancia, y lo gana un PROVEEDOR DE COMIDA, no una universidad ni un organismo de norma**

**Los DOS activos más importantes del plano son del mismo actor de Hong Kong, y la afiliación está
DOCUMENTADA dentro del repo** (no inferida del handle, que `gh api users/{login}` sigue sin permitir
comprobar — `44-P11`, octavo pase):

| activo | licencia (bytes) | qué es |
|---|---|---|
| [`rayc0/iddsi-open`](https://github.com/rayc0/iddsi-open) | **Apache-2.0** (10.374 B; la API decía `NOASSERTION`) | Clasificación de nivel IDDSI desde foto, **con los pesos y el dataset RETENIDOS a propósito** y el fracaso publicado: **33 % de infraclasificación peligrosa, κ = 0,1062, acuerdo entre jueces 31,0 % sobre n = 575** |
| [`rayc0/dysphagia-knowledge-hub`](https://github.com/rayc0/dysphagia-knowledge-hub) | **CC-BY-4.0** (18.657 B) | Guía multilingüe de disfagia e IDDSI **más el 護食標準 de Hong Kong**. Afiliación: **CareEZ / Editorial Team Limited (華瓏有限公司), proveedor de comidas de textura modificada con sede en Hong Kong** |

📌 **Lectura que esta KB no había podido hacer antes: en este plano el sustrato abierto no lo produce ni la
academia ni el regulador, sino la EMPRESA QUE SIRVE LA COMIDA.** Es coherente con el plano —el nivel IDDSI
es una propiedad del PLATO— y es la contraparte exacta de `openIDL` en seguros (patrocinio institucional
sin sustrato vivo).

**Y la capa de plataforma también es APAC, documentada:**
[`IanHead/CareLibre`](https://github.com/IanHead/CareLibre) — **AGPL-3.0** (34.523 B), push **2026-11-27**,
*«open-source care management platform for **Australian disability (NDIS) and aged care** providers»* en la
primera línea del README.

**Regulación medida:**
- **Singapur:** el **MOH y la HSA publicaron la versión 2.0 de las *AI in Healthcare Guidelines* en marzo
  de 2026**, actualizando las de 2021. **Reparte responsabilidad entre desarrollador, organización que
  despliega y profesional sanitario, y cubre todo el ciclo de vida** — un análisis lo resume como
  «menos aprobar productos y más asignar responsabilidad».
- **Corea del Sur:** descrita como **la primera ley autónoma del mundo para productos médicos digitales**.
- **Japón:** la *Next-Generation Medical Infrastructure Act* (2023) facilita el uso de datos de salud para
  IA diagnóstica, y en **agosto de 2026 el Ministerio de Salud seleccionó seis consorcios** para acelerar la
  comercialización de productos sanitarios con IA (enfermedad cerebral, cáncer, cardiovascular).
- **Adopción:** una encuesta de 2026 en nueve mercados reporta que **cerca del 70 % de los consumidores usó
  IA generativa para entender mejor un diagnóstico o un plan de tratamiento**.

🔴 **HUECO DECLARADO, Y ES EL MÁS CARO DEL PASE:** **Japón es la sociedad más envejecida del mundo y el
嚥下 (deglución) es materia clínica mayor allí**, pero **los cuatro repos de segmentación deglutoria más
completos del censo (`tsukagoshi56/*`, empujados los cuatro en 48 h de marzo de 2026) NO declaran
afiliación en el repo**, y con `gh api users/{login}` denegado **NO se les asigna región**. ⇒ **El activo
de investigación más completo del plano queda SIN UBICAR, y es el coste de la regla, pagado a la vista.**

#### Pase 2026-12-18 (`c45`) — plano de la **HERIDA CRÓNICA**: la región pone **los dos únicos activos permisivos y vivos** del plano, y es la única con ley de IA ya en vigor

**Substrato colocado por afiliación DOCUMENTADA** (`users/{login}` denegado, noveno pase):
- [`seihyoung/dfuc2024`](https://github.com/seihyoung/dfuc2024) (**Apache-2.0**, 7★) — **DFUC 2024**,
  segmentación de instancias auto-supervisada. Autoría coreana.
- [`subbareddy248/WSNET`](https://github.com/subbareddy248/WSNET) (**MIT**, 7★, push 2025-11-26) —
  *Wound Image Segmentation*.
- [`SyueFa/H.E.R.A.`](https://github.com/SyueFa/H.E.R.A.) (**MIT**, 16★, push 2026-11-04) — el activo
  permisivo **más grande y más vivo** del plano entero.
- [`JH-Kxx/Ulcer-Prevention-AI-System`](https://github.com/JH-Kxx/Ulcer-Prevention-AI-System) (**MIT**, 2★).
- [`Lil-Jie/Wound-Detection-App-NUSRI`](https://github.com/Lil-Jie/Wound-Detection-App-NUSRI) (6★) —
  **NUS Research Institute** (Singapur/Suzhou), muerto 2021-06-10.
- Co-sillas del DFU Challenge: **National Tsing Hua, Yang Ming Chiao Tung (Taiwán), Sogang (Corea)**.

📌 **APAC aporta `P45-1` entero en su capa de modelo: las DOS piezas de segmentación permisivas del patrón
(`WSNET` y `dfuc2024`) son de esta región, y la arquitectura permisiva de mayor tracción también.**
**Norteamérica aporta el campo normalizado y el operador; EMEA el patrón de oro; APAC el CÓDIGO.**

**Regulación — la región que ya tiene ley, no borrador (según se informa):**
- **Corea del Sur: la *AI Basic Act* entró en vigor en enero de 2026**, con obligaciones de gestión de
  riesgo para sistemas de **alto impacto, la sanidad incluida**. **Es la norma de IA sanitaria más
  avanzada en vigor de las cuatro regiones de esta KB.**
- **Singapur** actualizó sus guías de IA sanitaria con foco en **quién responde**, no en aprobar producto
  por producto — y tiene **cribado nacional de radiografía de tórax con IA** y **HealthHub AI**.
- **China** endurece reglas de IA médica, privacidad y responsabilidad de plataforma.
- Hogan Lovells describe el conjunto como un **mosaico de reglas en evolución rápida**.

**Adopción:** **46 %** de 200 clínicos y directivos de 13 mercados dicen que su organización **arrancó
programas de adopción en los últimos 12 meses** (HIMSS), y **el 67 % señala el COSTE como barrera
principal**. **El 75 % de los proveedores de Asia/Pacífico espera más productividad de la IA agéntica que
de la generativa sola** (IDC), pero **sólo ~30 % de las PoC llegan a producción clínica**.

**Oportunidad:** es la región donde `P45-1` se monta **sin escribir modelo**, porque el modelo ya es local y
permisivo; el entregable es **la capa de juicio + el enchufe al expediente**. Y el **régimen coreano de
alto impacto** convierte la **incertidumbre calibrada** del paso 2 del patrón (predicción conforme) de
adorno técnico en **argumento de gestión de riesgo exigible**.
🔴 **Hueco declarado:** no hay en este plano ni un activo colocable de **India, Japón, Australia ni
Indonesia**, pese a ser los mayores estates de salud digital de la región en pases previos de esta KB.


#### Pase 2026-12-19 (`c46`) — plano de la **INCONTINENCIA**: 🥇 **la región aporta la ÚNICA integración producto-plataforma del plano (pañal inteligente) y el ÚNICO campo de continencia dentro de una plataforma viva**

**Masa regional:** ~14★ (`kegel-reminder` 6 + `HSoo0620` 2 + `bladder-diary` 2 + `CareLink-AI` 1 + resto 0)
⇒ **menos del 2 % de la masa estricta**, pero con los dos activos más distintivos del plano.

🥇 **EL PRODUCTO FÍSICO ENTRA EN EL SOFTWARE, Y SÓLO AQUÍ.**
[`086635/CareLink-AI`](https://github.com/086635/CareLink-AI) (**MIT**, 1★, 2026-12-11) integra
**pañal inteligente + IoT + Huawei Cloud** para cuidado de incontinencia en mayores. En Norteamérica y
Europa el absorbente aparece **sólo como inventario** (`human-essentials`) o como **línea de cobertura**
(`UrologicalSupplies.cql`); **aquí aparece como SENSOR.** 📌 **Es el único punto del plano donde el
dispositivo y el registro clínico están en el mismo repo.**

🥇 **Y EL ÚNICO CAMPO DE CONTINENCIA DENTRO DE UNA PLATAFORMA VERTICAL VIVA TAMBIÉN ES DE AQUÍ:**
[`ohcnetwork/care`](https://github.com/ohcnetwork/care) (**MIT**, 434★, push de ayer, *Digital Public Good*,
nacida en India) lleva **`bladder_drainage` como campo de la RONDA DIARIA de enfermería**
(`care/facility/migrations/0456_dailyround_appetite_dailyround_bladder_drainage_and_more.py`).
**OpenMRS core, bahmnicore, Medplum, OpenELIS, Frappe Health y openIMIS: 0 y 0.** OpenEMR lo tiene, pero en
la **anamnesis**, no en el cuidado. ⇒ 📌 **Para un encargo de residencia o de hospitalización domiciliaria,
CARE es el punto de partida —y además es MIT, así que el módulo no contamina el entregable.**

**El canal de consumo de la región es chino y está sin licenciar:**
[`num-scope/kegel-reminder`](https://github.com/num-scope/kegel-reminder) (**Apache-2.0**, 6★),
[`Renee36/kegel-training-app`](https://github.com/Renee36/kegel-training-app) (sin licencia),
[`ZerodLee/kegel-timer`](https://github.com/ZerodLee/kegel-timer) (MIT), más diarios miccionales infantiles
en chino (`yararainbow/enuresis-tracker`, `neurosurgerylijinwei/voiding-diary`). **Corea aporta diarios
(`younjungpark/bladder-diary`, Apache-2.0) y clasificación de uroflujometría (`HSoo0620`).**
⚠️ **Colocación por SUJETO y por idioma documentado dentro del repo, nunca por geografía del propietario:
`gh api users/{login}` sigue denegado (10.º pase).**

**Regulación (secundaria):** **Corea — AI Basic Act**, con obligaciones de gestión de riesgo para sistemas
de alto impacto incluida la sanidad; **Singapur** actualiza su guía en 2026 **asignando responsabilidad**
más que aprobando producto; patchwork regional en evolución rápida; **46 %** de las organizaciones APAC
arrancaron su programa de IA en los últimos 12 meses (HIMSS, 13 mercados) y **sólo ~30 %** de las PoC
llegan a producción clínica (Roche).

🔴 **Huecos declarados, por MEDICIÓN y no por silencio:** **Japón, Australia, Indonesia y Tailandia:
ningún artefacto del plano encontrado** pese a que Japón y Corea son los dos mercados con más
envejecimiento del mundo (hasta el 40 % de población ≥65 en 2050, según WEF). **India aparece sólo por
CARE, no por un activo específico de continencia.** **Y no se encontró ni un activo del plano en japonés,
coreano o indonesio** — la búsqueda en idioma de mercado se hizo en **español y portugués** (ver LATAM),
**no en los idiomas de APAC: es ausencia de MEDICIÓN y se declara como tal.**


#### Pase 2026-12-23 (`c48`) — plano de la **NUTRICIÓN CLÍNICA**: 🥇🥇🥇 **la región se lleva el INSTRUMENTO del plano entero, y los tres artefactos que importan sólo se encuentran en japonés, chino o por una ruta de fichero**

**Lo medido, y es lo mejor del pase.**

| artefacto | licencia | ★ | cómo se encontró |
|---|---|---|---|
| [`u9401066/medical-calc-mcp`](https://github.com/u9401066/medical-calc-mcp) | **Apache-2.0**, push **2026-12-21** | 5 | 🥇 `search/code` con `path:src/domain/services/calculators` — **invisible a toda búsqueda de nutrición** |
| [`komachininnii/TNTCalculatorRazor`](https://github.com/komachininnii/TNTCalculatorRazor) | **MIT** (1.073 B) | 2 | 🥇 **sólo** con `栄養管理` |
| [`G2Bent/clinical-nutrition-calculator`](https://github.com/G2Bent/clinical-nutrition-calculator) | 🔴 sin licencia | 3 | 临床营养素计算器, servicio de nutrición hospitalario |
| [`qgking/MM-CL`](https://github.com/qgking/MM-CL) | **Apache-2.0** | 18 | `sarcopenia` |

🥇 **`TNTCalculatorRazor` es el único artefacto del plano, en las cuatro regiones, que calcula la
PRESCRIPCIÓN** — energía, proteína y agua requeridas (必要エネルギー/蛋白/水分). Todo lo demás del plano
**criba** o **clasifica**; esto **prescribe**. Tiene 2★, es MIT, y **no aparece en ninguna consulta en
inglés.** Reproduce exactamente el hallazgo japonés de `c47` (la libreta de medicación).

🔴 **La deuda de lengua que `c47` dejó escrita se paga aquí y SALE AL REVÉS de como se diagnosticó.**
Medido: **`โภชนาการ` (th) = 0**, **`पोषण` (hi) = 4**, **`dinh dưỡng` (vi) = 510** — el conteo más alto de
todas las lenguas del plano, **por encima del japonés (68)**. Y sus cabezas son **listas de canales IPTV**
(`Hannstcott/SunshineTr`, 75★), una web de Mazda, y análisis de nutrición **del suelo**. La única
nutricional real es [`Fat1512/NutriTrack`](https://github.com/Fat1512/NutriTrack) (19★, Apache-2.0,
2025-10-26) y es de **consumo**. ⇒ **el vietnamita reproduce la lección del pase a escala de idioma: el
conteo más grande es el más vacío.** Coreano: `영양관리` = **3**, nada on-plane.

**Contexto de industria.** HIMSS (200 clínicos/IT/directivos en **13 mercados APAC**) reporta que el
**46 %** de las organizaciones arrancó programas de IA en el último año y que el **67 %** cita el coste
como barrera principal; IDC reporta que el **75 %** de los proveedores de APAC espera más ganancia de
productividad de la IA agéntica que de la generativa sola, mientras Roche estima que **sólo ~30 % de las
pruebas de concepto llegan a uso clínico vivo**. Regulación: la **Ley Básica de IA de Corea del Sur entró
en vigor en enero de 2026** con deberes de gestión de riesgo sobre sistemas de alto impacto, incluida la
sanidad; la actualización de 2026 de Singapur **regula quién responde, no qué producto se aprueba**.


#### Pase 2026-12-23 (`c49`) — plano de la **DESHIDRATACIÓN**: la región es la única que pone una OBLIGACIÓN CON MULTA sobre el plano, y **el sujeto no es un paciente: es un TRABAJADOR**

**Lo medido.** Japón **modificó la Ordenanza sobre Seguridad e Higiene Industrial** y la revisión **entró en
vigor el 2025-06-01**: obliga a medidas de prevención del golpe de calor cuando se trabaja de forma
prolongada **por encima de 31 °C o con WBGT ≥ 28**, **con sanciones por incumplimiento**. Obliga a **vigilar
de forma continua temperatura y WBGT**, a **tener un sistema para que el trabajador notifique síntomas** y a
**designar un responsable de notificación en cada centro**.

- 🔴 **Pero la obligación NO prescribe hidratar.** Las fuentes son explícitas: *«las medidas concretas que el
  empresario debe adoptar no están prescritas por la ley»*; la guía del MHLW habla de **acortar jornada y
  asegurar descansos**, y **ninguna fuente consultada menciona un requisito de hidratación**. ⇒ **la única
  norma con multa del plano regula el ENTORNO y el AVISO, no el líquido.**
- 🥇 **Y la región tiene, a la vez, el único activo adoptable del plano entero:**
  [`u9401066/medical-calc-mcp`](https://github.com/u9401066/medical-calc-mcp) — **Apache-2.0, 5★, push
  2026-12-23**, con `serum_osmolality.py`, `free_water_deficit.py`, `corrected_sodium.py` y `osmolar_gap.py`,
  **los cuatro con test**. También es de la región [`visnuc/clinical-calculator`](https://github.com/visnuc/clinical-calculator)
  (**MIT, 1.079 B, 1★**), fluidoterapia en hipernatremia.
- **Regulación de IA, por país:** **Corea del Sur — Ley Básica de IA en vigor desde enero de 2026**, con
  deberes de gestión de riesgo sobre sistemas de alto impacto, sanidad incluida. **Singapur** asigna
  **responsabilidad** en vez de aprobar producto. **China** codifica cada vez más IA médica, privacidad del
  dato y responsabilidad de plataforma.
- 📊 **Adopción, y la contradicción impresa sin resolver:** HIMSS APAC (200 respuestas, 13 mercados) ve que
  **46 %** arrancó programas en los últimos 12 meses y **67 %** cita el **coste** como obstáculo principal;
  IDC: **75 %** de los proveedores de Asia-Pacífico dicen que la IA agéntica rinde más que la GenAI; KPMG
  señala el **cribado nacional de radiografía de tórax de Singapur** como despliegue a escala de sistema.
  🔴 **Y Roche mide que sólo ~30 % de las pruebas de concepto de APAC llegan a uso clínico vivo.**
- 🔧 **Oportunidad:** **el encargo japonés es de SEGURIDAD LABORAL, no clínico** — vigilancia de WBGT, canal de
  aviso y registro de evidencia para el inspector. Es un comprador distinto (RR. HH. / prevención, no el
  hospital) y **la obligación ya está vigente y sancionada**, que es más de lo que ofrece ninguna otra región.

#### Pase 2026-12-24 (`c50`) — plano de la **ÚLCERA / LESIÓN POR PRESIÓN**: 🥇🥇🥇 **la región lleva 24 AÑOS con el deber pagado y es la que más código pone — todo a 0★ y casi todo SIN LICENCIA**

- 🥇🥇🥇 **Japón tiene el deber financiero más antiguo del plano que esta KB haya medido en cualquier
  industria: desde OCTUBRE DE 2002.** La tarifa recorta **50 yenes por paciente y día de hospitalización**
  salvo que se cumplan ciertas condiciones, **la primera de ellas constituir un equipo especialista en
  úlcera por presión con médicos Y enfermeras**. **El 99 % de los hospitales lo constituyó; sólo el 0,6 %
  no cumplió el criterio.** En **2006** se añade un complemento de cuidado de alto riesgo que exige un
  **gestor de úlceras por presión dedicado**.
- 🔑 **Eso convierte a Japón en el mejor contraejemplo disponible contra `H-c49`:** si el obligado
  explicase el código, **24 años de obligación con multa y un rol financiado en plantilla** deberían haber
  producido una capa rica. **Produjeron `SuyamaCorporation/braden-pressure-ulcer-risk-assessment`: 0★ y SIN
  FICHERO DE LICENCIA.** ⚠️ Las dos reglas de tarifa son **extracto de buscador vía estudios académicos**,
  no texto primario del MHLW (`3050-G5`), y **se leyeron en inglés, no en japonés** — el mismo hueco que
  `c49` declaró como `3049-G4`.
- **La región pone MÁS código del plano que ninguna otra: 5 de 13 filas de la tabla** (`JH-Kxx` MIT 2★,
  `Yinqilun` MIT 1★, `khairesachin101-Rock` MIT 1★, `FU-MedicalAI/PIID` 6★ sin licencia,
  `xj61195008` sin licencia) — **y contiene el ÚNICO adoptable del plano entero** (`JH-Kxx`).
- **Marco regulatorio de IA, medido:** **Ley Básica de IA de Corea del Sur en vigor desde enero de 2026**
  con obligaciones de gestión de riesgo para sistemas de alto impacto, salud incluida; **Singapur** actualiza
  en 2026 sus *AI in Healthcare Guidelines* **asignando responsabilidad más que aprobando producto**;
  **China** codifica IA médica, privacidad del dato y responsabilidad de plataforma. **El miedo a la
  responsabilidad aparece citado como barrera donde el marco no es claro.**
- **Adopción:** HIMSS APAC (200 encuestados, 13 mercados) — **46 % arrancó en 12 meses**, **67 % cita el
  coste** como barrera principal; IDC — **75 % de los proveedores dicen que la IA agéntica rinde más que la
  GenAI**; y sólo **~30 % de las pruebas de concepto llegan a clínica viva**.
- **Oportunidad:** **el comprador de este plano en Japón YA EXISTE Y TIENE NOMBRE: el gestor de úlceras por
  presión exigido por la tarifa de 2006.** No hay que crear el presupuesto ni convencer al clínico: hay que
  **darle el instrumento y la licencia que su código actual no tiene.**

#### Pase 2026-12-24 (`c51`) — plano de la **CAÍDA DEL PACIENTE HOSPITALIZADO**: 🔴 **la región pone NORMA, no DISPOSITIVO — y ahí muere un cuarto de `51-P10`**

- 🔴 **La predicción del sobre falló aquí y se dice:** `51-P10` asignó a APAC **el dispositivo**
  (sensor/cama). Lo medido es **una norma**: Australia (**ACSQHC**) publica *Preventing Falls and Harm from
  Falls in Older People* — **guías para hospitales de 2025, con GRADE modificado** — e integra la acción
  de prevención dentro de **Comprehensive Care, en los estándares NSQHS**. **No es dispositivo: es
  estándar de acreditación.**
- ⚠️ **`3051-G5`: de JAPÓN no se encontró NADA en este plano.** Ni tarifa, ni guía, ni consejo de calidad.
  **Es un hueco de instrumento, no una ausencia medida**, y contrasta con `c50`, donde Japón puso el deber
  más antiguo del plano de la úlcera (2002, complemento 2006). **Habría que sondear en japonés y contra el
  MHLW / Japan Council for Quality Health Care.**
- **Lo que la región sí aporta al código: la MASA de la capa agéntica, y es toda extrahospitalaria.**
  De los **6** repos de `"fall risk" agent`, **4 son APAC por afiliación inferida** (`3051-G6`), techo
  **1★**, y **ninguno sobre el paciente ingresado**: todos sobre el mayor en domicilio o residencia —
  que es, precisamente, **el plano donde puntuar el riesgo NO está desaconsejado.**
- **Contexto de adopción, y es el más agresivo de las cuatro regiones:** **IDC — 75 %** de proveedores
  sanitarios de Asia/Pacífico espera **más productividad de la IA agéntica que de la GenAI sin agentes**;
  **Bain — ~70 %** de consumidores encuestados ya usó IA para entender un diagnóstico o tratamiento;
  **HIMSS** advierte que **la ambición y la adopción han superado la preparación organizativa**, y
  **el coste** sigue citado como freno principal.
- **Regulación:** el patrón regional es **de gobernanza digital general hacia controles clínicos
  específicos de IA**; Singapur **asigna responsabilidad** y revisa sus guías de IA sanitaria; Corea del Sur
  con **Ley Básica de IA en vigor desde enero de 2026**; China codifica responsabilidad de plataforma.


#### Pase 2026-12-24 (`c52`) — plano de la **CONTENCIÓN FÍSICA / SUJECIÓN**: ✅ **la región vuelve a poner NORMA y no dispositivo (2.ª confirmación consecutiva), y es la ÚNICA que aporta una cifra de PREVALENCIA**

**Lo medido.** `52-P10` heredó de `c51` el acierto *«APAC pone la NORMA, no el DISPOSITIVO»*. ✅ **Se
confirma por segundo pase consecutivo.** Australia, otra vez, es toda la región:

- **Aged Care Act 2024 (Cth)**, en vigor desde **2025-07-01**, regula el uso de prácticas restrictivas en
  cuidado de mayores; elementos de los *Quality of Care Principles* vigentes **cesan en diciembre de 2026**.
- Posición oficial del gobierno: las prácticas restrictivas sólo como **último recurso** para prevenir daño.
- **Reporte obligatorio:** los incidentes **Prioridad 1** —que incluyen explícitamente el **uso inapropiado
  de contención**— deben comunicarse a la **ACQSC en 24 horas** desde que el proveedor tiene conocimiento.
  ⚠️ Este último dato procede de un blog de cumplimiento, **no de la norma** (`3052-G6`).

🥇 **La cifra que ninguna otra región da:** el uso de contención física afecta a **casi 1 de cada 5
residentes (19,8 %)**, **el máximo desde el 4.º trimestre de 2022-23**. Y el **Inspector-General of Aged
Care** sostiene en su propia alegación que las nuevas Reglas **no van a cambiarlo de forma significativa**.
🔑 **Es la única región del plano con DEBER + PREVALENCIA MEDIDA + CRÍTICA OFICIAL DE SU PROPIO REMEDIO.**
Para un estudio eso es más accionable que una norma sola: **hay número de partida y hay un regulador que
ya ha dicho en público que su instrumento no basta.**

⚠️ **`3052-G4` (hereda `3051-G5`): de JAPÓN no se encontró NADA en este plano, 2.º pase consecutivo.** Ni
norma, ni programa, ni repos. **Se declara como hueco medido, no como ausencia de interés:** Japón es el
sistema con mayor proporción de población mayor del mundo y **sería el mercado natural del plano**. El
siguiente intento debe ir contra fuentes del **MHLW** y la Ley del Seguro de Cuidados de Larga Duración,
en japonés.

**Código que la región pone al plano: ninguno.** La única pieza APAC del censo es
[`JuneYaooo/awesome-medical-ai`](https://github.com/JuneYaooo/awesome-medical-ai) (**CC0-1.0, 6.555 B, 45★,
push 2026-12-23**), que es **una lista curada, no un instrumento** — y se dice así en vez de contarla como
cobertura.

### LATAM
- **Convertir CFM 2.454/2026 en producto.** Es la única norma de la región que ya está **en vigor** y
  que exige artefactos concretos: clasificación de riesgo por sistema, auditoría continua y registro
  del uso de IA en el expediente. Un agente con event log por decisión **produce esa evidencia por
  construcción**. Esto no es un argumento de cumplimiento abstracto: es el filtro que decide la venta.
- **Anclar en las especificaciones RNDS.** Cuatro repos Apache-2.0 cubren identificadores, validación
  FHIR y cliente mTLS, y [Voa-Health/rnds](https://github.com/Voa-Health/rnds) **ya expone un servidor
  MCP para agentes**. Siendo honestos con el cliente en que son comunitarios y no oficiales, es la
  base más rápida de la región.
- **Desarrollo sin acreditación DATASUS.** El sandbox local de
  [Precisa-Saude/fhir-brasil](https://github.com/Precisa-Saude/fhir-brasil) permite construir y
  demostrar antes de tener certificado ICP-Brasil: destraba el arranque de un engagement brasileño.
- **Hueco de NLP clínico en español.** No se encontró ninguna librería de NLP clínico en español con
  tracción (ver gaps). Para un grupo hospitalario hispanohablante esto es trabajo a medida con
  pocos competidores.

- **(2026-11-22) Primera cifra de adopción con granularidad de país en la región.** El 18 % de los
  establecimientos de salud brasileños ya usa IA, con **25 % en la red privada frente a 11 % en la
  pública**. Cierra parcialmente el hueco (d) que el ciclo 5 dejó abierto por falta de datos
  granulares, y además orienta la venta: el comprador de LATAM con presupuesto es privado, y el
  argumento al sector público es el programa **SUS Digital**, que integra IA y salud digital en el SUS
  durante 2026. ⚠️ Cifra de informe citado en prensa sectorial; usar como dirección.
- **(2026-11-22) Advertencia de licenciamiento específica de la región.** La membresía de SNOMED
  International determina si el contenido de terminología es gratis o se paga por banda de renta del
  Banco Mundial, **y se licencia por país**. Confirmados como Miembros recientes en la región
  **Costa Rica (mayo de 2026), Belice, El Salvador y Jamaica**. **No se pudo confirmar** el estado de
  Brasil, Argentina, Uruguay, Chile, México ni Colombia: `snomed.org` no resuelve desde este entorno
  (política de red de la sesión), y las fuentes secundarias no lo cubren. **Verificar por país antes
  de presupuestar un despliegue regional de terminología** — es una partida de coste, no un trámite.
- **(2026-11-22) Marcos de telemedicina ya operativos como vía de entrada.** Brasil (CFM 2.314/2022),
  Chile (**Ley 21.541**) y México (**NOM-024-SSA3**) tienen marcos vigentes, y COFEPRIS avanza en
  regulación de software médico y dispositivos con IA. La vía de menor resistencia en la región sigue
  siendo el flujo de telemedicina, no el dispositivo diagnóstico.


- **(2026-11-25) Hueco (g) del ciclo 6 — CERRADO en lo que decide el presupuesto: Brasil y México
  NO son Miembros de SNOMED International.** La lista de Miembros de la región recoge
  **Argentina, Belice, Canadá, Chile, Costa Rica, El Salvador, Jamaica, Estados Unidos y
  Uruguay**; **Brasil, México y Colombia no aparecen**. Para Argentina, Chile y Uruguay hay
  corroboración independiente: la página de distribución publica ubicaciones de descarga como
  territorios Miembros. La consecuencia es de partida presupuestaria y es exactamente la que el
  ciclo 6 pedía cerrar primero: **en los dos mercados sanitarios más grandes de LATAM el
  contenido SNOMED CT es una licencia que se paga** (por banda de renta del Banco Mundial, una
  por país), mientras que en Argentina, Chile y Uruguay es gratuito dentro del país — aunque
  **siga requiriendo Licencia de Afiliado**. ⚠️ Fuentes secundarias: `snomed.org` **no resuelve
  desde este entorno** por la política de red de la sesión (hay que autorizar el dominio para
  verificarlo en origen), y la lista localizada muestra 9 países de la región frente a los 54
  Miembros globales que la propia organización declara, así que **puede ir por detrás**.
  Verificar por país antes de firmar un despliegue regional de terminología.
- **(2026-11-25) La adopción sube despacio y el canal real es WhatsApp.** La proporción de
  *healthtech* de la región que usa IA pasó del **14 % al 20 % entre 2022 y 2024**; un mapeo de
  la región cuenta **41 actores** con Brasil dominante y **19 de 31 proveedores verificados** con
  despliegue documentado en acceso del paciente. Y el dato de arquitectura: **muchas de esas
  herramientas de acceso del paciente corren sobre WhatsApp**. Para un engagement regional eso
  no es un detalle de canal, es un requisito de diseño desde el primer día. ⚠️ Recuentos de
  mapeos sectoriales, no auditados.
- **(2026-11-25) Los proveedores empiezan a construir en casa: la ventana de «vender producto»
  se estrecha y la de «vender capacidad» se abre.** Hapvida tiene scribe de IA **propio**, y
  Telepatía, que era proveedor de documentación, se ha movido a apoyo a la decisión clínica. Los
  fabricantes locales de historia clínica están incrustando IA en los sistemas que los
  proveedores ya usan. La lectura para Globant: en LATAM el comprador grande quiere **capacidad
  propia**, lo que favorece el encargo de construir-con-el-cliente y transferir, no la licencia
  de una plataforma cerrada.
- **(2026-11-25) Infraestructura regional de gobernanza en la que apoyarse.** La OPS está
  ayudando a los países a construir preparación —el taller de **Nicaragua de septiembre de 2026**
  priorizó su marco regulatorio y ético de IA en salud— y existe una **hoja de ruta CLIAS/IECS
  para América Latina y el Caribe (2026)** que cubre gobernanza, regulación y financiación. Son
  anclas citables para una propuesta al sector público, que es donde la norma todavía no existe.
  El Banco Mundial añade el argumento técnico que vende validación local: **los modelos
  entrenados con datos de otras regiones pueden no ajustarse al contexto local**.
- **(2026-11-25) NLP clínico en español: el hueco (c) se refina y mejora como argumento.** Hay
  activos, y medirlos explica por qué sigue abierto: [PlanTL-GOB-ES/lm-biomedical-clinical-es](https://github.com/PlanTL-GOB-ES/lm-biomedical-clinical-es)
  es Apache-2.0 con corpus de más de 1 000 M de tokens pero **sin push desde 2022-11-16** (28★/2f),
  y [lcampillos/medspaner](https://github.com/lcampillos/medspaner) está vivo pero es **GPL-3.0**
  y de 8★/1f. Lo permisivo está abandonado y lo vivo es copyleft: **para un grupo hospitalario
  hispanohablante sigue siendo trabajo a medida con pocos competidores**, y ahora se puede
  justificar con dos mediciones en lugar de con una ausencia.
- **(2026-11-25 · c8) EL HALLAZGO LATAM DEL PASE, Y ESTÁ MEDIDO DOS VECES POR VÍAS
  INDEPENDIENTES: EL CUELLO DE BOTELLA ES EL VOCABULARIO, NO LA HERRAMIENTA.** El equipo de
  OHDSI Brasil (CIDACS, simposio OHDSI 2025) nombra como su principal dificultad la **«escasez de
  vocabularios adecuados para el contexto brasileño»** y la necesidad de formación técnica. De
  forma **independiente**, el ciclo 7 de esta KB midió que **Brasil, México y Colombia no
  aparecen como Miembros de SNOMED CT** (Argentina, Chile y Uruguay sí). Dos fuentes distintas,
  dos ciclos distintos, **la misma causa raíz**: el contenido terminológico. Y la conclusión es
  accionable porque **la herramienta es gratis y la que falta no**:
  [Usagi](https://github.com/OHDSI/Usagi), [WhiteRabbit](https://github.com/OHDSI/WhiteRabbit) y
  [Perseus](https://github.com/OHDSI/Perseus) son Apache-2.0; **el mapeo pt-BR/es no existe**.
  => **El entregable con margen es el conjunto de mapeos terminológicos**, que el cliente posee,
  versiona y audita — estructuralmente idéntico a la biblioteca CQL del ciclo 6. Ver **P19**.
- **(2026-11-25 · c8) Y esto unifica el hueco (c): el NLP clínico en español y el vocabulario OMOP
  en español son el mismo hueco con dos nombres.** Re-medido hoy sin cambios:
  `biomedical spanish stars:>=10` → **2 resultados**, ambos de
  [PlanTL-GOB-ES](https://github.com/PlanTL-GOB-ES/lm-biomedical-clinical-es) (Apache-2.0, 28★/2f)
  y **sin push desde 2022-11-16**. Tercera medición consecutiva del mismo vacío. Lo que cambia
  este pase no es la cifra: es que ahora **hay un comprador identificado** para cerrarlo (el nodo
  OMOP de un hospital o ministerio hispanohablante) en lugar de un hueco abstracto.
- **(2026-11-25 · c8) La región está arrancando en este plano — lo cual es la ventana, no la
  objeción.** El **primer** Simposio OHDSI Latin America se celebró el **30-31 de julio de 2026 en
  Salvador, Brasil**, con el objetivo declarado de ≥100 asistentes; Brasil lidera (CIDACS y el
  **Hospital Israelita Albert Einstein**, que empezó en 2018 y es partner de la comunidad desde
  2022). **Chile y Argentina**: sin presencia formal localizable más allá de trabajo de tesis
  —**hueco informado, no silencio**. Comparado con APAC, que celebra simposios desde hace años y
  tiene una población nacional mapeada, **LATAM está varios años detrás en uso secundario**: el
  encargo aquí es **construir el primer nodo**, no optimizar uno existente.
- **(2026-11-25 · c8) Contexto de mercado y marco regulatorio, con la cautela debida.** IMARC
  sitúa el mercado LATAM de IA sanitaria en **0,59 B USD en 2025** con un **CAGR del 25,06 %
  (2026-2034)** ⚠️ proyección de informe comercial: dirección, no punto. En **Brasil** sigue **sin
  marco legal unificado de IA**: el uso médico corresponde al **CFM**, los sistemas como
  tecnología a **ANVISA** y **ANPD** (vía IBA). Para un nodo de uso secundario eso convierte a la
  **ANPD y la LGPD en el interlocutor principal**, no a ANVISA — un nodo de investigación no es
  dispositivo médico. Los ministerios de Argentina, Brasil, Chile y Colombia tienen iniciativas
  de fomento de IA en salud: puerta de entrada al sector público.

**[c9 · Investigación clínica] Ausencia TOTAL medida, y por primera vez con mecanismo que la explica.**
Cuatro consultas al canal de precisión — `ANVISA ensaio clinico software`, `ANVISA clinical trial
open source`, `ensaios clinicos plataforma open source`, `CDISC SDTM espanol` — devuelven
**0 repos cada una**. No es escasez: es cero. Y a diferencia de los huecos LATAM de pases
anteriores, **aquí hay una explicación causal y no un retraso regional**: ANVISA no publica un
conjunto de reglas de conformidad ejecutable con sus datos de prueba, como sí hace la FDA vía
`cdisc-open-rules`. Por la ley del oráculo refinada en este pase (*una fórmula no es un oráculo;
hace falta la clave de respuestas publicada*), **la ausencia de oferta es lo que el modelo
predice**. El trabajo no es «ponerse al día»: es que el oráculo aplicable es el global.
**Oferta:** los sponsors de la región someten a FDA y EMA, así que el entregable vendible es
sumisión conforme con CORE como juez — el mismo producto que en NA, sin penalización regional,
porque CDISC es un estándar global. El margen local está en el mapeo y en el idioma, que es el
patrón P19 de este KB (*el mapeo terminológico como producto*).
**Contexto de compra:** Brasil no tiene marco unificado de IA y la supervisión está repartida
—el CFM cubre el uso médico, ANVISA y ANPD los sistemas (análisis de la IBA)—; los ministerios
de salud de Argentina, Brasil, Chile y Colombia han lanzado iniciativas de IA; y el mercado
regional de IA sanitaria se estimaba en USD 0,59 bn en 2025 (IMARC, previsión de *vendor*:
**usar la dirección, no el punto**).

**c12 · Patología digital — la región tiene por fin evidencia propia publicada, y el hueco es de infraestructura**
- Existe un estudio nacional revisado por pares: **«Digital pathology in Brazil: preliminary
  findings from a national pilot survey»**, *Surgical and Experimental Pathology* (Springer),
  **DOI 10.1186/s42047-025-00215-2**, publicado en enero de 2026, con telepatología e IA entre sus
  descriptores. ⚠️ **No se citan sus cifras**: `link.springer.com` no resuelve bajo la política de
  red de esta sesión, así que el artículo se registra como **anclaje localizado y no leído**. Quien
  retome este plano debe abrirlo primero: es la única evidencia primaria regional del plano.
- Fuentes secundarias (informes de mercado, **no citables como dato duro**) apuntan a una inversión
  brasileña de **BRL 120 M (~USD 24 M) en 2025 para equipar 50 centros oncológicos** y sitúan el
  mercado de IA sanitaria de la región en **USD 0,59 MM (2025) → 4,43 MM (2034)**, con software al
  **46 %**. En México la **NOM-024** sigue «en desarrollo» y la telepatología se rige por la norma
  de telemedicina de cada país, no por una regla regional.
- **Las barreras nombradas son fragmentación entre estados, desigualdad de infraestructura y
  complejidad regulatoria de ANVISA** — y ninguna se resuelve con un modelo mejor. La oferta que
  encaja es la **digitalización con coste conocido**: red de escáneres, ingesta, almacenamiento por
  volumen y cola de revisión remota sobre plataforma permisiva (caMicroscope BSD-3 + OpenELIS
  MPL-2.0, ambos ya con despliegue institucional medido). El margen está en el flujo, no en el
  algoritmo, y en esta región eso es una ventaja: **no hace falta el modelo bloqueado para entregar
  valor.**
#### c13 · Vigilancia poblacional — el vacío mejor medido de las cuatro regiones, y con sistemas nacionales reales detrás

**Medición en los dos idiomas de la región:** `vigilancia epidemiologica` → **108 resultados**,
`vigilância epidemiológica` → **94**. Y el techo es brutal: el líder de ambas listas (5★) es
**BrainHub, un ecosistema de aprendizaje personal** — **colisión, no hallazgo**. Lo que queda,
ordenado por estrellas, es todo de 0 a 2★:

| Activo | Licencia | Señal | Qué es realmente |
|---|---|---|---|
| [danicat/datasus](https://github.com/danicat/datasus) | GPL-3.0 | **117★/26f** | Interfaz al repositorio público brasileño DATASUS. **La pieza LATAM más estrellada del plano y está parada desde 2020-02** |
| [feliperemondi/Arboviroses-Hotspots](https://github.com/feliperemondi/Arboviroses-Hotspots) | GPL-3.0 | 2★/0f · push 2026-01 | Automatización de vigilancia de dengue y arbovirosis (Brasil) · **vivo este año** |
| [jufazenda/tabulacoes-sinan](https://github.com/jufazenda/tabulacoes-sinan) | sin medir (NOASSERTION) | 2★/0f | Tabulaciones del **SINAN** para el Centro de Vigilancia de Rio Grande do Sul |
| [Sua7Dev/EPI-SYSTEM](https://github.com/Sua7Dev/EPI-SYSTEM) | GPL-3.0 | 2★/1f · push 2026-03 | Sistema web de vigilancia epidemiológica |
| [ClaudioRibeiro2023/techdengue-mt](https://github.com/ClaudioRibeiro2023/techdengue-mt) | sin medir | 1★/0f | Vigilancia epidemiológica de Mato Grosso |

**El contraste que define la oportunidad regional, y es el más limpio de los trece ciclos:**
LATAM tiene los **sistemas nacionales de notificación más consolidados del Sur global**
(SINAN y DATASUS en Brasil, con décadas de series históricas) y su representación en open
source son **cinco repos de una o dos estrellas**. No es que falte el dato: **falta la capa de
software sobre un dato que ya existe y ya es público**.

**Oportunidad concreta, y no depende de ningún agente:** la tubería
`DATASUS/SINAN → normalización → DHIS2 (BSD-3) → narrativa`. DHIS2 ya se despliega en la región,
es **la única vertical permisiva del plano**, y la pieza que falta —el extractor mantenido de
SINAN/DATASUS— hoy la cubre un repo GPL-3 parado hace seis años. **Es el hueco con el entregable
más definido de todo el pase.**

**Regulación — y aquí la postura de c11 SE MANTIENE, no se invierte:** Brasil tiene la
**Resolución CFM 2.454/2026** sobre uso de IA por médicos, con **ANVISA y ANPD** supervisando
los sistemas como tecnología (validación y puesta en mercado); los juristas siguen describiendo
la **ausencia de un marco legal específico de IA** como fuente de incertidumbre. **Perú** es el
país de la región con marco general de IA y reglamento aprobado en 2025 (registrado en c11).
Para **vigilancia poblacional no hay normas específicas de IA en ninguna jurisdicción de la
región**, igual que c11 encontró para farmacovigilancia ⇒ **la venta no puede apoyarse en
cumplimiento; se apoya en coste por caso y en trazabilidad**.

**Mercado:** IA sanitaria LATAM de **~0,59 mil M USD (2025) a ~4,43 mil M USD (2034)**, ~25%
anual (informe de mercado, dirección defendible, punto no); telemedicina en Brasil, México,
Perú y Colombia como motor. Adopción **individual** del clínico por delante de la
**institucional** (análisis jurídico brasileño). Sin dato específico de vigilancia.


#### c14 — Salud conductual: volumen sin substancia, y es la oportunidad más limpia del pase

**Lo medido hoy, y hay que leerlo como un hallazgo, no como una ausencia de datos:**
`salud mental` devuelve **1.572 repos** en GitHub y `saude mental` **1.257**. Pero la cabeza
por estrellas de "saude mental" es una **lista de enlaces de lectura** (122★, sin licencia), y
la de "salud mental" tiene **6 estrellas**: fronts de trabajo de fin de grado, un chatbot BERT
colombiano sin licencia, apps de bienestar universitarias. `portuguese clinical NLP health` =
**0**. `spanish clinical NLP stars:>=10` = **1**, y ese uno es **español (Plan TL, Apache-2.0),
no latinoamericano, y está congelado desde noviembre de 2022**.

Es decir: **la región con la necesidad lingüística más clara del plano no tiene un solo activo
clínico reutilizable en español o portugués.** Mucho código, nada de infraestructura.

Oportunidades:

1. **Construir el activo que falta: NLP clínico conductual en español y portugués, con licencia
   permisiva.** Es el hueco más nítido de los catorce pases y Globant está mejor situado que
   nadie para ocuparlo por origen y escala regional. Base de partida: `PlanTL-GOB-ES/...`
   (Apache-2.0) para español; para portugués **no hay base** y hay que crearla.
2. **Salud mental comunitaria sobre CommCare + DHIS2.** Donde no hay psiquiatra pero sí
   promotor de salud, la pieza correcta es `dimagi/commcare-hq` (**BSD-3**, 527★, push
   2026-11-27): formularios offline en Android y seguimiento longitudinal, reportando a
   `dhis2/dhis2-core` (**BSD-3**, en ~80 países). Ambas permisivas, ambas en producción.
   Android primero: por eso `SpeziKt` (MIT) importa más aquí que la rama iOS.
3. **Capacidad instalada de gobierno como vía de entrada.** Los ministerios de salud de
   **Argentina, Brasil, Chile y Colombia** han lanzado iniciativas para fomentar el uso de IA,
   y se reporta que Google y Microsoft han iniciado proyectos con agencias y hospitales de la
   región. El mercado regional de IA en salud se estima en **0,59 B USD (2025)** con un CAGR
   proyectado del **25,06 % (2026-2034)**, y **software es el 46 %** del total (IMARC).
4. **Brasil, donde la regulación ya es específica y compleja.** La **Resolución del CFM** sobre
   IA interactúa con el marco de dispositivos médicos, más la supervisión de **ANVISA** y las
   reglas de datos de la **ANPD**; se describe como aún en evolución. Esa complejidad es
   trabajo de cumplimiento facturable, y es el mercado más grande de la región.
5. **Riesgo que hay que nombrar en la propuesta:** las fuentes coinciden en que los modelos
   entrenados con datos de otras regiones **no reflejan el contexto local**, y que el cuello de
   botella es la **escasez de especialistas** y el límite fiscal. En conductual, donde la
   herramienta es el lenguaje y el lenguaje es cultural, eso no es un matiz: es la razón por la
   que un modelo anglosajón o chino no sirve tal cual.


#### c15 · Plantilla clínica — la región ya enmarca su déficit como un problema de turnos

- **El encuadre comercial ya está hecho por la prensa regional, y coincide con este plano.** La
  cobertura latinoamericana del déficit de personal sanitario se publica literalmente como
  *«digitalización de turnos»* y *«una gestión más eficiente de los turnos»*. No hay que educar al
  mercado sobre el problema: **el mercado ya lo nombró, y lo nombró con la palabra de este plano.**
  Es la oportunidad con menor coste de evangelización de las cuatro regiones.
- **Las cifras, con su fecha correcta.** El informe de la **OPS** *La fuerza de trabajo en salud
  en las Américas: datos e indicadores regionales* es de **abril de 2025**: **14 de 39** países de
  la región no tienen suficientes médicos, enfermeras y parteras, y sin intervención el déficit
  regional podría ser de **600.000 a 2 millones** de trabajadores **para 2030**. En **abril de
  2026** la OPS alertó específicamente sobre **nueve países sudamericanos**, con **Perú**
  concentrando el **85 %** del personal en zonas urbanas y un déficit estimado de **más de 54.000**
  trabajadores. En **mayo de 2026**, en la XVII Conferencia Iberoamericana de Ministras y Ministros
  de Salud, se señaló que en algunos países del Caribe **hasta 4 de cada 5** enfermeras formadas
  emigran. *No atribuir las cifras de 2025 al año 2026: son publicaciones distintas.*
- **La maldistribución es el producto, no el volumen.** La densidad media de las Américas (**66,57
  por 10.000**) supera el umbral de la OMS (**44,5**), y ese promedio **esconde** el problema: en
  Sudamérica va de menos de 40 a cerca de 118 por 10.000. El déficit latinoamericano es de
  **distribución geográfica**, igual que el rural estadounidense del 24 %. → El mismo producto de
  cobertura de guardia en centros pequeños sirve para North America rural y para LATAM;
  **es el único artefacto de este pase que se reutiliza entre dos regiones sin rehacerlo.**
- **Dos factores que la OPS nombra y que un cuadrante puede atacar de frente:** el **pluriempleo**
  creciente (el mismo profesional en varios empleadores — un cuadrante que no lo modela produce
  turnos imposibles) y la sobrecarga, estrés y fatiga como causa de rotación. El argumento de
  venta es retención medible, no eficiencia.
- **Lo que no hay que prometer aquí.** No hay vertical permisiva regional de plantilla:
  `tuliotoffolo/nrp` (solver brasileño) es **GPL-3.0 y está parado desde 2017**. Lo que se adopta
  es el motor global (Apache-2.0) y lo que se construye es el modelo local. Riesgo a nombrar, ya
  registrado por esta KB: los modelos entrenados con datos de otras regiones **no reflejan el
  contexto local**, y aquí el «contexto» es el convenio laboral, que es nacional.
#### c16 · Cadena de suministro y trazabilidad (2026-12-01)

**La región se parte en dos por dos motivos distintos, y hay que tratarlos por separado.**

**1) Por madurez regulatoria: Argentina opera, Brasil sigue pilotando.**

- **Argentina — vigente y exigente.** El Sistema Nacional de Trazabilidad de la ANMAT obliga a
  **reportar en línea cada movimiento**, lo que habilita monitoreo en tiempo real; antes,
  estupefacientes y psicotrópicos se controlaban con **vales en papel** a nivel jurisdiccional.
  La **Disposición 6223/2025** amplió el listado de IFA trazables y fijó criterios de inclusión y
  exclusión. La **Disposición 2891/2026** (mayo de 2026) añadió acceso al prospecto por QR o
  DataMatrix, y **no** sustituye la identificación unitaria ni el reporte de movimientos. En el
  Congreso se aprobó en Diputados (241 votos) la trazabilidad obligatoria y en tiempo real de
  inyectables parenterales y sus materias primas — **no se pudo confirmar que sea ley: no se cita
  como vigente.**
- **Brasil — diecisiete años de ley y todavía piloto.** El SNCM nace de la **Lei 11.903/2009**
  (una fuente la atribuye a la Lei 13.410/2016: **conflicto de fuentes**), con RDC de 2019 fijando
  la fase de implantación y activación de los miembros de la cadena por ANVISA y DATAPREV desde
  abril de 2022; la implantación **sigue vía proyectos piloto** y **no se localizó una
  actualización oficial de estado para 2026**. ⇒ el discurso en Brasil **no es cumplir una fecha**,
  es *estar listo cuando la fecha llegue*. **No confundir con el SNCR**, que es el sistema de
  receta y es otra cosa.

**2) Por licencia: la vertical de referencia del plano NO se puede usar en media región.**

La licencia de `open-msupply` concede derechos **solo** para atender a personas en economías de
ingreso **bajo o medio** del Banco Mundial (lista de julio de 2026):

| Dentro de la concesión | **Fuera de la concesión (ingreso alto)** |
|---|---|
| Argentina, Brasil, México, Colombia, Perú, Ecuador, Bolivia, Paraguay | **Chile, Uruguay, Panamá** |

⇒ **Es el hallazgo más accionable del pase para esta región.** Un encargo de LMIS en Uruguay,
Chile o Panamá **no tiene concesión alguna** sobre open-mSupply y debe ir por la ruta de
`verticals/solutions.md` (ERP generalista + capa GS1 Apache-2.0). El mismo encargo en Argentina o
Brasil sí puede apoyarse en él, con la obligación de publicar la obra entera descargable.
**Verificar la lista en cada encargo: el Banco Mundial la reemite cada 1 de julio.**

**Lo que no hay, medido:** ni un repo de trazabilidad sanitaria de autoría latinoamericana con
tracción. La única pieza LATAM del plano es `galenzo17/gs1-go` (MIT, 1.087 B, **2★**, push
2026-11-13), una librería Go de parseo de AIs GS1 — real, viva y permisiva, pero de **dos
estrellas**. El substrato de la región, igual que el África de c13, **no es de autoría propia: es
despliegue**.

#### c17-M-LATAM — el plano del registro civil: toda la oferta abierta está del lado LECTURA, y el autor del hueco lo dice por escrito

- **Brasil, y el circuito está documentado:** la **Declaração de Óbito** está **estandarizada
  nacionalmente** y la gestiona el Ministerio de Salud; la segunda vía la presenta la familia en el
  **registro civil**, que es quien emite la certidão de óbito. Arriba de eso: **SIM** (Sistema de
  Informações sobre Mortalidade) y **SINASC** (nacidos vivos) en **DATASUS**, y el **Sirc**, la
  plataforma federal que recoge nacimientos, matrimonios, defunciones y óbitos fetales de las
  *serventias*, con **Sisobi** notificando al **INSS** e IBGE recibiendo nacimientos y matrimonios.
  **No se pudo establecer que el software del SIM, SINASC o Sirc sea abierto** — se declara como no
  establecido, no como cerrado.
- **La oferta abierta real, medida, y toda es de LECTURA:**
  | Repo | Licencia | Qué hace | Tracción |
  |---|---|---|---|
  | [AlertaDengue/PySUS](https://github.com/AlertaDengue/PySUS) | **GPL-3.0** (35.149 B `3972dc9744f6`) | Descarga SIM y SINASC de DATASUS | **257★ / 103f**, push 2026-11-23 |
  | [rfsaldanha/sis](https://github.com/rfsaldanha/sis) | **MIT** (1.073 B `8294dbe778a4`) | Documenta los sistemas de información (SIM, SINASC) y cómo leerlos | 9★, push 2026-08-26 |
  | [samirarman/brazil-death-data](https://github.com/samirarman/brazil-death-data) | **GPL-3.0** (35.149 B `3972dc9744f6`) | **Raspa** el portal de transparencia del registro civil (2015-2020) | 1★, push 2024-03-22 |
  | [psotob91/demography-lite](https://github.com/psotob91/demography-lite) | **MIT** (1.077 B `fced8cd4698d`) | Paquetes R de estimación demográfica, incl. **completitud del registro de defunciones** | 0★, push **2026-11-15** |
- **EL HALLAZGO DE LA REGIÓN, Y LO DECLARA EL PROPIO AUTOR:** el objetivo de
  `brazil-death-data` es, literalmente, **facilitar el acceso a los datos de defunción del registro
  civil «hasta que exista una API para el sistema SIM»**. ⇒ **El hueco no es una inferencia de esta
  KB: es el motivo declarado de existencia de un repositorio.** Un raspador GPL-3.0 de datos
  2015-2020 es lo que suple hoy la ausencia de interfaz programática del registro de mortalidad del
  país más grande de la región.
- **Y la asimetría lectura/escritura es total:** **cuatro artefactos, cuatro de lectura, cero de
  registro.** Donde NA publica un formato y obtiene clientes que **escriben**, Brasil publica un
  **almacén de datos** (OpenDATASUS, TabNet, FTP) y obtiene **analítica**. Es el mismo mecanismo
  visto desde el otro lado: **se obtiene oferta abierta en la capa que el regulador publica, y sólo
  en esa.**
- **Calidad del dato como gancho comercial, con su fecha:** un estudio de **2006** (y se marca la
  antigüedad) encontró que **SINASC supera al registro civil en cobertura y completitud (>99 %)**
  mientras **SIM tiene muchos campos vacíos en defunciones fetales**. La completitud del registro
  es, por tanto, un problema **medible y reconocido**, que es exactamente lo que `demography-lite`
  estima.
- **Oportunidad:** vender **la API de escritura y el conciliador de completitud** que el ecosistema
  reconoce que falta —no otro cuadro de mando sobre DATASUS, que es lo que ya hay cuatro veces—, y
  entregarlo como **servicio separado** porque las dos piezas con tracción son **GPL-3.0**.
- **Declarado vacío:** **no se ubicó** instrumento ni artefacto de registro de defunción para
  **México, Argentina, Colombia ni Chile** en este pase. Hueco, no cobertura.


#### c18-M-LATAM — el plano de la ambulancia: Brasil tiene el SAMU 192 y CUATRO cuadros de mando, y ni UNA pieza con licencia
- **La medición, y es la más extrema de las cuatro regiones:** de todo lo ubicable para el
  **SAMU 192** brasileño, **ningún repo tiene fichero de licencia y ninguno pasa de 2★.** Y la
  función se repite:
  [lucivaldobarroso/PORTAL-SAMU-192](https://github.com/lucivaldobarroso/PORTAL-SAMU-192) (portal de
  recursos), [CarlosAlvesSantosJr/dashboard-atendimento](https://github.com/CarlosAlvesSantosJr/dashboard-atendimento)
  (panel estadístico con informe PDF, push 2026-11-15),
  [xleosamu-app/dashboard-samu-192](https://github.com/xleosamu-app/dashboard-samu-192) (indicadores
  de São Paulo) y [demehtrio/Ficha-de-Atendimento---SAMU-192](https://github.com/demehtrio/Ficha-de-Atendimento---SAMU-192)
  (ficha de una base concreta, Serra Talheada). **Cuatro veces el mismo cuadro de mando sobre el dato
  ya publicado** — exactamente el patrón que este KB ya registró sobre DATASUS en el plano del
  registro civil, repetido aquí sin que ninguno de los autores lo sepa.
- **El único artefacto de DECISIÓN de la región es de hace cuatro días y tampoco tiene licencia:**
  [valepsernadev/asignacion-moviles-mvp](https://github.com/valepsernadev/asignacion-moviles-mvp)
  (0★, **sin fichero de licencia**, push 2026-11-28) — *MVP de apoyo a la decisión para asignar
  móviles (ambulancias y médicos a domicilio)*. Es la pieza más interesante de LATAM en este plano y
  **no es utilizable en un entregable tal como está**.
- **El triage hospitalario sí tiene cluster, y es docente:** cinco repos sobre el **Protocolo de
  Manchester** ([Gabryel-w/manchester-ai](https://github.com/Gabryel-w/manchester-ai),
  [Thales-ctr/HealthPulse-AI](https://github.com/Thales-ctr/HealthPulse-AI),
  [MiguelAroot/Simulador-triagem-Manchester-AEDS](https://github.com/MiguelAroot/Simulador-triagem-Manchester-AEDS),
  [EmillyDelf/TriagemHospitalar](https://github.com/EmillyDelf/TriagemHospitalar),
  [laysa-ux/projeto-medtriage](https://github.com/laysa-ux/projeto-medtriage)), todos 1-2★, **ninguno
  con licencia**, varios declarando asignatura en el propio nombre. **Demanda formativa probada,
  oferta industrial inexistente.** Y es dentro del hospital: **no es el plano prehospitalario.**
- **Oportunidad realista, y es la inversa de la de NA:** aquí **no hay puerta de proveedor
  certificado que respetar**, así que lo vendible es justamente lo que en EE. UU. está cerrado: **el
  registro de atención prehospitalaria en sí**, con el conciliador de asignación de móviles encima.
  El competidor no es un proveedor acreditado, es **la hoja de papel y el cuadro de mando de
  consultoría**. Punto de entrada: convertir `asignacion-moviles-mvp` en producto **reescribiéndolo,
  no forkeándolo** (sin licencia no hay derecho), y empaquetarlo sobre un CAD de licencia conocida.
- **Declarado vacío, y es un vacío ancho:** **no se ubicó NINGUNA** pieza abierta de atención
  prehospitalaria para **Argentina, Chile, Colombia, México ni Perú**. Lo único que aparece con esos
  términos son **documentos de referencia de campo**, no software
  ([jesusithox88-coder/Codigo-rojo-rescate-trauma--fuego](https://github.com/jesusithox88-coder/Codigo-rojo-rescate-trauma--fuego),
  Venezuela/Cumaná) o páginas de servicios de capacitación. **En este plano LATAM es Brasil**, y se
  dice así. Hueco, no cobertura.
#### 🆕 c19-M-LATAM — el plano del órgano: la región aporta el ÚNICO optimizador calibrado a su propia epidemiología, y lo publicó hace una semana
- **★ El hallazgo de la región, y es permisivo, actual y local:**
  [armandocantovar-a11y/kpd-mexico-optimizer](https://github.com/armandocantovar-a11y/kpd-mexico-optimizer)
  (**MIT** 1.077 B `ec02bacec9bc`, push **2026-11-25 — hace 7 días**) es un motor de **intercambio
  cruzado de riñón** por programación lineal entera (ciclos cerrados + cadenas de donante altruista)
  con **HiGHS de scipy**, **calibrado a distribuciones epidemiológicas mexicanas**. Es prototipo con
  datos sintéticos y ★0, **y es lo más valioso que la región aporta a este plano**: en todos los
  planos anteriores LATAM aparecía consumiendo substrato del norte; aquí **publica el modelo
  parametrizado a su propia población**. ⇒ Receta: **reemplazad la distribución, conservad el
  modelo** (P55). Vale para Colombia, Argentina y Chile con su propio dato.
- **El segundo artefacto es de datos y también es de aquí:**
  [enriqew/transplant-atlas](https://github.com/enriqew/transplant-atlas) (**MIT con reserva de
  datos**, 1.214 B `b325763ef50d`) parsea tasas de donación y trasplante de **CENATRA (México)**,
  Eurotransplant y PDFs de registro a un modelo **DuckDB** único. ⚠️ **La API de GitHub lo informa
  como `NOASSERTION`** porque añadió al texto MIT la frase de que **la licencia cubre sólo el código
  y los datos de origen conservan la suya** — hizo lo correcto y el detector lo penaliza (ver P57).
  ⇒ Base lista para el **comparador regional de desempeño** por país.
- **Brasil es el sistema a instrumentar, y sus reglas de prioridad son públicas y ordenadas.** El SNT
  opera una **lista nacional única** —organizada por estados/regiones para la logística— cuyo orden de
  relevancia declarado es **gravedad clínica → compatibilidad inmunológica → tiempo de espera**, y
  **no hay cola separada para pacientes de planes privados: la lista es la misma para SUS y
  suplementaria.** La gestión documentada pasa por el sistema **SIGA** de la Coordenação-Geral do SNT.
  ⇒ Tres criterios ordenados y una lista única = **especificación suficiente para un simulador de
  política** (P54) sin tocar la custodia del registro. **Es el encargo más vendible de la región.**
- **Oportunidad de instrumentación, no de sustitución:** ningún organismo de la región publica
  código, pero **Brasil publica datos con actualización diaria** (según fuente ministerial
  secundaria) y México publica CENATRA. ⇒ El entregable realista es **el cuadro de mando de equidad y
  descarte de órgano por estado**, alimentado del dato ya publicado, más el simulador de regla. No
  requiere permiso de nadie para empezar.
- **⚠️ Disputa declarada y NO resuelta:** el decreto fundacional del SNT aparece como **nº 2.268/1997
  en una fuente y nº 9.175/2017 en otra**, y conviven referencias a la **Portaria de Consolidação nº 4
  (2017)** y a la **Portaria GM/MS nº 8.041 (2025)**. **No se afirma ninguna**: verificar contra el
  texto primario antes de citarlo en propuesta (`www.gov.br` **no resuelve** desde esta sesión).
- **⛔ Huecos declarados:** **cero** pieza abierta ubicada para **Argentina (INCUCAI)**, **Colombia**,
  **Chile** y **Perú** — y la búsqueda específica por INCUCAI **no devolvió nada del organismo**, sólo
  proyectos estudiantiles genéricos sin vínculo con ninguna red nacional. **En este plano LATAM es
  México (por el optimizador) y Brasil (por el sistema), y se dice así.** Hueco, no cobertura.

#### c20 (2026-12-04) — el plano de la sangre: el sistema nacional existe y el problema vendible es la SUBNOTIFICACIÓN

**Brasil, y hay movimiento con fecha inmediata.** La **RDC 153/2004** —el reglamento técnico de
procedimientos hemoterápicos— aparece como **REVOGADA** en el registro del CREMESP: tratarla como
histórica. Lo vigente es nuevo: una **Portaria del Ministério da Saúde que actualiza los
procedimientos hemoterápicos, publicada el 30 de septiembre de 2026, entra en vigor 90 días después
de su publicación oficial** ⇒ **finales de diciembre de 2026, a semanas de este pase**. Anvisa publicó
un **Roteiro de Transição – Versión 2026** para la inspección sanitaria, mantiene el método de riesgo
**MARP-SH** durante la transición y declara que **no hubo alteraciones en el cálculo estadístico** que
clasifica el riesgo de los servicios de sangre. Anvisa planea además **actualizar la RDC 34/2014**.

**★ El problema medible de la región, y lo dice su propia literatura.** La hemovigilancia brasileña
se notifica por **NOTIVISA**; una revisión del periodo **2018-2022** encuentra un **aumento gradual de
las notificaciones**, mayoritariamente reacciones **leves y moderadas**, y señala la **persistencia de
la SUBNOTIFICACIÓN** como el problema nacional. ⇒ **El encargo LATAM no es un modelo predictivo: es
CAPTURA DE DATO JUNTO A LA CAMA.** Una reacción no notificada no es un problema de analítica.

**El marco de IA ya estaba en esta KB y se reconfirma:** la **Resolución CFM 2.454/2026** (publicada en
el Diário Oficial el **27 de febrero de 2026**, firmada el 11, **vigente desde el 10 de agosto de
2026**) obliga a usar la IA **sólo como herramienta de apoyo**, con el médico **último responsable** de
la decisión clínica, diagnóstica, terapéutica y pronóstica. Anvisa registra software como dispositivo
(**RDC 657/2022**) cuando interviene en la decisión clínica y afirma que **el uso de IA no cambia la
clasificación: lo que cuenta es el uso previsto**. El **PL 2.338/2023** pasó el Senado en diciembre de
2024 y sigue en la Cámara.

**La palanca de valor regional la da la OMS, con cifra.** Del *Global status report on blood safety
and availability 2025* (publicado el **12 de junio de 2026**, datos de **2023**, **168 países**,
**97 % de la población mundial**): los componentes se preparan a partir del **98 % de las donaciones en
los países de renta alta frente al 52 % en los de renta baja**; los de renta alta son el **15 % de la
población y recogen el 36 % de las donaciones**, con hasta **7 veces** más donaciones; las
recolecciones crecieron **casi 19 % entre 2013 y 2023**; el **85 %** de las donaciones son voluntarias;
y **cerca de un tercio de los países carece de legislación específica** sobre calidad de los productos
sanguíneos, con **menos de dos tercios** inspeccionando con regularidad. La OMS publicó además un
**marco de acción sobre productos sanguíneos 2026-2030** el 3 de junio de 2026.
⇒ **La optimización del RENDIMIENTO EN COMPONENTES es la palanca de la región, y NO necesita el
identificador de pago.** Es la oportunidad más limpia del plano entero: valor alto, puerta cero.

⚠️ **HUECOS LATAM DECLARADOS, por honestidad y no por silencio:**
- **Hemovida / DATASUS NO LOCALIZADO** en este pase, pese a buscarlo expresamente.
- **No se localizó instrumento de servicio de sangre para México, Colombia, Chile, Perú ni Argentina.**
  En este plano **LATAM es Brasil**, y decirlo es información.
- **NINGÚN repo de origen LATAM en el plano** y **ningún regulador latinoamericano publica código ni
  esquema** — misma asimetría que registró el pase 20 de financial.
- Texto primario de la Portaria de 30-sep-2026 **NO LEÍDO** (ver nota de instrumento).


#### Cribado neonatal (c21, 2026-12-04) — ★ LA REGIÓN QUE TIENE LA NORMA MÁS ACCIONABLE DEL PLANO, Y ES DE ESTE AÑO

**Rompe el patrón de varios pases de la flota en que LATAM iba por detrás: aquí LATAM tiene el
artefacto regulatorio más explotable de las cuatro regiones.**

- **★ COLOMBIA — Resolución 117 de 2026 del Ministerio de Salud (27-ene-2026).** Amplía el Programa de
  Tamizaje Neonatal e incorpora **6 patologías nuevas** al tamizaje básico (entre ellas
  **fenilcetonuria, galactosemia y fibrosis quística**), y fija **plazos en horas**: toma de muestra
  **entre 48 y 72 h**, **techo de 120 h**, y **confirmación diagnóstica dentro de las 24 h** siguientes
  a un positivo. ⇒ **Panel obligatorio + lista cerrada + plazo en horas + varias partes que leen el
  mismo artefacto: es la forma exacta que esta KB explota, y en su versión más exigente.** Es el caso
  de prueba de la receta **P65**.
- **BRASIL — el precedente legislativo de la región.** Extendió a todo el territorio el cribado de
  varias afecciones potencialmente mortales (citado por la OMS), y se le atribuye ser **el primer país
  de LATAM con legislación de cribado obligatorio por MS/MS**. ⚠️ **Los resultados no dieron detalle de
  la norma brasileña de 2026: VERIFICAR EN EL DIÁRIO OFICIAL antes de cotizar.**
- **ARGENTINA — la referencia de cobertura.** La OMS la cita por haber alcanzado **cobertura casi
  universal** de cribado neonatal.
- **MÉXICO — hay iniciativas, NO hay ley nueva.** En **febrero de 2026** se presentaron en la Cámara de
  Diputados proyectos para reformar la **Ley General de Salud** y el **artículo 4º constitucional** en
  materia de tamizaje neonatal ampliado universal; **hay una iniciativa equivalente de 2025**, lo que
  indica que el tema se ha reintroducido. **SON INICIATIVAS: NO ESTÁN APROBADAS, Y PRESENTARLAS COMO
  OBLIGACIÓN VIGENTE SERÍA FALSO.** La base vigente sigue siendo la **NOM-034-SSA2-2013**, con el tamiz
  cardíaco incorporado en 2021.
- **Suministro: el plano tiene UN único repo de origen LATAM y está parado.**
  [marcelosbr/newbornscreeningbrazil](https://github.com/marcelosbr/newbornscreeningbrazil) (GPL-3.0
  canónico, 39 KB, **último push 2021-05-25**). ⇒ **Ninguna administración sanitaria latinoamericana
  publica código del plano**, al contrario que el CDC/Utah en NA. **La norma más accionable del mundo
  convive con la oferta abierta más pobre: ese hueco es la oportunidad regional.**

**HUECOS DECLARADOS DE LATAM:** **Perú, Chile, Uruguay, Paraguay y Centroamérica NO LOCALIZADOS** en
este plano. **No se leyó el texto primario** de la Resolución 117 de 2026 ni de la norma brasileña
(`physionet.org`, `who.int` y los portales oficiales **no resuelven desde esta red**: ver nota de
instrumento). El consenso de **vigilancia de anomalías congénitas en ALC** apareció en las búsquedas y
**no se leyó: lectura pendiente para el próximo pase.**


#### Final de vida y larga duración (c22, 2026-12-05) — ★ LA REGIÓN CON EL PLAZO LEGAL VIVO, Y OTRA VEZ LA OFERTA ABIERTA MÁS POBRE

**Como en c21, LATAM tiene la norma más accionable y la oferta más escasa. Pero esta vez hay un
PLAZO con fecha de vencimiento, y cae dentro del horizonte comercial.**

- **★ URUGUAY — el artefacto más explotable del plano en el mundo.** La **Ley 20.179** de cuidados
  paliativos, **aprobada el 8-ago-2023**, se **reglamentó el 8-oct-2025**, y el decreto fijó un
  **plazo máximo de DOS AÑOS para que las instituciones de salud, públicas y privadas, adecúen sus
  servicios, conformen equipos especializados y garanticen cobertura universal**. ⇒ **El plazo vence
  en octubre de 2027**: 2026 y 2027 son la ventana de implantación, con obligación escrita y sujeto
  obligado identificado. **Es el caso de prueba de la receta P69.** ⚠️ Uruguay aprobó además la
  **eutanasia (Ley 20.431**, decreto reglamentario de **15-abr-2026)**: **es una ley DISTINTA de la de
  paliativos y no debe mezclarse en una propuesta.**
- **ARGENTINA — marco nacional reglamentado.** **Ley 27.678** (2022) de acceso integral a los
  cuidados paliativos, **reglamentada por el Decreto 311/2023**.
- **CHILE — derecho universal.** **Ley 21.375** (2021) consagra los cuidados paliativos y los
  derechos de las personas con enfermedades terminales o graves. ⚠️ **Una fuente de 2020 la describe
  como limitada a pacientes oncológicos: la fuente es anterior a la ley y puede estar desactualizada.
  VERIFICAR el alcance antes de cotizar.**
- **COLOMBIA — la más antigua de la región.** **Ley 1733 de 2014**, que regula los cuidados
  paliativos para enfermedad terminal, crónica e irreversible.
- **BRASIL — no establecido en este plano.** La búsqueda no devolvió norma federal de paliativos
  verificable. **Hueco declarado.**

**Contexto regional de IA sanitaria, medido:** la proporción de *healthtech* de la región que usa IA
pasó del **14% al 20% entre 2022 y 2024**; un mapa de **41 actores** del sector sitúa a **Brasil como
dominante**, con México, Colombia, Argentina, Chile, Costa Rica y Guatemala presentes. **Brasil no
tiene marco unificado de IA**: la **Resolución 2.454/2026 del CFM** rige el uso médico (es la misma
norma que c21 usó en P4), con **ANVISA** y **ANPD** supervisando. **PAHO/OMS** trabaja desde
**jun-2026** en una hoja de ruta regional de gobernanza, regulación y financiación.

**Oferta medida, y es el punto débil.** **No se localizó NINGÚN sistema de programa de paliativos de
origen latinoamericano con licencia y mantenimiento.** Lo que hay:
[thoughtworks/lcm-sayu](https://github.com/thoughtworks/lcm-sayu) (**Apache-2.0, 10.759 B — apéndice
eliminado**, 1★, parado en **2021-01-08**), **el único activo del plano publicado por una consultora
global y el único hispanohablante permisivo**; y después, proyectos personales y académicos:
`leandroantonielli/evaluacionpaliativos` (evaluación inicial para paliativos domiciliarios),
`naatylara/Projeto-Integrado-Cuidados-Paliativos` (**MIT**), `RoYoR5/paliviarte_v1`, `Shimberly/Kusi`
(prototipo móvil), `towerhouse/MobileHealthAndroid` (sección de paliativos del Hospital Maciel,
Montevideo, **2017**). Conteo: `"cuidados paliativos"` **56 brutos**, y **ninguno es un sistema de
programa adoptable**.

⇒ **Ninguna administración sanitaria latinoamericana publica código de este plano**, igual que en
c21. **Y aquí el contraste es más agudo que en el cribado: hay un plazo legal con fecha, sujeto
obligado y cobertura universal exigida, y la oferta abierta regional son prototipos de estudiante.**
Esa asimetría **es** la oportunidad: P69 monta el programa sobre `Coronasafe/arike` (MIT, India) y
DHIS2, porque el componente regional no existe.

**HUECOS DECLARADOS DE LATAM:** **Brasil sin norma federal de paliativos verificada. México, Perú,
Paraguay, Bolivia, Ecuador y Centroamérica NO LOCALIZADOS** en este plano. **No se leyó NI UN texto
primario**: ni la Ley 20.179 ni su decreto de 8-oct-2025, ni la 27.678/Decreto 311/2023, ni la
21.375, ni la 1733 de 2014 (los portales oficiales **no resuelven desde esta red**). El **Atlas de
Cuidados Paliativos de las Américas 2025** apareció en las búsquedas y **NO se leyó: lectura
pendiente y es la de mayor valor para el próximo pase de esta región.** La **larga duración**
(residencias, seguro de dependencia) **NO SE MIDIÓ en LATAM**: es un hueco entero.

#### Sepsis (c23, 2026-12-05) — ★ LA REGIÓN TIENE EL CORPUS MÁS GRANDE DEL PLANO Y CERO CÓDIGO, Y EL CORPUS NO ES ABIERTO: ESTÁ EN UNA ONG

**El dato de la región, y es grande:** el **ILAS (Instituto Latino-Americano de Sepse)**, ONG brasileña
fundada en 2004-2005 (las fuentes difieren), opera **`ILAS Online®`**, donde los hospitales
participantes introducen y siguen datos de pacientes. **En 2025 se incorporaron 13.687 pacientes
nuevos, hasta un total de 178.633 pacientes en su base de datos.** Los protocolos hospitalarios
brasileños (p. ej. el del HCor) siguen los *bundles* de la **Surviving Sepsis Campaign**, con
instrucciones operativas tan concretas como **hemocultivo en 30 minutos y antibiótico en la primera
hora**, y se apoyan en protocolos del Ministério da Saúde de 2015 y 2021.

**Y la oferta abierta es CERO. Medido, no supuesto:** `sepse protocolo gerenciado` **0**,
`sepsis sepse protocolo` **0**, `ILAS sepse` **0**. Lo único de la región en todo el plano es
[`jselandari/qps4`](https://github.com/jselandari/qps4) — **qPS4, cribado de sepsis pediátrica, en
español, 2026-09-29, SIN LICENCIA, 0★**.

⇒ ★ **LA LECTURA COMERCIAL, Y CORRIGE LA LÍNEA QUE LA FLOTA VENÍA USANDO.** financial 23 encontró que
«LATAM es la única región donde el corpus existe» porque Brasil publica la población entera en abierto
(los ZIP mensuales de la CVM). **Aquí el corpus también existe y es el mayor del plano, pero NO ES
ABIERTO: es la base de datos de una ONG, alimentada por hospitales socios.** ⇒ **La línea de venta no
es «descargad el corpus», es «negociad el acceso al corpus». El activo de esta región se consigue por
CONVENIO, no por `wget`.** Y eso cambia el entregable: lo que se vende en LATAM es **una alianza de
datos con el ILAS más la capa analítica que esa base no tiene**, no una descarga.

**EL ENCARGO:**
1. ★★ **Abrir conversación con el ILAS.** 178.633 pacientes con protocolo gerenciado y **cero código
   abierto encima** es la asimetría más limpia del pase. Tienen el corpus y la red de hospitales; les
   falta exactamente lo que un estudio aporta.
2. ★ **El cribado pediátrico es un activo de un correo:** `jselandari/qps4` es **la única herramienta
   en español del plano** y no tiene licencia. **Pedir licencia es trámite**, y combinada con
   `CU-DBMI-Peds/phoenix` (MIT, criterios Phoenix/Phoenix-8) da una vertical pediátrica regional
   completa y permisiva.
3. **Marco regulatorio brasileño que SÍ aplica al producto:** la **Resolución CFM 2.454/2026**
   (publicada en el Diário Oficial el **27-feb-2026**) clasifica la IA médica por riesgo y **exige
   registrar su uso en la historia e informar al paciente**. ⚠️ **CONFLICTO DE FECHA SIN RESOLVER: una
   fuente da entrada en vigor el 10-ago-2026 (180 días) y otra el 26-ago-2026. No fechar en material
   de cliente.** El **PL 2338/2023** de IA general **sigue sin ser ley** (aprobado en el Senado en
   dic-2024, en la Cámara, votación de plenario de finales de mayo de 2026 **postergada**). ANVISA
   marca la reescritura de sus reglas de software como dispositivo como prioridad 2026-2027.
4. **Y un aviso de alcance, porque esta KB ya tiene esa receta:** la P4 de `compose/patterns.md`
   construye sobre RNDS y CFM 2.454/2026. **Un módulo de sepsis se cuelga de ahí; no se empieza de cero.**

**HUECOS DECLARADOS DE LATAM EN ESTE PLANO:** **MÉXICO, COLOMBIA, CHILE, ARGENTINA Y PERÚ: NO MEDIDOS**
— no se localizó norma ni programa de sepsis de ninguno. **No se leyó ningún texto primario** (ni la
Resolución CFM, ni los protocolos del Ministério da Saúde, ni el material del ILAS: **esos hosts no
resuelven desde esta red**); **todas las cifras del ILAS son resultado de búsqueda con fuente nombrada.**
⚠️ **NO VERIFICADO Y ES LO QUE MÁS IMPORTA: si `ILAS Online®` permite algún acceso investigador o
exportación. Lo supongo cerrado y NO lo comprobé.** ⚠️ **COLISIÓN DE CONSULTA QUE COSTÓ UNA BÚSQUEDA Y
HAY QUE EVITAR: `registro nacional` + `sepse` en portugués devuelve ÍNTEGRAMENTE el REGISTRO CIVIL
brasileño — el plano de c17. Usad `protocolo gerenciado de sepse`, nunca `registro`.**



#### Infección asociada a la asistencia e IRAS/ANVISA (c24, 2026-12-06) — ★★★ EL MANDATO MÁS NUEVO DEL MUNDO EN ESTE PLANO, CON FECHA DE 2026, Y **CERO** CÓDIGO ENCIMA

**Brasil acaba de reescribir la vigilancia nacional de IRAS, el propio regulador pide por escrito
que se automatice, y la oferta abierta de la región es literalmente nada. Es el hueco mejor
fechado de este pase.**

**Lo que existe del lado de la obligación — notas técnicas GVIMS/GGTES/DIRE3/ANVISA, todas con
fecha 2026-01-02** (resultado de búsqueda con fuente nombrada, NO lectura primaria):

| Nota técnica | Qué hace |
|---|---|
| **NT 01/2026** | Marco general de vigilancia de IRAS. **Impulsa el paso a sistemas informatizados con búsqueda activa AUTOMATIZADA y análisis de datos en tiempo real, para reducir el trabajo manual.** |
| **NT 02/2026** | Notificación de IRAS y RAM. Pasa del análisis genérico a la **estratificación OBLIGATORIA de las UCI**. |
| **NT 03/2026** | Consolida los criterios diagnósticos brasileños de IRAS. |
| **NT 04/2026** | Notificación en **diálisis**. |
| **NT 05/2026** | **IRAS en OFTALMOLOGÍA**, que desde 2026 se suma a hospitales, diálisis y otros servicios. |

Según la NT 05, **la notificación se hace por un formulario electrónico de ANVISA** y los datos los
reciben **ANVISA y las coordinaciones estatales de control de infecciones**.
🆕 **Nota cruzada con el registro de huecos: c23 había nominado «oftalmología» como plano virgen. La
NT 05/2026 la convierte en obligación notificable. El hueco virgen y el mandato nuevo son el MISMO
tema, y eso sube su prioridad.**

**Lo que existe del lado de la oferta (primera mano, 2026-12-06):**

| Consulta | `total_count` | Qué hay realmente |
|---|---|---|
| `IRAS notificacao ANVISA` | **0** | nada |
| `infeccion asociada atencion salud` | **0** | nada |
| `controle de infeccao hospitalar` | **1** | `zeliavieira1/Clinica-Cir-rgica`, MIT, 2025-04-10, **un desafío de clase**, no una herramienta |

⇒ **CERO. Con un mandato de once meses de edad, cinco notas técnicas vigentes, un formulario
electrónico nacional y el regulador pidiendo automatización por escrito.**

**Comparación de las cuatro regiones, que es la conclusión del plano y no cabe en una sola región:**

| Región | Artefacto | Dinero/penalización | Oferta permisiva de presentación |
|---|---|---|---|
| North America | **4 IG publicados** (FHIR HAI STU 2.1, CDA R2 R3, dQM Ed.1, HAI-LTCF) | **sí** (HAC Reduction, IQR) | **capa de medida: 1 repo de 1 día. Capa de envío: 0** |
| EMEA | guía propuesta 2026-05-05, PPS | **no** | **0** (el único MIT regional está parado desde 2020) |
| APAC | taxonomía 感染症法/JANIS; **WS/T 312—2023 + WS 670—2021** | **no** (JANIS es voluntario) | **2 generadores de formato regulatorio, ambos MIT** |
| LATAM | **NT 01–05/2026 + formulario electrónico** | parcial (obligación sin multa localizada) | **0** |

⇒ 🔴 **EL DINERO NO ES LO QUE RECLUTA CÓDIGO DE PRESENTACIÓN. Las dos únicas jurisdicciones del
mundo con generador permisivo de formato regulatorio en este plano son las DOS que no pagan por
cumplir.** Lo que correlaciona no es el incentivo: es que **la norma esté publicada como cláusulas
citables y el obligado sea un servicio pequeño que programa para sobrevivir al volumen.**

**Línea de venta de LATAM, y hay que decirla con cuidado:** este es un hueco de **fecha**, no de
fondo. El hospital brasileño tiene una norma nueva que no sabe cumplir con el personal que tiene, y
el regulador le ha dicho que automatice. El activo a reutilizar **no está en la región**: está en
`nexorin9/ssi-surveillance-review` (MIT, chino) como arquitectura y en `chasebuilds/hai-rates` (MIT)
como motor de cálculo. ⇒ **La propuesta LATAM de este plano es una TRADUCCIÓN DE CRITERIO: el
armazón de juicio trazable por cláusula ya está escrito en abierto; lo que no existe es su mapeo a
los criterios de la NT 03/2026 y al formulario de ANVISA.** Eso es trabajo de ingeniería acotado y
fechado, y es exactamente lo que un estudio puede vender sin prometer reutilización.
#### Registro de tumores, Ley 21.258 y RHC/INCA (c25, 2026-12-06) — ★★★ POR PRIMERA VEZ EN ESTA KB EL HUECO NO LO INFERIMOS NOSOTROS: LO CERTIFICA LA CONTRALORÍA DEL PROPIO ESTADO

**Chile tiene la cadena normativa completa y el fallo documentado por el Estado.** La **Ley 21.258**
(publicada el **2 de septiembre de 2020**, Ley Nacional del Cáncer, en homenaje al doctor Claudio
Mora) **convierte el cáncer en enfermedad de notificación obligatoria** y encarga a la
**Subsecretaría de Redes Asistenciales** desarrollar el **Registro Nacional de Cáncer**, que debe
sostener el diseño del Plan Nacional. El **Decreto 42 de 2021** es su reglamento, y el registro de
pacientes **opera una vez que el Ministerio de Salud publique la norma técnica que lo regula** — una
condición de activación, no una fecha. **Y la Contraloría constató que la plataforma del registro está
FUERA DE USO por defectos de construcción, con base de datos incompleta y desactualizada.**

⇒ ***!!! **TODO HALLAZGO LATAM ANTERIOR DE ESTA KB TENÍA LA FORMA «la obligación existe, la oferta no,
LO DEDUCIMOS NOSOTROS». AQUÍ EL ÓRGANO DE CONTROL DEL ESTADO LO DICE POR ESCRITO, Y EN UNA VENTA
PÚBLICA ESO VALE MÁS QUE CUALQUIER MEDICIÓN NUESTRA** !!!*** ⚠️⚠️ **ESTADO A 2026 NO CONFIRMADO: las
fuentes son de 2020–2023 y no establecí si la norma técnica se publicó, si la plataforma se repuso ni
si corre hoy. NO SE VENDE CONTRA ESTO SIN VERIFICARLO — es la acción nº1 que dejo abierta.**

**La oferta abierta de la región, medida:**

- [`VigilanciaOIIS/regina`](https://github.com/VigilanciaOIIS/regina) — **MIT canónico** (1.126 B →
  1.020 B / `fe2a9817987f`), «Metodología para registro de cáncer». **La única pieza LATAM del plano
  con licencia permisiva limpia, y es METODOLOGÍA, no sistema.**
- [`syslab-cl/CIE-O-3.1`](https://github.com/syslab-cl/CIE-O-3.1) (Chile) — catálogos oficiales de
  **topografía y morfología de la CIE-O 3.1**. ⛔⛔ **Su `LICENSE` son 132 BYTES TRUNCADOS en unos
  puntos suspensivos literales: 14 palabras donde MIT tiene 162 (Trend 62).** El README afirma MIT en
  prosa y declara publicar sólo «datos derivados». ⚠️ **Y la CIE-O es obra de la OMS/IARC, así que el
  derecho del CONTENIDO es una pregunta aparte y mayor. NO REDISTRIBUIR hasta resolver ambas.**
- **Brasil, el mayor volumen de la región, con el dato del RHC del INCA ya trabajado por la comunidad
  y SIN LICENCIA en los dos casos:**
  [`natpaiva/qualidadedados_rhc`](https://github.com/natpaiva/qualidadedados_rhc) (completitud e
  inconsistencias de los **Registros Hospitalares de Câncer**) y
  [`dnksaraiva/painel-cancer-ovario`](https://github.com/dnksaraiva/painel-cancer-ovario) (RHC
  2008–2022, pusheado **2026-11-30**). ⇒ **El análisis de CALIDAD del dato del RHC ya existe: el hueco
  es el CANAL, no el panel.**
- [`Analytics-Unisanitas/breast-cancer-pathology-information-extraction`](https://github.com/Analytics-Unisanitas/breast-cancer-pathology-information-extraction)
  (Colombia, **sin licencia**, 2026-08-25) — extracción estructurada de patología de mama en texto
  libre. **Es la tarea de `P79` resuelta académicamente y no redistribuible.**
- [`estebannl/cancer-chile`](https://github.com/estebannl/cancer-chile) (**sin licencia**) sobre los
  **Registros Poblacionales de Cáncer de Chile 1998-2019**, y
  [`GuiAlDuS/CancerCR`](https://github.com/GuiAlDuS/CancerCR) (**GPL-3.0**, parado desde 2018) sobre el
  **Registro Nacional de Tumores de Costa Rica**.

**La red que hace la región invertible:** el nodo latinoamericano de la **GICR** de la **IARC** apoya
registros en **19 países de habla hispana y portuguesa**, con el **INCA** de Brasil entre los
institutos nacionales. ⇒ **Un entregable sobre `CanReg5` no es una apuesta local: es la red que la
región ya usa (`P84`).**

**Investigación regional reciente, con su tamaño declarado para que nadie la infle:** investigadores
de la **Universidad de Chile** y la **Universidad de Concepción** publicaron (abril de 2026) la
primera base latinoamericana de imagen para seguimiento tumoral con IA — **1.246 lesiones segmentadas
de 58 tomografías de 22 pacientes**, y **la propia nota dice que no entrega aún una herramienta
clínica lista para usar**. ⚠️ **22 pacientes: es una semilla, no un activo de producto. NO SE CITA
COMO CAPACIDAD REGIONAL.** Carga de enfermedad para dimensionar: Brasil **60.118** casos nuevos y
**28.884** muertes de cáncer colorrectal; Argentina **15.863** casos nuevos; Chile **6.778**.

**Línea de venta de la región, en una frase:** Chile tiene la ley, el reglamento y **un fallo
certificado por su propio auditor**; Brasil tiene el volumen y la comunidad de calidad de dato ya
activa. ⇒ **Se entra por el canal de notificación obligatoria (`P82`), nunca por el panel.**
⚠️ **HUECOS DECLARADOS: Argentina sin marco de registro localizado en este plano (y `AtemisIA`, la
herramienta de mamografía citada como integrada a programas públicos de tamizaje, viene de un blog
comercial y NO la verifiqué contra la fuente de OPS); México, Perú y Colombia sin medir en este
plano; y la vigencia 2026 del registro chileno sin resolver.**

#### Enfermedad rara, Portaria 199 y la jerarquía normativa (c26, 2026-12-07) — ★★ LA POLÍTICA BRASILEÑA DEL PLANO VIVE EN UNA **PORTARIA**, Y ES EL PROPIO LEGISLADOR QUIEN ARGUMENTA QUE ES REVOCABLE

- **Brasil, medido:** la **Portaria GM/MS nº 199, de 30 de enero de 2014**, instituyó la **Política
  Nacional de Atenção Integral às Pessoas com Doenças Raras** y aprobó sus directrices en el SUS. Su
  **artículo 3** define enfermedad rara como la que afecta a **hasta 65 personas por cada 100.000**.
- 🥇 **Y el dato que decide cómo se construye: existe el `Projeto de Lei 4.997/2024` para convertir en LEY
  lo que hoy es portaria, con audiencia pública en la Cámara el 18-03-2026, y su autora argumenta
  expresamente que la previsión por portaria es FRÁGIL Y PUEDE EXTINGUIRSE EN CUALQUIER MOMENTO.**
  ⇒ ***ES LA PRIMERA VEZ EN ESTA KB QUE LA DEBILIDAD DEL INSTRUMENTO NO LA INFERIMOS NOSOTROS NI LA
  CERTIFICA UN ÓRGANO DE CONTROL: LA ARGUMENTA EL LEGISLADOR QUE INTENTA ARREGLARLA. CONSECUENCIA
  CONTRAINTUITIVA Y DIRECTA: NO SE CONSTRUYE UN ENTREGABLE DE CUMPLIMIENTO SOBRE LA PORTARIA 199, PORQUE
  SU JERARQUÍA ESTÁ EN DISPUTA ABIERTA. SE ANCLA EN LA DEFINICIÓN EPIDEMIOLÓGICA (65/100.000), QUE ES
  ESTABLE SEA CUAL SEA EL VEHÍCULO LEGAL.***
- **Mercado adyacente verificado:** el **STF** abrió una excepción para **medicamentos huérfanos** de
  enfermedades raras y ultrarraras, **dispensados de la exigencia de pedido de registro en Brasil**.
- 🔴 **La capa de código, medida en los DOS idiomas de la región: `enfermedades raras` → 23 ingenuos,
  muestreados todos 0–2★ y SIN licencia, casi todos trabajos de fin de grado (`TFG`, `ERarasKD`);
  `doenças raras` → 18, con exactamente DOS piezas con licencia legible:**
  [`josircg/saudesraras`](https://github.com/josircg/saudesraras) (**EUPL-1.2**, 13.865 B /
  `6e5399ad2f45`, 1★) y [`albertolopes/apemigos`](https://github.com/albertolopes/apemigos) (**MIT**,
  2026-12-02, 1★). **Contra 1.640 en inglés.** ⚠️ **Y la curiosidad que vale registrar: la única
  plataforma brasileña del plano está bajo la licencia pública de la UNIÓN EUROPEA. `EUPL` ya tenía 19
  apariciones en esta KB: no es forma nueva, es COLOCACIÓN nueva.**
- **Oportunidad:** **la TABLA DE EQUIVALENCIA REGIONAL como entregable** (receta `P90`), porque con ~41
  filas regionales de las que 2 tienen licencia **no hay nada que bifurcar**. Columna obligatoria y es la
  lección del pase: **JERARQUÍA NORMATIVA del instrumento, no sólo su nombre.**
- ⚠️ **Huecos declarados sin rellenar: Chile (Ley Ricarte Soto), Argentina (Ley 26.689), México y
  Colombia NO SE PUDIERON VERIFICAR — la búsqueda devolvió sólo material brasileño, y lo digo en vez de
  inventar cuatro filas. La tabla sale con Brasil instrumentado y cuatro CASILLAS ABIERTAS.**


#### Rehabilitación, CIF y el deber que vive en el BPC (c27, 2026-12-08) — ★★★ BRASIL **SÍ** OBLIGA A USAR LA CIF, PERO EN **ASISTENCIA SOCIAL Y NO EN SALUD** — Y ESO CAMBIA QUIÉN ES EL COMPRADOR

**El deber brasileño existe, es vigente, y está en el ministerio que esta KB no estaba mirando.** La
**Portaria Conjunta MDS/INSS nº 2/2015** determina que la evaluación de la persona con discapacidad para
el **BPC** (*Benefício de Prestação Continuada*) se base en **componentes de la CIF**. Es una obligación
**en vigor y estrecha**: cubre el beneficio asistencial, no la atención sanitaria.

En salud, la **RCPD** (*Rede de Cuidados à Pessoa com Deficiência*, **Portaria nº 793/2012**) **toma en
cuenta** la CIF en el ámbito del SUS **sin imponerla**. Y un **PL que haría OBLIGATORIA la CIF como
referencia de evaluación de deficiencias fue aprobado EN COMISIÓN** (Comissão de Defesa dos Direitos das
Pessoas com Deficiência), con previsión de que el Ejecutivo cree instrumentos basados en la CIF
**adaptada a Brasil** — noticia de **~900 días**, y **la situación actual del proyecto NO ESTÁ
CONFIRMADA**. **Aprobación en comisión no es ley en vigor.**

🟢 **SEGUNDA CONFIRMACIÓN EN DOS PASES CONSECUTIVOS DEL MECANISMO QUE c26 REGISTRÓ COMO TREND 77.** c26
lo midió en enfermedad rara (**Portaria GM/MS 199/2014** + **PL 4.997/2024**, con el propio legislador
argumentando que la portaria es revocable); c27 lo mide en rehabilitación (**Portaria 793/2012** +
**Portaria Conjunta 2/2015** + PL en comisión). ⇒ **Dos planos independientes, el mismo patrón
normativo: en Brasil la política del plano vive en un instrumento INFRALEGAL y el legislativo intenta
endurecerla. Es una propiedad del ORDENAMIENTO BRASILEÑO, no del plano.**
**Consecuencia contractual directa: el ancla de un contrato en Brasil no puede ser la portaria —
tiene que ser el ACTO ADMINISTRATIVO que la portaria exige**, porque el acto sobrevive a la revocación
del instrumento.

🔵 **LA HIPÓTESIS MÁS ACCIONABLE DEL PASE, Y LA DEJO SIN VERIFICAR PORQUE NO LA VERIFIQUÉ: si quien
obliga a usar la CIF en Brasil es la asistencia social (BPC/INSS) y no el SUS, entonces el comprador de
un codificador CIF brasileño PROBABLEMENTE NO ES EL HOSPITAL: ES EL PERITO DEL INSS.** Eso cambia el
canal de venta, el volumen (una evaluación por solicitante, no por episodio) y el requisito de
auditabilidad (acto administrativo recurrible). **No lo confirmé. Es la primera cosa que haría el
próximo pase que vuelva aquí.**

**La oferta de código de la región en este plano: CERO.** No hay ni un repositorio latinoamericano de
CIF, de rehabilitación o de evaluación de discapacidad en los censos corridos. El único hallazgo
adyacente es [`dhinojosac/ui-fim-test-app`](https://github.com/dhinojosac/ui-fim-test-app) — «aplicación
para aplicar el test **FIM** a usuarios en salas de rehabilitación por terapeutas ocupacionales» —
**sin licencia, 0★, y parado desde 2019-01-20**. ⇒ **La región tiene el deber más antiguo y verificable
del plano (2015) y cero código encima, que es exactamente la forma que c24 encontró con IRAS/ANVISA.**

**Contexto (fuente secundaria, y es floja en regulación):** **IMARC** sitúa el mercado latinoamericano de
IA en salud en ~**0,59 B USD (2025)** proyectado a **4,43 B USD (2034)**, CAGR **25,06 %** — pronóstico
de proveedor. Para **Brasil**, un artículo de la IBA (mayo de 2026) señala que **la falta de regulación
específica genera inseguridad jurídica, sobre todo en responsabilidad**, con el consejo médico regulando
el uso por el profesional y **ANVISA** y **ANPD** regulando la tecnología. Ministerios de **Argentina,
Brasil, Chile y Colombia** han lanzado iniciativas de fomento; las restricciones recurrentes son
**escasez de expertos, regulación fragmentada y desconfianza** en servicios digitales.

⚠️ **HUECOS QUE DECLARO EN VEZ DE RELLENAR: no verifiqué la tramitación actual del PL** (habría que abrir
`camara.leg.br` y el DOU); **no leí ni la Portaria 793/2012 ni la Portaria Conjunta 2/2015** — ambas por
comentario; **no censé el CUD argentino** (Certificado Único de Discapacidad), que es el instrumento
hermano más obvio de la región y **quedó sin tocar**; y **México, Chile, Colombia, Perú y Uruguay no se
censaron en este plano.** **La consulta se corrió en PORTUGUÉS y devolvió sólo material brasileño: el
cero latinoamericano de este pase es un cero A CONFIANZA PORTUGUESA, y falta la pasada en español**, que
es exactamente la disciplina que los pases 22–25 establecieron como obligatoria.

#### Dosis de radiación, NRD y RDC 611 (c28, 2026-12-09) — ★★ BRASIL TIENE INSTRUMENTO **Y ADEMÁS TIENE EL CÓDIGO**: LAS DOS PIEZAS MIT DE EXTRACCIÓN DE DOSIS DEL PLANO SON BRASILEÑAS, Y FUERA DE BRASIL LO MEDIDO ES UNA **AUSENCIA DE NORMA**

**Brasil — el instrumento:** **RDC ANVISA nº 611/2022**, vigente desde 2022 (requisitos sanitarios de
organización y funcionamiento de los servicios de radiología diagnóstica o intervencionista), exige que,
para optimizar las exposiciones médicas, **se consideren los niveles de referencia de diagnóstico (NRD)
de pacientes adultos Y pediátricos**. ⚠️ **Y la forma importa para el producto: los VALORES NUMÉRICOS no
están en la resolución, viven en DOCUMENTOS COMPLEMENTARIOS de ANVISA** (una tabla reproducida por la
ABFM da, por ejemplo, **CTDIvol de 70 mGy** como referencia de cabeza en adulto típico — **a 3 mGy del
valor japonés de 67 mGy, que es la comparación internacional más barata que deja este pase**).
Reparto de competencias: **ANVISA** y **CNEN**; **CNEN NN 3.01** (revisada 2024) fija **20 mSv/año** para
trabajador expuesto y **1 mSv/año** para público. Un artículo de 2026 de la *Revista Brasileira de Física
Médica* confirma que **la RDC 330 fue sustituida por la RDC 440 y que la 611 sigue vigente**, sin señales
de actualización en 2026.

**Argentina — y esto es una medición, no un silencio:** **busqué norma de NRD de la ARN y no existe
localizable.** La **AR 8.2.4** que aparece en las búsquedas es de **fuentes radiactivas no selladas en
medicina nuclear** — otro asunto —, y la propia ARN declara que sus **guías regulatorias son de carácter
ASESOR**, con recomendaciones para cumplir las normas vinculadas. La referencia operativa de la región es
**ICRP 135**, no un instrumento nacional. **Chile:** sólo un artículo de la *Revista Chilena de
Radiología* (2019) describiendo los NRD como herramienta.

⇒ ***!!! **LA INVERSIÓN DEL PASE, Y ES LA SEGUNDA DE LA FLOTA EN DOS DÍAS: DE LAS CINCO PIEZAS ADOPTABLES
DEL PLANO EN TODO EL MUNDO, **DOS SON BRASILEÑAS** — `glhrmbg/DICOMDoseExtractor` (MIT canónico 1.080 B,
descripción en portugués, extrae dosis de **DICOM SR de TC y mamografía**) y `gabrielamaroufrj/OpenZoe`
(MIT canónico 1.070 B, escritorio para **físicos médicos**, usuario apuntando a la **UFRJ**). La región a
la que esta KB atribuye la capa de código más débil aporta el **40% del código permisivo del plano**, y lo
hace en el único país de la región con instrumento.*** !!!*** 🔵 **`financial` c28 midió lo mismo con otra
forma: LATAM con más criptografía post-cuántica en producción que tres regiones. **Dos industrias, dos
días, el mismo desmentido: la debilidad de LATAM no está en la capa de código.**
⚠️ **Y el límite honesto: las dos piezas están a 0★ y 0 forks. Hay código, no hay comunidad ni soporte.**

⇒ **LA OPORTUNIDAD: Brasil es el único mercado del plano donde el proveedor puede llegar con código de la
propia región y una obligación vigente que nombra NRD adulto y pediátrico.** Y el hueco está localizado:
**los umbrales numéricos viven en documentos complementarios, no en la norma** ⇒ **la tabla de
equivalencia magnitud→autoridad→umbral (`P102`) es MÁS necesaria aquí que en ninguna otra región**, porque
el obligado tiene que ir a buscar la cifra a otro documento cada vez.

⚠️ **LÍMITES: `anvisa.gov.br` y `argentina.gob.ar` no resuelven desde este entorno** (Trend 95); la RDC
611 y la CNEN NN 3.01 están citadas por **PDF alojado por terceros y blogs del sector**, y **la tabla de
NRD de ANVISA la vi reproducida por la ABFM, no en el documento de ANVISA.** **México (COFEPRIS),
Colombia, Chile y Perú: NO CONSULTADOS** (`G28-7`). **La consulta se corrió en ESPAÑOL con términos
brasileños y argentinos; el cero de México y Colombia es un cero NO BUSCADO, no un cero medido.**

#### Lista de espera y tiempo máximo garantizado (c29, 2026-12-10) — 🥇 **LATAM NO LLEGA ÚLTIMA: CHILE TIENE LA CONSECUENCIA JURÍDICA MÁS FUERTE DE LAS ONCE JURISDICCIONES MEDIDAS.** LO QUE FALTA AQUÍ NO ES LA NORMA, ES EL SOFTWARE

**Chile — el derecho exigible, y es lo más fuerte del plano entero en términos jurídicos.** La **garantía
de oportunidad** del **GES (ex AUGE)** fija un tiempo máximo por problema de salud garantizado — **90
problemas en 2026**, tras las tres incorporaciones del nuevo decreto GES de 2025 (tratamiento
farmacológico tras alta por cirrosis hepática; tratamiento hospitalario de menores de 15 años con
depresión grave refractaria o psicótica con riesgo suicida; cesación del consumo de tabaco desde los 25
años). **Si el primer prestador no atiende a tiempo, el asegurador DEBE designar otro, y el plazo
contempla ese traspaso.** El afiliado reclama por **incumplimiento de garantía de oportunidad** y, si
vuelve a fallar, **escala a la Superintendencia de Salud.**
🔴 **Y hay cifra oficial del propio obligado: con corte a 2026-06-30, 68.878 garantías de oportunidad GES
RETRASADAS** en los 29 Servicios de Salud y Hospital Digital (Glosa N.º 06, MINSAL). **En paralelo, la
lista No GES: 2.088.245 personas esperando primera consulta de especialidad a marzo de 2026**, con las
consultas nuevas bajando y **las intervenciones pendientes subiendo.**

**Colombia — umbrales por especialidad, fijados en 2025 y en Fase I.** La **Resolución 2117 de 2025** del
Ministerio de Salud adoptó el **Modelo de Gestión de Tiempos de Espera (MGTE)**, y la **Circular Externa
038 de 2025** fijó los estándares de oportunidad evaluables en la **Fase I (meses 0-6)**: **pediatría 5
días · obstetricia 8 · ginecología 10 · psiquiatría 10 · medicina interna 15.**

**Brasil — no hay máximo nacional localizado, y por eso la fila se gestiona con ROBOTS.** El **SISREG** del
**DATASUS** regula camas y citas del SUS y **mide** el tiempo medio de espera por procedimiento en cada
central de regulación, pero **no se localizó norma federal que fije un máximo.** Estado medido: en **Río de
Janeiro**, más de **1 millón** de solicitudes esperando agendamiento y una espera media de **122 días**
para atención especializada, **un 62,6 % más que los ~75 días de 2023**. En **Amazonas**, un diputado
federal formalizó en junio de 2026 denuncias ante la SES-AM y el **MPAM** por **esperas superiores a un año
y fallos técnicos recurrentes** del sistema estatal.
⇒ ***!!! **Y AQUÍ ESTÁ EL HALLAZGO DE FORMA DE LA REGIÓN (`Trend 108`): DONDE EL REGULADOR NO PUBLICA NI
DATO NI API, LA OFERTA ABIERTA APARECE COMO ROBOT CONTRA LA PANTALLA DEL ESTADO.** `SISREG` devuelve **96
repositorios** y lo que hay es **RPA**: [thais-bm/Sisreg-Bot](https://github.com/thais-bm/Sisreg-Bot)
(consultas al SISREG de Manaos **desde Discord, con Playwright**, sin concesión),
[Mrpac6689/AutoReg](https://github.com/Mrpac6689/AutoReg) (operación automatizada concomitante de SISREG y
G-HOSP en Río Branco, **GPL-3.0 bilingüe, empujado 2026-12-04**) y
[isamartins-engcomput/portalTransparencia-SISREG-CR](https://github.com/isamartins-engcomput/portalTransparencia-SISREG-CR)
(**el portal de transparencia de las filas que el obligado no publicó**, escrito por terceros, sin
concesión). **Techo de la órbita: 5★. Ni un cliente de API, porque no hay API.*** !!!***

**Costa Rica — y es un diseño distinto que conviene conocer.** Un decreto de 2026 **prioriza por RIESGO
CLÍNICO en lugar de por tiempo de espera solamente**, con los casos más urgentes a resolver en **menos de
24 horas**, sobre un fondo de **más de 1,4 millones de personas** esperando cita o procedimiento.
⇒ **Es la única jurisdicción del plano que sustituye el orden temporal por un orden clínico declarado.**

**México, Argentina y Uruguay: BUSCADOS Y NO ENCONTRADOS** (`G29-7`). La consulta que devolvió limpiamente
Colombia, Chile, Brasil y Costa Rica **no devolvió nada de los tres.** No concluyo que no exista norma:
concluyo que **no es localizable con la consulta que sí funcionó para los otros cuatro.**

##### Opportunities — la norma está, el software no · LATAM

- 🥇🥇🥇 **`P105`: el EXPEDIENTE de la garantía GES incumplida, y el entregable no es un cuadro de mando.**
  Chile es la única jurisdicción del plano donde el incumplimiento **genera un derecho con ruta de reclamo
  administrativa**, así que lo que hay que producir es **el expediente que esa ruta necesita**: problema
  GES, fecha de confirmación diagnóstica, umbral aplicable, prestador asignado, designación alternativa y
  el reloj. **Piezas: [NHSRwaitinglist](https://github.com/nhs-r-community/NHSRwaitinglist) (MIT, teoría de
  colas) para dimensionar capacidad por problema + [dhis2/dhis2-core](https://github.com/dhis2/dhis2-core)
  (BSD-3-Clause, empujado el día de este pase) como agregación territorial** — **DHIS2 ya es el canal de
  reporte en la región, así que no se introduce herramienta nueva.** 🔵 **Y hay cifra para dimensionar la
  venta sin pedir dato al cliente: 68.878 garantías vencidas.**
- 🥇🥇 **Brasil: escribir en MIT el equivalente de los robots que ya existen.** Es la única parte del plano
  donde el nivel de entrada abierto está **realmente ocupado** — y **ninguna de las dos piezas vivas es
  adoptable: `AutoReg` es GPL-3.0 y `Sisreg-Bot` no tiene concesión.** ⚠️ **Y decirlo con el riesgo
  delante: la RPA contra un sistema estatal depende de que la pantalla no cambie, no tiene contrato de
  interfaz, y la vía sostenible es pedir la API.** El puente es honesto como transición, no como producto.
- 🥇 **Colombia: los cinco umbrales por especialidad son CONFIGURACIÓN inmediata** (`P103`), y la Fase I
  del MGTE da una ventana de adopción con el regulador ya comprometido.
- 🥇 **Costa Rica: el motor de priorización por riesgo clínico es el mismo artefacto que Australia
  necesita** (`P106`), con el signo invertido — allí se audita la categoría asignada, aquí se **produce**.
  **Una pieza, dos mercados.**
- ⚠️ **Hueco nominado y barato: México, Argentina y Uruguay con consultas en el idioma y la terminología
  locales** («oportunidad», «turno», «interconsulta»), que es lo que faltó en este pase.

#### Denegación y apelación de reclamaciones — la **glosa** (c30, 2026-12-10) — 🥇🥇🥇 **CUARTO PASE CONSECUTIVO EN QUE LATAM NO LLEGA ÚLTIMA, Y AQUÍ GANA A EE. UU. EN SU PROPIO TERRENO: BRASIL PUBLICA LA TABLA DE CÓDIGOS DE DENEGACIÓN QUE CMS DEJÓ EN UN COMITÉ PRIVADO**

**La obligación, y es la mejor estructurada del pase en cualquier región.** En Brasil la denegación
se llama **glosa** y el recurso contra ella **recurso de glosa**. La **ANS** —el regulador— publica
ella misma:

| Pieza | Qué es | Estado |
|---|---|---|
| **Padrão TISS** | El estándar obligatorio de intercambio entre prestadores y operadoras | versión vigente **julho/2026** |
| **Tabela 38** | 🥇 **La tabla de CÓDIGOS DE GLOSA**: `3018` = *evento glosado por auditoria (especificar)*; `1427` = *necessidade de auditoria médica* | `1427` **vigente en la competência 202609** |
| **RN 503/2022** | Obliga a que el **contrato** fije las hipótesis de glosa y **los plazos de contestación y de respuesta** | vigente |
| **RN 497/2022** *o* **501/2022** | La norma que gobierna el padrão TISS | ⚠️ **dos fuentes, dos números para la misma norma (`G30-1`)** |

⇒ **Compárese con North America: allí el conjunto CARC/RARC lo mantiene un comité privado (X12/WPC) y
`"claim adjustment reason code"` da CERO repositorios en el mundo. Aquí el regulador publica el
vocabulario del veredicto Y el derecho de réplica.** 🥇 **Es la inversión más limpia del prior de esta
flota que este pase produce.**

**Y la oferta abierta sobre esa obligación es CERO:**

| Consulta `search/repositories` (entrecomillada) | Repos |
|---|---|
| `"tabela 38"` | 🔴 **0** |
| `"codigo de glosa"` | 🔴 **0** |
| `"glosa TISS"` | 2 |
| `"recurso de glosa"` | 6 |
| `"auditoria de contas medicas"` | 2 |
| `"glosa hospitalar"` | 5 |
| `"faturamento hospitalar"` | 15 |

**El techo de TODA la capa TISS es [marcosgugs/tiss-ruby](https://github.com/marcosgugs/tiss-ruby):
3★, MIT verbatim (`LICENSE.txt` 1.080 B, inv `dfc9fee713cb`), y SIN EMPUJES DESDE 2022-05-04.**
⇒ **Obligación nacional, codificada, con plazo contractual y con tasa publicada — y el mejor
artefacto abierto del mundo para ella tiene tres estrellas y lleva tres años y medio parado.**

⚠️ **Y la trampa de censo que casi me hace perder el plano: `glosa` como token único devuelve 1.832
repos y los de cabecera son GLOSARIOS** —[carpentries/glosario](https://github.com/carpentries/glosario)
133★, [glosa/glosa-server](https://github.com/glosa/glosa-server) 82★ Apache,
[Hypertopic/HyperGlosae](https://github.com/Hypertopic/HyperGlosae) 18★— **nada sanitario.** Es
**captura semántica**, no inflación por comillas (`Trend 121`). **Un censo en inglés jamás encuentra
este plano, y un censo por token único lo encuentra y lo cuenta mal.**

**Las cifras del plano en la región.** El manual de credenciado de **Amil** de **enero de 2026** fija
el recurso **en 90 días desde la fecha de pago de la conta de origem** (⚠️ **es la regla de UNA
operadora; el contrato manda, RN 503/2022**). El observatorio **Anahp** da una **glosa media
hospitalaria del 1,96 % en 2024** (⚠️ **cifra de 2024 citada a través de un tercero, `G30-5`**).

**El resto de LATAM: NO MEDIDO, y lo digo (`G30-10`).** **Colombia** tiene régimen propio de glosas y
**no lo consulté**; de **México** (IMSS/ISSSTE), **Chile** y **Argentina** tampoco. En gobernanza de
IA, lo localizable es marco general y contradictorio: el proyecto brasileño **PL 2338** fue aprobado
por el Senado en 2024 y **sigue frenado en la Cámara** según una investigación de Derechos Digitales,
mientras un blog de cumplimiento lo describe **en fase de implementación con la ANPD como autoridad**
(⚠️ **la segunda fuente es menos fiable; no citar el estatus legislativo**). En **Colombia**, de al
menos diez iniciativas de 2024-2025 **nueve fueron archivadas** y sólo avanzó la **Ley 2502 de 2025**,
sobre suplantación de identidad. **ANVISA** tiene marco de software médico con algoritmos de
diagnóstico; **Colombia** rige telemedicina por **Resolución 3100** y datos sensibles de salud por la
**Ley 1581 de 2012**.

##### Opportunities — el hueco más limpio del pase, y es brasileño · LATAM

| Oportunidad | Por qué ahora | Pieza de partida (licencia por bytes) | Patrón |
|---|---|---|---|
| 🥇🥇🥇 **El motor de recurso de glosa sobre la Tabela 38, escrito en MIT** | **Obligación nacional + tabla publicada por el regulador + plazo contractual + tasa publicada, y `"tabela 38"` = 0 repos.** El techo de la capa está parado desde 2022 | [marcosgugs/tiss-ruby](https://github.com/marcosgugs/tiss-ruby) **MIT verbatim** (hay que revivirlo) + [jf-tech/omniparser](https://github.com/jf-tech/omniparser) **MIT verbatim 1.084★** (el TISS es XML y omniparser lee XML con esquema) | 🥇 **`P113`** |
| **El reloj de vencimiento del recurso** | El plazo es **contractual y por operadora** (Amil: 90 días desde el pago): un recurso vencido es dinero perdido sin apelación posible | tabla de plazos por operadora + el motor de `P113` | **`P113`** |
| **La economía de reutilizar el parser entre geografías** | 🟢 **La MISMA pieza MIT sirve al 835 norteamericano y al TISS brasileño**: un solo parser permisivo, dos mercados regulados | [jf-tech/omniparser](https://github.com/jf-tech/omniparser) **MIT verbatim**, inv `244c9ed9d8b2` | `P110` + `P113` |
| **Medir Colombia y México** | Colombia tiene régimen de glosas propio y **cero medidas en esta KB** | consultas entrecomilladas en español, **nunca `glosa` a secas** (`Trend 121`) | hueco `G30-10` |
| ⚠️ **Lo que NO hay que vender aquí** | **Un producto importado de EE. UU.** Los códigos son otros (Tabela 38, no CARC), el plazo es contractual y no reglamentario, y el idioma del código de glosa es el portugués. **La arquitectura se reutiliza; el vocabulario, no.** | — | — |


#### c31 · Cribado de retinopatía diabética — 🥇 **LATAM TIENE EL DESPLIEGUE NACIONAL MÁS ANTIGUO DEL MUNDO, Y ES EL ACTIVO COMERCIAL DEL PASE**

**Lo medido:** **`DART`, dentro del programa `Hospital Digital` del MINSAL de Chile, en producción
pública desde mayo de 2018** — el mismo mes en que la FDA autorizaba el primer dispositivo autónomo, y
**ocho años antes de que el UK NSC siga consultando**. Cifra reportada: **1.368.471** diagnósticos
(⚠️ prensa, sin período verificado, `G31-2`). Brasil: **no hay estrategia nacional de cribado de RD** y
la IA «sólo puede utilizarse para apoyar a profesionales médicos o en protocolos de investigación»;
un estudio de atención primaria en Porto Alegre dio **100 % de sensibilidad sin falsos negativos**
(⚠️ **n=134**, smartphone + IA, no es cifra de despliegue). México: sólo un **piloto en Jalisco** sin
fecha, **ningún instrumento nacional** (`G31-7`).

**La oportunidad, y es doble:**

1. 🥇 **El expediente del precedente chileno (`P118`)**, que es **el activo más vendible de este plano
   en las CUATRO regiones** — porque responde la objeción que mata estos proyectos («¿quién lo ha
   hecho de verdad, en un sistema público, a escala?») con un caso **latinoamericano y en español**.
   Para un cliente LATAM es además argumento de soberanía: el precedente es regional, no importado.
2. **Brasil, donde el hueco es de PROGRAMA, no de modelo:** existe el dataset nacional
   ([mBRSET](https://github.com/luisnakayama/mBRSET), capturado con **smartphone**, y BRSET), existe
   la prueba de que el smartphone basta, y **no existe la estrategia de cribado**. El entregable es el
   diseño del programa sobre atención primaria (Saúde da Família) con la pila de `P120` y el bucle de
   `P119`, respetando el límite declarado: **la IA apoya al médico, no decide**.

🥇 **Nota de substrato: LATAM aporta el único dataset retiniano regional del plano** —y es
`mBRSET`/`BRSET`, bajo **PhysioNet Credentialed 1.5.0** (DUA firmada; ⚠️ el *paper* dice CC BY 4.0 y
**manda PhysioNet**). Ver `P121`.
#### c32 · Farmacovigilancia — 🥇 **LATAM tiene la obligación MÁS NUMÉRICA del plano y CERO regla de IA sobre ella: el hueco más limpio y más defendible del pase**

⚠️ **Fuentes secundarias** (`Trend 138`: `gov.br`, 403; `G32-4`: texto consolidado de la RDC
406/2020 no leído).

- **Brasil (ANVISA), RDC 406/2020 + IN 63/2020 — y es un deber con números exactos:**

| Deber | Cifra |
|---|---|
| Evento adverso **grave** en territorio nacional | **15 días corridos** desde la recepción de la información |
| Situación de **urgencia** que afecte a la seguridad del paciente | **72 horas** |
| Evento adverso **no grave** | 🔴 **sin plazo** de envío a ANVISA |
| Conservación de notificaciones | **mínimo 20 años** |
| Autoinspección | preferentemente anual, **sin exceder 2 años** |
| Vía | **VigiMed**, sistema electrónico obligatorio de ANVISA |

- 🔴 **Y el hueco, que es el activo del pase:** una fuente sostiene que **ni ARCSA (Ecuador), ni
  ANVISA, ni COFEPRIS (México) han escrito ninguna regla de IA para farmacovigilancia**. Es una
  afirmación **negativa** de fuente única (`G32-8`) — pero si se sostiene, LATAM tiene **la
  obligación operativa cuantificada y ningún requisito que impida automatizarla**. 📌 **Es el
  inverso exacto de `c30`, donde siete estados de EE. UU. PROHIBIERON que la máquina firmase.**
- **Reglas de IA clínica que SÍ llegaron en 2026, y son todas de este año:** Brasil **CFM
  2.454/2026** (2026-08-26: clasifica la IA médica por riesgo y **obliga a registrar su uso y
  divulgarlo al paciente**); Colombia **Resolución 1644** (2026-07-31: IA en papel de apoyo al
  juicio clínico); Perú **D.S. 115-2025-PCM** (2026-09-10: IA que guía cribado, diagnóstico o
  pronóstico = alto riesgo) + **R.M. 903-2026/MINSA** sobre cómo el ministerio compra y opera IA;
  Paraguay, **Dinavisa Resolución 047/2026**, crea una unidad de IA. Un proyecto en el Senado
  brasileño para extender la regulación de IA a salud seguía pendiente de comisión.
- **Players y adopción:** planes nacionales de IA en Argentina, Brasil, Chile y Colombia; el plan
  federal brasileño es un programa de **cuatro años y 4.000 M USD**; **ADRES** (pagador público
  colombiano) puso en marcha en **julio de 2026** una plataforma de IA para analizar reclamaciones
  **con auditores humanos supervisando**; imagen diagnóstica es el caso de uso más maduro; un
  directorio cuenta **62 empresas de agentes de IA en salud** en la región.
- **Barrera estructural:** fragmentación de datos — historia clínica en papel o en silos.

##### Opportunities — el plazo de 72 horas y el expediente que la CFM obliga a guardar · LATAM

1. 🥇 **Las 72 horas de urgencia son el requisito que decide la arquitectura, y se vende solo.** Es
   el plazo más corto verificable de la región y **excluye la cola de revisión manual**. Receta:
   `P123` con triaje automático y escalado humano sólo sobre lo priorizado por
   [vigipy](https://github.com/Shakesbeery/vigipy) (MIT).
2. 🥇 **El expediente que la CFM 2.454/2026 obliga a guardar es un producto, no un trámite.** Brasil
   exige **registrar el uso de IA médica y divulgarlo al paciente**. Quien automatiza
   farmacovigilancia en Brasil necesita, por ley, el registro de que lo automatizó. **Se vende el
   registro junto con el motor** — el mismo patrón que `c30` encontró en el expediente de denegación.
3. 🥇 **El hueco de `G32-8` es el argumento más fuerte del pase, y hay que venderlo CON su
   incertidumbre:** «no hay regla de IA específica para farmacovigilancia en ARCSA/ANVISA/COFEPRIS
   **según una fuente que no hemos podido verificar en el regulador**; por eso proponemos diseñar
   contra la RDC 406/2020, que sí es numérica». **Honestidad que además es mejor ingeniería.**
4. ⚠️ **`VigiMed` tiene 13 repos en todo GitHub** (medido). No hay ecosistema: hay una pasarela y
   nada alrededor. **Es hueco de producto, no silencio de medición.**
5. 🔴 **Lo que NO hay en esta región, dicho explícitamente:** ni una pieza abierta brasileña,
   mexicana o argentina de farmacovigilancia con licencia permisiva verificada. Busqué el corpus
   (`pharmacovigilance`, 1.957 repos) y el techo del plano es estadounidense y está parado desde
   2024. **Mi predicción sellada `32-P8` acertó, y es el enésimo pase consecutivo en que acierta.**


#### c33 · UDI — 🥇🥇 **LATAM tiene el deber de MARCAR vivo ESTE AÑO y el de TRANSMITIR a TRES AÑOS DE DISTANCIA: vender el pipeline de presentación aquí es vender un cumplimiento que Brasil no debe todavía**

**Brasil es el plano, y su estructura es distinta a la de las otras tres regiones.** RDC 591/2021
fijó el calendario de UDI, **RDC 884/2024 lo prorrogó un año**, y la **IN 426/2026** creó la base
**SIUD** (secundario, con conflicto declarado en `G33-5`):

| Obligación | Clase IV | Clase III | Clase II | Clase I |
|---|---|---|---|---|
| **Marcado** en etiqueta/envase | 2025-07-10 | **2026-01-10** ✅ *vivo este año* | 2027-01-10 | 2028-01-10 |
| Marcado permanente (reutilizables) | 2027-07-10 | +2 años | +2 años | +2 años |
| **Transmisión de datos a SIUD** | **~2029** | | | **~2032** |

**SIUD + IN 426/2026 en vigor desde 2026-03-01** según varias fuentes, con la obligación de
transmitir el **UDI-DI antes de que el dispositivo llegue al mercado**; una nota de 2025 decía que
la IN aún no estaba publicada. 🔴 **Conflicto declarado, no resuelto (`G33-5`).**

⇒ 🥇🥇 **LA INVERSIÓN ESTRUCTURAL, Y ES LA FRASE VENDIBLE DEL PASE PARA LATAM: en Brasil el deber de
MARCAR llega AÑOS ANTES que el deber de TRANSMITIR.** Clase III ya debe llevar UDI en el rótulo
desde **enero de 2026**; la transmisión comercial escalonada no empieza hasta **~2029**. **En la UE
y en EEUU las dos mitades llegaron casi juntas; en Brasil están separadas por tres años.**
📌 **Por tanto el producto brasileño de 2026 es una herramienta de ETIQUETA Y MARCADO —generación,
validación y verificación del carrier— NO un pipeline de presentación a base de datos.** Vender hoy
un *submission pipeline* a SIUD es exactamente el error que `financial` pase 33 cazó al apuntar un
dosier de reservas a Brasil y que `legal` pase 37 cazó al apuntar un dosier del Anexo III a un
despacho privado: **vender un cumplimiento que la ley local no exige aún.**

🔴 **Oferta LATAM-origen: CERO.** No encontré ni un repositorio de origen latinoamericano para UDI,
RDC 591, SIUD ni ANVISA en todo el censo. `RDC 591` devuelve **0** ocurrencias en esta KB antes de
este pase y no localicé código. **Es el mismo patrón que `c32` midió en farmacovigilancia (un único
artefacto y archivado) y que el plano de identidad midió antes: la región con la obligación más
fechada es la que menos código produce.**

##### Opportunities — el expediente del MARCADO, no de la presentación · LATAM

1. 🥇 **Validador de carrier UDI para clase III brasileña, desplegable ya.** El deber está vivo
   desde 2026-01-10. Entregable: validación de UDI-DI + UDI-PI contra el estándar del emisor, con
   informe por SKU. Pila: [gs1/gs1-syntax-engine](https://github.com/gs1/gs1-syntax-engine)
   (Apache-2.0, 54★, es **del propio GS1**) + [galenzo17/gs1-go](https://github.com/galenzo17/gs1-go)
   (MIT, sin dependencias, cabe en un *sidecar*). **Ambos ya estaban en esta KB: aquí se reutilizan,
   no se descubren.**
2. **Preparación de clase II con 12 meses de margen.** El plazo es 2027-01-10: es la única ventana
   del plano donde se puede vender preparación en vez de remedio.
3. ⛔ **NO vender transmisión a SIUD como urgencia.** Está a ~2029 para clase IV y ~2032 para clase I
   (y esos plazos son de blog comercial, `G33-5`). **Ofrecerlo como deber inminente es falso.**
4. **El gancho que `c32` dejó servido y aquí aplica igual:** la CFM 2.454/2026 brasileña obliga a
   registrar el uso de IA y a comunicarlo al paciente ⇒ si se automatiza la verificación de UDI con
   IA, **el registro de que se automatizó es parte del entregable, por ley.**

#### Censo c35 (2026-12-13) — el plano del **HUB NACIONAL**: Brasil tiene el hub mandatado y FHIR-nativo, y el mayor repo permisivo de la región lleva **28 meses sin push**

**Lo que está acreditado:**

- **La RNDS es la plataforma oficial de intercambio de datos del SUS y establece HL7 FHIR como
  estándar de interoperabilidad para todo el sistema de salud**, junto a la *Estratégia de Saúde
  Digital 2020-2028* y al *Plano de IA 2024-2028*.
- **Una ordenanza del Ministerio de Salud de octubre de 2025 exige que los resultados de laboratorio
  se estructuren y se envíen a la RNDS.** ⇒ 📌 **Es el equivalente funcional del mandato australiano
  de patología, pero sin el gancho financiero de Medicare.**
- **ConecteSUS / Meu SUS Digital alcanza a más de 150 M de brasileños** (vacunación, resultados de
  exámenes, prescripción digital, resúmenes de atención). ⚠️ **Cifra de fuente comercial, no oficial.**
- **Regulación de IA: el PL 2.338/2023 pasó el Senado en diciembre de 2024 y sigue en la Cámara de
  Diputados** — **dos años.** Prevé a la **ANPD** coordinando un sistema nacional de IA con agencias
  sectoriales como **ANVISA**, que ya supervisa software como dispositivo médico y diagnóstico con IA.
- ⚠️ **La implementación del Plano de IA tiene como traba declarada la interoperabilidad de datos.**

**El estate de código, medido:**

| Capa | Qué hay | Lectura |
|---|---|---|
| Hub (RNDS) | [kyriosdata/rnds](https://github.com/kyriosdata/rnds) — `Apache-2.0` (11.357 B / `c71d239df917`), **51★**, push **2024-08-28** | ✅ **El mayor repo permisivo de LATAM en este plano** ⚠️ **28 meses sin push: es BASE, no dependencia.** Y es de un **individuo**, no del Ministerio |
| Token del plano | 🔴 `rnds` = **2.084 repos** y **sólo 1 de los 30 primeros es del plano** | 🔴 **El peor homógrafo del pase después de `spine`:** «RnD» = *Research & Development*, **RND** = *Random Network Distillation*, `react-rnd`. **No publicable como tamaño** (`R35-2`) |
| Estate del Ministerio | **No se encontró org de código del Ministerio da Saúde ni de DATASUS en este censo** | 🔴 **El operador del hub no publica.** Mismo patrón que los QHINs de EEUU, inverso al de India y Alemania |
| Mercado | **LATAM = 4-7 % del mercado global de IA sanitaria** según fuente (≈**$1,4 B** sobre un global de ≈$35 B). **La menor cobertura analítica de las cinco regiones** | ⚠️ Usar la **dirección**, no el punto: las estimaciones globales 2026 van de **$18 B a $56 B**, un factor **3,1×** |

**Oportunidades, por orden de valor:**

1. 🥇 **El mandato de laboratorio estructurado de octubre de 2025 es el encargo más concreto de la
   región, y nadie tiene el conector.** El único punto de partida permisivo (`kyriosdata/rnds`) lleva
   28 meses sin push ⇒ **se vendoriza y se mantiene, y eso es trabajo facturable, no deuda.**
2. 🥇 **El arbitraje regional que sigue vivo desde `c34` y este pase refuerza: Brasil es FHIR-nativo
   por mandato y la UE comprará el mismo artefacto en 2027-2031.** Construir el conector RNDS en
   Brasil y reusar la capa FHIR para el EHDS es el mismo código dos veces facturado (`P35-1`).
3. **La ventana del PL 2.338/2023: dos años en la Cámara.** ⇒ 📌 **Diseñar HOY la trazabilidad de
   accesos (institución, fecha, hora, finalidad, base legal) cuesta poco; añadirla cuando el PL pase
   es retroactivo y caro.**
4. ⚠️ **Lo que NO se puede prometer:** no hay substrato nacional abierto y mantenido (techo **51★** y
   dormido) y **el Ministerio no publica código**. **Un proyecto aquí construye su propia base, y eso
   va en la estimación.** Tampoco hay cifra oficial de cobertura: los 150 M son de fuente comercial.
#### Censo c36 (2026-12-15) — el plano del **PUNTO DE CORTE**: la región que **adoptó el estándar gratis** y el único hallazgo de instrumento que la hace invisible

**El deber, medido (secundario, `G36-1`):**

| País | Instrumento | Estado |
|---|---|---|
| **Brasil** | **BR-GLASS** (programa nacional de vigilancia, desde **2018**) + programa de **IRAS de ANVISA** | Vigente; **nada nuevo localizado en 2026** |
| **Brasil** | **Resolución CFM 2.454/2026** (febrero de 2026) | **En vigor desde 2026-08-10**: **supervisión humana obligatoria** y **derecho del paciente a rechazar** |
| **México** | Ley de protección de datos | **Derecho de oposición** al tratamiento automatizado que cause perjuicio |
| **Región** | — | **Ningún país de LATAM tiene aún un régimen de IA maduro y armonizado**; ministerios de **Argentina, Brasil, Chile y Colombia** con iniciativas |

🔴 **`G36-4` — BrCAST NO CORROBORADO.** Busqué explícitamente el comité brasileño de sensibilidad
antimicrobiana (afiliado a EUCAST) y **ninguna fuente de este pase lo menciona**. **No afirmo que
exista ni que no exista.** Es relevante porque, de existir, **colocaría a Brasil en el brazo del
estándar GRATIS** y cambiaría la lectura regional entera del plano.

🥇 **El hallazgo de instrumento que es de esta región aunque no sea de este plano, y que replica
fuera de su industria de origen lo que `financial` 40 midió:** **el índice de GitHub devuelve CERO
con diacríticos latinos.** Par pareado, obligatorio:

| Acentuada | Total | Sin acento | Total |
|---|---|---|---|
| `antibiótico in:name` | **0** | `antibiotico in:name` | **53** |
| `microbiología in:name` | **0** | `microbiologia in:name` | **121** |

**Control positivo:** `antibiograma in:name` = **9** (canal vivo). ⇒ 📌 **Un censo LATAM de este plano
escrito con acentos habría publicado la región como desierto por razones PURAMENTE ORTOGRÁFICAS.**
**Segunda industria en que se confirma; es el instrumento más barato y más devastador que tiene esta
flota.**

**Lectura comercial:** con **17 % de médicos** brasileños usando IA pero **sólo ~4 % de los
establecimientos** con implantación (TIC Saúde 2024, secundaria), el cuello de botella **no es el
clínico, es la institución**. Y la CFM 2.454/2026 añade el gancho que `c32`/`c33` ya identificaron:
**si se automatiza la interpretación, el registro de que se automatizó —y la supervisión humana— son
parte del entregable por ley.** ⇒ **En LATAM el `P36` se vende con el registro de auditoría por
delante, no con el motor.**
#### Censo c37 (2026-12-15) — el plano de la **ODONTOLOGÍA**: 🥇 **la región donde el regulador DOCUMENTA la exclusión en su propio informe — y donde la pieza clínica abierta se llama en español y es MIT**

🥇 **La exclusión no es inferencia mía: está en el informe de ANVISA.** Los servicios odontológicos
quedaron **fuera de la RDC 15/2012** de buenas prácticas, lo que la propia agencia describe como una
**«lacuna regulatória devido a exclusão dos serviços odontológicos»**. La **RDC 1.002/2025** vuelve a
traer a las clínicas odontológicas al perímetro regulatorio. La IA dental como producto cae en
**RDC 657/2022 (SaMD)** y **RDC 751/2022** (marco general); el ejercicio profesional lo norma el
**Conselho Federal de Odontologia (CFO)**, no ANVISA; y por encima siguen el **PL 2.338/2023** y la
**CFM 2.454/2026** sobre IA en medicina — con un análisis de marzo de 2026 advirtiendo de un
**«regime fragmentado de governança»**.

**Escala, y es el dato que cambia la conversación:** Brasil tiene **más de 450.000 cirujanos-dentistas
registrados, cerca del 20 % del total mundial** (fuente del sector, no censo oficial — declarado).
⇒ **La región con el carve-out mejor documentado es también la de mayor densidad profesional del
planeta.**

🥇 **Y el hallazgo de código es lingüístico: el ODONTOGRAMA es un artefacto de software en español y
portugués, y es PERMISIVO.** `odontograma` = **234 repos**, con cabeza **MIT verificada por bytes**:
[`bardurt/odontograma`](https://github.com/bardurt/odontograma) (**76★**, MIT 1.072 B),
[`Joabsonlg/odontograma`](https://github.com/Joabsonlg/odontograma) (**36★**, MIT 1.070 B, README en
portugués), [`siarcarse/odontograma`](https://github.com/siarcarse/odontograma) (11★, MIT 1.085 B),
más [`Xpertik/xpertik-odontograma`](https://github.com/Xpertik/xpertik-odontograma) (MIT, campo y
widget de Django para capturar odontogramas **FDI/ISO 3950**). **Compárese con el equivalente inglés:
`periodontal-chart`, cabeza de 36★ SIN licencia y parada desde 2013.**
⇒ 📌 **SEXTA confirmación de la ley regional de esta flota: una región no es delgada, es delgada EN UN
EJE. LATAM tiene 3★ en el plano asegurador de `financial` 40 y aquí tiene la ficha clínica dental
permisiva que el inglés no tiene.** ⚠️ **Ubicación por IDIOMA del README, que es más débil que la
afiliación documentada: se declara la base de la atribución.**

1. 🥇 **El odontograma MIT es reutilizable HOY y está en el idioma del cliente.** Es la pieza de UI
   clínica que ningún otro plano de esta KB tiene resuelta y en permisivo.
2. **El comprador probable es la CLÍNICA bajo RDC 1.002/2025**, no el pagador: la norma que acaba de
   moverse apunta al establecimiento.
3. ⚠️ **Lo que NO se puede prometer:** ninguna norma de IA **específica de odontología** del CFO
   (no localizada, `G37-5`), ni cifras de otros países de LATAM — **México, Argentina, Chile y Colombia
   NO fueron medidos en este plano** (`G37-5`). **El CUD argentino sigue sin tocar desde `c27`.**

#### Dermatología (`c38`, 2026-12-15) — 🥇🥇 **la región INVIERTE la ley regional de la flota: aquí LATAM tiene el instrumento MÁS ESPECÍFICO del plano**

**La ley acumulada de esta flota dice que «una región no es delgada, es delgada EN UN EJE», y LATAM
suele ser la delgada en código. En este plano LATAM es la región con la norma más específica de las
cuatro, y hay que decirlo porque contradice cinco pases de expectativa.**

- 🥇 **Instrumento REAL, fechado y específico: la Resolução CFM nº 2.454/2026**, que fija principios
  para el uso de IA en medicina. **Y la Câmara Técnica de Dermatologia del Consejo Federal de Medicina
  debatió explícitamente los límites ÉTICOS de las apps de IA para analizar imágenes de lesiones**,
  junto con la normativa sanitaria de ANVISA y las reglas de telemedicina. ⇒ **Es el único instrumento
  del plano en las cuatro regiones que viene de un órgano médico deliberando SOBRE DERMATOLOGÍA
  concretamente, en vez de sobre dispositivos de IA en general.**
- **Despliegue público real: CUTIS-AI**, desarrollado por el **Ministério da Saúde + Hospital Einstein**,
  para **triagem en atención primaria**, explícitamente **como apoyo a la decisión y sin sustituir el
  examen clínico**.
- **Investigación con pedigrí institucional:** estudio piloto de CNN para clasificar lesiones cutáneas
  en la **Revista Brasileira de Cancerologia (2026)**, del INCA; sus autores piden **ampliar la base de
  datos** y **crear interfaces para profesionales** — que es, literalmente, el hueco de producto que
  `verticals/solutions.md` midió en 6★.
- **Ensayo clínico en preparación:** **Procempa + Santa Casa de Porto Alegre**, para validar IA en
  detección temprana de cáncer de piel.
- **Nota de ejecución:** para llevarlo a la práctica hará falta **Ministerio de Salud + INCA + Sociedade
  Brasileira de Dermatologia** (declarado en nota de Agência Gov de febrero de 2026).

⇒ 📌 **El encargo LATAM es el más maduro del plano y es de INTEGRACIÓN, no de modelo:** hay norma
(CFM 2.454/2026), hay despliegue público (CUTIS-AI), hay ensayo (Porto Alegre) y hay un pedido escrito
de interfaz para profesionales. **Lo que falta es exactamente lo que no existe en abierto en ninguna
región: el envoltorio de servicio.**

🪦 **Hueco (`G38-3`): se buscó y NO se localizó norma de ANVISA específica de IA dermatológica ni de
teledermatología** — la referencia normativa encontrada es del **CFM**, no de ANVISA. **México,
Argentina, Chile y Colombia NO fueron medidos en este plano** (igual que en `c37`, `G37-5`), y **el CUD
argentino sigue sin tocar desde `c27`**.

#### `c39` — plano de la **AUDIOLOGÍA**: la única región con **mandato legal en movimiento** — y la que demuestra que el cuello de botella es la PLANTILLA, no la norma

🥇🥇 **Brasil es el único país del plano, en cualquier región, donde el instrumento es LEGISLACIÓN EN
TRÁMITE y la serie de cobertura está PUBLICADA.** El **Ministério da Saúde lanzó en noviembre de 2025
un nuevo Guía Nacional de Triagem Auditiva Neonatal (TAN)**, con indicadores de riesgo revisados para
orientar el cribado según el tipo de pérdida más probable en cada niño (fuente **primaria oficial**:
`gov.br/saude`). En paralelo, el **PL 3189/24** busca **obligar a todos los hospitales y maternidades
del país a realizar la TAN de forma gratuita**; tramita **en carácter conclusivo** en la Cámara de
Diputados y **aún debe pasar por el Senado** ⇒ **no es ley todavía y no se vende como tal.**

🥇🥇🥇 **El dato que convierte este plano en una venta, y es LATAM quien lo aporta:** un estudio
académico sobre **2012–2018** midió que la cobertura de TAN en Brasil pasó de **24,1 % a 67,6 %** y
concluyó que **sigue por debajo de lo recomendado y que se correlaciona con la INSERCIÓN DE
FONOAUDIÓLOGOS EN EL SUS.** 📌 **No es la ley lo que mueve la cobertura: es el profesional
disponible.** Brasil tiene el mandato más explícito de las cuatro regiones **y aun así no llega al
70 %** ⇒ **la restricción vinculante del plano está PROBADA, en serie temporal, por la única región que
publica la serie.** ⇒ **Para Globant esto reordena la propuesta entera: el entregable que mueve la
aguja es el que MULTIPLICA AL FONOAUDIÓLOGO (triaje de reteste, seguimiento de cohorte, captura en el
punto de parto), no el que mejora el clasificador.**

🔴 **Disciplina de cifras, porque aquí hay tres y no son comparables:** el estudio académico
(24,1 % → 67,6 %, 2012–2018) **es el único con método citable**. Un blog divulgativo reporta **42 % en
2023-2024 y 46 % en 2025 contra una meta oficial del 70 %**, y otra fuente secundaria atribuye al Guía
de 2025 una **meta de ≥ 95 % de nacidos vivos con reteste hasta el día 15 de vida.** ⚠️ **Las dos
últimas son secundarias; se publican como NO CITABLES en propuesta hasta verificarlas en el texto
oficial, y NO se promedian con la serie académica.**

🥇 **VOCABULARIO: esta región no llama al plano por su nombre, y un censo en «audiología» la pierde
entera.** En Brasil y buena parte de Hispanoamérica la profesión es **FONOAUDIOLOGÍA**, no audiología:
**`fonoaudiolog in:name,description` = 161 repos** (canal vivo), frente a **`audiologia` = 35**.
📌 **Instrumento nuevo y barato: en LATAM el término de censo correcto es el NOMBRE DE LA PROFESIÓN,
no el de la especialidad médica anglosajona** — una variante de la ley latina de `financial` 40 que no
es ortográfica sino **ocupacional**. 🔴 **Pero el substrato real es delgadísimo: la cabeza de
`fonoaudiolog` es `oerlandsen/FonoaudiologIA` con 0★ y NO hay un solo repo on-plane atribuible a LATAM
por afiliación documentada.** **Sexta confirmación de la ley regional de la flota: una región no es
delgada, es delgada EN UN EJE — la misma LATAM que aporta el ÚNICO dato causal del plano aporta 0★ de
código.**

🪦 **Hueco declarado (`G39-5`, heredero de `G38-3`): NO se localizó norma de ANVISA específica de
dispositivo auditivo con IA, ni instrumento alguno de MÉXICO, ARGENTINA, CHILE ni COLOMBIA** sobre
cribado auditivo o cobertura de audífono. **Todo el peso de la región recae en Brasil.**



#### Pase 2026-12-16 (c40) — diálisis: **la única región donde el cuello de botella está CUANTIFICADO y es la PLAZA**

**El instrumento es el censo de la SBN** (Sociedade Brasileira de Nefrologia), y Brasil vuelve a ser el
país que sostiene la región entera:

| dato | valor | año |
|---|---|---|
| Reparto por modalidad | **87,3 % hemodiálisis · 5,6 % diálisis peritoneal · 7,1 % hemodiafiltración** | censo SBN 2025 (datos de 2024) |
| Prevalencia / incidencia | **771 y 251 por millón de habitantes** | censo 2023 |
| Hemodiálisis sobre prevalentes | **88,2 %** | censo 2023 |
| Crecimiento | **+57,6 % de brasileños dependientes de hemodiálisis en diez años**; **>155.000 personas en diálisis** | 2023 |

**Y la presión de financiación es de este mes:**
- **2026-12-09**: las clínicas que prestan diálisis por el **SUS en Bahía** advierten de dificultades
  financieras que pueden **limitar la capacidad de atención y dejar sin plazas**. ABCDT, FENAPAR y SBN
  piden conjuntamente revisar la **Portaria nº 849/2026** para restaurar el cofinanciamiento estatal.
- **Portaria GM/MS nº 11.179 (2026-05-12)** y **nº 11.357 (2026-05-22)**: ajuste de **+4,4 %** en el pago
  de procedimientos de hemodiálisis y cambios en el Anexo XV de la Portaria de Consolidación.
- **La DP domiciliaria está infrautilizada**, y las causas declaradas son **preferencia histórica por la
  hemodiálisis, pago inadecuado a las clínicas del SUS y escasez de especialistas**.
- **2026-04**: la SBN abre **consulta pública para estandarizar la NOMENCLATURA de diálisis de
  mantenimiento**. 🥇 **Es el instrumento más accionable de la región: una ontología en movimiento es
  exactamente el momento en que un entregable de normalización tiene cliente.**

**Regulación de IA, medida:**
- **Brasil:** **Resolución CFM nº 2.454/2026** del Conselho Federal de Medicina regula el uso de IA en
  medicina. El marco general sigue siendo **fragmentado**.
- **Chile:** **Norma General Técnica N° 237** del Ministerio de Salud exige estándares de
  **interoperabilidad y ciberseguridad** a las plataformas de telemedicina, con **certificación del
  CENS**. ⚠️ **La fuente no muestra fecha: se cita como vigente sin confirmar, no como novedad de 2026.**
- **México:** 🔴 **no se localizó instrumento de IA sanitaria ni de telesalud. Hueco declarado.**

⇒ 📌 **El caso de negocio de LATAM NO es el cumplimiento ni el clasificador: es la PLAZA.** Con 87,3 % en
hemodiálisis de centro, DP domiciliaria infrautilizada por pago y personal, y clínicas avisando de falta
de vacantes en diciembre de 2026, **el entregable que mueve dinero es el turnado con restricción dura de
capacidad y lista de espera publicada** (`P128`). **Y el segundo es la normalización de nomenclatura,
porque la SBN la está escribiendo ahora mismo.**

🔴 **Atribución de código: LATAM es la ÚNICA de las cuatro regiones sin repo on-plane de organización
documentada.** Hay activos atribuibles **sólo por idioma**:
[`Elucenia/tool-estadiamento-kdigo`](https://github.com/Elucenia/tool-estadiamento-kdigo) (Apache-2.0,
0★, push 2026-10-06, «estadiamento» en portugués),
[`ArtilRobotics/LavadoPeritoneal`](https://github.com/ArtilRobotics/LavadoPeritoneal) (MIT, 0★) y
`pdecampossouza/peritoneal-dialysis-mesothelial-clustering` (MIT, 1★, push 2025-12-06). 📌 **Se publica
la base de atribución en la propia celda: idioma NO es afiliación, y mezclarlos fabricaría una región
que no se ha medido.**


#### Pase 2026-12-16 (c41) — plano de la **RADIOTERAPIA**: la región donde el caso de negocio es el ACCESO, no el cumplimiento

**El déficit, por país y con las contradicciones a la vista.**

| país | cifra | fuente declarada |
|---|---|---|
| **México** | **1,19 equipos por millón de habitantes** frente a los **3,5 por millón recomendados por la OCDE** | Academia Nacional de Medicina de México, vía Amexi |
| **México** | **Sólo Ciudad de México** alcanza el umbral mínimo IAEA de **4 equipos por millón**; **once estados tienen un único centro** y **Tlaxcala ninguno** | primer censo nacional de radioterapia |
| **México** | ⚠️ **CIFRAS EN CONFLICTO:** otra fuente calcula **326 aceleradores necesarios frente a 207 existentes**, con base de cálculo distinta. **Se publican las dos; no se promedian** | — |
| **Brasil** | **algo más de 250 aceleradores** en funcionamiento frente a **350–400 necesarios** ⇒ **déficit del 20–30 %**, concentrados en el **Sudeste y las capitales** | Sociedade Brasileira de Radioterapia + Ministério da Saúde |
| **Región** | **déficit de al menos 668 unidades de megavoltaje** en América Latina y el Caribe | *The Lancet Oncology* con datos IAEA, vía prensa |
| **Región** | ⚠️ **El propio estándar IAEA se cita de dos maneras**: un acelerador por cada **250.000** habitantes en una fuente y por cada **180.000** en otra | — |

**IAEA «Rayos de Esperanza» opera en LATAM** con centros ancla: **INCan (México)** e **InRad / Icesp
(Brasil)**, y la iniciativa trabaja en **República Dominicana, Honduras, México y Paraguay**.
🥇 **Ese programa es la puerta de entrada institucional de la región y es la ÚNICA de las cuatro
regiones donde el interlocutor es un organismo de acceso (IAEA) y no un regulador de producto.**

🔴 **G41-4 — No se localizó NINGÚN instrumento regulatorio de IA en radioterapia de ANVISA, COFEPRIS,
CML/CMF ni ningún otro regulador de la región en este pase.** Cuarta región, cuarto perfil distinto:
NA tiene autorización de producto, EMEA tiene batalla legislativa, APAC tiene norma nacional y
aprobación Clase III, **LATAM tiene un programa de ACCESO y ningún instrumento de producto.**

**Código on-plane — 4★ en total, y la región es la única sin UNA SOLA afiliación documentada:**

| repo | ★ | licencia | nota |
|---|---|---|---|
| [Flacozyabra/DICOM_TPS_Harmonizer](https://github.com/Flacozyabra/DICOM_TPS_Harmonizer) | 2★ | **MIT** (norm. 1.020 B / `fe2a9817987f`) · push **2026-12-03** | divide DICOM multiframe en cortes para TPS. **Atribución regional: NINGUNA. Se lista por el plano, no por la región** |
| [matshilario/monaco-dvh-templates](https://github.com/matshilario/monaco-dvh-templates) | 1★ | **MIT** · push 2026-10-27 | **descripción EN PORTUGUÉS**: genera templates de DVH Criteria de Elekta Monaco |
| [annynbadaracco/Automatizacion-de-controles-de-calidad-en-python](https://github.com/annynbadaracco/Automatizacion-de-controles-de-calidad-en-python) | 1★ | **MIT** · push 2025-10-17 | **descripción EN CASTELLANO**: automatiza controles de calidad **de un acelerador lineal** |

🔴 **G41-5 — LATAM es, por SEGUNDO plano consecutivo, la única región cuyos activos se atribuyen SÓLO
POR IDIOMA** (`G40-6` dijo lo mismo en diálisis). **Y la celda lo dice en vez de inventar la región.**

🥇 **SEXTA confirmación de la ley regional de la flota: una región no es delgada, es delgada EN UN
EJE.** LATAM tiene **4★ de código** y a la vez **el programa IAEA con dos centros ancla y un déficit
cuantificado país por país**: es la región **mejor documentada del pase en NECESIDAD** y la peor en
CÓDIGO. 📌 **Encuadre comercial que se deriva: en LATAM no se vende cumplimiento —no hay norma que
cumplir— se vende CAPACIDAD POR TURNO sobre el parque instalado.** Con 250 aceleradores en Brasil y
un déficit del 20–30 %, **cada hora de linac recuperada por automatización de QA o de contorneo vale
más que una máquina nueva que no está presupuestada**, y ese es el argumento que la región entiende.

⚠️ **MONOCULTIVO DE EVIDENCIA, reproducido por tercer plano:** de las seis cifras de esta tabla,
**ninguna viene de un informe IAEA actual recuperado en fuente primaria** — son prensa, asociaciones
profesionales y un análisis de Lancet citado de segunda mano. **No es razón para descartarlas; es
razón para decirlo en la propuesta.**

#### 🆕 `c43-M-LATAM` — el plano de la **FUNCIÓN RESPIRATORIA**: la región tiene el código en ESPAÑOL y no se le puede atribuir, y el instrumento del idioma se ROMPE aquí

| dato | cifra / hecho | fuente |
|---|---|---|
| Brasil | **Resolución CFM n.º 2.454/2026** sobre uso de IA por médicos; **sin ley de IA unificada**; ANVISA y ANPD reparten la supervisión del sistema como tecnología | análisis jurídico brasileño |
| México | **IMSS crea una comisión interna** para gobernar el uso ético y seguro de IA en sus operaciones | prensa sectorial |
| adopción | uso creciente en la práctica clínica **individual**, adopción **institucional** aún limitada (Brasil) | análisis jurídico |
| mercado | IA sanitaria LATAM **≈ 0,59 mil M USD (2025)** | IMARC |
| actores citados | **Dasa** (laboratorio de IA en radiología, Brasil) · Telepatía (apoyo a la decisión) · proveedores locales de HCE incrustando IA | prensa sectorial |

🔴 **EL HUECO DE ATRIBUCIÓN, DECLARADO Y NO MAQUILLADO.** Este plano SÍ tiene código en español y
portugués —[`FabricaAppU9/Espirometria`](https://github.com/FabricaAppU9/Espirometria) (7★),
[`Vanne11/FisioAccess`](https://github.com/Vanne11/FisioAccess) (**1★ MIT, push 2026-12-01**, el único
chasis permisivo VIVO de todo el plano), [`viniciusallmrepo/ai-spirometry-reporter`](https://github.com/viniciusallmrepo/ai-spirometry-reporter)
(1★, portugués), [`yarrib76/EspirometriaIA`](https://github.com/yarrib76/EspirometriaIA)—
**pero NINGUNO documenta afiliación dentro del repo, y `gh api users/{login}` está DENEGADO en esta
sesión por séptimo pase consecutivo (HTTP 403).** ⇒ **No se afirma región para ellos.** La celda LATAM
de este plano se apoya en evidencia de mercado y regulatoria, **no en código atribuido**, y eso se dice
en vez de inventar una atribución por el idioma del README.

🥇🥇🥇 **Y el hallazgo de instrumento que nace EN esta región: el canal en español se rompe por una vía
que el instrumento de acentos NO PUEDE VER.** El instrumento heredado (acentuada muere / lisa vive) sale
**9/9** otra vez: `espirometría`=0 / `espirometria`=20 · `pulmão`=0 / `pulmao`=47. **Y las dos palabras
de ENFERMEDAD del plano son inutilizables de todas formas:**

| grafía | hits | cabeza | por qué muere |
|---|---|---|---|
| **`asma in:name`** | **15.126** | `Flowdalic/asmack` **1.312★** | **`asma ⊂ asmack`** · detrás `AsmActualCombat` 309★, `AsmArm64` 147★ ⇒ **ASSEMBLY** |
| **`epoc in:name`** | **6.223** | `pop-os/cosmic-epoch` **7.130★** | **`epoc ⊂ epoch`**, la palabra más común del código de ML · y `Epoc.js` 786★ = diadema EEG **Emotiv EPOC** |

📌 **Las dos miden exactamente 4 caracteres, así que la regla 2 del guardia (`< 4 sin anclar`) tampoco
las atrapa.** ⇒ **Un censo de este plano en español que no lo compruebe publica 21.349 hits de assembly
y de bucles de entrenamiento como si fueran neumología.** Regla 10 del guardia, escrita en `P43-4`.

🥇 **Opportunities — y aquí el argumento NO es cumplimiento.** Con la adopción institucional rezagada
frente a la individual y sin ley de IA unificada en Brasil, el expediente que la región entiende es el
que baja coste por estudio en atención primaria: **la espirometría de primaria tiene calidad técnica
pobre de forma reconocida**, y el control de calidad automático contra los criterios de aceptabilidad
ATS/ERS 2019 **es la pieza más barata de construir de todo este plano** (modelos publicados desde 2022,
revisión sistemática de 2025 con 6 estudios). 🔴 **Hueco declarado: no se localizó instrumento
regulatorio específico de espirometría ni de función pulmonar en ningún país de la región.**

#### Pase `c42` (2026-12-16) — plano de la **ANESTESIA / CUIDADO PERIOPERATORIO**

🥇🥇 **LA REGIÓN DONDE LA REGULACIÓN PROHÍBE EXACTAMENTE LO QUE EL CÓDIGO ABIERTO DE ESTE PLANO
IMPLEMENTA — y es el choque más nítido que esta KB ha medido entre norma y sustrato.**

- **Brasil:** el Consejo Federal de Medicina publicó la **Resolución 2.454/2026** en el Diario Oficial
  el **27 de febrero de 2026** (firmada el 11 de febrero), **en vigor el 10 de agosto de 2026**, 180
  días después. 🔴 **Exige supervisión médica DIRECTA**, y un análisis del IBA señala el punto exacto:
  **un sistema de IA aprobado por ANVISA puede seguir restringido por la norma profesional del CFM
  cuando su nivel de AUTONOMÍA choca con ese requisito.**
- 🥇🥇 **Por qué eso importa justo en este plano y no en otro: la capa abierta de anestesia está llena
  de CONTROL EN LAZO CERRADO.** [`GonzaloM786/SVM-based-closed-loop-anesthesia-control-system`](https://github.com/GonzaloM786/SVM-based-closed-loop-anesthesia-control-system)
  (2★, Apache-2.0), [`souvik0306/Automated-Anaesthesia-Control-System`](https://github.com/souvik0306/Automated-Anaesthesia-Control-System)
  (2★, GPL-3.0), [`BobAubouin/TIVA_Drug_Control`](https://github.com/BobAubouin/TIVA_Drug_Control)
  (2★, GPL-3.0) y los tres inyectores de microcontrolador (**66★ entre los tres**) **son todos
  automatismo de administración de fármaco.** ⇒ **En Brasil, el producto que este sustrato invita a
  construir es precisamente el que la norma profesional frena.** 📌 **El encargo vendible aquí NO es
  el lazo cerrado: es el COPILOTO con registro de anulación humana** — y eso coincide con lo que la
  revisión narrativa de 2026 dice para EE. UU. (la autorización no transfiere el riesgo al fabricante).
- **ANVISA** regula la IA como **software como producto sanitario**, con reescritura de SaMD señalada
  en su planificación para **2026–2027** (no se localizó texto publicado que confirme el calendario:
  **se declara sin confirmar**).
- **México:** las reglas específicas de IA sanitaria siguen **en desarrollo**; **COFEPRIS no tiene guía
  dedicada de dispositivo con IA** en lo localizado, y sus vías se apoyan en reglas generales y en
  reconocimiento de aprobación extranjera.
- **Resto de la región:** **Colombia, Resolución 1644**; **Perú, Decreto Supremo 115-2025-PCM**, que
  trata como **alto riesgo** la IA que guía cribado, diagnóstico o pronóstico. 🔴 **Ningún regulador
  grande de la región ha escrito aún regla específica de IA para farmacovigilancia.**

**Código on-plane de la región — atribuido SÓLO POR IDIOMA, y se dice:**
[`victorbezerra-dev/simethesia-app`](https://github.com/victorbezerra-dev/simethesia-app) (3★, app móvil
de formación con **modelos PK/PD, control en tiempo real y Bluetooth**) y
[`victorbezerra-dev/simethesia-lab`](https://github.com/victorbezerra-dev/simethesia-lab) (3★,
plataforma modular de simulación de control anestésico);
[`HelenoPaiva/AnesthesiaTOC`](https://github.com/HelenoPaiva/AnesthesiaTOC) (4★, **MIT**, push
**2026-12-15**, índice curado de revistas de anestesiología).

🔴 **Son 10★ en 3 repos, y ninguno declara afiliación institucional: la atribución es por nombre de
autor y lengua, que es el grado de evidencia MÁS DÉBIL que esta KB acepta.** 📌 **SEXTA confirmación
de la ley regional de la flota: una región no es delgada, es delgada EN UN EJE.** La misma LATAM que
aquí tiene 10★ **es la que acaba de producir la norma de autonomía más explícita del mundo para IA
clínica** — es delgada en código y GRUESA en regla.

#### Pase 2026-12-16 (c44) — plano de la **DEGLUCIÓN**: 🥇🥇 **LATAM aporta la ÚNICA plataforma viva, permisiva y desplegable del conjunto — y la ubica un término REGULATORIO, no un apellido**

🥇🥇 [`claudiumio/geronticare`](https://github.com/claudiumio/geronticare) — **MIT** (1.070 B, byte-verificado,
`Copyright (c) 2026 Claudio Rocha`), **4★**, push **2026-11-19**: *«Open-source geriatric care platform for
**ILPIs** — EHR today, ERP for long-term care tomorrow»*, con **`README.pt-BR.md`** y portada bilingüe.
**ILPI = *Instituição de Longa Permanência para Idosos*, el término REGULATORIO brasileño para residencia
de mayores** ⇒ 📌 **la ubicación regional se prueba por VOCABULARIO NORMATIVO dentro del repo, que es una
vía de atribución nueva en esta KB y más fuerte que el idioma del README: un término de ley nombra una
jurisdicción, un idioma no.**

**Y es la pieza que importa para el encargo:** la disfagia no se trata en el hospital, se gestiona en la
residencia — **`geronticare` es el único EHR de larga estancia del censo que es a la vez MIT, vivo y
desplegable** (frente a `CareLibre` AGPL, `openemr` GPL-3.0 y `openmrs-core` MPL-2.0).

**Regulación medida — y LATAM es, en este plano, la región con la regla MÁS ESPECÍFICA para la
arquitectura que el plano obliga:**
- 🥇 **Brasil, Resolución CFM 2.454/2026: clasifica la IA médica por riesgo y exige REGISTRAR su uso en el
  expediente y COMUNICÁRSELO AL PACIENTE.** ⇒ **Es literalmente el expediente de evidencia por decisión que
  `P44-2` propone como entregable; en Brasil no es un extra de propuesta, es un requisito.** Un proyecto del
  Senado para extender la regulación de IA a la salud **sigue pendiente de voto en la Comisión de Asuntos
  Sociales (CAS)**. **ANVISA** ya cubre el software diagnóstico con IA como producto sanitario.
- **Colombia, Resolución 1644:** la IA **apoya** el juicio clínico y **no lo sustituye**. La pagadora
  **ADRES** habría puesto en marcha en julio de 2026 una plataforma de análisis de reclamaciones con IA,
  supervisada por auditores.
- **Perú, Decreto Supremo 115-2025-PCM:** **alto riesgo para la IA que orienta cribado, diagnóstico o
  pronóstico** — ⇒ **un cribado deglutorio automático es alto riesgo en Perú, y por eso la abstención no es
  cosmética allí.** El MINSA además adoptó una resolución ministerial sobre cómo compra, construye, opera y
  retira sistemas de IA.
- **México:** **COFEPRIS** avanzando en software médico y dispositivos con IA; **Colombia y México todavía
  sin marco comparable al brasileño.**

🔴 **CALIDAD DE LA EVIDENCIA, DECLARADA:** **los números de resolución y las fechas de esta celda provienen
de blogs sectoriales y rastreadores secundarios, no de gacetas oficiales recuperadas en fuente primaria.**
Se publican porque son accionables y se marcan porque **hay que contrastarlos contra el diario oficial
antes de citarlos en una propuesta.** **La barrera estructural que todas las fuentes coinciden en señalar
es el DATO: expediente en papel o en silos**, que es exactamente lo que `geronticare` ataca.

#### Pase 2026-12-18 (`c45`) — plano de la **HERIDA CRÓNICA**: 🥇🥇 **LA REGIÓN NO ESTÁ VACÍA POR PRIMERA VEZ EN MUCHOS PASES, Y LO QUE APORTA ES LO QUE NADIE MÁS APORTA**

**Esta KB lleva pases registrando LATAM como hueco en plano tras plano. En este plano NO lo es**, y
conviene ser preciso sobre qué aporta: **no masa, sino las dos cosas que ninguna otra región produjo.**

**Substrato colocado por afiliación DOCUMENTADA:**
- [`pedrotescaro/redisus`](https://github.com/pedrotescaro/redisus) (**Apache-2.0**, push 2026-07-17) —
  **HEAL+ / REDISUS**, Brasil. **La ÚNICA plataforma vertical completa y permisiva del plano**: backend
  clínico Python + front Next.js + pipeline de IA de imagen + **model card de clasificador de estadio** +
  CI Python, CI Web, **CodeQL** y **Secret Scanning**. **Tiene 1★ y más higiene de ingeniería que el nº 1
  del plano con 57★.**
- [`simatec-uis/CO2Wounds-V2`](https://github.com/simatec-uis/CO2Wounds-V2) (8★, ICIP 2024) —
  **Universidad Industrial de Santander, Colombia**: *Extended Chronic Wounds Dataset From **Leprosy**
  Patients*. ⚠️ **sin fichero de licencia.**
- [`BrunoMarcato/MiceWoundSegmentation`](https://github.com/BrunoMarcato/MiceWoundSegmentation)
  (**MIT**, 7★) — preclínico, Brasil.
- **Cohorte muerta:** `victorfgasparin/bradenScale{Server,Kinect,KinectCollector,PortalServer,ServerPortal}`
  — **seis repos de la escala de Braden de un mismo titular brasileño, 0★, todos muertos entre 2013 y 2014.**

🥇🥇 **DOS TITULARES REGIONALES, Y LOS DOS SON ESTRUCTURALES**
1. **El único dataset de ENFERMEDAD DE LA POBREZA del plano es de LATAM.** Ni EMEA (que convoca el
   benchmark) ni Norteamérica (que tiene el operador) produjeron un dataset de **lepra**. 📌 **La región no
   compite en volumen: cubre la enfermedad que el resto no fotografía.** Para un engagement de salud
   pública es el activo más diferencial del plano entero.
2. **LATAM aparece en este plano DOCE AÑOS SEPARADA DE SÍ MISMA:** una cohorte de 2013-2014 (Braden sobre
   Kinect, muerta y sin tracción) y un activo de 2026 con CI y CodeQL. **No hay nada en medio.** 📌 **No es
   una curva de adopción: son dos intentos sin continuidad, y eso es exactamente el riesgo que un estudio
   debe cubrir — el mantenimiento, no el modelo.**

**Regulación (todo de fuente secundaria; `planalto`/`gov.br` siguen rechazados por política de red):**
- **Brasil, CFM Resolución 2.454/2026 (27-02-2026):** fija estándares de IA en medicina — **supervisión
  humana, transparencia y protección de datos**; obliga al médico a **declarar el uso de IA**, y **prohíbe
  delegar en la tecnología las comunicaciones sensibles (diagnóstico y pronóstico)**. ⇒ 📌 **Un
  estadificador automático de úlcera NO puede entregar el estadio al paciente por sí solo en Brasil: la
  norma exige médico en el lazo justo en el punto de salida de `P45-1`.** Es la restricción regulatoria
  más concreta y más directamente aplicable al patrón de las cuatro regiones.
- **ANVISA** regula la IA como producto sanitario bajo su marco **SaMD**, con vía rápida declarada para
  software de IA/ML y **guía de SaMD de finales de marzo de 2026** que, según el comentario del sector,
  **añadió barreras notables a fabricantes extranjeros** y puede exigir **infraestructura de datos local**.
- **Telemedicina:** CFM 2.314/2022; y la **Ley 15.357/2026** habilita a farmacias a contratar plataformas
  de medicina digital.
- **Adopción (TIC Saúde 2024):** **~17 % de los médicos** en Brasil ya usa IA, frente a **sólo ~4 % de los
  establecimientos** sanitarios. 📌 **La brecha médico/institución es de más de 4×: en esta región el
  comprador NO es el hospital, es el clínico.**

**Oportunidad:** `P45-3` — **no construir plataforma, adoptar REDISUS** (Apache-2.0) y aportar la capa de
juicio + mantenimiento. Y para salud pública, el eje **lepra/úlcera crónica** con CO2Wounds-V2, **pidiendo
licencia por escrito** antes de meterlo en producto.
🔴 **Huecos declarados:** **cero** hallazgos regulatorios o de substrato de **México, Argentina, Chile,
Colombia (más allá del dataset) y Perú**: las 4 búsquedas regionales devolvieron **casi sólo Brasil**.
**México y Argentina llevan ausentes de este plano y de varios anteriores**, y eso es una ausencia de
MEDICIÓN, no una ausencia comprobada de actividad.


#### Pase 2026-12-23 (`c48`) — plano de la **NUTRICIÓN CLÍNICA**: la región tiene **la vigilancia nacional y el niño, y no tiene el hospital** — la línea declarada perdible del sobre, y **no se perdió**

**Lo medido.** `48-P3` se selló como **línea declarada perdible**: «≥1 artefacto on-plane de LATAM, y el
mecanismo será **salud pública, no hospital**». **Las dos mitades se cumplen:**

| artefacto | licencia | ★ | qué es |
|---|---|---|---|
| [`sustentarea/nutritional-status`](https://github.com/sustentarea/nutritional-status) | GPL-3.0 | 10 | 🇧🇷 **Pipeline de microdatos del SISVAN**, el sistema nacional brasileño de vigilancia alimentaria y nutricional. **El mejor activo LATAM del plano** |
| [`malnou-org/malnou`](https://github.com/malnou-org/malnou) | **MIT** | 7 | Plataforma de diagnóstico y seguimiento de niños con desnutrición |
| [`Jos4f4/project_Nutri_AI`](https://github.com/Jos4f4/project_Nutri_AI) | **MIT** | 1 | 🇧🇷 Detección de desnutrición infantil |
| [`J0sshuaCh/Chatbot-Nutricional`](https://github.com/J0sshuaCh/Chatbot-Nutricional) | 🔴 sin licencia | 2 | Asistente Nutricional Materno Infantil (ANMI), PWA |
| [`Chessplayer13/mortalidad-infantil-desnutricion`](https://github.com/Chessplayer13/mortalidad-infantil-desnutricion) | **MIT** | 1 | Análisis de mortalidad infantil por desnutrición |

**Consultas que lo produjeron:** `desnutrición` = **60**, `desnutrição` = **10**,
`nutrición clínica` = **39**. 🔴 **Y las 39 de `nutrición clínica` son, cabeza por cabeza, webs de
consulta privada de 0-1★** (`Nutriweb`, `NUTRICLINICAL`, `appnutricion`, `NutriX`, `nutriclinic`):
**la región tiene la palabra «nutrición clínica» ocupada por el marketing de consultorio.**

🥇 **El hallazgo propio de la región: es la ÚNICA de las cuatro cuyo artefacto on-plane se apoya en un
SISTEMA DE VIGILANCIA ESTATAL NOMINADO** (SISVAN en Brasil; y `jose01williamm/Desnutricion`, 0★, se
titula literalmente «SIVIGILA desnutricion», el sistema colombiano). **North America codifica para
cobrar, EMEA tiene el formulario del EMR, APAC tiene el instrumento, y LATAM tiene el REGISTRO
POBLACIONAL.** Las cuatro piezas son distintas y **ninguna región tiene dos**.

🔴 **Y el hueco hospitalario es total y se escribe: cero artefactos de desnutrición HOSPITALARIA de
adultos en LATAM.** Todo el tier es materno-infantil o poblacional. `desnutrición` no devuelve ni un
cribado de ingreso, ni un soporte nutricional, ni nada de UCI.

**Contexto de industria.** El material disponible es sobre todo opinión y análisis de política: el Banco
Mundial describe el mercado como **fragmentado y sin líder dominante**, con capital temprano limitado y
desconfianza persistente en salud digital. **Brasil es el caso regulatorio concreto**: una resolución del
Consejo Federal de Medicina sobre IA interactúa con las reglas de dispositivo de **ANVISA**, y el marco
**sigue en evolución**. Los ministerios de **Argentina, Brasil, Chile y Colombia** han lanzado
iniciativas de fomento. **No se encontró cifra de mercado ni tasa de adopción de 2026 para la región:
hueco INFORMADO, no silencio.**


#### Pase 2026-12-23 (`c49`) — plano de la **DESHIDRATACIÓN**: la línea declarada perdible del sobre **SE PERDIÓ**, y la palabra de la región está ocupada por la fruta y el ganado

**Lo medido.** `49-P6` selló como **línea declarada perdible**: «≥1 artefacto on-plane de LATAM, y el
mecanismo será salud pública / niño». **Se perdió la mitad que importaba y se dice sin maquillar.**

- 🔴 **El mecanismo acertó, la propiedad no.** El sujeto del plano en la región **sí es el niño y sí es salud
  pública**: el protocolo de **enfermedades diarreicas agudas de la Secretaría Municipal de Salud de Río de
  Janeiro** (`PTC.DEA.005`, 05/2023, revisado 05/2025) tiene sección de terapia de rehidratación oral; una
  revisión mexicana de 2026 en *Acta Médica Grupo Ángeles* usa la **clasificación de Dhaka**; el estándar
  operativo es el **SRO de osmolaridad reducida de la OMS (75 mmol/L de sodio y glucosa, 245 mOsm/kg;
  50 mL/kg en 4 h en deshidratación leve, 100 mL/kg en moderada, +10 mL/kg por deposición)**.
  🔴 **Pero NINGUNO de esos instrumentos es una norma nacional de 2026, y NINGUNO de los repos del plano es de
  la región.**
- 🔴🔴 **La medición que más duele, y es de vocabulario:** **`deshidratação` en portugués da CERO repos.**
  **Brasil no existe en este token.** Y en español, `deshidratacion` (25 hits) tiene las cinco cabezas
  ocupadas por **deshidratación de frutas**, **deshidratación de terneros** y un **collar IoT para ganado**;
  `hidratacion` (319) lo ocupan **Angular 19** y apps de beber agua. ⇒ **la región tiene la palabra del plano
  repartida entre la agroindustria y la veterinaria, y cero código clínico humano.**
- **Lo único próximo son dos repos, y ninguno es de aquí:**
  [`fixourmachine/ORS-recipe`](https://github.com/fixourmachine/ORS-recipe) (**AGPL-3.0, 34.523 B**, PWA
  offline-first para escalar recetas de SRO — **copyleft fuerte, no incorporable a producto cerrado**) y
  [`ussyverse/orseraussy`](https://github.com/ussyverse/orseraussy) (**sin fichero de licencia**, CLI en C de
  triaje domiciliario por osmolaridad). **`suero oral` da 3 hits y dos son el mismo trabajo escolar.**
- 🔧 **Oportunidad, y hay que decirla como es:** la región tiene **el problema con la mayor carga de
  enfermedad del plano y el menor acervo de código**. Lo que existe es **protocolo en PDF municipal**. Un
  agente que convierta ese PDF en cálculo de volumen por peso y deposición —y que registre la evidencia— no
  compite con nadie, **pero tampoco hereda nada**: se parte de cero, a propósito y no por no haber mirado.
  Encaja con lo que midieron las fuentes regionales: **capital temprano limitado, regulación fragmentada y
  falta de capacidad de cómputo**, con **CFM y ANVISA** como los dos cuerpos que de verdad deciden en Brasil.

#### Pase 2026-12-24 (`c50`) — plano de la **ÚLCERA / LESIÓN POR PRESIÓN**: 🥇🥇🥇 **la región pone el CÓDIGO PERMISIVO mejor colocado del plano, y es INVISIBLE a toda sonda en inglés**

- 🥇🥇🥇 **Hallazgo central y es una inversión del reparto habitual de esta KB:** el plano tiene una capa de
  código **en español y en portugués** que **no aparece en NINGUNA de las sondas inglesas**. Medido:
  `úlcera por presión` → **7 repos**; `lesión por presión` → **6**; `escala de braden` → **6**;
  `lesao por pressao` → **11**. **Intersección con los top-10 de `pressure ulcer` y `pressure injury`:
  CERO.**
- **Y uno de ellos es el mejor repo permisivo del plano en cualquier lengua romance:**
  [`yamilemr/Inteligencia-Artificial-para-el-Analisis-de-Imagenes-de-Ulceras-por-Presion`](https://github.com/yamilemr/Inteligencia-Artificial-para-el-Analisis-de-Imagenes-de-Ulceras-por-Presion)
  — **MIT (1.074 B, `726b671c89e7`)**, push **2026-09-01**. 🔴 **Pero a 1★**, así que **no salva `50-P4`.**
- **Actividad fresca, medida:** `jmmasen/predi-udd` empujado **2026-12-23 (ayer)**;
  `jgrcbc-byte/Ulceras-por-presion` el **2026-12-01**; `NmFuenzalida/lpp-predict` el **2026-11-27**;
  `Lucasmrqpcl/sistema-ia-lesao-por-pressao1` el **2026-12-16**; `mariacguimaraes/pele-em-acao` el
  **2026-12-15**. 🔴 **De todos ellos, NINGUNO tiene fichero de licencia.** ⇒ **la región es la más activa
  del plano esta semana y la menos adoptable.**
- **La norma existe en las dos jurisdicciones grandes y es RECIENTE:**
  - **Chile — Minsal, norma técnica `NT234` con su *Pauta de Chequeo LPP*, PDF publicado en
    DICIEMBRE DE 2026** (`minsal.cl/wp-content/uploads/2026/12/26.-NT234_PautaChequeoLPP.pdf`), para
    establecimientos de atención cerrada, con **pesquisa precoz y notificación oportuna** como componentes
    del plan. **Las LPP se declaran ahí la PRIMERA CAUSA de eventos adversos asociados a los cuidados.**
  - **Brasil — ANVISA: `RDC nº 36/2013`** (Núcleos de Segurança do Paciente, que notifican incidentes al
    **SNVS**) **+ `Nota Técnica GVIMS/GGTES nº 05/2023`** específica de prevención de lesión por presión,
    que la propia ANVISA presenta como **indicador de calidad y evento adverso**. La evaluación nacional de
    prácticas de seguridad incluye indicadores de **protocolo implantado de prevención de LP** y
    **conformidad de la evaluación de riesgo**.
- 🔴 **`3050-G8` — EL HUECO SE REFORMULA, Y ESTA VEZ NO ES UN FALLO DE INVESTIGACIÓN.** Esta KB lleva
  **29 pases** declarando «cero fuentes primarias de LATAM». **Este pase localizó el documento chileno con
  URL exacta y fecha (diciembre de 2026) y el brasileño con su identificador** — y **no pudo leerlos porque
  la política de red de la sesión RECHAZA los hosts**: `www.minsal.cl` y `proqualis.fiocruz.br` devuelven
  **`connect_rejected`, HTTP 403** por `curl`. ⇒ **No es que el texto primario no exista ni que no se
  encuentre: está identificado, fechado y direccionado, y el ENTORNO lo rechaza.** **Se deja de contar como
  deuda de investigación y pasa a contarse como restricción de entorno.**
- **Contexto, medido:** Brasil **sin marco legal unificado de IA** (incertidumbre sobre responsabilidad),
  con **CFM `2.454/2026`** sobre uso de IA por médicos y reparto a **ANVISA/ANPD** para validación y puesta
  en mercado, más un plan nacional de IA de **4 años y 4.000 M USD**; **México — el IMSS crea una comisión
  interna** de uso ético y seguro de IA; mercado LATAM de IA en salud estimado por IMARC en **0,59 B USD
  (2025) → 4,43 B USD (2034)**; frenos: **capital temprano limitado, regulación fragmentada, desconfianza**.
  **Sin líder dominante.**
- **Oportunidad — y es la más limpia de las cuatro regiones.** **Hay deber (Chile lo publicó este mes,
  Brasil lo tiene desde 2013), hay código local fresco, y el código NO TIENE LICENCIA.** ⇒ **El encargo es
  de los baratos y de los que fijan posición: tomar la pauta `NT234` y la `NT 05/2023`, implementarlas sobre
  el único permisivo que ya existe en español (`yamilemr`, MIT) y PONER LICENCIA donde hoy no la hay.**
  **Es el único plano-región de este pase donde Globant puede ser el primero en publicar algo adoptable.**

#### Pase 2026-12-24 (`c51`) — plano de la **CAÍDA DEL PACIENTE HOSPITALIZADO**: 🥇🥇🥇 **la región AUDITA el mismo instrumento que EMEA acaba de jubilar, en el mismo año — y pone todo el código del plano, sin una sola licencia**

- 🥇 **El deber es explícito, está fechado y es de 2026.** La autoevaluación **ANPSP 2026** de **Anvisa**
  (versión para hospitales sin UTI) incluye **Indicador 7** — *protocolo implantado para prevención de
  caídas* — e **Indicador 15** — ***conformidade da avaliação de risco de queda***. Se integra en el
  **Plano Integrado para a Gestão Sanitária da Segurança dos Pacientes 2026-2030**, aprobado por
  **Portaria MS/Anvisa nº 80, de 28 de enero de 2026**. El protocolo nacional de referencia procede de la
  **Portaria nº 2.095/2013** (Ministério da Saúde / Anvisa / Fiocruz), dentro del PNSP, con **RDC nº
  36/2013** como base legal citada por los protocolos hospitalarios.
- 🥇🥇🥇 **Y AQUÍ ESTÁ LA DIVERGENCIA REGIONAL MÁS LIMPIA QUE ESTA KB HA MEDIDO:** los protocolos
  hospitalarios brasileños **estratifican con la escala de Morse** (HC-UFTM v5, 2025: bajo / moderado /
  elevado) y Anvisa **mide su conformidad como indicador**, mientras **NICE `NG249` `1.2.1.1` recomienda NO
  usar esa clase de herramienta**. **Mismo instrumento, mismo año, dos regiones, signos opuestos.**
  ⇒ **No cabe un producto único de caídas para EMEA y LATAM.** Ver `P158` frente a `P159`.
- 🔴 **La región pone el CÓDIGO del plano y es inadoptable en bloque.** `"escala de morse"` ⇒ **4 repos,
  4/4 brasileños, 4/4 a 0★, 4/4 SIN FICHERO DE LICENCIA** bajo 66 sondas. Uno de ellos,
  `pholiveira-dev/escala-enfermagem`, **implementa Morse Y Braden en el mismo repo**, uniendo este plano
  con el de `c50`. **Reproduce exactamente lo que `c50` midió para LATAM: la región escribe el código del
  plano y no lo licencia.**
- 🥇 **Y el término de la región es el más incensable que esta KB ha medido.** `"risco de queda"` ⇒ **17
  repos**, de los que **6/10 cabezas NO son clínicas**: *queda de energia* (apagón), *queda de debêntures*
  (caída de precio), *queda de raios*, *queda de pontos* (fútbol). Dentro de los ficheros de esta KB,
  `queda` da **129 hits en 8/8** y el captor es doble: **110 del verbo español `quedar`** y **141
  ocurrencias de `búsqueda`/`búsquedas`**, que es la palabra metodológica que esta KB más usa.
  ⇒ **El plano es estructuralmente incensable en portugués aquí, y se declaró ANTES de medir la región.**
- **Contexto:** Brasil publicó la **Resolución CFM nº 2.454/2026** sobre IA y protección de datos en
  medicina, y avanza hacia un enfoque **basado en riesgo**; **Brasil (212) y México (126)** concentran el
  grueso de registros regulatorios de IA de la región (~85 % entre cinco países, corte 03/07/2026);
  **Perú** se sumó a la red global de regulación de IA en salud. Mercado de IA aplicada a servicios de
  salud en LATAM: **~US$ 349 M en 2030** (Global Health Intelligence). **Sin líder dominante.**


#### Pase 2026-12-24 (`c52`) — plano de la **CONTENCIÓN FÍSICA / SUJECIÓN**: 🥇🥇🥇 **la región CREA la medida que North America RETIRA, el mismo año — y pone TODO el código del plano, invisible a cualquier sonda en inglés**

**Lo medido.** `52-P10` predijo que **LATAM pondría el CÓDIGO y sería invisible en inglés**. ✅ **3.ª
réplica consecutiva, confirmada.**

**La norma, y es de este trimestre:** **Nota Técnica GVIMS/GGTES/DIRE5/ANVISA nº 07/2026**, de
**8 de octubre de 2026**, sobre prevención de **óbito o lesión grave** asociados a la **contención física y
al uso inadecuado de barandillas de cama**. **Define indicadores de monitoreo**: *taxa de utilização de
contenção mecânica* y *percentual de adesão ao protocolo institucional*. Debajo, la **Resolución COFEN nº
746/2024** (2024-03-20), cuyo articulado se leyó: *«Art. 1º A contenção mecânica de paciente será
realizada quando for o único meio…»*, con **supervisión directa** y mención al **Atendimento
Pré-hospitalar Móvel**.
⚠️ **El texto se leyó desde un ESPEJO CONTAMINADO** (`3052-R8`) y **el host canónico `www.cofen.gov.br`
devolvió HTTP 403**. Es articulado de grado primario en contenedor de grado secundario.
⚠️ **No consta si la Nota Técnica es VINCULANTE u ORIENTATIVA** (`3052-G5`). Es la pregunta que decide si
el indicador es un encargo o una recomendación, y **no se resolvió**.

**El reloj de la región, y choca de frente con EMEA:** **8 horas máximo por prescripción médica** (INTS),
con verificación **no superior a 1 hora** (Sorocaba) o **cada 2 horas** (Instituto Nacional de Cardiologia);
el HC-UFMG exige *«o menor período de tempo necessário»*. ⇒ **30 min (Irlanda) contra 8 h (Brasil) = 16x
sobre el mismo deber.** Ver `P168`.

🥇🥇🥇 **Y el repo que lo cambia todo:**
[`kauesp0007/calculadoras-de-enfermagem`](https://github.com/kauesp0007/calculadoras-de-enfermagem) —
**MIT verificada por bytes (1.064 B)**, **0★**, push **2026-10-27**, **43 directorios de locale**,
**1.236 ficheros con `morse`**, **23 con `contenção`**, y un directorio llamado
**`LIVROS_PARA_O_AGENTE_LER`** con normas en Markdown + JSONL y **gate de derechos declarado por fichero**.
**Contiene la Escala de Queda de Morse que `c51` declaró INEXISTENTE** — y `search/repositories` no puede
verlo porque ni el nombre ni la descripción ni los topics dicen «morse».
⇒ **El código del plano en LATAM es real, es permisivo, está vivo, y esta KB lo declaró ausente dos pases
seguidos por medir con el canal equivocado.**

Acompañan, ambos **SIN FICHERO DE LICENCIA en 22 grafías**:
[`markin98/clinref`](https://github.com/markin98/clinref) (`conteudo/condutas/agitacao.md`, push
2026-12-21) y [`UpaBrasicon/chefe-coruja`](https://github.com/UpaBrasicon/chefe-coruja)
(`docs/porta/LACUNA-04-CONTENCAO-DIAGNOSTICO.md`, push 2026-11-25).

🥇 **El captor portugués, invertido respecto de la intuición:** `"restrição física"` (**862** hits) es
**ruido de ingeniería** — `FDD-book`, redes neuronales informadas por física (`PINNeAPPle`), heurísticas de
Goldratt. El término clínico real es **`"contenção mecânica"`** (**298** hits), y es el que devuelve
hospitales y consejos profesionales. ⇒ **La traducción literal es el captor; el término clínico es el
minoritario.** Quien cense este plano en portugués por la traducción literal mide ingeniería.

🔧 **Oportunidad: es el encargo más definido de las cuatro regiones.** Hay **indicador publicado con
fecha**, hay **protocolo nacional**, hay **reloj**, y hay **substrato MIT**. Receta en `P163`.

## Gaps verificados — por función, no por silencio

- **(a) No hay capa agéntica permisiva para ciclo de ingresos / denegación de claims.** Lo más cercano
  funcionalmente es openIMIS, que es **AGPL-3.0** y está orientado a seguro público, no a RCM de EEUU.
  Es el mayor hueco build-vs-buy de esta KB y el de mayor presupuesto asociado.
- **(b) No hay tooling FHIR agéntico oficial del NHS.** Se consultó `NHS fhir stars:>=30` y
  `org:nhsdigital stars:>=20`: NHS Digital publica marcos de ingeniería y design system
  (software-engineering-quality-framework 201★ sin licencia, rap-community-of-practice 96★ MIT,
  nhsuk-react-components 79★ MIT) pero **ningún servidor FHIR ni capa de agente**. Gap real frente
  a Alemania, y oportunidad si un cliente UK lo necesita.
- **(c) No hay NLP clínico en español con tracción.** edsnlp es francés (AP-HP); medspacy y openmed son
  anglófonos. Buscado desde el ángulo LATAM y no apareció candidato. Hueco genuino.
- **(d) Porcentajes de adopción por país en APAC**: no parecen existir públicamente a esa granularidad.
  La proyección de IDC (33% de hospitales top para 2030) y el ~30% de conversión de pilotos son los
  únicos números con método encontrados. **Gap informado**, no ausencia de búsqueda.
- **(e) Cuotas de mercado de documentación ambiental**: no hay fuente fiable. Ver advertencia arriba.

## Posicionamiento Globant

1. **La traza de auditoría es el producto, no el modelo.** Tres regiones convergen en exigir evidencia
   por decisión: CFM 2.454/2026 ya en vigor en Brasil, monitorización post-market en el discussion
   paper de la FDA, y responsabilidad institucional en Singapur. Un agente con event log por decisión
   satisface las tres a la vez. El trabajo de cumplimiento **se consolida**: no cobrarlo tres veces.
2. **Probar sin PHI es la ventaja de arranque.** synthea + un servidor FHIR + de-identificación local
   con openmed permiten construir y demostrar antes de firmar un acuerdo de datos. Eso adelanta
   semanas el inicio de cualquier engagement clínico.
3. **Anclar en la especificación del regulador donde exista.** gematik en EMEA y los repos RNDS en
   LATAM permiten decir *"anclado en la spec oficial, no en nuestra interpretación"*. Es verificable
   por el cliente y desarma la objeción de interoperabilidad.
4. **No construir el EMR.** Agente al lado vía FHIR/MCP, nunca fork de la plataforma. Con GPL/AGPL
   además evita heredar obligaciones en el entregable.
5. **Higiene de licencias como entregable.** Ver `compose/patterns.md` P8: la auditoría de procedencia
   de licencias con evidencia de bytes es exactamente el artefacto que un hospital brasileño necesita
   para su registro de riesgo bajo CFM 2.454/2026. Se cobra dos veces por el mismo trabajo.

---

## Pase 2026-11-22 — estructura de la oferta, regulación y huecos

#### c34 · Acceso del paciente — 🥇🥇🥇 **la región que ENTREGÓ EL ARTEFACTO SIN TENER LA LEY: Brasil tiene el historial del paciente en producción y su base legal AÚN ESTÁ EN EL SENADO**

**Brasil es el caso invertido del plano, y lo es de forma limpia.** El ciudadano **ya consulta su
propio historial** en la app **Meu SUS Digital** (atenciones, vacunas, medicamentos, resultados de
exámenes), sobre la **RNDS**, con acceso por **CPF y login gov.br**. En **noviembre de 2026** el
Ministério da Saúde anunció la incorporación del **Sumario Internacional del Paciente** a Meu SUS
Digital, con implementación prevista «en hasta 15 días» — es decir, **operativa justo en estas
fechas**.

🔴 **Y la ley que debería sostenerlo NO está aprobada.** La Câmara dos Deputados aprobó el
**PL 5875/2013**, que daría base legal a la RNDS, **y la propuesta VOLVIÓ AL SENADO por las
modificaciones**. Entre lo que ese proyecto exigiría está que el paciente pueda **seguir el
historial de accesos y comparticiones de su prontuario, con institución responsable, fecha, hora,
finalidad y base legal** — es decir, **el derecho de trazabilidad llegaría DESPUÉS del artefacto que
ya está desplegado.**

⇒ 📌 **El orden es el inverso del de las otras tres regiones y da la ley regional del pase:
EMEA tiene el derecho sin el artefacto (2029); APAC-India tiene el artefacto a escala de mil
millones sin el derecho acreditado; North America tiene las dos cosas y 56 sanciones; y LATAM
DESPLEGÓ EL ARTEFACTO Y ESTÁ TRAMITANDO LA LEY.** Para una studio esto no es trivia: **en Brasil el
cliente no compra cumplimiento, compra producto** — no hay plazo que temer.

⚠️ **Y la asimetría estructural del dato brasileño, que es el hueco de negocio más concreto de la
región:** los datos de atenciones de hospitales, clínicas y laboratorios ligados a planes de salud
**se integran a la RNDS**, pero **el flujo es de una sola dirección: la salud suplementaria envía a
la RNDS y el SUS NO devuelve a las operadoras** las atenciones de la red pública. ⇒ **El historial
completo de un paciente con plan privado no existe en ningún sistema — y ésa es la pieza que falta.**

🔵 **La oferta abierta de la región: UN repo permisivo y cinco guías de un solo dueño.** Censo
(`RNDS saude FHIR` = 10; `"Meu SUS"` = 21; `prontuario eletronico FHIR paciente` = **0**;
`RNDS LEDI` = **0**):

| Repo | Licencia | ★ | Push | Lectura |
|---|---|---|---|---|
| [Voa-Health/rnds](https://github.com/Voa-Health/rnds) | ✅ **Apache-2.0** | 0 | **2026-12-09** | 🥇 **El único permisivo del tier.** Identificadores, códigos y validación FHIR de la RNDS |
| `igorevan/sa-ig`, `/rac-ig`, `/ria-ig`, `/rira-ig`, `/redfm-ig` | ⚠️ `NOASSERTION` | 1 cada uno | **todos 2026-12-11** | ⚠️ **Cinco IGs del MISMO dueño empujadas el MISMO día** ⇒ cartera, no cinco actores (`P132`) |
| [Portfolio-Digital-HSL/ig_InspiraSA](https://github.com/Portfolio-Digital-HSL/ig_InspiraSA) | 🔴 sin licencia | 0 | 2026-11-04 | Sumario de Alta sobre BR-Core, del **Hospital Sírio-Libanês** |

⇒ **Techo del tier: 1★.** `34-P9` del sobre predijo **cero** código nacional y **falló**: existe, es
Apache-2.0 y es de esta semana. Pero **DATASUS/Ministério da Saúde no aparece como publicador en
ninguna de mis mediciones** — el código abierto de la RNDS lo escriben terceros.

**Contexto regional (secundario).** Los ministerios de **Argentina, Brasil, Chile y Colombia** han
lanzado iniciativas de fomento de IA. Una *startup* regional respaldada por a16z declara querer que
su asistente lo usen **la mitad de los 1,9 millones de médicos** de la región a finales de 2027.
Restricciones citadas de forma consistente: **deuda insostenible** en la mayoría de países, **escasez
de expertos cualificados**, y **modelos entrenados con datos de otras regiones** que no encajan en el
contexto local. Regulación: en Brasil interactúan una resolución de IA del **CFM** y las reglas de
dispositivo de **ANVISA**, en un marco descrito como fragmentado y aún en evolución. **No encontré un
informe de dimensionamiento de mercado de IA sanitaria específico de LATAM** (`G34-9`).

##### Opportunities — el expediente del **HISTORIAL QUE NADIE TIENE COMPLETO** · LATAM

1. 🥇🥇🥇 **La reconciliación público-privada del historial, que es un hueco de arquitectura creado
   por la propia política.** El flujo RNDS es unidireccional: la salud suplementaria envía y el SUS
   no devuelve. ⇒ **Ninguna operadora puede ver la atención pública de su beneficiario, y ningún
   paciente con plan tiene su historial completo.** Es un problema de identidad + deduplicación +
   conciliación de terminología, con `Voa-Health/rnds` (Apache-2.0) como punto de partida y
   `TerminologyHub/open-termhub` (Apache-2.0) para el tercer nivel. **Es el encargo más vendible de
   la región porque el comprador (la operadora) tiene el dolor y el presupuesto.**
2. 🥇🥇 **Vender PRODUCTO, no cumplimiento — y decirlo explícitamente.** Con el PL 5875/2013 todavía
   en el Senado, **no hay plazo**. El argumento es experiencia de paciente y continuidad asistencial
   sobre un artefacto ya desplegado y ya usado. ⚠️ **Y el riesgo que hay que poner por escrito: si el
   PL se aprueba con el requisito de trazabilidad de accesos (institución, fecha, hora, finalidad,
   base legal), eso es un REQUISITO DE AUDITORÍA retroactivo.** Diseñar el registro de accesos ahora
   cuesta poco; añadirlo después, mucho.
3. 🥇 **El Sumario Internacional del Paciente, que acaba de entrar en Meu SUS Digital.** Es el mismo
   artefacto que el EHDS exigirá en EMEA en **2029-03-26**. ⇒ 📌 **Brasil es el único mercado donde se
   puede construir y probar HOY, en producción y con usuarios reales, el entregable que Europa
   comprará en 2029.** Es el arbitraje regional más claro de este pase y vale para las dos regiones.
4. ⚠️ **Lo que no se puede prometer:** no hay substrato abierto nacional maduro (techo **1★**) y
   DATASUS no publica. **Un proyecto aquí construye su propia base**, y eso va en la estimación.



#### Pase 2026-12-19 (`c46`) — plano de la **INCONTINENCIA**: 🥇 **la región tiene HARDWARE propio y ni un solo fichero de licencia, y la cabeza de su canal lingüístico la ocupa el ANUNCIANTE**

**Masa regional:** **0★.** No es una errata: los artefactos existen, están vivos y **ninguno tiene una sola
estrella**.

🥇 **LO ÚNICO DEL PLANO QUE ES HARDWARE PROPIO —Y NO CONSUMO DE DATO AJENO— ES DE AQUÍ.**
**LAPIS / UniLeão (Juazeiro do Norte, Ceará, Brasil)**, afiliación documentada en el nombre de la propia
organización, publica **dos** artefactos complementarios:
- [`lapis-unileao/dynapelve`](https://github.com/lapis-unileao/dynapelve) — **dinamómetro perineal de bajo
  coste**, cuyo propósito declarado es *«democratizar a avaliação da força dos músculos»*.
- [`lapis-unileao/velp`](https://github.com/lapis-unileao/velp) — *Virtual Elective Pelvic Trainer*,
  **biofeedback gamificado** para que el tratamiento fisioterapéutico sea más accesible.

🔴 **Y el problema que lo invalida hoy, dicho sin rodeos: NINGUNO DE LOS DOS TIENE FICHERO DE LICENCIA.**
`ls-tree` sobre el árbol completo: nada. **No son adoptables**, por muy publicados que estén.
**La acción obvia —pedirles que pongan licencia— es una acción hacia terceros, requiere aprobación de una
persona, y nadie está mirando en directo: se DECLARA y NO SE TOMA.**

🥇🥇 **EL CENSO EN IDIOMA DE MERCADO PAGA POR CUARTA VEZ EN LA FLOTA, PERO AQUÍ DESCUBRE OTRA COSA: LA
CABEZA DEL CANAL ES PUBLICIDAD.** `incontinencia` = **21**, `incontinencia urinaria` = 12,
`incontinência` = 13, `diario miccional` = **8**, `assoalho pelvico` = 3, `fralda geriatrica` = **1**.
**Y los dos primeros resultados de `incontinencia` son repos de MARKETING DE AFILIADOS de un suplemento**
(*«Uromexil Forte com 50 % de Desconto»*), con 1★ cada uno. ⇒ 📌 **En el rol-mapa de `3043-R1`, el
ANUNCIANTE ocupa la CABEZA del canal lingüístico del mercado, mientras en inglés la cabeza es un banco de
suministro con 602★. La misma condición, dos idiomas, dos roles distintos en la cabeza.**

**El resto del canal, verificado:** `uroegin/avaliacao_uroegin` (*Diário Miccional — URO & GIN*, pt-BR, 0★),
`thiago-fv-diniz/incontinencia(-urinaria)` (0★), `AnaClaudia1/fisioterapia-pélvica` (0★),
`Mackiber-labs/vejiga-artificial` (**vejiga artificial implantable**, diseño conceptual, `NOASSERTION`) —
⚠️ **este último SIN afiliación documentada ⇒ NO COLOCABLE en ninguna región, y así se escribe.**

**Regulación (secundaria, «según se informa»):** **Colombia** — Ley 2015/2020 (historia clínica electrónica
interoperable), Res. 866/2021, Res. 1888/2025 y **Res. 1644 de 2026** actualizando telesalud con
lineamientos para plataformas de IA de apoyo clínico ⚠️ **(la fuente consultada estaba incompleta: hay que
verificarlo contra el texto oficial antes de citarlo a un cliente)**. **Perú** se integró en 2026 a la red
global de regulación de IA en salud de HealthAI. **CLIAS** publicó en junio-2026 una hoja de ruta regional
de implementación de IA en salud para América Latina y el Caribe.

🔴 **Huecos declarados:** **México, Argentina, Chile, Colombia y Perú: ningún artefacto del plano
encontrado** en ocho consultas en español y portugués — **todo lo hallado es brasileño o ibérico**. Y
`fralda geriatrica` = **1**, que además es un sistema de logística de un mayorista: **el producto que
sostiene el cuidado de la continencia en la región no tiene software abierto.**

### La estructura de la oferta, medida con 15 consultas

La ley del pase financiero —*el open source permisivo sigue al formato de fichero, no a la
decisión*— **se confirma en salud y se refina**. El refinamiento es la parte útil:

| Capa | Qué hay | Evidencia |
|------|---------|-----------|
| **Formato** (X12, HL7 v2, terminología) | Maduro, permisivo, mantenido | EDI.Net 491★ MIT · stupidedi 293★ BSD-3 · hl7apy 284★ MIT · snowstorm 401★ Apache-2.0 · pyx12 190★ BSD-3 |
| **Juicio ya convertido en especificación** | Existe, es Apache-2.0 y **se forkea más que se estrella** | `org:HL7-DaVinci` = 43 repos · CRD 45★/24f · prior-auth 38★/24f · dtr 23★/18f · clinical-reasoning 52★/46f |
| **Juicio sin especificar** | Nada por encima de ~40★; solo aceleradores de proveedor | `claim denial`→12 resultados, líder 12★ · `claims adjudication`→10, líder 4★ · `medical necessity`→78 resultados y **los seis primeros suman 3 estrellas** |

**El mecanismo nuevo: la frontera se mueve, y se ve venir.** Cuando un regulador convierte un
juicio en un artefacto **computable**, aparece open source permisivo para ese juicio —y
aparece **antes** del mandato. La autorización previa es el caso de prueba en curso: la API es
obligatoria el 2027-01-01 por CMS-0057-F y las implementaciones de referencia Da Vinci llevan
meses publicadas. El vehículo técnico de esa conversión tiene nombre, **CQL**, y tiene motor
permisivo, [cqframework/clinical-reasoning](https://github.com/cqframework/clinical-reasoning)
(Apache-2.0, refs=1067).

Consecuencia operable, y es una posición de inversión, no una observación: **las tareas de
juicio que están a punto de recibir una especificación computable son predecibles**, porque la
guía de implementación se publica uno o dos ciclos de estandarización antes del mandato. Se
vigila el calendario de *ballots* de HL7 y las reglas de CMS, no GitHub.

### La capa que explica el hueco: el conjunto de códigos

Hallazgo independiente y, para una propuesta, el más importante del pase. **Un formato abierto
puede transportar contenido propietario**, y la obligación viaja con el contenido:

- **ICD-10-CM**: dominio público (CMS/NCHS; los CDC publican cada actualización gratis).
- **CPT**: copyright de la AMA con cuotas por usuario; incorporarlo o redistribuirlo en un
  producto exige licencia. Disputa viva en 2026 sobre su paso a dominio público, **sin
  resolver** — no construir un caso de negocio sobre ella.
- **SNOMED CT**: Licencia de Afiliado obligatoria incluso donde es gratuita (54 Miembros),
  con cuotas por banda de renta del Banco Mundial fuera, **y una licencia por país**.
- **LOINC**: gratis con registro.

Por tanto **el hueco (a) del ciclo 5 queda reclasificado**: la ausencia de plataforma
agéntica permisiva de ciclo de ingresos **no es un descuido del mercado, es una imposibilidad
de licenciamiento**, porque la salida del proceso se expresa obligatoriamente en CPT. No se
puede comprar abierta ni construir abierta. Lo que sí se puede es construir la capa de juicio
sobre el conjunto de códigos que el cliente ya licencia — y eso es precisamente la forma de un
*engagement*, no un obstáculo.

### Regulación — lo nuevo o más preciso que en el ciclo 5

**North America.** CMS-0057-F: API de autorización previa el **1-ene-2027** (MA y
Medicaid/CHIP FFS estatal; *managed care* y QHP según periodo de tarificación o año de plan).
Ya vigente en 2026: 72 h urgente / 7 días naturales ordinario, y denegación motivada. **La API
es obligatoria; la guía Da Vinci es recomendada** (STU 2.0.1 y 2.1.0). Modelo **WISeR** desde
enero de 2026: autorización previa asistida por IA en Medicare tradicional, seis estados.
Documento de debate de la FDA sobre IA generativa del **18-ago-2026**, comentarios cerrados el
**19-oct-2026**, expediente **FDA-2026-N-7874**: consulta, no norma.

**EMEA.** El *Digital Omnibus* de 2026 habría movido el plazo de alto riesgo para IA integrada
en productos regulados —dispositivos médicos incluidos— de agosto de 2027 a **agosto de 2028**,
coherente con el Reg. (UE) 2026/1744 ya registrado. Las fuentes secundarias se contradicen
entre sí (una sitúa las obligaciones en agosto de 2026, otra la entrada en vigor a finales de
2027): **la pierna firme sigue siendo MDR/IVDR, que no se movió, más el Art. 50 vigente desde
agosto de 2026.** Evaluación de preparación de **WHO/Europe de 2026**
(WHO-EURO-2026-12707) como fuente institucional. Reembolso estructurado para escalar IA: solo
Alemania y Francia.

**APAC.** **AIHGle 2.0** (MOH + HSA de Singapur, **10-mar-2026**): asigna deberes a
desarrollador, institución y clínico en todo el ciclo de vida. Japón: principios bajo la **Ley
de Promoción de la IA de 2025**, con aprobación de producto por la ley de productos
farmacéuticos y dispositivos. China: software diagnóstico con IA como **Clase III** (NMPA);
precio provincial y compra hospitalaria deciden la adopción. India: sin ley específica de IA,
régimen de dispositivos, **puerta más ligera**. Sandboxes ampliándose en Japón, India,
Singapur y Corea.

**LATAM.** CFM 2.454/2026 **en vigor desde el 10-ago-2026** (reconfirmada). **18 % de los
establecimientos brasileños ya usan IA (25 % privada / 11 % pública)**, y **SUS Digital**
integra IA en el SUS en 2026. ANVISA ya tiene marco SaMD que cubre algoritmos de IA
diagnóstica. Telemedicina operativa: Brasil CFM 2.314/2022, Chile **Ley 21.541**, México
**NOM-024-SSA3**; COFEPRIS avanzando en software médico con IA.

### ⚠️ Marcado explícitamente como NO CITABLE

Se añade a la lista que abrió el ciclo 5:

- **Que el PL 2338 brasileño «ya está vigente y en implementación, con multas de hasta el 2 %
  de los ingresos».** Lo afirma un blog; **contradice el estado legislativo conocido** y no se
  confirmó en fuente oficial. No usar en ninguna propuesta. La norma brasileña citable y en
  vigor es **CFM 2.454/2026**, que es de un consejo profesional, no una ley de IA.
- **El retorno «4× el coste» de la IA de ciclo de ingresos y la adopción «32 %→46 %» en
  autorización previa** (encuesta BVP/Bain citada en prensa sectorial): sin metodología
  publicada. Dirección sí, número ante un CFO no.
- **La previsión de que los agentes de autorización previa gestionarán «70-80 %» de las
  solicitudes de forma autónoma**: guía de proveedor, es previsión y no resultado medido.
- Siguen no citables, del ciclo 5: las cuotas de mercado de documentación ambiental
  (Nuance 33 / Abridge 30 / Ambience 13) y la afirmación de que la FDA autorizó un dispositivo
  diagnóstico autónomo con una RFI de HHS en octubre de 2026.

### Huecos — estado actualizado

| Hueco | Estado tras este pase |
|-------|----------------------|
| (a) Plataforma permisiva de ciclo de ingresos / denegaciones | **Reclasificado, no cerrado.** No es un hueco de mercado sino una imposibilidad de licenciamiento (CPT). Lo único permisivo son aceleradores de proveedor: microsoft/RHAIL-Claims-Denial-Navigator (12★, refs=3), autoauth-solution-accelerator (20★). |
| (b) Tooling FHIR oficial del NHS | **Refinado y peor de lo descrito.** [NHSDigital/NHSEngland-FHIR-SCR-IPS](https://github.com/NHSDigital/NHSEngland-FHIR-SCR-IPS) existe (refs=61) **sin fichero de licencia** (9 variantes comprobadas). Público pero inutilizable. |
| (c) NLP clínico en español con tracción | **Sigue abierto.** Sin hallazgos nuevos este pase. |
| (d) Porcentajes de adopción por país en APAC | **Sigue abierto en APAC**, pero **parcialmente cerrado en LATAM**: Brasil 18 % (25 % privada / 11 % pública). |
| (e) Cuotas de mercado de documentación ambiental | **Sigue sin fuente fiable.** |
| (f) **NUEVO** — Tooling permisivo para ABDM (India) | `ABDM health India stars:>=10` → **1** resultado (11★/1f, MIT). Pila nacional sin ecosistema abierto. Simétrico al hueco del NHS. |
| (g) **NUEVO** — Membresía SNOMED de los grandes países LATAM | **Hueco informado, no silencio.** `snomed.org` no resuelve desde este entorno (política de red). Confirmados Costa Rica, Belice, El Salvador y Jamaica; sin confirmar Brasil, México, Argentina, Chile, Uruguay, Colombia. **Importa porque decide si el contenido se paga.** |

---

## Pase 2026-11-25 — dónde está la aprobación, dónde está el substrato y dónde no hay nadie

### El hallazgo central: aprobación concentrada + substrato permisivo + capa agéntica vacía

Tres mediciones independientes que apuntan al mismo sitio:

| Medición | Valor | Fuente del dato |
|---|---|---|
| Autorizaciones de dispositivos con IA de la FDA que son de radiología | **1 230 de 1 614 = 76 %** (1 212 por 510(k)) | análisis de terceros sobre la lista de la FDA de 2026-09-04 |
| Substrato open source permisivo de imagen | nnU-Net 9 069★ · MONAI 8 865★ · OHIF 4 424★/4 395f · TotalSegmentator 3 183★, **todo Apache-2.0 o MIT** | medido 2026-11-25 |
| Capa agéntica sobre ese substrato | `dicom mcp` **7** · `radiology agent` **9** · `monai agent` **2** | medido 2026-11-25 |

**Es el hueco mejor colocado que la KB de salud ha registrado.** Y es cualitativamente distinto
del hueco del ciclo de ingresos que encontró el ciclo 6: aquel estaba vacío **porque no se puede
licenciar** (la salida se expresa obligatoriamente en CPT, propiedad de la AMA); este está vacío
**sin impedimento**: substrato Apache-2.0/MIT, dato estándar (DICOM) y más de 1 200 precedentes
regulatorios por 510(k). La distinción —**hueco bloqueado frente a hueco abierto**— es la
pregunta que conviene hacerse en las doce industrias antes de proponer una capa de juicio.

### Tamaño de mercado: la dispersión es el dato

Siete casas, mismo objeto, 2026: Mordor **1,03 B USD** · Towards Healthcare **1,14 B** · Roots
**1,17 B** · Future Market Insights **1,2 B** · Fortune Business Insights **1,83 B**. Consenso
razonable: **1-1,2 B USD en 2026, CAGR del 35-45 %**. Los puntos finales no reconcilian:
33,66 B (2035) · 32,76 B (2035) · 51,29 B (2035, SNS Insider) · y **262,68 M (2030, GII, CAGR
7,08 %)**, que define «agéntico» mucho más estrecho. Ante un CFO: **rango y dirección, nunca un
punto**, y nombrar la casa. La serie de Towards Healthcare reproduce exactamente la que el ciclo
3 anotó (1,14 B → 33,66 B, 45,6 %): confirma la fuente, no la convierte en verdad.

### La segunda trampa de licencia del sector, de signo opuesto a la primera

El ciclo 6 estableció que **la licencia del código no es la licencia del contenido** (CPT,
SNOMED CT). Este pase añade la simétrica y completa la taxonomía:

| Trampa | Caso medido | ¿Evitable? | Qué hacer |
|---|---|---|---|
| Contenido propietario sobre formato abierto | CPT en ciclo de ingresos · SNOMED CT fuera de país Miembro (**Brasil y México no son Miembros**) | **No** | El cliente licencia el contenido; Globant entrega la capa de juicio |
| **Infraestructura copyleft bajo modelos permisivos** | **Orthanc GPL-3** y **dcm4che MPL** debajo de MONAI/OHIF | **Sí** | Separación de procesos: el copyleft se alcanza sólo por DICOMweb/HTTP |
| **Licencia propia «estilo BSD»** | **`Slicer/Slicer`**: acuerdo del Brigham, 10514 B, no OSI | Sí, con lectura legal | Revisión jurídica antes de incorporar |
| Sin fichero de licencia | `fo-dicom` (1220★) · `NHSDigital/...-FHIR-SCR-IPS` · `OpenClaw-Medical-Skills` (3128★) · `yhzhu99/HealthFlow` | — | **No entra**: es «todos los derechos reservados» |

La primera trampa **reubica el negocio**; la segunda es **media hora de arquitectura**. Confundirlas
cuesta una propuesta.

### Estructura de la oferta: el sector tiene dos poblaciones, y la razón ★/forks las separa

Con 30 repos medidos de golpe, la regla del ciclo 6 se afina: razón **< 1** = **sistema que una
institución opera** (openmrs-core 0,44 · OpenELIS 0,43 · Bahmni 0,48 · canvas-hyperscribe 0,43 ·
dhis2-core 0,88); **≈ 1** = infraestructura desplegada y vista (**OHIF 1,006**); **3-6** =
librería/modelo de adopción legítima (MONAI 5,1 · nnU-Net 3,6); **> 50** = atención sin uso
(`fabric-mlv-...-starter` **149**). Implicación de *sourcing*: **DHIS2 tiene 361 estrellas y lo
usan los ministerios de salud de más de 80 países.** Filtrar por estrellas descarta justo los
sistemas que los compradores institucionales ya operan.

### ⚠️ Marcado explícitamente como NO CITABLE en este pase

Se añade a la lista de los ciclos 5 y 6:

1. **«#1 en trending» de cualquier tracker de terceros.** Caso medido:
   `pavanbadempet/AI-Healthcare-System` encabezó una lista de noviembre y tiene **81★/19f y
   AGPL-3.0**. El ranking no describe tamaño ni usabilidad.
2. **Las cifras de coste de Berta (< 30 USD/médico/mes, 7,6 min, 42 %)** son **de los autores**,
   con artículo aceptado pero no independiente. Sirven para encuadrar un build-vs-buy; no para
   garantizar un número en contrato.
3. **El recuento de países de DHIS2.** >80 (registro de Digital Public Goods, BID; uso
   ministerial) frente a >100 (web del proyecto). Usar **«más de 80 ministerios»**.
4. **La publicación en el Diario Oficial del Digital Omnibus.** Hubo acuerdo político provisional
   el 2026-05-07 pendiente de adopción formal y **no se ha confirmado** su publicación. No
   construir urgencia sobre la fecha del Anexo I.
5. **El Decreto de Aplicación de la AI Basic Act coreana**: las fuentes dan enero de 2026 y una
   modificación de julio de 2026. La **fecha de efecto de la ley (2026-01-22) sí es consistente**.
6. Siguen no citables, sin cambio: las cuotas de documentación ambiental (Nuance/Abridge/Ambience),
   el retorno «4x» del ciclo de ingresos y la previsión de «70-80 %» de autorizaciones autónomas.

### Huecos — estado al 2026-11-25

| Hueco | Estado |
|---|---|
| (a) Plataforma agéntica permisiva de ciclo de ingresos | **Reclasificado y confirmado**: imposibilidad de licenciamiento (CPT), no descuido de mercado |
| (b) Tooling FHIR del NHS sin licencia | **Abierto, sin cambios.** Contrasta ahora con India, que publica **con** licencia pero sin mantenimiento |
| (c) NLP clínico en español | **Refinado, sigue abierto**: lo permisivo está abandonado (PlanTL, sin push desde 2022) y lo vivo es GPL-3 y de un autor |
| (d) Adopción con granularidad de país | **LATAM parcialmente cerrado** (Brasil 18 %; serie regional 14 %→20 %). **APAC cerrado en lo esencial**: HIMSS 46 % en 13 mercados, coste 67 %, y **~30 % de pilotos a producción** |
| (e) Cuotas de documentación ambiental | **Sigue sin fuente citable.** Pero el plano abierto de la categoría **sí** está ahora cubierto (Berta, OpenScribe, canvas-hyperscribe) |
| (f) Tooling permisivo de ABDM (India) | **Mayormente cerrado y reclasificado**: la NHA publica Apache-2.0 (`ABDM-wrapper`, refs=37, oculto a `search`), pero **parado desde 2024**. El encargo es adoptar y mantener |
| (g) Membresía SNOMED de los grandes países LATAM | **Cerrado en lo que decide el presupuesto**: Argentina, Chile y Uruguay son Miembros; **Brasil, México y Colombia no aparecen** en la lista. ⚠️ Fuentes secundarias; `snomed.org` no resuelve desde la sesión |
| (h) **NUEVO** — capa agéntica sobre imagen médica | **Abierto y es el mejor colocado del sector**: 7/9/2 resultados sobre un substrato de 9 000★ con 1 212 precedentes 510(k) |
| (i) **NUEVO** — tracker público de preparación de pagadores para CMS-0057-F | **Abierto, y es un hueco informado**: a 37 días del 1-ene-2027 **no existe ningún recuento público** de qué pagadores llegan. Quien lo tenga, tiene la conversación |

## Pase 2026-11-25 (c8) — un mandato sin artefacto no converge: la ley del ciclo 6, corregida

### El hallazgo central: la frontera de la especificación necesita DOS condiciones, no una

El ciclo 6 dejó formulada una ley (**P12**): *cuando un regulador convierte un juicio en
artefacto computable, aparece open source permisivo para ese juicio, y aparece **antes** del
mandato*. El caso que la sostenía era **CMS-0057-F**: la regla exige API de autorización previa
el 2027-01-01 y `org:HL7-DaVinci` ya tenía **43 repos Apache-2.0** con **más forks que
estrellas**. Este pase trae el **contraejemplo que la corrige**, y es un contraejemplo limpio
porque la variable que cambia es exactamente una.

El **EHDS** (Reglamento (UE) 2025/327) tiene **todo** lo que tenía CMS-0057-F —rango de
reglamento, fechas firmes (**2027-03-26** autoridades de acceso, **2029-03-26** uso secundario,
**2031-03-26** genómica y ensayos), obligaciones sobre los tenedores del dato y sanciones— y le
falta **una sola cosa**: **no nombra estándar técnico**. FHIR, OMOP CDM y openEHR siguen los tres
en discusión y **no se espera mandato formal**. Resultado, medido hoy:

| Consulta | Resultado | Lectura |
|---|---|---|
| `ehds stars:>=5` | **4 repos** | El mayor tiene **16★** y licencia `NOASSERTION` |
| `ehds health data space` | 9 repos | **Seis sin fichero de licencia**; hay una tesis, un hackathon y un trabajo de curso |
| `org:HL7-DaVinci` (CMS-0057-F, ciclo 6) | **43 repos Apache-2.0**, forks > estrellas | Implementaciones que se despliegan |

**A 4 meses de la designación de autoridades de acceso y a 28 del grueso del uso secundario, el
EHDS no ha producido un solo repo permisivo con tracción.** Y no es que el substrato no exista:
`org:OHDSI` tiene **398 repos** con razones ★/forks por debajo de 2 en bloque. Existe y está
maduro — **lo que no existe es la convergencia hacia él**, porque nadie ha dicho que sea él.

> **P12 corregido.** Para que aparezca open source permisivo antes del mandato hacen falta
> **dos** condiciones: **(1)** que el regulador declare la obligación **y (2)** que un organismo
> publique un **artefacto computable** al que implementar. CMS-0057-F cumple ambas (regla + IG de
> Da Vinci + CQL). El EHDS cumple **sólo la primera**. **Condición 1 sin condición 2 no produce
> convergencia: produce fragmentación nacional.** Esto es reutilizable en las doce industrias y
> explica por qué algunos mandatos generan ecosistema y otros generan 27 proyectos distintos.

**Predicción falsable registrada:** los actos de ejecución de la Comisión vencen el
**2027-03-26**. Si nombran un modelo de datos, debe aparecer tooling permisivo específico de
EHDS en **1-2 ciclos de estandarización** tras la publicación, con **forks subiendo antes que
estrellas**. Si no lo nombran, lo que debe crecer son los **mapeadores** entre modelos, no las
implementaciones de EHDS. Las dos ramas son observables con una consulta.

### Qué hacer con una apuesta no resuelta: la arquitectura es la cobertura

No se puede vender certeza sobre qué modelo elegirá cada Estado miembro. Lo que sí se puede
vender —y es más defendible— es **el nodo cuya capa de mapeo está aislada**: OMOP como modelo de
análisis (porque es donde está el tooling), FHIR en el borde (porque es donde está el dato de
origen) y la **traducción como artefacto versionado y propio del cliente**. Si el acto de
ejecución nombra OMOP, el cliente ya está. Si nombra openEHR, se sustituye una capa y no el
sistema. **Es exactamente el patrón «MT564 en el borde, seev.031 en el dominio» del pase
financiero**, con otros nombres. Ver `compose/patterns.md` **P17**.

### Estructura de la oferta: tercera medición del mismo patrón, y el más extremo

| Plano | Substrato permisivo | Capa agéntica | Ratio |
|---|---|---|---|
| Imagen médica (ciclo 7) | MONAI 8 865★, nnU-Net 9 069★, OHIF 4 424★ | `dicom mcp`→7, `radiology agent`→9, `monai agent`→2 | vacía |
| **Uso secundario (este pase)** | **`org:OHDSI` 398 repos**, razones ★/f **por debajo de 1** en cuatro | **`omop agent stars:>=5` → 2** | **la más vacía** |
| Ciclo de ingresos (ciclo 6) | Capa de formato madura (X12, hl7apy…) | `medical necessity`: 6 primeros = 3★ en total | vacía **y bloqueada** |

Tres planos, tres veces el mismo diagnóstico, **y la distinción del ciclo 7 sigue siendo la que
decide dónde invertir**: imagen y uso secundario son **huecos abiertos** (substrato permisivo,
dato estándar, nada que lo impida); ciclo de ingresos es **hueco bloqueado** (el resultado se
expresa obligatoriamente en CPT, que es propiedad de la AMA). **Uso secundario tiene además algo
que imagen no tiene: fechas de obligación legal en el calendario europeo.**

### ⚠️ Marcado explícitamente como NO CITABLE en este pase

1. **Las fechas del EHDS, como dato contractual.** Las de arriba son síntesis de notas de
   despachos jurídicos, muy consistentes entre sí pero **no el Diario Oficial**. Las fuentes
   además **discrepan** sobre qué categorías exactas se aplazan a 2031 (una dice dato genómico,
   otra «factores que afectan a la salud»). Dirección y orden de magnitud sí; **antes de un
   contrato, contra el texto del Reglamento (UE) 2025/327**.
2. **Que «OMOP es el estándar del EHDS».** Es una **propuesta** de la comunidad OHDSI Europa
   (Rijnbeek), no política establecida; el propio resumen de su community call de marzo de 2026
   dice que el EHDS **no impone** modelo. El paper IDERHA de JMIR Formative 2026 recomienda una
   colección de estándares centrada en OMOP **y a la vez** le señala límites en descubribilidad de
   metadatos, identificadores globales, control de acceso y **licenciamiento**. Citar como
   candidata con mejor tooling, nunca como norma.
3. **Las cifras de red de OHDSI (HIRA toda la población, KIDSNet 1,69 M, AHDEN).** Provienen de
   slides de la propia comunidad y **algunas páginas están sin fechar**; las listas de capítulos
   APAC **no coinciden entre sí** (una incluye China, India, Indonesia; otra incluye Vietnam y no
   esas tres). Sirven para dimensionar, no para un anexo.
4. **El 0,59 B USD / CAGR 25,06 % de IMARC para LATAM** y el **44,5 %** de cuota norteamericana:
   informes comerciales sin metodología publicada.
5. **El 94 % de proveedores europeos y la dependencia de soluciones extra-UE**: es de un estudio
   de la Comisión Europea —la fuente institucional más fuerte del pase— pero **no he abierto el
   estudio**, sólo su resumen en la página de la Comisión. Citable con atribución; verificar el
   número en el PDF antes de ponerlo en una portada.
6. **Sigue sin fuente citable** (hueco (e)): las cuotas de mercado de documentación ambiental.

### Huecos — estado al 2026-11-25 (c8)

| Hueco | Estado |
|---|---|
| (a) Capa agéntica de ciclo de ingresos | **Bloqueado, sin cambios** (imposibilidad de licenciamiento CPT) |
| (b) Tooling FHIR del NHS sin licencia | **Abierto, sin cambios.** Ahora con dos contraejemplos nacionales medidos: gematik (Apache-2.0) y Dinamarca (MIT) |
| (c) NLP clínico en español | **Abierto y RE-MEDIDO sin cambios** (2 resultados, sin push desde 2022). **Reclasificado**: es el mismo hueco que el vocabulario OMOP en español/portugués, y ahora tiene comprador identificado |
| (d) Adopción con granularidad de país | **APAC cerrado y ampliado** (Corea, Australia, Japón con nombres y escalas). **LATAM ampliado** (Brasil lidera; Chile y Argentina sin presencia formal) |
| (e) Cuotas de documentación ambiental | **Sigue sin fuente citable** |
| (f) Tooling permisivo de ABDM (India) | **Sin cambios** respecto del ciclo 7 |
| (g) Membresía SNOMED de grandes países LATAM | **Cerrado y ahora CORROBORADO por una segunda vía**: OHDSI Brasil nombra la escasez de vocabulario adecuado como su principal dificultad |
| (h) Capa agéntica sobre imagen médica | **Abierto, sin cambios** (ciclo 7) |
| (i) Tracker público de preparación de pagadores CMS-0057-F | **Abierto**; a **37 días** del 2027-01-01 |
| (j) **NUEVO** — capa agéntica sobre uso secundario / OMOP | **Abierto y es ahora el más extremo de la KB**: `omop agent stars:>=5` → **2** sobre 398 repos de substrato desplegado |
| (k) **NUEVO** — mapeo terminológico OMOP para pt-BR y es | **Abierto, con comprador y con causa raíz identificada.** Herramienta gratis (Usagi/WhiteRabbit, Apache-2.0), contenido ausente. **El entregable con margen del plano en LATAM** |
| (l) **NUEVO** — tooling permisivo específico de EHDS | **Abierto, y es un hueco INFORMADO de los valiosos**: el mayor repo «EHDS» tiene 16★ y `NOASSERTION`. No es descuido: **es consecuencia de que el reglamento no nombre artefacto** (ver arriba) |

---

## Pase 2026-11-25 (c9) — una fórmula no es un oráculo: la ley del ciclo 8, corregida por experimento controlado

### El hallazgo central

El pase c8 (esta mañana) estableció que la frontera de la especificación necesita **dos**
condiciones: mandato **y** artefacto. Este pase, en un plano nuevo, encuentra el caso que
**separa el artefacto en dos cosas distintas** y obliga a refinar la ley una vez más.

La investigación clínica contiene dos subplanos que comparten industria, año, lenguaje y
comunidad, y difieren en **una sola** propiedad:

| | Sumisión regulatoria (CDISC) | Farmacovigilancia |
|---|---|---|
| Fórmula / estadístico público | sí (reglas de conformidad) | sí (PRR, ROR, BCPNN) |
| Formato de intercambio público | sí (SDTM/ADaM, Dataset-JSON) | sí (ICH E2B(R3)) |
| Mandato regulatorio | sí (FDA, EMA, PMDA) | sí (y con responsabilidad penal en algunos regímenes) |
| **Salida esperada publicada (fixture)** | **SÍ** (`cdisc-open-rules`: reglas **+ datos de prueba**, MIT) | **NO** |
| **Oferta permisiva medida** | **176 repos**, hasta 328★, push diario | **0 adoptables**, máximo 1★ |

Todo coincide menos el fixture, y el resultado se invierte por completo.

> **Ley corregida: una FÓRMULA NO ES UN ORÁCULO. Un oráculo es una SALIDA ESPERADA PUBLICADA.**
> Mientras nadie publique la respuesta correcta contra la que medirse, el mandato y el formato
> no generan oferta permisiva: generan consultoría propietaria.

Esto importa porque **confirma en una segunda industria, por vía independiente, el patrón P29
del pase financiero («el fixture es el entregable»)**. Allí se derivó del cálculo de capital
bancario; aquí aparece solo, en salud, desde el lado opuesto. Dos industrias no relacionadas,
misma ley: deja de ser una observación de un plano y pasa a ser **regla transversal a las doce
industrias de esta KB**. Y es inmediatamente operativa: ante un plano nuevo, la primera pregunta
ya no es «¿hay mandato?» ni «¿hay formato?», sino **«¿alguien publica la respuesta correcta?»**.
Si la respuesta es no, el entregable de Globant **es publicar el fixture**.

### Estructura de la oferta: cuarta medición del patrón, y la línea de licencia es funcional

| Organización / consulta | Repos | Lectura |
|---|---|---|
| `org:OHDSI` | 398 | Uso secundario (c8) |
| `org:pharmaverse` | 86 | Sumisión, mantenido por GSK/Roche/Atorus |
| `org:atorus-research` | 48 | Sumisión |
| `org:cdisc-org` | 42 | El estándar y su motor |
| `SDTM agent LLM` | **4** | La capa de arriba |
| `ADaM automation LLM` | **2** | La capa de arriba |

Y el hallazgo arquitectónico del pase, que no es una métrica sino una línea:

> **La frontera de licencia de este plano cae entre CAPTURAR y SOMETER.** Captura (EDC/LIMS):
> OpenClinica 519★ **sin fichero de licencia** y 13 meses parado, LibreClinica GPL, senaite
> GPL-2.0, REDCap **no open source**. Sumisión: Apache-2.0 y MIT, mantenido por las farmacéuticas,
> con push diario. Se integra la captura; se construye en la sumisión.

### ⚠️ Marcado explícitamente como NO CITABLE en este pase

- **El recuento de reglas de CORE v1.0** (se leyó «500 reglas SDTM y 183 reglas FDA» en un
  snippet de buscador). La existencia del release **sí** está verificada en canal primario: el
  tag `v1.0.0` aparece en `git ls-remote --tags`. **El número de reglas, no.** No usar en
  propuesta sin contarlas en `cdisc-open-rules`.
- **La fecha exacta de release de CORE v1.0** (un secundario la da como 4 de noviembre de 2026).
  No verificada: `verisian.com` **no resuelve desde esta sesión** y habría que permitirlo en la
  configuración de red del entorno para comprobarlo.
- **El requisito CDISC de PMDA (Japón)**. Es conocido y casi con seguridad correcto, pero no se
  verificó en fuente primaria en este pase.
- Cifras de mercado de *vendor* usadas sólo por su dirección: USD 0,59 bn LATAM 2025 y 25,06%
  CAGR (IMARC); 44,5% de cuota NA 2025; 94% de proveedores UE (estudio de la Comisión, marzo 2026).
- Encuestas de proveedor/consultora citadas como lo que son: AMA 81% de médicos, HIMSS 46%/67%,
  Roche ~30% de PoC a producción, IDC 75%.

### Huecos — estado al 2026-11-25 (c9)

| Hueco | Estado |
|---|---|
| Capa agéntica sobre sumisión regulatoria (SDTM/ADaM) | **ABIERTO y cuantificado**: 176 repos debajo, 2 encima. El mejor hueco medido del plano |
| Farmacovigilancia agéntica permisiva | **ABIERTO y explicado**: falta el fixture, no el formato. Máximo 1★ |
| Tooling CTIS (EMEA) | **ABIERTO**: 3 repos en total, el único activo tiene 0★ |
| Tooling de sumisión APAC (PMDA/NMPA) | **ABIERTO**: 0 repos |
| Tooling de investigación clínica LATAM | **CERO medido**, con mecanismo: ANVISA no publica clave de respuestas. No implica retraso |
| Emparejamiento paciente-ensayo adoptable | **PARCIAL**: TrialMatchAI (MIT) y trialthread (Apache-2.0) sirven; **toda la familia MatchMiner, no** |

---

## Pase 2026-11-25 (c10) — el plano del dispositivo: la demanda ya está probada, la oferta ya está en copyleft, y la puerta regulatoria se cruzó una vez

### El hallazgo central: la razón ★/forks tiene una tercera banda, y es la que mide demanda

El ciclo 6 estableció la prueba barata de autenticidad: razón **estrellas/forks ≈ 1** = gente que
despliega; **> 50** = atención sin uso. Este plano obliga a añadir el extremo opuesto, y es el más
informativo de los tres para una propuesta:

| Banda | Qué significa | Medido en este plano |
|---|---|---|
| Forks ≫ estrellas (razón ★/f < 0,1) | **Usuarios finales autodesplegando.** El fork es la instalación, no la contribución | `cgm-remote-monitor` 2.867★/**73.399f**; `LoopWorkspace` 316★/**8.859f** |
| Razón ≈ 1 | Desarrolladores que despliegan e integran | `oref0` 487/406; `LoopKit` 423/429; `mdpnp` 145/79 |
| Razón > 50 | Atención sin uso | La capa agéntica del plano: tops de 44★/8f y 12★/1f |

**La consecuencia comercial es directa y poco habitual:** en los nueve pases anteriores esta KB
tenía que *argumentar* que había demanda. Aquí la demanda está **contada**: 73.399 instalaciones
de pacientes que se automontaron su propia monitorización remota porque el mercado no se la dio.
Lo que falta no es validación de mercado, es **un producto con licencia utilizable y un responsable
regulatorio**. Y eso es exactamente lo que el sector ha resuelto **una sola vez**.

### El segundo hallazgo, y el más vendible: cómo se cruzó la puerta regulatoria

**Tidepool Loop es el único caso medido en esta KB de open source sanitario que atraviesa una
autorización regulatoria.** La FDA lo autorizó el **2023-01-23**, descrito en la literatura como
*la primera autorización regulatoria de un algoritmo open source de administración automatizada de
insulina*. Los hechos relevantes, y el mecanismo que se puede repetir:

| Hecho | Dato |
|---|---|
| Autorización | FDA, **2023-01-23** (alguna fuente da el 24: desfase de publicación) |
| Sumisión | finales de **2020** → ~2 años de ciclo |
| Qué se autorizó | **Una versión congelada**, no «el open source de AID». La autorización no avala el enfoque en general |
| Quién firmó | **Tidepool, una organización sin ánimo de lucro**, que añadió los controles regulatorios sobre código construido por la comunidad |
| Distribución comercial | A través de un socio: Sequel Med Tech, como *twiist Loop* |
| Estado hoy | **Loop 2.0 sometido en julio de 2026, en revisión**; Loop 3.0 en desarrollo, no sometido |

**La ley que sale de aquí, y complementa a P12 sin sustituirla:** P12 dice *dónde* aparecerá oferta
permisiva (donde el regulador convierte un juicio en artefacto computable). Este caso dice *cómo se
cruza la puerta*: **no con una licencia ni con una especificación, sino con una entidad dispuesta a
firmar la sumisión de una versión congelada y a sostener su ciclo de vida.** El código abierto no
se autoriza; se autoriza un artefacto con dueño. Patrón P27.

Lo que esto prohíbe prometer en una propuesta: *«lo liberamos y lo certificamos»* como un solo
movimiento. Son dos, el segundo dura unos dos años y exige un titular.

### Regulación de este plano, por región — el estado medido

#### North America

- **FDA §524B (FD&C Act)**: toda sumisión de un *cyber device* (510(k), PMA, De Novo, PDP, HDE)
  debe incluir un **SBOM legible por máquina** que cubra componentes comerciales, **open source** y
  *off-the-shelf*. Si no se puede aportar, hay que **justificar la omisión** en la sumisión.
  Guía final de ciberseguridad premarket de 2023, borrador de *Select Updates* de marzo de 2024.
- **La guía que decidiría el resto sigue sin finalizar:** el borrador de la FDA de **enero de 2025**
  sobre gestión del ciclo de vida y sumisiones de *AI-enabled device software functions*
  —considerado la piedra angular de la regulación de dispositivo con IA— **seguía sin finalizarse**
  a 2026 (guía Chambers Healthcare AI 2026). *El matiz de la regla P9, aplicado otra vez: la
  obligación de SBOM es ley; la guía de IA es borrador. No se dicen con la misma voz.*
- **Hospital a domicilio: plazo resuelto hasta 2030.** El *Acute Hospital Care at Home* expiró
  durante el cierre de gobierno de 43 días, se puenteó hasta el **2026-01-30**, y la **Consolidated
  Appropriations Act de 2026 (H.R. 7148)** lo extendió hasta el **2030-09-30**, con informe del
  Secretario de HHS exigido para el **2029-09-30**. Pasa de riesgo regulatorio a **horizonte de
  inversión de cuatro años**: es el cambio de contexto más favorable del pase.
- Adopción: **81 %** de los médicos encuestados declara uso profesional de herramientas de IA
  (encuesta AMA 2026, más del doble que en la primera medición). Por segmento (Menlo Ventures,
  2025): sistemas de salud **27 %**, ambulatorio **18 %**, pagadores **14 %**. Norteamérica fue el
  **44,5 %** del mercado global de IA en salud en 2025.

#### EMEA

- **La fecha del AI Act para dispositivo tiene por fin mecanismo, y corrige la nota del ciclo 6.**
  El ciclo 6 registró que «las fuentes secundarias se contradicen entre sí» sobre el Digital
  Omnibus. Hoy hay un **acuerdo político del 2026-05-07**: las tecnologías médicas **siguen dentro**
  de los requisitos de alto riesgo del AI Act, y la aplicación para sistemas de alto riesgo
  **integrados en productos** se posterga del **2026-08-02** al **2028-08-02**.
- **Y el punto que decide la arquitectura:** el Omnibus confirma que **la evaluación de conformidad
  sectorial (MDR / IVDR) tiene precedencia** para los sistemas de alto riesgo integrados en
  productos. MedTech Europe pedía que todo se tramitara vía MDR/IVDR y **no lo obtuvo**, así que
  queda duplicidad. *La pierna firme sigue siendo MDR/IVDR, por tercer pase consecutivo.*
- El artículo 60 (ensayo en condiciones reales) se extiende a los productos del anexo I sección A,
  **dispositivos médicos e IVD incluidos**.
- **No resuelto:** una propuesta separada de DG SANTE excluiría del todo a los dispositivos médicos
  con IA del marco de alto riesgo, reintroducibles luego por actos delegados. La interacción entre
  ambas propuestas estaba **sin resolver**, y **ninguna fuente confirma publicación en el Diario
  Oficial**: es acuerdo político, no norma adoptada. No construir el caso sobre la fecha de 2028.
- Adopción: estudio de la Comisión de **marzo de 2026**: **94 %** de los proveedores sanitarios usa
  o planea usar IA, con dependencia declarada de soluciones **desarrolladas fuera de la UE**. La
  OCDE recomienda consolidar la guía de GDPR + MDR + AI Act, hoy dispersa.

#### APAC

- **Nuevo y no estaba en esta KB: Corea del Sur.** La **AI Basic Act** (Ley Marco de IA) entró en
  vigor el **2026-01-22**, junto con su Decreto de Aplicación el mismo día, y es el primer régimen
  integral de Asia. **Los dispositivos médicos son dominio de «alto impacto» nombrado
  explícitamente** (art. 2(1) de la Ley de Dispositivos Médicos, más los dispositivos médicos
  digitales). Obligaciones de aseguramiento: identificación, evaluación y mitigación de riesgo a lo
  largo del ciclo de vida, más deber de transparencia (notificar que hay IA). El MSIT ha publicado
  guías de determinación de alto impacto.
- **El hueco de Corea, dicho explícitamente:** no hay **una autoridad supervisora primaria única**
  bajo ese régimen (DLA Piper), y la prensa local recoge que los términos vagos dejan a las empresas
  sin criterio operativo. **Para un *engagement*, eso es lo contrario de una barrera: el entregable
  que se vende es el expediente que demuestre el ciclo de vida**, porque nadie ha fijado el formato.
- Adopción medida: encuesta HIMSS APAC 2026 (200 clínicos, TI y directivos, **13 mercados**):
  **46 %** arrancó sus programas de IA **en los últimos 12 meses**; **67 %** señala el coste como
  obstáculo principal. Roche: sólo **~30 %** de las pruebas de concepto de IA sanitaria en APAC
  llegan a producción clínica. IDC: **75 %** de los proveedores de Asia-Pacífico dice que la IA
  agéntica da más productividad que la GenAI.
- Substrato propio: `vitaldb/vitalutils` (BSD-3, Seoul National University) para señal
  intraoperatoria. Precedente institucional muerto: los dos repos de Code for Japan (AGPL-3.0,
  sin push desde 2022-01-31).

#### LATAM

- **ANVISA ya regula el software con IA, y lleva haciéndolo desde antes del debate:** **RDC
  657/2022** es la norma específica de *software como dispositivo médico* (en vigor desde el
  **2022-07-01**) y **RDC 751/2022** aplica a todo dispositivo médico, SaMD incluido. Según la
  propia presentación de ANVISA al Congreso, la agencia **ya regula SaMD con IA** y la **revisión de
  la RDC 657 traerá mecanismos específicos** para nuevas tecnologías de IA; el software con IA debe
  aportar **justificación técnica del método** empleado.
- **El dato negativo del pase, oficial y fechado, y mata un atajo que se vende mucho:** en
  **agosto de 2026**, Agência Gov citando a ANVISA, **no existe en Brasil ningún software médico
  regularizado para usar sólo datos de anillos inteligentes**, y los equipos de **medición no
  invasiva de glucosa u oximetría no están regularizados**. El puente «wearable de consumo →
  dispositivo clínico» **está explícitamente cerrado en el mercado más grande de la región**.
- ANVISA abrió en 2026 un **nuevo edital de evaluación regulatoria de dispositivos médicos
  innovadores**: es la vía de entrada correcta para producto nuevo.
- Substrato propio: `antonior92/automatic-ecg-diagnosis` (MIT, UFMG, cohorte CODE), sin push desde
  2023-03-25.
- Marco profesional: **CFM 2.454/2026**. *Discrepancia de fuentes no resuelta:* esta KB registró
  vigencia desde **2026-08-10**; un análisis jurídico de 2026 la da como publicada el **27-02-2026**
  con vigencia prevista en **septiembre de 2026**. Se cita la resolución, **no la fecha**.

### Oportunidades de este plano, por región

#### North America — el encargo es el expediente, y la fecha ya no aprieta

Combinación única: obligación de SBOM **vigente** (§524B), guía de IA **sin finalizar** (nadie
puede exigir un formato que no existe), y hospital a domicilio **asegurado hasta 2030-09-30**.
El entregable con margen es la **puerta de cumplimiento del ciclo de vida del dispositivo**
(P26): SBOM por build con herramienta Apache-2.0, VEX, y la trazabilidad que la sumisión pedirá.
Se vende hoy y sobrevive a la finalización de la guía porque el artefacto obligatorio no cambia.

#### EMEA — vender la pierna firme, nunca la fecha de 2028

El plazo de alto riesgo integrado en producto se movió a **2028-08-02** por acuerdo político **no
confirmado en el Diario Oficial**, y hay una propuesta de DG SANTE que podría excluir el caso.
**Quien construya sobre la fecha se queda sin propuesta si la fecha se mueve otra vez.** Se vende
**MDR/IVDR**, que tiene precedencia reconocida en el propio Omnibus y no se ha movido en tres
pases. Oportunidad concreta: el **94 %** de proveedores que usa o planea IA depende de soluciones
de fuera de la UE — hay espacio para integración con soberanía de dato, y `ehrbase` (Apache-2.0)
es la base openEHR cuando el cliente es alemán o nórdico.

#### APAC — el vacío de criterio es el producto

Corea obliga desde **2026-01-22** con dispositivos médicos como alto impacto **y sin autoridad
supervisora única**; Singapur (AIHGle 2.0, registrado en el ciclo 6) asigna deberes por fase;
y sólo **~30 %** de las pruebas de concepto cruzan a producción. Las tres cosas apuntan al mismo
entregable: **matriz de responsabilidades por fase del ciclo de vida más expediente de riesgo**,
que es lo que convierte un piloto en despliegue. Es el mismo producto que Singapur ya pedía, ahora
con un segundo país que lo exige por ley. Substrato local permisivo disponible (VitalDB, BSD-3).

#### LATAM — vender regularización, no wearable

ANVISA tiene marco SaMD maduro (RDC 657/2022 + 751/2022), exige **justificación técnica del
método** para IA, y ha declarado en agosto de 2026 que **no hay** software regularizado basado solo
en anillos ni equipos de glucosa/oximetría no invasiva. La oportunidad **no** es llevar un wearable
de consumo a la clínica: es **acompañar la regularización** por el edital de dispositivos
innovadores y construir sobre señal con procedencia (el ECG de UFMG es MIT y brasileño). Y el
argumento para el sector público sigue siendo el del ciclo 6: comprador privado con presupuesto
(25 % frente a 11 % público en Brasil), SUS Digital como vía pública.

### ⚠️ Marcado explícitamente como NO CITABLE en este pase

1. Que la FDA ponga en **retención técnica** (*technical hold*) en eSTAR las sumisiones 510(k) con
   SBOM ausente, y que **rechace la aceptación** por SBOM inadecuado: lo afirman blogs de
   proveedores de cumplimiento, **no verificado contra fuente FDA**. La obligación legal de §524B
   sí es citable; el mecanismo operativo de rechazo, no.
2. El estado **final** de la guía premarket de ciberseguridad «2025» alojada en HHS: no se confirmó
   desde una página de la FDA. Citar la final de 2023 y el borrador de marzo de 2024.
3. La fecha del **2028-08-02** del AI Act como norma vigente: es **acuerdo político del
   2026-05-07**, sin confirmación en el Diario Oficial. Dirección sí, obligación no.
4. Las cifras de adopción de IDC (**75 %**), Roche (**~30 %**) y HIMSS (**46 % / 67 %**, n=200):
   son encuestas de proveedor y consultora **sin metodología publicada en la fuente consultada**.
   Dirección sí, punto ante un CFO no. Igual que la cifra AMA del **81 %** y los cortes de Menlo.
5. La fecha de entrada en vigor de **CFM 2.454/2026**: dos fuentes secundarias se contradicen
   (agosto frente a septiembre de 2026). Citar la resolución sin fecha.
6. Siguen no citables, de pases anteriores: las cuotas de documentación ambiental
   (Nuance 33 / Abridge 30 / Ambience 13), el retorno «4x» del ciclo de ingresos, y la afirmación
   de que el PL 2338 brasileño está vigente con multas.

### Huecos — estado al 2026-11-25 (c10)

| Hueco | Estado |
|---|---|
| (a) Plataforma agéntica permisiva de ciclo de ingresos | **RECLASIFICADO** (imposibilidad de licencia: CPT). Sin cambio |
| (b) Tooling FHIR del NHS sin licencia | **ABIERTO**, sin cambio |
| (c) NLP clínico en español | **ABIERTO**, sin hallazgos nuevos este pase |
| (d) Granularidad de adopción LATAM | **PARCIAL**: Brasil 18 % (c6) + negativa oficial de ANVISA sobre anillos y glucosa no invasiva (c10) |
| (e) Cuotas de documentación ambiental | **ABIERTO**, sin fuente |
| (f) Tooling permisivo para ABDM (India) | **PARCIAL** (c7 lo recuperó de un falso negativo de canal) |
| (g) Membresía SNOMED de los grandes países LATAM | **ABIERTO**: `snomed.org` sigue sin resolver desde este entorno |
| (h) **NUEVO** — Documentación regulatoria de dispositivo: permisiva **o** mantenida, no ambas | **ABIERTO y colocable**: `innolitics/rdm` MIT parado desde 2022-10; `openregulatory/templates` activo pero **CC-BY-NC-SA** |
| (i) **NUEVO** — Plataforma RPM permisiva y viva | **ABIERTO**: 1.049 repos en `remote patient monitoring`; el más estrellado con contenido genuino tiene **40★, es AGPL-3.0 y está parado desde 2022-01-31** |
| (j) **NUEVO** — Comunicación de dispositivo (IEEE 11073) | **ABIERTO**: 30 repos; la implementación de referencia (`signove/antidote`) es LGPL y **sin push desde 2021-05-14** |
| (k) **NUEVO** — Vínculo sanitario del SBOM | **ABIERTO, y es el de mejor relación esfuerzo/valor**: las cinco herramientas que producen el artefacto son Apache-2.0 y **ninguna es de salud** (`medical device SBOM` = 12 repos) |

---

## Pase 2026-11-25 (c11) — el plano del medicamento: dónde está el margen y por qué no puede ser «todo abierto»

### El hallazgo central: el hueco más grande del sector coincide con la mayor disposición a pagar, y con la imposibilidad de entregarlo abierto

| Sub-plano | Obligación legal | Licencia del contenido | Oferta permisiva | Lectura comercial |
|---|---|---|---|---|
| **Farmacovigilancia** | **máxima** (notificación obligatoria en todas las jurisdicciones) | MedDRA de pago + WHODrug por suscripción | **12 repos ≥10★ en el mundo** | **Aquí está el margen.** Hueco máximo + pago obligado. Pero el entregable **no puede prometerse abierto** |
| **Interacción clínica fármaco-fármaco** | ninguna (CDS) | propietaria (FDB/Multum); DrugBank CC BY-NC | **vacío** (191 repos, top-10 ≈ 42★) | **No vender todavía**: no hay substrato *ni* cifra de daño evitado (hueco (h)) |
| **Farmacogenómica** | **ninguna** | **CPIC = CC0 1.0** | **sana y activa** | **El único sub-plano entregable 100 % abierto** de una tarea de juicio clínico en toda esta KB |

La conclusión que hay que llevar a una propuesta: **el regulador crea la obligación; la licencia del
contenido decide si el código abierto puede cumplirla.** Donde el contenido está gravado, el
entregable con margen es **la capa de juicio sobre contenido que el cliente ya licencia** —un
laboratorio que notifica ya paga MedDRA— y el activo que se queda el cliente es **la biblioteca de
reglas más el banco de pruebas**, no la plataforma.

### El coste del contenido, con cifra oficial (a diferencia del CPT del ciclo 6)

| Conjunto | Coste |
|---|---|
| **MedDRA** | Reguladores y no lucrativos **0 USD**. Comercial por tramo de ingresos del grupo: **139 USD** (< 1 M) … **37.035 USD** (1–5 mil M). **+3 % en 2027.** Sin tramo publicado por encima de 5 mil M |
| **WHODrug / VigiBase** (UMC) | Suscripción por facturación. **Sin precio público** — se cita la existencia de cuota |
| **DrugBank** | *Datasets* **CC BY-NC 4.0**; comercial exige licencia pagada |
| **CPIC** | **CC0 1.0** — dominio público |
| **RxNorm / NDC / DailyMed / openFDA** | Gratis; RxNorm con licencia UMLS de registro sin coste |

**Mejora metodológica respecto del ciclo 6:** donde las cifras del CPT venían de secundarias en
conflicto, **la escala de MedDRA está publicada por la fuente oficial con tramo y cifra exacta**.
Es la primera partida de coste de contenido de esta KB que se puede poner en un presupuesto.

### Tamaño de mercado: la dispersión es el dato

| Segmento | 2026 | Horizonte | Nota |
|---|---|---|---|
| Externalización de PV | **5,79 / 8,51 / 8,7 / 9,15 mil M USD** (cuatro firmas) | 16,09 mil M (2030) – 22,99 mil M (2035) | **Horquilla del 58 % para el mismo año** |
| PV global | **9,3–13,71 mil M USD** | 15,7 mil M (2033) – 34,17 mil M (2032) | CAGR entre 7,8 % y 16,34 % según definición |
| Procesamiento de casos | **4,25 mil M USD** | CAGR 13,1 % a 2035 | **Los servicios fueron el 46 % en 2025** |

El dato sólido y vendible no es el tamaño: es que **el 46 % del procesamiento de casos se resuelve
hoy con personas**. Eso describe exactamente la condición de un encargo de automatización, y se
puede afirmar sin apoyarse en una previsión.

### Oportunidades por región

#### North America — el substrato ya es público; el encargo es el juicio y la trazabilidad

La mejor dotación de todo el plano y la única con fuentes oficiales en dominio público:
`FDA/openfda` (CC0), `FDA/open.fda.gov` (MIT, push de hoy), `coderxio/sagerx` (Apache-2.0),
`HL7/PDDI-CDS` (CC0), `PharmCAT` (MPL-2.0), `cpic-data` (CC0). **Consecuencia práctica: el *fixture*
no hay que fabricarlo**, a diferencia del plano clínico donde `synthea` resolvía ese problema — el
dato real de seguridad ya es público. Marco de venta: la **hoja de ruta de CMS del 2026-11-13**
(fases, evidencia, monitorización continua) describe literalmente los artefactos que un agente con
registro por decisión produce por construcción. **Canadá** tiene pieza propia y mantenida:
`ReyemTech/mcp-canada` (MIT, 63★/9f). Entregable con margen: **triaje y deduplicación de ICSR con
aprobación humana en todo paso con consecuencia regulatoria**, más la biblioteca de reglas como
activo del cliente.

#### EMEA — vender sobre los diez principios EMA/FDA, no sobre el AI Act

La fuente institucional de primera mano de este plano son los **diez principios comunes de buenas
prácticas de IA en el ciclo de vida del medicamento de EMA y FDA, del 2026-01-14**. Es mejor terreno
de venta que el AI Act, cuyas fechas se han movido dos veces (alto riesgo: **dic-2027** autónomos,
**ago-2028** integrados en producto regulado) — **quien construya sobre la fecha se queda sin
propuesta si la fecha se mueve otra vez**, como esta KB viene repitiendo. Substrato local real pero
**copyleft**: `vigicaen` (CeCILL 2.1, CHU de Caen), `pvm` (GPL-3.0, BIPS Bremen), `FreeVigilance/E2B`
(GPL-3.0). **Única pieza permisiva EMEA: `hpi-dhc/PharMe` (MIT, Hasso-Plattner).** Arquitectura
obligada: desplegar el copyleft **al lado** e integrar por API. Hueco vendible: **no existe
implementación abierta de la pasarela de EudraVigilance** (hueco (i)).

#### APAC — no hay substrato; el encargo es construirlo, y Japón es la puerta

Medido y dicho sin adornos: Japón **3 repos** (el mejor con 1★), China **2 repos con 0★**, India
**1 resultado y es un trabajo de curso**. La única señal viva es `pipeworx-io/mcp-jp-pmda-approvals`
(MIT, **0★**, siete días de vida). Lo que sí cambió en el marco: **Japón añadió análisis de riesgo
para agentes de IA a sus directrices empresariales en marzo de 2026** — primera directriz APAC que
esta KB registra mencionando *agentes* explícitamente. Combinado con la regla del ciclo 6 (India
tiene la puerta regulatoria más ligera y llega antes a volumen clínico), la oportunidad es
**greenfield con marco de responsabilidades ya escrito**: se construye el substrato y se entrega la
matriz de responsabilidades por fase que Singapur (AIHGle 2.0) y ahora Japón piden.

#### LATAM — no vender cumplimiento, vender coste por caso y adopción de lo que ya existe

**Dato decisivo del pase: la farmacovigilancia en LATAM aún no tiene reglas específicas de IA.**
ARCSA, ANVISA y COFEPRIS tienen expectativas, no normas. **Por tanto el argumento regulatorio no
existe aquí** —al contrario que en el ciclo 5, donde CFM 2.454/2026 era la palanca más fuerte de las
cuatro regiones— y la venta tiene que apoyarse en **coste por caso y trazabilidad**. Substrato: el
único asset con masa es `iuryLandin/bulario-api` (MIT, 100★/28f) sobre el **bulário de ANVISA**, y
**está parado desde 2025-02**; activo y diminuto a su lado `Diorgerb/dbulario` (Apache-2.0, 4★).
El encargo correcto es el mismo que c7 definió para India: **adoptar y mantener lo publicado**, no
construir de cero. **Perú** es el país de la región con marco general de IA y reglamento aprobado en
2025 — vía de entrada para un piloto con cobertura normativa. Comprador: sigue siendo **privado**
(25 % frente a 11 % público en Brasil, ciclo 6).

Y la honestidad que el pase obliga a escribir: `farmacovigilancia` en español y portugués devuelve
**69 repos cuyos seis primeros suman 7 estrellas**, con **una sola licencia** entre todos. **Pero no
es retraso regional**: la población mundial del sub-plano son **12 repos con ≥10★**. LATAM no va por
detrás de un sector poblado — el sector no está poblado en ninguna región.

### ⚠️ Marcado explícitamente como NO CITABLE en este pase

Ver la lista completa en `intel/trends.md`, T7. En resumen: ninguna cifra única de mercado de PV
(cuatro firmas, horquilla del 58 %), el precio de WHODrug (no publicado), los porcentajes de
intención de inversión (61 % / 85 % / 18 %, sin metodología), el recuento de 1.430 dispositivos de
la FDA (fuente secundaria), la fecha exacta de CFM 2.454/2026 (discrepancia sin resolver) y
cualquier cifra de coste evitable por interacción medicamentosa (no localizada en fuente primaria).

---

## Pase 2026-11-28 (c12) — el plano del diagnóstico: cuando lo que está cerrado es el modelo, la arquitectura cambia de forma

### El hallazgo central: la ley de los once pases anteriores necesita un tercer término

Hasta ahora esta KB sostenía que **el código llega permisivo y el contenido llega gravado**
(SNOMED, LOINC, X12, vademécums). La patología digital cumple la primera mitad y rompe la segunda:
el contenido **es** abierto (TCGA, PANDA, CPTAC son públicos) y lo que está cerrado es **el modelo
entrenado**. La formulación corregida, con la medición de este pase detrás:

> En un plano sanitario, la capa bloqueada es **aquella en la que se concentró la inversión que
> nadie quiere regalar**. En facturación fue el conjunto de códigos; en farmacia, la base de
> conocimiento; en patología, **los pesos**, porque el dato era público y el código era académico, y
> el único activo escaso era el entrenamiento.

Esto es falsable y conviene dejarlo escrito: si en 2027 aparece un modelo fundacional de patología
con licencia verdaderamente permisiva y sin cláusula de uso, la regla queda refutada en este plano.

### La medición que lo sostiene

| Capa del plano | Tamaño medido | Licencia dominante | ¿Entregable? |
|---|---|---|---|
| Substrato total | 509 repos (`topic:pathology`) | MIT **136** / Apache-2.0 41 / GPL-3.0 17 en `topic:digital-pathology` | mayoría sí |
| Cabezas por estrellas | 4 de 4 | **GPL-2.0/3.0** (CLAM, QuPath, pathml, bioformats) | no |
| Lectura de WSI | 6 piezas | **LGPL-2.1** (OpenSlide) + Apache/BSD/MIT | **sí** |
| Capa agéntica | 4 MCP · 9 LLM · 40 en el registro del plano | Apache-2.0 / MIT (3 adoptables) | **sí** |
| **Modelos fundacionales** | 6 cabezas medidas | **CC-BY-NC-ND · NC-SA · NC** (+1 Apache con veto de uso) | **no, ninguno** |
| Laboratorio clínico | **34 repos** (`topic:clinical-laboratory`) | 1 permisivo mantenido | hueco |

### Estructura de la oferta: quinta medición del patrón, y la primera que se desvía

Las cuatro mediciones anteriores dieron «substrato enorme + capa agéntica vacía». Esta da
**substrato enorme + capa agéntica pequeña pero real** (3 adoptables frente a 1 en nueve pases).
El patrón no se rompe: se matiza. Y el mecanismo de la desviación es identificable y no se
generaliza — la academia de patología publica el método permisivo porque retiene el valor en los
pesos. Donde el valor está en el código (facturación, EDC), el código no se publica.

### ⚠️ Marcado explícitamente como NO CITABLE en este pase

- Cualquier cifra del estudio brasileño **DOI 10.1186/s42047-025-00215-2**: el artículo existe y se
  localizó, pero `link.springer.com` no resuelve bajo la política de red de esta sesión. Anclaje
  registrado, **cifras no leídas**.
- El recuento de «~7 algoritmos de patología autorizados por la FDA» (fuente de consultoría) y el
  precio/fecha de la compra de Paige por Tempus (**fuentes en conflicto: 2024 vs ago-2025, USD
  81,25 M**).
- Las cifras de mercado de patología digital (USD 2,01 MM 2026 → 3,21 MM 2031) y de IA sanitaria en
  LATAM (0,59 → 4,43 MM): informes de consultora sin metodología publicada.
- La inversión brasileña de BRL 120 M / 50 centros oncológicos: fuente secundaria única.
- Las afirmaciones de que PMDA limita la compresión de WSI a ≤3:1 y de que NMPA exige reentrenar con
  datos domésticos: ambas provienen de páginas de mercado antiguas y **no se confirmaron en fuente
  regulatoria**.

### Huecos — estado al 2026-11-28 (c12)

| Hueco | Estado |
|---|---|
| Modelo fundacional de patología desplegable comercialmente | **Abierto y medido: no existe en el conjunto abierto.** 6 de 6 cabezas con restricción. |
| *Middleware* de instrumento de laboratorio (ASTM E1394 / LIS2-A2) | **Abierto.** Un repo permisivo mantenido (`pafirmin/go-astm`, 2★) en todo GitHub. |
| Citología | **Abierto.** `topic:cytology` = 19 repos. |
| Patología fuera de próstata (autorización regulatoria) | **Abierto.** La autorización de la FDA está concentrada en próstata y mama. |
| Capa agéntica vertical adoptable | **Parcialmente cerrado por primera vez** (3 piezas, todas librerías por la regla ★/forks). |
| Red de ingesta multi-escáner con auditoría | **Abierto**, y NPIC demuestra que es el cuello de botella real, no el modelo. |

## Pase 2026-11-29 (c13) — el plano de la población: el único plano de esta KB sin comprador identificable

### La estructura de la oferta, medida

| Piso del plano | Licencia dominante | Estado | Ejemplo cabeza |
|---|---|---|---|
| Captura / transporte / notificación | **PERMISIVA** | viva | DHIS2 BSD-3 362★ · CDC Apache-2.0 + CC0 |
| Bioinformática de patógeno y AMR | **COPYLEFT** (6 de 9 piezas AMR) | viva | abricate GPL-2.0 525★ · SORMAS GPL-3.0 333★ |
| Simulación / modelado | **PERMISIVA** (todo MIT) | viva | covasim MIT 291★ · starsim MIT 45★ |
| **Juicio agéntico (LLM)** | — | **INEXISTENTE** | `epidemiology agent LLM stars:>=10` = **0** |

**Es el primer plano de esta KB cuyo piso más bajo es el más permisivo** y cuyo piso alto está
vacío **sin que la licencia tenga la culpa**. En c11 el bloqueo era el contenido gravado; en c12
los pesos del modelo; aquí el código es permisivo, el contenido es libre y **falta el pagador**.

### Players del plano — y ninguno es una empresa

| Actor | Qué aporta | Financiación |
|---|---|---|
| Universidad de Oslo / Norad | **DHIS2** (BSD-3), sistema nacional de ~80 países | Cooperación noruega |
| Gobierno alemán / SORMAS Foundation | **SORMAS** (GPL-3), gestión de brote | Pública alemana |
| **OMS** | **Go.Data** (GPL-3), GLASS, RSI, Acuerdo sobre Pandemias | Contribuciones de Estados |
| **CDC (EE. UU.)** | NSSP, NNDSS, ReportStream — **Apache-2.0 y CC0** | Federal estadounidense |
| Institute for Disease Modeling / starsimhub | **Covasim / Starsim / EMOD** (MIT) | Filantrópica |
| PHA4GE | hAMRonization (LGPL-3.0), buenas prácticas | Alianza internacional |
| Wellcome Sanger · DTU · ETH · INSA · Durham | Bioinformática (GPL/Apache/CC-NC) | Académica pública |

**El mapa de players de este plano no tiene una sola empresa privada.** Esa es la observación
de mercado del pase, y explica la estructura de licencia mejor que cualquier regla de licencia:
*donde el proveedor es un donante, la licencia es permisiva o copyleft fuerte y no hay producto
agéntico encima, porque no hay nadie cuyo ingreso dependa de que exista.*

### Tamaño de mercado — y lo que NO se puede decir

**No se localizó ninguna cifra de mercado específica de vigilancia en salud pública.** Se buscó
en el canal global y en los cuatro regionales. Lo que existe es «IA en salud» agregada y **no
es atribuible a este plano**. Se registra como **no citable**, porque es el segundo plano de
esta KB (tras el DDI clínico de c11) **sin daño económico cuantificado en fuente primaria**, y
por la regla 3 de P31 eso significa que **todavía no es una oportunidad, es un hueco**.

Cifras disponibles, con su alcance declarado (todas de «IA en salud», no de vigilancia):
inversión en salud digital **4 mil M USD en Q1 2026, +33%** interanual (índice de un banco);
NA = **44,5%** del mercado global de IA sanitaria en 2025; LATAM **0,59 → 4,43 mil M USD
(2025→2034)**; coste medio de brecha sanitaria **7,42 M USD** por incidente a nivel global.
Encuestas de intención (81% de médicos con IA, 94% de proveedores UE, 46% APAC en 12 meses):
**la dirección es defendible, los números no** — misma regla que c11.

### El gap que debería cerrar un pase futuro

**El puente SORMAS↔DHIS2.** `SORMAS-Foundation/SORMAS-DHIS` (GPL-3.0) existe, tiene **3★/8f** y
**está parado desde 2023-04**. Los países que usan SORMAS para brote usan DHIS2 para rutina, y
hoy reconcilian a mano. Es el único hueco de este plano que tiene: artefacto identificado,
licencia conocida, dos plataformas vivas a ambos lados y un obligado con nombre. **Es el
entregable más definido de los trece ciclos** y no requiere que exista capa agéntica alguna.

## Pase 2026-11-29 (c14) — el plano de la salud conductual: la ley prohíbe el acto, y la oferta se muda al substrato

### El hallazgo central: una cuarta condición que ningún pase anterior necesitó

Catorce pases y cuatro razones distintas para que una capa agéntica salga vacía:

| Pase | Ley | Por qué se vacía la capa |
|------|-----|--------------------------|
| c6 | secuencia regulador → IG → implementación | falta el artefacto de especificación |
| c11 | **P31** | el **contenido** de conocimiento está gravado (MedDRA, First Databank) |
| c13 | **P33** | el **obligado** no puede pagar (ministerio con donantes, instrumento no vigente) |
| **c14** | **P37** | **la ley prohíbe el acto**: la terapia está reservada a un humano licenciado |

En salud conductual **las tres condiciones anteriores se cumplen** y la capa sigue vacía: hay
contenido libre (PHQ-9 y GAD-7 son escalas de uso abierto, no hay un MedDRA de la depresión),
hay código permisivo (Medplum Apache-2.0, Spezi MIT, Beiwe BSD-3), y hay comprador con dinero
(7.400 M USD de financiación de salud digital en EE. UU. en el primer semestre de 2026, Rock
Health). Lo que falta es **el permiso legal para automatizar el juicio**.

`mental health agent stars:>=10` = **9 repos en todo el mundo**, **8 de ellos sin licencia**.

### Estructura de la oferta, medida

| Capa | Estado | Evidencia |
|------|--------|-----------|
| Agente terapéutico | **vacía** | 9 repos ≥10★ en el mundo; 1 con licencia y es una survey |
| Modelo de consejería | **existe, APAC** | EmoLLM MIT 1799★; SoulChat Apache-2.0 776★; MindChat GPL-3.0 721★ |
| Substrato clínico | **sano y vivo** | Medplum Apache-2.0 2827★ (push hoy); HAPI FHIR Apache-2.0 2458★ (push hoy); Spezi MIT |
| Fenotipado digital | **sano** | Beiwe BSD-3 77★; forest BSD-3 38★ (Harvard) |
| Formulario clínico | **8 repos ≥20★ en el mundo** | cabeza `structor` 91★ **sin licencia**; alternativa `phoenix` MIT |
| Riesgo suicida / sustancias / demencia | **0 / 0 / copyleft** | los ceros sobreviven al acortamiento de la consulta |
| LATAM español-portugués | **volumen sin substancia** | 1.572 + 1.257 repos; cabeza real 6★; `portuguese clinical NLP` = 0 |

### Players del plano — y la ausencia que lo define

- **Reguladores y organismos:** FDA (Digital Health Advisory Committee, 2025-11-06, sin guía
  publicada aún), HHS/SAMHSA (42 CFR Part 2), legislaturas de Illinois, Nevada y Utah, Comisión
  Europea (AI Act), MFDS/Corea (AI Basic Act, enero 2026), MOH Singapur, CFM/ANVISA/ANPD (Brasil).
- **Academia que publica el modelo:** South China Univ. of Technology (SoulChat), SmartFlowAI
  (EmoLLM), Univ. of Manchester (MentalLLaMA), UPenn/PennShenLab (MentalChat16K), CAS-SIAT
  (CPsyCoun).
- **Academia que publica el substrato:** Stanford (Spezi, phoenix, psych-audio), Harvard/Onnela
  Lab (Beiwe), BIDMC Division of Digital Psychiatry (mindLAMP — **pero ver el aviso de licencia**).
- **Comercial open source:** Medplum (Apache-2.0), Dimagi (CommCare, BSD-3), Univ. de Oslo
  (DHIS2, BSD-3), OpenEMR, OpenMRS.
- **Servicios clínicos que se llevaron el capital de 2026:** Talkiatry (210 M USD), Grow Therapy
  (150 M USD) — **redes de clínicos humanos, no software autónomo**.

**La ausencia que define el plano:** no hay ni un producto de IA generativa para salud mental
autorizado por la FDA, frente a 1.200+ dispositivos con IA autorizados en otras indicaciones.

### Posicionamiento Globant en este plano

La frase que ordena la oferta: **vender la medición, el enrutado, el cumplimiento y la
documentación; no vender el terapeuta.** Es lo único legal en las tres jurisdicciones
estadounidenses que legislaron, lo único con substrato permisivo maduro, y lo mismo que está
absorbiendo el capital según research2guidance ("clinical infrastructure wins the funding
race"). En LATAM, además, hay un activo que **no existe y habría que construir** —NLP clínico
conductual en español y portugués con licencia permisiva— y es el hueco más limpio que ha
aparecido en catorce pases.

## Pase 2026-11-30 (c15) — el plano de la plantilla: players sin un solo incumbente de software abierto

### El hallazgo central: la oferta sigue al oráculo, no al presupuesto

Comparación controlada **dentro de una misma industria, un mismo comprador (el departamento de
RRHH de un hospital) y una misma semana de medición**. Única variable: si la cosa que decide si el
resultado es correcto puede publicarse.

| | Cuadrante / turnos | Credencialización / licenciatura |
|---|---|---|
| ¿Oráculo publicable? | **Sí** — instancias INRC 2010 / INRC-II + función de puntuación recomputable | **No** — boards estatales, NPDB, FSMB; **16 Länder** en Alemania |
| Oferta permisiva | `or-tools` Apache-2.0 **14.474★** · `timefold-solver` Apache-2.0 **1.887★** (ambos push 2026-11-30) · `roster-wizard` MIT 65★ · `NurseScheduler` MIT 35★ | `provider credentialing` → **100 repos, todos a 0★** · `medical licensure` → **7 en el mundo** |
| Presupuesto del comprador | Menor | **Mayor** |

Es la formulación más falsable que esta KB ha conseguido de la tesis del pase financiero (c8).
**Pregunta que dimensiona cualquier engagement:** *¿puede irse a un repo público la cosa que
decide si esto está bien?* Si sí → adoptar. Si no → construir contra el libro del cliente y
cobrar la integración con el registro que el cliente ya paga.

### Players del plano — y lo que falta en este mapa

| Actor | Tipo | Qué aporta a este plano |
|-------|------|-------------------------|
| **OMS** | Normativo global | *Global Code of Practice* (2010); *Support and Safeguards List* (55 países en la de 2023; borrador de 36 presentado en marzo de 2026, **sin publicar al cierre del pase**); método **WISN** de indicadores de carga de trabajo |
| **HRSA / Bureau of Health Workforce** (EEUU) | Estado, datos | Proyecciones de enfermería 2023-2038 (dic-2025). **Es el dato de demanda más citable del plano** |
| **DHSC / NHS England / NHS Employers** | Estado, comprador | Código de prácticas de reclutamiento internacional, *red list*, objetivo <10 % para 2035 |
| **Ahpra / NMBA / ANMAC** (Australia) | Regulador profesional | La vía de registro de cualificados internacionales: proceso con estados y plazos |
| **OPS/PAHO** | Normativo regional | *La fuerza de trabajo en salud en las Américas* (abr-2025); alerta sobre nueve países sudamericanos (abr-2026) |
| **IntraHealth International** | ONG, software | **iHRIS** — el único HRIS sanitario vertical del mundo (LGPL-3.0, 41★, 60 forks) |
| **Timefold / Google OR** | Vendor de motor | Los dos solucionadores Apache-2.0. **No son verticales sanitarias y no pretenden serlo** |
| **Frappe** | Vendor de plataforma | `hrms` (GPL-3.0, 9.135★) sobre ERPNext: el RRHH abierto más grande, copyleft |
| **Medic / Community Health Toolkit** | ONG, software | `cht-core` (AGPL-3.0, 565★, 438 forks): la plantilla comunitaria desplegada |
| **ANS** (Francia) · **HL7 Australia** · **Da Vinci/HL7** | Estándares | Los tres perfiles FHIR de directorio de profesionales, los tres **MIT** |

**Lo que falta en este mapa y conviene decirlo:** no hay **ni un solo incumbente de software
comercial de cuadrantes sanitarios** entre los actores con artefacto abierto, y no hay **ningún
vendor** en la capa de credencialización abierta. El plano tiene normadores, Estados y ONG; la
capa de producto es privada y cerrada por completo. Es la **segunda vez** que esta KB encuentra un
plano cuyo mapa de actores abiertos no incluye una sola empresa de producto (la primera fue
vigilancia poblacional, c13) — pero aquí, a diferencia de c13, **sí hay mercado y sí hay
comprador con presupuesto**. Esa combinación —comprador solvente, norma vigente, cero incumbente
abierto— es la más favorable que la KB ha registrado en quince pases.

### Estructura de la oferta, medida con 16 consultas

| Capa | Consulta literal | TOTAL | Cabeza | Estado |
|------|------------------|-------|--------|--------|
| Motor | `employee scheduling optimization` | 163 | 14.474★ Apache-2.0 | **Industrial** |
| Dominio del cuadrante | `nurse rostering` | 178 | 65★ MIT (push 11-28) | Pequeño, permisivo, vivo |
| Dominio del cuadrante | `nurse scheduling` | 638 | 56★ Apache / 35★ MIT | Sano |
| Dominio del cuadrante | `shift scheduling healthcare` | 98 | 16★ sin licencia | Enjambre 0★ |
| HRIS vertical | `iHRIS` | 108 | 41★ LGPL-3.0 | **Un único proyecto** |
| HRIS en el substrato | `org:dhis2 human resource` | **0** | — | **No existe** |
| Directorio | `FHIR Practitioner PractitionerRole` | **2** | 2★ MIT (ANS) | Dos en el mundo |
| Verificación | `provider credentialing` | 100 | **0★** | Demanda sin código |
| Verificación | `medical licensure` | **7** | 0★ | — |
| Formación continua | `continuing professional development health` | **4** | — | **Cero genuino** (4 colisiones) |
| Delegación | `task shifting health` | **4** | — | **Cero genuino** (4 colisiones) |
| Agéntica | `nurse rostering LLM agent` | **0** | — | — |
| Agéntica | `workforce planning agent LLM healthcare` | **0** | — | — |
| Colisión | `rostering LLM` | 66 | 55★ roster de cuotas de LLM | Vocabulario |
| Colisión | `staff scheduling LLM` | 22 | 8★ empresa de agentes IA | Vocabulario |
| Colisión | `scheduling MCP server` | **1.131** | — | Citas de paciente |
| RRHH genérico | `frappe hrms` | 205 | **9.135★** GPL-3.0 | Copyleft |

### ⚠️ Marcado explícitamente como NO CITABLE en este pase

Constancia de método, porque afecta a todo lo regulatorio de arriba:

- **La política de red de esta sesión sólo resuelve hosts de GitHub.** `curl` a cualquier otro
  dominio devolvió `000` y `WebFetch` devolvió `ENOTFOUND` para `who.int`, `paho.org`,
  `nhsemployers.org` y `schedulingbenchmarks.org`. **Las 28 URLs de GitHub de este pase están
  verificadas una por una con `git ls-remote` (28 vivas, 0 muertas) y sus licencias leídas por
  bytes; las fuentes no-GitHub NO han podido verificarse por URL en este pase** y proceden de
  resultados de búsqueda. Tratarlas como pista con fecha y nombre de fuente, no como cita
  verificada: antes de meter cualquiera en una propuesta, abrir el documento primario.
- **La lista de la OMS de 2026 no está publicada.** El borrador de 36 países aparece en un
  documento del Consejo Ejecutivo de marzo de 2026. **No construir contra el borrador.**
- **Cifras de déficit de Alemania:** las fuentes del pase dan entre ~30.000-40.000 y >300.000
  según el recorte, y una proyección de ~200.000 para 2030 atribuida a la DKG que no se pudo
  confirmar en fuente primaria. **La dirección es firme, el punto no.** Usar la dirección.
- **Requisitos de Ahpra/ANMAC y cifras de flujo filipino:** proceden de guías comerciales de
  migración, no de los organismos. Verificar antes de comprometer plazos con un cliente.
- **Cifras de mercado de IA sanitaria por región:** siguen siendo de informes comerciales de
  proveedor único; se mantiene la regla de la KB de usar la dirección y no el punto.

### Huecos de este plano — por función

- **(g) No hay agente de cuadrante en el mundo por encima de 0★**, con substrato de motor
  industrial disponible y permisivo. Hueco de construcción, no de adopción, y el más limpio del
  pase.
- **(h) No hay puente iHRIS ↔ DHIS2.** El substrato nacional de ~80 países no cubre plantilla;
  las dos licencias (BSD-3 y LGPL-3.0) son compatibles en un despliegue y nadie lo ha construido.
- **(i) No hay gestor de obligación de reclutamiento ético.** La *red list* es norma vigente para
  los empleadores del Reino Unido y se gestiona a mano.
- **(j) No hay software abierto de formación continua obligatoria (CPD)** ni de delegación de
  tareas, y en los dos casos la obligación es legal y universal. A diferencia del plano conductual
  (c14), aquí **nada lo prohíbe**: simplemente no se ha hecho.
- **(k) Credencialización: reclasificado como imposible de licenciamiento de datos**, no como
  hueco de mercado — mismo diagnóstico que el ciclo de ingresos con CPT. Lo vendible es la
  orquestación encima del acceso que el cliente ya paga.

## Pase 2026-12-01 (c16) — el plano de la cadena de suministro: el primer plano con obligado privado, fecha vencida y cero oferta agéntica

### El hallazgo central: P33 se cumple en sus dos primeras condiciones y el vacío persiste

c13 formuló **P33, la regla del pagador**, con tres preguntas en orden. Aplicada a este plano:

| Pregunta de P33 | c13 (población) | **c16 (cadena de suministro)** |
|---|---|---|
| ¿Quién está obligado y tiene presupuesto? | Ministerio financiado por donantes | **Fabricante, distribuidor mayorista y dispensador: PRIVADOS** ✅ |
| ¿Es vinculante HOY? | No (anexo PABS pendiente) | **Sí: DSCSA cerró su último tramo el 2026-11-27; EUDAMED legacy el 2026-11-27; China recoge datos desde el 2026-01-01; ANMAT opera** ✅ |
| ¿Hay cifra de daño en fuente primaria? | No | **No obtenida en este pase** ❌ |

**Es el primer plano de los dieciséis en el que las dos primeras condiciones se cumplen
limpiamente.** Y el vacío agéntico es igual de absoluto que donde no se cumplían:
`pharmaceutical supply chain agent LLM` = **0**, `medical supply chain MCP` = **0**. Eso **refuta
la explicación más cómoda** que esta KB venía arrastrando —que la capa agéntica falta donde no hay
comprador— y la sustituye por una más incómoda: **falta también donde hay comprador privado,
obligación vencida y norma abierta.** Lo que falta, por tercera vez consecutiva pero ahora sin
excusa de mercado, **es el producto**.

### La estructura de la oferta, medida — y es la inversa de c13

| Capa | Licencia | Evidencia |
|------|----------|-----------|
| Norma e identificación | **PERMISIVA, y la publica el normalizador** | `org:gs1` = 34 repos, **los 5 primeros Apache-2.0**; `org:openepcis` = 28, **los 6 primeros Apache-2.0** |
| Implementación de EPCIS | **PERMISIVA pero diminuta** | `EPCIS repository stars:>=10` = **4 en el mundo**, y **2 de los 4 parados** (2023, 2019) |
| Vertical desplegada | **COPYLEFT AL 100 %, SIN UNA EXCEPCIÓN** | OpenBoxes EPL-1.0 938★ · OpenLMIS AGPL-3.0 · open-mSupply licencia territorial propia · cold-chain GPL-3.0 · openboxes-mobile **sin fichero** |
| Agéntica | **INEXISTENTE** | 0 / 0 / 1(0★) / 14(cabeza 0★) |

**PRIMERA VEZ EN DIECISÉIS PASES QUE LA CAPA VERTICAL NO OFRECE NI UNA OPCIÓN PERMISIVA.** c13
pudo escribir «DHIS2 es la única vertical permisiva del plano» (BSD-3). Aquí **no hay ninguna**, y
por eso la recomendación de `verticals/solutions.md` es, por primera vez, **no usar la vertical del
sector** sino un ERP generalista con la capa GS1 encima.

### Players del plano — y por primera vez el mejor licenciante es un organismo de normalización

| Actor | Tipo | Papel medido |
|-------|------|--------------|
| **GS1** | Organismo de normalización global | **El mejor licenciante del plano.** 34 repos, los 5 más estrellados Apache-2.0: resolver, motor de sintaxis, motor de simbología, vocabulario web |
| **OpenEPCIS** | Proyecto/comunidad | 28 repos Apache-2.0, incl. **Pasaporte Digital de Producto** antes de ser exigible |
| **OpenBoxes** | ONG / comunidad | Incumbente abierto del WMS sanitario (938★), EPL-1.0, activo |
| **OpenLMIS** | Consorcio de donantes | *Last mile* de commodities de salud, AGPL-3.0, activo |
| **mSupply Foundation** | Fundación (Nueva Zelanda) | LMIS con **licencia propia restringida por territorio** |
| **ASHP** | Sociedad profesional (EE.UU.) | Fuente autorizada de desabastecimiento; **publica sin licencia** |
| **McKesson** | Distribuidor mayorista | Canal digital donde los clientes acceden a datos de transacción DSCSA |

**Esto corrige y mejora el hallazgo de c13.** c13 concluyó que «la CDC es el mejor licenciante del
plano pero de menor alcance (todo específico de EE.UU.)» y lo registró como la primera vez que *NA
tenía la mejor licencia y el peor alcance*. Aquí el mejor licenciante **no es una agencia
nacional sino el organismo normalizador global**, y por tanto **su alcance es global por
construcción**: la misma tubería sirve en los cuatro canales regionales. El patrón fiable no es
«la agencia nacional publica sin licenciar» —depende de la agencia, como ya avisó c13— sino
**«quien publica la norma, la licencia bien»**, que hasta ahora no ha fallado.

### ⚠️ Marcado explícitamente como NO CITABLE en este pase

- **Toda cifra de tamaño de mercado de cadena de suministro sanitaria.** Lo encontrado procede de
  *market research* y blogs de proveedor (incluido un «11,58 B USD para 2033» y un «40,11 % de
  cuota de NA en 2025»): **dispersión y origen comercial** ⇒ se usa la dirección, no el punto.
  **Tercer plano de esta KB sin daño cuantificado en fuente primaria**, tras el DDI clínico de c11
  y la vigilancia de c13, y por la regla 3 de P31/P33 eso significa que la tercera condición del
  pagador **sigue abierta**.
- **Las fechas de la DSCSA y de EUDAMED**: coherentes entre varias fuentes secundarias, pero
  **`fda.gov` no resuelve en esta sesión** (ver nota de canal en `intel/trends.md`), así que **no
  están confirmadas en fuente primaria**. Se citan como secundarias y con esa marca.
- **La clasificación de renta del Banco Mundial**: `documents1.worldbank.org` **tampoco resuelve**.
  Umbral FY27 (> 14.375 USD) y la pertenencia de Chile, Uruguay y Panamá a ingreso alto provienen
  de **listas secundarias concordantes**; la lista debe reconsultarse **en cada encargo**.
- **Las fechas de las obligaciones de alto riesgo del Reglamento de IA de la UE**: fuentes
  **contradictorias** (agosto 2026 vs. diciembre 2027 / agosto 2028 tras el *Digital Omnibus*).
- **El mes de las Opiniones de la NMPA china** (marzo vs. abril de 2026) y el **~60 % de cobertura
  de trazabilidad de especialidades en India** (blog comercial).
- **Los pronósticos de 2026 de consultora** (inversión en salud digital de 4.000 M USD en el
  1T 2026 y +33 % interanual; coste medio de brecha sanitaria de 7,42 M USD): dirección
  defendible, **números no atribuibles a fuente primaria**.

### Huecos de este plano — por función, con artefacto cuando existe

- **(m) El puente FHIR ⇄ logística.** `FHIR supply chain` = **1 repo en el mundo** (0★) frente a
  **236** menciones de FHIR en esta KB. `SupplyRequest`, `SupplyDelivery` e `InventoryReport` están
  en la norma y **no tienen implementación abierta con tracción**. Hueco mejor definido del pase y
  **no requiere capa agéntica**: es integración de dos normas que ya existen.
- **(n) El cliente de EUDAMED licenciado.** `openregulatory/eudamed-api` (20★) es no oficial y
  **sin fichero de licencia**, último push 2025-04.
- **(o) El catálogo maestro de producto en abierto.** `GDSN product data healthcare` = **0** y
  `UDI device identifier FDA` = **0**: la tabla sin la cual ninguna trazabilidad cuadra no tiene
  capa abierta.
- **(p) La previsión de desabastecimiento.** `stockout forecasting health` = 18 repos **todos a 0★
  y sin licencia**; `drug shortage` = 269 con la cabeza **parada desde 2012**. Demanda clínica
  inmediata, software muerto.
- **(q) El ciclo de vida del producto en EPCIS tras un recall.** `recall` = 0 en esta KB y no se
  localizó artefacto: el evento más caro de la cadena (la retirada) no tiene soporte abierto.

## Pase 2026-12-01 (c17) — el plano del registro civil: la capa que el regulador publica determina la capa en que aparece el open source

### ⚠️ Defecto de red — SEXTO pase consecutivo sin UN SOLO texto regulatorio primario

**Ninguna cifra legal, fecha o umbral de este pase procede de fuente primaria.** Comprobado
explícitamente en esta sesión: `www.cdc.gov`, `icd.who.int`, `www.who.int`, `www.ons.gov.uk`,
`www.legislation.gov.uk`, `crvsgateway.info`, `www.bfarm.de` y `www.opencrvs.org` devuelven **HTTP
000**, y `WebFetch` confirma **`getaddrinfo ENOTFOUND`**: están **fuera de los dominios de red
permitidos de la sesión**. `github.com`, `raw.githubusercontent.com` y `git` **sí** funcionan, y por
eso **licencias, bytes, sha256, estrellas, forks y `pushed_at` de este pase son de primera mano**.
`codeload.github.com` es **defecto nuevo**: devuelve **403** por el proxy, así que listar un árbol
por tarball no funciona y hay que usar clon superficial.
**Donde las fuentes secundarias se contradicen, se imprime la contradicción.**

### El hallazgo central y es una CORRECCIÓN de la ley de c16, no una confirmación

c16 cerró con *«quien publica la norma, la licencia bien»* y lo dio por no fallado. **Aquí falla**,
y el plano permite medir por qué. Cinco reguladores, cinco artefactos distintos, y **la oferta
abierta no aparece donde la norma es más dura sino en la MISMA CAPA que el regulador publica**:

| Región | Qué publica el regulador | Qué open source aparece | Capa |
|---|---|---|---|
| **North America** | **Un formato + código de referencia + banco de pruebas** (VRDR FHIR R4, `canary`, VIEWS) | **6 repos Apache-2.0 que LEEN Y ESCRIBEN** el formato; 39 jurisdicciones certificando | **Cliente de escritura** |
| **EMEA (UK)** | **Un proceso estatutario** (escrutinio del *medical examiner*, MCCD nuevo) | **CERO en la capa obligada**; MIT sólo en las capas vecinas (ONS, HMPO) | **Ninguna donde está el deber** |
| **EMEA (DE/OMS)** | **Reglas + un BINARIO GRATIS** (Iris, DORIS) | **Nada que lo sustituya** | **Ninguna** |
| **APAC (India)** | **Un portal obligatorio** (CRS) | **Cero implementaciones**; sólo medición de su fallo | **Auditoría externa** |
| **LATAM (Brasil)** | **Un almacén de datos** (OpenDATASUS, SIM/SINASC) | **4 artefactos, 4 de LECTURA, 0 de registro** | **Analítica de lectura** |

**El mecanismo, y es más fino que «formato sí / formato no» de automotive:** un **formato** es una
especificación que un tercero debe implementar ⇒ aparecen **clientes de escritura**. Un **almacén
de datos** se consume ⇒ aparece **analítica de lectura**. Un **portal** se obedece ⇒ no aparece
nada implementable y sólo cabe **auditar su fallo desde fuera**. Un **proceso** no tiene esquema
⇒ no aparece nada.

**Y el caso nuevo que no estaba en ningún pase anterior de esta flota: el BINARIO GRATIS.** Iris y
DORIS son gratuitos, mantenidos y oficiales. **Un binario gratuito es MÁS hostil a la oferta
abierta que la ausencia de herramienta**, porque ocupa el nicho sin conceder derechos: nadie
reimplementa gratis lo que ya le dan gratis, y nadie puede redistribuirlo ni auditarlo.
**Resultado medido: la codificación de causa básica —el acto central del plano— no tiene
implementación abierta verificable en ninguna región.** Automotive observó que la severidad de la
norma es irrelevante; este pase añade que **la generosidad del regulador también puede esterilizar
el ecosistema.**

⇒ **Formulación que sustituye a la de c16:** *quien necesita ser **implementado por terceros**
licencia bien; quien sólo necesita ser **obedecido** no licencia; y quien **regala el binario**
impide que exista alternativa abierta.*

### P39 — la regla del artefacto, y por qué es una regla de ARQUITECTURA y no de mercado

Esta KB numera sus reglas en el lado `intel/` (máximo real **P38**; la serie es dispersa:
12, 17-20, 26, 27, 29, 31, 33, 37, 38). **Esta es P39** y se numera desde el máximo verdadero.

> **P39: antes de proponer arquitectura, identificar QUÉ artefacto publica el regulador, porque
> eso determina en qué capa puede existir código y en cuál no.** Formato ⇒ se construye un
> cliente. Almacén ⇒ se construye analítica. Portal ⇒ se construye conciliación y evidencia de
> fallo, **nunca** una reimplementación. Proceso ⇒ se construye el *workflow*, y se cobra entero
> porque no hay substrato. **Binario gratuito ⇒ no competir con él: envolverlo o rodearlo.**

P39 **predice el coste antes del descubrimiento**, que es lo que P33 (la regla del pagador) no
hacía: P33 dice si alguien puede pagar; P39 dice **cuánto hay que construir**. Aplicadas juntas a
este plano: el obligado es público y financiado en las cuatro regiones (**P33 ✅ en sus dos
primeras condiciones**, y es el segundo plano consecutivo que las cumple tras c16), y P39 dice que
**el trabajo es mínimo en NA y máximo en EMEA-UK** — lo contrario de lo que sugeriría mirar sólo
la madurez del mercado.

### Players del plano — y por primera vez el mejor licenciante es un CONTRATISTA del Estado

| Actor | Tipo | Papel medido |
|---|---|---|
| **MITRE / Nightingale Project** | Contratista FFRDC del gobierno de EE.UU. | **El mejor licenciante del plano**: 6 piezas **Apache-2.0** vivas, incl. el *framework* de prueba. Escribe el cliente del formato que el NCHS exige |
| **NCHS / NVSS** | Agencia federal (EE.UU.) | Publica el formato y opera STEVE, VIEWS y los eventos de certificación. **Su propio prototipo de EDRS no tiene licencia** |
| **HL7** | Organismo de normalización | Publica la IG de VRDR y **NO la licencia** (251 ficheros, 0 ficheros de licencia) |
| **OpenCRVS (Plan International y socios)** | ONG / bien público digital | **Incumbente abierto del registro civil**: MPL-2.0, 123★/114f, push diario |
| **OMS** | Organismo normativo global | Publica CIE-11, **DORIS** y el Instrumento de Autopsia Verbal. El instrumento se distribuye **sin licencia**; la ICD API se licencia **aparte** |
| **Iris Institute / BfArM** | Autoridad nacional (Alemania) | Codificación multicausa, **ICD-11 desde nov-2025**. *Free, closed source* según CRVS Gateway |
| **ONS / HMPO (Reino Unido)** | Estado británico | **Publica en MIT** — pero estadística y registro, **no** el escrutinio médico que su propia reforma impuso |
| **DATASUS (Brasil)** | Agencia nacional | Publica **datos** (SIM/SINASC) y no interfaz de escritura: el ecosistema lo suple con un raspador |
| **MOSIP** | Plataforma de identidad | Contraparte de interoperabilidad de OpenCRVS (`opencrvs/mosip`, MPL-2.0) |

**Esto refina el hallazgo de c16** («el mejor licenciante no es una agencia nacional sino el
organismo normalizador global, y su alcance es global por construcción»). Aquí se invierte: el
organismo normalizador global (HL7, OMS) **es el peor licenciante del plano**, y el mejor es un
**contratista nacional** cuyo alcance es, por construcción, **sólo EE.UU.** ⇒ **el patrón «quien
publica la norma la licencia bien» queda descartado como regla general de esta flota**: en c16 el
normalizador era GS1 y licenciaba Apache-2.0; aquí es HL7 y no licencia nada. **Depende del
organismo, no del papel.**

### ⚠️ Marcado explícitamente como NO CITABLE en este pase

- **Todas las fechas, cifras y bases legales** de las cuatro regiones: **secundarias sin
  excepción** (ver defecto de red). En particular la fecha del 9-sep-2024, el S.I. 2024/492, el
  1-oct-2023 indio y las resoluciones brasileñas **no están confirmadas en primaria**.
- **El 1,1 % / 6.141 muertes de la ONS para 2025**: **incoherente con un deber universal**; se
  imprime como discrepancia, **no** como tasa de adopción.
- **Las 39 jurisdicciones pre-certificadas** y el calendario de eventos de prueba: proceden de
  boletines NVSS leídos **a través de buscador**, con extracción de texto descrita como confusa por
  la propia herramienta. **Dato más valioso del pase para re-verificar en primaria.**
- **El estado de licencia de DORIS y de Iris**: **contradictorio en las fuentes** (bien público
  digital / *open source tool* / *free, closed source*). **Sin resolver a propósito.**
- **El «84 % exact-code»** de `icd10-coding-assistant`: autodeclarado en el README, no medido aquí.
- **Las versiones «ICD API 2.6.0 / DORIS 1.2.0»**: de una entrada de blog, no confirmadas.
- **El estudio brasileño de cobertura SINASC/SIM es de 2006**: se cita con su antigüedad.
- **Todo pronóstico de consultora** de las cuatro búsquedas regionales (81 % de médicos usando IA,
  44,5 % de cuota NA, 0,59 B USD en LATAM, 46 % de programas APAC iniciados en 12 meses, 30 % de
  PoC que llegan a producción): **dirección defendible, números no atribuibles a primaria**.
- **No se ubicó** instrumento de registro de defunción para **Japón, China, México, Argentina,
  Colombia ni Chile**. **Huecos declarados, no cobertura.**

### Huecos de este plano — por función, con artefacto cuando existe

- **(r) El codificador de causa básica abierto.** **El hueco mayor del pase y el acto central del
  plano.** No existe implementación abierta verificable de las reglas de selección de la CIE en
  ninguna región; lo ocupan dos binarios gratuitos no auditables.
- **(s) La capa de escrutinio del *medical examiner* (Inglaterra y Gales).** Deber estatutario
  desde 2024, **dos topologías distintas**, cero repos. El Estado ya publica en MIT a su lado.
- **(t) La API de escritura del registro de mortalidad brasileño.** Hueco **declarado por el autor
  de `brazil-death-data`** como su motivo de existencia.
- **(u) La licencia del Instrumento de Autopsia Verbal OMS 2022.** 23 forks, 7 ficheros, **sin
  concesión**: el cuestionario obligatorio no otorga derechos a quien debe recogerlo.
- **(v) La conciliación hospital ⇄ portal CRS en India.** Existe quien **mide** el fallo
  (`india-crs-registration-timeliness`, MIT, 0★); nadie lo **remedia**.
- **(w) GPL-2 vs GPL-3 dentro del propio ecosistema de autopsia verbal.** `openVA` (cabeza) es
  **GPL-2** y depende de paquetes **GPL-3**; y `nbc4va`, dependencia declarada, es un **slug
  muerto**. Nadie lo ha resuelto en el repositorio.

## Pase 2026-12-02 (c18) — el plano de la ambulancia: cuando el derecho a transmitir está cerrado, la oferta abierta no desaparece, se DESPLAZA a las capas sin guardián

### ⚠️ Grado de fuente de este pase — y el defecto de red cambió de naturaleza
- **Primario (resuelve y se leyó byte a byte):** `github.com` y `raw.githubusercontent.com`.
  Todo dato de licencia, tamaño, sha256, estrellas, forks, issues y fecha de push de este pase es
  **primario y reproducible**: **53/53 URLs resueltas con `git ls-remote`, 0 muertas**, y
  **35 estados de licencia determinados por lectura de bytes** con sha256.
- **Secundario (NO primario, y hay que decirlo en cualquier entregable):** **todo** hecho
  regulatorio de este pase — las reglas de cumplimiento del NEMSIS TAC, los umbrales de Alabama y
  New Hampshire, las fechas de California y Georgia, y el régimen de solicitud del *Public-Release
  Research Dataset*. Proceden de **fragmentos de búsqueda**, no de la norma leída.
- **OCTAVO pase consecutivo sin UN SOLO texto regulatorio primario, pero el defecto es DISTINTO y
  más específico que en c12-c17:** no es HTTP 000 ni un servidor caído. `nemsis.org` y
  `git.nemsis.org` **fallan en resolución DNS** (`getaddrinfo ENOTFOUND`) por **política de red de
  la sesión**, verificado por dos canales (`curl` → `000`, y el buscador de páginas →
  `ENOTFOUND`). Es una **restricción del entorno, no una indisponibilidad del regulador**: la
  distinción importa porque la primera se arregla permitiendo el dominio y la segunda no se arregla.
- **⚠️ HALLAZGO DE INSTRUMENTO QUE AFECTA A TODA LA FLOTA: GitHub NO ES EL ÍNDICE DE ESTE PLANO.**
  Un fragmento de búsqueda expuso una URL de la forma
  `git.nemsis.org/projects/NES/repos/new-hampshire/raw/...`: **el propio regulador opera su servidor
  git con repositorios POR ESTADO**, fuera de GitHub. No se pudo entrar (DNS), así que **se declara
  como indicio secundario y no como inventario**. Pero la consecuencia metodológica es inmediata y
  se aplica ya: **un censo hecho sólo sobre GitHub ve este plano como vacío cuando no lo está.**
  Esto explica por qué buscar `nemsis` en GitHub devuelve, en las tres primeras posiciones, una gema
  Ruby de 2017, **un mod de DayZ** y un guion de un festival de teatro de 2013.

### El hallazgo central — y REFINA la ley de legal c21 en vez de repetirla
La ley vigente en la flota decía: *publicar el formato es necesario pero no suficiente; lo que decide
es si un tercero no acreditado puede transmitir.* **Este plano la confirma y le añade el mecanismo
que faltaba: qué le pasa a la oferta abierta cuando no puede transmitir.** No se extingue. **Se
desplaza, y se desplaza a tres capas concretas, todas fuera del registro oficial:**

1. **Análisis de la estadística ya publicada.** Reino Unido (retrasos de entrega en puerta), Japón
   (mapa de tiempos de traslado), Brasil (cuatro cuadros de mando del SAMU), EE. UU. (`zolltools`).
2. **Simulación.** `JEMSS.jl` (Apache-2.0, Auckland): despacho y ubicación de ambulancias simulados.
3. **Despacho de la organización que está fuera del régimen de certificación.** `Resgrid`,
   `TicketsCAD` y `crowdcad` sirven **bomberos y EMS voluntarios** — y los tres se detienen antes
   del registro de paciente.

**La prueba más dura es de código, no de prosa:** `Resgrid/Core`, 240★ y Apache-2.0, **menciona
`NEMSIS`, `ePCR` y `patient care report` cero veces en su README**. El CAD abierto más grande del
mundo se detiene exactamente en la línea donde empieza la certificación de proveedor. Y hay un
**cuarto desplazamiento, el más literal de todos**: cuando ni siquiera la LECTURA tiene vía legítima,
la oferta baja a la capa física — `BOSWatch` (133★) **decodifica el busca del despacho alemán con un
SDR**, porque no hay API que consumir.

**Corolario operativo para Globant:** en este plano, preguntar «¿hay open source?» da la respuesta
equivocada. La pregunta es **«¿en qué capa está permitido?»**, y la respuesta define el entregable:
en NA el pre-vuelo de conformidad (nunca el ePCR), en LATAM el registro mismo (porque no hay puerta),
en EMEA el conciliador de handover, en APAC el modelo auditable con su monitor de deriva.

### Players del plano — y por primera vez el mejor licenciante NO publica software
| Actor | Qué aporta | Licencia (leída por bytes) | Lectura |
|---|---|---|---|
| Resgrid (comercial + abierto) | CAD, personal, turnos, AVL | Apache-2.0 11.331 B `ce3eb20818c0` | El mejor substrato permisivo del plano, y deliberadamente NO toca el ePCR |
| The Paramedic Foundation | Pack de narrativa de PCR asistida | CC BY 4.0 **por resumen escrito a mano** (2.521 B) | Mejor intención que instrumento: ver modo de fallo nº 12 |
| IHE PCC (comité) | Perfil de interoperabilidad EMS | CC-BY-4.0 18.656 B `9e5f1b3c610b` | Un organismo de normalización otra vez como mejor licenciante, como en c16 |
| Jonas Köritz (particular) | Signos tácticos vectoriales | CC-BY-4.0 18.649 B `95df2e956486` | **181★: el artefacto más adoptado del plano en EMEA no es software** |
| Univ. de Auckland | Simulación de despacho | Apache-2.0 11.357 B `c71d239df917` | Única ingeniería de sistemas permisiva; sin push desde 2024-06-28 |
| Cohorte académica coreana | Predicción prehospitalaria + deriva | MIT (4 ficheros, 4 hashes) | Substrato metodológico citable; **★≈forks ⇒ no es adopción** |
| NEMSIS TAC (regulador) | XSD, Schematron, diccionario, dataset | No evaluable: dominio no resuelve | Publica todo el formato **y** controla quién transmite |

### ⚠️ Marcado explícitamente como NO CITABLE en este pase
- **Cualquier fecha, umbral o regla del NEMSIS y de los estados de EE. UU.** (Alabama 90 %/50 ePCR,
  New Hampshire, California 1-1-2024, Georgia doble Schematron): **fuente secundaria**, dominio no
  resuelto. Si entra en una propuesta, se verifica contra `nemsis.org` y el boletín del estado.
- **La existencia y el contenido de `git.nemsis.org`**: indicio de un fragmento de búsqueda. **No
  se inventarió.** No se cita como hecho de cobertura.
- **Las cifras de mercado y adopción de los informes de consultoría** recogidos en este pase
  (inversión digital, % de adopción, cuota regional): previsiones de vendedor o analista, no medición.
- **La cohorte coreana como evidencia de adopción.** Es cohorte. Se cita por método, no por tracción.

### Huecos de este plano — por función, con artefacto cuando existe
| Función | Estado | Evidencia |
|---|---|---|
| ePCR abierto que transmita a un estado de EE. UU. | **VACÍO** | 0 repos; la vía exige certificación TAC + prueba estatal |
| Registro de trauma abierto y mantenido | **ABANDONADO** | `OpenTraumaRegistry` MIT, sin push desde 2022-12-08 |
| Implementación abierta del registro Utstein | **VACÍO** | `Utstein resuscitation registry` → 0 resultados |
| Agente prehospitalario con licencia permisiva y mantenido | **VACÍO** | el de más tracción (`EMS-Pipeline`, 36★) **no tiene licencia** |
| Pieza prehospitalaria abierta en AR/CL/CO/MX/PE | **VACÍO** | sólo documentos de campo y páginas de servicios |
| Oferta abierta del lado ESCRITURA en JP/CN/SG/AU | **VACÍO** | todo lo ubicable es lectura o esqueleto |
| Lectura del dato nacional de EE. UU. | **EXISTE pero RACIONADA** | dataset por solicitud, 1 año inicial, desidentificado |

## Pase 2026-12-02 (c19) — el plano del órgano: cuando el centro está PROHIBIDO, la oferta abierta ocupa las cuatro periferias sin guardián

c18 concluyó que en la ambulancia la barrera no es la madurez del modelo sino **el derecho a
transmitir**. El plano del órgano es **el caso límite de esa ley**: aquí no hay derecho a transmitir
que comprar, porque la asignación nacional es **un monopolio de custodia designado por ley** —una
lista única por país o por alianza de países, operada por un organismo concreto. **No existe, ni
puede existir, un «Odoo del trasplante».**

**Y sin embargo la oferta abierta no desaparece: se coloca, otra vez, en las capas sin guardián.**
Aquí son **cuatro, están todas medidas, y todas son vendibles**:

| Capa sin guardián | Qué la ocupa | Licencia dominante | Tracción real |
|---|---|---|---|
| **Normalización inmunogenética (HLA)** | `py-ard`, `GFE`, `gfe-db`, `py-gfe` (NMDP) | **LGPL-3.0 / GPL-3.0** | **20★/17f** — lo más adoptado del plano |
| **Optimización de intercambio cruzado (KPD)** | `kidney_solver`, `KidneyExchange`, `OpenKPD`, `kpd_opt`, `kpd-mexico-optimizer` | **GPL-2.0** arriba, **MIT** abajo | 17★/17f y 9★/12f |
| **Simulación de política de asignación** | `KidneyAllocation.jl` (MIT), `ETKidney` (**sin licencia**), `ELAS` (GPL-3) | **mixta, y ahí está el problema** | ★0 los tres |
| **Control de calidad del injerto** | `Swisstransplant/EXAM` + `swt` | **AGPL-3.0 / GPL-3.0** | 2★ y 1★ |

**La capa prohibida es el CENTRO** (la lista y el matching), **y las cuatro permitidas son todas
periféricas.** Por eso en este plano la pregunta «¿hay open source de trasplante?» da la respuesta
equivocada: la correcta es **«¿qué periferia toca el encargo?»**, y la respuesta define el entregable
(NA: el migrador de expediente de donante entre OPOs + integración multi-proveedor; EMEA: el informe
de cambio de regla y la calidad de injerto; APAC: el motor de reglas por estado y el modo degradado;
LATAM: el optimizador calibrado y el cuadro de equidad).

### Players del plano — y por tercera vez el mejor licenciante NO es el regulador
| Actor | Qué aporta | Licencia (leída por bytes) | Lectura |
|---|---|---|---|
| **NMDP** (registro de donantes de médula, EE. UU.) | Reducción ARD de HLA, GFE, grafo IPD-IMGT/HLA | **LGPL-3.0** 7.652 B `e3a994d82e64` / **GPL-3.0** 35.141 B `589ed823e9a8` | **El mejor licenciante del plano y el único con tracción: LGPL es enlazable** |
| **Swisstransplant** (fundación nacional suiza) | Dashboard de perfusión ex-vivo + paquete R que lee máquinas LifePort | **AGPL-3.0** 34.523 B / **GPL-3.0** 35.149 B | Una **fundación nacional** publicando software clínico real y revisado por pares |
| Hans de Ferrante (investigador, Eurotransplant) | Simuladores ETKAS/ESP y ELAS | **NINGUNA** (riñón) / **GPL-3.0** (hígado) | **El mejor artefacto del plano, y el único sin derechos** |
| J. Dickerson / J. Trimble (academia) | Solvers de intercambio cruzado | **GPL-2.0** 18.376 B `07cb855f792a` / 18.049 B `f148a40cd03c` | Referencia algorítmica; **declara NO ser el código de producción de UNOS** |
| Jonathan Jalbert (Transplant Québec) | Score de asignación real en Julia | **MIT** 1.133 B `fac42fd27809` | **La única base permisiva de simulación de asignación medida** |
| **HRSA / OPTN** (regulador, EE. UU.) | Matching nacional, KPSAM, datos | **No abierto; KPSAM se SOLICITA** | Publica el marco **y** raciona el instrumento (igual que NEMSIS en c18) |
| **NOTTO** (India), **KONOS** (Corea), **ONT** (España), **SNT** (Brasil), **Eurotransplant** | Lista única, portal, reglas | **Cero código publicado ubicado** | Reglas públicas, software cerrado. Son **clientes**, no proveedores de substrato |

### ⚠️ Marcado explícitamente como NO CITABLE en este pase
- **Séptimo pase consecutivo sin texto regulatorio primario.** `optn.transplant.hrsa.gov`,
  `www.hrsa.gov`, `ont.es`, `www.eurotransplant.org`, `notto.mohfw.gov.in`, `konos.go.kr`,
  `www.gov.br`, `srtr.org` y `nmdp.org` dan **HTTP 000** (9 de 9). **Todo hecho regulatorio de este
  pase es fuente secundaria** y debe verificarse antes de entrar en una propuesta.
- **Todas las cifras de mercado y adopción de informes de consultoría** (inversión digital, % de
  adopción por región, cuota regional, CAGR de LATAM): **previsión de analista o vendedor**.
- **El estado de la adjudicación «verano de 2026» del OPTN**: fuentes con fechas inconsistentes,
  algunas posteriores a hoy. No se afirma cerrada.
- **El decreto fundacional del SNT brasileño: DISPUTADO** (2.268/1997 vs 9.175/2017). No se afirma.
- **La duración de la caída de KONOS** («20 días») y su fecha: no confirmadas.
- **Las cifras de España** (52,6 pmp 2024; 6.335 trasplantes 2025; 390 corazones; ~7 M€): vía
  publicación de la ONT recogida por terceros, **no** de `ont.es`.
- **`REGISTRAR` no es un hallazgo de adopción.** Tiene MIT real y **su README dice que nada ha
  corrido dentro de una OPO**. Candidato, no referencia.
- **NO SE AFIRMA NINGUNA CIFRA DE ESTRELLAS DE `OpenKPD`**: la API de búsqueda no lo devolvió en la
  consulta por nombre; su existencia y su licencia sí están medidas (`ls-remote` + bytes).

### Huecos de este plano — por función, con artefacto cuando existe
| Función | Estado | Evidencia |
|---|---|---|
| Matching de asignación nacional abierto | **VACÍO Y ESTRUCTURAL** | Es custodia legal monopolista; 0 repos en 4 regiones |
| Simulador de asignación **con licencia usable** | **1 de 3** | Sólo `KidneyAllocation.jl` (MIT); `ETKidney` **sin licencia**, `EXAM` AGPL |
| EDR de donante con despliegue probado en una OPO | **VACÍO** | `REGISTRAR` (MIT) **declara que nunca corrió en una OPO** |
| Agente/sistema de trasplante adoptable | **VACÍO (9 candidatos, 0 válidos)** | 9 repos, **0 ficheros de licencia** en árboles de 12-138 ficheros |
| Capa de juicio (aceptar/rechazar oferta) | **VACÍO, Y LA LITERATURA DICE QUE AÚN NO VALE** | Martinez et al. 2026: sin beneficio claro ni equitativo sobre la política vigente |
| Código publicado por un organismo asignador | **VACÍO EN LAS 4 REGIONES** | Todo lo abierto es de investigador o fundación |
| Pieza abierta del plano en **toda APAC** | **VACÍO** | 0 repos ubicados (JP/KR/CN/SG/AU/IN) — **límite de búsqueda en inglés, además de escasez** |
| Pieza abierta en AR / CO / CL / PE | **VACÍO** | Búsqueda por INCUCAI: nada del organismo, sólo proyectos estudiantiles |
| Índices de riesgo del RU mantenidos | **ABANDONADO** | `transplantr` sin push desde **2022-06-01** |

### 📋 Gap register — censos YA HECHOS para el próximo pase de healthcare (NO los repitáis)
**Anclaje correcto, y este pase CORRIGIÓ la regla heredada en su propio instrumento:** para
**acrónimos y palabras completas** hay que anclar **los dos extremos**
(`(^|[^a-zA-Z])X([^a-zA-Z]|$)`); para **raíces/stems** hay que anclar **SÓLO EL INICIO**
(`(^|[^a-zA-Z])X`), porque exigir no-letra al final **crea FALSOS CEROS en español**: `antimicrob`
da **0 con doble ancla y 7 real con ancla de inicio** («resistencia antimicrobian**a**»). El error de
subcadena tiene por tanto **dos signos**: falsos positivos (cubierto→virgen) y **falsos negativos
(virgen→cubierto)**. Medidlo en los dos sentidos.

**VÍRGENES CONFIRMADOS (0 real, listos para entrar):**
- **★ NOMINADO: banco de sangre / transfusión / hemovigilancia** — `transfusion` 0, `blood bank` 0,
  `hemovigilance` 0, `antibiotic` 0. Es el candidato más fuerte por tres razones: (a) tiene un
  **fichero que MÚLTIPLES partes deben leer** —el estándar de etiquetado **ISBT 128**—, que es
  exactamente la forma donde esta KB ha encontrado oferta abierta repetidamente; (b) tiene
  **obligación regulatoria con fecha** en EMEA (el **Reglamento SoHO (UE) 2024/1938** sustituye a las
  directivas de sangre y tejidos **con aplicación en 2027**: obligación vencedera, como el DSCSA de
  c16); (c) tiene sistemas nacionales reales que digitalizan ya (p. ej. **eRaktKosh** en India).
  **Aplicad antes el refinamiento N110 de la flota:** comprobad si el nivel de entrada ya está
  ocupado por una herramienta **gratis y bendecida por el incumbente** y si el **canal de envío** está
  abierto, antes de llamar «inmaduro» a un tier vacío.
- **maternal / neonatal** — `maternal` 0, `neonatal` 0, `newborn screening` 0.
- **paliativos / hospice / final de vida** — `palliative` 0, `hospice` 0, `long-term care` 0.
- **nutrición** (`nutrition` 0), **rehabilitación** (`rehabilitat` 0), **oftalmología**
  (`ophthalmolog` 0), **sepsis** (`sepsis` 0), **enfermedad rara** (`rare disease` 0),
  **control de infección** (`infection control` 0), **registro de tumores** (`tumor registry` 0).
- **odontología** — `dental` **8 ingenuos / 0 reales**, y es una colisión española preciosa:
  **`inciDENTAL`, `acciDENTAL`, `occiDENTAL`** (África occidental). Virgen.

**YA CUBIERTOS — NO SON PLANOS NUEVOS (medido con ancla de inicio):** `LIMS` 18, `oncolog` 8,
`antimicrob` 7, `immuniz` 3, `cold chain` 3, `nursing` 2, `laboratory information` 2,
`stewardship` 1, `vaccin` 1.

**Y de este plano queda pendiente, con acción concreta:** pedir el fichero de licencia a
`hansdeferrante/Eurotransplant_ETKidney_simulator`. Es el artefacto mejor validado del plano y **el
único bloqueo es administrativo**.

## Pase 2026-12-04 (c20) — el plano de la sangre: el primer plano de la flota en tres pases que SÍ tiene cifra propia, con 2,66x de dispersión

### Tamaño de mercado — y aquí sí hay dimensionamiento específico, al contrario que en enterprise 36 y financial 20

Los dos pases anteriores de la flota tuvieron que **declarar la ausencia de cifra**. Este plano la
tiene, y el dato es la dispersión:

| Firma | Alcance declarado | 2026 | Proyección |
|---|---|---|---|
| Research and Markets | *Blood bank management software* | **890,68 M USD** | 1.500 M USD en 2032, ~9 % CAGR |
| Mordor Intelligence | *Blood management software* (**alcance más amplio**) | **~1.340 M USD** | 2.050 M USD en 2031; donación es el mayor segmento, **36,12 % de los ingresos de 2025** |
| Market Reports World | *Blood bank management software* | **~504 M USD** | ~970 M USD en 2035 |
| Business Research Insights | *Blood bank management software* | **~510 M USD** | ~970 M USD en 2035 |
| Verified Market Research | *Blood bank management software* | 1.200 M USD **(2025)** | 2.400 M USD en 2033 ⚠️ su tasa de crecimiento es internamente inconsistente |

⇒ **Rango del mismo año 2026: 504 M – 1.340 M USD, diferencial 2,66x**, y la causa es el alcance
(*blood bank* frente a *blood management*), no el método. **Sexta confirmación de la regla de
retail 8/10/23: RANGO CON EL ALCANCE NOMBRADO, nunca un punto.**
⚠️ **Trend X Insights (9,42 MM USD en 2034) es un OUTLIER de alcance distinto: NO CITAR.**
⚠️ No se localizó cuota de mercado por proveedor: las búsquedas **no devolvieron nada** sobre
Haemonetics ni Mediware, así que **no hay afirmación competitiva sostenible en este pase.**

**Si el cliente pide dimensión, se mide SU universo**, no el informe: centros de sangre en ámbito ×
unidades etiquetadas/año × regímenes de código aplicables (ISBT 128 frescos / GS1 derivados) ×
ejercicios con obligación abierta.

### El contexto global, con cifra oficial de la OMS

*Global status report on blood safety and availability 2025*, publicado el **12 de junio de 2026**,
datos de **2023**, **168 países**, **97 % de la población mundial**: recolecciones **+casi 19 % entre
2013 y 2023** (sobre datos de 132 países); **85 %** de donaciones voluntarias; renta alta = **15 % de
la población y 36 % de las donaciones**, hasta **7x** más donaciones; componentes preparados del
**98 %** de las donaciones en renta alta frente al **52 %** en renta baja; **cerca de un tercio de los
países sin legislación específica** de calidad de productos sanguíneos y **menos de dos tercios**
inspeccionando con regularidad. Marco de acción de la OMS sobre productos sanguíneos **2026-2030**
publicado el 3 de junio de 2026.
⚠️ Una fuente secundaria da «83,5 millones de donaciones en 2023» que **parece una errata por 2013**:
no usarla.

### Players del plano — y por cuarta vez el mejor licenciante NO es el regulador, pero aquí es PEOR

| Actor | Papel en el plano | Postura de código |
|---|---|---|
| **ICCBBA** | Fija y mantiene ISBT 128, el identificador que todas las partes deben leer | **Vende la especificación**: copyright + **secreto comercial**, cuota de registro y **cuota anual también a los fabricantes de software**, tablas tras contraseña. **No publica código** (`iccbba/isbt128` → 404) |
| **FDA (CBER)** | Clasifica el software mismo como dispositivo: BECS Clase II, código **MMH** | Publica la **lista de despejados**, no implementación |
| **Comisión Europea** | Corre la **EU SoHO Platform** (Reglamento de Ejecución 2025/1467) | Construye y **no publica implementación de referencia** |
| **National Blood Authority (Australia)** | Fija la especificación nacional de código de barras y corre **BloodNet** | **Publica la especificación de interfaz LIS** ⇒ el canal más abierto de las cuatro regiones |
| **NIC (India)** | **BBMIS gratuito** + eRaktKosh | No abierto, pero **gratis y bendecido**: ocupa el nivel de entrada |
| **Dept. of Veterans Affairs (EE. UU.)** | **VBECS**, el único BECS maduro con fuente obtenible | **FOIA** — y recibirlo convierte al receptor en **fabricante registrado**; modificarlo lo vuelve **adulterado** |

**La asimetría, por tercera industria consecutiva y en su forma más extrema:** en enterprise 36 la
autoridad **fiscal** (HMRC) publicaba **diez repos Apache-2.0** que te permitían competir. Aquí el
organismo que fija el estándar **lo vende**, el regulador **lista** en vez de publicar, y el único
código maduro **contamina a quien lo recibe**. **Las autoridades fiscales publican implementación de
referencia; las de sangre venden la especificación.**

### ⚠️ Nota de instrumento — y CORRIGE una creencia que la flota arrastra desde cuatro pases

El listón de calidad exige **verificar cada URL con `curl -sI`**. En esta sesión **eso no es posible
para hosts que no sean GitHub**, y conviene decirlo con precisión porque la flota lo tenía mal
atribuido:

- `curl` a `www.who.int` devuelve **`connect_rejected, HTTP 403`** del proxy de egreso (exit 56),
  **no un 404 del servidor**.
- `WebFetch` a `eur-lex.europa.eu` **y** a `www.blood.gov.au` devuelve **`ENOTFOUND`**.

⇒ **Los pases enterprise 35, enterprise 36, retail 23 y financial 20 registraron «eur-lex.europa.eu NO
RESUELVE DESDE ESTA RED», lo que sugiere un fallo propio de ese host. MEDIDO AQUÍ: NO ES ESPECÍFICO DE
EUR-LEX — es la lista de permitidos de egreso completa, que sólo admite la capa de búsqueda y GitHub.**
El remedio no es otra consulta: es **habilitar los hosts en la configuración de red de la sesión**, que
es una acción del usuario. **Decimotercer pase consecutivo de la flota sin texto regulatorio primario,
y ahora con la causa diagnosticada en vez de atribuida.**

**Lo que sí se verificó, y cómo:** las **21 URLs de github.com** de este pase se resolvieron con
`git ls-remote` (el proxy de git sí sirve GitHub aunque la API de 403 — rescate de financial 20, que
funciona por segunda vez), y las licencias se midieron **por bytes en clones locales**, no por
etiqueta. Las fuentes no-GitHub se citan **como procedentes de la capa de búsqueda y marcadas como no
resueltas independientemente**, nunca presentadas como enlaces verificados.

### ★ Defecto del PROPIO REGISTRO DE HUECOS: se autoenvenena, y hay que corregirlo

Al recensar los planes vírgenes que dejó c19 aparecieron cuentas de **1 y 2 donde c19 había escrito
0**: `maternal` 2, `neonatal` 2, `sepsis` 2, `hospice` 2, `palliative` 1, `nutrition` 1,
`ophthalmolog` 1, `rare disease` 1, `tumor registry` 1. **Se muestrearon los aciertos y TODOS son la
propia fila del registro de huecos** (`intel/market.md:3211-3214`).

⇒ **ESCRIBIR «`maternal` 0» CREA UN ACIERTO PARA `maternal`. EL REGISTRO QUE EXISTE PARA EVITAR
TRABAJO REPETIDO PUEDE HACER QUE SE SALTE UN PLANO VIRGEN**, si el pase siguiente trata «>0» como
«cubierto». **Es el argumento más fuerte hasta ahora a favor de la regla de la flota de MUESTREAR LOS
ACIERTOS Y NO CONTARLOS**, y añade una obligación concreta: **excluid la sección del registro de huecos
del censo**, p. ej. censando sólo hasta la línea del encabezado `### 📋 Gap register`.

### 📋 Gap register — censos YA HECHOS para el próximo pase de healthcare (NO los repitáis)

**LEED PRIMERO el defecto de autoenvenenamiento de arriba: las cuentas de 1-2 en esta lista son ESTAS
MISMAS FILAS. Siguen VÍRGENES.**

**VÍRGENES CONFIRMADOS (0 real descontando las filas del registro):**
- **★ NOMINADO: maternal / neonatal / cribado neonatal** — `maternal`, `neonatal`,
  `newborn screening`. Es el candidato más fuerte por la forma que esta KB explota: **un panel de
  cribado obligatorio por ley, con lista cerrada de condiciones, plazo de horas y un artefacto que
  varias partes deben leer** (la tarjeta de sangre seca). **Y permite probar la ley de c20 en su caso
  limpio: el panel de cribado es de LECTURA LIBRE (lo publican los ministerios), así que si la ley de
  este pase es correcta, DEBE haber oferta abierta donde en sangre no la había.** Ese es el
  experimento, y es el motivo de la nominación.
- **paliativos / hospice / final de vida** — `palliative`, `hospice`, `long-term care`.
- **sepsis**, **enfermedad rara** (`rare disease`), **control de infección** (`infection control`),
  **registro de tumores** (`tumor registry`), **nutrición**, **rehabilitación** (`rehabilitat`),
  **oftalmología** (`ophthalmolog`).
- **odontología** — `dental` sigue siendo **1 real** y la colisión española de c19 se reproduce
  exactamente: **`occidental` 6, `incidental` 2, `accidental` 1**. Virgen.

**YA CUBIERTOS — NO SON PLANOS NUEVOS:** **sangre / transfusión / hemovigilancia (ESTE PASE:
`transfusi` 7, `ISBT`, `SoHO`, `hemovigil`)**, órgano y trasplante (c19), prehospitalario (c18),
registro civil y certificación de muerte (c17), cadena de suministro (c16), plantilla (c15), salud
conductual (c14), población (c13), diagnóstico (c12), medicamento (c11), dispositivo (c10),
`antimicrob` 10, `LIMS` 18, `oncolog` 8, `immuniz` 3, `cold chain` 3.

**Acciones concretas que quedan abiertas de este pase:**
1. **Pedir el fichero de licencia a `hansdeferrante/Eurotransplant_ETKidney_simulator`** — sigue
   pendiente de c19, es el artefacto mejor validado de ese plano y **el único bloqueo es
   administrativo**.
2. **Localizar Hemovida / DATASUS** (Brasil): buscado y no encontrado en este pase.
3. **Leer el texto primario** del Reglamento (UE) 2024/1938, del de Ejecución 2025/1467 y de la
   Portaria brasileña de 30-sep-2026 **en cuanto la red de la sesión lo permita**.
4. **Vigilar el falsador de c20:** un codificador/analizador ISBT 128 permisivo, mantenido, >25★ y de
   quien no sea licenciatario de ICCBBA. Si aparece, la ley de este pase cae.

## Pase 2026-12-04 (c21) — el plano del cribado neonatal: cifra propia con 3,77x de dispersión, y la especificación libre que no generó oferta

### Tamaño de mercado — hay cifra específica del plano, y la dispersión es MAYOR que la de c20

A diferencia de enterprise 36 y financial 20 (donde hubo que **declarar la ausencia de cifra**), este
plano **sí tiene dimensionamiento propio**. Pero las firmas no coinciden, y el rango es lo único
honesto:

| Firma | 2026 | Proyección | CAGR |
|---|---|---|---|
| Towards Healthcare | **~3,9 MM USD** | 6,87 MM USD (2035) | 6,5% |
| Coherent Market Insights | 2.217,1 M USD | 4.603,1 M USD (2033) | 11,0% |
| Mordor Intelligence | 1,52 MM USD | 2,32 MM USD (2031) | 8,78% |
| Research and Markets | 1,07 MM USD | 1,99 MM USD (2032) | 10,66% |
| Fortune Business Insights | 1,07 MM USD | 2,01 MM USD (2034) | 8,25% |
| Grand View Research | 1.035,3 M USD | 1.797,4 M USD (2033) | — |
| (sólo instrumentación) | 892,68 M USD | — | — |

**DISPERSIÓN MEDIDA: 3,9 / 1,0353 = 3,77x — frente al 2,66x de c20 y al ~1,75x de enterprise 36.**
El grueso se agrupa en **1,0-1,5 MM USD para 2026**; **Towards Healthcare y Coherent son los
atípicos, probablemente por incluir cribado prenatal en el alcance.**

⇒ **REGLA DE LA FLOTA, CONFIRMADA UNA VEZ MÁS Y CON EL CASO MÁS DISPERSO HASTA AHORA: RANGO CON EL
ALCANCE NOMBRADO, NUNCA UN PUNTO.** Y una advertencia concreta: material antiguo de MarketsandMarkets
proyectaba *~1,3 MM USD para 2026* desde un informe **de 2021** — **está fuera de fecha y no debe
citarse como actual.**

**Lo que ninguna de las siete cifras aísla: el gasto en SOFTWARE del plano.** Todas miden ensayos,
reactivos e instrumentación. ⇒ **no presentar ninguna como «el mercado de software de cribado
neonatal».** Si el cliente pide dimensión, se mide **su** universo: nacimientos anuales x condiciones
del panel x coste de repetición por muestra inválida.

### El contexto global, con cifra de la OMS (23-jun-2026)

En su llamada a ampliar el cribado neonatal, la OMS da las magnitudes del problema: **~8 millones de
niños nacen cada año con una anomalía congénita**; las anomalías congénitas suponen **casi el 8% de
todas las muertes de menores de 5 años**; y **~90% de los nacidos con anomalías graves viven en países
de ingreso bajo y medio**, con acceso limitado a cribado, diagnóstico y tratamiento. Recomendación
operativa: **empezar por una condición prioritaria según carga de enfermedad y ampliar
progresivamente** — por eso el panel es **configuración**, no código (receta P65).

### Players del plano — y por quinta vez el mejor licenciante NO es un proveedor

| Actor | Qué publica | Licencia | Lectura |
|---|---|---|---|
| **CDC / Programa de Cribado de Utah** | [CDCgov/artemis](https://github.com/CDCgov/artemis): conciliador FHIR cribado ↔ registro civil | **Apache-2.0 (10.416 B, por bytes)** | **El mejor licenciante del plano, y es un regulador.** Titular del copyright: **Georgia Institute of Technology** |
| **Estudio de Cardiff (`nf260`)** | 3 repos de calidad de gota de sangre seca | GPL-3.0 canónico | El único código de calidad de spot vivo del mundo. **No empotrable** |
| **CRS4** | [crs4/hl7apy](https://github.com/crs4/hl7apy) | **MIT** | La pieza permisiva de mensajería del plano, 284★ |
| **University of Oslo / DHIS2** | [dhis2/dhis2-core](https://github.com/dhis2/dhis2-core) | **BSD-3-Clause (1.517 B)** | La plataforma más permisiva, y la que los ministerios ya tienen |
| **Genomics England** | Generation Study (protocolo, no software) | — | 100.000 genomas; **no publica el sistema** |
| **HRSA** | El panel RUSP (documento) | Lectura libre | **No publica código: `hrsa/rusp` → 404** |
| **ICCBBA** (contraste c20) | ISBT 128 | **De pago** | Comparador: allí la especificación se alquila; aquí es gratis **y da igual** |

**Quinta reproducción en la flota del patrón «el mejor licenciante no es un proveedor»** (c16
organismo de normalización, c17 contratista del Estado, c18 y c19 no publican software, c20 peor aún,
**c21 un regulador con Apache-2.0**).

### ⚠️ Nota de instrumento — CONFIRMA el diagnóstico de c20 y CORRIGE un hábito de la flota

**(a) La red: `physionet.org` devuelve `ENOTFOUND`, igual que `eur-lex.europa.eu` y `who.int` en c20.**
⇒ **Confirmación independiente de que la causa NO es específica de un host: es la lista de permitidos
de egreso, que sólo admite la capa de búsqueda y GitHub.** **Decimocuarto pase consecutivo de la flota
sin texto regulatorio primario.** El remedio es habilitar los hosts en la configuración de red de la
sesión — acción del usuario, no otra consulta.

**(b) ★ `raw.githubusercontent.com` SÍ FUNCIONA, y sustituye al clonado para medir licencias.** c20
midió «por bytes en clones locales»; medido aquí, `raw.githubusercontent.com/<slug>/HEAD/<fichero>`
responde 200. **Mismo rigor, coste muy inferior.** Las 21 URLs de github de este pase se re-resolvieron
con `git ls-remote` y **las licencias se midieron por bytes con `raw`.**

**(c) ★ FALLO DE MI PROPIO INSTRUMENTO, dicho porque cambia el método de la flota.** Marqué como
hallazgo un «Apache-2.0 de 11.357 B con md5 distinto del canónico `c71d239df917` registrado 13 veces
por enterprise 36». **Era FALSO.** `cmp` demuestra que el LICENSE de
`anantgupta129/CTU-CHB-...` y el de `hmrc/pillar2` son **BYTE-IDÉNTICOS** (11.357 B, md5
`86d3f3a95c32`). ⇒ **enterprise 36 registró un prefijo de hash SIN NOMBRAR LA FUNCIÓN, y por eso no es
comparable con un md5.** **REGLA NUEVA: TODO HASH QUE SE ESCRIBA EN ESTA KB DEBE LLEVAR EL NOMBRE DEL
ALGORITMO.** No hubo gemelo: es la canónica rederivada, decimocuarta aparición.

**(d) El defecto de autoenvenenamiento del registro de huecos, REPRODUCIDO.** Censé excluyendo la
sección `### 📋 Gap register` de c20 y **aun así `maternal`, `neonatal`, `newborn screening` y
`stillbirth` daban >0: todos los aciertos eran filas de censo de c19 y de la nota de c20.**
⇒ **La exclusión tiene que cubrir TODAS las secciones de registro, no sólo la última.** Muestreados
uno a uno, el plano estaba **virgen**, como c20 predijo.

### ⚠️ Marcado explícitamente como NO CITABLE en este pase

- **Nº de condiciones del panel RUSP**: fuentes en conflicto (**51** vs **40 core + 26 secundarias**).
- **Licencia del dataset CTU-UHB**: **ODC-By v1.0** (registro de datos abiertos de AWS) vs **uso no
  comercial** (página de los autores). **La lectura restrictiva manda hasta verificar en PhysioNet** —
  y condiciona los 275 repos de CTG (receta P64).
- **Estado de los nodos de la Genomic Data Infrastructure** (15 vivos vs «en camino»): fuentes de blog.
- **Severidad del marco indio de IA sanitaria**: fuentes contradictorias.
- **Cifras de cobertura de Egipto y Sri Lanka** y **dominancia de China**: prensa secundaria sobre la
  OMS y un informe de proveedor. **Verificar en la fuente original.**
- **Cifras intermedias del Generation Study** (64.000/225): no hay artículo revisado por pares.
- `whitewolfkhan/Mago-AI` y `AnneFischer/cocoon-project`: **existen y están vivos, pero SIN LICENCIA**
  ⇒ citables como evidencia de techo de tracción, **no redistribuibles**.

### 📋 Gap register — censos YA HECHOS para el próximo pase de healthcare (NO los repitáis)

**LEED PRIMERO el defecto de autoenvenenamiento: las cuentas de esta lista se vuelven aciertos de sí
mismas. EXCLUID TODAS las secciones de registro del censo, no sólo la última. Y MUESTREAD, no
contéis.**

**VÍRGENES CONFIRMADOS (0 real descontando filas de registro):**
- **★ NOMINADO: paliativos / hospice / final de vida** — `palliative`, `hospice`, `long-term care`.
  Es el candidato más fuerte **y es el experimento que este pase deja abierto**: tiene comprador
  claro, obligación regulatoria en varias regiones **y, a diferencia del cribado, casi con seguridad
  NINGÚN dataset público**. ⇒ **Trend 39 predice oferta abierta ≈ 0 en su capa de programa. Si
  aparece oferta con tracción sin dataset público, la ley de c21 CAE.** Ese es el motivo de la
  nominación.
- **sepsis** (`sepsis`), **enfermedad rara** (`rare disease`), **control de infección**
  (`infection control`), **registro de tumores** (`tumor registry`), **nutrición**,
  **rehabilitación** (`rehabilitat`), **oftalmología** (`ophthalmolog`).
- **odontología** — `dental` sigue **1 real**; la colisión española se reproduce
  (`occidental`/`incidental`/`accidental`). Virgen.

**YA CUBIERTOS — NO SON PLANOS NUEVOS:** **cribado neonatal / materno-neonatal (ESTE PASE:
`newborn screening` 77 repos medidos, `dried blood spot`, RUSP, LOINC, HL7 v2, CTG 275,
ROP 73, parto prematuro 76)**, sangre/transfusión (c20), órgano y trasplante (c19), prehospitalario
(c18), registro civil y certificación de muerte (c17), cadena de suministro (c16), plantilla (c15),
salud conductual (c14), población (c13), diagnóstico (c12), medicamento (c11), dispositivo (c10).

**Acciones concretas que quedan abiertas:**
1. **Resolver la licencia del dataset CTU-UHB en PhysioNet** — bloquea el entregable de toda la capa
   CTG (275 repos). **Es la acción de mayor valor que deja este pase.**
2. **Pedir fichero de licencia a `whitewolfkhan/Mago-AI`** (5★, cabeza de tracción del plano) y a
   `AnneFischer/cocoon-project`. Bloqueo puramente administrativo.
3. Sigue pendiente de c19: **pedir licencia a `hansdeferrante/Eurotransplant_ETKidney_simulator`**.
4. **Verificar el nº de condiciones del RUSP en la página oficial de HRSA**, y los textos primarios de
   la Resolución 117 de 2026 (Colombia) y la norma brasileña **en cuanto la red lo permita**.
5. **Vigilar el falsador de c21:** un LIS o validador de mensaje de cribado neonatal permisivo,
   mantenido, >25★ y **sin dataset público detrás**. Si aparece, la ley de este pase cae.

## Pase 2026-12-05 (c22) — el plano del final de la vida: las tres precondiciones de financial 22 se cumplen TODAS y la oferta es cero, porque falta una cuarta

### Tamaño de mercado — y aquí la dispersión es la MENOR de los tres últimos pases, pero el desglose no existe

Las dos cifras localizadas para el software de hospice son **0,85 MM USD (2025)** y **1,2 MM USD
(2025)** para definiciones casi idénticas ⇒ **1,4x de dispersión**, frente a 2,66x en c20 y 3,77x en
c21. **Pero la mejora es engañosa: ningún informe desglosa por proveedor**, y el dato de larga
duración sólo aparece como proyección de EEUU a **4,11 MM USD para 2033**. Un informe de cuota
aparece citado como *Hospice Management Software Market* a 1,2 MM USD y otro como *hospice software
market* a 0,85 MM: **podrían ser el mismo mercado con nombre distinto. Usad la dirección, no el
punto**, y para el dimensionamiento real usad el denominador físico, que sí es público: **~2.569
residencias subvencionadas en Australia** y **12.409 agencias de home health en EEUU** (contadas en
los ficheros públicos de CMS por `home-health-market-intelligence`).

### Players del plano — y por SEXTA vez el mejor licenciante NO es el regulador, pero aquí es un caso NUEVO

Las cinco veces anteriores (c17, c18, c19, c20, c21) el mejor licenciante fue un contratista, un
organismo de normalización o una ONG. **Aquí el mejor licenciante y el peor son el MISMO PROGRAMA.**
PACIO publica su utillaje en `paciowg` bajo **Apache-2.0 en 6 de 6 repos, los seis a 11.357 B
exactos**, y sus guías de implementación en `HL7` **sin licencia en 3 de 3**, incluida
`fhir-pacio-adi` —la norma de Directivas Anticipadas— **pusheada el 2026-12-04**. Y el repo
`paciowg/PQRS`, que es la IG FHIR **del propio ingestor iQIES**, es el único de su organización sin
licencia y está **muerto desde 2020-12-03**.

⇒ **La frontera de licencia de este plano es ORGANIZATIVA, no jurisdiccional (c17), ni de tier (c19),
ni por fichero (c20).** Es el defecto de licencia **Nº 18** de esta KB, y el más barato de arreglar
de todos los registrados: **son tres ficheros `LICENSE` en una organización que ya licencia en
Apache-2.0 al lado.**

**Los demás actores, por capa:** el **oligopolio de EMR post-agudo** (cuatro plataformas concentran
la mayoría del mercado de EMR de hospice según una guía sectorial que **no las nombra**; Homecare
Homebase **se autoatribuye** un 42% de home health y hospice combinados — **no citable como
medición**); **CMS** como ingestor y, en la capa de pago, como **publicador de la lógica del pricer**,
que es lo que hace que esa capa sí tenga comunes; **AIHW** en Australia como publicador del dato; y
en APAC **los aseguradores públicos de larga duración**, que son el pagador que en Occidente falta.

### ⚠️ Nota de instrumento — una trampa NUEVA que infla, y un coste que ya estaba avisado

1. **★ Trampa de licencia de signo contrario a todas las anteriores.**
   `samrickman/evaluate-llm-gender-bias-ltc` sirve un `LICENSE` de **47.701 B — 46 veces la constante
   MIT— que ES MIT**: grant canónico íntegro, seguido de **85 encabezados de licencia** de sus
   dependencias tras la frase *«This project also makes use of the following libraries»*. **El efecto
   legal está intacto y GitHub lo reporta NOASSERTION.** ⇒ **Quinta causa medida de un MIT no
   canónico** (tras cosecha, replegado, truncamiento y **BOM** —`dungnotnull/elderly-tech-...`,
   1.120 B, medido también en este pase—) **y la primera que INFLA.** Cuatro de las cinco son
   benignas; sólo el truncamiento de financial 22 cambia el derecho.
2. **Apache-2.0 canónico a 11.357 B: 9 de 9 en este pase**, más 11.358 B en `perfuse`. **La constante
   del byte cruza industrias; el hash de 12 hex no.** Y **segunda instancia de apéndice eliminado
   (`thoughtworks/lcm-sayu`, 10.759 B) que NO converge con la de financial 22 (10.173 B)**: las
   variantes truncadas no tienen constante.
3. **`gh api repos/{owner}/{repo}` sigue bloqueado para repos fuera del alcance de la sesión y lo
   volví a pagar** con una llamada perdida de 40 repos, pese al aviso de financial 22. **Sustituto que
   funciona y que esta KB debe usar siempre: `search/repositories` con `repo:owner/name` concatenados
   (~20 por consulta), que devuelve estrellas y `pushed_at` de una vez.**
4. **El censo por API contradijo a la web otra vez.** Una búsqueda web de «open source hospice quality
   reporting» devuelve directorios de proveedores comerciales; **la API devuelve cero**. Y al revés:
   la web no menciona la población china de 智慧养老 y **la API la pone en 205★**. **Censad por API.**

### ⚠️ Marcado explícitamente como NO CITABLE en este pase

- El **42%** de Homecare Homebase (autodeclarado, y de home health + hospice combinados).
- Los **nombres** de las cuatro plataformas del oligopolio (la fuente no los da).
- **Cuota de hospice de PointClickCare / WellSky / MatrixCare**: buscada y **no encontrada**.
- La **cuarta errata de HOPE** (afirmada por un tercero, **no confirmada en CMS**).
- La fecha de entrada en vigor de la **Aged Care Act 2024** (**1-jul-2025 vs 1-nov-2025**, en
  conflicto entre fuentes).
- El alcance **sólo oncológico** de la Ley 21.375 de Chile (fuente anterior a la propia ley).
- Que **`OpenHCOS/corpus-ltc`** sea un corpus de larga duración (**medido como falso**).
- Que **interRAI** sea el instrumento oficial de Canadá o Nueva Zelanda (**fuentes secundarias, no
  verificado**).
- **Toda cifra regulatoria de este pase es resultado de búsqueda con fuente nombrada, NO lectura de
  byte**: el defecto de red persiste y legal 25 lo zanjó. No se reintentó.

### 📋 Gap register — censos YA HECHOS para el próximo pase de healthcare (NO los repitáis)

**LEED PRIMERO el defecto de autoenvenenamiento: las cuentas de esta lista se vuelven aciertos de sí
mismas. EXCLUID TODAS las secciones de registro del censo, no sólo la última. Y MUESTREAD, no
contéis.** En este pase funcionó: `palliative` daba 4 y `hospice` 4, **y los ocho eran filas de
registro**.

**VÍRGENES CONFIRMADOS (0 real descontando filas de registro):**
- **★ NOMINADO: sepsis** — `sepsis`. **Es el candidato más fuerte y es el experimento que este pase
  deja abierto, porque invierte las dos variables a la vez.** El obligado **sí es productor de
  software** (hospitales grandes con ingeniería propia, al contrario que los ~5.800 hospices), el
  artefacto es **clínico y de minutos** (la hora cero del antibiótico), existe **medida obligatoria
  de CMS (SEP-1)** y existen **datasets públicos con sepsis anotada (MIMIC, eICU)**. ⇒ **El Trend 42
  predice oferta abierta ALTA y en la capa de DETECCIÓN; el Trend 43 predice que la de presentación
  siga vacía incluso aquí. Si la capa de presentación de SEP-1 tiene oferta permisiva, la cuarta
  precondición del Trend 42 CAE.** Ese es el motivo de la nominación.
- **enfermedad rara** (`rare disease`), **control de infección** (`infection control`), **registro de
  tumores** (`tumor registry`), **nutrición**, **rehabilitación** (`rehabilitat`), **oftalmología**
  (`ophthalmolog`).
- **odontología** — `dental` sigue **1 real**; la colisión española se reproduce por tercer pase
  (`occidental`/`incidental`/`accidental`). Virgen.

**YA CUBIERTOS — NO SON PLANOS NUEVOS:** **final de vida, hospice, paliativos y larga duración (ESTE
PASE: `palliative` 512 brutos, `hospice` 753, `"long-term care"` 362, `"nursing home"` 1.561,
`"advance care planning"` 96, `POLST` 214 **homónimo total**, `interRAI`, `"post-acute care"`,
`iQIES` 28, HOPE, MDS, OASIS, `"aged care"`, y por idioma `安宁疗护` 10 / `临终关怀` 11 / `緩和ケア` 4
/ `호스피스` 2 / `"cuidados paliativos"` 56 / `palliativ` 353 / `"soins palliatifs"` 4 /
`palliatieve` 3 / `"cure palliative"` 1)**, cribado neonatal (c21), sangre/transfusión (c20), órgano
y trasplante (c19), prehospitalario (c18), registro civil (c17), cadena de suministro (c16),
plantilla (c15), salud conductual (c14), población (c13), diagnóstico (c12), medicamento (c11),
dispositivo (c10).

**Acciones concretas que quedan abiertas, la primera es la de mayor valor:**
1. **★ PEDIR LICENCIA A `connexiadev/Vodamep`** (Vorarlberg, Austria). **Es el único repo del mundo
   que implementa una presentación regulatoria real de este plano**, está vivo (2026-02-11) y el
   bloqueo es puramente administrativo. **Mayor retorno por correo enviado de todo el pase.**
2. **Pedir los tres ficheros `LICENSE` a HL7** para `fhir-pacio-adi`, `fhir-pacio-cognitive-status` y
   `fhir-pacio-functional-status`, y el de `paciowg/PQRS`. **La organización hermana ya licencia en
   Apache-2.0: es un trámite, y desbloquea la norma central del plano.**
3. **Pedir licencia a `IKNL/PZP-FHIR-R4`** (IG nacional de ACP de Países Bajos), a
   `jokkehasathl/icare4old_crosswalks` (crosswalk MDS↔interRAI de Horizonte Europa) y a
   `OHNLP/MedCGA` (valoración geriátrica integral).
4. **Verificar si APRA-style: ¿recoge iQIES la valoración contra una taxonomía publicada?** Las
   especificaciones XML de HOPE y el VUT **no se leyeron** (`cms.gov` no resuelve). **Si el esquema
   XML está publicado como fichero, el Trend 42 se puede probar aún más fino.**
5. **Leer el Atlas de Cuidados Paliativos de las Américas 2025** — apareció en las búsquedas y no se
   abrió. **Es la lectura de mayor valor para LATAM.**
6. Sigue pendiente de c19: **pedir licencia a `hansdeferrante/Eurotransplant_ETKidney_simulator`**;
   de c21: **resolver la licencia del dataset CTU-UHB en PhysioNet** y **pedir fichero de licencia a
   `whitewolfkhan/Mago-AI`** y `AnneFischer/cocoon-project`.
7. **Vigilar el falsador del Trend 42:** un validador o presentador permisivo de HOPE/OASIS/MDS,
   mantenido, **>25★ y publicado por alguien que NO sea proveedor de EMR**. Si aparece, la cuarta
   precondición cae y hay que preferir la versión de tres términos de financial 22.

## Pase 2026-12-05 (c23) — el plano de la sepsis: la obligación más fuerte del plano NO produce artefacto, y por eso la capacidad de ingeniería se redirige al modelo

### Tamaño de mercado — y aquí la dispersión es entre DOS CASAS QUE DICEN MEDIR LO MISMO

| Fuente | Mercado nominal | Cifra 2026 | CAGR declarado |
|---|---|---|---|
| Persistence Market Research | «AI in sepsis warning systems» | **803,4 M$** | 15,8% a 2033 |
| Grand View Research | **«AI in sepsis warning systems»** (el MISMO nombre) | **251,9 M$** | 24,6% a 2033 |
| nextmsc | «AI sepsis detection» | 749,3 M$ (desde 575,3 M$ en 2025) | 30,2% a 2035 |
| Market Intelo | «Sepsis prediction AI» | 0,95 B$ ⚠️ **incoherente con su propio CAGR del 18,5%** | — |
| varias | Diagnóstico de sepsis (todo, incluido laboratorio) | 1,16-2,09 B$ | — |

⇒ **La dispersión relevante no es entre definiciones: es de 803,4 frente a 251,9 M$ para un mercado
con EL MISMO NOMBRE, es decir 3,19x entre dos casas.** ⇒ **USAD LA DIRECCIÓN, NUNCA EL PUNTO, y si hay
que dar un número, dad el rango y la casa.** Sobre el reparto por componente las dos que lo abren
coinciden en el signo: **software es la mayor porción** (≈58% en 2026 según Persistence; 45,2% en 2025
según Market Intelo). ⚠️ **Ninguna de estas casas es fuente primaria y ninguna se pudo leer entera.**

### Players del plano — y por SÉPTIMA vez el mejor licenciante NO es el regulador

**El regulador (CMS) publica una medida de abstracción humana y CERO artefacto.** Quien publica
implementación de referencia permisiva es, por orden de valor:

1. **Una sociedad científica, vía universidad:** los criterios **Phoenix/Phoenix-8** (consenso
   internacional de sepsis pediátrica, JAMA 2024) tienen implementación de referencia en **R, Python y
   SQL** en [`CU-DBMI-Peds/phoenix`](https://github.com/CU-DBMI-Peds/phoenix) (CU Anschutz),
   **MIT, en CRAN, viva (2026-11-20)**. **Es el mejor activo del plano.**
2. **Un hospital de distrito tailandés:** [`nopneo/sepsis-bundle-hosxp`](https://github.com/nopneo/sepsis-bundle-hosxp),
   **MIT**, el único sistema del mundo que mide el *bundle* sobre historia real.
3. **Un colegio profesional:** el **NEWS2** del *Royal College of Physicians*, implementado en
   [`Eddiegah/harbinger`](https://github.com/Eddiegah/harbinger) (**MIT**).
4. **Una ONG, pero sin código:** el **ILAS** brasileño, con **178.633 pacientes** y cero repos.
5. **Un laboratorio de IA, pero sin licencia:** [`FreedomIntelligence/SepsisAgent`](https://github.com/FreedomIntelligence/SepsisAgent)
   (**36★, el más estrellado del plano, SIN LICENCIA**).

### ⚠️ Nota de instrumento — una trampa nueva de censo, y dos de consulta

1. **El defecto de autoenvenenamiento se disparó exactamente como c22 avisó, y con esta magnitud:
   `sepsis` daba 9 ocurrencias en la KB y LAS NUEVE eran filas de registro de huecos.** El censo
   limpio es **0**. ⇒ **El filtro que hay que aplicar no es «excluid la última sección de registro»
   sino «excluid TODAS», y hay que MUESTREAR.** Mi censo enmascara por título de sección
   (`gap register` / `registro de hueco` / `censo` / `vírgenes`) y es reutilizable.
2. 🔴 **`SEP-1` COMO CONSULTA ES INSERVIBLE: devuelve 17.804 y es homónimo total** (casa `sep`,
   separadores, números de versión). **Hay que consultar `CMS SEP-1 measure` (1) o `SEP-1 bundle CMS`
   (1).** Lo mismo con **`NEWS2` → 1.925, homónimo de «news»**.
3. 🔴 **La consulta LATAM con `registro` devuelve ÍNTEGRAMENTE el plano del registro civil de c17.**
   Una KB con 23 planos **se interfiere a sí misma en las consultas**: hay que elegir términos que no
   colisionen con planos ya cubiertos. **Es un modo de fallo nuevo y va a reaparecer.**
4. **La colisión CJK es la peor medida hasta ahora:** el primer resultado de `脓毒症` es una lista de
   libros con **26.938★** y el de `敗血症` un manifiesto político con 45★. **Nunca se cita un
   `total_count` CJK sin mirar la cabeza.**

### ⚠️ Marcado explícitamente como NO CITABLE en este pase

- **Todo texto regulatorio primario.** `cms.gov`, `developer.digitalhealth.gov.au`, NICE, AWMF,
  ILAS, CFM y Ministério da Saúde **no resuelven desde esta red** — 20º pase consecutivo de la flota.
  **v5.18, el umbral del 75%, los 8 casos/trimestre, la entrada de SEP-1 en HVBP FY 2026, la medida de
  readmisión del 1-jul-2026, el eCQM borrador de 2022, CFM 2.454/2026, CDSCO 21-jul-2026 y el estándar
  australiano de 2022 son TODOS resultados de búsqueda con fuente nombrada, NO lecturas primarias.**
- **Las cuatro cifras de mercado** (ninguna fuente primaria, ninguna leída entera).
- **Las cifras del ILAS** (178.633 / 13.687): fuente secundaria nombrada, no verificada en origen.
- **La fecha de vigencia de CFM 2.454/2026**: conflicto 10-ago vs 26-ago-2026 **sin resolver**.
- **Las fechas del AI Act para sanidad**: conflicto 2-ago-2026 vs 2-dic-2027 / 2-ago-2028 (Digital
  Omnibus) **sin resolver. NO FECHAR EN MATERIAL DE CLIENTE.**
- **El 0 de Alemania**: medido con **sólo dos consultas en alemán**. Es un 0 DÉBIL.
- **Que `FreedomIntelligence/SepsisAgent` funcione** como describe, y **la licencia de sus pesos en
  Hugging Face: NO LEÍDA.**
- **Que `ILAS Online®` esté cerrado a investigadores: SUPUESTO, NO COMPROBADO.**

### 📋 Gap register — censos YA HECHOS para el próximo pase de healthcare (NO los repitáis)

**LEED PRIMERO el defecto de autoenvenenamiento y EXCLUID TODAS las secciones de registro, no sólo la
última. MUESTREAD, no contéis. En este pase `sepsis` daba 9 y los nueve eran filas de registro.**

**VÍRGENES CONFIRMADOS (0 real descontando filas de registro, censados por mí este pase):**
- **★ NOMINADO: control de infección / infección asociada a la asistencia** — `infection control` **0**
  real. **Es el candidato más fuerte y es el experimento que este pase deja abierto, porque invierte
  la variable que el Trend 46 aisló.** En EE. UU. las IAAS se reportan vía **NHSN del CDC**, que
  —al contrario que SEP-1— **sí tiene formato de envío y validación**, y además hay penalización de
  pago (HAC Reduction Program). ⇒ **Trend 46 predice que AQUÍ SÍ debe aparecer oferta permisiva de
  presentación, porque (a) se cumple con (b), (c) y (d). Si NHSN tiene artefacto y la oferta sigue
  siendo cero, el Trend 46 cae y hay que volver a la cuarta precondición de c22.** Ese es el motivo de
  la nominación: **es el control que SEP-1 no pudo ser.**
- **registro de tumores** (`tumor registry`), **enfermedad rara** (`rare disease`), **nutrición**,
  **rehabilitación** (`rehabilitat`), **oftalmología** (`ophthalmolog`).
- **odontología** — `dental` sigue **0 real**; la colisión española se reproduce por cuarto pase
  (`occidental`/`incidental`/`accidental`). Virgen.

**YA CUBIERTOS — NO SON PLANOS NUEVOS:** **sepsis, SEP-1, SOFA/qSOFA, Sepsis-3, Phoenix/Phoenix-8,
qPS4, NEWS2, early warning, deterioro clínico, Sepsis Six, lactato, hemocultivo y la abstracción de
medida (ESTE PASE)**; final de vida y larga duración (c22), cribado neonatal (c21), sangre/transfusión
(c20), órgano y trasplante (c19), prehospitalario (c18), registro civil (c17), cadena de suministro
(c16), plantilla (c15), salud conductual (c14), población y resistencias (c13), diagnóstico (c12),
medicamento y *stewardship* (c11), dispositivo (c10).

**Acciones concretas que quedan abiertas, la primera es la de mayor valor:**
1. **★★★ ESCRIBIR AL AUTOR DE `nopneo/sepsis-bundle-hosxp`. YA ES MIT: no se pide licencia, se pide
   COLABORACIÓN.** Es el único diseño del mundo validado contra historia real para el problema que
   SEP-1 no sabe automatizar, y su autor ya publicó sus modos de fallo. **Mayor retorno por correo
   enviado de todo el pase.**
2. **★★ Abrir conversación de datos con el ILAS** (Brasil): **178.633 pacientes, cero código encima.**
3. **★ Leer la página del estándar australiano en `developer.digitalhealth.gov.au`** — **no resuelve
   desde esta red**. **Si publica perfiles FHIR o conjuntos de valores, Australia es el control limpio
   del Trend 46 y hay que re-escribir la lectura de APAC.**
4. **★ Pedir licencia a `jselandari/qps4`** (única herramienta en español del plano) y a
   `FreedomIntelligence/SepsisAgent` (36★). **Y antes que eso, LEER LA LICENCIA DE LOS PESOS
   `SepsisAgent-4B` EN HUGGING FACE: es gratis y puede que el modelo sea usable aunque el código no.**
5. **★ Resolver el estado 2026 del eCQM de sepsis de CMS.** **Es el falsador con fecha del Trend 46:
   si se finaliza, (a) pasa a cumplirse con (b), (c) y (d) ya dadas, y la predicción es que aparezca
   oferta de presentación. RE-MEDID `sepsis quality reporting` y `sepsis core measure abstraction`
   (hoy 0 y 0).**
6. **Ejecutar consultas en TAILANDÉS** (el activo central del plano es tailandés y no se consultó en
   su idioma) **y en alemán clínico real** (el 0 de Alemania se midió con dos consultas y es débil).
7. Sigue pendiente de c22: **pedir licencia a `connexiadev/Vodamep`**, los tres `LICENSE` a HL7
   (`fhir-pacio-adi`, `fhir-pacio-cognitive-status`, `fhir-pacio-functional-status`) y `paciowg/PQRS`,
   y **leer el Atlas de Cuidados Paliativos de las Américas 2025**; de c21: la licencia del dataset
   CTU-UHB en PhysioNet; de c19: `hansdeferrante/Eurotransplant_ETKidney_simulator`.
8. **Vigilar el falsador del Trend 48:** un extractor permisivo de tiempos de *bundle* desde nota
   clínica **en inglés**, mantenido, **>25★ y de alguien que NO sea proveedor de EMR**. Hoy
   `sepsis core measure abstraction` = 0.

## Pase 2026-12-06 (c24) — el plano de la infección asociada a la asistencia: la ley manda, el dinero pesa, y el código permisivo lo escriben Japón y China

**Plano cubierto:** **infección asociada a la asistencia (IAAS / HAI / IRAS / 院感), prevención y
control de infecciones (PCI/IPC), notificación NHSN, CLABSI, CAUTI, VAE, infección de sitio
quirúrgico, SARM, *C. difficile*, MDRO, higiene de manos, SIR, encuestas de prevalencia puntual y
los formatos de envío FHIR/CDA.** Era **la nominación ★ que c23 dejó abierta** en su registro de
huecos, y nadie la había cerrado: `fb2bb53` seguía siendo el HEAD de la KB al empezar este pase.

### Tamaño de mercado

⚠️ **NO SE MIDIÓ EN ESTE PASE Y NO SE INVENTA.** Se gastaron las llamadas en medición de oferta y
de obligación, que es donde los pases anteriores demostraron que está el retorno. **Sigue vigente
la regla de c23: en este sector dos casas dan 3,19x de diferencia para un mercado con el MISMO
NOMBRE. Se usa la dirección, nunca el punto.**

### Players del plano — y por OCTAVA vez el mejor licenciante NO es el regulador

| Quién | Papel real medido | Licencia de lo que publica |
|---|---|---|
| **CDC / NHSN** (EE. UU.) | define 4 IG, valida, penaliza vía HAC Reduction, y **convoca a PROVEEDORES** | publica especificación, **no publica implementación** |
| **ECDC** (UE) | HAI-Net, PPS 2022-2023, propuesta de guía PCI 2026-05-05, `hyFive` | **nada en GitHub: `HAI-Net ECDC` = 0** |
| **MHLW / NIID** (Japón) | JANIS desde 2000, **voluntario**, > 2.000 hospitales, taxonomía 感染症法 | el formato está publicado; **lo implementa un tercero en MIT** |
| **Comisión Nacional de Salud** (China) | **WS/T 312—2023**, **WS 670—2021**, 卫医发〔2001〕9号 | norma citable por cláusula; **la implementa un autor individual en MIT** |
| **ANVISA** (Brasil) | **NT 01–05/2026**, formulario electrónico nacional | **nada: `IRAS notificacao ANVISA` = 0** |
| **`nexorin9`** (individuo, China) | 5 herramientas del plano, **licenció 1: la que toca al regulador** | **MIT** (`ssi-surveillance-review`) |
| **`chasebuilds`** (individuo) | motor de SIR/tasas/SPC, sólo *stdlib*, 0★, **1 día** | **MIT** |
| **SoftBank / AGENTIC STAR** | plataforma comercial bajo el agente MHLW | **MIT en el código, propietaria en el RUNTIME** |

### ⚠️ Nota de instrumento — una proposición de ausencia que me falsifiqué a mí mismo

🔴 **LA LECCIÓN PROCEDIMENTAL MÁS IMPORTANTE DEL PASE, Y ES UN ERROR MÍO QUE CACÉ: declaré
`zkleong/mdr_dashboard_xls` SIN LICENCIA con 14 variantes probadas, y la API decía `MIT`. La API
tenía razón y yo no: su rama por defecto es `master`, mi sonda asumió `main`, y mis 14 variantes
eran CATORCE 404 FABRICADOS POR MÍ.** Lo detecté porque `git ls-remote --heads` devolvió **sólo**
`refs/heads/master`, cloné y el `LICENSE` estaba ahí: **1.072 B → 1.020 B / `fe2a9817987f`, MIT
canónica.** ⇒ 🔴 **UNA PRUEBA DE AUSENCIA SÓLO VALE SOBRE LA RAMA POR DEFECTO *VERIFICADA*. Y
cuando la API afirma una licencia y tus bytes dicen que no hay, SOSPECHA DE TU RAMA ANTES QUE DE LA
API.** Re-sondeé las 15 ausencias contra `default_branch` leído del *payload* de
`search/repositories`: **14 de 15 se sostienen, 1 era mía.** La regla heredada de financial 26
(«`NOASSERTION` no predice nada») **necesita su simétrica: un SPDX POSITIVO tampoco predice nada,
pero falla en la dirección contraria y te hace descartar un activo bueno.**

**Y la constante de Apache reprodujo EXACTAMENTE la de c23:** `CDCgov/nowcastNHSN` `LICENSE` y
`apache/.github` `LICENSE` son **byte a byte idénticos**, sha256 `c71d239df917`, 11.357 B. **Mismo
hash que anotó c23.** ⚠️ Pero `nowcastNHSN` lleva **TRES** declaraciones del mismo permiso:
`LICENSE` (11.357 B, texto plano), `LICENSE.md` (**10.480 B, con 16 comillas tipográficas** — la
variante Markdown) y `DESCRIPTION` (`License: Apache License (>= 2)`). ⇒ **El modo «comillas
curvas» de financial aplica también a APACHE, no sólo a MIT. Al comparar Apache por bytes, el
canónico es el `LICENSE` en TEXTO PLANO.**

### ⚠️ Marcado explícitamente como NO CITABLE en este pase

**CANAL: 21.º PASE CONSECUTIVO DE LA FLOTA SIN TEXTO REGULATORIO PRIMARIO. Gasté UNA llamada y no
reintenté**, como manda c23. Intenté `hl7.org/fhir/us/hai/STU1/` —el IG primario, no un PDF de
regulador— y devolvió **ENOTFOUND**: `hl7.org` no resuelve desde esta red y **habría que
habilitarlo en los ajustes de red de la sesión**. ⇒ **CONSECUENCIA, DICHA AQUÍ Y NO ENTERRADA:
TODA cifra regulatoria de este pase es RESULTADO DE BÚSQUEDA CON FUENTE NOMBRADA, NO LECTURA
PRIMARIA.** Afecta a: las versiones y fechas de los cuatro IG (FHIR HAI STU 2.1, CDA R2 R3 con
fecha de estado 2020-03-31 y SVAP 2022, NHSN dQM Ed. 1, HAI-LTCF), los estándares declarados
(QI-Core 6.0.0 / US Core 6.1.0 / FHIR 4.0.1 / DEQM), **la importación CDA R4-D4 en 14.2.0 de junio
de 2026 (que NO pude confirmar que se haya entregado)**, el HAC Reduction Program, la guía ECDC del
2026-05-05 y su contenido (**leído en un blog de tercero, no en el ECDC**), la PPS 2022-2023, el
`hyFive`, todo JANIS (año 2000, > 2.000 hospitales, divisiones, Feedback Report sólo a miembros),
ASIARS-Net, el NAOR 2025 del 2026-07-10, **las cinco notas técnicas de ANVISA y el contenido del
formulario electrónico**, y las tres cifras de literatura (27/59 = 46%, sensibilidad agrupada
> 90%, el *chatbot* de 13 hospitales del APIC 2026 y el paquete de *C. difficile* de Michigan).

**NO verificado, y se dice:** que `hai-rates` produzca números correctos (**leí su README completo,
no ejecuté nada**); que `nexorin9/ssi-surveillance-review` funcione (**leí su README completo, no
compilé ni leí un fichero de código**); que el agente MHLW funcione (**no tengo acceso a AGENTIC
STAR, que es precisamente el problema**); que exista una ronda PPS del ECDC posterior a 2022-2023
(**no localizada, que no es lo mismo que ausente**); que las NT de ANVISA sigan todas vigentes
(⚠️ **las fechas de los resultados eran inconsistentes con la fecha actual y conviene verificarlas
en gov.br/anvisa**); y la sensibilidad real de cualquiera de los modelos citados.

**Conflictos de fuente sin resolver, registrados COMO conflictos:** (a) **la fecha de aplicación
del AI Act a sanidad sigue en conflicto desde c23 — NO SE DATA EN MATERIAL DE CLIENTE**; (b) si la
importación CDA del NHSN entró en producción en junio de 2026 (anunciada, no confirmada); (c) si la
guía PCI del ECDC es propuesta o ya adoptada (la fuente primaria no resolvió).

### 📋 Gap register — censos YA HECHOS para el próximo pase de healthcare (NO los repitáis)

**LEED PRIMERO el defecto de autoenvenenamiento y EXCLUID TODAS las secciones de registro, no sólo
la última. MUESTREAD, no contéis. En este pase el censo interno dio `SSI` = 48 y los 48 eran
colisión de subcadena (`suman`, `Assistant`, `necessity`): el valor real era 0.**

**VÍRGENES CONFIRMADOS (0 real descontando filas de registro, censados por mí este pase):**
- **★★ NOMINADO: la capa de ENVÍO, no el plano — un emisor permisivo de NHSN HAI CDA o del *bundle*
  FHIR del dQM del NHSN, hecho por alguien que NO sea proveedor de vigilancia.** Hoy `NHSN CDA`
  = **0**. **Es el falsador con fecha de la QUINTA precondición de este pase** (ver Trend 52): si
  aparece, el canal acreditado de proveedores NO es lo que bloquea y hay que volver a buscar la
  causa. **Y si la importación CDA 14.2.0 entró en producción en junio de 2026, este cero tiene
  una fecha de caducidad corta.**
- **★ NOMINADO: registro de tumores** (`tumor registry`) — sigue virgen tras cuatro pases de
  nominación y es el único que combina obligación estatal, criterio codificado y cero oferta.
- **enfermedad rara** (`rare disease`), **nutrición**, **rehabilitación** (`rehabilitat`).
- **oftalmología** (`ophthalmolog`) — ⚠️ **SIGUE VIRGEN PERO YA NO ES NEUTRAL: la NT 05/2026 de
  ANVISA la convierte en IRAS notificable en Brasil.** Sube de prioridad.
- **odontología** — `dental` sigue **0** real; la colisión española se reproduce por quinto pase
  (`occidental`/`incidental`/`accidental`). Virgen.

**YA CUBIERTOS — NO SON PLANOS NUEVOS:** **IAAS/HAI/IRAS/院感, PCI/IPC, NHSN y sus cuatro IG,
CLABSI, CAUTI, VAE, infección de sitio quirúrgico, SARM, *C. difficile*, MDRO, higiene de manos,
SIR, días-dispositivo, encuestas de prevalencia puntual, HAI-Net, JANIS, WS/T 312—2023, WS 670—2021
y las NT 01–05/2026 de ANVISA (ESTE PASE)**; sepsis y SEP-1 (c23); final de vida y larga duración
(c22); cribado neonatal (c21); sangre y transfusión (c20); órgano y trasplante (c19);
prehospitalario (c18); registro civil (c17); cadena de suministro (c16); plantilla (c15); salud
conductual (c14); población y resistencias (c13); diagnóstico (c12); medicamento y *stewardship*
(c11); dispositivo (c10).

**Acciones concretas que quedan abiertas, la primera es la de mayor valor:**
1. **★★★ ESCRIBIR A `nexorin9`.** Ya es MIT en el repo que importa: **no se pide licencia, se pide
   colaboración Y SE PIDEN LOS OTROS CUATRO.** Un solo autor tiene el armazón de juicio trazable
   por cláusula, el SPC por servicio, la adherencia de higiene de manos por consumo y el
   visualizador de cadena de contacto. **Cuatro de los cinco no son redistribuibles hoy. Es el
   mayor retorno por correo enviado de este pase.**
2. **★★★ CONTRIBUIR A `chasebuilds/hai-rates` AHORA, no después.** Tiene **un día y cero
   estrellas**: es el único momento en que un estudio puede ser el segundo colaborador de la
   referencia de cálculo de un plano entero. **Y el hueco está declarado por el propio repo: no
   emite el artefacto de envío.**
3. **★★ Pedir licencia a `sechan9999/infection-prevention-ai`** — la mejor ARQUITECTURA del plano
   (SKILL.md + AGENT.md, 12 pasos de investigación de brote, 14 tipos de aviso de *stewardship*)
   y **sin licencia es inútil: ni se puede citar.**
4. **★★ Leer la licencia de los PESOS en Hugging Face antes que el código**, regla heredada de c23
   y **todavía sin ejecutar** para `SepsisAgent-4B`. Aplica igual aquí a cualquier modelo del plano.
5. **★ Habilitar `hl7.org` en los ajustes de red de la sesión.** Es el bloqueo de canal más
   barato de arreglar de toda la flota: **los cuatro IG de este plano son documentos técnicos
   públicos y legibles por máquina**, y 21 pases seguidos han escrito «fuente nombrada, no lectura
   primaria» por no tenerlo.
6. **★ Verificar en `gov.br/anvisa` la vigencia de las NT 01–05/2026** y si el formulario
   electrónico tiene esquema publicado. **Si lo tiene, LATAM pasa de hueco a plano con artefacto.**
7. **★ Resolver si la importación CDA 14.2.0 del NHSN entró en producción en junio de 2026.** Es la
   variable que decide si el cero de `NHSN CDA` es estructural o sólo temprano.
8. **Consultas NO corridas en este plano:** alemán clínico real (más allá de las dos que dieron 0),
   italiano, árabe e hindi. **El tailandés SÍ se corrió** —acción abierta de c23, ya cerrada— y dio
   **0**; el japonés dio 0 **y es un cero engañoso** porque el activo japonés está nombrado en
   inglés.
9. Sigue pendiente de c23: escribir al autor de `nopneo/sepsis-bundle-hosxp`, abrir conversación
   de datos con el **ILAS** (Brasil), el estándar australiano en `developer.digitalhealth.gov.au`,
   la licencia de `jselandari/qps4` y el estado 2026 del eCQM de sepsis de CMS; de c22: licencia a
   `connexiadev/Vodamep`, los `LICENSE` de HL7 (`fhir-pacio-*`) y `paciowg/PQRS`; de c21: el
   dataset CTU-UHB en PhysioNet; de c19: `hansdeferrante/Eurotransplant_ETKidney_simulator`.
10. **Sigue pendiente, SEXTO pase consecutivo: el informe 2026 de Linux Foundation / FINOS sobre IA
    y código abierto en servicios financieros** (localizado el 2026-08-31, nunca leído). **Es el
    documento más directamente sobre el objeto de esta flota y nadie lo ha abierto.**

## Pase 2026-12-06 (c25) — el plano del registro de tumores: las cuatro precondiciones se cumplen, el substrato es permisivo y oficial, y la capa agéntica sigue vacía — la quinta precondición de c24 queda CONFIRMADA

**El plano lo nominó c24 con ★ como «el único que combina obligación estatal, criterio codificado y
cero oferta», y llevaba CUATRO pases nominado sin abrir. Se abre aquí y resulta ser el mejor control
que esta KB podía correr sobre su propia ley, porque cumple las cuatro precondiciones clásicas MEJOR
que ningún plano anterior y aun así la oferta permisiva de la tarea que paga es CERO.**

### El hallazgo central: la causa del hueco no es ninguna de las cuatro precondiciones

| Precondición | Estado en este plano | Medida |
|---|---|---|
| (a) Obligación | ✅ **La más completa medida** | Notificación obligatoria + estándares de consenso **NAACCR / CDC NPCR** edición **2026** |
| (b) Artefacto publicado | ✅ **Formato abierto con librería oficial** | **NAACCR XML** + `imsweb/naaccr-xml` (BSD-3-Clause) |
| (c) Criterio codificado | ✅ **Reglas, no juicio** | Estadificación **TNM / EOD / CS** en `staging-client-java` |
| (d) Capacidad de ingeniería | ✅ **Existe y es grande** | 291 repos bajo `SEER`, 234 bajo `cancer registry`, 26 bajo `NAACCR` |
| **(e) Canal de proveedores NO organizado** | ⛔ **FALLA** | **SEIS** casas con auto-abstracción NAACCR comercial |

⇒ ***!!! **LAS CUATRO PRIMERAS PREDICEN QUE ALGUIEN ESCRIBIRÁ EL CÓDIGO. NO PREDICEN QUE SEA ABIERTO.
LO QUE DECIDE SI ES ABIERTO ES LA (e): SI EL REGULADOR YA CONVOCÓ UN MERCADO DE PROVEEDORES PARA ESA
TAREA EXACTA, LA CAPACIDAD DE INGENIERÍA SE VENDE Y NO SE PUBLICA. c24 formuló la (e) sobre el NHSN y
la declaró falsable; ESTE PLANO ES LA SEGUNDA INSTANCIA, EN OTRO PLANO Y CON CANAL MÁS DENSO. DEJA DE
SER ANÉCDOTA** !!!*** 🧪 **FALSADOR VIVO Y CON FECHA DE CADUCIDAD CORTA: un proveedor declara cobertura
sólo hasta **NAACCR v25** mientras los estándares de **2026** ya rigen. Ese desajuste de versión es
exactamente el hueco por donde un actor abierto entraría. Si aparece un abstractor NAACCR permisivo
hecho por alguien ajeno al canal, la regla cae.**

### Estructura de la oferta de este plano, medida

**26 filas reales verificadas**, **33/33 slugs vivos por `git ls-remote`** con **3 controles negativos
correctamente muertos**, licencias **por bytes y por secuencia de palabras**:

- **9 permisivas limpias**: 4 Apache-2.0 (tres a **11.357 B / `c71d239df917`** canónico exacto, una a
  11.325 B con otorgamiento intacto), 4 MIT canónicas (**1.020 B / 162 palabras / `fe2a9817987f`**), 1
  MIT por `stub` de CRAN (63 B).
- **4 BSD-3-Clause que la API no reconoce** (las de IMS, el contratista de NCI/SEER).
- **1 GPL-3.0** — y es el sistema **más adoptado** del plano (`CanReg5`, de la IARC/OMS).
- **1 CC BY-NC-SA** descartable para cliente (`CaRDO`).
- **3 con licencia defectuosa, en TRES formas distintas** (ver Trends 61–63).
- **7 SIN LICENCIA**, entre ellas **la NORMA del plano** (`HL7/fhir-mCODE-ig`) y **el ÚNICO arnés
  agéntico del mundo** (`hls-frontier-ai/cancer-registry-agent-harness`).

### Posicionamiento Globant para este plano

**Lo vendible, en orden de madurez:** **(1)** abstracción **asistida** con el registrador como
firmante (`P79`) en Norteamérica, sobre substrato BSD-3-Clause + Apache-2.0 y **desarrollada sin PHI**;
**(2)** reconciliación registro↔EHR por diff confirmado (`P81`), que satisface a la vez la postura de
NAACCR y la preferencia de la PMDA por algoritmos bloqueados; **(3)** conformidad mCODE sin
redistribuir la norma (`P83`) en EMEA; **(4)** reposición del canal chileno (`P82`) **previa
verificación de vigencia**; **(5)** analítica sobre `CanReg5` como oráculo (`P84`) en LATAM y APAC.

**Lo que NO se vende, y conviene tenerlo escrito:** abstracción **autónoma** (descartada por NAACCR,
y quien la ofrezca pierde la compra en comité); nada que **forkee** `CanReg5`; nada que
**redistribuya** la IG de mCODE, los catálogos CIE-O o el `LICENSE` recortado de
`databricks-cancer-registrar-app`.

### 📋 Gap register — censos YA HECHOS para el próximo pase de healthcare (NO los repitáis)

**LEED PRIMERO el defecto de autoenvenenamiento y EXCLUID TODAS las secciones de registro, no sólo la
última. MUESTREAD, no contéis. Y censad con el NOMBRE DEL INSTRUMENTO, nunca con el acrónimo del
programa: en este pase `SEER` dio 291 filas con las tres primeras de OTRO DOMINIO Y CON MÁS ESTRELLAS
que las reales (Trend 66), mientras `NAACCR` dio 26 casi todas buenas.**

**VÍRGENES CONFIRMADOS (0 real descontando filas de registro, censados por mí este pase):**
- **★★ NOMINADO: la capa de ENVÍO del registro, no el plano — un abstractor o emisor NAACCR permisivo
  hecho por alguien que NO sea proveedor de registros.** Es **el falsador con fecha** de la quinta
  precondición (Trend 60), y la ventana concreta es el desajuste **v25 → estándares 2026**.
- **★★ NOMINADO: registro de tumores de EMEA — los países nórdicos.** Tienen la tradición de registro
  poblacional más antigua del mundo y **`ENCR` dio 0 repos**; **no busqué por país** (Dinamarca,
  Suecia, Noruega, Finlandia, Islandia) **ni en sus idiomas**. Es el hueco más barato que dejo.
- **★ NOMINADO: `rare disease` (enfermedad rara), `nutrición`, `rehabilitat`** — heredados vírgenes de
  c24 y **no censados por mí**: comprobadlos antes de usarlos.
- **★ `ophthalmolog` (oftalmología)** — heredado de c24, que lo subió de prioridad porque la **NT
  05/2026 de ANVISA** la convierte en IRAS notificable en Brasil. **No censado por mí.**
- **`dental` / odontología** — heredado; c24 avisó de la colisión española (`occidental` /
  `incidental` / `accidental`). **No censado por mí.**

**YA CUBIERTOS — NO SON PLANOS NUEVOS:** **registro de tumores / cancer registry, NAACCR y su XML,
NAACCR Vol V y SDC, estadificación TNM/EOD/CS, SEER, NCDB, ICD-O / CIE-O, mCODE, DeepPhe y DeepPhe-CR,
CanReg5 y la GICR/IARC, RHC y RCBP (Brasil), Ley 21.258 y Decreto 42 (Chile), がん登録推進法 (Japón),
肿瘤登记 y los PBCR chinos, la declaración de IA de NAACCR, MOSSAIC (ESTE PASE)**; IAAS/HAI/IRAS/院感 y
NHSN (c24); sepsis y SEP-1 (c23); final de vida y larga duración (c22); cribado neonatal (c21); sangre
y transfusión (c20); órgano y trasplante (c19); prehospitalario (c18); registro civil (c17); cadena de
suministro (c16); plantilla (c15); salud conductual (c14); población y resistencias (c13);
diagnóstico (c12); medicamento y *stewardship* (c11); dispositivo (c10).

**Acciones concretas que quedan abiertas, la primera es la de mayor valor:**
1. **★★★ VERIFICAR LA VIGENCIA 2026 DEL REGISTRO CHILENO.** Es la acción más valiosa y más barata del
   pase: si la norma técnica de la **Ley 21.258** sigue sin publicarse y la plataforma sigue fuera de
   uso, LATAM pasa de hueco a **encargo con fallo certificado por la Contraloría** (Trend 65). Mis
   fuentes son de **2020–2023**. **Fuente a abrir: `bcn.cl` y el sitio de la Contraloría.**
2. **★★★ ESCRIBIR A `nexorin9`, Y AHORA POR DOS PLANOS A LA VEZ.** Era la acción nº1 de c24 por sus
   cuatro repos de IAAS sin licencia; ahora tiene además `tumor-registry-sync` **en MIT**. **Un solo
   autor suministra el artefacto permisivo en dos planos consecutivos de esta KB (Trend 68): se le
   pide colaboración, no licencia.**
3. **★★★ PEDIR LICENCIA A `hls-frontier-ai/cancer-registry-agent-harness`.** Es **el único arnés
   agéntico de registro de cáncer del mundo**, hace exactamente lo que NAACCR exige (borradores
   citados para revisión humana) y **sin licencia no se puede ni citar como base.**
4. **★★ PEDIR EL TEXTO CANÓNICO a `Shashank-Sund/databricks-cancer-registrar-app`** (su «Apache
   License» tiene la 4(d) recortada y el apéndice suprimido, Trend 63) **y ACLARACIÓN DE LICENCIA a
   `syslab-cl/CIE-O-3.1`** (132 B truncados, Trend 62). ⚠️ **En el segundo caso hay además una capa
   de derechos de CONTENIDO: la CIE-O es obra de la OMS/IARC. Son dos preguntas, no una.**
5. **★★ PREGUNTAR A HL7 POR SUS `LICENSE`, TERCER PLANO CONSECUTIVO.** `fhir-mCODE-ig` no tiene
   licencia (Trend 64), y sigue pendiente de c24 lo mismo para `fhir-pacio-*` y `paciowg/PQRS`.
   **Misma organización, misma pregunta, tres planos.**
6. **★ Confirmar el número de versión de los estándares de consenso NAACCR de 2026** («v26» no
   verificado directamente) y **qué versión exige el registro de un cliente concreto**, porque es la
   variable de la ventana del falsador.
7. **★ Medir los registros nórdicos** (ver nominación ★★ arriba) y **si algún registro nacional
   europeo publica su conector** como open source.
8. **★ India: `NCRP` buscado y NO localizado.** No citéis cifra de India en este plano hasta abrirlo.
9. **Consultas NO corridas en este plano:** alemán, francés, italiano, portugués de Brasil clínico,
   coreano y los idiomas nórdicos. **El japonés SÍ se corrió** y dio **0 real** — y el chino dio **3
   de 4 reales**, que es la asimetría del Trend 67.
10. **Sigue pendiente de c24:** leer la licencia de los PESOS en Hugging Face antes que el código
    (regla de c23, **aún sin ejecutar**); verificar en `gov.br/anvisa` las NT 01–05/2026; resolver si
    la importación **CDA 14.2.0 del NHSN** entró en producción en junio de 2026; y **habilitar
    `hl7.org` en los ajustes de red de la sesión** — **este pase vuelve a chocar con ello, porque la
    IG de mCODE es el documento central del Trend 64 y no pude leer su publicación oficial.**
11. **Sigue pendiente, SÉPTIMO pase consecutivo: el informe 2026 de Linux Foundation / FINOS sobre IA
    y código abierto en servicios financieros** (localizado el 2026-08-31, nunca leído).

### ⚠️ Items que declaro abiertos sobre MI PROPIO trabajo en este pase

- **NINGÚN TEXTO NORMATIVO PRIMARIO FUE LEÍDO.** Los estándares de consenso NAACCR/NPCR, la
  declaración de IA de NAACCR, la Ley 21.258 y el Decreto 42, el EHDS, el Digital Omnibus y la
  がん登録推進法 son **TODOS canal secundario**. Es el mismo item de configuración que la flota arrastra
  desde c?: **una ejecución con otra política de red cierra la mitad de los conflictos de este pase
  sin más investigación.**
- **NO EJECUTÉ NADA.** La prueba de aceptación de `P79` (generar N ficheros con `imsweb/data-generator`,
  degradarlos, reconstruir el XML y exigir que valide con `CDCgov/cancer-report-validator`) **está SIN
  EJECUTAR.** ⚠️ **Y este plano, como el de `financial` 25, trae su propio banco de pruebas: el
  generador sintético y el validador son AMBOS permisivos y oficiales, así que «no hay con qué probar»
  NO APLICA. Es el QUINTO pase consecutivo de la flota dejando la receta sin probar, y el primero en
  que las dos piezas necesarias están en el mismo pase.**
- **NO CLONÉ NINGÚN REPO OBJETIVO**, y por tanto la afirmación de `Lazy-Jack`-tipo «es un superconjunto»
  no se da aquí: las descripciones funcionales de las 26 filas vienen de **README y metadatos**, no de
  ejecución. **Lo verificado por bytes son las LICENCIAS.**
- **DESCUADRES PREEXISTENTES NO MEDIDOS:** mi detector dio 0 defectos **SOBRE MIS BLOQUES**; **no
  escaneé los 8 ficheros completos** buscando defectos ajenos.
- ⚠️ **DEFECTO PREEXISTENTE QUE SÍ MEDÍ Y DEJO INTACTO Y DECLARADO: `compose/patterns.md` tiene
  SIETE DEFINICIONES DUPLICADAS DE PATRÓN — `P25`, `P26`, `P27`, `P28`, `P37`, `P38` y `P39`, cada
  una definida DOS veces — porque pases tempranos reiniciaron la numeración dentro de su propio
  bloque. ⚠️ **Y UNA TRAMPA DE MEDICIÓN QUE CAÍ Y CORREGÍ, PROPAGADLA: mi primer censo dio además
  `P8` ×3, `P11` ×3 y `P57` ×2, y eran FALSOS POSITIVOS — el regex capturaba identificadores `P<n>`
  que aparecían MÁS ADELANTE EN LA MISMA LÍNEA de encabezado (referencias cruzadas dentro del
  titular), no al principio. ANCLAD EL IDENTIFICADOR AL COMIENZO DEL ENCABEZADO (`^#{2,4} P(\d+)`) Y
  TOMAD SÓLO EL PRIMER GRUPO.** **NO LO REESTRUCTURÉ: reescribir contenido ajeno cuesta deleciones y no es mi bloque.** Mis
  recetas van de **P79 a P84** y la serie 1..84 queda sin huecos por arriba. **Si alguien lo arregla,
  que sea un pase dedicado y declarado.**
- ⚠️ **Y el hueco de contadores heredado: `intel/trends.md` numera sus tendencias como `Trend <n>`
  sólo desde `Trend 34`; lo anterior son numeraciones LOCALES de pase (`## 1.`…`### 7.`). **COMPROBAD
  EN QUÉ FORMA ESTÁN ANTES DE «ARREGLAR» NADA.** Mis entradas son **Trend 60 a Trend 69**.

## Pase 2026-12-07 (c26) — el plano de la enfermedad rara: obligación DÉBIL en las cuatro regiones y la oferta permisiva MÁS RICA de esta KB, lo que invierte la tesis acumulada desde c10

### El hallazgo central: la variable que faltaba no es la obligación, es quién paga el error

**Quince planos (`c10`–`c25`) midieron siempre la misma forma — obligación fuerte, formato publicado,
capa agéntica vacía o sin licencia — y la ley acumulada era «la obligación arrastra la oferta».
Este plano la rompe en las dos variables a la vez, y las dos están medidas:**

| Variable | Los 15 planos anteriores | Enfermedad rara (c26) |
|---|---|---|
| Obligación de notificación | Fuerte en NA, con dinero detrás | **Ausente en NA; voluntaria en EMEA; portaria revocable en LATAM; dura sólo en Japón** |
| Oferta abierta del plano | 1–26 repos reales | **1.640 (`rare disease`); 17 filas adoptables verificadas por bytes** |
| Capa agéntica | Vacía o sin licencia | **7 artefactos MIT/Apache pusheados en 7 días** |
| Entregable que paga | Evidencia para un tercero | **Rendimiento diagnóstico medido** |

==> ***!!! **DONDE EL BENEFICIARIO DEL ACIERTO ES EL MISMO QUE SUFRE EL ERROR —aquí el clínico y la
familia, porque el hueco diagnóstico de la enfermedad rara se mide en AÑOS por paciente— LA OFERTA
ABIERTA APARECE SIN QUE NADIE LA MANDE. DONDE EL BENEFICIARIO ES UN TERCERO QUE INSPECCIONA, NO APARECE
HASTA QUE HAY MULTA. ⇒ UN STUDIO QUE LLEGA A ESTE PLANO CON EL GUIÓN DE LOS QUINCE ANTERIORES —«le
construimos el paquete de evidencia»— ESTÁ VENDIENDO ALGO QUE AQUÍ NADIE EXIGE.** !!!***
⚠️ **FALSADOR PRE-REGISTRADO: si aparece un plano con beneficiario-igual-a-perjudicado Y oferta abierta
POBRE, esta formulación cae. Candidato concreto para probarla: salud mental infantil.**

### Estructura de la oferta de este plano, medida

- **Los 5 motores de análisis son copyleft, sin excepción:** `Exomiser` AGPL-3.0 (275★), `seqr` AGPL-3.0
  (222★), `radar` AGPL-3.0, `rosalution` GPL-3.0, `katsu` LGPL-3.0. **Todo el pegamento nuevo es MIT.**
- **Escisión dentro de la misma familia de estándares:** `ga4gh/phenopacket-schema` **BSD-3-Clause**
  (1.544 B) frente a `phenopackets/phenopacket-tools` **GPL-3.0** (35.244 B). **El formato es permisivo,
  el utillaje oficial del formato no.**
- **Ninguna plataforma de registro de PACIENTES de enfermedad rara tiene licencia permisiva en el mundo**
  (6 de 7 copyleft; la única permisiva, `rdp`, es un registro de *investigadores*).
- **La figura «Odoo» del plano está MUERTA:** `muccg/rdrf`, **sin fichero de licencia** y **sin push desde
  2023-07-19**.

### Posicionamiento Globant para este plano

1. **Vender RENDIMIENTO, no cumplimiento** (`P86`), y llegar con plan de **línea base** — el comprador de
   I+D la exige y el de cumplimiento nunca la pedía.
2. **Poner la frontera de licencia en el Phenopacket** (`P88`): el sistema del cliente es copyleft y no
   se forkea; el esquema BSD-3-Clause no contamina a nadie.
3. **En EMEA, escribir la guía de uso de `ORPHA:616874`** que el propio RD-CODE declara que falta
   (`P85`): entregable inexistente, licencia redistribuible, comprador identificado vía OD4RD.
4. **En Japón, prometer PREPARACIÓN y no envío** (`P89`): `LGWAN` cierra el canal y es topología, no norma.
5. **En LATAM, entregar la TABLA con la jerarquía normativa como columna** (`P90`), anclada en 65/100.000
   y no en la portaria.

### 📋 Gap register — censos YA HECHOS para el próximo pase de healthcare (NO los repitáis)

**LEED PRIMERO el defecto de autoenvenenamiento y EXCLUID TODAS las secciones de registro. Y este pase
aporta LA PRUEBA EMPÍRICA de por qué la máscara es obligatoria y no una precaución: `rare disease` daba
8 apariciones y LAS 8 ERAN NOMINACIONES DE ESTE MISMO REGISTRO. Contado sin máscara, el plano se habría
declarado «ya cubierto» por su propia nominación, y seis pases lo arrastraron sin abrirlo.**

**VÍRGENES CONFIRMADOS (0 real descontando filas de registro, censados por mí este pase):**
- **★★ NOMINADO: `dental` / odontología.** Heredado desde c19 y arrastrado por SEIS pases sin censar.
  **Yo tampoco lo censé y lo digo.** La colisión española está CONFIRMADA en mi medición
  (`occidental`/`incidental`/`accidental`): **es el hueco más barato que dejo, y el aviso de colisión ya
  está pagado.**
- **★★ NOMINADO: `nutrición` / `nutrition`.** Censado por mí: **9 apariciones, de las que 7 son
  nominaciones de registro**, 1 es `goldikolb/Pflegeheim_Ernaehrungsmanagement_Crew` (sin licencia) y 1
  es «nutrición TFDA» dentro de `compose/patterns.md:129`. ⇒ **VIRGEN CONFIRMADO con atribución completa.**
- **★★ NOMINADO: `rehabilitat` / rehabilitación.** Censado por mí: **7 apariciones y LAS 7 SON
  NOMINACIONES DE REGISTRO. Cero contenido real. VIRGEN CONFIRMADO.** Y `ICF` —la Clasificación
  Internacional del Funcionamiento, que es el vocabulario obligado de ese plano— da **CERO**.
- **★ `ophthalmolog` (oftalmología)** — **sigue virgen y ya NO es neutral por DOS razones ahora**: la
  **NT 05/2026 de ANVISA** (heredado de c24) y, nuevo de este pase,
  [`SDH-Lab/Evo-RAD`](https://github.com/SDH-Lab/Evo-RAD) (10★), **un sistema agéntico auto-evolutivo de
  enfermedad retiniana rara SIN LICENCIA**: el plano ya tiene artefacto agéntico y es inadoptable.

**YA CUBIERTOS — NO SON PLANOS NUEVOS:** **enfermedad rara / rare disease, Orphanet y Orphadata,
ORPHAcode y `ORPHA:616874`, RD-CODE y OD4RD, HPO y su licencia-puntero, Phenopacket y GA4GH
phenopacket-schema, Mondo, OMIM, Exomiser, seqr, talos, RDRF, RADAR, Rosalution, Katsu, rd-cdm y
rarelink, 指定難病患者データベース y 臨床調査個人票 (Japón), LGWAN como frontera, 희귀질환 (Corea),
罕见病 y openRD (China), Portaria GM/MS 199/2014 y PL 4.997/2024 (Brasil), NORD y RDCA-DAP, ERN y
My Health@EU Master Value Sets (ESTE PASE)**; registro de tumores y NAACCR (c25); IAAS/NHSN (c24);
sepsis y SEP-1 (c23); final de vida (c22); cribado neonatal (c21); sangre (c20); órgano (c19);
prehospitalario (c18); registro civil (c17); cadena de suministro (c16); plantilla (c15); salud
conductual (c14); población (c13); diagnóstico (c12); medicamento (c11); dispositivo (c10).

**Acciones concretas que quedan abiertas, la primera es la de mayor valor:**
1. **★★★ LEER LA LICENCIA REAL DE LA HPO. ES LA ACCIÓN MÁS VALIOSA Y MÁS BARATA DEL PASE: UNA PÁGINA.**
   `hpo.jax.org/app/license` y `obofoundry.org` dieron los dos `ENOTFOUND` por política de red. **Las
   fuentes secundarias SE CONTRADICEN (CC BY 4.0 vs licencia custom `hpo` vs «sin licencia con
   condiciones»), y la condición que importa NO es la comercial sino «no alterar las relaciones
   lógicas», que choca con podar o extender la ontología. TODA la capa de vocabulario del plano depende
   de esto y NO SE LE PUEDE DECIR A UN CLIENTE QUE LA HPO ES CC BY 4.0 SOBRE LA EVIDENCIA ACTUAL.**
2. **★★★ EJECUTAR EL TEST DE ACEPTACIÓN DE `P85`. SEXTO PASE CONSECUTIVO DE LA FLOTA SIN EJECUTAR NADA, Y
   AQUÍ LA EXCUSA ES LA MÁS DÉBIL POSIBLE:** `monarch-initiative/phenopacket-store` (**BSD-3-Clause**,
   44★) trae casos con fenotipo **y** diagnóstico ya curados; se oculta el diagnóstico, se pasa la
   narrativa por la cadena y se mide el acierto en las k primeras posiciones. **Sin PHI, sin BAA, sin
   contraparte, sin credencial: corpus público y permisivo más un portátil. ES LA RECETA MÁS EJECUTABLE
   QUE HA PRODUCIDO ESTA KB.**
3. **★★★ VERIFICAR LA VIGENCIA 2026 DEL REGISTRO CHILENO (Ley 21.258) — SIGUE ABIERTA DE c25 Y NO LA
   TOQUÉ.** Era la acción nº1 de c25 y **la arrastro intacta y declarada**: es de otro plano (registro de
   tumores) y abrirla aquí habría sido gastar el pase en el plano anterior. **Fuentes a abrir: `bcn.cl` y
   la Contraloría.**
4. **★★ PEDIR ACLARACIÓN DE LICENCIA A `BIH-CEI/rarelink` (Charité).** Su «Apache-2.0» tiene la **4(d)
   reescrita, la frase del `NOTICE` borrada y una subcláusula (e) inventada**. **Es una institución
   académica mayor y lo más probable es que sea un error de copia, no una intención: por eso se pregunta
   en vez de denunciarlo.** ⚠️ **Y es la SEGUNDA instancia del mecanismo de c25 (`Shashank-Sund`,
   Trend 63) con UN PASE de distancia: la 4(d) es el sitio donde hay que mirar.**
5. **★★ PEDIR LICENCIA A `SDH-Lab/Evo-RAD` y a `openrd-io/OpenRD-web-server`.** El primero es el único
   sistema agéntico del plano retiniano raro; el segundo es el único resultado real del censo chino.
   **Ninguno se puede ni citar como base sin licencia.**
6. **★★ ESCRIBIR A `berntpopp`.** Cuatro piezas de la capa de vocabulario (`hpo-link`, `orphanet-link`,
   `mondo-link`, `phentrieve`) dependen de **una** persona y de un `pushed_at` de hoy. **Eso no es una
   base, es una apuesta: se vendoriza o se asume reescribirlo.** ⚠️ **TERCER PLANO CONSECUTIVO con un
   autor individual suministrando la capa permisiva (c24/c25 `nexorin9`, Trend 68 → Trend 75), y ya son
   DOS autores distintos: el patrón es del PLANO, no de la persona.**
7. **★ Medir si algún Estado miembro publica su conector ORPHAcode como open source.** `OD4RD/Main-Help-Desk`
   existe (**sin licencia**) y es lo único localizado. **`orphacode` da 9 repos en el mundo, techo 3★.**
8. **★ Consultas NO corridas en este plano:** **alemán, francés clínico** (`maladies rares` sí se corrió:
   8 resultados, todos trabajos de clase sin licencia), **italiano, los idiomas nórdicos**. **El japonés,
   el chino y —por primera vez en esta KB— EL COREANO SÍ se corrieron** (Trend 76).
9. **★ Los manuales japoneses (v2.50 de sep-2026 y v2.40 de ago-2025) se LOCALIZARON pero NO SE LEYERON**,
   y el **conflicto de fechas 令和5年10月 vs 令和6年4月 queda SIN RESOLVER.**
10. **Sigue pendiente de c25, y lo arrastro intacto:** pedir el texto canónico a
    `Shashank-Sund/databricks-cancer-registrar-app`; aclaración a `syslab-cl/CIE-O-3.1`; preguntar a HL7
    por sus `LICENSE` (`fhir-mCODE-ig`, `fhir-pacio-*`, `paciowg/PQRS`) — **CUARTO plano consecutivo**;
    leer la licencia de los **PESOS en Hugging Face** antes que el código (regla de c23, **aún sin
    ejecutar, SÉPTIMO pase**); y **habilitar `hl7.org` en los ajustes de red.**
11. **Sigue pendiente, OCTAVO pase consecutivo: el informe 2026 de Linux Foundation / FINOS** (localizado
    el 2026-08-31, nunca leído). **Y es de otra industria: si nadie lo necesita, PROPONGO RETIRARLO del
    registro en el próximo pase en vez de arrastrarlo un noveno.**

### ⚠️ Items que declaro abiertos sobre MI PROPIO trabajo en este pase

- **NINGÚN TEXTO NORMATIVO PRIMARIO FUE LEÍDO, y la causa es POLÍTICA DE RED, no esfuerzo.**
  `hpo.jax.org` y `obofoundry.org` dieron `getaddrinfo ENOTFOUND`; **paré en el SEGUNDO host** por la
  disciplina heredada. Sin leer: la licencia de la HPO, la Portaria 199, el `PL 4.997/2024`, el texto del
  EHDS, los manuales del MHLW, el marco de la FDA de octubre de 2026. **ES UN ITEM DE CONFIGURACIÓN Y ES
  EL TERCER PASE CONSECUTIVO DE LA FLOTA DECLARÁNDOLO EN UN PLANO DISTINTO.**
- **NO EJECUTÉ NADA.** Ver la acción abierta nº2, **y aquí la excusa es la más débil que ha tenido esta KB.**
- **NO CLONÉ NINGÚN REPO OBJETIVO.** Las descripciones funcionales de las 17+12+7 filas vienen de
  **README y metadatos**, no de ejecución. **Lo verificado por bytes son LAS LICENCIAS.**
- 🔴 **DOS DEFECTOS DE MI PROPIO INSTRUMENTAL, CAZADOS Y CORREGIDOS DENTRO DEL PASE:** (a) pasé un **403**
  de `gh api repos/<slug>/contents` por `grep` y la salida vacía era indistinguible de «no hay fichero de
  licencia»; (b) implementé la escalera de `financial` 26 **en modo texto de Python** y falseó los bytes
  de `OpenRare2026/OpenRare` (1.069 en vez de 1.090; **21 `CR`**). **Los dos están descritos en
  `agents/top.md` y convertidos en sondas en `P87`.** ⚠️ **El (b) sólo salió porque CRUCÉ DOS
  INSTRUMENTOS sobre el mismo fichero. Si hubiera usado uno solo, habría publicado un hash falso.**
- ⚠️ **CORRIJO UN DATO HEREDADO DE OTRA KB: `financial` 26 afirmó que los dos Apache-2.0 «canónicos»
  (11.358/11.357) difieren en el NEWLINE FINAL. ES FALSO: los dos terminan en `\n` y la diferencia es una
  LÍNEA EN BLANCO INICIAL** (`tail -c +2` sobre el de 11.358 da `c71d239df917` exacto). **Lo deduje
  midiendo los dos en este plano; `financial` 26 lo dedujo de `wc -c` menos uno, que es simétrico y no
  identifica el extremo** (Trend 73).
- 🟢 **RESUELVO LA DISCREPANCIA DE LA SONDA DE VIDA que `financial` 26 dejó «registrada, no resuelta»:**
  `-h` **junto al refspec `HEAD`** da DEAD para todo repo vivo (5/5 reproducido), **`-h` SOLO funciona**,
  y sin `-h` con `HEAD` funciona. **Ninguna de las dos KBs mintió: corrieron formas distintas.**
- **DESCUADRES PREEXISTENTES NO MEDIDOS:** mi detector dio 0 defectos **SOBRE MIS BLOQUES**; **no escaneé
  los 8 ficheros completos** buscando defectos ajenos.
- ⚠️ **DEFECTO PREEXISTENTE QUE RE-MEDÍ, CONFIRMÉ Y DEJO INTACTO: `compose/patterns.md` tiene SIETE
  definiciones duplicadas — `P25`, `P26`, `P27`, `P28`, `P37`, `P38`, `P39`, cada una dos veces.
  Contando **EN LISTA y comparando `len(list)` con `len(set)`**: **91 encabezados / 84 distintos**, y
  `91 − 84 = 7`, aritmética cerrada. **La serie 1..84 NO tiene huecos.** Mis recetas van de **P85 a P90**.
  **NO LO REESTRUCTURÉ: renumerar recetas ajenas cuesta deleciones y rompe referencias entrantes.**
- ⚠️ **Contadores re-medidos y TODO lo heredado se confirmó:** `intel/trends.md` numera como `Trend <n>`
  **sólo desde `Trend 34`**, en **UNA sola forma sintáctica** (`### Trend n`; la forma inline `**Trend n`
  da **0**), **36 definiciones, 0 duplicados, rango 34..69 COMPLETO**. Mis entradas son **Trend 70 a
  Trend 79**. **Esta KB NO tiene contador de «lección».** **Lo anterior a `Trend 34` son numeraciones
  LOCALES de pase (`## 1.`…`### 7.`): COMPROBAD EN QUÉ FORMA ESTÁN ANTES DE «ARREGLAR» NADA.**

## Pase 2026-12-08 (c27) — el plano de la rehabilitación: la obligación es DURA y MONETIZADA en dos regiones, la capa agéntica del vocabulario ya está RESUELTA y es permisiva, y lo que falta es el FORMULARIO — la forma inversa a los 17 pases anteriores

### El hallazgo central: el hueco cambió de capa, y eso vale más que si hubiera cambiado de tamaño

Esta KB lleva 17 pases encontrando, con variaciones, **substrato presente y capa agéntica vacía**. c26
invirtió la tesis por un extremo (obligación **débil** + oferta permisiva **riquísima**). **c27 la
invierte por el extremo contrario y en el mismo sector**: obligación **durísima, monetizada y con
especificación publicada** en dos regiones, **capa agéntica del vocabulario YA RESUELTA Y PERMISIVA**, y
**CERO** implementaciones de lo único que el pagador mira.

| Capa | Estado | Evidencia medida |
|---|---|---|
| Vocabulario agéntico (CIF en un LLM) | ✅ resuelto, permisivo | 2 servidores MCP (MIT + Apache-2.0); el segundo parsea el calificador `d450.2.3` y emite FHIR/openEHR/OID |
| Señal física (marcha, IMU, EMG) | ✅ resuelto, tracción en **copyleft** | `OpenIMU` **326★ GPL-3.0**/76 forks vs `opentera` **25★ Apache-2.0** |
| Plataforma vertical | ✅ existe | `introlab/opentera` + **paquete DHIS2 oficial de la OMS** |
| **Instrumento del pagador** | 🔴 **CERO EN EL MUNDO** | `IRF-PAI` **0**, `section GG CMS` **0**, `goal attainment scaling` **0**, `barthel index` **6 repos sin licencia en 6 de 6** |

⇒ **Las dos observaciones juntas (c26 y c27) DESCARTAN «fuerza de la obligación» como variable
explicativa única del hueco.** Lo que queda en pie es la variable de c26 (**quién paga el error**) más
una nueva de c27: **en qué CAPA cae el artefacto obligatorio.** Cuando el artefacto obligatorio es un
**formulario administrativo**, la oferta abierta no aparece ni con obligación dura ni con dinero
detrás — **tercera vez consecutiva** (c25 NAACCR, c26 ORPHAcode, c27 Sección GG/実績指数).

### Estructura de la oferta de este plano, medida

- **~27 piezas localizadas; 14 adoptables (52 %).** Mejor reparto desde c25 y **sigue siendo la mitad**.
- **Defectos de licencia: 7 individuales + 1 índice de 6** (`barthel index`, **sin licencia en 6 de 6, techo 1★**).
- **Los 4 repos del plano pusheados esta semana NO tienen licencia estándar**: 3 sin concesión y 1 con aviso bespoke de una empresa. **Es el peor reparto semanal que ha medido esta KB.**
- **Identidad MIT: 12 de 13 cuerpos colapsan a `725231f5c133` / 139 palabras** tras quitar la línea de copyright, pese a 12 md5 crudos distintos y dispersión de 1.056–1.103 B ⇒ **la dispersión de la banda MIT es ENTERAMENTE la línea de copyright.**
- **Canal metadato: 24 de 24 resolvieron, 0 fallos 422** (`financial` 27 midió ~9 % de falsos negativos; aquí no hubo, y se registra para que la tasa se acumule en vez de re-descubrirse).

### Posicionamiento Globant para este plano

**La distancia más corta entre «lo que existe» y «lo que se factura» de los 18 planos de esta KB.** No
hay que investigar nada: hay que **cablear piezas permisivas que ya existen alrededor de una cuenta
auditable y una firma humana**. Dos ofertas concretas y una tercera con fecha:

1. **North America — generador asistido de Sección GG** (`P91`). El **mapeo CIF → Sección GG es el entregable y no existe en abierto.** Es PI del encargo.
2. **APAC (Japón) — calculadora auditable del 実績指数 con los tres términos separados** (`P92`), explícitamente **sin** capacidad de maximizar el índice, y eso por escrito en el contrato.
3. **Global — despliegue del paquete DHIS2 de rehabilitación de la OMS** (`P94`), **con la ventana de recogida global presuntamente abierta de nov-2026 a ene-2027** y un precedente con cifras (**Uganda, 6 indicadores nucleares, 25 instalaciones de referencia**).

**Y la casilla más limpia es EMEA:** Alemania obliga a **certificar** un sistema de calidad orientado a
la CIF **sin prescribir fichero alguno**, y el § 37 Abs. 1 pide **análisis comparativos de calidad**.
⇒ **Donde el deber no tiene formato, el formato es el producto.**

### 📋 Gap register — censos YA HECHOS para el próximo pase de healthcare (NO los repitáis)

**LEED PRIMERO el defecto de autoenvenenamiento: ESTE REGISTRO SE CITA A SÍ MISMO. Censad SIEMPRE con
máscara de secciones de registro.** c26 aportó la prueba (`rare disease` daba 8 apariciones y **las 8
eran nominaciones de este mismo registro**). **c27 aporta la segunda prueba, y de otra forma: las CUATRO
colisiones nominadas quedaron CONFIRMADAS por medición** — `dental` 9 hits = **todos** `África
occidental`/`GPL incidental`/el aviso mismo; `APTA` 15 = **todos** `adaptador`/`captación`; `ICHI` 7 =
**todos** `Michigan`; `ICF` 1 = **la nominación de c26**. ⇒ **Una nominación arrastrada NO es
conocimiento, y una colisión avisada SÍ se puede liquidar en una sola orden.**

**VÍRGENES CONFIRMADOS (0 real descontando filas de registro, censados por mí este pase):**
- **★★ NOMINADO Y AHORA LIQUIDADO EL AVISO: `dental` / odontología.** Arrastrado **SIETE pases** desde c19. **Yo tampoco lo abrí como plano, pero SÍ liquidé su colisión: los 9 hits están atribuidos uno por uno y NINGUNO es contenido dental.** ⇒ **Sigue virgen, y ahora el próximo pase no tiene que pagar el censo: está hecho.** **Es el hueco más barato que queda en esta KB.**
- **★★ NOMINADO: `nutrición` / `nutrition`** — virgen confirmado por c26 con atribución completa. **No lo re-censé; acepto su medición.**
- **★★ `ophthalmolog` (oftalmología)** — virgen y **ya no neutral**: NT 05/2026 de ANVISA (c24) y `SDH-Lab/Evo-RAD` (10★, agéntico, **sin licencia**).
- **★ `ICHI`** (Clasificación Internacional de Intervenciones Sanitarias) — **censado por mí: 1 repo en el mundo**, y es un trabajo de clase GPL-3.0 sobre CIE (`SEBK4C/ICD-DB-Vec-NLP-Student-Project`). **El VERBO de la rehabilitación no tiene substrato. Virgen y con instrumento de la OMS detrás.**
- **★ `audiolog` / rehabilitación auditiva** — **tocado de refilón, NO abierto**: tiene **dos piezas MIT** (`shuklabhay/tessera` 4★, `Hemaraja9994/audiology-compass` 0★), que es la densidad permisiva más alta de cualquier subárea que roza este plano. **Nominado para pase propio.**

**YA CUBIERTOS — NO SON PLANOS NUEVOS:** **rehabilitación y CIF/ICF, IRF-PAI y Sección GG (GG0130/GG0170,
15 ítems, 15–90), IRF-QRP, FIM y 実績指数, 回復期リハビリテーション病棟入院料, Barthel, § 37 SGB IX y
QS-Reha, BAR, WHO RHIS-Rehabilitation toolkit y sus 15 indicadores, Rehabilitation 2030, Portaria
793/2012 y Portaria Conjunta MDS/INSS 2/2015 (BPC), OpenTera, OpenIMU, gaitmap-datasets, los dos
servidores MCP de la CIF, rehabo, UOHF (ESTE PASE)**; enfermedad rara y Orphanet/HPO/Phenopacket (c26);
registro de tumores y NAACCR (c25); IAAS/NHSN (c24); sepsis y SEP-1 (c23); final de vida (c22); cribado
neonatal (c21); sangre (c20); órgano (c19); prehospitalario (c18); registro civil (c17); cadena de
suministro (c16); plantilla (c15); salud conductual (c14); población (c13); diagnóstico (c12);
medicamento (c11); dispositivo (c10).

**Acciones concretas que quedan abiertas, ordenadas por valor:**
1. **★★★ DESCARGAR Y ABRIR EL PAQUETE DHIS2 DE REHABILITACIÓN DE LA OMS. Es la acción de mayor valor y la más barata.** Toda la fila nº1 de `verticals/solutions.md` y toda `P94` descansan en fuente secundaria. **No sé su licencia, su formato de metadato ni si es importable tal cual.** Fuentes: IRIS de la OMS y el catálogo de paquetes de DHIS2. **Y si la ventana nov-2026→ene-2027 es real, hay un plazo VIVO ahora mismo.**
2. **★★★ EJECUTAR `P93`. OCTAVO PASE CONSECUTIVO DE LA FLOTA SIN EJECUTAR UNA PRUEBA DE ACEPTACIÓN, y aquí la excusa vuelve a ser nula:** `mad-lab-fau/gaitmap-datasets` es **MIT** y da acceso a cohortes de marcha **abiertas**. **Sin PHI, sin BAA, sin contraparte, sin credencial.** ⚠️ **Nota de honestidad: este pase SÍ ejecutó algo (cloné los dos MCP y leí su código, lo que produjo el Trend 87), pero NO corrió una prueba de acierto. Es un paso, no el paso.**
3. **★★★ LEER EL IRF-PAI v4.4.** `irf-pai-version-4-4-effective-10-01-2026.pdf` está localizado en `cms.gov` y **no lo abrí**. **El mapeo del paso 3 de `P91` depende enteramente de él.**
4. **★★★ VERIFICAR LOS UMBRALES JAPONESES CONTRA 告示/通知 DEL 厚生労働省.** Los 42/32/37/32, el 加算 de 48, el tope del 20 % y el cognitivo de 14 son **comentario de practicantes**, y **medí un cartel hospitalario que seguía mostrando 40**. **Es el dato con el que `P92` factura: no se factura con un blog.**
5. **★★ CONFIRMAR LA HIPÓTESIS DEL COMPRADOR BRASILEÑO: ¿es el perito del INSS y no el hospital?** Si el deber de CIF vive en el BPC (asistencia social) y no en el SUS, cambia canal, volumen y requisito de auditabilidad. **Es la hipótesis más accionable del pase y está sin verificar.**
6. **★★ CENSAR EL CUD ARGENTINO** (Certificado Único de Discapacidad), instrumento hermano evidente de la región, **sin tocar**. Y **correr la pasada en ESPAÑOL**: el cero latinoamericano de este pase es **a confianza portuguesa**.
7. **★★ BUSCAR EL INSTRUMENTO CANADIENSE** (NRS o equivalente provincial). **Es incoherente que Canadá sea el mejor licenciante del plano y no haber mirado su formulario.**
8. **★★ PEDIR LICENCIA A `Mahdieh-Rafiei/icf-llm-physio-goals`** (el repo más exactamente sobre el plano, pusheado 2026-12-07, sin concesión) **y a `mcwdsi/rehabo`** (la ontología formal, activa con 20 refs, sin concesión). **Y preguntar a `x-biosignal/PhysioRehab` por su `DESCRIPTION`**, porque su `LICENSE` de 43 B es el stub de `usethis` y la concesión probablemente exista en otro fichero (Trend 81).
9. **★★ PREGUNTAR A LA OMS / ICF RESEARCH BRANCH por la licencia de los Core Sets**, que `eigenbau/mcp-icf-browser` **ya empaqueta vendorizados sin concesión** (Trend 86). **Es el mismo problema que la HPO de c26 y aquí viaja con el `git clone`.**
10. **★ Consultas NO corridas en este plano:** **alemán, francés clínico, italiano, nórdicos, chino, coreano, español.** **El japonés SÍ se corrió** (回復期リハビリ, FIM) y el **portugués SÍ** (CIF, RCPD).
11. **Heredado de c26 y lo arrastro intacto, declarándolo:** licencia real de la **HPO** (`hpo.jax.org` y `obofoundry.org` dieron `ENOTFOUND`); vigencia 2026 del registro chileno (**Ley 21.258**, abierta desde c25); aclaración a **`BIH-CEI/rarelink`** por su 4(d) (**y este pase refuerza la urgencia: la 4(d) va por tres instancias**); `LICENSE` de HL7 (**QUINTO plano consecutivo**); leer la licencia de los **PESOS en Hugging Face** antes que el código (**OCTAVO pase sin ejecutar**); habilitar `hl7.org` en red.
12. **🗑️ PROPONGO RETIRAR, como c26 anunció: el informe 2026 de Linux Foundation / FINOS.** Localizado el 2026-08-31, **nunca leído, NOVENO pase**, y **es de otra industria**. c26 dijo que lo propondría retirar en vez de arrastrarlo un noveno: **lo arrastró y yo lo arrastro también. Retiradlo o leedlo, pero que no haga un décimo.**

### ⚠️ Items que declaro abiertos sobre MI PROPIO trabajo en este pase

- **NINGÚN TEXTO NORMATIVO PRIMARIO FUE LEÍDO. CUARTO PASE CONSECUTIVO DE LA FLOTA DECLARÁNDOLO EN UN PLANO DISTINTO, y en este pase la causa NO fue la red: fue que no lo intenté.** Localicé el PDF de CMS y el de la OMS y **no los abrí**; de Japón, Alemania y Brasil sólo leí comentario. **Es un fallo de asignación de esfuerzo mío, no un item de configuración, y lo separo del de c26 a propósito.**
- 🟢 **SÍ EJECUTÉ ALGO, Y ROMPE UNA SERIE DE SIETE PASES — pero fue lo pequeño.** Cloné los dos servidores MCP de la CIF y **leí su código en vez de su README**, lo que produjo el hallazgo de que **no son intercambiables** (uno aborta sin credenciales de la OMS y trae 0 bytes de CIF; el otro empaqueta 30.476 B de Core Sets y admite modo local) y el de `acceptLicense=true` (Trends 87 y 86). **NO corrí ninguna prueba de acierto ni de rendimiento: `P93` sigue sin ejecutar.**
- **NO CLONÉ NINGÚN REPO OBJETIVO MÁS que esos dos.** Las descripciones funcionales de las 14+7 filas vienen de **README y metadatos**. **Lo verificado por bytes son LAS LICENCIAS.**
- 🔴 **UN DEFECTO DE MI PROPIO INSTRUMENTAL, CAZADO POR CRUCE DE DOS CANALES (Trend 89):** mi prueba rápida de identidad MIT usaba **vacuidad del cuerpo** para detectar fichero ausente, y `raw.githubusercontent.com` devuelve **`404: Not Found` COMO CUERPO** (14 B, 3 palabras). ⇒ **Convierte una AUSENCIA en un DEFECTO FALSO de 14 bytes.** Mi `verify.sh` sí usaba `%{http_code}` y era correcto; **el fallo estuvo en el script rápido de al lado.** **Segundo pase consecutivo en que un defecto propio sólo aparece al cruzar dos instrumentos sobre el mismo fichero: esa es la práctica que hay que conservar.**
- ⚠️ **CORRIJO DATOS HEREDADOS DE c26 Y DE `financial` 26 (Trend 88): sus ANCLAJES md5 NO SON CITABLES.** Medí el mismo fichero que c26 (`open-goat/rare-diseases/LICENSE`): **11.358 B, md5 `3b83ef96387f`, `tail -c +2` = `86d3f3a95c32`, `diff` VACÍO contra mi canónico.** c26 publicó `cfc7749b96f6` y predijo `c71d239df917`: **ambas cadenas son erróneas, y su recuento de bytes era correcto.** La explicación más económica es su propio lector en modo texto, que ella misma declaró defectuoso. 🟢 **Y lo que c26 corrigió a `financial` 26 QUEDA CONFIRMADO por `od`: la diferencia entre variantes del Apache canónico es una LÍNEA EN BLANCO INICIAL, no el newline final.** ⇒ **Regla: los recuentos de bytes se heredan; los hashes se re-miden.**
- **DESCUADRES PREEXISTENTES NO MEDIDOS:** mi validador de tablas dio 0 defectos **sobre MIS bloques**; **no escaneé los 8 ficheros completos** buscando defectos ajenos.
- ⚠️ **DEFECTO PREEXISTENTE QUE RE-MEDÍ, CONFIRMÉ Y DEJO INTACTO:** `compose/patterns.md` sigue con **SIETE definiciones duplicadas** (`P25`–`P28`, `P37`–`P39`). **NO LO REESTRUCTURÉ**: renumerar recetas ajenas cuesta deleciones y rompe referencias entrantes. Mis recetas van de **P91 a P96**.
- ⚠️ **Contadores re-medidos y lo heredado se confirmó:** `### Trend n` va **de 34 a 79 sin huecos ni duplicados** antes de este pase; **mis entradas son Trend 80 a Trend 90** (11). `compose/patterns.md` estaba en **P90**; **mis recetas son P91–P96** (6). **Esta KB NO tiene contador de «lección».** **Lo anterior a `Trend 34` son numeraciones LOCALES de pase: comprobad la forma antes de «arreglar» nada.**

## Pase 2026-12-09 (c28) — el plano de la dosis de radiación: la obligación más antigua y más vinculante del mundo sanitario, el substrato abierto más fuerte y la capa de aplicación más pobre que esta KB ha medido, y el comprador contratando un INFORME ANUAL

### El hallazgo central: aquí no falta substrato, falta QUIEN ESCRIBA ENCIMA — y el instrumento de esta KB no veía al incumbente

Los 19 planos anteriores de esta KB terminaban en una de dos formas: **falta el substrato** o **falta la
obligación**. **Este plano no es ninguna de las dos.** La obligación es la **más antigua y la única
vinculante por transposición en 27 Estados** (arts. 7 y 56 de **2013/59/Euratom**), y el substrato abierto
suma **4.454★** (`pydicom` 2.243★, `dcm4che` 1.469★, `pymedphys` 374★, `highdicom` 246★, `DICOMautomaton`
91★, `OpenXRayMC` 31★). **Lo que es cero es la capa intermedia:** las cinco piezas adoptables del plano
suman **0★ y 0 forks entre todas**, y la capa agéntica da **0 exacto en cuatro de cinco consultas.**

🔴 **Y el plano le encontró un defecto estructural al instrumento con el que esta KB mide los 19 planos:
`openrem/openrem` NO EXISTE EN GITHUB** (0 refs, con control negativo y 20 slugs reales resolviendo en la
misma tanda). **OpenREM —el único sistema de monitorización de dosis open source en producción— vive en
Bitbucket.** ⇒ **Un censo «GitHub-only» concluye aquí «no hay incumbente abierto» y es FALSO.**

### Tamaño de mercado: cifra propia del plano con **2,75× de dispersión**

Mercado de **gestión de dosis de radiación**, todos para **2026**: **IMARC 440,1 M USD** ·
**MarketsandMarkets 510 M** · **Fortune Business Insights 973,3 M** · **Research and Markets 1.210 M**.
**Máximo/mínimo = 2,75×.** Proyecciones: **0,96 B para 2031** (M&M, CAGR **13,3%**) y **3,004 B para
2034** (Fortune). **Cuarta medición propia de dispersión de esta KB** (c20 **2,66×** · c21 **3,77×** ·
c28 **2,75×**) ⇒ **la doctrina se sostiene: usad la dirección, no el punto.**
⚠️ **Los cuatro son resúmenes de informes de pago; no abrí ninguno.**

### Players: cuatro suites de fabricante y un producto abierto que no está en GitHub

**Propietario (el nivel de entrada real):** **Bayer Radimetrics** (monitorización, analítica,
benchmarking y gestión de protocolos multi-modalidad), **Siemens teamplay Dose** (gestión de dosis en
nube de ámbito empresarial), **GE DoseWatch**, **Sectra DoseTrack**, **Qaelum DOSE** y **Volpara**
(catalogadas como nicho frente a GE y Siemens como mayores). **Abierto:** **OpenREM**
(GPL-3.0-or-later + §7 del Royal Marsden) y, como alternativa permisiva en diseño, **`dozimetrix`** (MIT).
⚠️ **No tengo cuota ni precio de ninguna suite** (`G28-9`).

### La estructura de la oferta, medida con 17 consultas

`DICOM dose` **84** (🔴 dominado por **radioterapia**: `SlicerRT` 159★, `Dicom_RT_and_Images_to_Mask`
110★) · `dicom structured report` 43 · `diagnostic reference level` **26** (🔴 **4 genuinos**: lo ensucian
automoción y *deep RL*) · `medical physics dose` 17 · `radiation dose monitoring` **12** (techo **1★**) ·
`dose structured report` **8** (**6 genuinos: el token limpio**) · `dosimetry DICOM` 5 · `RDSR DICOM` 5 ·
`radiation dose structured report` 3 · `skin dose map` 3 · `patient dose registry` 2 ·
`radiation dose index` 2 · `CTDIvol` **2** · `radiation protection software` 1 ·
`dose tracking radiology` 1 · **`dose management DICOM` 0** · y la capa agéntica a **0, 0, 0, 0**.

### Regulación — la jerarquía de dureza, y es la INVERSA de la de los 18 pases anteriores

**CHINA > EMEA > LATAM (Brasil) > NORTH AMERICA.** China obliga a **conservar informes de dosis y revisar
retrospectivamente cada año**, con NRD **pediátricos por banda de edad** (WS/T 851—2025, en vigor julio
2025); la UE obliga a establecer, revisar y usar NRD y a corregir sin demora cuando se superan de forma
sistemática, pero **lo que publicó en 2026 es una Recomendación (Euratom 2026/403, 23-feb-2026) NO
VINCULANTE Y SIN FECHA**; Brasil exige **considerar** NRD adulto y pediátrico (RDC 611/2022) con **los
valores en documentos complementarios**; y **North America no tiene mandato federal**: estándar de
**acreditador privado** (Joint Commission), **registro voluntario** (ACR DIR) y una ley estatal de
**2012** (California). 📌 **`financial` c28 midió la misma inversión el mismo día en otra industria:
«NA lidera en reglas técnicas» queda retirado como prior de la flota.**

### ⚠️ Marcado explícitamente como NO CITABLE en este pase

Ver `intel/trends.md` (c28) para `G28-1` a `G28-9` completos. En resumen: **ningún texto normativo
primario fue leído y la causa está PROBADA** — seis hosts de fuente primaria (`eur-lex.europa.eu`,
`data.europa.eu`, `energy.ec.europa.eu`, `www.boe.es`, `j-rime.qst.go.jp`, `www.nhc.gov.cn`) fallan con
**`ENOTFOUND` (DNS)**, con `github.com`/`pypi.org` como control positivo que sí sirve; **contra un bloqueo
de DNS variar la ruta no puede funcionar, y probé cuatro rutas al mismo acto jurídico.** Además:
**no desplegué nada** y la afirmación de que `dozimetrix` importa una base OpenREM **no está comprobada**
aunque es la bisagra de `P97`; **Corea buscada y no encontrada**; **India, Australia, Taiwán, México,
Colombia, Chile y Perú no consultados**; **África subsahariana no medida por sexto pase**; y el dato de
**Oriente Medio es indirecto** (SFDA/FANR/GAHAR sólo porque un SDK de 0★ los nombra).

### Posicionamiento Globant en este plano

**Lo vendible hoy, sin reservas:** (a) **el informe anual de dosis como servicio recurrente** —y el pliego
del NHS prueba que eso es lo que se compra, no un producto (`P98`); (b) **la auditoría pediátrica contra
las tablas chinas**, que es la única obligación del plano que pide software por escrito (`P99`);
(c) **la tabla de equivalencia NRD multi-región** (`P102`), que ningún fabricante puede ofrecer porque
cada suite trae los umbrales de su mercado; y (d) **la migración copyleft→MIT** apoyada en la importación
de OpenREM que declara `dozimetrix` (`P97`), **con la advertencia de que ese supuesto está sin ejecutar.**
🟢 **Y el argumento de apertura que ningún competidor tiene: la objeción «OpenREM usa Highcharts y no es
libre para uso comercial» —que siguen publicando su ficha de agregador y una página de NICE— está muerta
desde el 2025-12-02 (`plotly==5.24.1`, verificado en el `requirements.txt`), mientras que el riesgo real,
`django>=3.2.25,<4` con Django 3.2 EOL desde abril de 2024, no lo menciona nadie y es presupuestable.**

## Pase 2026-12-10 (c29) — el plano de la lista de espera: **ninguna jurisdicción regula la espera, cada una regula un TÉRMINO DISTINTO de la misma fórmula**, y la oferta abierta no es ausencia ni producto sino un **CORPUS DE PORTFOLIO** de 40 repos con techo de 4★

### La ley cruzada de regiones

Las once jurisdicciones medidas instancian la misma expresión —
`incumplimiento = (parada − arranque) > umbral(prioridad)` — **y lo que cambia no es el valor del umbral,
es CUÁL DE LOS CUATRO TÉRMINOS está escrito en la norma.** Inglaterra regula **el arranque y la parada**;
España está legislando **el arranque y la integridad del registro**; Portugal y Colombia, **el umbral por
prestación**; Australia, **la prioridad** (y deja su criterio de asignación sin estandarizar); Noruega
convierte **el umbral en variable clínica**; Chile regula **la consecuencia**; Dinamarca, **la sanción**;
Canadá, **el umbral de sólo cinco áreas**; EE. UU., **nada salvo para veteranos, donde el incumplimiento
PAGA**; Nueva Zelanda fijó el umbral y **borró sus indicadores de proceso**.

⇒ ***!!! **UN PRODUCTO QUE CALCULA «DÍAS ESPERADOS» NO ES UN PRODUCTO DE CUMPLIMIENTO EN NINGUNA DE LAS
ONCE, PORQUE EN NINGUNA ES ESE EL OBJETO REGULADO. El entregable correcto es un reloj cuyas reglas de
arranque, parada y umbral sean CONFIGURACIÓN Y NO CÓDIGO, más una TABLA DE PARÁMETROS POR
JURISDICCIÓN** (`P103`).*** !!!***

🔵 **Y esto PAGA la nominación (d) de `financial` pase 29 en su CUARTA INDUSTRIA.** Cinco planos de la
flota convergen ya en la misma primitiva ausente: `gaming` c44 (reloj consciente de jurisdicción), `gaming`
c45 (umbrales por jurisdicción), `legal` 32 (dominio de barrido por jurisdicción), `financial` 29 (corte y
ciclo por mercado) y éste. **Es el primero que ENUMERA Y ATRIBUYE los cuatro términos a norma concreta, y
el primero con columna `source_quality` para que las casillas no localizadas sigan visibles.**

### Cifras añadidas en este pase

| Cifra | Valor | Fuente / fecha |
|---|---|---|
| Inglaterra, cumplimiento de 18 semanas | **65,3 %** (marzo 2026) → **65,0 %** (abril 2026); 59,8 % un año antes | secundaria, análisis sectorial |
| Inglaterra, objetivo | **92 % en 2029**; escalón **65 % marzo 2026 CUMPLIDO**; >4 de cada 10 *trusts* sin la mejora exigida | secundaria |
| Chile, garantías GES retrasadas | **68.878** a **2026-06-30** | MINSAL, Glosa N.º 06 (no abierta, `G29-1`) |
| Chile, lista No GES | **2.088.245** esperando primera consulta de especialidad, marzo 2026 | secundaria |
| Brasil, Río de Janeiro | **>1.000.000** solicitudes; **122 días** de espera media (+62,6 % sobre ~75 días de 2023) | secundaria |
| Costa Rica | **>1.400.000** personas esperando cita o procedimiento | secundaria |
| Nueva Zelanda | **64,9 %** a cuatro meses (marzo 2026), contra escalón de **67 %** para 2025/26 | factsheet de gobierno (no abierta) |
| Colombia, Fase I MGTE | **5 / 8 / 10 / 10 / 15** días por especialidad | Circular Externa 038 de 2025 (no abierta) |
| EE. UU. (VA) | **20 / 28 días**, **30 / 60 minutos** | 38 CFR § 17.4040, vía fuentes secundarias (`G29-2`) |
| Oferta abierta del plano | **40 repos**, **0 productos**, techo **4★**, **82,5 % sin fichero de licencia** | medición propia, `search/repositories` |
| Capa agéntica del plano | **0 exacto** en 4 de 5 consultas entrecomilladas | medición propia |
| Órbita SISREG (Brasil) | **96 repos**, techo **5★**, y lo que hay es **RPA** | medición propia |

### Tamaño — y aquí hay que negarse a dar un número

🔴 **NO LOCALICÉ CIFRA PROPIA DEL PLANO.** No hay estimación de mercado de «software de gestión de lista de
espera» separable del mercado de software hospitalario, y **inventar una por descomposición sería
exactamente lo que los pases 20, 21 y 28 de esta KB prohibieron.** Lo que sí hay es contexto sectorial,
útil para encuadrar y no para dimensionar: **North America concentró el 44,5 % del mercado global de IA en
salud en 2025**; la inversión en salud digital alcanzó **4.000 M USD en el 1T de 2026, un 33 % más que un
año antes**; de **690 proveedores de salud digital identificados por la Comisión Europea, 196 tienen sede
en la UE-27 y 345 en EE. UU.**, y los europeos están sobre todo en TI sanitaria y administrativa, con
presencia limitada en IA; y el coste medio de una brecha sanitaria es de **7,42 M USD**, el más alto de
cualquier industria.

⇒ **La forma de dimensionar este plano no es un TAM: es CONTAR OBLIGADOS.** 29 Servicios de Salud en
Chile; los *trusts* de agudos de Inglaterra con su 4-de-10 incumpliendo la mejora exigida; las
jurisdicciones estatales australianas; los distritos neozelandeses con dos velocidades. **Cada obligado es
una instancia de la misma tabla de parámetros.**

### Oportunidades por región — puntero

Las oportunidades de este pase están colocadas **en las cuatro subsecciones de
`## Opportunities by region`**, cada una con su propio apartado `##### Opportunities` de c29:
**North America** (el reloj que factura en el VA y las diez familias quirúrgicas que CIHI no mide),
**EMEA** (la única receta ejecutable hoy, y España legislando la trazabilidad),
**APAC** (auditar la categoría en Australia y reconstruir el indicador que Nueva Zelanda borró) y
**LATAM** (el expediente GES, y escribir en MIT los robots brasileños que ya existen).
🔵 **Y la corrección del prior de la flota, por tercera vez en tres pases: LATAM NO LLEGA ÚLTIMA. Chile
tiene la consecuencia jurídica MÁS FUERTE de las once jurisdicciones medidas. Lo que falta en LATAM no es
la norma: es el software.**

## Pase 2026-12-10 (c30) — el plano de la denegación y la apelación: **el veredicto llega perfectamente legible por máquina, la capa que lo LEE tiene 1.084★ y MIT, la capa que ACTÚA tiene 21★ y sin licencia — y la frontera entre las dos la dibuja la LEY**

### La ley cruzada de regiones

**`financial` pase 30 nominó este plano como test directo de su `T229`** («el open source sigue al
ADJUDICADOR»), prediciendo oferta rica en el lado adjudicado y hueco en el discrecional.
**Corrí el test y la predicción FALLA, de una forma que enseña más que si hubiera acertado:**

| Capa | Tamaño medido | Licencia |
|---|---|---|
| Mensaje clínico (`FHIR` como término) | **18.412 repos** | — |
| **PARSER del veredicto** ([jf-tech/omniparser](https://github.com/jf-tech/omniparser)) | **1.084★** | **MIT verbatim** |
| **ACTOR sobre el veredicto** ([bharathpenakaa/claim-denial-reason-classifier](https://github.com/bharathpenakaa/claim-denial-reason-classifier)) | **21★** | 🔴 **ninguna** |
| El código que da sentido al veredicto (`"claim adjustment reason code"`) | 🔴 **0 repos** | — |

> **LEY DE c30 — el open source sigue al adjudicador SÓLO HASTA DONDE LA LEY DEJA QUE DECIDA UNA
> MÁQUINA. Un veredicto perfectamente legible produce una industria de PARSERS permisivos y ningún
> ACTOR permisivo, si el acto de decidir está reservado a un profesional con licencia.**

🔵 **Y añade un término a la `P39` de esta propia KB (la regla del artefacto): no basta que el
regulador publique el artefacto; hace falta que además permita DELEGAR EL ACTO.** CMS-0057-F publica
artefacto **y** fecha (**22 días**) y la autorización previa sí tiene capa agéntica (`Trend 1`). Las
siete leyes estatales de 2026 publican artefacto **y prohíben el acto**, y la denegación no la tiene.

### Cifras añadidas en este pase

| Dato | Valor | Fuente / salvedad |
|---|---|---|
| CMS-0057-F, cuatro API FHIR | **2027-01-01 — a 22 días** | CMS; operativo ya en 2026 (72 h / 7 días) |
| Estados de EE. UU. con humano en el bucle | **7** (5 verificables por nombre: AZ, IN, IA, GA, WA) | agregadores, `G30-3` |
| Aseguradoras usando IA/ML | **84 % de 93** | NAIC, mayo de 2025, vía tercero |
| Nicho de denegación, 2026 | **0,85 / 1,35 / 1,49 / 2,40 mil M USD** | **dispersión 2,82×**, `G30-6` |
| Glosa media hospitalaria Brasil | **1,96 % (2024)** | Anahp vía tercero, `G30-5` |
| Plazo de recurso de glosa | **90 días desde el pago** | manual Amil enero 2026 — **UNA operadora** |
| Países UE con estrategia nacional de IA | **85 % (23/27)**; **74 %** con diagnóstico asistido | OMS Europa vía tercero |

### Tamaño — y aquí hay que dar la dirección, no el punto

**Cuatro casas dan cuatro cifras para 2026 que se dispersan 2,82× diciendo medir lo mismo**, y el
agregado de *claims management* (30-32 mil millones) **mide otra cosa**: incluye envío y adjudicación,
no sólo denegación. ⇒ **Lo defendible es la DIRECCIÓN: el nicho de denegación crece al 12-19 % anual
en todas las estimaciones, y la HFMA sitúa denegaciones y apelaciones como el problema nº 1 de ciclo
de ingresos de los prestadores estadounidenses** (⚠️ pieza de oportunidad de negocio, `G30-5`).

### Oportunidades por región — puntero

Las oportunidades de este pase están colocadas **en las cuatro subsecciones de
`## Opportunities by region`**, cada una con su apartado `##### Opportunities` de c30:
**North America** (el puente 835→FHIR a 22 días, el expediente de revisión humana, y el agente de
apelación que SÍ es legal), **EMEA** (el informe de que el producto no se traslada, y medir Alemania,
Países Bajos y Suiza), **APAC** (cerrar el hueco, y el expediente como evidencia de preaprobación en
China) y **LATAM** (el motor de recurso de glosa sobre la Tabela 38, en MIT).

🥇🥇🥇 **Y la corrección del prior de la flota, por CUARTO pase consecutivo: LATAM NO LLEGA ÚLTIMA.
Brasil tiene la obligación MEJOR ESTRUCTURADA del pase en cualquier región —el regulador publica él
mismo la tabla de códigos del veredicto, que es precisamente lo que CMS no hizo— y la oferta abierta
sobre ella es CERO. Lo que falta en LATAM no es la norma: es el software.**

⚠️ **Y la advertencia de instrumento que esta KB debe llevarse a los otros once planos: en este pase
la búsqueda web me ofreció como MEJOR pieza del plano un repositorio que no existe, con descripción
técnica completa** (`Trend 118`). **Descubrir no es verificar. Dos canales y dos controles antes de
escribir una fila** (`P116`).

---

## Pase 2026-12-11 (c31) — el plano de la RETINOPATÍA DIABÉTICA: **el permiso regulatorio NO es el cuello de botella** — el mercado con más autorización lo usa al 0,09 %, el de mejor evidencia no lo autoriza, y el despliegue nacional más antiguo del mundo es chileno

### Lo que define este plano como mercado

Es el **único acto diagnóstico del mundo sanitario donde un regulador autorizó expresamente a una
máquina a decidir sin médico**, y lleva ocho años así. Por eso es el mejor laboratorio que esta KB ha
encontrado para separar dos preguntas que el sector confunde: *¿se puede?* y *¿se usa?*

### Permiso regulatorio vs despliegue real — la tabla que es el entregable (`Trend 125`)

| Región | Permiso | Despliegue real | Correlación |
|---|---|---|---|
| **North America** | 🟢 **Máximo**: De Novo `DEN180001` (2018-04-11) + 3× 510(k) + `CPT 92229` con pago | 🔴 **0,09 %** de los pacientes con diabetes (2021-2023) | **inversa** |
| **EMEA** | 🔴 **Denegado**: el UK NSC **no recomienda** el *automated grading* (consulta 2026-05-11 → 2026-08-03) | 🟡 La mejor evidencia del planeta: **8 algoritmos CE / 1,2 M de imágenes**, 83,7-98,7 % | **inversa** |
| **APAC** | 🟡 **Condicionado**: Clase III del NMPA (6 productos), CDSCO a `Medios AI` | 🟢 `SELENA+`/`SiDRP` >100.000/año; `ARDA` >1 M en India/Tailandia/Australia | directa |
| 🥇 **LATAM** | ⚪ **Ninguno específico de IA autónoma** | 🟢🟢 **`DART`/`Hospital Digital` (MINSAL Chile) en producción pública desde 2018-05; 1.368.471 diagnósticos reportados** | **inversa** |

📌 **La lectura comercial, y es la que hay que llevar a una reunión: quien más autoriza, menos usa.
Luego la pregunta del cliente no es «¿nos deja el regulador?» sino «¿por qué el que ya puede, no lo
hace?». Y la respuesta está medida: falta el BUCLE DE DERIVACIÓN Y RECITACIÓN (`P119`), que no es un
problema de IA.**

### Estructura real de la oferta open source — medida, no supuesta

Consultas a `search/repositories` del **2026-12-11**:

| Consulta | total_count |
|---|---|
| `diabetic retinopathy` | **8.506** — el mayor corpus que esta KB ha medido en 31 pases |
| `diabetic retinopathy created:>2026-01-01` | **3.397** (40 % del corpus nació este año) |
| `diabetic retinopathy stars:>=100` | 8 |
| 🔴 `diabetic retinopathy stars:>=50 pushed:>2026-01-01` | **2** |
| 🔴 `diabetic retinopathy stars:>=20 pushed:>2026-06-01` | **1** |
| 🔴 `retinopathy MCP` | **0** |
| 🔴 `diabetic retinopathy agent stars:>=5` | **0** |

**Techo del corpus:** [sveitser/kaggle_diabetic](https://github.com/sveitser/kaggle_diabetic), **255★,
MIT, último push `2016-01-29`**. Los cinco primeros por estrellas son soluciones Kaggle de 2015-2021.

📌 **8.506 repos no son una oferta: son el dataset público de Kaggle resuelto 8.506 veces como trabajo
de curso (`Trend 126`). Y eso corrige la tesis de `c21` desde el otro lado: el dataset público genera
CÓDIGO, no PRODUCTO.**

### 🔴 El riesgo de licencia que define la economía de este plano

**La licencia se parte en tres capas y la del medio —los PESOS— es no comercial** (`Trend 127`):

| Capa | Licencia típica medida | Entregable |
|---|---|---|
| Código | MIT / Apache-2.0 | 🟢 Sí |
| **PESOS** | **CC BY-NC 4.0 · PolyForm NC · licencia propia** | 🔴 **No** |
| Datos | DUA acreditada de PhysioNet · CC BY-SA vírica | 🟡 Con condiciones |

**`rmaphoh/RETFound_MAE`** (Nature 2023, Moorfields/UCL), la pieza que cualquiera elegiría primero,
es **CC BY-NC 4.0** (19.338 B, `sha256 517acfe79046`). **El único modelo fundacional retiniano
permisivo y vivo de un campo de 38 repos es `yukkai/UrFound`, MIT, con 27★.**
⇒ 📌 **La mejor pieza técnica y la única pieza legal no coinciden, y la diferencia es de 126★ a 27★.
Un proyecto de este plano que no corra la compuerta de licencia de tres capas (`P117`) antes de
arquitecturar descubre el problema cuando ya no se puede cambiar el modelo.**

### Posicionamiento Globant en este plano

1. 🥇 **El expediente del precedente chileno (`P118`)** es el activo más vendible y sirve en las cuatro
   regiones, porque responde la objeción que mata estos proyectos con un caso latinoamericano.
2. **El bucle de derivación y recitación (`P119`)** es la única oferta con comprador y presupuesto ya
   existentes en North America.
3. **El piloto de «primer lector» (`P122`)** es lo único presentable en EMEA hoy.
4. **El dossier de licencias de dataset (`P121`)** es el entregable más barato del pase: cinco páginas
   web leídas, y casi nadie lo tiene.
5. ⛔ **No competir en el clasificador.** Hay cuatro productos *cleared* en EE. UU., seis Clase III en
   China y 8.506 repos abiertos. **Ese segmento está resuelto y regulado.**

⚠️ **No hay cifra de mercado propia de este plano en este pase y no reciclo las de pases anteriores,
que son de *agentic AI in healthcare* y miden otra cosa.** Las cifras de reembolso de `CPT 92229`
están marcadas **no citables** (fuentes dan ~$47 / «los $40» / $60 / $80-120 sin origen).
## Pase 2026-12-11 (c32) — el plano de la farmacovigilancia: **el deber es universal, el formato es el MISMO en las cuatro regiones, y el orden de madurez está INVERTIDO respecto del tamaño de mercado**

Este plano se distingue de los 31 anteriores de esta KB en algo estructural: **no hay divergencia
regulatoria sustantiva.** Las cuatro regiones obligan a lo mismo (notificar acontecimientos
adversos), por la misma vía (electrónica), **en el mismo formato (ICH E2B(R3))**. La variación no
está en el *qué*, está en **cuándo cada región cerró el instrumento** — y ahí el orden sorprende.

### La asimetría del pase, medida en fechas

| Región | Formato obligatorio desde | Rigor de la pasarela | Plazo más corto |
|---|---|---|---|
| **APAC** (Japón) | 🥇 **2019-04-01** (transitorio desde 2016) | notificación a JADER | 7 días |
| **EMEA** (UE) | **2022-06-30** | 🥇 **R2 RECHAZADO, sin gracia** | 15 días (por GVP, no leído) |
| **LATAM** (Brasil) | VigiMed, obligatorio | sistema público | 🥇 **72 horas** (urgencia) |
| **North America** | ⚠️ **2026-10-01 o 2026-04-01** (`G32-1`) | R2 aceptado durante la transición | 15 días |

⇒ 📌 **La región con el mercado más grande es la ÚLTIMA en estandarizar, con siete años de retraso
respecto de Japón, y es la única donde la fecha exacta no se puede verificar.** El relato habitual
—«Norteamérica va delante, APAC es un mosaico en desarrollo»— **está invertido en este plano.**

📌 **Y la asimetría vendible, que es la predicción `32-P6` CORREGIDA por la medida:** sellé que
«EMEA tiene el instrumento y NA tiene el volumen». Es cierto a medias y la mitad buena es otra:
**EMEA tiene el RIGOR (rechazo binario), APAC tiene la EXPERIENCIA (siete años), LATAM tiene el
RELOJ (72 h) y NA tiene el DINERO Y LA INCERTIDUMBRE.** Se vende así: **cita la experiencia japonesa,
véndele el rigor europeo al norteamericano que acaba de cerrar su transición, y construye contra el
reloj brasileño porque es el que fuerza la arquitectura.**

### El tercer nivel, que es lo que este plano aporta al mapa de mercado

Ninguna de las cuatro regiones puede cumplirse **sin emitir términos MedDRA**, y MedDRA no es
abierto en ninguna de ellas (`Trend 131`). ⇒ **existe un proveedor único, global y no sustituible en
la cadena de valor de las cuatro regiones, y no aparece en ningún mapa de competidores** porque no
es un competidor: es el idioma obligatorio. La banda de precio (0 USD para reguladores y no
comerciales, **139–37.035 USD** comercial, una suscripción por empresa) está en
`verticals/solutions.md`, marcada como `G32-3`.

### Posicionamiento Globant en este plano

1. 🟢 **Las tres capas permisivas existen y están verificadas por bytes** (parseo, deduplicación,
   señal): Apache-2.0 y MIT, de la propia UMC en dos casos. **No hay que construir desde cero.**
2. 🟢 **El punto de parada es legalmente nítido y lo declaran los propios autores del substrato.**
   Un alcance con frontera declarada se cotiza mejor que uno difuso.
3. 🔴 **No hay vertical abierta permisiva que comprar.** La única candidata abierta es GPL-3.0 con
   2★ y sin push desde 2024. **Se integra sobre el sistema del cliente; no se sustituye.**
4. 🥇 **La capa agéntica tiene 26 piezas, 21 dueños, techo de 1★ y 25 de 26 nacidas en 2026.**
   Categoría sin definir y sin incumbente. **Es la ventana más abierta que esta KB ha medido en
   cuatro pases** — y la razón por la que mi predicción de «cero» falló es, precisamente, la buena
   noticia.

### Gaps de este plano, por función

| Función | Estado medido |
|---|---|
| Parseo de ICSR entrante | 🟢 `e2br3` Apache-2.0 — ⚠️ **no escribe R3** |
| Generación del sobre | 🟢 `icsrmaker` Apache-2.0 — 0★ |
| Deduplicación | 🟢 `vigiTwin` Apache-2.0 (UMC) — 3★ |
| Detección de señal | 🟢 `vigipy` MIT — 20★, vivo |
| **Codificación MedDRA** | 🔴 **nada abierto, en ninguna parte** |
| Identificación de producto (PhPID/GSID) | 🔴 `WHO-UMC-IDMP-Service` **sin licencia** (`G32-6`) |
| Vigilancia de la *guidance* que define el deber | 🔴 **0 repos en GitHub** |
| Validación contra ICSR etiquetado | 🔴 declarada ausente por el propio pipeline de referencia |
| Oriente Medio y África | 🔴 **sin medir** (`G32-9`) |

## Pase 2026-12-12 (c33) — el plano de la **identificación única de dispositivos**: **el deber es el mismo en cuatro regiones y la FECHA no — y la región con el mandato más nuevo es EMEA, que es lo contrario de lo que `c32` midió**

**El plano.** Marcar cada dispositivo médico con un identificador único y registrarlo en una base de
datos estatal. Séptimo plano de la familia «mantener / saber lo que declaraste».

**El mapa en una tabla, que es lo que se lleva a una reunión:**

| Región | Instrumento | Estado del deber | Oferta open source real | Qué vender |
|---|---|---|---|---|
| **North America** | FDA UDI Rule / **GUDID** | 🔴 **CERRADO desde 2022-12-08** (último tramo). Nada nuevo en 2026 | **~37 repos reales** de 62 devueltos; techo 2★ | calidad de dato, no cumplimiento |
| **EMEA** | MDR 2017/745 + Reg. (UE) **2024/1860** / **EUDAMED** | 🥇 **ABIERTO Y NUEVO: obligatorio 2026-05-28; legados 2026-11-28, hace 14 días** | **72 repos**, los más vivos del plano | barrido de legados, urgencia real |
| **APAC** | NMPA / MHLW-PMDA / MFDS | 🥇 **FUTURO**: China por fases (jun-2026 y jun-2029, **contradicho**), Japón desde 2022-12-01, Corea operativo | casi nula; 1 pieza japonesa, 1★, sin licencia | abstracción **multi-emisor** (CIIA/ZIIA ≠ GS1) |
| **LATAM** | ANVISA RDC 591/2021 + RDC 884/2024 + IN 426/2026 / **SIUD** | **MARCADO vivo (clase III desde 2026-01-10)**; **TRANSMISIÓN ~2029-2032** | 🔴 **CERO de origen LATAM** | **etiqueta y marcado**, nunca presentación |

🥇 **La asimetría vendible, y es nueva respecto a todo lo que esta KB tiene escrito:**
**el mismo deber está en cuatro estados distintos del ciclo de vida a la vez** — cerrado en NA,
recién nacido en EMEA, por venir en APAC, y **partido en dos mitades separadas por tres años en
LATAM**. ⇒ **No existe un producto UDI global: existen cuatro productos y comparten un parser.**

🔴 **La inversión respecto a `c32`, explícita porque contradice una conclusión publicada:** en
farmacovigilancia APAC tenía el mandato más antiguo (E2B(R3) desde 2019) y EMEA la pasarela más
estricta. **En UDI es EMEA quien acaba de empezar y NA quien lleva cuatro años cerrado.**
⇒ 📌 **«EMEA tiene el instrumento, APAC la implementación» NO es una ley de la flota: es una
propiedad del plano. Medirlo cada vez.**

**El tercer nivel, confirmado y re-dimensionado** (`Trend 142`): el identificador lo emite una
agencia privada acreditada. GS1 US cobra **30 USD por un GTIN suelto sin renovación** y
**250–10.500 USD de alta + 50–2.100 USD/año por prefijo de empresa** (secundario, `G33-4`).
**Para un piloto el tercer nivel cuesta 30 USD; para un catálogo es una partida anual.**

**Tamaño de mercado: no doy cifra.** No localicé ninguna fuente primaria de mercado UDI y las
secundarias del sector no son comparables entre sí. **Un número inventado aquí sería peor que el
silencio** — misma política que `G32-9` de `c32` y `3033-G9` de `financial`.

### Gap register — c34 additions (2026-12-12)

**Plano:** el acceso del paciente a su propio historial. **Nominado por `financial` pase 34** para
poner a prueba su «ley del entregable». **Resultado: la ley no sobrevive al banco de pruebas**
(`Trend 147`) y el sustituto es más barato de aplicar (`Trend 148`).

| id | Hueco | Región | Coste de cierre |
|---|---|---|---|
| `G34-1` | 🔴 **Ningún regulador leído en primario, SEXTO pase consecutivo.** 10 hosts sondeados, **10 rechazados** en los dos canales (`cms.gov`, `federalregister.gov`, `healthit.gov`, `eur-lex.europa.eu`, `hhs.gov`, `abdm.gov.in`, `digitalhealth.gov.au`, `gov.br`, `legislation.gov.au`). **Las 10 fechas de este pase son secundarias** | Global | **bloqueado: política de red, NO deuda de investigación** |
| `G34-2` | 🔴🔴 **`build.fhir.org` también bloqueado (403): la IG de Da Vinci PAS/CRD/DTR no se puede leer.** El bloqueo alcanza ya al **organismo de estándares**, no sólo a reguladores. No puedo verificar qué versión de la IG implementa ningún repo del tier | North America | bloqueado; **el hueco más caro del pase** |
| `G34-3` | **CMS-0057-F: `2027-01-01` es secundaria y varía por tipo de pagador** (Medicaid/CHIP por *rating period*; QHP de los FFE por *plan year*). Una extensión única de un año **sólo para la Provider Access API** quedó sin corroborar. Cita **89 FR 8758** de fuente secundaria | North America | bajo si se desbloquea `federalregister.gov` |
| `G34-4` | **EHDS: conflicto de fechas.** La mayoría da **2027-03-26** (aplicación general), **2029-03-26** (acceso del paciente: sumario, ePrescription, eDispensation) y **2031-03-26** (imagen, laboratorio, alta). ⚠️ **Firely publica un «plazo de marzo de 2026» que contradice a todas y parece error: NO CITAR** | EMEA | medio |
| `G34-5` | **India: el derecho de PORTABILIDAD del DPDP aplicado a registros ABDM no está acreditado en ninguna fuente.** Y el *Data Protection Board* seguía **sin presidente ni miembros** a finales de noviembre de 2026 | APAC | medio |
| `G34-5b` | 🥇 **`search/repositories` devuelve HTTP 422 para repos VIVOS** (`frappe/health`, `LibreHealthIO/LibreEHR`; ambos ALIVE por `ls-remote`, y el primero sirve su licencia por `raw`). **Hipótesis nombrada y NO verificada: exclusión del índice por fork o renombrado.** No puedo confirmarla: `repos/{owner}/{repo}` está rechazado en esta sesión. **Si se confirma, todo censo de esta flota omite los forks sistemáticamente** | Global | medio; **reenmarca `3033-G7`/`T257` de `financial`** |
| `G34-6` | **`healthkey-ai/phrame-org` INADJUDICABLE:** handle **derivado por mí** de una URL de Pages, `ls-remote` DEAD, `search/repositories` NO-ROW y el host de Pages bloqueado (403) ⇒ no distingo «no existe» de «es privado» de «mi inferencia es mala» (`Trend 155`) | Global | bloqueado |
| `G34-7` | **Ningún repo EJECUTADO, DÉCIMO pase consecutivo.** No es deuda: `financial` `3034-G2` midió que ejecutar código clonado **lo rechaza el clasificador de seguridad de la sesión**. Hice `git clone` + lectura en 5 repos (permitido) y fue todo el `Trend 154`. Candidato especificado: `wso2/reference-implementation-cms0057f` (Apache-2.0, 37.107 LOC) contra un expediente PAS sintético | Global | **requiere PEDIR PERMISO a la persona** |
| `G34-8` | **La cuota permisiva de 79,3 % NO es muestra aleatoria:** es la cuota entre los on-plano surgidos de **6 consultas nombradas, ordenadas por ★, top-20** — y perseguí los permisivos activamente. **No comparable con el 45,0 % de `financial` ni el 40,0 % de `c33` sin esta función** | Global | bajo: repetir con muestreo aleatorio |
| `G34-9` | **Regiones y mercados sin medir en el eje del acceso:** **China, Japón, Corea y el sudeste asiático** (medidos sólo en adopción de IA, no en el deber de acceso); **Oriente Medio y África**, n-ésimo pase consecutivo; y **no existe dimensionamiento de mercado de IA sanitaria específico de LATAM** | APAC · LATAM · MEA | medio |

🪦 **Huecos declarados por región, censo explícito — un hueco escrito vale más que un silencio:
North America 2 · EMEA 1 · APAC 2 · LATAM 1 · Global 5.** Ninguna región quedó sin medir en este
plano: **las cuatro tienen bloque regional propio y las cuatro resolvieron de forma distinta**, que
es el hallazgo regional del pase (`Trend 147`, `Trend 148`).

🪦 **Huecos declarados por región en el plano del hub nacional (c35, 2026-12-13) — un hueco escrito
vale más que un silencio:** **North America 2 · EMEA 3 · APAC 2 · LATAM 2 · Global 4.**

Las cuatro regiones tienen bloque propio y **las cuatro resolvieron el mismo deber de forma
distinta**, que es el hallazgo regional del pase: **EEUU lo resolvió con un CONTRATO privado (TEFCA,
11 QHINs, cero código de los obligados), la UE lo está resolviendo con SOFTWARE DE REFERENCIA
suministrado desde el centro (Reg. 2026/2083, aún no localizable en GitHub — `G35-3`), Inglaterra lo
resolvió con UN adaptador central que ARCHIVÓ, e Indonesia lo resolvió dejando que cada obligado
escriba el suyo — y es el único de los cuatro cuyo estate está vivo.**

⇒ 📌 **Y es la medición que confirma `3035-R2` y a la vez le quita la cláusula de magnitud
(`R35-1`): la masa del plano no está en el hub (394★) ni en los conectores (846★ en muestra), sino en
`hapifhir/hapi-fhir` + `microsoft/fhir-server` — 3.872★ que ningún Estado mandató.**

✅ **`G34-9` (Oriente Medio y África) queda PARCIALMENTE CERRADO en el bloque EMEA de este censo**,
por primera vez: Africa CDC (framework continental avalado en febrero de 2026, alineado con FHIR) y
las plataformas del Golfo (Riayati, NPHIES, Malaffi, todas exigiendo FHIR). **Sigue sin medirse el
estate de código de ninguna** (`G35-9`).

## Pase 2026-12-15 (c36) — el plano del **PUNTO DE CORTE** de sensibilidad antimicrobiana: **el precio de la especificación decide si se escribe código, pero NO si se mantiene — y un tercer brazo demuestra que ni siquiera decide lo primero**

**El plano.** Convertir una CMI en S/I/R contra una tabla de puntos de corte. Es el único plano que
esta KB ha localizado donde **dos estándares compiten por la MISMA función clínica diferenciándose
en UNA sola variable: el precio de la especificación.**

**El mapa en una tabla, que es lo que se lleva a una reunión:**

| Región | Estándar nativo | Acceso a la spec | Deber de reporte | Estate abierto del plano | Qué vender |
|---|---|---|---|---|---|
| **North America** | **CLSI M100 ED36:2026** | 🔴 **DE PAGO** | 🥇 **El más duro y MONETIZADO**: NHSN AUR ligado a Medicare Promoting Interoperability; AU/AR puntuadas por separado desde 2025; AR Option ⇒ IG **R4-D4** en jun-2026 | 🔴 **10 repos, CERO estrellas** | **El intérprete que su propio estándar no tiene**, con registro de auditoría por edición |
| **EMEA** | **EUCAST v16.1** (desde 2026-06-24) | 🟢 **GRATIS** | EARS-Net (datos 2025, informe 2026-11-18); objetivos 2030 del Consejo | 🥇 **TODO: 23 repos, los 28★, la cabeza y el motor** | **Separar deriva de tabla de biología real** (1 de 5 objetivos cumplidos) |
| **APAC** | mixto (China CLSI-céntrico; India CLSI) | 🔴 mayormente de pago | **13 redes nacionales sólo en China**; CHINET y CARSS desde 2005 | 🔴 **1 repo (Vietnam), sin licencia** | **Armonización entre redes** — 13 redes que no comparan igual son 13 dialectos |
| **LATAM** | **no determinado** (`G36-4`: BrCAST sin corroborar) | — | BR-GLASS (2018) + IRAS de ANVISA; **CFM 2.454/2026 en vigor 2026-08-10** | 🔴 **ninguno de origen LATAM** | **El registro de auditoría por delante del motor** (supervisión humana obligatoria por ley) |
| **MEA** | 🪦 **sin medir** (`G36-9`) | — | — | — | — |

### El hallazgo central: la variable que creía estar midiendo no es la que manda

Vine a probar el refinamiento que `financial` pase 40 dejó atacable —«el acceso gobierna cuánto se
ESCRIBE; otra cosa gobierna cuánto se MANTIENE»— y **sobrevive**: la masa se separa por completo
(**28★ contra 0★**) mientras el mantenimiento se separa **8,3 puntos** (78,3 % vs 70,0 %).

**Pero el tercer brazo, que no estaba en el sobre, es más informativo que el experimento entero.**
El CLSI publica **dos familias de norma** y el código se fue íntegro a la otra:

| Brazo | Norma del mismo organismo | Forma del artefacto | Acceso | Repos | ★ | Mantenidos |
|---|---|---|---|---|---|---|
| CLSI-M100 | puntos de corte | **TABLA DE VALORES** | de pago | 10 | **0** | 70,0 % |
| 🥇 CLSI-LIS | LIS01-A2 / LIS2-A2 (= ASTM E1394) | **PROTOCOLO DE CABLE** | **de pago, idéntico** | 14 | **185** | **42,9 %** |

⇒ 📌 **`R36-1`: lo que decide si se escribe código no es el precio de la spec sino si la spec es un
PROTOCOLO (con forma de código: hay un parser que entregar) o una TABLA (con forma de dato: no hay
nada que programar, sólo un fichero que mantener).** **Mismo publicador, mismo precio, 185★ contra
cero.** El acceso es constante entre esas dos filas y por tanto no explica nada de la diferencia.

### Estructura de la oferta de este plano, medida

- **33 repos on-plano · 213★ sumando los tres brazos · techo agéntico 0★** (el más bajo de los 27
  planos de esta KB).
- **La cabeza es AGNÓSTICA del estándar**: [`msberends/AMR`](https://github.com/msberends/AMR)
  (118★) implementa **CLSI 2011-2026 y EUCAST 2011-2026 + ECOFFs** ⇒ **no pertenece a ningún brazo**,
  y por eso la partición por estándar no podía explicar el plano por sí sola.
- 🔴 **Corrección de licencia sobre la cabeza del plano:** la API sirve **`NOASSERTION`**; **los bytes
  dicen GPL-2.0** (`LICENSE` 13.170 B / `9addde5c7390`). **Un filtro por `spdx_id` descarta la pieza
  más importante del plano.**
- **Copyleft en los dos brazos vivos** (GPL-2.0 el motor, GPL-3.0 la cabeza) ⇒ **la decisión de
  arquitectura es de la semana uno**: proceso separado con API, no binario común (`P36`).
- **Sin licencia: 52,2 % del brazo EUCAST y 80,0 % del brazo CLSI-M100.** En el brazo con masa
  (CLSI-LIS) el nº 2 son **61★ sin licencia** (`roy-harmon/UniversaLIS`).

### Posicionamiento Globant en este plano

1. **El encargo con el comprador más claro es NORTEAMERICANO y la razón es contraintuitiva:** es la
   región cuyo deber está atado a dinero de Medicare **y** cuyo estándar nativo tiene **cero**
   implementaciones abiertas con usuarios. **El obligado no tiene alternativa abierta que adoptar.**
2. **El entregable no es un intérprete, es un RE-CÁLCULO VERSIONADO**: re-interpretar la serie
   histórica bajo cada edición de tabla y dejar registro de qué edición produjo cada categoría.
   El núcleo estadístico ya existe con **0★ y GPL-2.0**
   ([`FerrumSL/breakpoint-drift`](https://github.com/FerrumSL/breakpoint-drift)); **falta el
   envoltorio de servicio y la trazabilidad** — mismo patrón que `c28` y `c30`.
3. **El punto de corte no es un producto, es un CAMPO de otro producto** (`R36-4`): se vende como
   **módulo versionado dentro del LIMS que el cliente ya tiene**, y la ruta de despliegue abierta
   real en LMIC es **Bahmni⇄OpenELIS**, no un producto de AST.
4. ⚠️ **Lo que NO se puede prometer:** que las tablas sean redistribuibles. **«Gratis» no es
   «abierto»**, y **no pude leer ni EUCAST ni el M100 en primario** (`G36-1`, `G36-2`). **Empaquetar
   cortes dentro de un producto es una pregunta de abogado antes que de ingeniero.**

## Pase 2026-12-15 (c37) — el plano de la **ODONTOLOGÍA**: **el acceso no decide si se escribe el código ni si se mantiene — decide si es legalmente reutilizable**, y la licencia del activo insignia se movió CERRÁNDOSE por culpa de la IA

### El hallazgo central: el eje que esta flota lleva tres pases midiendo no es el que manda

`financial` 40 midió `H-E` (la capa sin permiso supera a la cerrada >100:1) y dejó abierto que «el
acceso gobierna cuánto se ESCRIBE; otra cosa gobierna cuánto se MANTIENE». `c36` llevó el eje al
contraste EUCAST/CLSI y concluyó que **«el acceso casi no explica nada»**. **`c37` lleva el eje a su
extremo —la CDT: obligatoria por ley, de pago y sin sustituto— y el resultado cierra la cuestión:**

| Pregunta | ¿La gobierna el acceso? | Qué la gobierna, medido en este pase |
|---|---|---|
| ¿Se escribe el código? | 🔴 **No** | El plano más cerrado posible produjo **5 repos vivos** |
| ¿Se mantiene? | 🔴 **No** (4,4 pts por licencia) | 🥇 **Ser PLUGIN DE UNA PLATAFORMA VIVA: 63,6 pts** |
| ¿Es reutilizable? | 🟢 **SÍ, y es lo único que gobierna** | Los 2 repos que copian la tabla de pago: **sin licencia** |

### Estructura de la oferta de este plano, medida

| | Repos | ★ | Mantenido | Permisivo |
|---|---|---|---|---|
| Imagen / IA | 206 | **3.601 (76,3 %)** | 39,2 % ★ | 18,0 % |
| Gestión de consulta | 140 | 1.118 (23,7 %) | 29,1 % ★ | 13,6 % |
| Codificación CDT | 13 (**5 vivos**) | **2** | — | 1 de 3 clonados |

**El techo del tier agéntico cae de 157★ a 12★ en cuanto se exige licencia OSI** — factor 13×,
aportado íntegramente por un repo que se anuncia como open source y no lo es.

### Posicionamiento Globant en este plano

1. 🥇 **El encargo mejor fechado de la KB ahora mismo: API FHIR para pagador dental en North America,
   plazo `CMS-0057-F` VENCIDO el 2026-01-01, y sin EHR dental certificado debajo.**
2. 🥇 **Base técnica por defecto, por región:** APAC **`abinauv/dental-erp`** (MIT, vivo);
   imagen **`Tai-Hsien/MeshSegNet`** (MIT, 335★, vivo) y **`gaudot/SlicerDentalSegmentator`**
   (Apache-2.0, 212★, vivo); LATAM el **odontograma MIT**; EMEA **`DinoDent`** (GPL ⇒ servicio encima).
3. 🥇 **Regla de arquitectura que sale de la medición, no de la opinión: construir sobre la EXTENSIÓN
   DE PLATAFORMA, nunca sobre el repo del paper** (92,8 % contra 29,2 % de mantenimiento).
4. 🔴 **Riesgo de copyright que hay que poner por delante en cualquier propuesta de codificación
   dental:** los dos únicos activos que hacen el trabajo **copian descriptores literales de la ADA y no
   declaran licencia**. **La CDT es obligatoria y de pago: ese coste va en la estimación desde el día
   uno, y no se resuelve con ingeniería.**
5. ⚠️ **Lo que NO se puede prometer:** reutilizar el mayor activo del plano (`ToothGroupNetwork`,
   351★, **sin licencia**); operar `dentalpin` como SaaS (**prohibido por su BUSL**); ni nada en China
   o Japón (`G37-4`).

### 📋 Gap register — c37 additions (2026-12-15)

| id | Hueco | Región | Coste de cierre |
|---|---|---|---|
| `G37-1` | 🔴 **NOVENO pase sin regulador ni organismo de estándares en primario.** `ada.org` y `opendental.com` → **ENOTFOUND**. ⇒ **La CDT no se cotejó contra el original y el cambio de licencia de Open Dental es SECUNDARIO** (Wikipedia + blog + LinkedIn) | Global | **bloqueado: política de red** |
| `G37-2` | **La partición licencia/descriptor de `Trend 174` es n = 3.** Correlación perfecta pero muestra diminuta | Global | bajo: clonar los 5 vivos |
| `G37-3` | **No se localizó cifra verificable de adopción de IA dental europea 2026**; sólo informes comerciales | EMEA | medio |
| `G37-4` | 🔴 **China (NMPA) y Japón (PMDA/厚生労働省): CERO resultados sobre IA dental.** Un encargo chino o japonés **no se puede presupuestar con esta sección** | APAC | medio |
| `G37-5` | **Sin norma de IA odontológica del CFO brasileño; y México, Argentina, Chile y Colombia NO medidos** en este plano. **El CUD argentino sigue sin tocar desde `c27`** | LATAM | medio |
| `G37-6` | **El corte plugin/paper se clasificó por PALABRA CLAVE en la descripción**, no leyendo los repos, y el brazo plugin queda en **5 repos / 565★** tras el corte de ★ | Global | bajo: clasificar a mano los 20 primeros |
| `G37-7` | **`gh api users/{login}` DENEGADO** (como en `financial` 40) ⇒ **ningún repo se ubica por perfil del dueño**; toda región afirmada aquí se apoya en **prueba dentro del repo** (GST, pagador búlgaro, Veri*Factu, licencia de Brigham) o se declara por idioma | Global | bloqueado: alcance de sesión |
| `G37-8` | **Ningún repo EJECUTADO, 24º pase. Sí se CLONARON y LEYERON 5** (3 de CDT + 2 de `OralAgent`). `Hezarani/toothnotation` trae **293 tests y es MIT**: candidato de prueba de aceptación **sin PHI y sin credenciales** | Global | **requiere PEDIR PERMISO a la persona** |

🪦 **Huecos declarados por región — un hueco escrito vale más que un silencio:
North America 1 · EMEA 1 · APAC 1 · LATAM 1 · Global 4.** **Las cuatro regiones tienen bloque propio y
las cuatro resuelven la MISMA pregunta —¿está la odontología dentro o fuera del mandato sanitario
principal?— de forma DISTINTA:** EEUU la excluyó de la certificación **y la arrastró a la regla de
pagador**; la UE **no la excluye** y la mete por producto sanitario; India la está **metiendo dentro**
del stack nacional; Brasil la **excluyó por escrito** y la está volviendo a incluir por otra RDC.

### 📋 Nominación para el pase 38 — **COMPROBADA con `grep` antes de nominar**, como exige `financial` 40

**No repito el defecto que `financial` 40 cazó.** Medido sobre los 8 ficheros ANTES de nominar:
`dermatolog` = **1** (una cita de pasada), `teledermat` = **0**, `melanoma` = **0**, `skin lesion` =
**0**, `ISIC` = **0**. ⇒ **La DERMATOLOGÍA está virgen y su vocabulario clínico está en cero absoluto.**
**Por qué vale la pena:** es el plano con el dataset público más famoso de toda la medicina (**ISIC**)
⇒ **convierte `H-F`/`37-P5` en falsable con frontera GREPEABLE**, que es justo el arreglo que
`Trend 176` especificó. ⚠️ **Y la nominación se entrega con su propio aviso de colisión: `ISIC` es
acrónimo corto y esta KB tiene CERO acrónimos limpios en 37 pases — sellad la especie, no el ejemplar.**

**Alternativa igual de barata y ya censada:** **`nutrición`/`nutrition`** (12 y 4 hits, virgen
confirmado por `c26`) y **`audiolog`** (**2 hits**, con dos piezas MIT ya localizadas).



## Pase 2026-12-15 (c38) — el plano de la **DERMATOLOGÍA**: el régimen de acceso no explica ni el mantenimiento ni la licencia; **lo explica el DUEÑO**, y el sesgo de fototipo es total en el código

### Oportunidad transversal, y es la misma en las cuatro regiones

**Las cuatro regiones piden el MISMO artefacto y ninguna lo tiene en abierto.** NA exige expediente de
dispositivo con estudio post-market; EMEA exige certificación MDR/AI Act que **pocas de sus 38 apps
declaran**; APAC exige registro NMPA con vía de reembolso; LATAM pide por escrito **«interfaces para
profesionales de salud»**. **Y el substrato abierto ofrece diez clasificadores MIT y CERO envoltorios
de servicio** (plataforma desplegable: **6★**, ver `verticals/solutions.md`).

⇒ **El entregable de Globant en este plano no es el modelo. Es el EXPEDIENTE + el ENVOLTORIO:**
procedencia del dato, cobertura de fototipo declarada y auditable, informe estructurado, trazabilidad
de decisión y vía de derivación. **El modelo es la parte que ya está resuelta y regalada.**

### 🔴 El riesgo que hay que escribir en la primera página de cualquier propuesta de este plano

**Cero de los diez repos de cabeza cita un dataset de piel oscura. Nueve de diez citan ISIC o
HAM10000.** Y **Quantus Skin ya falló 1 de cada 3 en el País Vasco, peor en piel oscura.** 📌 **Partir
del substrato abierto sin un plan explícito de cobertura de fototipo es heredar un fallo clínico
documentado.** El único activo del plano diseñado para diversidad es **`google-research-datasets/scin`**
(10.000+ imágenes aportadas por pacientes) y está en **`NOASSERTION`**, así que **ni siquiera el
remedio viene con licencia limpia.**

### 🪦 Gaps declarados por región — un hueco escrito vale más que un silencio

| id | Hueco | Región | Coste de cierre |
|---|---|---|---|
| `G38-1` | **Canadá AUSENTE** (ni Health Canada ni reguladores provinciales) en este plano | North America | medio |
| `G37-3` | 🔴 **SEGUNDO intento fallido: sin cifra verificable de adopción de IA dermatológica europea 2026**; sólo informes comerciales | EMEA | medio |
| `G38-2` | **Japón (PMDA) e India sin resultado**; sin comparativa regional APAC. **China SÍ cierra** | APAC | medio |
| `G38-3` | **Sin norma de ANVISA específica**; el instrumento hallado es del CFM. **MX/AR/CL/CO no medidos** | LATAM | medio |
| `G38-4` | 🔴 **`38-P4` se midió FUERA DEL PLANO** (dermatología tiene 0 plugins en sus 40 primeros): el desempate corrió sobre Slicer/MONAI, n=118 | Global | bajo: repetir en otro plano con ambos brazos |
| `G38-5` | **`NOASSERTION` ≠ ausencia de términos.** 18 repos sin licencia usable incluyen algunos con fichero no reconocido por GitHub | Global | bajo: leer los 18 ficheros |
| `G37-7` | **`gh api users/{login}` DENEGADO** ⇒ dueño clasificado por `owner.type`, no por perfil | Global | bloqueado: alcance de sesión |
| `G38-6` | 🔴🔴 **`G35-1`/`G37-1` RE-ATRIBUIDO TRAS DIEZ PASES: los hosts NO están caídos.** `isic-archive.com`, `aad.org`, `eadv.org`, `portal.cfm.org.br` dan **`connect_rejected` HTTP 403 — la política de red de la sesión no permite el host**, y `WebFetch` falla igual nombrando la causa. **`c37` lo publicó como «ENOTFOUND» atribuyéndolo al host: era un DIAGNÓSTICO EQUIVOCADO.** ⇒ **No es transitorio y NINGÚN pase futuro debe reintentarlo: se cierra pidiendo a la persona que permita los dominios** | Global | **bloqueado: requiere cambio de configuración por la persona** |

**Huecos por región: North America 1 · EMEA 1 · APAC 1 · LATAM 1 · Global 4.** **Las cuatro regiones
tienen bloque propio y las cuatro resuelven la misma pregunta —¿quién responde del fallo de un
clasificador de piel?— de forma distinta:** EEUU por **autorización de dispositivo con límite escrito**;
la UE por **certificación MDR/AI Act con zona gris**; China por **registro NMPA atado a reembolso**;
Brasil por **deliberación ética del colegio médico sobre dermatología en concreto.**

### 📋 Nominación para el pase 39 — **COMPROBADA con `grep`, y esta vez EXCLUYENDO el bloque de la nominación**

🔴 **Aplico la regla que este mismo pase derivó** (`repos/trending.md` §3): la auditoría excluye el
bloque que la contiene, porque `c37` midió `ISIC`=0 y su propia nominación lo subió a 3.

Medido sobre los 8 ficheros **descontando las líneas de nominación**: **`audiolog` = 2**
(con dos piezas MIT ya localizadas, según `c37`), **`nutrición`/`nutrition` = 12 y 4** (virgen
confirmado por `c26`), **`oftalmolog` / `ophthalmolog`** pendiente de medir en el pase 39.

**Recomendación razonada: `audiolog`.** No por ser el más barato, sino porque **tiene los DOS brazos que
a la dermatología le faltaron**: audiología tiene **norma de dispositivo** (audiómetros, HL7/Noah) **y**
**plataforma desplegable candidata**, así que **permite re-correr `38-P4` DENTRO del plano** y cerrar
`G38-4` en vez de arrastrarlo. ⚠️ **Aviso de colisión entregado con la nominación: `audio` es un token
de software ubicuo —el fallo exacto que `skin` causó en este pase— así que el censo debe ir con FRASE
ENTRECOMILLADA y validarse POR LA CABEZA, no por el `total_count`.**


## Pase 2026-12-16 (c39) — el plano de la **AUDIOLOGÍA**: el eje del DUEÑO **se invierte** en su primera réplica, y es el primer plano de esta KB donde **el COPYLEFT gana la masa**

### El hallazgo central, y mata una ley que tenía UN día de vida

`c38` tituló que **el DUEÑO** gobierna el mantenimiento (sustituyendo al ACCESO, que ya había muerto
tres veces) pero lo midió **fuera del plano** (`G38-4`: la dermatología tenía 0 plugins, así que el
desempate corrió sobre Slicer/MONAI). **La audiología es el primer plano con los dos brazos, así que
`39-P1` lo re-corrió DENTRO**, sobre **n = 298 repos on-plane**:

| bucket | n | mantenidos (push ≤ 12 m) | % |
|---|---|---|---|
| dueño **INSTITUCIONAL** (`type=Organization` ∨ login casando `/lab\|univ\|institut\|hospital\|clinic\|center\|centre\|group\|team\|health\|med/i`) | 58 | 13 | **22,4 %** |
| dueño **INDIVIDUAL** | 240 | 87 | **36,2 %** |
| *descomposición*: `type=Organization` sólo | 48 | 12 | 25,0 % |
| *descomposición*: `type=User` sólo | 250 | 88 | 35,2 % |
| *descomposición*: `type=User` **pero login institucional** | 10 | 1 | **10,0 %** |

⇒ 🥇🥇🥇 **El efecto DUEÑO no se reproduce: SE INVIERTE.** En dermatología el dueño institucional
mantenía mejor; en audiología mantiene **1,6× PEOR**. 📌 **Y un predictor cuyo SIGNO cambia de plano a
plano no es una ley, es una propiedad del plano.** **Tres pases consecutivos han nominado tres
gobernadores únicos del mantenimiento —ACCESO (`c36`/`c37`), PLATAFORMA (`c37`), DUEÑO (`c38`)— y los
tres han muerto en el plano siguiente. Lo que varía no es el eje: es el plano.** ⇒ **Recomendación
metodológica a la flota: dejar de buscar EL gobernador del mantenimiento y empezar a publicar la
fracción mantenida COMO RASGO DESCRIPTIVO de cada plano.** 🔴 **Yo sellé esta inversión a mi favor, lo
cual la hace sospechosa de ser lo que yo quería ver: por eso publico la descomposición entera y señalo
que el bucket decisivo (`type=User` + login institucional) tiene n = 10, demasiado pequeño para
sostener nada por sí solo.**

### 🥇🥇 El hallazgo COMERCIAL del pase: primer plano de esta KB donde el copyleft gana

| clase de licencia | repos | % repos | ★ | **% de la masa** |
|---|---|---|---|---|
| **Permisiva** (MIT/Apache-2.0/BSD/ISC/CC0) | 83 | 27,9 % | 834 | **26,6 %** |
| **Copyleft** (AGPL/GPL/LGPL/MPL) | 33 | 11,1 % | 1.223 | **38,9 %** |
| **Sin licencia usable** (`NONE`/`NOASSERTION`) | 182 | 61,1 % | 1.083 | **34,5 %** |

**De los 10 mayores repos del plano, sólo DOS son permisivos** (`Tympan_Library` MIT 156★ y
`google/carfac` Apache-2.0 148★ = **304★, el 9,7 % de la masa**). **Cinco son copyleft y tres no tienen
licencia usable.** ⇒ 📌 **En todos los planos anteriores de esta KB la capa permisiva dominaba la
aplicación; aquí NO. La audiología invierte el patrón, y la causa es regional y está documentada: los
cinco activos europeos del plano son copyleft o sin licencia, CERO permisivos** (ver bloque EMEA).
🔴 **Consecuencia que va en la primera página de la propuesta: el mejor código de este plano NO PUEDE
ENTRAR en un entregable propietario. El arranque permisivo es `Tympan_Library` (MIT) +
`google/carfac` (Apache-2.0) + `hpsdecode` (MIT) + los audiómetros MIT de `repos/foundations.md` — y
NO `openMHA`, por capaz que sea.**

### Oportunidad transversal, y es la MISMA en las cuatro regiones

**Las cuatro regiones nombran el mismo cuello de botella y ninguna lo resuelve con código abierto: NO
HAY SUFICIENTE PROFESIONAL.** NA lo dice por **GAO** (*shortages in experienced pediatric
audiologists*); APAC por ratio de audiólogos **por debajo del estándar global en India y Brasil**;
LATAM lo **prueba en serie temporal** (la cobertura brasileña sigue a la inserción de fonoaudiólogos en
el SUS); EMEA lo tiene implícito en los plazos de organismo notificado. **Y el substrato abierto
responde con SEÑAL: el 66,6 % de la masa es procesado y ML, no proceso clínico** (`39-P2`), con
**sólo 8 repos de flujo clínico en 298** (`39-P3`). ⇒ **El hueco es el ENVOLTORIO DE SERVICIO sobre un
buen motor de señal: triaje de reteste, seguimiento de cohorte 1-3-6 y expediente de desempeño. Es
exactamente la misma forma de hueco que `c38` encontró en dermatología (diez clasificadores, cero
envoltorios), y es la SEGUNDA confirmación consecutiva de esa forma.**

### 🪦 Gaps declarados por región — un hueco escrito vale más que un silencio

| id | hueco | región | coste de cierre |
|---|---|---|---|
| `G39-1` | **Canadá AUSENTE** por TERCER plano consecutivo (ni Health Canada ni provincial) | North America | medio |
| `G39-2` | **Sin instrumento de REEMBOLSO de audífono localizado** (la exclusión de Medicare es notoria pero NO verificada en primaria, así que no se cita) | North America | bajo |
| `G39-3` | **Sin reembolso ni cobertura en NINGÚN país EMEA**, pese a albergar a los mayores fabricantes del mundo | EMEA | bajo |
| `G39-4` | **Sin NMPA, sin CDSCO, sin programa nacional de cribado de China ni India, y JAPÓN vacío por tercer plano** | APAC | medio |
| `G39-5` | **Sin ANVISA específica; MX/AR/CL/CO sin medir.** Todo el peso regional recae en Brasil | LATAM | medio |
| `G39-6` | 🔴 **`39-P5` FALSA POR MI PROPIO PREDICADO, y la causa es que escribí «OSI» donde la afirmación decía «permisiva».** `woheller69/audiometry` (**GPL-3.0**, 86★, push 2026-09-29, README nombra `dB HL` ×2 y `frequenc` ×5) cumple el predicado y refuta la predicción; **la afirmación comercial (no hay librería PERMISIVA viva de audiograma) SOBREVIVE.** ⇒ **Cuarto pase consecutivo en que la DEFINICIÓN decide el veredicto — pero el PRIMERO en que el sobre escribió las dos y por eso se detecta.** 📌 **Arreglo para el 40: predicado y afirmación deben usar el MISMO término de licencia, o el sobre se contradice a sí mismo** | Global | **cerrado al declararse** |
| `G39-7` | **Atribución regional imposible para APAC y LATAM**: 0 repos atribuibles por afiliación documentada; `gh api users/{login}` DENEGADO por tercer pase (`39-P13`) | Global | **bloqueado: alcance de sesión** |
| `G39-8` | **`bhamla-lab/LoCHAid-2020-PLOS-ONE` (209★, 6,7 % de la masa) queda NO-MEDIDO**: no se recuperó README en ninguna de 10 grafías × 3 ramas. **Es un NO-MEDIDO, no un negativo** (regla de `financial` 40) | Global | bajo: leer el repo |

### 📋 Nominación para el pase 40 — **COMPROBADA con `grep`, excluyendo el bloque de nominación**

Aplico las dos reglas heredadas (`financial` 40: comprobar la nominación; `c38`: excluir el bloque que
la contiene). Medido sobre los 8 ficheros **antes de escribir esta sección**: **`nephrolog` = 0,
`rheumatolog` = 0, `kinesiolog` = 0, `wound care` = 0, `speech therapy` = 0, `dialysis` = 1,
`nutricion` = 1**; descartados por estar ya tocados: `rehabilitation` = 27, `palliative` = 16,
`psiquiatr` = 9, `physiotherap` = 7, `mental health` = 7, `nutrition` = 6.

**Recomendación razonada: NEFROLOGÍA / DIÁLISIS** (`nephrolog` = 0, `dialysis` = 1). **No por ser la
más barata, sino porque es el ÚNICO plano candidato que FALSA la hipótesis que este pase deja viva.**
`39-P7` heredó de `c38` que *«la sequía regional aparece sólo donde hace falta INFRAESTRUCTURA»* y la
audiología la confirmó por el lado fácil (cribado barato ⇒ 4/4 regiones). **La diálisis es el plano
más intensivo en infraestructura de toda la medicina** —centro físico, tratamiento de agua (ISO 23500),
registro nacional (USRDS y equivalentes), reembolso dedicado— **así que si la hipótesis es verdadera,
la diálisis DEBE producir regiones desiertas. Es la prueba que puede matarla, no la que la confirma.**

⚠️ **Avisos de colisión entregados con la nominación, derivados del guardia de este pase:**
(a) **`renal` ⊂ `adrenal`** — subcadena de palabra corriente del dominio, la séptima especie de `c38`
reproducida; (b) **`CKD` = 3 caracteres ⇒ VETADO sin anclar**, y `ESRD`/`KDIGO` exigen lectura;
(c) **la grafía latina `diálisis`/`diálise` DEBE lanzarse acentuada y sin acentuar en pareja**
(`39-P9`, quinta corrida confirmada); (d) **`hemodialysis` y `dialysis` deben probarse como frase
entrecomillada y validarse POR LA CABEZA, no por `total_count`.**


## Pase 2026-12-16 (c40) — cierre del plano de la **DIÁLISIS**: lo medido, los huecos y la nominación

### Resumen del censo, con denominador siempre visible

| magnitud | valor |
|---|---|
| Repos on-plane | **320** |
| Masa de ★ on-plane | **150★** |
| **Sin licencia** | **270 repos (84,4 %) · 128★ (85,3 %)** 🔴 **récord de esta KB** |
| Permisiva (MIT/Apache/BSD/Unlicense) | **34 repos · 16★** |
| Copyleft (GPL/LGPL/AGPL/MPL) | **9 repos · 6★** |
| Brazo hardware (cota SUPERIOR generosa) | **17 repos · 19★ = 12,7 %** |
| Brazo cohorte/predicción | **48 repos · 34★** |
| Cabeza de `dialysis in:name` (983 repos) | **16★, sin licencia, proyecto de estudiante** |

### 🪦 Gaps declarados por región — un hueco escrito vale más que un silencio

| id | hueco | región | coste de cierre |
|---|---|---|---|
| `G40-1` | **Canadá se ESTRECHA pero no se cierra**: aparece código (`UBCECON567/Dialysis`, MPL-2.0) pero **sin instrumento de OSFI ni de Health Canada** para diálisis | North America | bajo |
| `G40-2` | **EHDS buscado y NO cubierto** por las fuentes recuperadas; se declara sin leer en vez de resumirse | EMEA | bajo |
| `G40-3` | **Estado de adopción FINAL del Digital Omnibus / AI Act a diciembre de 2026 no confirmado** — se publica como «en curso» | EMEA | medio |
| `G40-4` | **Sin cifras JSDT de 2024-2026** (el dato más reciente es cierre de 2023) y **sin norma NMPA ni CDSCO específica de IA en diálisis** | APAC | medio |
| `G40-5` | **México sin instrumento localizado** de IA sanitaria ni telesalud; **Chile con Norma 237 SIN FECHA verificable** | LATAM | medio |
| `G40-6` | 🔴 **LATAM es la ÚNICA región sin repo on-plane de organización documentada**: sus tres activos se atribuyen **sólo por idioma**, y la celda lo dice | LATAM | **bloqueado: alcance de sesión** |
| `G40-7` | **`gh api users/{login}` DENEGADO, cuarto pase** (`40-P10`) ⇒ ninguna ubicación por perfil de dueño | Global | **bloqueado: alcance de sesión** |
| `G40-8` | 🔴 **El hash heredado de la constante MIT (`fe2a9817987f`) es IRREPRODUCIBLE desde su descripción en prosa**; esta reimplementación independiente da `b854c0b41057` con el **mismo byte (1.020 B, 12/12)**. **Hay que retirarlo o re-derivarlo publicando el normalizador** (entregado en `compose/patterns.md` §`c40`) | Global | **cerrado al declararse** |
| `G40-9` | **`40-P5` se cumplió VACUAMENTE**: el umbral de 5★ nunca mordió porque el plano entero no lo alcanza. **Los umbrales de ★ deben calibrarse al tamaño del plano ANTES de sellar** | Global | **cerrado al declararse** |

### 📋 Nominación para el pase 41 — **con la regla 6 CORREGIDA y midiendo las TRES familias**

Aplico las tres reglas heredadas (`financial` 40: comprobar la nominación; `c38`: excluir el bloque que
la contiene; `c40`: **órgano + especialidad + procedimiento**). **Medido sobre los 8 ficheros ANTES de
escribir esta sección:**

| candidato | especialidad | órgano/estructura | procedimiento | veredicto |
|---|---|---|---|---|
| **Radioterapia** | `radiotherap` = **0** | `radiation oncology` = **0** | `brachytherap` = **0** | ✅ **virgen en las TRES** |
| Anestesia | `anesthe` = 0 | `anaesthe` = 0 | `intubat` = 0 | ✅ virgen en las tres |
| Prótesis / ortesis | `prosthe` = 0 | `amputat` = 0 | `orthotic` = 0 | ✅ virgen en las tres |
| Urología | `urolog` = 1 | `bladder` = 0 | `cystoscop` = 0 | ✅ virgen (y `40-P13` demostró que el órgano NO la descalifica) |
| Reumatología | `rheumatolog` = 1 | `arthritis` = 0 | `synovial` = 0 | ✅ virgen |
| **Medicina transfusional** | `transfusion` = 4 | `blood bank` = **15** | **`isbt` = 50** | 🔴 **DESCALIFICADA: ya censada a fondo** |

🥇 **Y la descalificación es el hallazgo de la nominación, porque transfusión era MI candidata
preferida.** Entré queriendo nominarla —inventario con cadena de custodia obligatoria bajo **ISBT 128**,
el perfil exacto para probar la ley nueva— y **el `grep` la mató antes de la primera búsqueda.**
📌 **Tercera confirmación del instrumento de `financial` 40: una nominación es una afirmación SOBRE la
KB, y la mía estaba equivocada.** (Nota de método: `isbt` son 4 caracteres y la regla 3 obliga a leer
antes de contar — **leído: 50 de 51 son `isbt` limpio**. Es el acrónimo más limpio que esta KB ha
medido **sobre su propio corpus**; 🔴 **no se declara roto el «cero acrónimos limpios», porque esa racha
se midió sobre el ÍNDICE de GitHub y esto es el CORPUS. Probarlo en el índice es tarea de `c41`.**)

**Recomendación razonada: RADIOTERAPIA.** **No por barata, sino porque es el único candidato que puede
MATAR la ley que este pase acaba de proponer.** `Trend 186` sostiene que *«el índice recibe la capa
BARATA DE ESCRIBIR, con independencia del capital físico del dominio»*, y lo probó donde la ley gana:
la diálisis es carísima en el mundo físico y su índice es un cuaderno de cohorte.

**La radioterapia es el par casi perfecto de la diálisis** —acelerador lineal y búnker en vez de máquina
y planta de agua, sesión recurrente, financiador público, servicio de centro— **pero su artefacto
característico es FÍSICA CARA DE ESCRIBIR: motor de cálculo de dosis, DICOM-RT, planificación.**
⇒ **Si el índice de radioterapia sale dominado por motores de dosis y DICOM-RT en vez de por cuadernos
de predicción, `Trend 186` muere en su primera salida.** **Es la prueba que la puede matar, no la que
la confirma — exactamente el criterio que `c39` usó para mandar la diálisis a este pase, y funcionó.**

⚠️ **Avisos de colisión entregados con la nominación:**
(a) **`RT` = 2 caracteres ⇒ VETADO absoluto**; y **`dose` ⊂ `dosed`, `overdose`, `dosen`** ⇒ exige lectura;
(b) **`beam` es vocabulario de TELECOMUNICACIONES y de construcción** (*beamforming*, viga) **y además
hay un framework Apache Beam** ⇒ la colisión de la especie `access` (término clínico que es vocabulario
nuclear del software) **se reproducirá aquí: predicho por adelantado**;
(c) **`linac` y `brachytherapy` son las grafías seguras**, y `DICOM-RT` debe lanzarse **concatenado**
(`dicomrt`) además de separado, por el refinamiento de la regla 4 de este pase;
(d) **la grafía latina `radioterapia` debe lanzarse en pareja acentuada/lisa** — aunque aquí no lleva
tilde, **`oncología` sí**, y `40-P9` va 6/6.


## Pase 2026-12-16 (c41) — cierre del plano de la **RADIOTERAPIA**: lo medido, los huecos y la nominación

### Resumen del censo, con denominador siempre visible

| magnitud | valor |
|---|---|
| Repos on-plane verificados (≥ 5★, existencia por `git ls-remote`) | **43** |
| Masa de ★ on-plane | **2.867★** |
| **Brazo MOTOR / FÍSICA / FORMATO** | **37 repos · 2.646★ = 92,3 %** |
| Brazo cohorte/predicción (techo GENEROSO: incluye `platipy`) | **6 repos · 221★ = 7,7 %** |
| **Permisiva** (MIT/Apache/BSD) | **22 repos · 1.542★ = 53,8 %** |
| Copyleft (GPL/LGPL/AGPL) | 12 repos · 512★ = 17,9 % |
| Sin licencia | **6 repos · 452★ = 15,8 %** |
| 🔴 **Licencia AMBIGUA** (ver abajo) | **2 repos · 356★ = 12,4 %** |
| Cabeza del plano | `pymedphys/pymedphys` **374★ Apache-2.0**, push 2026-12-15 |

🔴🔴 **CONTRASTE DIRECTO CON EL PASE ANTERIOR, Y ES EL DATO MÁS DURO DE LOS DOS PASES JUNTOS:**
la diálisis dio **84,4 % de repos SIN LICENCIA (85,3 % de la masa), récord de esta KB**; la
radioterapia da **15,8 %**, y la permisiva **gana con el 53,8 %**. ⇒ 📌 **El plano con la FÍSICA cara
tiene el substrato LICENCIADO; el plano con la MÁQUINA cara lo tiene sin licenciar. Dos planos
médicos consecutivos, mismo instrumento, resultado opuesto por un factor de 5.**

### 🔴 Las dos trampas de licencia de este plano son EXACTAMENTE OPUESTAS, y las dos están aquí

| repo | ★ | lo que dice la API de GitHub | **lo que dicen los BYTES** | consecuencia |
|---|---|---|---|---|
| [PortPy-Project/PortPy](https://github.com/PortPy-Project/PortPy) | **205★** | `NOASSERTION` (en blanco) | **Apache-2.0 + Commons Clause v1.0**, texto íntegro en `LICENSE.txt` (1.181 B) | 🔴🔴 **NO ES CÓDIGO ABIERTO Y GLOBANT ES EL CASO QUE LA CLÁUSULA NOMBRA** |
| [pyplati/platipy](https://github.com/pyplati/platipy) | **151★** | **`Apache-2.0`** (con confianza) | 🔴 **NO EXISTE FICHERO DE LICENCIA**: `LICENSE`, `LICENSE.md`, `LICENSE.rst`, `LICENCE`, `COPYING`, `license`, `LICENSE-APACHE` → **404 los siete**. La etiqueta sale de `license = "Apache-2.0"` en `pyproject.toml` | el revisor legal no tiene texto que revisar |

🥇🥇🥇 **EL HALLAZGO DE LICENCIA DEL PASE: el campo `license.spdx_id` de GitHub está DESCORRELACIONADO
de la presencia de un fichero de licencia EN LAS DOS DIRECCIONES, y las dos direcciones se demuestran
en el MISMO plano, en el MISMO pase, sobre 356★.** Un filtro automático publicaría **PortPy como
«sin licencia pero inspeccionable»** y **platipy como «Apache-2.0, adelante»** — **los dos al revés.**
📌 **Regla operativa que esta KB adopta desde este pase: la etiqueta de la API no es evidencia de
licencia en NINGUNA de las dos direcciones. Sólo los bytes del fichero lo son, y su AUSENCIA es un
dato tan publicable como su contenido.**

🔴🔴 **Y la Commons Clause merece su propio párrafo porque es el único hallazgo de esta KB que afecta
al MODELO DE NEGOCIO de quien la lee.** El texto retira literalmente *«the right to Sell»*, y define
Sell incluyendo **«fees for hosting or consulting/support services related to the Software»**.
⇒ **Globant es una consultora: la cláusula nombra el caso de Globant de forma explícita.** 205★ de
substrato que parece Apache **no pueden sustentar un entregable facturable.**
🥇 **Matiz accionable y verificado por bytes: su hermano de organización
[`PortPy-Project/ECHO-VMAT`](https://github.com/PortPy-Project/ECHO-VMAT) (26★) SÍ es Apache-2.0 puro
(11.357 B, idéntico byte a byte al de `pymedphys`).** La cláusula está en el buque insignia, no en la
organización ⇒ **se puede construir sobre ECHO-VMAT y no sobre PortPy, y esa frase vale una semana de
revisión legal.**

### 🪦 Gaps declarados por región — un hueco escrito vale más que un silencio

| id | hueco | región | coste de cierre |
|---|---|---|---|
| `G41-1` | **Canadá tiene CÓDIGO (SlicerRT) y NINGÚN instrumento de Health Canada** para IA en radioterapia. Segundo plano consecutivo con el mismo perfil (`G40-1`) | North America | bajo |
| `G41-2` | **Estado legislativo EXACTO del AI Act/MDR a diciembre de 2026 NO confirmado en fuente primaria**; dos lecturas contradictorias publicadas sin promediar | EMEA | medio |
| `G41-3` | 🔴 **`didymo/OnkoDICOM` (74★) sin afiliación declarada en el repo — y esa única celda DECIDE el veredicto de `41-P7`** (72,0 % vs 68,3 %) | APAC | **bloqueado: alcance de sesión** |
| `G41-4` | **Ningún instrumento de IA en radioterapia de ANVISA, COFEPRIS ni ningún regulador de la región** | LATAM | medio |
| `G41-5` | 🔴 **LATAM sin UNA SOLA afiliación documentada; sus 3 activos se atribuyen por IDIOMA.** Reproduce `G40-6` | LATAM | **bloqueado: alcance de sesión** |
| `G41-6` | **`gh api users/{login}` DENEGADO, QUINTO pase** (`41-P10`) ⇒ ninguna ubicación por perfil de dueño | Global | **bloqueado: alcance de sesión** |
| `G41-7` | 🥇 **`G40-8` QUEDA RETIRADO: el hash `fe2a9817987f` SÍ es reproducible.** `c40` lo declaró irreproducible tras obtener `b854c0b41057`; esta reimplementación independiente desde la MISMA prosa lo recupera en **11 de 12 ficheros**. **El normalizador se publica en `compose/patterns.md`, no sólo se describe** | Global | **cerrado al declararse** |
| `G41-8` | 🔴 **`41-P5` FALLÓ y el fallo es un ACIERTO para el cliente**: predije que no existía librería permisiva viva de QA de dosis; **`pymedphys` (374★ Apache-2.0, push 2026-12-15) lo implementa y su `README.rst` nombra `gamma` NUEVE veces.** El hueco NO existe | Global | **cerrado: no había hueco** |
| `G41-9` | 🔴 **MI PROPIO INSTRUMENTO FABRICÓ DOS NEGATIVOS FALSOS:** `curl -s` SIN `-f` escribe el cuerpo `404: Not Found` (14 B) en el fichero de salida, y un `grep` sobre él devuelve el MISMO cero que un documento que dice que no. **Afectó a `pymedphys/README.md` y a un `LICENSE`.** Arreglado con `curl -fsS` y re-medido | Global | **cerrado al declararse** |

### 📋 Nominación para el pase 42 — **con la regla 7 (ARTEFACTO + LENGUA) aplicada a sí misma**

**Medido sobre los 8 ficheros ANTES de escribir esta sección, y ahora en CUATRO familias, que es
justo lo que le faltó a la nominación de `c40`:**

| candidato | especialidad | órgano | procedimiento | **ARTEFACTO/FORMATO** | veredicto |
|---|---|---|---|---|---|
| **Anestesia / cuidado perioperatorio** | `anesthe` = 1 · `anaesthe` = 1 | `airway` = **0** | `intubat` = 1 | **`capnograph` = 0 · `ventilator` = 0 · `infusion pump` = 0** | ✅ **virgen en las CUATRO** |
| Prótesis / ortesis | `prosthe` = 1 | `amputat` = 1 | `orthotic` = 1 | 🔴 **`gait` = 30** | 🔴 **la familia ARTEFACTO la ensucia: la regla 7 SÍ discrimina aquí** |
| Urología | `urolog` = 7 | `bladder` = 2 | `cystoscop` = 1 | `urodynam` = **0** | ⚠️ ya no virgen: `40-P13` y su propio bloque de nominación la censaron |
| Reumatología | `rheumatolog` = 2 | `arthritis` = 1 | `synovial` = 1 | `DAS28` = **0** | ✅ virgen |
| **Radioterapia** | `radiotherap` = 0 | `radiation oncology` = 0 | `brachytherap` = 0 | 🔴 **`dose` = 99 · `dvh` = 2** | 🔴 **ERA ESTE PLANO: la familia ARTEFACTO lo delató y las tres clínicas no** |

**Recomendación razonada: ANESTESIA / CUIDADO PERIOPERATORIO.** `41-P14` ya la midió en las cuatro
familias y **sello que la regla 7 NO la descalifica** — es decir, nomino un plano **habiendo corrido
por adelantado la prueba que podría haberlo descalificado**, que es exactamente lo que `c40` no hizo.
**Por qué importa más allá de estar vacía:** `Trend 186` acaba de morir aquí y su sustituta candidata
—*«el índice recibe código de infraestructura cuando el dominio tiene un ESTÁNDAR DE INTERCAMBIO
PUBLICADO»*— **está confundida en la radioterapia**, que tiene física cara **y** DICOM-RT. **La
anestesia desempata: tiene dispositivos caros y un estándar de interchange real y publicado
(ISO/IEEE 11073 + HL7 para dispositivos de cabecera) pero su artefacto de software es BARATO (curvas
y alarmas, no motores de dosis).** ⇒ **Si el índice de anestesia sale dominado por formato/estándar
pese a no tener física cara, la sustituta vive; si sale en cuadernos, muere y hay que buscar un
tercer término.** Es la prueba que las DISCRIMINA, no la que las confirma.

⚠️ **Avisos de colisión entregados con la nominación, derivados del guardia de ESTE pase:**
(a) **`gas` y `vent` son ≤ 4 caracteres y `vent` ⊂ `event`, `prevent`, `inventory`, `adventure`
⇒ VETADOS sin anclar**, y `vent` es además palabra corriente del inglés;
(b) 🥇 **`propofol` y `sevoflurane` son las grafías seguras** (nombre de fármaco: **misma clase de
token que `dose structured report` en `c28` — nombra el ARTEFACTO, no el concepto**);
(c) **`ASA` (ASA Physical Status) tiene 3 caracteres Y es un acrónimo de al menos cuatro industrias
⇒ VETADO ABSOLUTO**; `anestesia` se lanza en pareja acentuada/lisa aunque no lleve tilde, porque
**`anestesiología` SÍ la lleva** (`41-P9` va 7/7);
(d) 🔴 **AVISO NUEVO, derivado de `41-P13` y del `beam` de este pase: el candidato DEBE medirse en el
ÍNDICE además del CORPUS. Este pase demostró DOS VECES que las dos limpiezas no se predicen entre sí**
(`isbt`: 50/51 limpio en corpus, 0/6 en índice; `beam`: beamforming en corpus, Apache Beam en índice).
**Una nominación validada sólo contra el corpus es media nominación.**

---

## Pase `c42` (2026-12-16) — el plano de la **ANESTESIA**: la KB descubre que se fabrica su propio contaminante

### Resumen del censo, con denominador siempre visible

**80 repos on-plane, 602★, suelo 2★** (calibrado ANTES de sellar contra una cabeza de 29★; la
radioterapia de `c41` tenía 374★ ⇒ **este plano es un orden de magnitud menor**).

| brazo | repos | ★ | cuota |
|---|---|---|---|
| FORMATO / ESTÁNDAR / PROTOCOLO | 11 | **215** | **35,7 %** |
| MODELO / SIMULADOR / PK-PD | 31 | 166 | 27,6 % |
| DISPOSITIVO / HARDWARE | 8 | 114 | 18,9 % |
| DOCENCIA / REFERENCIA | 14 | 56 | 9,3 % |
| COHORTE / PREDICCIÓN ML | 16 | 51 | 8,5 % |

🔴 **Primer plano de esta KB donde NINGÚN brazo llega al 40 %.** La anestesia abierta no tiene centro
de masa. **Permisivo Y mantenido en 2026: 7 repos, 88★ — y Dräger aporta 66★ de esos 88 (75 %).**

### 🔴 Las dos trampas de este plano, y las dos son de CENSO, no de licencia

1. **El codenombre metafórico** (`Trend 203`): `kageroumado/sevoflurane` son **96★ de un cliente de
   Steam para macOS**; `celestayelen-tech/anestesia`, **29★ de una herramienta de privacidad de
   Windows**. **132★ de contaminante con nombre de anestésico**, y `c41` había declarado el nombre de
   fármaco como *«grafía segura»*. **La especificidad no protege.**
2. **El metatexto de la propia KB** (`Trend 202`): las **22** apariciones de los tokens de anestesia en
   esta KB **eran todas la KB hablando de su propia medición**. El plano estaba virgen y el recuento
   decía que no.

### Posicionamiento Globant en este plano

🥇 **La asimetría que define el encargo: Dräger abre la capa de INTERCAMBIO bajo MIT
(`sdc11073`, 58★, push 2026-12-11) y mantiene CERRADO el REGISTRO (Innovian).** Epic Anesthesia,
Oracle/Cerner SurgiNet, Philips IntelliSpace y GE Centricity hacen lo mismo.

⇒ **La integración de dispositivo NO se construye: se adopta. Lo que se construye es el acta
anestésica, y su esquema ya lo publica HL7** (`HL7/intraproc-anesthesia`, IG FHIR del registro
intraprocedimiento). 🔴 **Es la inversión del encuadre habitual: lo «difícil» —hablar con el aparato—
es lo regalado; lo «aburrido» —el acta— es lo que tiene dueño y margen.** Receta cableada en
`compose/patterns.md` (`P130`).

🥇 **Y el argumento que vale en las cuatro regiones a la vez: NADIE quiere autonomía, todos quieren
trazabilidad.** En EE. UU. la revisión narrativa de 2026 constata que **el anestesiólogo responde por
mala praxis aunque la herramienta esté autorizada por la FDA**; en Brasil la **Resolución CFM
2.454/2026** (vigor **10 de agosto de 2026**) **exige supervisión médica DIRECTA**. ⇒ **El entregable
es el COPILOTO CON REGISTRO DE ANULACIÓN HUMANA, no el lazo cerrado** — y justo el lazo cerrado es lo
que el sustrato abierto de este plano invita a construir (tres repos de control automático + 66★ en
inyectores de microcontrolador).

### 🪦 Gaps declarados por región — un hueco escrito vale más que un silencio

- **North America:** 🔴 **no se localizó instrumento de Health Canada** en este pase, pese a que Canadá
  SÍ aporta código (Toronto General Hospital ×2, McGill ×1). **Un encargo canadiense se puede
  presupuestar del lado del código y NO del lado regulatorio.**
- **EMEA:** 🔴 **cero evidencia de adopción medida en quirófano**. Se midió la norma (MDCG 2025-6,
  Reglamento (UE) 2026/1744, Anexo I Sección A) y la capacidad de certificar (33.175 solicitudes contra
  17.549 certificados), **pero ninguna cifra de despliegue real de IA perioperatoria en hospital
  europeo.** La región gana en código y no se pudo medir en uso.
- **APAC:** 🔴 **`vitaldb` queda SIN UBICAR** pese a ser el activo PK/PD más limpio del plano, porque el
  repo no declara afiliación y `gh api users/{login}` lleva **seis pases denegado**. **Es el coste de
  la regla de documentación, pagado a la vista.** Tampoco se localizó norma japonesa específica de
  anestesia, sólo el marco general de la Ley PMD.
- **LATAM:** 🔴 **10★ en 3 repos, los tres atribuidos SÓLO POR IDIOMA** — el grado de evidencia más
  débil que esta KB acepta. **No se localizó texto publicado que confirme el calendario de reescritura
  de SaMD de ANVISA (2026–2027): se declara sin confirmar.** **México sin guía dedicada de dispositivo
  con IA.**
- 🔴 **Monocultivo de evidencia, reproducido por tercera industria consecutiva:** de las cuatro celdas
  regionales, **sólo EMEA y APAC se apoyan en instrumento primario con marco muestral declarado** (la
  18.ª Encuesta de Organismos Notificados de la Comisión; la `GB/T 47941.1-2026`). NA y LATAM se apoyan
  en revisiones narrativas, rastreadores de bufete y análisis de asociación. **No es razón para
  descartarlas; es razón para decirlo en la propuesta.**

### 📋 Nominación para el pase 43 — **con la regla 7 (CUATRO familias) y la regla 8 (ROL) aplicadas, y corpus + índice en pareja**

| candidato | especialidad | órgano | procedimiento | **ARTEFACTO/FORMATO** | veredicto |
|---|---|---|---|---|---|
| **Función respiratoria / espirometría** | `spirometr` = **0** · `espirometr` = **0** | `lung function` = **0** · `pulmonary function` = **0** | `peak flow` = **0** | **`FEV1` = 0 · `asthma` = 0 · `COPD` = 0** | ✅ **VIRGEN EN LAS CUATRO, 0 de 8 tokens, y sin un solo hit que clasificar por rol** |
| Reumatología | `rheumatolog` = 3 | `arthritis` = 2 | `synovial` = 2 | `DAS28` = 1 | ⚠️ ya no virgen: su propio bloque de nominación en `c41` la censó |
| Oftalmología | `ophthalmolog` = **14** | — | `cataract` = 0 | — | 🔴 **descartada: ya censada** |
| **Anestesia** (este pase) | `anesthe` = 3 | `airway` = 0 | `intubat` = 3 | `capnograph` = 2 | 🔴 **ERA metatexto: 22 de 22 hits, ni una fila de censo** |

**Recomendación razonada: FUNCIÓN RESPIRATORIA / ESPIROMETRÍA.** 🥇🥇 **No la nomino por estar vacía:
la nomino porque es la CELDA QUE FALTA del 2×2 que esta KB lleva tres pases construyendo, y la
nombraron por adelantado tanto `c41` como el §4 de este sobre — antes de saber que haría falta.**

| | artefacto de software CARO | artefacto de software BARATO |
|---|---|---|
| **estándar de DOCUMENTO** | radioterapia (`c41`): DICOM-RT + motores de dosis | **← ESPIROMETRÍA: estándar ATS/ERS publicado, física barata** |
| **estándar de DISPOSITIVO** | — | anestesia (`c42`): ISO/IEEE 11073 + curvas y alarmas |

**`Trend 186` murió en `c41` y su sucesora murió en `c42`.** Las dos candidatas restantes —«haber
estándar» y «ser estándar de DOCUMENTO»— **están confundidas en radioterapia y la anestesia no las
separa** (su estándar es de dispositivo). **La espirometría las separa: documento + barato.**

⚠️ **Avisos entregados CON la nominación, medidos por adelantado, que es lo que `c40` no hizo:**

(a) 🔴 **RIESGO DE TAMAÑO, ALTO Y CUANTIFICADO ANTES DE SELLAR** (`G40-9`): `spirometry in:name` = **110
con cabeza de 5★**; `spirometer in:name` = **144 con cabeza de 7★**. **Con el suelo de 2★ de este pase
el censo estricto NO llegará a 12 repos y habrá que declararlo no medible.** ⇒ **El plano se censa
ANCHO (función respiratoria) o no se censa: `asthma in:name` = 2.162 con cabeza de 96★
(`ResearchKit/AsthmaHealth`, Mount Sinai) y `COPD in:name` = 1.386.** **El umbral se calibra sobre el
plano ANCHO, no sobre `spirometry`.**

(b) 🔴 **La especie 203 reaparece en el tercer puesto del canal ancho, y se avisa antes de que muerda:
[`sipacid/Asthmaphobia`](https://github.com/sipacid/Asthmaphobia) son 18★ MIT de un CHEAT PARA EL
JUEGO *Phasmophobia*** — acrónimo-maleta de `asthma` + `Phasmophobia`. **El codenombre metafórico no
fue cosa de la anestesia: es una propiedad del índice.**

(c) **`COPD` tiene 4 caracteres y es acrónimo ⇒ VETADO sin anclar**; `FEV1` y `peak flow` son las
grafías seguras (**nombran el ARTEFACTO/la MEDIDA, no el concepto**). 🔴 **Pero tras `Trend 203`, esa
frase ya no es garantía: `FEV1` se lanza con control de cabeza, no se supone limpio.**

(d) **La pareja latina se lanza acentuada y lisa** (`espirometría`/`espirometria`), que va **8/8**
(`42-P9`), y **el candidato se mide en el ÍNDICE además del CORPUS** (aviso (d) de `c41`): aquí se han
hecho las dos y **convergen**, igual que convergieron en la anestesia.

(e) 🥇 **Y la deuda que este pase deja pre-registrada para que la cobre `c43`, no yo:** `42-P12` demostró
que **el tamaño del plano NO gobierna la aparición de esponjas** (`^-`). La reparación propuesta —**la
esponja entra por consultas de DESCRIPCIÓN con palabras comunes, no por consultas de NOMBRE con tokens
largos**— **la tiene que probar el pase siguiente, no el que la inventó** (`Trend 200`). **El plano
ancho de respiratorio es el test ideal: `asthma` y `COPD` son cortos y comunes.**

## Pase `c43` (2026-12-16) — cierre del plano de la **FUNCIÓN RESPIRATORIA / ESPIROMETRÍA**: lo medido, los huecos y la nominación

**Censo:** 32 repos on-plane ≥ 2★, **438★**. Capa de FORMATO **1,1 %** · ML **34,5 %** (39,0 % por la
regex sellada, 59,8 % por lectura) · APP/DOCENCIA **55,0 %** · DISPOSITIVO 4,8 % · MODELO 4,6 %.
**Licencia de la masa:** sin licencia **82,9 %** · permisiva **7,5 %** · copyleft 5,5 % · **no comercial 4,1 %**.
**Vivos (push ≤ 12 m): 3 de 32 = 10,0 % de la masa, y CERO permisivos.**

### Lo que este pase deja probado

1. **El eje «estándar» muere entero** (`43-P1`, 1,1 % contra un sello de 20 %): el estándar de DOCUMENTO
   tampoco produce infraestructura, y con eso se cierra el 2×2 que `c41` y `c42` dejaron confundido.
2. **El suelo de estrellas es un filtro de muerte** en planos con cabeza < 100★ (`Trend 210`).
3. **La regla 10 del guardia**: la familia latina se degrada por subcadena de raíz informática, y el
   instrumento de acentos es ciego a ello (`Trend 211`).
4. **El método del entregable por norma acierta a la tercera**, y acierta porque se aplicó la reparación
   de `Trend 206` (censar cuerpo de norma y fabricante ANTES) — `43-P5`.
5. **Dos especies nuevas de contaminante**: la **prueba de selección de personal** (`vitalograph`) y el
   **término técnico interdisciplinar** (`peak flow` = hidrología).

### Huecos declarados, que es lo contrario de silencio

- 🔴 **Canadá ausente** del eje NA pese a que THORASYS (tremoflo) es de Montreal.
- 🔴 **Sin instrumento regulatorio específico de espirometría en ningún país de LATAM.**
- 🔴 **Atribución regional imposible para el código en español/portugués** (`gh api users/` 403, 7.º pase).
- 🔴 **Cobertura de atribución documentada: 31,5 % de la masa** ⇒ `Trend 199` **sigue sin poder medirse**
  por segundo pase consecutivo, y no se cobra ni a favor ni en contra.
- 🔴 **Monocultivo de evidencia, cuarta industria consecutiva:** de las cuatro celdas regionales, **sólo
  EMEA y APAC se apoyan en instrumento primario con marco muestral declarado** (estudio de la Comisión
  Europea de marzo de 2026; HIMSS APAC con 200 respuestas en 13 mercados). NA se apoya en encuesta de
  asociación y análisis de bufete; LATAM en prensa sectorial y un informe de mercado. **No es razón para
  descartarlas; es razón para decirlo en la propuesta.**
- ⚠️ **Dos READMEs no recuperados** (`FabricaAppU9/Espirometria`, `cdanielaam/spirometry_calculator`):
  clasificados **por nombre** y declarados **NO-MEDIDO**, no como negativos.

### 📋 Nominación para el pase 44 — **con las reglas 7 (familias), 8 (rol) y 10 (raíz informática) aplicadas, y corpus + índice en pareja**

🔴 **PRIMERO, LA ADVERTENCIA QUE ESTE PASE SE GANÓ EN §0:** los recuentos de abajo **caducan en el
instante en que se publican** (`Trend 202`). `c42` nominó este plano con «0 de 8 tokens y sin un solo
hit que clasificar»; **hoy esos mismos tokens dan 29 hits y los 29 son metatexto de la propia KB.**
⇒ **Quien lea esta tabla en `c44` DEBE re-medir y clasificar por ROL, no fiarse de estas cifras.**

| candidato | especialidad | órgano | procedimiento | ARTEFACTO/FORMATO | veredicto |
|---|---|---|---|---|---|
| **Salud mental comunitaria** | `psychiatr` · `mental health` | — | `PHQ-9` · `GAD-7` | `FHIR questionnaire` | ✅ **candidato limpio: permiso ANCHO y dataset CERRADO** |
| Podología / pie diabético | `podiatr` · `diabetic foot` | `foot` | `ulcer grading` | `SINBAD` · `WIfI` | ⚠️ `foot` y `ulcer` exigen anclaje; **`gait` YA censado en `c42`** |
| Nutrición clínica | `nutrition` | — | `MUST` · `NRS-2002` | `LOINC` | 🔴 `nutrition` es vocabulario nuclear de fitness |
| **Función respiratoria** (este pase) | `spiromet` = 0 → **29 tras publicar** | — | — | `spiroxml` = 0 | 🔴 **ERA virgen: 29 de 29 hits, ni una fila de censo** |

**Recomendación razonada: SALUD MENTAL COMUNITARIA.** 🥇 **No por estar vacía, sino porque es la celda
que DISCRIMINA el confundido que este pase declaró y no pudo separar** (§4 del sobre `c43`): «permiso
para tocar al paciente» frente a «existencia de dataset público». **La salud mental comunitaria tiene
permiso ANCHO (cribado por cuestionario, sin aparato, administrable por no clínicos) y dataset
CERRADO (el dato de salud mental es la categoría más protegida de todas las legislaciones medidas por
esta KB).** La espirometría tenía los dos anchos y por eso no separó nada.

⚠️ **Avisos entregados CON la nominación, medidos por adelantado:**

(a) 🔴 **`PHQ-9` y `GAD-7` llevan dígito y guion: pasan la regla 2 por longitud, pero `fev1 ⊂ fev19` de
este pase demuestra que el dígito NO protege de la subcadena.** Lanzar con control de cabeza.
(b) 🔴 **Regla 10 obligatoria en la pareja latina**: `salud mental`, `depresión`/`depresion`,
`ansiedad` — y comprobar `ansi ⊂ ANSI` (norma) y `dep ⊂ dependency` **antes** de censar.
(c) 🔴 **La especie 203 (codenombre metafórico) es de esperar con fuerza aquí**: «mental», «mood»,
«anxiety» y «therapy» son nombres apetecibles para software. **Sellar la ESPECIE y dejar el EJEMPLAR en
blanco** — este pase acertó así con el blend (`Asthmaphobia`) por sexta vez consecutiva.
(d) 🔧 **Censar por `sort=updated` ADEMÁS de `sort=stars`** (`P43-3`), o se repite el cementerio de este
pase.


---

## Pase 2026-12-16 (c44) — lectura CRUZADA del plano de la **DEGLUCIÓN**: ninguna región tiene a la vez código, dato y regla

**La aritmética regional de este plano, puesta junta, dice algo que ninguna celda dice sola:**

| región | **código** | **dato público** | **regla específica** |
|---|---|---|---|
| **North America** | 🔴 ninguno propio | 🥇 **NHIS 2022/2025 (CDC/NCHS)**, 3 repos | 🥇 estados + Joint Commission/CHAI + PCCP de la FDA |
| **EMEA** | ⚠️ **uno**, y es un capítulo estudiantil de IEEE EMBS (E-JUST, Egipto) | 🔴 ninguno | 🥇 AI Act + MDR, **con la fecha de alto riesgo aplazada a 2028** |
| **APAC** | 🥇🥇 **los dos mejores activos del plano** (Hong Kong) + plataforma (Australia) | 🔴 ninguno | ⚠️ Singapur v2.0, Corea, Japón — **sin norma unificada** |
| **LATAM** | 🥇 **la única plataforma MIT viva y desplegable** (Brasil, ILPI) | 🔴 ninguno | 🥇🥇 **CFM 2.454/2026 exige registrar y comunicar — encaja con la arquitectura obligada** |

⇒ 🥇🥇🥇 **SEXTA CONFIRMACIÓN DE LA LEY REGIONAL DE LA FLOTA, y la más nítida hasta ahora: una región no es
delgada, es delgada EN UN EJE.** Aquí los tres ejes están **repartidos en tres continentes distintos** y
**ninguna región los reúne**. 📌 **Consecuencia operativa directa: un encargo de disfagia es NECESARIAMENTE
multirregional — el dato de prevalencia se saca de NA, el sustrato de código de APAC, la plataforma de
LATAM, y el encuadre regulatorio de donde esté el cliente.** Esto no es un adorno de propuesta: es la
razón por la que una studio global puede cotizarlo y un proveedor local no.

🔴 **MONOCULTIVO DE EVIDENCIA, reproducido por tercera industria consecutiva:** de las cuatro celdas
regionales, **sólo NA y EMEA se apoyan en instrumentos publicados por el propio regulador o acreditador**
(FDA, Joint Commission/CHAI, Reglamento (UE) 2026/1744, MDR). **APAC y LATAM se apoyan en rastreadores y
blogs sectoriales**, y las cifras de mercado globales (3,7 B USD, ×2,5; 22 %→42 % de adopción) vienen de
**capital riesgo que vende el mercado que mide.** **No es razón para descartarlas; es razón para decirlo en
la propuesta.**

🔴 **Y el hueco transversal del plano, declarado entero: no existe NINGÚN organismo de norma con activo
abierto.** El censo de cuerpo de norma de `44-P3` (IDDSI.org, ASHA, ESSD) y de proveedor (Nestlé Health
Science/ThickenUp, Nutricia, Fresenius Kabi, Flavour Creations) **no devolvió un solo repositorio
permisivo, mantenido y con tracción de ninguno de ellos.** **El marco IDDSI es global y su implementación
abierta no existe en ninguna región** — lo más cercano es `rayc0/iddsi-open`, que **tiene 0★ y publica que
su propio clasificador no es seguro.**

---

## Pase 2026-12-19 (`c46`) — lectura CRUZADA del plano de la **INCONTINENCIA**: cada región tiene UNA pieza y ninguna tiene dos

### Oportunidades by region — el mapa de ROLES, que es lo que este plano enseña

> Las cuatro secciones regionales de arriba llevan su `#### Pase 2026-12-19 (c46)` con el detalle.
> Esto es la lectura cruzada, y se escribe **después** de las cuatro, nunca en su lugar.

| región | lo ÚNICO que tiene y nadie más | lo que le FALTA | masa ★ |
|---|---|---|---|
| **North America** | **la cadena de pago** (`PSI 03 → PSI 90 → Total HAC Score → −1 %`) y **las reglas del pagador en CQL** | el instrumento clínico está a **0★ y 20 meses sin push**; `MDS 3.0` = **0** implementaciones | **~620** (86 %) |
| **EMEA** | **la norma** (arquetipo ICIQ-UI SF, `uk.org.clinicalmodels`) y **el único dataset** (PFUS1, España) | **encuesta poblacional propia**: su bootcamp entrena sobre **NHANES** | ~66 (9 %) |
| **APAC** | **el producto como SENSOR** (pañal inteligente, `CareLink-AI`) y **el único campo de continencia en una plataforma viva** (`CARE`, `bladder_drainage`) | norma, dataset y cadena de pago; **Japón y Australia sin un solo artefacto** | ~14 (2 %) |
| **LATAM** | **hardware propio** (`dynapelve`, dinamómetro perineal de bajo coste) | **fichero de licencia** — literalmente; y la cabeza de su canal lingüístico es **publicidad de suplementos** | **0** |

🥇🥇 **LA FRASE QUE RESUME EL PLANO, Y ES COMPROBABLE CELDA A CELDA: NINGUNA REGIÓN TIENE A LA VEZ NORMA,
DATO, PRODUCTO Y PAGO.** `c44` concluyó algo parecido en deglución («ninguna región tiene a la vez código y
cobertura»); aquí la fragmentación es **de cuatro piezas y cada una vive en un continente distinto**.
📌 **La oportunidad de integración es exactamente ésa: la receta `P46-1` cose la pieza de EEUU (pago) con la
de EMEA (norma) y la de APAC (producto), y la pieza que sobra es la de LATAM porque no tiene licencia.**

### La estructura de la oferta, medida (no supuesta)

| consulta | `total_count` | cabeza |
|---|---|---|
| `incontinence` | **82** | `rubyforgood/human-essentials` (602★, MIT) — **inventario de un banco de suministro** |
| `incontinence in:name` | 42 | — |
| `continence` | 25 | 0★ casi íntegro; un `Unlicense` que es un **bashrc de Kali Linux** |
| `bladder diary` | 24 | `younjungpark/bladder-diary` (2★) — **22 de 24 a 0★** |
| `voiding diary` | **8** | todo 0★ |
| `pelvic floor` | 128 | `core-coach-pwa` (56★, sin licencia) |
| `urodynamics` | 23 | 1★ máximo |
| `uroflowmetry` | 27 | 2★ máximo |
| `nocturia` | 19 | **0★ en los 8 primeros** |
| `enuresis` | 10 | 1★ máximo |
| `overactive bladder` | 10 | **0★ en los 8 primeros** |
| `fecal incontinence` | **2** | uno es una broma escatológica |
| `ICIQ questionnaire` / `MDS 3.0 nursing home` / `continence assessment` | **0 / 0 / 1** | — |
| `incontinence agent` / `continence agent` / `incontinence LLM` / `continence mcp` / `bladder mcp server` | **0 / 0 / 0 / 0 / 0** | **no hay capa agéntica** |

**Controles (deuda 9):** positivo `tutorial in:name` = 788.624, `awesome in:name` = 154.811;
negativo `zzqxincontinence in:name` = 0. **El canal está vivo y sabe decir cero.**

### Masa por ROL — la tabla que sustituye a «masa por licencia»

| rol (`3043-R1`) | ★ | % masa estricta |
|---|---|---|
| **distribuidor** (banco de suministro, tercer sector) | **612** | **85,2 %** |
| consumidor (apps de Kegel / diario) | 98 | 13,6 % |
| normalizador (openEHR, HL7-BE, `urogynScorer`) | 62 | *contenedores* |
| absorbedor (pagador: CMS, Da Vinci) | 14 | *contenedores* |
| investigador (PheKB, PFUS1, LATAM) | 14 | 1,9 % |
| fiscalizador (ANS Francia) | 1 | 0,1 % |
| *(sujeto no clínico: mod de videojuego)* | *(31)* | *fuera del plano* |

**Masa ampliada 801★ / estricta 718★** (la diferencia son los **7 CONTENEDORES**).
**Licencia modal = NINGUNA (18 de 35), tercer pase consecutivo.**
**Masa permisiva 622★ = 77,7 %… de la cual 602★ son UN repo.** 🔴 **Sin él: 20★ permisivos de 116★ = 17 %.
Citar el 77,7 % sin decir eso sería mentir con una cifra verdadera.**

### ⚠️ Marcado explícitamente como NO CITABLE en este pase

- El **período de desempeño FY2026** del HACRP y el **peso final exacto** de `PSI 03` (dos fuentes dan
  0,3080 de numerador y ~0,22 final; **`cms.gov` bloqueado**).
- La **Res. 1644 de 2026** colombiana (fuente secundaria truncada).
- Cualquier colocación regional por **geografía del propietario**: `users/{login}` denegado, 10.º pase.
- Las cifras de adopción (NVIDIA 69/22, AMA 81 %, HIMSS 46 %, Roche 30 %): **todas secundarias**.

---

## Pase 2026-12-19 (`c47`) — lectura CRUZADA del plano de la **ADHERENCIA A LA MEDICACIÓN**: la región que tiene el DINERO no tiene el CÓDIGO, y la que tiene el FORMATO no tiene la MASA

> Censo de **54 repos on-plane**, **506★ en total**, **54/54 URLs verificadas vivas**, licencias leídas
> por bytes. Colocación regional **sólo por afiliación documentada** (`gh api users/{login}` **denegado,
> 11.º pase**: *«sessions are bound to their configured repositories»*).

### 🥇🥇 La distribución del plano, POR ROL — y por qué una sola mediana era la pregunta equivocada

`c46` legó `3046-R4`: *un umbral es una hipótesis, no un filtro; mide la distribución antes de cortar.*
Este pase la obedeció… y **selló «la mediana del plano es 0» y salió 2.** La lección no es el número:

| Rol (`3043-R1` de `financial`) | n | **mediana ★** | suma ★ | permisivos | líder |
|---|---|---|---|---|---|
| **fiscalizador** | 1 | **95** | 95 | **0/1** | `CMSgov/qpp-measures-data` |
| obligado | 3 | 9 | 96 | 2/3 | `langcare/langcare-mcp-fhir` (80★) |
| consumidor | 19 | 6 | **183** | 11/19 | `saad2134/dosezy` (47★) |
| agente | 3 | 2 | 21 | 1/3 | `tirth-patel06/MedSync-AI` |
| implementador-de-norma | 4 | 2 | 7 | **4/4** | `oika/jahis-okusuri-unifier` |
| normalizador | 9 | 1 | 29 | 1/9 | `HL7/cqf-recommendations` |
| absorbedor | 3 | 1 | 3 | 2/3 | `mimilabs/mimi-example-library` |
| **analista** | 8 | **0** | 66 | 2/8 | `ddediu/AdhereR` (33★, **GPL**) |
| **analista-imagen** | 4 | **0,5** | **6** | 3/4 | `suneettipirneni/pill-identification` |

📌 **La mediana del plano NO es un número: es un RANGO de 0 a 95 según el rol.** Mi sello de «0» era
correcto **para el rol `analista`** y falso para el plano. ⇒ **`3047-R2`** (en `intel/trends.md`).
🥇 **La cifra transportable no es la mediana: es el RANGO DE MEDIANAS POR ROL**, y aquí es `0..95`.

### El mapa de roles, leído de una vez

- **El que PAGA no publica licencia.** `CMSgov/qpp-measures-data` es el nº 1 del plano (95★), está vivo
  (push de ayer) y **no otorga nada**: `manifiesto-sin-grant`. **0/1 permisivo en su rol.**
- **El que IMPLEMENTA LA NORMA es el único rol 100 % permisivo (4/4)** — y tiene **7★ de 506 (1,4 %)**.
  🥇 **Para Globant es la celda más adoptable del plano y la menos poblada: es exactamente donde entra
  una consultora.**
- **El que ANALIZA tiene mediana 0 y su líder es GPL.** La métrica con la que se paga la calcula gente
  con 0★; la referencia académica no es incorporable.
- **El absorbedor PUBLICA**, confirmando a `c46` contra `3043-R1` de `financial`: `phcanalytics/…RocheDiagnostics`
  (**Roche**, MIT, ML de no-adherencia a tamoxifeno), `mimilabs/mimi-example-library` (Apache-2.0,
  `ahrq/meps_event_prescribedmeds/med_adherence_gaps.sql`), `wm-watson/Medicare_Copay_Cap`.
  **Los tres por `search/code`; CERO por `search/repositories` ⇒ `47-P5` ✅ en sus dos conyuntos.**

### Oportunidades por región

#### North America — vender la MÉTRICA, no el modelo; y el reloj regulatorio corre en contra

El eslabón de pago es el más fuerte de toda la sanidad abierta que esta KB ha medido:
`PDC → Medication Adherence (diabetes / hipertensión RASA / colesterol estatinas) → Star Ratings de Part D
→ Quality Bonus Payment`. **Según se informa** (AJMC, 2026-09) las tres medidas son de **peso TRIPLE** en
2026; **según se informa** (Becker's) pasan a **peso SIMPLE con ajuste de riesgo en 2027**, publicadas el
**2026-10-08**. ⚠️ **Ninguna confirmada en primario: `cms.gov` lleva 27 pases rechazando a esta flota.
Se publican las dos y no se elige.** Adopción medida: **81 % de los médicos de la encuesta AMA 2026** usa
IA; **22 % de las organizaciones** usa herramientas de dominio (sistemas de salud 27 %, ambulatorio 18 %,
**pagadores 14 %**); Norteamérica = **44,5 %** del mercado global de IA en salud.
**La oportunidad:** el pagador tiene el dinero y **no tiene el código** — el cálculo de PDC vive en dos
repos de 0★ y un `dbt` sin licencia. El encargo defendible es **la métrica auditable y reproducible**,
no un predictor. **Riesgo a decir en la propuesta: el peso de la medida cambia en 2027.**

#### EMEA — vender el **documento estatutario**, que es lo único permisivo y portable del plano

🥇 **La región tiene la pieza más limpia del mundo en este plano y casi nadie la ha tocado.** Alemania
legisló el *Bundeseinheitlicher Medikationsplan* y existen **tres implementaciones permisivas**
(`bmp-reader` MIT, `swift-medikationsplan` MIT, `medikationsplan-generator` Apache-2.0) **con 2, 2 y 0★**.
Bélgica publica el vocabulario del **porqué** de la no-adherencia en **CC0**
(`hl7-be/medication`, `AdherenceStatusReason.fsh`). Contexto: la Comisión Europea (estudio de marzo 2026)
reporta que **el 94 % de los proveedores usa o planea usar IA**, y que de **690** vendedores de salud
digital **196 son de la UE27 frente a 345 de EE. UU.**; el **AI Act** impone supervisión humana,
transparencia y documentación a los sistemas de alto riesgo.
**La oportunidad:** un agente que lea y escriba el BMP funciona **en cualquier consulta alemana sin
negociar integración**. Es portabilidad por ley, no por API. **Lo que NO hay: ni un solo artefacto
permisivo que CALCULE adherencia en EMEA** — el formato está cubierto, la métrica no.
🔴 **Hueco declarado por medición: Nórdicos, Italia, España y Francia — buscados y SIN artefacto on-plane.**

#### APAC — el hueco deja de ser «ausencia de medición»: AHORA ESTÁ MEDIDO, y hay norma

🥇🥇 **`c46` dejó escrito que el hueco de APAC era, en parte, no haber buscado en los idiomas de la
región. Este pase pagó esa deuda y la región NO estaba vacía:**

| idioma | consulta | total | lo que aparece y el inglés no ve |
|---|---|---|---|
| 🇯🇵 ja | `お薬手帳` | **30** | 🥇 [`oika/jahis-okusuri-unifier`](https://github.com/oika/jahis-okusuri-unifier) (**MIT**) implementa el **formato JAHIS** de libreta electrónica de medicación — **instrumento normativo nacional** |
| 🇯🇵 ja | `服薬` | **80** | `wanderwildwood/fukuyaku` (GPL-3.0, push 2026-12-18), `kutahiru/okusuri_nondene` (app familiar), `KhinKhinTar/okusuri-memo` |
| 🇨🇳 zh | `服药提醒` | **88** | [`jiantous/anfu-pill-reminder`](https://github.com/jiantous/anfu-pill-reminder) **17★, MIT real con descargo clínico bilingüe dentro del LICENSE**; `niminjian/MedicineRemind` (Apache-2.0) razona desde **«100.000 mayores de 65 a urgencias al año por mal uso de fármacos»** |
| 🇰🇷 ko | `복약` | **133** | `AI-HealthCare-07/da-ol` (8★, push 2026-12-18), `team-medeasy/medeasy-frontend` (6★, **para población digitalmente excluida**), `Central-MakeUs/Yakssok_Server` (5★, premiado), `dev-ant/advanced-now-medicine-android` (**MIT**, app de adherencia **para mayores**) |
| 🇮🇩 id | `pengingat obat` | **120** | `Xnuvers007/smart_medicine_reminder` (**MIT**) y 🥇 **DOS `LeprosyCare` independientes** (`meyrussandi`, `syariffhdy`): **adherencia al tratamiento de la LEPRA**, que ninguna consulta en inglés devolvería jamás |

Regulación: **Corea — AI Basic Act en vigor desde enero de 2026** (obligaciones de gestión de riesgo para
sistemas de alto impacto, sanidad incluida); **Singapur — actualización 2026 de las *AI in Healthcare
Guidelines*, centrada en asignar RESPONSABILIDAD más que en aprobar producto**; **China codificando IA
médica, privacidad y responsabilidad de plataforma**. Adopción: **46 %** de las organizaciones APAC
empezó su programa de IA en los **últimos 12 meses** (HIMSS, 13 mercados) y **sólo ~30 % de las pruebas de
concepto llega a producción clínica** (Roche).
**La oportunidad:** **Japón es la puerta y el formato JAHIS es la llave.** Corea tiene mandato de gestión
de riesgo y aplicaciones de adherencia **orientadas a mayores y a población excluida** — encargo de
accesibilidad, no de modelo. **Indonesia tiene un vertical propio (lepra) que nadie está sirviendo.**
🔴 **Hueco declarado: no se buscó en tailandés, vietnamita, hindi ni tagalo.**

#### LATAM — mucha gente construyendo lo mismo, cero licencia y cero norma; la excepción es la TUBERCULOSIS

Medido: `adesão medicamentosa` ⇒ **11** repos, `recordatorio medicamentos adherencia` ⇒ **9**.
**Los 20 tienen ≤ 1★** y la mayoría son **TCC, PET-SAÚDE y proyectos de asignatura**
(`Hyuzei/…Adesao-Medicamentosa-de-Idosos-` es literalmente un TCC; `JeanLRG/Lembre_Bem-PET-SAUDE`;
`camilofrnv/GalaxyWatch-Adherencia`, push 2026-12-17, es un «Proyecto»).
**Permisivos reales:** [`M-Luan-B-S/Smart_Pill_Box`](https://github.com/M-Luan-B-S/Smart_Pill_Box) (**MIT**,
ESP32+FreeRTOS, 1★), [`samanthaferri/moodicare`](https://github.com/samanthaferri/moodicare) (MIT, 0★),
[`jeferun/TiMed`](https://github.com/jeferun/TiMed) (MIT, 0★).
🥇 **Y la pieza que justifica un encargo:** [`SergioRMSilva/…Video-Directly-Observed-Therapy`](https://github.com/SergioRMSilva/Automatic-Therapeutic-Adherence-in-Tuberculosis-Through-Video-Directly-Observed-Therapy)
(**Apache-2.0**, push 2026-12-07) — **vDOT de tuberculosis, el único artefacto del plano que automatiza una
obligación de salud pública con presupuesto**.
Contexto: **no hay líder dominante** de healthcare AI en la región; los ministerios de **Argentina, Brasil,
Chile y Colombia** han lanzado iniciativas; en Brasil la **Resolución de IA del CFM** se solapa con el
régimen de dispositivos de **ANVISA**; frenos citados: capital temprano limitado, regulación fragmentada y
desconfianza en salud digital.
**La oportunidad:** **no vender app de recordatorio — hay veinte y ninguna tiene usuarios.** Vender
**(a)** el programa de TB con vDOT sobre OpenMRS, y **(b)** poner licencia y mantenimiento a lo que ya
existe. 🔴 **Hueco declarado: México, Perú y Centroamérica buscados SIN artefacto on-plane permisivo.**

### 🔴 Lo que este pase NO pudo colocar, declarado

- **Ningún repo colocado por geografía del propietario.** `users/{login}` denegado (11.º pase) ⇒ toda la
  colocación descansa en **afiliación documentada dentro del repo o su organización** (idioma del README,
  nombre de la norma implementada, organización propietaria). `Ha1baraA11/MedVision_RAG` aparece en los
  censos **japonés y coreano a la vez** y se declara **NO COLOCABLE**.
- **Cero texto normativo primario.** `cms.gov`, `hl7.org`, `ahrq.gov`: hosts bloqueados, **27.º pase**.
  Los pesos de las Star Ratings y las fechas regulatorias son **de fuente secundaria y así se escriben**.

## Pase 2026-12-23 (`c48`) — lectura CRUZADA del plano de la **NUTRICIÓN CLÍNICA**: cada región resolvió **una pieza distinta del mismo problema** y ninguna tiene dos

> Sobre `compose/predictions_c48.md` sellado **13.454 B / `56189b6f9a5c` / 2026-12-23T02:38:34Z**,
> antes de la primera búsqueda on-plane. Censo **28 repos / 809★**, 28/28 vivos, 3/3 controles muertos.

### La tabla que resume el plano

| región | la pieza que TIENE | la pieza que le FALTA | licencia de su pieza | ¿reutilizable? |
|---|---|---|---|---|
| **North America** | **la CODIFICACIÓN** (agente CDI que persigue la co-firma del médico) + el benchmark de imagen | el cuidado | **Apache-2.0** / sin licencia | ✅ el agente · ❌ el dataset |
| **EMEA** | **el FORMULARIO** dentro de un EMR del NHS + el techo de imagen clínica | el mantenimiento | **AGPL-3.0** / `NOASSERTION` | ❌ ninguna |
| **APAC** | **el INSTRUMENTO** (NRS-2002, MNA) + la única PRESCRIPCIÓN | la tracción (5★ y 2★) | **Apache-2.0** / **MIT** | ✅ las dos |
| **LATAM** | **el REGISTRO POBLACIONAL** (SISVAN, SIVIGILA) | el hospital de adultos, entero | GPL-3.0 / MIT | ⚠️ copyleft el mejor |

🥇 **Cuatro regiones, cuatro piezas, cero solapamiento — y la única región cuyas dos piezas son
PERMISIVAS Y ESTÁN VIVAS es APAC, que es la que menos estrellas tiene.** La región con el activo más
estrellado del plano (NA, 424★) lo tiene **sin licencia y muerto**; la que mejor resolvió el problema
clínico (EMEA) lo tiene **en AGPL y sin push desde 2020**.

### Opportunities — el encargo que esto crea, por región

- **North America.** Vender **la co-firma**, no la nutrición. El agente CDI de
  [`ajhcs/healthcare-agents`](https://github.com/ajhcs/healthcare-agents) ya codifica los criterios de
  ASPEN/AND bajo Apache-2.0: el trabajo es conectarlo al EMR y **medir el delta de CC/MCC capturados**.
  Es el único punto del plano con ROI calculable en dólares desde el día uno.
- **EMEA.** **No resucitar openMAXIMS.** Extraer la *forma* de su formulario de cribado (que es conocimiento
  de dominio, no código) y reimplementarla sobre `medical-calc-mcp` (Apache-2.0). **Y el hueco que nadie
  ha tocado: el `MUST`, instrumento estándar del Reino Unido, no está implementado en ningún sitio.**
- **APAC.** **Contribuir aguas arriba de `medical-calc-mcp`** —tiene 5★, se pushea cada pocos días y le
  faltan GLIM, MUST, SGA y SNAQ. Es la intervención más barata del plano: cuatro ficheros en el patrón de
  los 100 que ya existen, en un repo Apache-2.0 que la flota ya ha verificado.
- **LATAM.** Partir del **registro, no del hospital**: SISVAN y SIVIGILA son los asideros reales y
  [`sustentarea/nutritional-status`](https://github.com/sustentarea/nutritional-status) ya los parsea.
  🔴 **Y decir en la propuesta que el hueco hospitalario de adultos es TOTAL en la región** — eso es
  oportunidad, no defecto del censo.
- **Global / cross-region.** El componente ausente en las cuatro: **la medición de la INGESTA REAL**
  (`dietary intake assessment image` = **0 repositorios en todo GitHub**). Es lo único que la cámara del
  plato podría dar al hospital, es lo que el cribado necesita como entrada, y **no existe en ninguna
  región, en ninguna licencia, con ninguna tracción.**

### 🔴 Dos conflictos de fuente, impresos POR DUPLICADO y NO promediados

1. **Licencia de ERPNext**: una página de *vendor* la da por **MIT**; Medevel la da por **GPLv3**.
   Esta KB la midió **GPL-3.0** en `c47`. **Se imprimen las tres y no se resuelve desde aquí.**
2. **Tamaño del mercado de IA sanitaria en NA**: una firma lo sitúa en **5,83 B USD (2025) → 7,33 B (2026)
   → 23,07 B (2031)**, mientras las cifras globales de IA agéntica sanitaria que esta KB ya tenía
   censadas difieren **por un factor de 2×** entre firmas. **Usar la dirección, no el punto.**

## Pase 2026-12-23 (`c49`) — lectura CRUZADA del plano de la **DESHIDRATACIÓN / BALANCE HÍDRICO**: **cuatro regiones, cuatro sujetos distintos y CERO obligados** — y eso explica, por sí solo, por qué el plano no tiene código

### 1. Las cuatro regiones eligen cuatro sujetos y ninguna repite

| región | sujeto del plano | instrumento | ¿obliga a hidratar? |
|---|---|---|---|
| **North America** | **anciano institucionalizado** | MDS 3.0 QM Manual **v19.0** (2026-12-01, vigente 2027-01-01) | 🔴 **NO** — no existe medida de deshidratación; el manual **retira 14 medidas** |
| **EMEA** | **adulto hospitalizado** (vía nutrición) | **NICE CG32** (2006, act. 2017-08-04) | 🔴 **NO** — y **el borrador de 2005 SÍ la trataba**: se retiró |
| **APAC** | 🥇 **TRABAJADOR** | Ordenanza de Seguridad e Higiene Industrial de Japón, **vigente 2025-06-01, CON MULTA** | 🔴 **NO** — obliga a vigilar WBGT y a avisar; *«las medidas concretas no están prescritas por la ley»* |
| **LATAM** | **NIÑO** | Protocolo **municipal** de Río (`PTC.DEA.005`) + SRO OMS | 🔴 **NO** — no hay norma nacional 2026 |

🥇🥇🥇 **`49-P2` acierta el reparto de SUJETOS 4/4 —cuatro sujetos, cero solapamientos— y se refuta a sí misma
en el DEBER: ni una sola de las cuatro regiones obliga a hidratar.** La predicción decía *«discrepan en el
paciente, no en el deber»*; lo medido es **«discrepan en el paciente, y NO HAY deber en ninguna»**.

### 2. 🥇🥇🥇 Y eso es la tesis del pase: **la pobreza de código la explica el OBLIGADO, no la cámara ni el dueño**

El sobre selló un duelo entre `3048-R4` (*el aparato ya pagado produce el substrato*) y `H-c38` (*lo explica
el dueño*). **El duelo no lo gana ninguna de las dos, y el falsador de `49-P3` se cumplió literalmente:**
**los dos lados tienen el mismo perfil de titular.** El lado de laboratorio —que es el aparato ya pagado y ya
reembolsado en cada EMR del mundo— produce `serum osmolality` = **3 repos, los tres a 0★**, dos de ellos del
mismo autor. El lado de cabecera produce **1 mockup (2★, sin licencia)** y **1 hoja MIT de 0★**.
**Ambos: estudiante. `3048-R4` acierta la DIRECCIÓN (el único artefacto con tests es de laboratorio) y no
explica la MAGNITUD; `H-c38` explica por qué `medical-calc-mcp` es la excepción (un titular que mantiene 100
calculadoras con tests) y no explica por qué el plano entero está vacío.**

🔑 **Lo que sí lo explica está medido arriba y es la tercera variable, la que esta KB ya conocía y estos dos
sobres habían dejado de mirar: NO HAY OBLIGADO.** `c16` lo nombró («obligado privado, fecha vencida»), `c24`
y `c25` lo confirmaron como **quinta precondición**. Compárese con `c48`, el plano contiguo: allí la
desnutrición **tiene** obligado —la **co-firma del médico** sobre el diagnóstico del dietista, con ROI en
dólares— y por eso tiene agentes de CDI. **Aquí nadie está obligado a nada y el resultado es 0-2★,
sin licencia y un mockup.** ⇒ **`3049-R6`: cuando un plano tiene aparato pagado (`3048-R4` satisfecha) y
titulares capaces (`H-c38` satisfecha) y AUN ASÍ no tiene código, lo que falta es el DEBER. Las dos hipótesis
recientes son necesarias y ninguna es suficiente.**

### 3. Huecos verificados de este pase

- **`3049-G1`** — **Ninguna fuente primaria normativa leída, 9.º pase de esta KB y declarado, no heredado.**
  Toda cita (MDS 3.0 v19.0, NICE CG32 y su borrador de 2005, ordenanza japonesa y guía MHLW, `PTC.DEA.005`,
  SRO de la OMS) es **extracto servido por el buscador** y está marcada así en cada punto.
- **`3049-G2`** — **El dato que decide el titular de EMEA no está leído en la fuente:** que el borrador de 2005
  de CG32 tratara la hidratación y la publicada no, viene de un fragmento. **Es la pieza más barata y más
  urgente de cerrar del pase**, porque sobre ella descansa el argumento «se desreguló, no está sin regular».
- **`3049-G3`** — **No se comprobó si existe medida de deshidratación en la lista completa de *Nursing Home
  Compare*;** se comprobó que **el manual v19.0 no la menciona**. No es lo mismo y no se mezcla.
- **`3049-G4`** — **Japón sin lengua original** (la ordenanza y la guía MHLW se leyeron en inglés). Mismo
  hueco que `c44` midió para la disfagia, donde el artefacto sólo aparecía en japonés ⇒ **es probable que haya
  activos de golpe de calor invisibles en inglés.**
- **`3049-G5`** — **Cero fuentes primarias de LATAM**; el protocolo de Río se cita por su identificador, no por
  su texto. **Quinto pase consecutivo de la flota con este hueco.**
- **`3049-G6`** — **La muestra de 10 repos se eligió A MANO** a partir de 11 sondas. No es un censo exhaustivo
  y no se presenta como tal.
- **`3049-G7`** — **`nutrición parenteral` (29 repos, cabezas sin leer) sigue sin medir**, nominado por `c48`
  y tampoco pagado aquí: este pase gastó su presupuesto en refutar la nominación principal.

### 4. Nominación para `c50`, con su propia comprobación

**Candidato PRIMERO: la ÚLCERA POR PRESIÓN — pero NO como plano virgen.** Está medido arriba que `c45` ya lo
cubrió bajo «herida crónica». **Lo que queda abierto y es barato: `45-P4` lleva CINCO confirmaciones de que no
hay estadificador NPIAP permisivo, vivo y con tests. `c50` debe intentar REFUTARLO con el canal que este pase
estrenó —`ls-tree` sobre calculadoras generales, no sondas por nombre de plano— porque es exactamente el
canal que encontró el instrumento en `c48` y en `c49`.** Comprobación: **mirar si `medical-calc-mcp` trae
`braden.py` ANTES de censar nada.** Si lo trae, cinco pases de «no existe» eran un fallo de CANAL, no un
hecho del mundo.
**Candidato segundo: `fragilidad` / sarcopenia — y va con AVISO DE NO VIRGINIDAD ya escrito** (`49-P8`:
`fragilidad`=0 pero `sarcopenia`=19 en 7 de 8 ficheros, medido por `c48`).
**Medido ya aquí, para que `c50` no lo re-mida: `braden.py` NO se buscó en `medical-calc-mcp`. Se nombra sin
medir y se dice.**

## Pase 2026-12-24 (`c50`) — lectura CRUZADA del plano de la **ÚLCERA / LESIÓN POR PRESIÓN**: **el obligado más caro, más antiguo y mejor nombrado de esta KB produce UN repo adoptable — exactamente los mismos que un plano SIN obligado**

### 1. Las cuatro regiones, puestas una al lado de la otra

| Región | Qué pone | Instrumento | Repos del plano | Adoptables |
|---|---|---|---|---|
| **North America** | 🥇 **LA PENALIZACIÓN** | HAC / `PSI 03` → **1 % de ingresos Medicare**; eCQM **`CMS826v3`** | 2 | **0** |
| **EMEA** | 🥇 **LA NORMA** (cogobernada) | Guía internacional **4.ª ed. 2026**, gratis y **no reimprimible** | 2 | **0** |
| **APAC** | 🥇 **EL DEBER MÁS ANTIGUO Y EL CÓDIGO** | Tarifa japonesa **desde oct-2002**, −50 ¥/paciente/día | **5** | **1** |
| **LATAM** | 🥇 **EL CÓDIGO LOCAL, SIN LICENCIA** | Minsal **`NT234`** (dic-2026); ANVISA **`NT 05/2023`** + `RDC 36/2013` | **~19** (es/pt) | **0** |

### 2. 🥇🥇🥇 Y esa tabla REFUTA la tesis con la que `c49` cerró: **el obligado NO explica la pobreza de código**

`c49` concluyó, con el plano de la deshidratación, que **«la pobreza de código la explica el OBLIGADO, no
la cámara ni el dueño»**: aquel plano tenía **cuatro regiones, cuatro sujetos y CERO obligados**, y **1
activo adoptable**. **`50-P4` puso esa tesis a prueba en su primera réplica eligiendo el plano contrario:**

- **Este plano SÍ tiene obligado, y del caro:** EE. UU. retira **el 1 % de los ingresos de Medicare** al
  cuartil peor (**~25 % de los hospitales** penalizados); **Japón lleva descontando desde 2002** y financia
  un **rol dedicado** desde 2006; **Chile publicó su pauta este mismo mes**; **Brasil obliga a notificar
  desde 2013**. **Es el obligado mejor nombrado que esta KB ha medido en 50 pases.**
- **El listón sellado era ≥ 3 repos a la vez permisivos, ≥ 2★ y empujados en 12 meses.**
- **Resultado medido, tras barrer `license:mit` y `license:apache-2.0` sobre los DOS términos más
  `bedsore`: exactamente UNO** (`JH-Kxx/Ulcer-Prevention-AI-System`, MIT 1.065 B, 2★, 2026-06-11).
- ⇒ 🥇🥇🥇 **`50-P4` REFUTADA, y con ella `H-c49`. Un plano con el obligado más caro del mundo y un plano
  sin obligado ninguno producen EL MISMO NÚMERO DE ACTIVOS ADOPTABLES: UNO.** El obligado no era la
  variable.

### 3. 🥇🥇 Entonces, ¿qué sí lo explica? Lo que este pase puede sostener con lo medido

**No se propone un eje nuevo para que el próximo pase lo herede sin probarlo** (`3049-R1`). Se deja lo que
las mediciones de ESTE pase soportan, y nada más:

1. **El deber se descarga DENTRO del sistema propietario.** `CMS826` es una **eCQM calculada sobre el EHR**:
   el hospital la cumple porque **Epic u Oracle la computan**, no porque alguien publique un estadificador.
   **Donde el deber es satisfecho por el incumbente, el tier abierto no tiene función que cumplir** — y eso
   es compatible con que el deber sea carísimo.
2. **El instrumento del plano es OBSERVACIONAL, no analítico.** Braden son **seis subescalas que un
   profesional observa a pie de cama**; no hay analítica que la alimente. **Por eso el canal `ls-tree` sobre
   calculadoras generales devolvió 0 rutas en 1.278 ficheros** (`3050-R1`).
3. ⇒ **Las dos juntas predicen algo COMPROBABLE y por tanto refutable: un plano cuyo deber se cumple dentro
   del EHR y cuyo instrumento es observacional tendrá tier abierto pobre AUNQUE el deber sea caro.**
   **Se deja como hipótesis a probar, NO como conclusión de este pase.**

### 4. Huecos verificados de este pase

- **`3050-G1`** — **Ninguna fuente normativa primaria leída, 10.º pase consecutivo.** Toda cita (guía
  internacional 4.ª ed., HAC/`PSI 03`, `CMS826v3`, tarifa japonesa de 2002 y complemento de 2006, `NT234`,
  `NT 05/2023`, `RDC 36/2013`) es **extracto servido por el buscador** y va marcada así en cada punto.
- **`3050-G2`** — **No se sondeó el plano bajo `norton`, `waterlow` ni `EMINA`** en las verticales: se midió
  `braden` y sólo `braden`.
- **`3050-G3`** — **De las 19 cabezas de la sonda sin comillas se descargaron 3.** El mecanismo del
  sobreconteo queda probado; **el recuento exacto de falsos, no.**
- **`3050-G4`** — **La penalización del «25 % del MBU bajo Hospital IQR desde CY 2028» es de fuente
  comercial y NO se pudo contrastar contra CMS.** No se publica como dato.
- **`3050-G5`** — **Las dos reglas de tarifa japonesas se leyeron en INGLÉS y por vía académica**, no en el
  MHLW ni en japonés. Mismo hueco que `3049-G4`.
- **`3050-G6`** — **La columna *Región* de `agents/top.md` se INFIERE** del nombre o afiliación del titular
  cuando el repo no la declara. **Es inferencia, no medición.**
- **`3050-G7`** — **La muestra de 13 repos se eligió A MANO** sobre 16 sondas. No es censo exhaustivo.
- **`3050-G8`** — 🔴 **REFORMULADO, no heredado: el texto primario LATAM está identificado, fechado y
  direccionado, y la política de red de la sesión RECHAZA los hosts** (`www.minsal.cl`,
  `proqualis.fiocruz.br`: `connect_rejected` HTTP 403; `www.internationalguideline.com`: no resuelve).
  **Deja de ser deuda de investigación y pasa a ser restricción de entorno.**
- **`3050-G9`** — 🥇 **Y una observación sobre el propio instrumento, que `3046-G10` pedía contar:
  `www.minsal.cl` devuelve `connect_rejected` HTTP 403 por `curl` y `ENOTFOUND` por `WebFetch`.
  EL MISMO HOST, DOS CLASES DE ERROR DISTINTAS.** ⇒ **la clase de error no es una propiedad del host: es
  una propiedad del instrumento, y esta KB no puede inferir existencia a partir de ella.**

### 5. Nominación para `c51`, con su propia comprobación y SIN afirmar virginidad

> `3049-R1`: la afirmación de virginidad de una nominación **no es un dato**. Así que aquí no se afirma.

**Candidato PRIMERO: el plano de la CAÍDA DEL PACIENTE HOSPITALIZADO (*inpatient falls*).** Es el hermano
exacto de este plano y por eso es el experimento correcto: **también está en `PSI 90`, también tiene eCQM de
*Hospital Harm*, también tiene escala de cribado con nombre propio (Morse, STRATIFY) y también es
observacional.** ⇒ **La hipótesis de la §3 predice tier abierto POBRE pese a deber caro. Si sale RICO, la
hipótesis muere en su primera salida, que es lo que se busca.**
**Comprobación que `c51` debe hacer ANTES de censar nada, y que este pase NO ha hecho y lo dice:**
**medir `morse fall scale` y `"fall risk"` en los ocho ficheros compilados con `\b`, y correr las sondas
ENTRE COMILLAS** (`3050-R6`) **para no heredar el sobreconteo que este pase acaba de descubrir.**
**Medido ya aquí para que `c51` no lo re-mida: NADA. Ni `morse`, ni `STRATIFY`, ni `fall scale` se han
sondeado en este pase. Se nombran sin medir y se dice.**
**Candidato segundo: `nutrición parenteral`** (29 repos, cabezas sin leer) — **nominado por `c48`, no
pagado por `c49` ni por `c50`. Tercera vez que se aplaza; si `c51` tampoco lo paga, conviene retirarlo.**

## Pase 2026-12-24 (`c51`) — lectura CRUZADA del plano de la **CAÍDA DEL PACIENTE HOSPITALIZADO**: **el mismo instrumento está JUBILADO en una región y AUDITADO en otra, en el mismo año — y por primera vez en 51 pases el vacío de código es OBEDIENCIA, no desatención**

> Sobre sellado antes de buscar: `compose/predictions_c51.md`, **9.447 B**, `sha256-12 4bedb4fc797b`,
> commit propio **`cbfc71b`**. **Puntero avanzado antes de investigar (22.ª vez).**
> **Marcador: 5 ACIERTO · 3 REFUTADA · 1 PARTIDA · 1 PARCIAL (3/4) · 1 PAGADO** (detalle en `intel/trends.md`).

### 1. Las cuatro regiones, colocadas

| región | qué pone | instrumento | ¿puede venderse un predictor? |
|---|---|---|---|
| **North America** | la **PENALIZACIÓN** y el calendario | `CMS1017v2`, eCQM reportable desde ene-2026, voluntaria | **No hace falta**: el encargo es el REPORTE |
| **EMEA** | la **NORMA**, y la usa para **apagar** el artefacto | NICE `NG249` `1.2.1.1` + registro **NAIF** | 🔴 **NO — es un PASIVO** |
| **APAC** | la **NORMA de acreditación** (no el dispositivo) | ACSQHC 2025 dentro de NSQHS *Comprehensive Care* | Sin señal; **Japón no medido** (`3051-G5`) |
| **LATAM** | el **CÓDIGO** y el **INDICADOR** | Anvisa ANPSP 2026 **Ind. 7 y 15**, Portaria MS/Anvisa nº 80 | ✅ **SÍ — es el artefacto AUDITADO** |

### 2. 🥇🥇🥇 La contradicción, que es el activo comercial del pase

**NICE `NG249` rec. `1.2.1.1` (2025) recomienda NO USAR herramientas de predicción de riesgo de caída en
hospitalizados**, con la **Morse Fall Scale** en su base de evidencia. **Anvisa, en su autoevaluación de
2026, mide el Indicador 15 — *conformidade da avaliação de risco de queda* — y los protocolos brasileños lo
implementan CON la escala de Morse.**

⇒ **Un estudio no puede entregar un producto de caídas único a las dos regiones.** En EMEA la puntuación
de riesgo es un pasivo clínico y regulatorio; en LATAM es la pieza que el regulador audita. **Es la
divergencia regional más limpia que esta KB ha medido en 51 pases**, y tiene confirmación independiente en
el código: `"escala de morse"` devuelve **4 repos y los 4 son brasileños**.

### 3. 🥇🥇 Lo que esto le hace a la tesis acumulada de la KB

1. 🔴 **`H-c50` CAE en su primera réplica.** `c50` cerró postulando que *un plano cuyo deber se cumple
   dentro del EHR y cuyo instrumento es observacional tendrá tier abierto POBRE aunque el deber sea CARO*.
   La caída cumple las tres condiciones y tiene **4** repos permisivos, ≥2★ y vivos (la úlcera tuvo **1**).
   **Refutada.**
2. 🔑 **Pero la refutación tiene FORMA, y la forma es el hallazgo:** los **4/4** son de **DETECCIÓN**
   (colchón de presión, visión, salida de cama, panel de wearable) y **0/4** de **puntuación de riesgo**.
   ⇒ **La hipótesis correcta no es sobre la RIQUEZA del tier, es sobre su UBICACIÓN: el tier abierto se
   posa donde la norma PERMITE actuar, no donde el deber PAGA.**
3. 🥇🥇🥇 **`3051-R2`, y corrige a la KB entera: un cero no es una oportunidad hasta comprobar que la norma
   no jubiló el artefacto.** Esta KB lleva 51 pases leyendo «cero repos» como hueco explotable. **Aquí,
   llenarlo en EMEA sería entregar algo que la guía de referencia desaconseja.** Tercera instancia de «la
   norma prohíbe el acto» (tras `c14` y `c30`) y **la primera en que lo prohibido es el instrumento de
   medida mismo.**

### 4. Huecos verificados de este pase

- **`3051-G1`** — **Ninguna fuente normativa primaria leída, 11.º pase consecutivo.** `NG249`, `CMS1017`,
  NAIF, ACSQHC, Portaria nº 80 y RDC 36/2013 son **extractos servidos por el buscador** y van marcados así.
  **`www.nice.org.uk` devuelve `getaddrinfo ENOTFOUND`**: restricción de red de la sesión, no deuda de
  investigación (misma clase que `3050-G8`).
- **`3051-G2`** — **No se sondeó el plano bajo `Johns Hopkins Fall Risk`, `Schmid` ni `Tinetti`.**
- **`3051-G3`** — **De los 545 hits de `search/code` se leyeron 3 páginas (300).** La cola larga no está leída.
- **`3051-G4`** — **La obligatoriedad de `CMS1017` desde 2027 y su efecto en pago son de fuente COMERCIAL
  (ECRI) y no se contrastaron contra la regla final del IPPS FY 2027.** No se publica como dato.
- **`3051-G5`** — 🔴 **De JAPÓN no se encontró nada en este plano**, en contraste con `c50`. Hueco de
  instrumento: habría que sondear en japonés y contra el MHLW.
- **`3051-G6`** — **La columna *Región* se INFIERE** del nombre o afiliación del titular. **Inferencia, no dato.**
- **`3051-G7`** — **La muestra de 19 repos on-plane se eligió A MANO** sobre 16 sondas. No es censo exhaustivo.
- **`3051-G8`** — **Los ceros de `CMS1017` en Medplum, OpenMRS y Bahmni se midieron SÓLO sobre ese token.**
  No se sondeó `morse`, `fall risk` ni `queda` dentro de esas plataformas: **`3050-G2` sigue sin pagarse.**
- **`3051-G9`** — 🥇 **Y una deuda que este pase CREA: `3051-R4` invalida el método con que se midieron los
  ceros de identificador normativo de pases anteriores** (`CMS826v3` en `c50`, entre otros). **Se midieron
  con `search/repositories`, que no ve dentro de los ficheros. Hay que re-medirlos con `search/code`.**

### 5. Nominación para `c52`, con su propia comprobación y SIN afirmar virginidad

> `3049-R1`: la afirmación de virginidad de una nominación **no es un dato**. Aquí no se afirma.

**Candidato PRIMERO: re-medir los CEROS DE IDENTIFICADOR NORMATIVO de esta KB con `search/code`.** No es un
plano nuevo: es **pagar la deuda que `3051-R4` acaba de abrir**, y es el trabajo de mayor valor disponible,
porque **cada cero mal medido es una oportunidad que esta KB publicó y que puede no existir — o al revés,
un substrato real que declaró ausente.** Empezar por `CMS826v3` (`c50`), que es el hermano exacto de
`CMS1017`. **Predicción a sellar: al menos la MITAD de los ceros de identificador normativo publicados por
esta KB dejan de ser cero bajo `search/code`.** Falsador: si menos de la mitad cambia, `3051-R4` es real
pero marginal, y se dice.

**Candidato segundo: el plano de la CONTENCIÓN FÍSICA / SUJECIÓN (*physical restraints*).** Es el vecino
inmediato de la caída —se aplica para prevenirla—, **tiene el signo normativo INVERTIDO** (las normas la
restringen activamente, no la piden) y **permite probar `3051-R2` en su forma fuerte**: si una norma que
PROHÍBE un acto produce tier abierto cero, la regla predice correctamente; si produce tier de
*documentación del acto*, la regla se afina. **Comprobación que `c52` debe hacer ANTES de censar:** correr
`frontera.py` sobre `restraint`, `sujeción`, `contención` y `restrição` —**`contención` es sospechosa de
ser contrónimo** (contención de costes, contención de daños)— y medir los captores antes de creerse
cualquier recuento.

**Candidato tercero: `nutrición parenteral`** (29 repos, cabezas sin leer) — **nominado por `c48`, no
pagado por `c49`, `c50` ni `c51`. Cuarta vez que se aplaza: conviene RETIRARLO** salvo que `c52` lo pague.

## Pase 2026-12-24 (`c52`) — lectura CRUZADA del plano de la **CONTENCIÓN FÍSICA / SUJECIÓN**: **North America RETIRA la medida y LATAM la CREA el mismo año — y por primera vez en esta KB el cero de un plano se comprueba DOS veces y sobrevive**

> Sobre: `compose/predictions_c52.md` (**10.609 B**, `sha256-12 57bc32d9f3e8`, commit propio `c334533`,
> **verificado en el remoto antes de la primera sonda**). Instrumento: `compose/code/c52-el-verbo-partido/`
> (banco adversarial **8/8**). Puntero de `rotation.json` **avanzado antes de investigar**.

### 1. La ley del pase

🥇🥇🥇 **JUBILAR LA MEDIDA NO JUBILA EL DEBER.** North America retira la medición de la contención en los
dos niveles (MDS v19.0 **firme**; `HBIPS-2`/`HBIPS-3` **propuesta**, endoso CBE retirado 2026-03-31) y
**`42 CFR § 483.10` sigue dando el derecho**. Se retira el **artefacto medible**, no la **obligación**.
⇒ Es la misma ley que `financial` `pase 48` midió en otro sector; **5.ª industria-pase consecutiva de la
flota en que el eje es la RESPONSABILIDAD y no la capacidad.**

### 2. La divergencia regional, y es la más cara de ignorar

| región | aporta | reloj | código permisivo |
|---|---|---|---|
| **North America** | **retira** la medida; deber residual | — | 🔴 0 (su único repo: 0★, sin licencia, 2018) |
| **EMEA** | la **norma** que restringe + el problema de la práctica NO registrada | **≤ 30 min** | 🔴 0 (sólo GPL-3.0 muerto desde 2021) |
| **APAC** | la **norma** + la única **prevalencia** (**19,8 %**) + crítica oficial del propio remedio | 24 h para reportar | 🔴 0 |
| **LATAM** | **CREA** el indicador (**Anvisa NT 07/2026**, 2026-10-08) + protocolo + COFEN 746/2024 | **≤ 8 h** | ✅ **MIT, 43 locales, vivo** |

🔑 **30 minutos contra 8 horas = 16x sobre el MISMO deber.** Un temporizador de contenciones **no puede
llevar valor por defecto** (`P168`). Y **la única región con substrato permisivo es la única con indicador
nuevo** — la oferta sigue al encargo, no al PIB.

### 3. `3052-R5` — LATAM no es la rezagada: es la que PUBLICA EL INDICADOR, 2 planos consecutivos

`c51`: **EMEA jubila** el instrumento de la caída / **LATAM lo audita**. `c52`: **North America retira** la
medida de contención / **LATAM la crea**. ⇒ **La divergencia es POR PLANO y la contraparte CAMBIA; lo
constante es LATAM como creador del indicador.** Para un *engagement*, eso invierte el relato por defecto.

### 4. Lo que este pase corrige de sí mismo y de los anteriores

- 🔴 **El titular de `c51` era un artefacto del canal.** La Morse Fall Scale **sí** tiene implementación
  (MIT, 43 locales). La jubilación de `NG249` sigue en pie; la inferencia *«por tanto no hay código»* no.
  ⇒ **`3051-R2` gana una precondición: antes de leer un cero como obediencia, comprobar que es un cero.**
- 🔴 **`52-P3` FALSA (40 % < 50 %)** y la refutación es el hallazgo: `search/code` **no paga la deuda de
  `c51`, sustituye un subconteo por un captor** (`3052-R2`). 3 de 5 identificadores son ruido puro.
- 🔴 **`52-P8` FALSA**: 11 repos, **cero desacuerdos badge↔bytes**. Racha de 16 pases rota, y se dice.
- ⚠️ **`52-P6` PARCIAL**: Apache-2.0 = **11.357 B exactos** ✅, pero la «constante MIT» **no existe**:
  `MIT = 1.057 B + len(titular)`, **6/6 con 3 predicciones** (`3052-R6`).
- ⚠️ **`52-P11` PARTIDA**: el verbo de la concesión es el discriminante correcto, pero **falla 4/4 con un
  matcher por líneas** porque la plantilla parte la frase (`3052-R4`). Sub-cláusula ✅: la MIT contiene
  `without restriction`, la palabra inglesa del plano.
- ⚠️ **`52-P9` PARCIAL**: primer articulado primario en 12 pases, **desde un espejo contaminado con 4
  actos** y con el host canónico en **403** (`3052-R8`).

**SCORECARD: 6 HIT (`P1`,`P2`,`P4`,`P5`,`P7`,`P10`) · 2 REFUTADAS (`P3`,`P8`) · 3 PARCIALES
(`P6`,`P9`,`P11`).** **5.º pase consecutivo de esta KB en que la línea REFUTADA produce el titular.**

### 🪦 Gaps declarados por región — un hueco escrito vale más que un silencio

- **`3052-G1`** — Cifras de adopción (62,6 % Epic ambiental; 22 % agentes NVIDIA; 3 % BCG; ~600 M US$) son
  de **blogs de proveedor y market-research, mutuamente inconsistentes**. Sin contraste primario.
- **`3052-G2`** — **Vigencia del MDS 3.0 QM Manual v19.0: enero 2026 vs enero 2027 según la fuente.** No
  contrastado contra el manual de CMS. Afecta a la fecha exacta de la retirada firme.
- **`3052-G3`** — **EMEA: no se encontró guía NICE ni norma paneuropea nueva de 2026** para este plano.
- **`3052-G4`** — **APAC: de JAPÓN, NADA, 2.º pase consecutivo** (hereda `3051-G5`). Siguiente intento:
  MHLW y Ley del Seguro de Cuidados de Larga Duración, **en japonés**.
- **`3052-G5`** — **¿La Nota Técnica Anvisa 07/2026 es VINCULANTE u ORIENTATIVA?** Sin resolver. Decide si
  el indicador es encargo o recomendación.
- **`3052-G6`** — El plazo de **24 h** de reporte Prioridad 1 (APAC) procede de un blog de cumplimiento.
- **`3052-G7`** — **`Licitei/precedentes` no fue censado por bytes.** Aparece como cabeza del canal de
  código en portugués y **su licencia no se verificó**.
- **`G66-7`** — **DEUDA DE EJECUCIÓN, 33.º pase consecutivo: nada desplegado ni probado contra un sistema
  real.** Todo catalogado por bytes y metadatos.

### 📋 Gap register — censos YA HECHOS para el próximo pase de healthcare (NO los repitáis)

- `"physical restraint"` **5** · `"physical restraints"` **5** · `"restraint reduction"` **1** ·
  `"bed exit alarm"` **2** · `"seclusion and restraint"` **0** · `"chemical restraint"` **0** ·
  `"patient restraint"` **0** · `"restraint free"` **0** · `"sujeción mecánica"` **0** ·
  `"contención mecánica"` **0** · `"restrição física"` **0** · `"contenção mecânica"` **0**
  (todas `search/repositories`, entre comillas).
- `search/code`: `"physical restraint"` **22.048** · `"chemical restraint"` **4.656** ·
  `"seclusion and restraint"` **1.418** · `"restrição física"` **862** (🔴 captor de ingeniería) ·
  `"contenção mecânica"` **298** (✅ clínico) · `"sujeción mecánica"` **180** (🔴 100 % BOE español).
- **Verticales, canal código, con controles:** `restraint`/`seclusion` = **0/0** en `openemr`,
  `openmrs-core`, `bahmni-core`, `medplum`, `care`.
- **Tokens inusables de este plano:** `contención` **sola** (10/10 cabezas no clínicas: muro de contención,
  contención de incidentes, contención de agentes, contención biológica y **contención emocional** —
  🥇 **esta última es el ANTÓNIMO clínico del plano**, así que `c51` acertó al sospechar contrónimo y erró
  el par: no es «costes/daños», es **«sujetar» contra «sostener emocionalmente»**); `restrição física`
  (ingeniería); `PSI 03` (entidad HTML `&psi;`); `PSI90` (ángulo ψ=90°); `CMS0139` (registro KEGG);
  `curl -sI` como verificador (**403 para todo, 14.º pase**).

### 5. Nominación para `c53`, con su propia comprobación y SIN afirmar virginidad

> `3049-R1`: la afirmación de virginidad de una nominación **no es un dato**. Aquí no se afirma.

**Candidato PRIMERO: AUDITAR `cqframework` ENTERA COMO SUBSTRATO DE ESTA KB.** No es un plano: es
**cosechar el activo que este pase descubrió**. Es **CC0-1.0 (dominio público)**, contiene el CQL
autoritativo de los eCQM de CMS, y **esta KB lleva 52 pases declarando vacíos planos cuyo substrato está
ahí**. **Predicción a sellar: ≥ 5 de los planos ya publicados por esta KB tienen su medida implementada en
CQL dentro de `cqframework`.** Falsador: si son menos de 5, el hallazgo es local a caídas y úlcera y se
dice. **Comprobación previa obligatoria:** listar `input/cql/*.cql` por repo con `search/code` **y
`-repo:gmilano/healthcare-kb`** (`3052-R3`), clasificando por **RUTA** (`3052-R2`).

**Candidato segundo: el plano del DELIRIUM / AGITACIÓN PSICOMOTORA.** Es el **antecedente clínico** de la
contención —es lo que se contiene— y apareció **espontáneamente** en dos cabezas de este pase
(`markin98/clinref :: condutas/agitacao.md`, `aldenirfilho/antigravity-consultas :: Delirium_UTI/`).
**Permite probar `3052-R9` en su forma fuerte:** si el vertical sigue a la lista de eCQM vigentes, el
delirium —que **sí** tiene instrumentos vivos (CAM-ICU, RASS)— debería mostrar cobertura en los verticales
donde la contención mostró cero. **Comprobación que `c53` debe hacer ANTES de censar:** correr
`frontera.py` sobre `delirium`, `agitación`, `agitação`, `RASS` y `CAM` —**`CAM` es sospechoso de ser
inusable por longitud** (`44-R1`, el suelo de longitud de acrónimo) y **`RASS` de capturar apellidos**.

**Candidato tercero: cerrar `3052-G4` (JAPÓN).** Dos pases consecutivos sin encontrar nada en el país con
la población más envejecida del mundo **no es un dato sobre Japón, es un dato sobre la sonda**. Sondear
MHLW en japonés (`身体拘束`). **Predicción a sellar: existe norma japonesa de contención física y el
término `身体拘束` devuelve > 0 en `search/code`.** Es barato y, si sale, abre la región entera.
