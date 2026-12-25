---
industry: healthcare
region: Global
updated: 2026-12-24
---

# 🎯 Agentes AI — Healthcare

> Agentes y frameworks agénticos open source para salud. Foco: MIT / Apache 2.0 / BSD.
> **Toda licencia de esta tabla fue verificada por bytes** contra
> `raw.githubusercontent.com/<slug>/HEAD/LICENSE`, y toda existencia contra
> `git ls-remote`. Stars y `pushed` vía `search/repositories` (canal de precisión).
> Última verificación: 2026-11-21.

## Agentes y frameworks verificados

| Nombre | Licencia | Descripción | Stars | Último push | Región |
|--------|----------|-------------|-------|-------------|--------|
| [snap-stanford/Biomni](https://github.com/snap-stanford/Biomni) | Apache-2.0 | Agente de investigación biomédica de Stanford SNAP Lab; el agente biomédico open source con más tracción | 4099 | 2026-11-16 | North America |
| [mims-harvard/ToolUniverse](https://github.com/mims-harvard/ToolUniverse) | Apache-2.0 | Harvard MIMS: universo de herramientas para agentes científicos biomédicos; 600+ refs, base de TxAgent | 1798 | 2026-11-18 | North America |
| [thetahealth/mirobody](https://github.com/thetahealth/mirobody) | Apache-2.0 | Registro de salud personal local-first (labs, wearables, genética) consultable por un agente vía MCP | 1633 | 2026-11-20 | Global |
| [bowang-lab/MedRAX](https://github.com/bowang-lab/MedRAX) | Apache-2.0 | Agente de razonamiento sobre radiografía de tórax, sin entrenamiento adicional (ICML 2025) | 1257 | 2026-11-05 | North America |
| [mims-harvard/TxAgent](https://github.com/mims-harvard/TxAgent) | MIT | Agente de razonamiento terapéutico que opera sobre ToolUniverse | 656 | 2025-07-30 | North America |
| [SamuelSchmidgall/AgentClinic](https://github.com/SamuelSchmidgall/AgentClinic) | MIT | Benchmark de simulación clínica multimodal en entorno de consulta | 381 | 2026-10-03 | North America |
| [stanfordmlgroup/MedAgentBench](https://github.com/stanfordmlgroup/MedAgentBench) | MIT | Benchmark de agentes clínicos **sobre FHIR real** (Stanford / NEJM AI) | 352 | 2025-11-21 | North America |
| [healthchainai/HealthChain](https://github.com/healthchainai/HealthChain) | Apache-2.0 | Conecta pipelines Python a APIs FHIR vivas y entrega vía REST, CDS Hooks, CDA, MCP o LangChain | 232 | 2026-11-20 | Global |
| [Azure-Samples/healthcare-agent-orchestrator](https://github.com/Azure-Samples/healthcare-agent-orchestrator) | MIT | Orquestador multi-agente estilo *tumor board* sobre datos clínicos | 217 | 2026-10-27 | North America |
| [microsoft/healthcareai-examples](https://github.com/microsoft/healthcareai-examples) | MIT | Ejemplos de referencia de los modelos sanitarios de Microsoft (MedImageInsight y familia) | 204 | 2026-11-20 | North America |
| [healthymind-tech/Taiwan-Health-MCP](https://github.com/healthymind-tech/Taiwan-Health-MCP) | MIT | Servidor MCP con **73 herramientas**: ICD-10-CM/PCS, SNOMED CT, LOINC, fármacos TFDA, validación FHIR R4 IG | 171 | 2026-11-18 | APAC |
| [wso2/fhir-mcp-server](https://github.com/wso2/fhir-mcp-server) | Apache-2.0 | Servidor MCP sobre FHIR con flujo OAuth 2.0 completo contra Epic además de HAPI público | 139 | 2026-11-06 | APAC |
| [the-momentum/fhir-mcp-server](https://github.com/the-momentum/fhir-mcp-server) | MIT | Servidor MCP sobre FHIR; alternativa ligera (sin push desde 2025-10, evaluar antes de adoptar) | 102 | 2025-10-23 | Global |
| [langcare/langcare-mcp-fhir](https://github.com/langcare/langcare-mcp-fhir) | MIT | Puente MCP↔FHIR orientado a LangChain (sin push desde 2026-04, evaluar antes de adoptar) | 75 | 2026-04-14 | Global |
| [microsoft/HealthAgentBench](https://github.com/microsoft/HealthAgentBench) | MIT | Benchmark de tareas de agente sanitario de Microsoft Research | 69 | 2026-11-14 | North America |
| [ajhcs/healthcare-agents](https://github.com/ajhcs/healthcare-agents) | Apache-2.0 | 51 paquetes de prompts/SKILL.md para flujos administrativos sanitarios de EEUU | 54 | 2026-11-18 | North America |
| [Carer-Healthcare-AI/Hospilot](https://github.com/Carer-Healthcare-AI/Hospilot) | MIT | Capa agéntica de operaciones hospitalarias sobre FHIR de OpenEMR (LangGraph + Temporal), con aprobación humana por paso consecuente | 18 | 2026-10-19 | Global |
| [Penn-RAIL/MARC-v1](https://github.com/Penn-RAIL/MARC-v1) | MIT | Framework multi-agente de razonamiento y coordinación clínica (Penn RAIL) | 11 | 2026-08-14 | North America |

**18 filas, todas verificadas.** No hay filas de relleno: si una celda no pudo medirse, no se escribió.

## ⛔ Capa de corrección — filas que esta KB recomendó y NO son adoptables

Los ciclos 2, 3 y 4 de healthcare (jul–ago 2026) registraron las filas siguientes como
hecho establecido. Ninguna sobrevivió a la verificación por bytes de este pase.
Se conservan aquí porque **borrarlas repetiría el error**: alguien volvería a adoptarlas.

| Fila registrada antes | Qué se afirmó | Qué está realmente medido | Veredicto |
|-----------------------|---------------|---------------------------|-----------|
| [mitmedialab/MDAgents](https://github.com/mitmedialab/MDAgents) | `MIT, ~2.1k→2.3k→2.5k★`, agente #1 de la KB | **307★, SIN ARCHIVO DE LICENCIA** (11 variantes de nombre/caso × 3 ramas = 404; README 200 como control; el README tampoco declara licencia), último push **2024-11-10** | No vendorizar. Leer/prototipar sí; sin licencia el default legal es *todos los derechos reservados* |
| [Stanford-AIMI/CheXagent](https://github.com/Stanford-AIMI/CheXagent) | `Apache-2.0, ~1.2k→1.4k★` | **239★, CC-BY-NC-ND 4.0** (17843 B, verificado) | **Inutilizable para trabajo de cliente**: NonCommercial + NoDerivatives |
| `epfl-llm/meditron` | `Apache-2.0, ~4.8k→5.1k→5.3k★`, fundacional | **El slug no existe** (`git ls-remote` refs=0). El proyecto vive en [EPFLiGHT/Meditron](https://github.com/EPFLiGHT/Meditron), que **tampoco tiene archivo de licencia** | Usar [EPFLiGHT/FullyOpenMeditron](https://github.com/EPFLiGHT/FullyOpenMeditron) (Apache-2.0 verificado) |
| `BioMedArena` | `Apache-2.0, ~740→960★` | [AI-in-Health/BioMedArena](https://github.com/AI-in-Health/BioMedArena): **30★, MIT** | Licencia distinta y ~30× menos tracción |
| `MeDxAgent` | `MIT, ~280★` | [microsoft/MeDxAgent](https://github.com/microsoft/MeDxAgent): **5★, sin licencia** | No adoptable |
| `CareAgent (opencare.ai)` | `Apache-2.0, ~350★` | `search/repositories` total_count=**0**; ningún slug candidato resuelve | **No existe** |
| `HealthcareAgent (MIT, 51 especialistas)` | repo propio | Es [ajhcs/healthcare-agents](https://github.com/ajhcs/healthcare-agents): Apache-2.0, 54★ | Nombre y licencia equivocados |
| [gersteinlab/MedAgents](https://github.com/gersteinlab/MedAgents) | citado como adoptable | Existe, **sin archivo de licencia** (README 200 como control) | No vendorizar |
| [microsoft/hi-ml](https://github.com/microsoft/hi-ml) | fundacional activo | MIT verificado pero **ARCHIVADO** (2025-10-06) | Solo lectura |
| `microsoft/healthcare-agent-orchestrator` | slug citado | refs=0. Slug real: [Azure-Samples/healthcare-agent-orchestrator](https://github.com/Azure-Samples/healthcare-agent-orchestrator) | Corregido en la tabla de arriba |

### Lo que esto significa como método

Las cifras de estrellas de los ciclos 2→3→4 **crecían** (2.1k→2.3k→2.5k) para un repo cuyo
último push es de **noviembre de 2024**. Un indicador que sube mientras la fecha de último
push no se mueve es la firma de un número inventado, no de un hallazgo.
La fecha de último push es la contra-verificación más barata que existe: **cuesta una llamada
y detecta la fabricación**. Ninguna cifra de estrellas tomada de una nota de rotación
—o de un listicle— es evidencia.

---
*Verificado a mano con `git ls-remote` + sonda de bytes en `raw.githubusercontent.com`. No generado por el pipeline automático.*

---

## Pase 2026-11-22 — la capa de juicio, medida

> Este pase **no reescribe** la tabla de arriba: la valida y añade una capa que no estaba.
> Validación de las filas heredadas: `synthea` 3472→3477, `medplum` 2807→2812,
> `mirobody` 1633→1660, `HealthChain` 232→232, `openmed` 5833→5833 (exacto),
> `MedAgentBench` MIT/352→MIT/353. **Las cifras que el ciclo 5 midió reprodujeron a un día;
> las que fallaron en su día fueron las que venía arrastrando de listicles.** El método
> aguanta: medir sale barato, heredar sale caro.

### Hallazgo central: la frontera de la especificación se mueve, y se ve venir

La ley que trajo el pase financiero —*el open source sigue al formato de fichero, no a la
decisión*— **se confirma en salud y además se refina**. Medido con 15 consultas a
`search/repositories`, tabuladas abajo. Donde el trabajo es un formato con especificación a
nivel de bytes, el repo líder es maduro y permisivo. Donde es un juicio clínico, no hay nada
por encima de ~40 estrellas.

**Pero el límite no es fijo.** Cuando un regulador convierte un juicio en un artefacto
**computable**, aparece open source permisivo para ese juicio — y aparece **antes** del
mandato, no después. La autorización previa es el caso de prueba: CMS-0057-F exige una API de
prior auth para el **1 de enero de 2027**, y las implementaciones de referencia Da Vinci
(Apache-2.0) ya están publicadas y **se forkean más de lo que se estrellan**.

| Capa | Consulta medida | Resultados | Líder |
|------|-----------------|-----------|-------|
| Formato | `x12 edi stars:>=5` | 62 | indice-co/EDI.Net — 491★, MIT |
| Formato | `edi 837` | 106 | BerryWorksSoftware/edireader — 142★, GPL-3.0 |
| Formato | `HL7 v2 parser stars:>=50` | 4 | crs4/hl7apy — 284★, MIT |
| Formato | `snomed stars:>=30` | 22 | IHTSDO/snowstorm — 401★, Apache-2.0 |
| Formato | `icd10 stars:>=50` | 3 | bryand1/icd10-cm — 97★, MIT |
| Juicio-ya-especificado | `org:HL7-DaVinci` | 43 | HL7-DaVinci/CRD — 45★/24f, Apache-2.0 |
| Juicio-ya-especificado | `cds-hooks stars:>=20` | 7 | cds-hooks/docs — 180★/67f, Apache-2.0 |
| Juicio puro | `claim denial stars:>=3` | 12 | microsoft/RHAIL-Claims-Denial-Navigator — 12★ |
| Juicio puro | `revenue cycle stars:>=3` | 16 | nada propio del sector por encima de 11★ |
| Juicio puro | `claims adjudication stars:>=3` | 10 | top del sector 4★ |
| Juicio puro | `medical necessity` | 78 | **los seis primeros suman 3 estrellas** |

`medical necessity` es el resultado más limpio del pase: 78 repositorios y los seis más
relevantes tienen 0, 2, 0, 1, 0 y 0 estrellas. Es un campo de repos vacíos. Nadie ha
publicado un criterio de necesidad médica reutilizable porque no existe uno compartido que
publicar.

### La capa de juicio ya especificada — Da Vinci y CQL (Apache-2.0, verificada por bytes)

Estos repos tienen pocas estrellas y **muchos forks**: la firma de infraestructura que se
despliega, no que se comenta. Son invisibles en cualquier listicle y son lo único permisivo
que existe para autorización previa.

| Nombre | Licencia | Descripción | Stars/Forks | Último push | Región |
|--------|----------|-------------|-------------|-------------|--------|
| [cqframework/clinical-reasoning](https://github.com/cqframework/clinical-reasoning) | Apache-2.0 | Motor CQL: el vehículo por el que un juicio clínico se vuelve ejecutable; refs=1067 | 52★/46f | 2026-11 | North America |
| [HL7-DaVinci/CRD](https://github.com/HL7-DaVinci/CRD) | Apache-2.0 | Coverage Requirements Discovery: descubre en el acto si un servicio necesita autorización | 45★/24f | 2026-07 | North America |
| [HL7-DaVinci/prior-auth](https://github.com/HL7-DaVinci/prior-auth) | Apache-2.0 | Implementación de referencia de Da Vinci PAS, la API que CMS-0057-F vuelve obligatoria | 38★/24f | 2026-07 | North America |
| [HL7-DaVinci/dtr](https://github.com/HL7-DaVinci/dtr) | Apache-2.0 | Documentation Templates and Rules: rellena la documentación exigida desde el EHR | 23★/18f | 2026-07 | North America |
| [AHRQ-CDS/AHRQ-CDS-Connect-CQL-SERVICES](https://github.com/AHRQ-CDS/AHRQ-CDS-Connect-CQL-SERVICES) | Apache-2.0 | Servicio CQL de la agencia federal AHRQ; fuente oficial, no comunitaria | 27★/12f | 2026-05 | North America |
| [HL7-DaVinci/test-ehr](https://github.com/HL7-DaVinci/test-ehr) | Apache-2.0 | EHR de pruebas para validar un flujo CRD/DTR/PAS; **más forks que estrellas** | 8★/11f | 2025-09 | North America |

### La capa de juicio NO especificada — aceleradores de proveedor, dicho sin adornos

Lo único permisivo que existe aquí son plantillas de proveedor, no plataformas comunitarias.
Sirven como referencia de arquitectura; **no son una base sobre la que construir un producto**.

| Nombre | Licencia | Descripción | Stars | Último push | Región |
|--------|----------|-------------|-------|-------------|--------|
| [microsoft/Prior-Authorization-Multi-Agent-Solution-Accelerator](https://github.com/microsoft/Prior-Authorization-Multi-Agent-Solution-Accelerator) | MIT | Acelerador multi-agente de autorización previa; útil como forma, no como producto | 21 | 2026-08 | North America |
| [Azure-Samples/autoauth-solution-accelerator](https://github.com/Azure-Samples/autoauth-solution-accelerator) | MIT | Acelerador de autorización automatizada sobre Azure | 20 | 2026-11 | North America |
| [microsoft/RHAIL-Claims-Denial-Navigator](https://github.com/microsoft/RHAIL-Claims-Denial-Navigator) | MIT | Navegador de denegaciones de siniestros; **refs=3**, es una demo, no una plataforma | 12 | 2026-02 | North America |

### Agentes nuevos verificados este pase

| Nombre | Licencia | Descripción | Stars/Forks | Último push | Región |
|--------|----------|-------------|-------------|-------------|--------|
| [genomoncology/biomcp](https://github.com/genomoncology/biomcp) | MIT | Servidor MCP biomédico (ensayos, variantes, literatura); el MCP médico más adoptado tras mirobody | 683 | 2026-11 | North America |
| [hastimal/gemini-healthcare-agentic-platform](https://github.com/hastimal/gemini-healthcare-agentic-platform) | Apache-2.0 | Búsqueda sanitaria agéntica con fan-out de consultas, *grounding* y cita obligatoria; **39★ y 36 forks** | 39★/36f | 2026-11 | Global |
| [JuneYaooo/open-medical](https://github.com/JuneYaooo/open-medical) | MIT | Agente de escritorio local-first para médicos: gestión de pacientes y conocimiento acumulado | 21★/7f | 2026-11 | APAC |

### Capa de corrección — añadidos de este pase

No borramos filas erróneas: se corrigen en esta capa explícita, porque suprimirlas invita a
readoptarlas.

- **`FreedomIntelligence/OpenClaw-Medical-Skills` — 3120★, 424 forks, SIN FICHERO DE LICENCIA
  y sin push desde 2026-07-21.** Aparece en listas de *trending* de noviembre de 2026. Es el
  repo médico con más estrellas de los que no se pueden usar. Entra en la categoría «sin
  licencia» de la puerta P8, junto a MDAgents y EPFLiGHT/Meditron.
- **`DIGI-UW/OpenELIS-Global-2` es el slug canónico**; `I-TECH-UW/OpenELIS-Global-2` sigue
  resolviendo (ambos refs=4795, es un renombrado con redirección). MPL-2.0 confirmada por
  bytes: 16727 B, el canónico exacto.
- **`stanfordmlgroup/MedAgentBench`: la fila de esta KB ya era correcta** (MIT, 352→353). El
  error «Apache-2.0, ~780★» vive solo en la nota de rotación heredada del ciclo 4. Se registra
  aquí para que nadie «corrija» una fila que está bien.
- **NOASSERTION → permisiva genuina: ahora 8 de 8.** Añaden a la racha `azoner/pyx12`
  (BSD-3-Clause, 1426 B, cláusula de *endorsement* presente), `imsweb/x12-parser`
  (BSD-3-Clause, 1577 B), `bryand1/icd10-cm` (MIT clásico, 1052 B) y `crs4/hl7apy`
  (MIT, 1054 B). El metadato de GitHub sigue siendo un mal testigo; los bytes no.

### Prueba nueva y barata: la razón estrellas/forks

El ciclo 5 dejó una regla: *una métrica que sube mientras `last_push` no se mueve es la firma
de un número inventado*. Este pase añade una segunda, que viene **gratis en la misma llamada**
a `search/repositories`:

> **La infraestructura real se forkea; el repo promocionado se estrella y no se forkea.**
> Una razón estrellas/forks cercana a 1 indica gente que despliega. Por encima de ~50 indica
> atención sin uso.

Medido: `HL7-DaVinci/test-ehr` 8★/11f (0,7) y `hastimal/gemini-healthcare-agentic-platform`
39★/36f (1,1) son reales y útiles pese a sus cifras pequeñas. En el otro extremo,
`muhammadusamakhan911-bit/fabric-mlv-agent-healthcare-starter` tiene 149★ y **1 fork** (149)
con 16 días de vida, y `xxPcy/PharmaLLM-Agent` 205★ y 5 forks (41) sin push desde el 2 de
noviembre.

**El corolario incomoda y es el dato del pase:** la consulta de referencia del ciclo 5,
`healthcare agent created:>2026-08-01 stars:>=50`, sigue devolviendo **total=1** — y ese único
resultado es precisamente el `fabric-mlv-...-starter` de 149★/1 fork. Es decir: **el único
punto de crecimiento aparente del sector en casi cuatro meses es un artefacto de la métrica.**
Cuarta medición consecutiva —tras legal, financial y el propio ciclo 5— de que no hay *boom*
de agentes verticales permisivos.

---

## Pase 2026-11-25 — la capa agéntica sobre imagen médica y los scribes ambientales

Este pase no reescribe nada: verifica lo anterior y abre **dos planos que la KB no había
tocado nunca** — imagen médica y documentación ambiental. Todas las cifras de abajo están
**medidas** el 2026-11-25 con `search/repositories` (estrellas, forks, push y SPDX en una
sola llamada) y toda licencia está **confirmada abriendo el fichero**, no leyendo el metadato.

### Agentes y orquestadores nuevos — verificados uno por uno

| Agente | Repo | Licencia | ★/forks | Último push | Qué hace realmente |
|---|---|---|---|---|---|
| Healthcare Agent Orchestrator | [Azure-Samples/healthcare-agent-orchestrator](https://github.com/Azure-Samples/healthcare-agent-orchestrator) | MIT (1072 B) | 217★/93f | 2026-10-27 | Orquestador multi-agente para *tumor board*: reparte el caso entre agentes especialistas y consolida. El slug `microsoft/healthcare-agent-orchestrator` que circula en prensa **no existe** (`ls-remote` refs=0) |
| healthcare-agents | [ajhcs/healthcare-agents](https://github.com/ajhcs/healthcare-agents) | Apache-2.0 (10714 B) | 55★/15f | 2026-11-18 | Pack de agentes especialistas para administración sanitaria en EEUU. Es el repo que ciclos anteriores anotaron como «51 especialistas» |
| healthcareai-examples | [microsoft/healthcareai-examples](https://github.com/microsoft/healthcareai-examples) | MIT (1072 B) | 204★/55f | 2026-11-20 | Ejemplos de uso de modelos sanitarios multimodales, imagen incluida. Plantilla de proveedor, no plataforma |
| Berta | [phairlab/berta-ai-scribe](https://github.com/phairlab/berta-ai-scribe) | Apache-2.0 (10726 B) | 31★/9f | 2026-10-14 | **Scribe ambiental modular**: backends WhisperX / Whisper / Parakeet-MLX / Amazon Transcribe y LLM local con Ollama, vLLM o LM Studio. Copyright «Ross Mitchell»; desarrollado y evaluado en contexto de Alberta Health Services, con artículo en JMIR Med Inform |
| canvas-hyperscribe | [canvas-medical/canvas-hyperscribe](https://github.com/canvas-medical/canvas-hyperscribe) | MIT | 3★/7f | 2026-11-25 | Copiloto de documentación acoplado al EMR de Canvas. **Más forks que estrellas y push de hoy**: se usa, no se promociona. El slug `canvas-medical/hyperscribe` no existe |
| OpenScribe | [Pl4tt/OpenScribe](https://github.com/Pl4tt/OpenScribe) | MIT (1069 B) | n/d — invisible a `search` | existencia por `ls-remote` (refs=2) | Graba el encuentro y redacta nota estructurada; ruta local Whisper + ruta LLM alojado |
| open-medical-scribe | [BirgerMoell/open-medical-scribe](https://github.com/BirgerMoell/open-medical-scribe) | MIT | 13★/2f | 2026-03-16 | Scribe web/escritorio/CLI con Whisper ONNX, faster-whisper y whisper.cpp; incluye modo de nota en sueco |
| FreeScribe | [ClinicianFOCUS/FreeScribe](https://github.com/ClinicianFOCUS/FreeScribe) | ⚠️ **AGPL-3.0** (34522 B, texto *GNU AFFERO* confirmado) | n/d — invisible a `search` | existencia por `ls-remote` (refs=36) | Scribe local o contra servidor LLM/Whisper en red. **Copyleft de red: inservible en un SaaS cerrado.** Los autores lo declaran en alfa |
| HealthFlow | [yhzhu99/HealthFlow](https://github.com/yhzhu99/HealthFlow) | ⚠️ **sin fichero de licencia** | 61★/6f | 2026-09-23 | Framework multi-agente para análisis de historia clínica electrónica, con artículo en *npj Digital Medicine*. Sin licencia **no es utilizable en trabajo de cliente**, por bueno que sea el paper |
| Awesome AI Agents for Healthcare | [AgenticHealthAI/Awesome-AI-Agents-for-Healthcare](https://github.com/AgenticHealthAI/Awesome-AI-Agents-for-Healthcare) | ⚠️ **sin licencia** | 1292★/173f | 2026-10-02 | El mejor índice de papers y proyectos del sector. Útil **como pista de búsqueda**; sin licencia no se redistribuye |
| AI-Healthcare-System | [pavanbadempet/AI-Healthcare-System](https://github.com/pavanbadempet/AI-Healthcare-System) | ⚠️ **AGPL-3.0** | 81★/19f | 2026-11-09 | Apareció como «#1 trending» de noviembre en un *tracker* de terceros. Medido: **81 estrellas y AGPL-3.0**. El ranking del tracker no describe ni su tamaño ni su usabilidad |
| fabric-mlv-agent-healthcare-starter | [muhammadusamakhan911-bit/fabric-mlv-agent-healthcare-starter](https://github.com/muhammadusamakhan911-bit/fabric-mlv-agent-healthcare-starter) | MIT | 149★/**1f** | 2026-11-06 | Plantilla de demo. Se lista **sólo** para dejar constancia de que sigue siendo el único resultado de la consulta de referencia del sector (ver abajo) |

### El contador de agentes verticales no se mueve — quinta medición consecutiva

La consulta de referencia que los ciclos 5 y 6 dejaron fijada para poder comparar entre pases:

```
healthcare agent created:>2026-08-01 stars:>=50   →   total = 1
```

**Sigue devolviendo 1**, y sigue siendo el mismo `fabric-mlv-...-starter`, ahora con 149★ y
**1 solo fork**. En casi cuatro meses, el sector no ha producido un agente sanitario permisivo
nuevo con tracción medible. Es la **quinta medición consecutiva** —legal, financial, healthcare
c5, c6 y este pase— de que **no hay *boom* de agentes verticales permisivos**, por mucho que lo
digan los informes. Lo que sí hay es substrato excelente en las capas de abajo.

### El hueco agéntico de imagen, medido

El plano de imagen tiene el substrato permisivo más fuerte de toda la sanidad (ver
`repos/foundations.md`), y encima casi no hay agentes:

| Consulta (corta, como manda la regla del ciclo 6) | Resultados |
|---|---|
| `dicom mcp stars:>=10` | 7 |
| `radiology agent stars:>=10` | 9 |
| `monai agent stars:>=10` | 2 |

Siete, nueve y dos. Sobre una base de MONAI (8 865★), nnU-Net (9 069★) y OHIF (4 424★). **Es el
hueco mejor colocado del sector**: substrato maduro y permisivo, aprobación regulatoria
concentrada justo ahí (el 76 % de las autorizaciones de dispositivos con IA de la FDA son de
radiología) y capa agéntica prácticamente vacía. Ver patrón P13 en `compose/patterns.md`.

---

## Pase 2026-11-25 (c8) — la capa agéntica sobre el dato secundario: 398 repos debajo, 2 arriba

Este pase abre el **plano del uso secundario del dato sanitario** (investigación, evidencia de
mundo real, salud poblacional), que la KB no había tocado en siete pases. Todo lo de abajo está
**medido hoy** con `search/repositories` y **toda licencia confirmada abriendo el fichero**.

### El hueco, medido antes de la tabla

| Consulta (corta, regla del ciclo 6) | Resultados |
|---|---|
| `omop agent stars:>=5` | **2** |
| `cohort llm stars:>=10` | 5 |
| `omop mcp` | 17 (sólo uno por encima de 7★) |
| `real world evidence stars:>=20` | 10 |

Dos. Debajo hay **398 repos en `org:OHDSI`**, con razones ★/forks por debajo de 2 casi en bloque
(ver `repos/foundations.md`). Es el **mismo patrón que el ciclo 7 midió en imagen —substrato
enorme, capa agéntica vacía— pero más extremo**: en imagen eran 7/9/2 sobre 9 000★; aquí son 2
sobre un ecosistema con despliegue demostrado y vocabulario regulatorio con fechas en el BOE
europeo (ver `intel/market.md`).

### Agentes y herramientas agénticas sobre OMOP — verificados uno por uno

| Agente | Repo | Licencia (fichero abierto) | ★/forks | Último push | Qué hace realmente |
|---|---|---|---|---|---|
| Criteria2Query | [OHDSI/Criteria2Query](https://github.com/OHDSI/Criteria2Query) | Apache-2.0 (11357 B) | 81★/22f | 2026-03-01 | Criterios de elegibilidad en lenguaje natural → cohorte OMOP ejecutable. **Es el precursor agéntico del plano y es del propio OHDSI**: el problema «texto libre → consulta tipada» ya está planteado y licenciado permisivamente |
| omop_mcp | [OHNLP/omop_mcp](https://github.com/OHNLP/omop_mcp) | Apache-2.0 (10566 B) — GitHub decía `NOASSERTION` | 44★/10f | 2026-05-11 | Servidor MCP sobre OMOP del grupo OHNLP (Mayo Clinic). **El activo mejor colocado de la tabla** para construir encima |
| omophub-mcp | [OMOPHub/omophub-mcp](https://github.com/OMOPHub/omophub-mcp) | MIT (1069 B) | 7★/0f | 2026-11-24 | MCP de vocabulario OMOP: resuelve conceptos y jerarquías. Pequeño y vivo (push de ayer) |
| ascent-epi-demo | [Bayer-Group/ascent-epi-demo](https://github.com/Bayer-Group/ascent-epi-demo) | BSD-3-Clause (1491 B) | 2★/1f | 2026-11-23 | Demo de epidemiología agéntica **publicada por una farmacéutica**. 2★ no mide nada; lo que señala es **quién** está construyendo aquí |
| Strategus | [OHDSI/Strategus](https://github.com/OHDSI/Strategus) | Apache-2.0 (en `DESCRIPTION`) | 13★/**16f** | 2026-11-24 | Ejecución de estudios en red como módulos declarativos. Razón **0,81**: más forks que estrellas = se despliega. Es el orquestador que un agente debe invocar, no reimplementar |

**Cinco filas reales, cinco verificadas.** No hay más con licencia permisiva y señal medible en
este plano: los otros 12 resultados de `omop mcp` son de 0-3★ y mayoritariamente sin licencia.

### ⚠️ La trampa de licencia de este pase: `NONE` en GitHub no significa sin licencia

GitHub reporta **`NONE`** para `OHDSI/CommonDataModel` (1 103★), `PatientLevelPrediction`,
`DataQualityDashboard`, `Achilles`, `CohortMethod`, `DatabaseConnector`, `FeatureExtraction`,
`ETL-Synthea`, `Strategus` y `CirceR`. **Los diez son Apache License 2.0**, declarada en el
fichero `DESCRIPTION` de R y no en un `LICENSE`. Una puerta de licencia que sólo mire `LICENSE`
**rechaza el stack HADES completo** —el substrato de dato sanitario con más despliegue medido del
mundo— como «sin licencia». Regla nueva y generalizable a las doce industrias en el patrón **P18**.

Los dos únicos desconocidos genuinos del ecosistema, tras abrir ficheros:

| Repo | Estado real |
|---|---|
| [OHDSI/Athena](https://github.com/OHDSI/Athena) | **Sin licencia localizable**: ni `LICENSE` (5 variantes), ni `DESCRIPTION`, ni bloque `<licenses>` en `pom.xml`. Es el descargador de vocabulario: se usa como servicio, no se redistribuye |
| [OHDSI/Usagi](https://github.com/OHDSI/Usagi) | Apache declarada **sólo en el README**, sin fichero de licencia. Utilizable con criterio; no es lo mismo que un SPDX en el repo |

### El contador de agentes verticales no se mueve — sexta medición consecutiva

```
healthcare agent created:>2026-08-01 stars:>=50   →   total = 1
```

Mismo `fabric-mlv-agent-healthcare-starter`, **149★ y 1 fork**, idéntico a la medición de esta
mañana. Sexta medición consecutiva sin *boom* de agentes verticales permisivos.

---

## Pase 2026-11-25 (c9) — la capa agéntica sobre la investigación clínica: un oráculo con clave de respuestas y otro sin ella

Tercer pase del día, y **plano nuevo que la KB no había abierto en seis pases**: la
investigación clínica (sumisión regulatoria, captura de datos, emparejamiento a ensayo,
farmacovigilancia). Medición de entrada sobre los 3.107 líneas previas: `CDISC` = 0
menciones, `SDTM` = 0, `EDC` = 0, `farmacovigilancia` = 0, `ensayo clínico` = 0.
No era un hueco de profundidad: era un plano entero ausente.

### El hallazgo central: una comparación controlada, misma industria y mismo año

Este plano contiene **dos subplanos con el mismo formato publicado y resultados opuestos**,
lo que permite por primera vez aislar qué propiedad genera oferta permisiva:

| Subplano | Fórmula pública | Formato público | **Clave de respuestas pública** | Oferta permisiva medida |
|---|---|---|---|---|
| Sumisión regulatoria (CDISC) | sí (reglas de conformidad) | sí (SDTM/ADaM/Dataset-JSON) | **SÍ** — [`cdisc-org/cdisc-open-rules`](https://github.com/cdisc-org/cdisc-open-rules) publica *reglas + datos de prueba*, MIT | **176 repos** (pharmaverse 86 + atorus-research 48 + cdisc-org 42) |
| Farmacovigilancia | sí (PRR/ROR, BCPNN) | sí (ICH E2B(R3)) | **NO** — nadie publica la salida esperada | **0 repos adoptables**; el máximo es 1★ |

**Conclusión que corrige la ley del oráculo de esta KB: una FÓRMULA NO ES UN ORÁCULO.**
Hace falta que alguien publique **la salida esperada** — el fixture. Farmacovigilancia tiene
estadístico publicado y formato publicado, y su oferta es de aficionado; CDISC publica
`rules + test data` bajo MIT y tiene el ecosistema permisivo más maduro del sector sanitario
después de OHDSI. Esto **confirma en una segunda industria el patrón P29 del pase financiero
(«el fixture es el entregable»)**: allí se derivó del capital regulatorio, aquí aparece solo,
en salud, por una vía independiente. Deja de ser una observación y pasa a ser ley transversal.

### Agentes y herramientas agénticas del plano — verificados uno por uno

Licencia **abierta por bytes**; existencia por `git ls-remote`; ★/push por `search/repositories`.

| Agente / herramienta | Licencia (por bytes) | ★ | Último push | Qué hace y por qué está aquí |
|---|---|---|---|---|
| [cdisc-org/cdisc-rules-engine](https://github.com/cdisc-org/cdisc-rules-engine) | **MIT** (`LICENSE`) | 126★/50f | **2026-11-25** | CORE: el motor de reglas de conformidad de CDISC. Tag `v1.0.0` confirmado por `ls-remote --tags`. **El oráculo ejecutable del plano.** Push el día del pase |
| [cdisc-org/cdisc-open-rules](https://github.com/cdisc-org/cdisc-open-rules) | **MIT** (`LICENSE`) | 12★ | **2026-11-25** | Reglas **y datos de prueba** procesables por CORE. 12★ no mide nada: es la clave de respuestas |
| [ericporres/trialthread](https://github.com/ericporres/trialthread) | **Apache-2.0** (`LICENSE`) | 8★ | 2026-11-22 | Agente que lee los criterios de elegibilidad y explica cada match; no almacena datos de paciente |
| [cbib/TrialMatchAI](https://github.com/cbib/TrialMatchAI) | **MIT** (`LICENSE`) | 43★ | 2026-11-20 | Emparejamiento paciente-ensayo con LLM abiertos, despliegue local (*Nat Commun* 2026). GitHub lo marcaba `NOASSERTION` |
| [ncbi-nlp/TrialGPT](https://github.com/ncbi-nlp/TrialGPT) | **Dominio público** (NCBI Public Domain Notice) | 185★ | 2025-01-24 | Recuperación + puntuación de elegibilidad del NIH/NCBI. **Obra del Gobierno de EE.UU.: no es copyrightable.** Parado 22 meses |
| [PrashantRGore/icsr-multi-agent-pipeline](https://github.com/PrashantRGore/icsr-multi-agent-pipeline) | **MIT** (`LICENSE`) | 1★ | 2026-10-29 | Pipeline ICSR con LangGraph + Ollama, export E2B(R3), humano en el bucle. **Único permisivo y activo de farmacovigilancia — y tiene 1★** |
| [WeDoCareGlobal-CC/pharma-intelligence-os](https://github.com/WeDoCareGlobal-CC/pharma-intelligence-os) | **Apache-2.0** (`LICENSE`) | 0★ | 2026-10-15 | Workspace de revisión ICSR, E2B(R3), PRR/ROR, borradores PSUR/PBRER |
| [ai-summer2025/clinical-trial-scout-agent](https://github.com/ai-summer2025/clinical-trial-scout-agent) | **MIT** (`LICENSE`) | 0★ | 2026-10-28 | Pipeline de 5 agentes sobre la API v2 de ClinicalTrials.gov. Sin APIs de pago |

Ocho filas reales, verificadas. No se rellena a diez.

### ⛔ Capa de corrección — la trampa de licencia más grave que esta KB ha encontrado

**[dfci/matchminer-ai-inference](https://github.com/dfci/matchminer-ai-inference) — 29★, push
2026-11-20, licencia `CC BY-NC-ND 4.0`. NO ADOPTABLE.**

La contradicción es documental y está en el propio repositorio:

- El **título del paper** es *«MatchMiner-AI: An Open-Source Solution for Cancer Clinical Trial Matching»* (arXiv 2412.17228).
- El **README** afirma literalmente: *«MatchMiner-AI is **open source and uses open-weight models**»*.
- El **LICENSE**, abierto por bytes, dice: `Attribution-NonCommercial-NoDerivatives 4.0 International`.

`NonCommercial` **y** `NoDerivatives` a la vez: Globant no puede usarlo en una entrega de
cliente ni modificarlo. Es el primer caso medido en esta KB en que el proyecto **se
autodescribe como open source en su propio README** y la licencia lo desmiente. Regla que
sale de aquí: *la palabra «open source» en el README y en el título del paper no es un canal
de licencia; el único canal es el fichero.*

**El resto de la familia MatchMiner, medida:**

| Repo | ★ | Licencia (por bytes) | Estado real |
|---|---|---|---|
| [dfci/matchminer](https://github.com/dfci/matchminer) | 54★ | **ninguna** | **Contiene 4 ficheros y ningún código.** `master` sólo aloja el README de portada; el sitio está en la rama `site`. Las 54★ miden una web |
| [dfci/matchminer-ai-inference](https://github.com/dfci/matchminer-ai-inference) | 29★ | **CC BY-NC-ND 4.0** | No adoptable (NC + ND) |
| [dfci/matchminer-ui](https://github.com/dfci/matchminer-ui) | 9★ | **AGPL-3.0** | Copyleft de red |
| [dfci/matchminer-api](https://github.com/dfci/matchminer-api) | 22★ | **ninguna** (ausencia **medida**: `README.md` responde 200) | Parado desde 2023-12-05 |

El emparejador oncológico «open source» de referencia del sector **no tiene una sola pieza
adoptable**. Si un cliente lo nombra en un RFP, ésta es la respuesta, con los cuatro ficheros
de licencia abiertos.

**[ai-summer2025/clinical-trial-matcher-agent](https://github.com/ai-summer2025/clinical-trial-matcher-agent)** — 0★, sin fichero de licencia (ausencia medida). No adoptable aunque el README prometa informe «listo para médico».

### El contador de agentes verticales — séptima medición consecutiva, y sigue clavado

Medición del hueco agéntico sobre el plano de sumisión, con el canal de precisión:

| Consulta | Repos |
|---|---|
| `org:pharmaverse` + `org:atorus-research` + `org:cdisc-org` (substrato) | **176** |
| `SDTM agent LLM` | **4** |
| `ADaM automation LLM` | **2** |

176 repos de substrato permisivo debajo; **2 repos** de automatización agéntica encima del
entregable que la FDA exige. Séptima medición consecutiva del mismo patrón en esta KB
(FHIR, imagen, OMOP, y ahora sumisión regulatoria). Ya no es un hueco: es la forma del sector.

---

## Pase 2026-11-25 (c10) — el plano del dispositivo y la monitorización remota: donde los pacientes construyeron el despliegue y lo licenciaron en copyleft

Cuarto pase del día. **Plano nuevo, y el que más contradice a los nueve anteriores.** Esta KB
llevaba siete mediciones diciendo lo mismo con distinta ropa: *substrato enorme debajo, capa
agéntica vacía encima*. El plano del dispositivo —monitorización remota, señal fisiológica,
administración automatizada de insulina— **invierte el instrumento de medida**, y por eso había
pasado inadvertido en nueve pases: su tamaño no está en las estrellas, está en los **forks**.

### El hallazgo central: el repo sanitario más desplegado del mundo tiene 25 forks por estrella, y es AGPL

| Repo | Licencia (por bytes) | ★ | Forks | Forks/★ | Push |
|---|---|---|---|---|---|
| [`nightscout/cgm-remote-monitor`](https://github.com/nightscout/cgm-remote-monitor) | AGPL-3.0 (`LICENSE`, 34.521 B) | 2.867 | **73.399** | **25,6** | 2026-11-25 |
| [`LoopKit/LoopWorkspace`](https://github.com/LoopKit/LoopWorkspace) | **SIN FICHERO DE LICENCIA** (verificado por clon) | 316 | **8.859** | **28,0** | 2026-11-24 |
| [`nightscout/AndroidAPS`](https://github.com/nightscout/AndroidAPS) | AGPL-3.0 (`LICENSE.txt`, 34.520 B) | 1.264 | 7.639 | 6,0 | 2026-11-25 |
| [`NightscoutFoundation/xDrip`](https://github.com/NightscoutFoundation/xDrip) | GPL-3.0 (`LICENSE`, 35.147 B) | 1.828 | 1.331 | 0,7 | 2026-11-25 |

73.399 forks es, con mucha diferencia, **la cifra más alta de toda esta KB** — OHDSI, MONAI,
synthea y medplum juntos no se acercan. Y no son contribuyentes: son **pacientes desplegando su
propia instancia**. El fork *es* la instalación. Lo mismo en `LoopWorkspace`, que se forkea para
compilar la app propia en GitHub Actions.

**Consecuencia inmediata y no negociable para una propuesta:** el plano sanitario con más
despliegue real del mundo open source es también **el que menos se puede empaquetar en un
producto propietario**. AGPL-3.0 alcanza el límite de red: ofrecer Nightscout como servicio
obliga a publicar la fuente de lo que se ofrece. No es un detalle de cumplimiento, decide la
arquitectura antes de la primera línea de código (ver `compose/patterns.md` P25).

### Y la parte permisiva existe — pero es el ALGORITMO, no la plataforma

Aquí está la inversión fina, y es lo que hace vendible el plano. En los nueve pases anteriores la
capa permisiva era el **formato** y la capa vacía era el **juicio**. Aquí el juicio clínico
—cuánta insulina administrar— **sí es permisivo**, y lo que es copyleft es la **fontanería**:

| Repo | Capa | Licencia (por bytes) | ★ / forks | Push |
|---|---|---|---|---|
| [`openaps/oref0`](https://github.com/openaps/oref0) | Algoritmo de referencia (dosificación) | MIT (`LICENSE.txt`, 1.092 B) | 487 / 406 | 2026-11-23 |
| [`openaps/openaps`](https://github.com/openaps/openaps) | Toolkit original del lazo cerrado | MIT (`LICENSE.txt`, 1.093 B) | 478 / 176 | 2026-11-10 |
| [`LoopKit/LoopKit`](https://github.com/LoopKit/LoopKit) | Framework de dispositivo y dosificación (iOS) | MIT (`LICENSE`, 1.117 B) | 423 / 429 | 2026-11-24 |
| [`LoopKit/Loop`](https://github.com/LoopKit/Loop) | App de lazo cerrado | **MIT con excepciones** (`LICENSE.md`, 15.235 B) | 1.761 / 1.458 | 2026-11-25 |
| [`tidepool-org/platform`](https://github.com/tidepool-org/platform) | Plataforma de datos de diabetes (servidor) | BSD-2-Clause (`LICENSE`, 1.295 B) | 31 / 16 | 2026-11-25 |
| [`tidepool-org/uploader`](https://github.com/tidepool-org/uploader) | Subida desde dispositivos (bombas, medidores) | BSD-2-Clause (`LICENSE`, 1.299 B) | 128 / 84 | 2026-11-24 |
| [`tidepool-org/blip`](https://github.com/tidepool-org/blip) | Visualización clínica de datos de diabetes | BSD-2-Clause (`LICENSE`, 1.295 B) | 112 / 52 | 2026-11-25 |

**La frontera de licencia de este plano no es tecnológica, es arquitectónica:** permisiva en el
algoritmo y en el dato, copyleft en la plataforma de monitorización que el paciente despliega.
Un *engagement* se construye sobre `oref0`/`LoopKit`/Tidepool y **no forkea Nightscout**.

### ⚠️ `LoopKit/Loop` es MIT **con excepciones**, y la excepción es de activos

`LICENSE.md` pesa 15.235 B para una licencia MIT de 1 KB. La línea 1 lo dice: *«Loop is released
under the MIT license (MIT) — With exceptions for frameworks and graphics, noted below»*, y el
fichero enumera 8 frameworks embebidos y los gráficos. GitHub lo reporta como `NOASSERTION`
precisamente por eso. Una puerta de licencia que pregunte *«¿es MIT?»* contesta «sí» y **se salta
la reserva sobre los gráficos**, que es justo lo que un derivado comercial redistribuye.

### Agentes y herramientas agénticas del plano — verificados uno por uno

Lo que hay es pequeño, y por primera vez en esta KB **lo mejor del plano agéntico es un framework
académico mantenido**, no una plantilla de proveedor:

| Repo | Qué hace | Licencia (por bytes) | ★ / forks | Push |
|---|---|---|---|---|
| [`StanfordBDHG/HealthGPT`](https://github.com/StanfordBDHG/HealthGPT) | Consulta en lenguaje natural sobre datos de HealthKit (wearable del paciente) | MIT (`LICENSE.md`, 1.122 B) | 1.964 / 181 | 2026-07-14 |
| [`StanfordSpezi/SpeziLLM`](https://github.com/StanfordSpezi/SpeziLLM) | Módulo LLM (local y remoto) para apps de salud digital | MIT (`LICENSE.md`, 1.121 B) | 290 / 46 | 2026-11-21 |
| [`StanfordSpezi/Spezi`](https://github.com/StanfordSpezi/Spezi) | Framework de apps de salud digital: consentimiento, cuestionarios, dispositivos | MIT (`LICENSE.md`, 1.121 B) | 261 / 27 | 2026-11-22 |
| [`AminAlam/meddev-agent-skills`](https://github.com/AminAlam/meddev-agent-skills) | *Skills* agénticas para trabajo regulatorio de dispositivo médico | MIT (`LICENSE`, 1.066 B) | 44 / 8 | — |
| [`Infinite-Labs-AI/hermes-health-apollo`](https://github.com/Infinite-Labs-AI/hermes-health-apollo) | Agente local-first sobre wearable y calendario | MIT (`LICENSE`, 1.072 B) | 29 / 4 | — |
| [`gustmd0121/ECG-Agent`](https://github.com/gustmd0121/ECG-Agent) | Agente de interpretación de ECG | MIT (`LICENSE`, 1.072 B) | 12 / 1 | — |
| [`bryan-basg/samd-starter-kit`](https://github.com/bryan-basg/samd-starter-kit) | Andamiaje de proyecto SaMD (software como dispositivo médico) | MIT (`LICENSE`, 1.085 B) | 8 / 3 | — |

Siete filas reales. **Las cuatro últimas están entre 8 y 44 estrellas**: se citan porque son
permisivas y existen, no porque estén maduras. `Spezi` + `SpeziLLM` es lo único del bloque con
mantenimiento continuo medido (push esta semana) y respaldo institucional (Stanford).

### ⛔ Capa de corrección — y rompe una racha que esta KB venía acumulando

| Repo | Lo que dice el metadato | Lo que dicen los bytes | Veredicto |
|---|---|---|---|
| [`thinkwee/HiMe`](https://github.com/thinkwee/HiMe) | `NOASSERTION` (74★/11f) | `LICENSE` 4.649 B, línea 3: **`# PolyForm Noncommercial License 1.0.0`**, 5 apariciones de *noncommercial* | **NO ADOPTABLE.** Agente personal de salud, no usable en trabajo de cliente |
| [`elkimek/get-based`](https://github.com/elkimek/get-based) | AGPL-3.0 (168★/34f) | `LICENSE` 34.523 B, línea 1 `GNU AFFERO GENERAL PUBLIC LICENSE` | Copyleft de red. Real y activo, **no incorporable** |
| [`openregulatory/templates`](https://github.com/openregulatory/templates) | `NOASSERTION` (201★/60f, push 2026-10-21) | `LICENSE.md` 19.089 B, título: **`Creative Commons Attribution-NonCommercial-ShareAlike 4.0`** | **NO ADOPTABLE EN ENTREGA DE PAGO.** Ver el aviso de abajo: es la trampa comercial del pase |

**`NOASSERTION` → permisiva genuina ya NO es 10 de 10.** Esta KB venía anotando la racha desde el
ciclo 5 y el pase c8 la cerró en «10 de 10». `thinkwee/HiMe` es el **primer contraejemplo
medido**: `NOASSERTION` que esconde una licencia **no comercial** (PolyForm NC 1.0.0, que no es
OSI). La regla operativa no cambia —*abrir el fichero*— pero la **inferencia optimista sí**: de
`NOASSERTION` no se sigue «permisiva», se sigue «sin medir». Corregido aquí contra la nota de c8.

### ⚠️ La trampa comercial del pase: las plantillas de QMS regulatorio son NonCommercial

Es la trampa más caramente relevante para una consultora, porque es **exactamente el repo al que
uno alargaría la mano**. `openregulatory/templates` (201★, activo) ofrece plantillas de ISO 13485
/ MDR / expediente técnico: justo el entregable de un proyecto de dispositivo. Y es
**CC-BY-NC-SA-4.0**: *NonCommercial*. Usarlas en un proyecto facturado incumple la licencia.

La alternativa permisiva existe pero está parada: [`innolitics/rdm`](https://github.com/innolitics/rdm)
(*Regulatory Documentation Manager*, MIT verificado `LICENSE.txt` 1.060 B, 145★/36f) **sin push
desde 2022-10-27**. Es decir: en documentación regulatoria de dispositivo, **lo permisivo está
abandonado y lo mantenido es no comercial**. Hueco (h), nuevo y colocable.

### El contador de agentes verticales — octava medición consecutiva, y sigue en 1

La consulta de referencia del ciclo 5, repetida sin cambios:

| Consulta (canal `search/repositories`) | c5 | c6 | c10 (hoy) |
|---|---|---|---|
| `healthcare agent created:>2026-08-01 stars:>=50` | 1 | 1 | **1** |

Y la medición propia de este plano, con consultas cortas (la lección de c6: acortar antes de
concluir que no hay nada):

| Consulta | Resultados | Lo más estrellado y su realidad |
|---|---|---|
| `vital signs agent` | 32 | El primero es un falso positivo (`jettbrains/-L-`, GPL-3.0); los tres siguientes genuinos tienen **0 estrellas** |
| `ECG agent` | 80 | 27★ · 12★ · 5★ · 4★ · 4★ — la categoría entera en dígitos simples |
| `medical device agent` | 130 | Primero falso positivo (volcado de referencias, 79★); el mejor real es `meddev-agent-skills` 44★ |
| `telemonitoring AI` | 9 | Nada con tracción |
| `biosignal LLM` | 14 | Nada con tracción |
| `CGM LLM` | 26 | Nada con tracción |

**Octava medición consecutiva**, ahora en el plano con más despliegue del sector: 1.049 repos bajo
`remote patient monitoring` y una capa agéntica cuyo techo real son 44 estrellas. El patrón
atravesó FHIR, imagen, OMOP, sumisión regulatoria y dispositivo. Ya no se reporta como hueco: es
la forma del sector, y la oportunidad está en construir la capa, no en buscarla.

---

## Pase 2026-11-25 (c11) — el plano del medicamento: tres sub-planos, tres resultados, y el discriminante **no** es el regulador

Quinto pase del día, plano nuevo: **medicación — farmacovigilancia, interacción fármaco-fármaco y
farmacogenómica**. Este plano permite algo que los diez pases anteriores no permitían: una
**comparación controlada de tres vías** dentro de la misma industria, el mismo año y la misma
categoría de tarea («juicio clínico»). Los tres resultados son distintos, y el resultado refuta la
lectura ingenua de **P12**.

### El hallazgo central: la presión regulatoria NO predice la oferta permisiva; la licencia del CONTENIDO sí

| Sub-plano | Presión regulatoria | Licencia del contenido de conocimiento | Oferta permisiva medida |
|---|---|---|---|
| **Farmacovigilancia** (ICSR, señal) | **MÁXIMA** — notificación legalmente obligatoria en todas las jurisdicciones | **MedDRA de pago** (escala por ingresos) + **WHODrug** por suscripción de la UMC | `pharmacovigilance stars:>=10` → **12 repos en todo el mundo**; el multiagente académico de referencia **sin fichero de licencia**; el único sistema E2B completo es **GPL-3.0** |
| **Interacción fármaco-fármaco clínica** | MEDIA — es CDS, no hay mandato | **Propietaria** (First Databank, Multum); DrugBank es **CC BY-NC 4.0** | `clinical decision support drug` → 191 repos, y **los diez primeros por estrellas suman ~42★** (máximo 8★), casi ninguno con licencia. El único institucional es `HL7/PDDI-CDS` con **5★** |
| **Farmacogenómica** (dosificación) | **NINGUNA** — el CPIC no es un regulador | **CPIC = CC0 1.0**, dedicación al dominio público (verificado en bytes) | **SANO Y VIVO**: `PharmCAT` MPL-2.0 203★/68f, `pypgx` MIT 99★ con push del 24-nov, `PharMe` MIT del Hasso-Plattner |

Leído en vertical: **el sub-plano con más obligación legal es el que tiene menos software abierto, y
el que no tiene ninguna obligación es el único con herramientas permisivas mantenidas.** La
correlación con la presión regulatoria es *inversa*. La correlación con la licencia del contenido es
perfecta.

**P12 no se cae, se corrige.** La secuencia que el ciclo 6 observó («el regulador declara → el
organismo publica una IG → aparecen implementaciones permisivas») describía la **capa de formato**.
Para la **capa de juicio** hace falta una segunda condición que el ciclo 6 no aisló: *que el cuerpo
de conocimiento con el que se juzga sea libre*. El regulador crea la **obligación**; la licencia del
contenido decide si el código abierto puede **cumplirla**.

Y la ley del pase financiero («el open source permisivo sigue al formato de fichero, no a la
decisión») **se confirma aquí por tercera vez y en el caso más difícil**: el formato ICSR *sí* tiene
implementación abierta —`FreeVigilance/E2B` (GPL-3.0, refs=82) y `Pharma-Intelligence-Os`
(Apache-2.0)— mientras el juicio que viaja dentro de ese formato no tiene ninguna. El sobre está
resuelto; la carta no.

### Consecuencia comercial, dicha sin adornos

Donde la obligación es máxima y el contenido está gravado hay **a la vez** el hueco más grande y la
mayor disposición a pagar — es decir, es donde está el margen. Pero **el entregable no puede
prometerse «todo open source»**, por la misma razón que el ciclo 6 estableció para el CPT. Lo que se
vende es la **capa de juicio sobre contenido que el cliente ya licencia**: un laboratorio que notifica
ya paga MedDRA. Lo que Globant aporta es el triaje, la deduplicación, la narrativa y la trazabilidad,
y el entregable con margen es **la biblioteca de reglas y el banco de pruebas**, que el cliente posee.

En farmacogenómica la postura es la opuesta y hay que decirlo igual de claro: **ahí sí se puede
prometer una pila abierta de punta a punta**, porque el contenido es CC0 y el motor es MPL-2.0.
Es el único sub-plano de toda esta KB del que puede decirse eso sobre una tarea de juicio clínico.

### Agentes y herramientas agénticas del plano — verificados uno por uno

Existencia por `git ls-remote`; licencia por bytes del fichero real (puerta v7, ver P32); ★/forks y
`push` por `search/repositories` en la misma llamada.

| Repo | Licencia (bytes) | ★/forks | Push | Qué es, y por qué está aquí |
|---|---|---|---|---|
| [`snap-stanford/Biomni`](https://github.com/snap-stanford/Biomni) | Apache-2.0 (11.357 B) | 4.111★/751f | 2026-11-23 | Agente biomédico general de Stanford. Ya estaba en la KB; **re-medido este pase** y sigue activo. Razón 5,5 |
| [`ChazY11/medradar`](https://github.com/ChazY11/medradar) | **MIT** (1.328 B) | 428★/27f | **2026-11-25** | 375.378 eventos de **seis fuentes públicas gratuitas**, cobertura 1966–2026, 1.157 pruebas *offline*. Investigación de evidencia sobre cambio tecnológico médico. `search` lo daba como `NOASSERTION`; los bytes dicen MIT |
| [`Shakesbeery/vigipy`](https://github.com/Shakesbeery/vigipy) | MIT (1.068 B) | 20★/6f | 2026-10-21 | **El motor de desproporcionalidad permisivo del plano** (PRR, ROR, BCPNN, GPS) en Python. Pequeño, pero es el único mantenido con licencia usable |
| [`KarelDO/BioDEX`](https://github.com/KarelDO/BioDEX) | MIT (1.075 B) | 69★/8f | 2024-01-29 | **El oráculo**: extracción de ICSR contra informes **reales** de la FDA. Parado desde 2024, pero un banco de pruebas envejece mucho mejor que una plataforma (ver P22) |
| [`pryndor/Lixplore_cli`](https://github.com/pryndor/Lixplore_cli) | MIT (1.078 B) | 36★/7f | 2026-10-25 | Exploración de literatura por CLI: la pata de cribado bibliográfico, que es obligación legal en PV |
| [`JamesANZ/medical-mcp`](https://github.com/JamesANZ/medical-mcp) | MIT (1.071 B) | 122★/39f | 2026-10-15 | MCP sobre RxNorm y fuentes de medicamento. **Razón 3,1** → se despliega, no sólo se estrella |
| [`cyanheads/openfda-mcp-server`](https://github.com/cyanheads/openfda-mcp-server) | Apache-2.0 (10.772 B) | 6★/3f | 2026-11-23 | MCP sobre openFDA. Diminuto en estrellas y **activo**; refs=112 |
| [`alvinhenrick/medirag`](https://github.com/alvinhenrick/medirag) | MIT (1.070 B) | 9★/6f | 2026-05-28 | RAG sobre etiquetado de medicamento (DailyMed). Razón 1,5 |
| [`forever-healthy/evidence-mcp`](https://github.com/forever-healthy/evidence-mcp) | MIT (1.090 B) | 7★/0f | **2026-11-25** | MCP de evidencia de la Forever Healthy Foundation. Push de hoy |
| [`WeDoCareGlobal/Pharma-Intelligence-Os-Production`](https://github.com/WeDoCareGlobal/Pharma-Intelligence-Os-Production) | Apache-2.0 (11.359 B) | **0★/1f** | 2026-11-24 | Revisión de ICSR con verificación humana, E2B(R3), gestión de señal PRR/ROR y borradores de PSUR. **Se tabula con su cifra real: cero estrellas, cuatro días de vida.** Es el único proyecto permisivo que cubre el flujo completo; no es todavía una dependencia, es una lectura de diseño |

### La única pila agéntica de juicio clínico que puede entregarse 100 % abierta

| Repo | Licencia (bytes) | ★/forks | Push | Papel |
|---|---|---|---|---|
| [`PharmGKB/PharmCAT`](https://github.com/PharmGKB/PharmCAT) | **MPL-2.0** (16.725 B, banda canónica) | 203★/68f | 2026-10-17 | Anotador clínico farmacogenómico: VCF → diplotipos → recomendación CPIC. **El motor** |
| [`cpicpgx/cpic-data`](https://github.com/cpicpgx/cpic-data) | **CC0 1.0** declarado en `LICENSE.md` (3.234 B) | 34★/2f | **2026-11-19** | **El contenido**, y es dominio público. Pide atribución, no la exige como condición |
| [`sbslee/pypgx`](https://github.com/sbslee/pypgx) | MIT (1.080 B) | 99★/22f | **2026-11-24** | Llamada de genotipos farmacogenéticos en Python. Activo |
| [`PharmGKB/vcf-parser`](https://github.com/PharmGKB/vcf-parser) | MPL-2.0 | 9★/1f | 2026-08-28 | Pieza de entrada de PharmCAT |
| [`hpi-dhc/PharMe`](https://github.com/hpi-dhc/PharMe) | MIT (1.082 B) | 23★/9f | 2025-08-20 | **EMEA**: app paciente-clínico del Hasso-Plattner-Institut sobre recomendaciones CPIC. refs=298 |
| [`dgidb/dgidb`](https://github.com/dgidb/dgidb) | MIT (1.101 B) | 97★/32f | 2025-08-12 | Interacciones fármaco-gen (Griffith Lab). Razón 3,0 |

**MPL-2.0 es copyleft débil por fichero**: PharmCAT se puede invocar y distribuir junto a código
propietario; lo que no se puede es modificar sus ficheros y cerrarlos. Para una integración es una
restricción sin consecuencia práctica, y hay que decirlo porque «copyleft» suele leerse como bloqueo.

### ⛔ Capa de corrección — seis filas que NO son adoptables, y dos son las que un buscador pondría primero

| Repo | Lo que parece | Lo que miden los bytes |
|---|---|---|
| [`jihyechoi77/malade`](https://github.com/jihyechoi77/malade) | El sistema **multiagente académico de farmacovigilancia** más citado (LLM + openFDA) | **SIN fichero de licencia.** refs=4, 15 variantes de nombre × 2 ramas, todas 404. Sin push desde 2025-02-19. El trabajo de referencia del plano **no se puede usar** |
| [`DavidOsherdiagnostica/israel-drugs-mcp-server`](https://github.com/DavidOsherdiagnostica/israel-drugs-mcp-server) | `NOASSERTION` en la API; 19★/10f, el único activo israelí del plano | **CC BY-NC-SA 4.0** (3.690 B, título en la línea 1): **No Comercial + ShareAlike sobre SOFTWARE**, no sobre datos. Caso raro y bloqueo total en trabajo de cliente |
| [`openpharma-org/drugbank-mcp-server`](https://github.com/openpharma-org/drugbank-mcp-server) | MCP listo sobre DrugBank, 11★/4f | **Doble bloqueo**: sin fichero de licencia **y** el contenido que envuelve es **CC BY-NC 4.0** (comercial requiere licencia pagada de DrugBank) |
| [`PacificBiosciences/pb-StarPhase`](https://github.com/PacificBiosciences/pb-StarPhase) | `NOASSERTION`, 27★/6f, llamador PGx de PacBio | **EULA propietario**: «Pacific Biosciences Software License Agreement» (8.568 B). **Segunda** confirmación de la regla (10) de P28: de `NOASSERTION` se sigue «sin medir», nunca «permisiva» |
| [`HHS/pillbox-engine`](https://github.com/HHS/pillbox-engine) | Repo del **Departamento de Salud de EE.UU.**, refs=64 | **SIN licencia** tras 15 nombres × 2 ramas. Instancia norteamericana del patrón del NHS: agencia nacional que publica sin licenciar |
| [`fabkury/ndc_map`](https://github.com/fabkury/ndc_map) · [`open-pgx/openpgx`](https://github.com/open-pgx/openpgx) | Mapeos NDC y PGx con 104★ y 13★ | Ambos **sin fichero de licencia**; refs=2 cada uno |

### El contador de agentes verticales — novena medición consecutiva, y sigue clavado en 1

| Consulta | Resultado |
|---|---|
| `medication agent stars:>=10` | **total = 1** en todo el mundo, y es `yixinzhang98/otc_med_chat_agent` (199★/32f, **sin licencia**, sin push desde 2025-07-29) |
| `pharmacovigilance stars:>=10` | **total = 12**, el primero parado desde enero de 2024 |
| `WHODrug` | **total = 5** repos en todo GitHub |
| `deprescribing` | **total = 30** |

Novena medición consecutiva (legal, financial, healthcare c5–c11) de que **no hay un boom de agentes
verticales permisivos**. Lo que añade un pase es **deuda de descubrimiento**, no crecimiento del sector.

---

## Pase 2026-11-28 (c12) — el plano del diagnóstico: la tubería se puede adoptar, el cerebro no

Sexto plano nuevo de la KB y el primero en el que **la capa que bloquea no es el código ni el
contenido: son los pesos**. La patología digital tiene substrato grande (509 repos en
`topic:pathology`), masa permisiva real (**136 repos MIT** sólo en `topic:digital-pathology`) y
una capa agéntica que por primera vez **no está vacía**. Pero todos los modelos fundacionales que
aportan la capacidad diagnóstica están licenciados para no-comercial, y el único que declara
Apache-2.0 añade una cláusula de uso en el README que lo excluye de cualquier despliegue.

### El hallazgo central: la línea de licencia cambió de sitio

En los once pases anteriores la frontera caía entre **código** (permisivo) y **contenido**
(gravado: SNOMED, LOINC, X12, vademécums). En este plano el código es adoptable y el contenido es
público (TCGA, PANDA, CPTAC). Lo que no se puede usar es **el modelo entrenado**:

| Capa | Qué aporta | Licencia medida | ¿Entregable a cliente comercial? |
|---|---|---|---|
| Lectura de la laminilla | abrir/recortar/teselar WSI | LGPL-2.1 · BSD · Apache-2.0 · MIT | **Sí** |
| Tubería y orquestación | agente, MIL, pipeline, informe | Apache-2.0 · MIT | **Sí** |
| Visor y plataforma | anotar, revisar, desplegar | BSD-3 (web) · GPL-3.0 (escritorio) | Sí el web, **no** el escritorio |
| **Modelo fundacional** | **la capacidad diagnóstica** | **CC-BY-NC-ND · CC-BY-NC-SA · CC-BY-NC** | **No** |

**Consecuencia, dicha sin adornos:** en patología digital se puede entregar el 100 % del arnés y
el 0 % del cerebro. El modelo lo pone el cliente (pesos propios o licencia comercial del
laboratorio) o un proveedor con autorización regulatoria por API. Un entregable «todo abierto» en
este plano es técnicamente imposible hoy, y conviene decirlo en la propuesta antes de que lo diga
el jurídico del cliente.

### Agentes y orquestadores nuevos — verificados uno por uno

Licencia leída **por bytes** en `raw.githubusercontent.com` y existencia por `git ls-remote`
(ambas el 2026-11-28). El tamaño del fichero de licencia se incluye porque es lo que distingue una
licencia real de un badge.

| Agente | Repo | Licencia (bytes) | ★ / forks | Último push | Qué hace |
|---|---|---|---|---|---|
| PathAgent | [G14nTDo4/PathAgent](https://github.com/G14nTDo4/PathAgent) | Apache-2.0 (`LICENSE`, 11357 B) | 58★ / 7f | 2026-11-21 | **ECCV 2026.** Primer agente *training-free* para WSI: un Executor hace razonamiento multi-paso, un Navigator recupera evidencia y el agente **elige la magnificación** según el estado del análisis. Orquesta modelos de patología ya existentes en vez de entrenar uno. |
| STAMP | [KatherLab/STAMP](https://github.com/KatherLab/STAMP) | MIT (`LICENSE`, 1071 B) | 134★ / 65f | 2026-08-21 | Protocolo de extremo a extremo (teselado → extracción de rasgos → MIL → métricas) para biomarcadores en tumor sólido. **La razón ★/forks más baja de la capa agéntica: 2,06.** Kather Lab (Dresde/Aquisgrán). |
| HistoGPT | [marrlab/HistoGPT](https://github.com/marrlab/HistoGPT) | Apache-2.0 (`LICENSE`, 11357 B) | 103★ / 19f | 2025-09-04 | Genera el **informe patológico** a partir de la laminilla completa (Helmholtz Múnich). |
| HistGen | [dddavid4real/HistGen](https://github.com/dddavid4real/HistGen) | Apache-2.0 (`LICENSE`, 11357 B) | 86★ / 8f | 2024-12-23 | Generación de informe WSI con alineamiento local-global. |
| KEEP | [MAGIC-AI4Med/KEEP](https://github.com/MAGIC-AI4Med/KEEP) | MIT (`LICENSE`, 1115 B) | 73★ / 6f | 2026-04-17 | Modelo visión-lenguaje de patología **con grafo de conocimiento** acoplado; diagnóstico zero-shot. |
| Quilt-LLaVA | [aldraus/quilt-llava](https://github.com/aldraus/quilt-llava) | MIT (`LICENSE`, 1080 B) | 89★ / 13f | 2024-06-28 | VLM de patología entrenado sobre vídeo educativo; razonamiento sobre región. |
| wsi-mcp | [eliem08/wsi-mcp](https://github.com/eliem08/wsi-mcp) | Apache-2.0 (`LICENSE`, 11358 B) | 0★ / 0f | 2026-10-10 | **Servidor MCP para WSI.** Único MCP del plano con licencia permisiva verificada. Sin tracción (0★): sirve como punto de partida, no como dependencia. |

Registro de descubrimiento del plano:
[G14nTDo4/Awesome-Pathology-Agents](https://github.com/G14nTDo4/Awesome-Pathology-Agents) (95★,
**sin fichero de licencia**, push 2026-09-02) — 40 repos únicos. Es el canal que produjo esta
tabla; úsese como índice, no como dependencia.

### El contador de agentes verticales — décima medición, y **por primera vez se mueve**

La barra de esta KB (permisivo verificado por bytes + existe en canal primario + específico de la
industria + **orquestación**, no sólo un modelo con código) daba 1 durante nueve pases
consecutivos. En este plano da **3**:

| | Agentes adoptables | Comentario |
|---|---|---|
| c5–c11 (9 mediciones) | **1** | clavado |
| c12 (patología) | **3** | PathAgent + STAMP + wsi-mcp |

Y si se baja la barra a «modelo vertical con licencia permisiva y código de inferencia» se suman
**4 más** (HistoGPT, HistGen, KEEP, Quilt-LLaVA). Dicho con precisión: lo que se movió no es el
sector, es **este plano concreto**, y se movió porque la investigación académica en patología
publica con Apache-2.0/MIT el código del método mientras reserva los pesos. Ninguno de los siete
tiene perfil de sistema desplegado: por la regla ★/forks del ciclo 6 todos son librerías
(razón 2,06 el mejor; 8,9 la mediana).

### ⛔ Capa de corrección — doce filas que un buscador pondría primero y **no son adoptables**

| Repo | ★ | Lo que parece | Lo que dicen los bytes |
|---|---|---|---|
| [mahmoodlab/UNI](https://github.com/mahmoodlab/UNI) | 800★ | el modelo fundacional de referencia | **CC-BY-NC-ND-4.0** (`LICENSE`, 17529 B). No comercial **y sin derivados**: no se puede ni afinar. |
| [mahmoodlab/CONCH](https://github.com/mahmoodlab/CONCH) | 542★ | VLM de patología | **CC-BY-NC-ND-4.0** (`LICENSE`, 17528 B). |
| [mahmoodlab/TITAN](https://github.com/mahmoodlab/TITAN) | 380★ | GitHub muestra `NONE` | **No existe fichero de licencia** (probadas 9 rutas). El README §154 declara **CC-BY-NC-ND-4.0** y **prohíbe explícitamente los modelos entrenados sobre salidas de TITAN o los datasets creados con él**: la destilación está vetada por contrato. |
| [lilab-stanford/MUSK](https://github.com/lilab-stanford/MUSK) | 252★ | *Nature*, Stanford | **Sin fichero de licencia**; README §232 con **el mismo texto** NC-ND y la misma cláusula anti-destilación. |
| [mahmoodlab/HEST](https://github.com/mahmoodlab/HEST) | 453★ | dataset + librería | **CC-BY-NC-SA-4.0** (`LICENSE.md`, 19173 B). |
| [openmedlab/PathoDuet](https://github.com/openmedlab/PathoDuet) | 227★ | GitHub muestra `NOASSERTION` | **CC-BY-NC-4.0** (`LICENSE`, 19334 B). |
| [prov-gigapath/prov-gigapath](https://github.com/prov-gigapath/prov-gigapath) | 647★ | **Apache-2.0**, y lo es (`LICENSE`, 11356 B) | El README §238 dice: «**Any** deployed use case of the model —commercial or otherwise— is out of scope […] intended for research use only». Y los pesos exigen aceptar términos en Hugging Face. **Licencia permisiva + restricción de uso fuera de la licencia + descarga con verja.** |
| [XinhengLyu/WSI-Agents](https://github.com/XinhengLyu/WSI-Agents) | 57★ | badge «License: MIT» + sección «## License» que remite a `LICENSE` | **Ese fichero no existe** (probadas 9 rutas, ninguna 200). El repo sí existe (`d3f9d749`). MIT declarado, MIT no otorgado. |
| [Wenchuan-Zhang/Patho-R1](https://github.com/Wenchuan-Zhang/Patho-R1) | 110★ | agente de razonamiento | Sin licencia y sin mención en README. Todos los derechos reservados. |
| [Wenchuan-Zhang/Patho-AgenticRAG](https://github.com/Wenchuan-Zhang/Patho-AgenticRAG) | 79★ | RAG agéntico de patología | Igual: sin licencia, sin mención. |
| [mahmoodlab/CLAM](https://github.com/mahmoodlab/CLAM) | 1779★ | el repo más estrellado del plano | **GPL-3.0** (`LICENSE.md`, 34915 B). Usable, pero contamina el entregable. Último push 2025-04-14. |
| [pharmai/plip](https://github.com/pharmai/plip) | 735★ | PLIP, el CLIP de patología | **GPL-2.0** (`LICENSE.txt`, 15140 B). |

### Las dos trampas nuevas de este pase, nombradas para reutilizarlas

1. **Licencia-en-README sin fichero** (TITAN, MUSK, WSI-Agents). La puerta de licencia por bytes
   da «sin licencia» en los tres casos, pero el README dice cosas **opuestas**: en TITAN y MUSK
   *restringe* (NC-ND + anti-destilación), en WSI-Agents *libera* (MIT). Conclusión operativa:
   cuando no hay fichero, **hay que leer el README antes de clasificar**, y el README nunca mejora
   la situación jurídica — sólo informa de ella.
2. **Apache-2.0 con cláusula de uso fuera de la licencia** (prov-gigapath). Es la primera vez que
   esta KB encuentra un repo cuya licencia **pasa** la puerta y cuyo uso previsto está vetado en
   prosa. Una puerta de CI que sólo lea `LICENSE` lo aprueba. Hace falta leer también el README
   buscando `deployed`, `research use only`, `out of scope` y la verja de Hugging Face.

### Nota de método — el `+` entre cualificadores produce ceros falsos (corrección propia)

Durante este mismo pase se midió `topic:pathology+topic:mcp` → **0** y
`topic:lims+topic:laboratory` → **0**, y se estuvo a punto de escribirlos como huecos. Con espacio
en lugar de `+` los mismos registros dan **4** y **235**. El `+` viaja literal en el cuerpo de
`-f q=` y GitHub lo busca como texto. **Cuatro ceros falsos en un solo pase, de origen propio y no
de la API.** Regla: en `search/repositories`, los cualificadores se separan con **espacio**, y un
`0` sólo es un hueco después de repetir la consulta con espacio.

## Pase 2026-11-29 (c13) — el plano de la población: la capa de juicio está en CERO y no es por licencia

> Plano nuevo: **vigilancia poblacional** (brote + resistencia antimicrobiana + vigilancia genómica
> y ambiental). Los doce planos anteriores (c5–c12) eran todos del **paciente individual**;
> este es el primero cuyo sujeto es **una población** y cuyo obligado es **un Estado**.
> Censo de control ANTES de buscar, sobre 6.328 líneas y nueve ficheros vivos:
> `SORMAS` 0 · `nextstrain` 0 · `WHONET` 0 · `GLASS` 0 · `Epi Info` 0 · `NHSN` 0 ·
> `Go.Data` 0 · `OpenHIM` 0 · `outbreak` 0 · `surveillance` 0 · `public health` 0 ·
> `vaccine` 0 · `immunization` 0. `DHIS2` daba 46 pero **sólo como app de captura Android**,
> nunca como vigilancia. Suelo virgen confirmado por conteo, no por impresión.

### La medición que define el plano

`epidemiology agent LLM stars:>=10` → **0 resultados en todo el mundo**.

Y el cero **sobrevive al acortamiento**, que es la prueba que esta KB se exige a sí misma
(regla del pase financiero, TREND 33). Al acortar aparece el motivo y es un hallazgo propio:

| Consulta | Resultados | Líder | Qué es realmente |
|---|---|---|---|
| `epidemiology agent LLM stars:>=10` | **0** | — | la medición limpia de la capa de juicio |
| `epidemiology agent` | 119 | [starsimhub/covasim](https://github.com/starsimhub/covasim) MIT 291★ | **modelo basado en agentes (ABM)**, no agente LLM |
| `outbreak agent` | 142 | [irawinder/EpiSim](https://github.com/irawinder/EpiSim) MIT 21★ | ABM otra vez |
| `public health LLM` | 103 | [agentvitals/checkup](https://github.com/agentvitals/checkup) AGPL-3.0 91★ | **colisión**: «agent vitals» = salud de agentes de IA |
| `epidemic intelligence` | 70 | [tapshyamangal567/Epiwatch-](https://github.com/tapshyamangal567/Epiwatch-) 13★ | los cinco primeros SIN LICENCIA (13★/3★/2★/2★/2★) |

**«Agent» es el término más sobrecargado que esta KB ha medido: tiene TRES sentidos en
epidemiología** — agente LLM, modelo basado en agentes (desde los años 90) y *agente
infeccioso* (el patógeno). Un listicle que cuente «agentes de epidemiología» reporta una
población sana de 119 repos con líder MIT de 291★ cuando la población de agentes LLM es **cero**.
Es la confirmación más nítida de la regla de los dos modos: recuento BAJO = vocabulario de
consultor; recuento ALTO = COLISIÓN que el recuento no muestra.

### Capa de juicio — las seis filas que existen, y por qué ninguna es un punto de partida

| Agente | Repo | Licencia (bytes) | Señal | Estado |
|---|---|---|---|---|
| PH-LLM | [luoyuanlab/PH-LLM](https://github.com/luoyuanlab/PH-LLM) | **SIN FICHERO DE LICENCIA** (15 nombres × 2 ramas) | 19★/1f | El único repo del mundo llamado «LLM for Public Health» **no es adoptable** · push 2025-09-10 |
| cdc-health-mcp | [cyanheads/cdc-health-mcp-server](https://github.com/cyanheads/cdc-health-mcp-server) | Apache-2.0 (10.773 B) | 5★/0f | **Lo más nuevo y lo más usable** · mortalidad, vacunación, vigilancia CDC · push 2026-11-28 |
| healthcare-mcp-public | [Cicatriiz/healthcare-mcp-public](https://github.com/Cicatriiz/healthcare-mcp-public) | MIT | 133★/38f | El más estrellado del nicho MCP sanitario público · **parado 15 meses** (2025-08-16) |
| healthcare-data-mcp | [ajhcs/healthcare-data-mcp](https://github.com/ajhcs/healthcare-data-mcp) | MIT | 9★/2f | 18 servidores MCP locales de inteligencia de mercado · push 2026-09-29 |
| contagionwatcher | [LSaiko/contagionwatcher](https://github.com/LSaiko/contagionwatcher) | MIT (1.063 B) | 0★/0f | Panel US sobre **CDC NNDSS** · licencia limpia, cero tracción · push 2026-09-06 |
| checkup | [agentvitals/checkup](https://github.com/agentvitals/checkup) | AGPL-3.0 (34.522 B) | 91★/1f | **NO ES DEL PLANO** — colisión de nombre, documentada para que no vuelva a contarse |

`public health mcp server` → 43 resultados; el único con licencia permisiva, mantenido y
realmente sobre vigilancia es `cdc-health-mcp-server`, de **cinco estrellas y un día de vida**.

### Simulación — la capa permisiva, viva y la única con un incumbente claro

Aquí sí hay substrato, y es **todo MIT**. `org:starsimhub` → 58 repos; los cinco primeros, MIT:

| Modelo | Repo | Licencia (bytes) | Señal | Para qué |
|---|---|---|---|---|
| Covasim | [starsimhub/covasim](https://github.com/starsimhub/covasim) | MIT (1.094 B) | 291★/241f | ABM de referencia del sector · push 2026-11-21 |
| Starsim | [starsimhub/starsim](https://github.com/starsimhub/starsim) | MIT (1.114 B) | 45★/35f | **El sucesor**: framework multi-enfermedad · push 2026-11-27 |
| HPVsim | [starsimhub/hpvsim](https://github.com/starsimhub/hpvsim) | MIT | 19★/7f | VPH y cribado de cérvix · push 2026-11-21 |
| TBsim | [starsimhub/tbsim](https://github.com/starsimhub/tbsim) | MIT | 8★/4f | Tuberculosis sobre Starsim · push 2026-11-21 |
| EMOD | [InstituteforDiseaseModeling/EMOD](https://github.com/InstituteforDiseaseModeling/EMOD) | MIT (1.077 B) | — | El motor histórico del IDM, licencia limpia |
| SEIRS+ | [ryansmcgee/seirsplus](https://github.com/ryansmcgee/seirsplus) | MIT | 681★/218f | **El más estrellado del plano** pero parado desde 2023-03 |
| EpiRust | [thoughtworks/epirust](https://github.com/thoughtworks/epirust) | AGPL-3.0 | 107★/14f | De Thoughtworks, en Rust · parado 2024-02 · **AGPL** |
| JUNE | [IDAS-Durham/JUNE](https://github.com/IDAS-Durham/JUNE) | GPL-3.0 | 58★/18f | ABM del Reino Unido (Durham) · push 2026-04-14 |

**Matiz institucional que corrige una lectura fácil:** `org:InstituteforDiseaseModeling` da 93
repos y sus cinco más estrellados son todos NOASSERTION — parecería otra «agencia que publica
sin licenciar» (patrón de c11: NHS, NHA, HHS). **No lo es:** su motor insignia EMOD **es MIT
verificado por bytes**, y su organización-producto `starsimhub` licencia MIT de forma
sistemática. La lectura correcta es la contraria: *el repo de investigación queda sin licencia,
el repo de producto se licencia bien*. No heredar el veredicto de la organización al artefacto.

## Pase 2026-11-29 (c14) — el plano de la salud conductual: la primera capa donde la ley prohíbe el acto, no el dato

Censo de control **antes** de buscar, sobre las 7.059 líneas del KB: `depress` 0, `anxiet` 0,
`suicid` 0, `PHQ` 0, `GAD-7` 0, `CBT` 0, `substance` 0, `opioid` 0, `addiction` 0, `crisis` 0,
`counsel` 0, `autism` 0, `dementia` 0, `Alzheimer` 0, `DSM` 1, `psycho` 3. Plano virgen.
Los catorce pases anteriores cubrieron el paciente, el fármaco, el dispositivo, el diagnóstico
y la población; **ninguno cubrió la mente**.

**Hallazgo que ordena la tabla: por primera vez en catorce pases, la oferta agéntica permisiva
es APAC-académica y Norteamérica aporta sólo el substrato.** `mental health agent stars:>=10`
devuelve **9 repos en todo el mundo** y de esos 9 **uno solo tiene licencia** — y es una survey,
no un agente. La tabla siguiente es, literalmente, casi todo lo que existe.

| Nombre | Licencia | Descripción | Stars | Último push | Región |
|--------|----------|-------------|-------|-------------|--------|
| [SmartFlowAI/EmoLLM](https://github.com/SmartFlowAI/EmoLLM) | MIT | LLM de salud mental con pipeline completo: pre/post-training, dataset, evaluación, deploy y RAG. El activo permisivo más grande del plano, con diferencia | 1799 | 2026-06-18 | APAC |
| [scutcyr/SoulChat](https://github.com/scutcyr/SoulChat) | Apache-2.0 | Modelo conversacional de salud mental en chino (South China Univ. of Technology); entrenado para empatía multivuelta, no para diagnóstico | 776 | 2024-06-15 | APAC |
| [SteveKGYang/MentalLLaMA](https://github.com/SteveKGYang/MentalLLaMA) | MIT | Primera serie open source de instruction-following para **análisis interpretable** de salud mental; la rama que explica su salida en vez de clasificar | 327 | 2024-03-04 | EMEA |
| [StanfordSpezi/SpeziLLM](https://github.com/StanfordSpezi/SpeziLLM) | MIT | Módulo LLM del ecosistema Spezi (Stanford): ejecución local u OpenAI dentro de una app de salud. **Substrato agéntico, no terapeuta** | 290 | 2026-11-21 | North America |
| [scutcyr/SoulChat2.0](https://github.com/scutcyr/SoulChat2.0) | Apache-2.0 | Framework de "gemelo digital del consejero psicológico": modela el estilo de un terapeuta concreto en vez de un asistente genérico | 262 | 2025-09-29 | APAC |
| [CAS-SIAT-XinHai/CPsyCoun](https://github.com/CAS-SIAT-XinHai/CPsyCoun) | CC-BY-4.0 ⚠️ | [ACL 2024] Reconstrucción y evaluación de diálogo multivuelta de consejería a partir de informes. **Licencia de contenido, no de código** — ver aviso abajo | 263 | 2025-05-21 | APAC |
| [Emo-gml/Awesome-Mental-Health-LLMs](https://github.com/Emo-gml/Awesome-Mental-Health-LLMs) | MIT | Survey mantenida "de reconocedores de patrones a acompañantes personalizados". Es **el mapa del plano**, y el único repo con licencia de los 9 que devuelve la consulta de agentes | 146 | 2026-11-02 | APAC |
| [fuzzylabs/MindGPT](https://github.com/fuzzylabs/MindGPT) | Apache-2.0 | LLM conversacional de salud mental sobre fuentes del NHS/Mind (Fuzzy Labs, UK). Permisivo y europeo, pero **sin push desde 2023-09** | 44 | 2023-09-28 | EMEA |
| [PennShenLab/MentalChat16K](https://github.com/PennShenLab/MentalChat16K) | MIT | Benchmark de 16K conversaciones para entrenar y evaluar LLMs de salud conductual (UPenn). La pieza de evaluación que el plano sí tiene | 27 | 2025-02-24 | North America |
| [scutcyr/SoulChat-R1](https://github.com/scutcyr/SoulChat-R1) | Apache-2.0 | Dataset de cadena-de-pensamiento multivuelta para salud mental; el intento de hacer auditable el razonamiento, no sólo la respuesta | 22 | 2025-11-12 | APAC |

**Diez filas reales. Ninguna fila de cabecera ni de ejemplo** — contado y verificado.
Existencia de las 10 por `git ls-remote`; licencia por bytes de `LICENSE`; stars y `pushed`
por `search/repositories`.

### ⚠️ Dos trampas de licencia específicas de este plano

1. **`CPsyCoun` es CC-BY-4.0, no Apache.** Es una licencia de *obra*, pensada para datos y
   texto, no para software: no concede patentes y su cláusula de atribución se aplica a cada
   distribución. Sirve para entrenar y para citar; **no es una base de código** sobre la que
   construir un producto cliente sin pasar por legal.
2. **`X-D-Lab/MindChat` (721★, 58f, push 2024-09-13) es GPL-3.0** y queda fuera de la tabla
   a propósito, no por olvido. Es el segundo modelo de consejería en chino por tracción y es
   **copyleft fuerte**: contamina el producto derivado. Se registra aquí para que nadie lo
   "descubra" en el próximo pase y lo meta como permisivo.

### El cero que importa, y que no es un fallo de búsqueda

`Emo-gml/PsyLLM` (56★, push 2026-11-02) es el trabajo agéntico **más reciente** del plano
— razonamiento diagnóstico y terapéutico integrados — y **no tiene fichero de licencia**.
Igual que `jihyechoi77/malade` en el pase c11, el artefacto académico de referencia llega
sin licencia. Es el patrón más repetido de los catorce pases: *la novedad publica el paper,
no el permiso.*

## Pase 2026-11-30 (c15) — el plano de la plantilla: el solucionador es Apache-2.0 e industrial, y el agente de cuadrante no existe

Plano nuevo: **el clínico como empleado** (oferta y escasez, licenciatura y credencialización,
cuadrantes y turnos, reclutamiento internacional). Virgen al entrar, verificado por **ancla** y
no por palabra de tema, sobre 7.711 líneas: `credential` 0, `rostering` 0, `shift` 0, `staffing`
0, `burnout` 0, `recruit` 0, `residency` 0, `CPD` 0, `scope of practice` 0, `iHRIS` 0, `HRH` 0,
`WISN` 0, `Ahpra` 0, `ECFMG` 0, `NPPES` 0, `Timefold` 0, `OptaPlanner` 0.

> **Por qué este plano y no el ciclo de ingresos.** El censo por palabras de tema decía que
> facturación estaba virgen (`billing` 0, `payer` 0, `reimburs` 0, `DRG` 0, `medical coding` 0).
> **Las anclas decían lo contrario:** `CMS-0057` 18, `Da Vinci` 17, `X12` 21, `CPT` 41. El plano
> está trabajado y además cerrado por licenciamiento de CPT. Es la segunda confirmación en la
> KB de la regla del pase financiero: **comprobar los nombres de ancla, no las palabras del tema.**
> Lo mismo descartó el scribe ambiental de este plano: `scribe` 55, `ambient` 35, `Whisper` 9.

### La distinción de eje que hace válido este pase

Los catorce planos anteriores tienen por sujeto al **paciente** (diagnóstico, medicamento,
dispositivo, población, conductual) o al **dinero** (ciclo de ingresos). Este tiene por sujeto al
**trabajador**, y no es el mismo plano con otro nombre: aquí no hay PHI, el obligado es RRHH y no
el clínico, y la norma que aplica es laboral y de reconocimiento profesional, no sanitaria.
**Exclusión explícita:** la carga documental del clínico (scribe ambiental) ya está tomada y no
se vuelve a medir aquí.

### El hallazgo central: el oráculo publicable, probado DENTRO de una industria y en la misma semana

El pase financiero (c8) propuso que la oferta permisiva sigue un **oráculo publicable**, no el
formato de fichero. Este plano es la prueba más limpia que la KB ha podido montar, porque las dos
mitades comparten industria, comprador (el departamento de RRHH de un hospital) y semana de
medición, y **sólo** se diferencian en si la cosa que decide si el resultado es correcto puede
publicarse:

| Mitad del plano | ¿Se puede publicar el oráculo? | Oferta permisiva medida |
|-----------------|-------------------------------|-------------------------|
| **Cuadrante / turnos** | **Sí.** Las instancias de la *International Nurse Rostering Competition* (INRC 2010 / INRC-II) y una función de puntuación que cualquiera recomputa | **Industrial.** `or-tools` Apache-2.0 **14.474★** (push 2026-11-30) · `timefold-solver` Apache-2.0 **1.887★** (push 2026-11-30) · `timefold-quickstarts` Apache-2.0 609★ · `roster-wizard` MIT 65★ (push 2026-11-28) |
| **Credencialización / licenciatura** | **No.** La verificación en fuente primaria consulta registros cerrados (boards estatales, NPDB, FSMB) y en Alemania **un oráculo distinto por cada Land** | **Inexistente.** `provider credentialing` → **100 resultados y los diez primeros a 0★** · `medical licensure` → **7 en todo el mundo** |

El comprador es el mismo y el presupuesto de credencialización es mayor que el de cuadrantes.
La oferta va donde está el oráculo, no donde está el dinero.
**Pregunta que dimensiona el engagement:** *¿puede irse a un repo público la cosa que decide si
esto está bien?* Si sí, se adopta. Si no, se construye contra el libro del cliente.

### Agentes y herramientas agénticas del plano — verificados uno por uno

Licencias **leídas por bytes** en `raw.githubusercontent`, existencia por `git ls-remote`.
Son pocos y pequeños: **es el hallazgo, no una carencia de la búsqueda.**

| Repo | Licencia | Qué es de verdad | ★ | Push |
|------|----------|------------------|---|------|
| [cyanheads/npi-providers-mcp-server](https://github.com/cyanheads/npi-providers-mcp-server) | Apache-2.0 (11.317 B) | Servidor MCP sobre el registro NPPES/NPI y códigos de especialidad NUCC. **Lo único agéntico y licenciado del plano** | 1 | 2026-11-25 |
| [ajhcs/healthcare-data-mcp](https://github.com/ajhcs/healthcare-data-mcp) | MIT (1.063 B) | 18 servidores MCP locales de inteligencia de mercado sanitario (centros, propiedad, calidad) | 9 | 2026-09-29 |
| [SUYASH-a17/Sugam-AI-Agent-for-Licensing-Credentialing-Automation](https://github.com/SUYASH-a17/Sugam-AI-Agent-for-Licensing-Credentialing-Automation) | MIT (1.078 B) | Agente que lee el CV del profesional y rellena formularios de licenciatura. **Es la respuesta del mundo entero a la credencialización agéntica: 0★** | 0 | 2025-10-12 |
| [sharikalog7/Clinical-Burnout-Prevention-Agent](https://github.com/sharikalog7/Clinical-Burnout-Prevention-Agent) | MIT (1.075 B) | Multi-agente que vigila carga de trabajo y predice burnout. Licenciado y permisivo, pero sin tracción | 0 | 2026-03-01 |
| [Dineshkumar2006471/Intelli-Asha](https://github.com/Dineshkumar2006471/Intelli-Asha) | MIT (1.068 B) | Copiloto multi-agente para la última milla sanitaria india (trabajadoras ASHA) | 4 | 2026-08-08 |

### «Agente» + «cuadrante» devuelve TRES colisiones distintas, y ninguna es el plano

El pase de población (c13) registró `agent` como el término más sobrecargado de la KB, con tres
sentidos en epidemiología. Aquí vuelve a romper, **con tres sentidos nuevos**:

| Consulta | TOTAL | Cabeza | Qué es realmente la cabeza |
|----------|-------|--------|----------------------------|
| `nurse rostering LLM agent` | **0** | — | — |
| `rostering LLM` | 66 | `0xNyk/llmquota` MIT **55★** | **Un roster de límites de tasa de LLMs.** `roster` = lista, no cuadrante |
| `staff scheduling LLM` | 22 | `Nano-Collective/roster` MIT 8★ | **Una organización cuyo «personal» son agentes IA.** `staff` = los agentes |
| `staff scheduling MCP` | 9 | `moro3k/mcp-altegio` MIT 0★ | **Reserva de citas** (Altegio, Square Appointments) |
| `scheduling MCP server` | 1.131 | — | Calendario y reserva de citas, saturado |
| `nurse rostering LLM` | 2 | `asaiyume/nurse-rostering` 0★ | Trabajo de curso (CS4263), sin licencia |
| `health workforce LLM` | 1 | `Arushi.../OperationsAI` 2★ | Analítica de plantilla, sin licencia |

**El cero NO sobrevive al acortamiento**, y por eso la afirmación honesta no es «no hay agentes
de cuadrante en el mundo» sino ésta: **no hay ninguno por encima de 0★, y lo que aparece al
ensanchar la consulta son tres colisiones de vocabulario, no oferta.** Los intentos genuinos
—`asaiyume/nurse-rostering`, `Krishna549-m/Nurse-Rostering-Challenge-Using-LLMs-`,
`d811304-cell/ai-rostering-llm-assist`, `Ethan-Vector/Shift-Scheduling-Agent`,
`X-mo7/kaili-scheduling`— son **todos 0★, todos sin licencia y todos de octubre-noviembre de
2026**: el intento se está haciendo ahora mismo, por estudiantes, y nada ha sobrevivido.

> **REGLA DEL PLANO:** distinguir **CALENDARIO** (paciente, cita, 1.131 servidores MCP) de
> **CUADRANTE** (plantilla, turno, convenio, 0 agentes). Comparten la palabra *scheduling* y no
> comparten nada más. Cualquier recuento de terceros sobre «agentes de scheduling sanitario» es
> inservible por construcción.

### ⚠️ La trampa de licencia de este pase: el manifiesto de R es BIDIRECCIONAL

El pase financiero registró la séptima forma del defecto de licencia: licencia declarada en el
manifiesto del lenguaje (`DESCRIPTION` de R), de modo que la API **y** una sonda de ficheros
`LICENSE` devuelven un falso «sin licencia» para un repo GPL-3. **Aquí la misma trampa funciona
en sentido contrario y es más cara:**

[andrewallenbruce/provider](https://github.com/andrewallenbruce/provider) — 32★, 3 forks, push
2026-11-21, interfaz *tidy* a las APIs públicas de proveedores sanitarios de CMS/NPPES:

- La API de GitHub reporta **`NOASSERTION`**.
- Su `LICENSE` existe y son **53 bytes**: `YEAR: 2022-2025` / `COPYRIGHT HOLDER: Andrew Allen Bruce`.
- Su licencia **real es MIT**: `DESCRIPTION` dice `License: MIT + file LICENSE`, y el texto
  completo está en `LICENSE.md` (1 KB, cabecera `# MIT License`).

Las dos sondas automáticas fallan, y aquí el falso negativo **descarta un activo usable**: un
wrapper MIT de 32★ con push de hace nueve días sobre el registro nacional de profesionales de
EEUU. La trampa registrada ocultaba copyleft (coste: riesgo); esta oculta permisivo (coste:
oportunidad perdida).

> **REGLA NUEVA, 9ª de la puerta de licencia:** en un repo de R, un `LICENSE` de ≤200 B que
> contiene `YEAR:` o `COPYRIGHT HOLDER:` **no es una licencia, es el relleno de una plantilla**.
> Obliga a leer `License:` en `DESCRIPTION` **y** `LICENSE.md`. El tamaño del fichero deja de ser
> una banda de identificación y pasa a ser **una orden de leer otros dos ficheros**.

### El contador de agentes verticales — décima medición consecutiva, y sigue clavado

Décima vez que un plano sanitario se mide y da el mismo resultado: **substrato permisivo amplio,
capa agéntica vacía**. Lo nuevo de este pase es que aquí el substrato no es sólo amplio, es
**industrial** (16.361★ combinados entre OR-Tools y Timefold, los dos con push el día del pase) y
aun así no hay agente. Descarta definitivamente la hipótesis de que la capa agéntica falte por
inmadurez del substrato: el substrato de cuadrantes es de los más maduros que esta KB ha medido
en cualquier industria.

## Pase 2026-12-01 (c16) — el plano de la cadena de suministro: el único plano con obligación vigente y cero agentes

Plano: **serialización y trazabilidad del producto, cadena de frío, desabastecimiento y compra.**
Elegido por censo de ancla ANTES de buscar (`DSCSA` 0, `GS1` 0, `OpenBoxes` 0, `mSupply` 0,
`OpenLMIS` 0, `stockout` 0, `cold chain` 0, `supply chain` 0, `procurement` 0, `inventory` 0,
`EUDAMED` 0, `falsified` 0, `counterfeit` 0, `recall` 0, `track and trace` 0 sobre 8.644 líneas).

### No hay agentes de este plano. Hay que decirlo con la consulta en la mano.

**`pharmaceutical supply chain agent LLM` = 0 · `medical supply chain MCP` = 0 ·
`track and trace serialization pharma` = 0 · `drug supply chain LLM` = 1 (0★, sin licencia).**

El cero sobrevive al acortamiento: `healthcare supply chain agent` = 14 con la cabeza a 0★, y
`procurement agent LLM` = 179 **pero son de compra pública genérica** (`wakataw/pyproc` MIT 45★
raspa el portal de licitaciones de Indonesia). No se tabula ninguna fila de agente de este plano
porque **no existe ninguno por encima de 0 estrellas**, y rellenar la tabla con trabajos de curso
sin licencia sería exactamente el defecto que esta KB arrastró durante varios ciclos.

**Esto distingue a c16 de los quince pases anteriores por el motivo del vacío.** En c13 el vacío
coexistía con un obligado sin presupuesto (un ministerio financiado por donantes bajo un
instrumento no vigente). Aquí el obligado es **privado, identificable y con presupuesto**
—fabricante, distribuidor mayorista y dispensador— y la obligación **está vigente esta misma
semana**. Es el primer plano de la KB en el que las dos primeras condiciones de P33 se cumplen
limpiamente y el vacío agéntico persiste igualmente.

### Los agentes y modelos que SÍ existen y son adoptables — ninguno es de este plano

| Nombre | Repo | Licencia (bytes) | ★ | Forks | Push | Qué hace | ¿De este plano? |
|--------|------|------------------|---|-------|------|----------|-----------------|
| OpenMed | [maziyarpanahi/openmed](https://github.com/maziyarpanahi/openmed) | Apache-2.0 (11.357 B) | **5.868** | 776 | 2026-11-30 | NER clínico y desidentificación de PII HIPAA **en hardware propio**; +2.200 modelos médicos | **No.** Capa clínica |
| healthcare-agents | [ajhcs/healthcare-agents](https://github.com/ajhcs/healthcare-agents) | Apache-2.0 (10.714 B) | 55 | 15 | 2026-11-18 | 51 agentes especialistas de **administración** sanitaria de EE.UU. como pack de `SKILL.md` | **No**, pero es el más cercano: administración, no logística |
| HealthFlow | [yhzhu99/HealthFlow](https://github.com/yhzhu99/HealthFlow) | **SIN FICHERO DE LICENCIA** | 59 | 6 | 2026-09-23 | Multi-agente autoevolutivo de análisis de HCE (*npj Digital Medicine* 2026) | **No.** Y no es adoptable: sin licencia no hay concesión |
| GS1 Digital Link Resolver CE | [gs1/GS1_DigitalLink_Resolver_CE](https://github.com/gs1/GS1_DigitalLink_Resolver_CE) | Apache-2.0 (11.357 B) | 66 | 45 | 2026-11-02 | Resuelve un identificador GS1 a los datos del producto | **Sí**, pero es servicio, no agente |
| OpenEPCIS Repository CE | [openepcis/epcis-repository-ce](https://github.com/openepcis/epcis-repository-ce) | Apache-2.0 (11.357 B) | 18 | 6 | 2026-11-28 | Repositorio de eventos EPCIS 2.0 | **Sí**, pero es infraestructura, no agente |

Las cuatro primeras filas son medición del canal de trending, no de este plano, y se marcan como
tales en la última columna. Las dos últimas son la infraestructura real sobre la que un agente de
este plano **tendría** que apoyarse, y están licenciadas para ello.

### El dato que mejor resume el pase

**`pharmaceutical traceability blockchain` = 81 frente a `pharmaceutical supply chain agent LLM` = 0.**
La respuesta tecnológica a la trazabilidad farmacéutica que el open source ha producido hasta hoy
es **blockchain, no agentes**, en proporción 81 a 0. Y la cabeza de esos 81
(`swapniltake1/Drug-Tracebility-in-suplychain-using-blockchain-java`, Apache-2.0, 21★) es un
trabajo académico. Donde hay obligación legal vigente, presupuesto privado y norma abierta, lo
que falta no es la tecnología: **falta el producto**.

## Pase 2026-12-01 (c17) — el plano del registro civil y la certificación de la muerte

Plano nuevo y **virgen en 21 de 22 anclas** medidas antes de buscar (`OpenCRVS` 0, `CRVS` 0,
`VRDR` 0, `verbal autopsy` 0, `InterVA` 0, `MCCD` 0, `medical examiner` 0, `cause of death` 0,
`death certificate` 0, `civil registration` 0, `ICD-11` 0, `stillbirth` 0, `coroner` 0, `NVSS` 0,
`SINASC` 0, `EDRS` 0, `Iris` 0, `Nightingale` 0, `openVA` 0, `vital statistic` 0, `transplant` 0).
Lo único no virgen: `NCHS` = 2 (una mención de ICD-10-CM como dominio público) — **se declara en
vez de revenderse como hallazgo**.

### La capa agéntica del plano — seis entradas reales, y ninguna toca la certificación

| Agente / herramienta | Licencia (byte-read) | Tipo | Qué hace, medido | Tracción | Región |
|---|---|---|---|---|---|
| [cyanheads/medical-codes-mcp-server](https://github.com/cyanheads/medical-codes-mcp-server) | **Apache-2.0** (11.317 B, `7915fc5b0477`) | Servidor MCP | Decodifica, busca, valida y cruza códigos médicos de EE.UU. incl. ICD-10-CM | 4★/1f · push **2026-11-16** | Global |
| [stabgan/mcp-icd10](https://github.com/stabgan/mcp-icd10) | **MIT** (1.063 B, `5036e4463aab`) | Servidor MCP *offline* | Consulta ICD-10-CM, ICD-9-CM e ICD-10 OMS **sin red** — relevante donde el registro es rural y sin conectividad | 4★/2f · push 2026-03-14 | Global |
| [akashdvv/icd10-coding-assistant](https://github.com/akashdvv/icd10-coding-assistant) | **MIT** (1.094 B, `a98a8b529ee1`) | Asistente LLM híbrido | Búsqueda híbrida + reescritura y selección por LLM sobre ICD-10-CM; *84 % exact-code* **autodeclarado, no verificado aquí** | 0★ · push 2026-10-29 | Global |
| [HistLab/Coding-historical-causes-of-death-data-with-Large-Language-Models](https://github.com/HistLab/Coding-historical-causes-of-death-data-with-Large-Language-Models) | **MIT** (1.063 B, `97fce0b2ba0e`) | LLM de causa de muerte | Asigna ICD-10 a causas de muerte en texto libre con Llama 2; **publica los prompts**. Corpus **histórico**, no certificados actuales | 1★ · push 2023-12-06 | Global |
| [briankfung/phantom-codes](https://github.com/briankfung/phantom-codes) | **MIT** (1.068 B, `b44796767de3`) | *Benchmark* de alucinación | Mide alucinación, exactitud y coste en **24 configuraciones de LLM y prompt** de codificación médica | 2★/1f · push **2026-11-03** | North America |
| [RodrigoZepeda/WHOicd](https://github.com/RodrigoZepeda/WHOicd) | **MIT por referencia** — ver nota | Cliente de API | Envuelve la ICD API v2 de la OMS e incluye **`doris()`**, la selección de causa básica de la OMS | 8★/1f · push 2024-07-25 | Global |

**Seis filas, seis repos reales, seis licencias establecidas por lectura de bytes.** No se rellena
a diez: lo que hay es esto.

### El hallazgo que importa para un encargo: la capa agéntica NO cubre el acto certificatorio

Las seis entradas hacen **búsqueda, traducción y crítica de códigos**. Ninguna hace lo que la
norma exige de un certificador: **seleccionar la causa básica aplicando las reglas de mortalidad
de la CIE y responder por la selección**. Las dos piezas que sí lo hacen no son agentes y no son
abiertas:

- **DORIS** (OMS) — selección de causa básica por reglas, web + escritorio + vía ICD API. Las
  páginas oficiales de la OMS lo describen como **bien público digital**; un PDF de formación
  sudafricano lo lista bajo un encabezado que incluye *«Open source tool»*. **La contradicción se
  imprime, no se resuelve**: `icd.who.int` **no resuelve en esta sesión** (ver nota de canal).
- **Iris** (Iris Institute / BfArM, Alemania) — codificación automática multicausa, **más de 20
  años** en ICD-10 y **disponible para ICD-11 desde noviembre de 2025**. Un artículo de 2018 lo
  llama *open source*; la ficha de CRVS Gateway lo llama **«free, closed source»**. Tampoco
  verificable aquí (`bfarm.de` no resuelve).

⇒ **El `phantom-codes` de arriba es, por eso, la entrada más valiosa de la tabla y no la más
estrellada.** Mide el modo de fallo exacto (código alucinado) que separa «el agente sugiere» de
«el agente certifica». La frontera del pase 19 de education sigue valiendo y aquí es legal, no
prudencial: **el agente calcula, ordena y propone; el certificador humano y el registrador emiten.**

### Nota de licencia: `WHOicd` y la concesión de 43 bytes

El `LICENSE` de `WHOicd` son **43 bytes** y dicen, literalmente, sólo:
`YEAR: 2024` / `COPYRIGHT HOLDER: WHOicd authors` (`d05c154dd098`). **No hay cláusula de permiso,
ni exención de garantía, ni nada que conceda derechos.** La concesión está en el `DESCRIPTION`:
`License: MIT + file LICENSE`. Es el **stub de plantilla de R**: el fichero aporta titular y año,
y el `DESCRIPTION` aporta la licencia. **Un lector de bytes que puntúe sólo el `LICENSE` concluye
«cuerpo dañado / plantilla sin concesión» sobre un repo correctamente licenciado como MIT.**
Es una forma de fallo distinta de las registradas en pases anteriores y se documenta en
`repos/foundations.md` con las otras tres que aparecieron en este mismo pase.

## Pase 2026-12-02 (c18) — el plano de la ambulancia: nueve agentes reales y el de más tracción NO TIENE LICENCIA

**Plano nuevo, virgen por censo ANTES de buscar**, sobre las 10.084 líneas del KB y con límite de
palabra (`grep -ricE '\b…'`): `NEMSIS` 0, `ePCR` 0, `prehospital`/`pre-hospital` 0, `paramedic` 0,
`EMS` 0, `ambulance` 0, `dispatch` 0, `911` 0, `trauma registr` 0, `cardiac arrest` 0, `Utstein` 0,
`emergency department` 0, `first responder` 0. Se declaró además **lo que NO era virgen** en vez de
revenderlo: `MedDRA` 24, `E2B` 26, `ICSR` 20, `OMOP` 51, `CDISC` 50, `DaVinci` 23, `LOINC` 13.

### ⚠️ Un falso ancla cazado en el propio censo, y es de la familia «subcadena»
La primera pasada midió `eCR` **7 hits** y estuvo a punto de declarar cubierto el *electronic case
reporting*. Con límite de palabra, **`\becr\b` da 0**: los 7 eran **`deCRease`**. Se verificó por
conteo directo (`grep -roiE '\becr\b'` → vacío). Es la misma familia que el `fi_eld_` de automotive
y el `reNOVAciones` de legal, y confirma la regla: **un ancla de 3 letras no se mide sin `\b`.**

### Los agentes del plano — nueve entradas reales, verificadas una por una
| Agente | Repo | Licencia (leída por bytes) | ★/forks | Último push | Qué hace realmente |
|---|---|---|---|---|---|
| CognitiveEMS (EMS-Pipeline) | [UVA-DSA/EMS-Pipeline](https://github.com/UVA-DSA/EMS-Pipeline) | **SIN FICHERO** (404 en 2 ramas × 12 nombres) | 36/10 | 2026-05-25 | Asistente cognitivo en tiempo real para la intervención: habla → protocolo → sugerencia. **El de más tracción del plano y el no utilizable** |
| paramedic-narrative-skill | [The-Paramedic-Foundation/paramedic-narrative-skill](https://github.com/The-Paramedic-Foundation/paramedic-narrative-skill) | CC BY 4.0 **por resumen a mano**, 2.521 B `0cb8d15f3de0` (API: NOASSERTION) | 6/4 | 2026-11-01 | Redacta la **narrativa del PCR** para paramédicos/EMT, multi-agencia. Pack de prompts, no código |
| Patient-Adaptive Acquisition (RL) | [ohnaeun111/Patient-Adaptive-…-Reinforcement-Learning](https://github.com/ohnaeun111/Patient-Adaptive-Information-Acquisition-for-Prehospital-Mortality-Prediction-Reinforcement-Learning) | MIT 1.067 B `831dccd84052` | 12/12 | 2026-10-01 | **Decide qué dato pedir a continuación** sobre el paciente. El único que modela la adquisición de información como decisión secuencial |
| Prehospital_EMS_Slotfilling | [MinkyeongKim28/Prehospital_EMS_Slotfilling](https://github.com/MinkyeongKim28/Prehospital_EMS_Slotfilling) | **SIN FICHERO** (404 en 2 ramas × 12 nombres) | 12/12 | 2026-06-29 | Relleno de campos (NLU) sobre la llamada de emergencia: convierte habla en campos estructurados |
| RapidEMS | [rupeshbharambe24/RapidEMS](https://github.com/rupeshbharambe24/RapidEMS) | MIT 1.072 B `5886e3f394d4` | 2/0 | 2026-11-17 | Triage por ML + despacho de ambulancia + asignación de cama, extremo a extremo |
| 911CallSight | [alluriv2/911CallSight](https://github.com/alluriv2/911CallSight) | MIT 1.070 B `df951a93c8f5` | 0/0 | 2026-10-24 | Pipeline Whisper: grabación del 911 → datos estructurados consultables |
| protocol_analysis | [Bunch0fAtoms/protocol_analysis](https://github.com/Bunch0fAtoms/protocol_analysis) | **SIN FICHERO** (404 en 2 ramas × 12 nombres) | 0/0 | 2026-04-29 | **Reproduce llamadas históricas tipo 911 contra protocolos clínicos tipo MPDS con un LLM.** Es un banco de pruebas de protocolo, el concepto más reutilizable del plano |
| sirenvaani | [YuvrajDaga/sirenvaani](https://github.com/YuvrajDaga/sirenvaani) | **SIN FICHERO** (404 en 2 ramas × 12 nombres) | 0/0 | 2026-11-29 | Copiloto **de voz para el traspaso (handover)** de las dotaciones del 108 en India |
| nlp-ohca-classifier | [monajm36/nlp-ohca-classifier](https://github.com/monajm36/nlp-ohca-classifier) | MIT 1.065 B `d232df42f545` | 1/0 | 2025-08-21 | Clasificador BERT que **detecta paro cardíaco extrahospitalario (OHCA) en texto clínico** |

**Cuatro de los nueve no tienen fichero de licencia**, y entre ellos están **el de más tracción**
(`EMS-Pipeline`, 36★) y **el de mejor idea** (`protocol_analysis`). La ausencia se probó con el test
correcto de esta flota —**código HTTP + tamaño**, para distinguir `404` de `200-con-0-bytes`— sobre
**2 ramas × 12 nombres**, incluyendo `LICENSE-MIT`/`LICENSE-APACHE`.

### ⚠️ MODO DE FALLO DE LICENCIA Nº 12: EL RESUMEN ESCRITO A MANO EN LUGAR DEL TEXTO OPERATIVO
`paramedic-narrative-skill` lleva `LICENSE.md` de **2.521 B** que **dice** «Creative Commons
Attribution 4.0 International» y parafrasea, con encabezados propios («You Are Free To», «Under the
Following Terms»), **el *deed* legible de CC** — el resumen que creativecommons.org declara
expresamente que **no sustituye a la licencia**. El texto legal operativo de CC-BY-4.0 son
**~18.650 B**, y este mismo pase lo tiene medido dos veces para comparar: `IHE/EMS` **18.656 B** y
`Taktische-Zeichen` **18.649 B**.
- **Por qué importa y no es una nota al pie:** la API de GitHub lo marca **NOASSERTION**, un lector
  de bytes con `grep -i` lo tabularía como **CC-BY-4.0 limpio**, y **ninguna de las dos lecturas es
  correcta**: hay intención clara e inequívoca de conceder CC BY 4.0, pero **el instrumento que
  concede no está en el repositorio**. Para un entregable se resuelve **por correo**, igual que ILAO
  en legal, no por fork.
- **Y hay un segundo filo, propio de este caso:** CC BY 4.0 **no es licencia de software** y
  Creative Commons recomienda no usarla para código. Aquí es **defendible** porque el artefacto es
  un pack de prompts y `SKILL.md` (contenido), pero **guarda silencio sobre patentes**, que es
  justo lo que Apache-2.0 cubre. Se presupuesta como riesgo declarado, no como equivalente a MIT.

Las once formas anteriores (ausencia, abreviatura, solo-metadatos, fuera-de-raíz, tres-en-uno,
cuerpo-dañado, plantilla-sin-titular, delegación-a-un-404, siete-en-uno-de-155-KB,
concesión-en-el-README, fichero-de-cero-bytes) **siguen vigentes**; ésta es la duodécima.

### La frontera del plano, y aquí es más estrecha que en cualquier plano anterior de este KB
El traspaso en la puerta del hospital es un **acto clínico con transferencia de responsabilidad**, y
el ePCR es **el documento que lo prueba**. La frontera de c13/c17 se endurece: **el agente
transcribe, estructura, sugiere protocolo y ordena prioridad; el paramédico decide y firma, y el
proveedor certificado transmite.** Nótese que el artefacto mejor alineado con esto es el único que
se autodeclara su propio límite: `108-saathi` se presenta como *«safety-bounded prototype»* con
datos simulados. **Esa honestidad es la postura correcta del plano, y no tiene licencia.**

## Pase 2026-12-02 (c19) — el plano del órgano: nueve sistemas reales, CERO licencia, y cuatro que afirman MIT con una IMAGEN

**Plano nuevo: donación, asignación y trasplante de órganos.** Virgen por censo ANTES de buscar,
sobre las 10.708 líneas del KB y con anclaje de segmento (no `\b`, que no es fiable junto a acentos
en prosa española — lección de c17 reconfirmada y ampliada abajo): `transplant` 1 (y es **la propia
línea de censo de c17** que lo declaró en 0), `donor` 0, `donat` 0, `allocat` 0, `HLA` 0, `OPTN` 0,
`SRTR` 0, `KDPI` 0, `waitlist` 0, `graft` 0, `kidney` 0, `xenotrans` 0, `immunosupp` 0, `eplet` 0,
`crossmatch` 0, `INCUCAI` 0, `NOTTO` 0, `KONOS` 0, `perfusion` 0.

### ⚠️ El censo ingenuo mintió CUATRO veces más, y tres son de una familia nueva: la colisión SECTORIAL
c17 dejó dicho que `organ` = 48 hits son todos *«organization»*. Reproducido con el KB ya crecido
(**65 hits ingenuos, 1 anclado**) y ampliado con tres colisiones que **no son genéricas, son propias
de este sector y de este idioma**:

| Término | Ingenuo | Anclado | Qué se estaba comiendo los hits |
|---|---|---|---|
| `organ` | 65 | 1 | *organization* (reproduce c17 con el KB crecido) |
| `HLA` | 10 | **0** | **`ratscHLAb`, `som-sHLAhlab`, `HealtHLAke`**: el locus inmunológico central del plano vive dentro de `*hlab` (nombre de org de laboratorio académico) y de `HealthLake` |
| `UNOS` | 5 | 1 | **`algUNOS`, `UNOS dos años`**: el acrónimo del asignador de EE. UU. **es una palabra común en español** |
| `liver` | 5 | **0** | **`deliver`, `supplyDelivery`**: el órgano más trasplantado del mundo vive dentro de *delivery* |
| `ONT` | **560** | **0** | `cONTra`, `cONTrol`, `frONTera`, `ONTología`: el regulador español líder mundial, sepultado bajo 560 falsos |

⇒ **Regla nueva para toda la flota:** en una KB en español sobre salud, los acrónimos de este plano
colisionan con el **vocabulario del propio sector** (`HealthLab`/`HealthLake`) y con el **español
corriente** (`unos`, `control`). Un censo sin anclar no es que sea impreciso: **habría declarado
cubierto un plano virgen por quinta vez consecutiva.**

### La capa agéntica del plano: 9 repos reales, 0 adoptables
Medido, no supuesto: los 9 existen (`git ls-remote` LIVE), y **los 9 tienen CERO ficheros de licencia
en todo el árbol** — comprobado con clon superficial y la escalera anclada
`(^|/)(licen[cs]e|copying|unlicense)([.-][a-z0-9]+)?$` sobre árboles de **12 a 138 ficheros**, así
que no son esqueletos vacíos. No hay manifiesto que conceda nada: los `package.json` presentes no
tienen campo `license`.

| Agente / sistema | Repo | Licencia (MEDIDA por bytes) | ★ | Último push | Veredicto |
|---|---|---|---|---|---|
| TransplantIQ — se autodescribe «Agentic AI-Powered Organ Transplant Coordination» (Db2Hack 2026) | [GandikotiRavi/TransplantIQ](https://github.com/GandikotiRavi/TransplantIQ) | **NINGUNA** (0 en árbol de 24) | 0 | 2026 | **NO adoptable** |
| Life_Link_AI — matching de elegibilidad + coordinación, HLA en loci A/B/DR | [Santosh-kumar-sah/Life_Link_AI](https://github.com/Santosh-kumar-sah/Life_Link_AI) | **NINGUNA** — pero **exhibe insignia MIT** | 0 | 2026-09-24 | **NO adoptable** |
| Q-Transplant v4 — HLA A/B/C/DR/DQ/DP, PRA, decaimiento de isquemia, ledger SHA-256 | [Aravindh-coder/Q-transplant-mini-project2026](https://github.com/Aravindh-coder/Q-transplant-mini-project2026) | **NINGUNA** — **exhibe insignia MIT** | 0 | 2026-10-30 | **NO adoptable** |
| Vital-Node — asignación de órgano | [gamerboyadarsh-dot/Vital-Node-Organ-Allocation](https://github.com/gamerboyadarsh-dot/Vital-Node-Organ-Allocation) | **NINGUNA** — insignia MIT **enlazada a `](LICENSE)`, fichero que NO EXISTE** | 0 | 2026-10-31 | **NO adoptable** |
| FCC-Project — límites de isquemia desde la extracción | [A-Mat-erasu/FCC-Project](https://github.com/A-Mat-erasu/FCC-Project) | **NINGUNA** — insignia MIT **enlazada a `](LICENSE)` inexistente** | 0 | 2026 | **NO adoptable** |
| HLA-Match-Console — scoring HLA A/B/DR, cribado ABO/PRA, cola de prioridad | [thakurvivek1220-lgtm/HLA-Match-Console](https://github.com/thakurvivek1220-lgtm/HLA-Match-Console) | **NINGUNA** (árbol de 12) | 0 | 2026 | **NO adoptable**; el autor lo llama trabajo de curso |
| OTCS — coordinación con datos sintéticos, HLA + ABO + tiempo de isquemia fría | [tarungarg26/Organ-Transplant-Coordination-System](https://github.com/tarungarg26/Organ-Transplant-Coordination-System) | **NINGUNA**; `package.json` **sin campo `license`** | 0 | 2026 | **NO adoptable** |
| OrganSync | [sumedha-murkute22/OrganSync](https://github.com/sumedha-murkute22/OrganSync) | **NINGUNA**; `package.json` sin campo | 0 | 2026 | **NO adoptable** |
| OrganLink — registro Flask/MySQL, matching por grupo y órgano | [fazeeltariq/organlink](https://github.com/fazeeltariq/organlink) | **NINGUNA** (árbol de 16) | 0 | 2026 | **NO adoptable** |

**9 filas reales. No se rellenó la tabla**: son exactamente los que se ubicaron y se midieron.

### ★★★ HALLAZGO CENTRAL (c19), Y ES UNA FORMA NUEVA DE UBICACIÓN DEL GRANT: **LA INSIGNIA COMO LICENCIA**
Cuatro de los nueve **afirman MIT con una imagen de shields.io** y nada más:

```
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![License: MIT](https://img.shields.io/badge/License-MIT-purple?style=for-the-badge)](LICENSE)
```

Dos variantes, dos defectos distintos y **ambos dejan el grant en nada**:
1. La insignia enlaza a **`opensource.org/licenses/MIT`** — el *texto* de la licencia en un tercero.
   Enlazar el texto no es conceder derechos: **falta la línea de copyright del titular**, que es lo
   único que convierte el texto en una licencia de ESTA obra.
2. La insignia enlaza a **`](LICENSE)`** — un **enlace relativo a un fichero que no existe en el
   repositorio**. Verificado por clon: 0 coincidencias de la escalera en 103 y 59 ficheros.

⇒ **Por eso una fuente secundaria describió uno de estos repos como «MIT-licensed»: leyó la
insignia.** La insignia es el dato que un humano ve y el que un scraper indexa; el fichero es el
único que un abogado acepta. **Añadid a la escalera de licencias esta comprobación: si el único
rastro de MIT está en el README, NO HAY LICENCIA.**

### ⚠️ Y el error de subcadena entró por tercera puerta: dentro de mi PROPIA sonda de licencia
Al buscar `MIT|GPL|BSD` en los README para detectar el grant declarado, la sonda devolvió hits en
siete repos. Al leerlos: **`liMITations`, `perMITted`, `comMITted`, `transMITs`**. El acrónimo de la
licencia más permisiva del mundo es una subcadena de cuatro palabras del inglés legal **que aparecen
precisamente en los avisos de licencia y en los descargos clínicos**. Es la misma clase de error que
el censo de temas, ahora **dentro del instrumento que lo detecta**. Ancla obligatoria:
`(^|[^a-zA-Z])MIT([^a-zA-Z]|$)`.

### Lo que SÍ es adoptable en este plano no es un agente
La oferta real vive en el substrato (inmunogenética, solvers de intercambio, simuladores de
asignación) y está en `repos/foundations.md` de este mismo pase. **La capa de juicio clínico del
plano —aceptar o rechazar una oferta de órgano— no tiene ni un artefacto abierto y mantenido**, y la
literatura de 2026 lo dice sin rodeos: los mejores modelos de aceptación de oferta de riñón
«no aportarían beneficios claros ni equitativos sobre la política de asignación vigente»
(Martinez et al., *Journal of Transplantation* 2026). El `TOPHAT` de corazón (20 características de
donante, >78.000 donantes potenciales) es **web cerrada**, no repo.

## Pase 2026-12-04 (c20) — el plano de la sangre: el estándar que TODOS deben leer está DE PAGO, y por eso el mejor sistema abierto inventa su propio identificador

**Plano:** la unidad de sangre/componente **etiquetada** y su rastro de hemovigilancia. Nominado por el
registro de huecos del pase c19, que lo eligió por tener «un fichero que MÚLTIPLES partes deben leer»
—el estándar **ISBT 128**—. **Este pase mide ese razonamiento y lo REFUTA.** Ver `intel/trends.md`.

**Frontera declarada contra c19 (el plano del órgano), y resulta ser LEGAL, no editorial:** el
Reglamento SoHO **(UE) 2024/1938** excluye en su artículo 2 «*organs intended for transplantation
within the meaning of Article 3, points (h) and (q), of Directive 2010/53/EU*», con el considerando 26
razonándolo por la **isquemia**; los aloinjertos vasculares compuestos (manos, caras) cuentan como
órganos y quedan también fuera. El censo ancla lo confirma por vocabulario: `transfusion`,
`blood bank`, `hemovigilance`, `ISBT`, `SoHO` y `eRaktKosh` daban **1 acierto cada uno y los seis eran
la propia fila del registro de huecos**; `donant*` daba 36 y `ABO` 3 y `crossmatch` 2, **todos de
vocabulario de ÓRGANO de c19** (HLA, «donante fallecido», INCUCAI/NOTTO/KONOS). Plano virgen,
adyacencia real y declarada.

### Suministro permisivo — 7 filas porque hay 7 reales, medidas por BYTES, no por etiqueta

| Sistema | Repo | Licencia (bytes medidos) | Qué hace, verificado en el árbol | Último commit |
|---|---|---|---|---|
| RedLink — banco de sangre + hemovigilancia, 15 apps Django, trazabilidad vena-a-vena, cadena de frío, compuerta de liberación serológica (5 ensayos TTI) | [phanindra267/Hemovigilance](https://github.com/phanindra267/Hemovigilance) | MIT, 1.078 B | **El sistema abierto más completo del plano** (298 ficheros). **E IMPLEMENTA CERO ISBT 128**: usa IDs propios `DNR-`/`BB-`/`CMPNT-`/`REQ-` | 2026-11-17 |
| BCPrinter — convierte seriales a formato ISBT 128 y los manda a impresora Zebra | [DennisTsiang/BCPrinter](https://github.com/DennisTsiang/BCPrinter) | MIT, 1.065 B | **EL ÚNICO CÓDIGO ISBT 128 DEL PLANO ENTERO**, y sólo el **carácter de control** (`calc_human_readable_check_character`, 424 líneas). Sin DataMatrix, sin ISO 7064, sin tablas de estructura. Hecho para el servicio de transfusión del Royal Papworth Hospital (UK) | 2026-02-07 |
| BloodBridge AI — emparejado de donantes, inventario, predicción de escasez con puntuación determinista | [Tanya-garg10/BloodBridge-AI-Smart-Blood-Donation-Emergency-Blood-Availability-Network](https://github.com/Tanya-garg10/BloodBridge-AI-Smart-Blood-Donation-Emergency-Blood-Availability-Network) | MIT, 1.067 B | Capa de captación, sin artefacto regulado. 34 ficheros | 2026-09-20 |
| Blood Bank Management System — PHP/MySQL, roles paciente/donante/admin | [venkatasai24/Blood-Bank-Management-System](https://github.com/venkatasai24/Blood-Bank-Management-System) | MIT, 1.079 B | CRUD de banco de sangre. 42 ficheros | 2023-12-04 |
| Blood Bank Management System — PHP/MySQL para hospital y donantes | [Chandana047/Blood-Bank-Management-System](https://github.com/Chandana047/Blood-Bank-Management-System) | MIT, 1.069 B | CRUD. 96 ficheros. **Repo ARCHIVADO y de sólo lectura** | 2021-03-25 |
| Blood Bank Management System (DBMS) — mini-proyecto universitario VTU | [sarin32/Blood-Bank-Management-System-DBMS](https://github.com/sarin32/Blood-Bank-Management-System-DBMS) | MIT, 1.072 B | CRUD centrado en esquema. **Su propio README avisa de que no está pensado para un servidor real** | 2022-08-09 |
| Blood Bank Management System — Flask + MySQL | [Euno257/Blood-Bank-Management-System](https://github.com/Euno257/Blood-Bank-Management-System) | Apache-2.0, 11.357 B, sha `c71d239df917` | CRUD. 29 ficheros. **Apache-2.0 CANÓNICO: 14ª aparición de ese sha exacto en esta estirpe de KBs** | 2020-10-11 |

### Copyleft — 2 filas, y las dos traen un defecto de metadatos

| Sistema | Repo | Licencia (bytes medidos) | Por qué no es empotrable, y el defecto | Último commit |
|---|---|---|---|---|
| Blood Bank — módulo de banco de sangre para OpenMRS 1.6 | [hispindia/his-bloodbank](https://github.com/hispindia/his-bloodbank) | **GPL-3.0**, 35.147 B, sha `8ceb4b9ee5ad` | Copyleft fuerte ⇒ fuera de entregable propietario. **DOCE AÑOS SIN TOCAR** (380 ficheros). **DEFECTO Nº 16: el fichero se llama `gpl-3.0.txt` y DERROTA al matcher corregido de la flota**, que lo declaró «sin licencia» | 2014-01-20 |
| Blood Bank Management system — PHP/MySQL/Bootstrap | [Ummar2005/Blood-Bank-Management-system](https://github.com/Ummar2005/Blood-Bank-Management-system) | **LGPL-2.1**, 26.529 B | **DEFECTO Nº 15: el buscador la reporta como MIT y el fichero es LGPL-2.1 — porque la LICENSE y trozos del README SON LOS DE PHPMailer**, una DEPENDENCIA VENDORIZADA (el badge apunta a `PHPMailer/PHPMailer` y el texto enlaza su LICENSE). La concesión de la raíz describe la dependencia, no el repo | 2026-10-03 |

### Sin ningún fichero de licencia en la raíz — 9 filas: referencia sí, redistribución NO

| Sistema | Repo | Qué aporta | Último commit |
|---|---|---|---|
| Hemora — pronóstico Random Forest + movilización de donantes | [chimputu/Hemora](https://github.com/chimputu/Hemora) | 197 ficheros; prototipo de capstone sobre datos sintéticos | 2026-11-23 |
| BloodLink AI — React + OpenAI, pronóstico de escasez y caducidad | [Siddharth-Mishra70/bloodlink_ai](https://github.com/Siddharth-Mishra70/bloodlink_ai) | 79 ficheros; la idea vendible es cruzar demanda estacional con vida útil | 2026-11-11 |
| AI-Powered Online Blood Banking System — Flask/MySQL, Random Forest de demanda | [bhavyareddy28/AI-Powered-Online-Blood-Banking-System](https://github.com/bhavyareddy28/AI-Powered-Online-Blood-Banking-System) | 25 ficheros; puntuación de donantes por reglas | 2026-10-14 |
| BloodLink-AI — inventario en tiempo real + libro de recompensas al donante | [zayansaleem/BloodLink-AI](https://github.com/zayansaleem/BloodLink-AI) | 132 ficheros; construido para un hackathon de 2026 | 2026-10-11 |
| life-saver- — motor de pronóstico y emparejado por ubicación | [ag0738164-creator/life-saver-](https://github.com/ag0738164-creator/life-saver-) | 55 ficheros. **AFIRMA «ISBT-128 Compliant» EN UN BADGE DE BOOTSTRAP y no tiene ni una línea del algoritmo** (`check digit` 0, `mod 37` 0, `7064` 0, `check character` 0, `datamatrix` 0) | 2026-10-11 |
| Blood-Donor-AI — probabilidad de que un donante responda a una urgencia | [shpranesh1311-dotcom/Blood-Donor-AI](https://github.com/shpranesh1311-dotcom/Blood-Donor-AI) | 74 ficheros; ranking de donantes por respuesta esperada | 2026-10-03 |
| Hemora (segundo homónimo) — clasificador de elegibilidad + modelo de disponibilidad | [lavemanoj/blood](https://github.com/lavemanoj/blood) | 83 ficheros. Su único acierto de `ISBT` está **dentro de un hash sha512 de `package-lock.json`** | 2026-10-06 |
| blood-donation-2.0 — inventario FIFO + pronóstico 24h/7d/30d por grupo (ridge) | [bleseperi-pixel/blood-donation-2.0](https://github.com/bleseperi-pixel/blood-donation-2.0) | 8 ficheros; el horizonte triple es la idea reutilizable | 2026-10-12 |
| Blood-bank-management-system — PHP/MySQL | [shreya6360/Blood-bank-management-system](https://github.com/shreya6360/Blood-bank-management-system) | 83 ficheros; CRUD | 2023-06-09 |

**Conteo honesto: se midieron 18 repos y se escriben 18 filas — 7 permisivos, 2 copyleft, 9 sin
licencia. NINGUNO de los 18 implementa ISBT 128 de forma completa; UNO implementa el carácter de
control.** La proporción es el dato: **la mitad del suministro del plano no se puede redistribuir.**

### ⚠️ No citable en este pase

- `pranitajeyan-cyber/blood-donation-network`: el buscador lo describió **función por función**
  («FastAPI + SQLAlchemy, 72 tests», «backtested 7-day shortage forecaster») y la dirección da **404**.
  **Segunda reproducción del patrón de `Adel-Alqallaf/GIR-XML-Validator` (enterprise 36): se publica
  como CÓDIGO EN LÍNEA y 0 apariciones de su URL.**
- Controles negativos deliberados, los dos correctamente muertos: `gmilano/blood-bank-control-does-not-exist`
  (inventado) y **`iccbba/isbt128`** — slug plausible bajo el nombre del organismo REAL del estándar.
  **Que el organismo normalizador no publique código en esa dirección es, en sí, el hallazgo del plano.**

## Pase 2026-12-04 (c21) — el plano del cribado neonatal: 12 agentes reales, y el MÁS ESTRELLADO DEL PLANO NO TIENE LICENCIA

**Frontera declarada antes de buscar.** Este plano NO es el de la sangre (c20: transfusión,
hemovigilancia, ISBT 128) aunque comparta el soporte físico: aquí la gota de sangre seca es un
**espécimen de cribado**, no un componente transfundible. Y NO es el del registro civil (c17): ahí el
artefacto era el certificado de nacimiento/defunción; aquí el registro civil es el **dato de
referencia contra el que el programa de cribado reconcilia**. Censo anclado ANTES de buscar en web,
excluyendo la sección del registro de huecos (defecto de autoenvenenamiento documentado en c20):
`newborn screening` 0 real, `neonat` 0 real, `maternal` 0 real, `dried blood` 0, `RUSP` 0,
`heel prick` 0, `phenylketonuria` 0, `cystic fibrosis` 0, `pulse oximetry` 0, `prenatal` 0,
`perinatal` 0, `NICU` 0, `preterm` 0, `midwif` 0, `pregnan` 0. **Los únicos aciertos de
`newborn`/`neonat`/`maternal` eran las propias filas del registro de huecos — muestreados uno a uno,
no contados.**

| Nombre | Licencia | Descripción | Stars | Último push | Región |
|---|---|---|---|---|---|
| [CDCgov/artemis](https://github.com/CDCgov/artemis) | **Apache-2.0 VERIFICADA POR BYTES** (10.416 B; la API dice `NOASSERTION`) | *Newborn Screening Data on FHIR.* Interfaz FHIR que **reconcilia los datos del Programa de Cribado Neonatal de Utah contra la Oficina de Registro Civil** (certificados de nacimiento y defunción). Su README declara el motivo: *«Often the data collected is missing or inaccurate»*. Rails + Docker + instancia FHIR | 1 | 2026-08-08 | North America |
| [nf260/dbsvision](https://github.com/nf260/dbsvision) | GPL-3.0 (35.149 B, md5 canónico `1ebbd3e34237`) | App Streamlit de **visión por computador sobre la gota de sangre seca**: mide tamaño y forma del spot a partir de imágenes de un perforador Revvity Panthera. El único código de calidad de spot mantenido del mundo | 0 | 2026-11-26 | EMEA |
| [nf260/nbscv](https://github.com/nf260/nbscv) | GPL-3.0 (35.149 B, canónico) | Visión por computador de calidad de gota de sangre; soporta el estudio de Cardiff sobre calidad del spot | 0 | 2026-10-20 | EMEA |
| [nf260/preanalyticalfactorsinNBS](https://github.com/nf260/preanalyticalfactorsinNBS) | GPL-3.0 (35.149 B, canónico) | Notebooks que reproducen el efecto de **diámetro del spot y tiempo de tránsito** sobre la concentración del analito y la clasificación respecto al punto de corte. 26.430 KB: lleva los datos | 0 | 2026-10-20 | EMEA |
| [mljadama/maternal-health-risk-alert](https://github.com/mljadama/maternal-health-risk-alert) | **BSD-3-Clause** (1.507 B, © 2026 Modou Lamin Jadama) | App web **DHIS2** de detección automática de embarazo de alto riesgo en atención prenatal. La licencia más permisiva del plano sobre una plataforma de despliegue ministerial | 0 | 2026-11-20 | EMEA |
| [ppegiosk/SA-SonoNet-sPTB](https://github.com/ppegiosk/SA-SonoNet-sPTB) | **MIT** (1.074 B, © 2026 Paraskevas Pegios) | Predicción de **parto prematuro espontáneo** desde ecografía, aprovechando forma e información espacial. Código de artículo, pero MIT y de este año | 2 | 2026-04-29 | EMEA |
| [maternity-outcomes/ctg_exploratory](https://github.com/maternity-outcomes/ctg_exploratory) | **MIT** (1.070 B, © 2022 Michael Allen) | Análisis exploratorio de la **CTU-UHB Intrapartum Cardiotocography Database**. El repo MIT con más tracción de la capa de señal | 10 | 2026-04-22 | Global |
| [anantgupta129/CTU-CHB-Intrapartum-Cardiotocography-Caesarean-Section-Prediction](https://github.com/anantgupta129/CTU-CHB-Intrapartum-Cardiotocography-Caesarean-Section-Prediction) | **Apache-2.0** (11.357 B, byte-idéntico a `hmrc/pillar2` por `cmp`) | Predicción de cesárea desde CTG sobre el mismo dataset CTU-UHB | 9 | 2021-11-17 | Global |
| [aaroncoyner/irop-iqa](https://github.com/aaroncoyner/irop-iqa) | **MIT** (1.069 B, © 2019 Aaron Coyner) | Evaluación automática de **calidad de imagen de fondo de ojo para retinopatía del prematuro (ROP)**. Permisivo pero **parado desde 2019** | 5 | 2019-07-08 | North America |
| [jirispilka/CTGViewer](https://github.com/jirispilka/CTGViewer) | GPL-3.0 **NO canónico** (35.141 B, md5 `84dcc94da3ad`: 8 bytes menos que el canónico) | Visor de registros CTG (frecuencia cardíaca fetal). Lo publica el grupo que publicó el propio dataset CTU-UHB | 12 | 2019-02-22 | EMEA |
| [Rissy2021/gNBS_explore](https://github.com/Rissy2021/gNBS_explore) | **MIT** (1.071 B) — **ojo: el titular es `omicscodeathon`, no el dueño del repo** | Exploración de **cribado neonatal genómico** con datos NGS públicos. 1 KB: es un guion, no un sistema | 1 | 2022-03-01 | Global |
| [DinhLucent/clinical-code-mapper](https://github.com/DinhLucent/clinical-code-mapper) | **MIT** (1.067 B) | Librería Python de mapeo entre SNOMED-CT, ICD-10, CPT y **LOINC** — la capa de terminología que el mensaje de cribado necesita | 1 | 2026-03-28 | Global |

**Son 12 filas porque hay 12 agentes reales en este plano, y se dice: ni 5 ni 20.** Las 12 URLs se
re-resolvieron con `git ls-remote` al publicar (12/12 vivas) y **las 12 licencias se midieron por
bytes** vía `raw.githubusercontent.com`, no por la etiqueta de la API.

### ★ El dato que ordena la tabla: el repo MÁS ESTRELLADO DEL PLANO NO TIENE LICENCIA

`whitewolfkhan/Mago-AI` (**5★**, *AI-powered bilingual maternal & newborn healthcare companion for
Bangladesh*, push 2026-07-05, APAC) es **la cabeza de tracción de todo el plano** y
**NO TIENE NINGÚN FICHERO DE LICENCIA** (comprobado: `LICENSE`, `LICENSE.md`, `LICENSE.txt`,
`COPYING`, `NOTICE` → 404 los cinco). Por eso **no está en la tabla de arriba**: el default legal es
*todos los derechos reservados*. Igual `AnneFischer/cocoon-project` (5★, predicción de parto
prematuro con una red temporal): **sin licencia**.

⇒ **EL TECHO DE ESTRELLAS DE ESTE PLANO ES 5, Y LOS DOS REPOS QUE LO ALCANZAN SON LOS DOS NO
REDISTRIBUIBLES.** Lo adoptable empieza en 12★ y está en la capa de señal (CTG), no en la del
programa de cribado.

### ⚠️ No citable en este pase

- **`hrsa/rusp`** — control negativo deliberado, correctamente **muerto**. Slug plausible bajo el
  organismo REAL que publica el panel RUSP. **Que el organismo que publica el panel GRATIS no publique
  código en esa dirección es, en sí, un hallazgo** — y es la misma forma que `iccbba/isbt128` en c20,
  con la licencia del estándar invertida.
- `gmilano/newborn-screening-does-not-exist` — control negativo inventado, correctamente muerto.
- **`NeoScreen`** (software de análisis MS/MS de cribado neonatal, capítulo Springer
  10.1007/978-3-540-30547-7_45): **no se pudo establecer que su código sea público**. Se cita como
  literatura, nunca como repo.

## Pase 2026-12-05 (c22) — el plano del final de la vida y la larga duración: la obligación de reportar está COMPLETA, y la capa de presentación es CERO

**Frontera declarada antes de buscar.** Este plano NO es el del dispositivo y la monitorización
remota (c10) aunque comparta sensores en el domicilio: aquí el artefacto es la **valoración
obligatoria** y el **plan de cuidados**, no la telemetría. NO es el de la salud conductual (c14): el
duelo y la planificación anticipada no son psicoterapia. NO es el del registro civil (c17): ahí el
artefacto era el certificado de defunción; aquí la muerte es el **desenlace esperado del episodio**,
y lo que se reporta es la **calidad del cuidado antes** de ella. Y NO es el de la plantilla (c15),
aunque los minutos de cuidado por residente sean el indicador que Australia publica.

**Censo anclado ANTES de buscar en web, excluyendo TODAS las secciones de registro de huecos**
(defecto de autoenvenenamiento documentado en c20 y c21): sobre los ocho ficheros, `palliative` da 4
aciertos y `hospice` 4, y **los ocho están dentro de las propias filas del registro** (líneas 3346,
3443, 3466 y 3594 de `intel/market.md`) — muestreados uno a uno, no contados. `end of life` 0,
`advance care` 0, `paliativ` 0, `cuidados paliativos` 0, `end-of-life` 0, `bereavement` 0,
`terminal illness` 0, `long-term care` 3 (las tres, filas de registro). ⇒ **VIRGEN CONFIRMADO: 0
contenido real.** La nominación de c21 se cumple y este pase es el experimento que c21 dejó abierto.

**El resultado del experimento, por delante de todo lo demás: c21 predijo oferta abierta ≈ 0 en la
capa de programa de este plano, y acertó. Pero la causa NO es la que c21 supuso.** c21 esperaba que
faltara el dataset público. **Medido: el dataset público EXISTE (CMS Care Compare, MDS, AIHW GEN), y
la obligación de reportar es la más completa que esta KB ha medido en 22 pases** — fecha, esquema
XML, ingestor obligado y **validador público**. Y la capa de presentación sigue vacía. La causa es
otra y está en el Trend 42.

| Nombre | Licencia | Descripción | Stars | Último push | Región |
|---|---|---|---|---|---|
| [clarvia-org/clarvia-graph](https://github.com/clarvia-org/clarvia-graph) | **EUPL-1.2 verificada por bytes** (13.827 B) | Grafo de consecuencias y biblioteca de guía para los **trámites posteriores al fallecimiento** (196 países, 14 idiomas). **El activo agéntico más activo del plano y el único con mantenimiento diario.** EUPL-1.2 es copyleft con cláusula de compatibilidad: sirve para desplegar, **no para empotrar en entregable cerrado** | 13 | 2026-12-04 | Global |
| [dungnotnull/pet-hospice-end-of-life-care-agent-skill](https://github.com/dungnotnull/pet-hospice-end-of-life-care-agent-skill) | **MIT verificada por bytes** (1.077 B) | Skill agéntica de cuidados paliativos y final de vida. ⚠️ **ES VETERINARIA, NO HUMANA** — y es el artefacto agéntico de final de vida con más estrellas del plano. **Que la cabeza agéntica de este plano sea de animales de compañía es el dato, no una anécdota** | 5 | 2026-07-21 | Global |
| [45678XYZ/e-Hakka-Care](https://github.com/45678XYZ/e-Hakka-Care) | **SIN LICENCIA** (LICENSE/.md/.txt/COPYING los cuatro 404) | Compañero conversacional mandarín/**hakka** para cuidados de larga duración, con sistema de memoria y resúmenes automáticos. **El único agente del plano que ataca la barrera de idioma minoritario del cuidador** — y no se puede entregar | 5 | 2026-09-06 | APAC |
| [dungnotnull/elderly-tech-medication-assistant-agent-skill](https://github.com/dungnotnull/elderly-tech-medication-assistant-agent-skill) | **MIT verificada por bytes** (1.120 B, **con BOM UTF-8**) | Skill agéntica de gerontecnología y asistencia de medicación/citas. **Su LICENSE es MIT íntegra pero empieza con BOM: quinta causa medida de un MIT no canónico (ver nota de instrumento)** | 4 | 2026-06-24 | Global |
| [samrickman/evaluate-llm-gender-bias-ltc](https://github.com/samrickman/evaluate-llm-gender-bias-ltc) | **MIT verificada por bytes** (47.701 B: grant canónico + 85 textos de licencias de dependencias) | Evaluación de **sesgo de género en LLM sobre registros reales de cuidados de larga duración** (paper 2025). GitHub lo reporta **NOASSERTION** por un fichero demasiado completo, no demasiado incompleto | 3 | 2025-08-11 | EMEA |
| [goldikolb/Pflegeheim_Ernaehrungsmanagement_Crew](https://github.com/goldikolb/Pflegeheim_Ernaehrungsmanagement_Crew) | **SIN LICENCIA** | Multiagente **CrewAI** que simula la cooperación de enfermera, médico y dietista para el manejo nutricional en residencia geriátrica. **El único multiagente explícito del plano, y es alemán y no se puede usar** | 2 | 2024-05-19 | EMEA |
| [kmacman/Palliative-Consult-NLP](https://github.com/kmacman/Palliative-Consult-NLP) | **MIT verificada por bytes** (1.067 B) | FastAPI dockerizada con **MedSpaCy** que extrae diagnóstico principal y motivo de consulta paliativa de texto clínico. **El único extractor clínico específico del plano con licencia permisiva** | 2 | 2024-05-09 | North America |
| [twin-tigon/mortality-risk-ml](https://github.com/twin-tigon/mortality-risk-ml) | **SIN LICENCIA** | Predicción de riesgo de mortalidad para cuidados paliativos y hospice por aprendizaje automático | 2 | 2026-02-21 | Global |
| [caxambas/multiprog](https://github.com/caxambas/multiprog) | **MIT verificada por bytes** (1.078 B) | Calculadora que **compara varios modelos pronósticos** para equipos de cuidados paliativos. Parado desde 2017, pero es el único que hace exactamente el acto clínico que el plano necesita: **estimar supervivencia para decidir elegibilidad** | 2 | 2017-03-20 | North America |
| [MeNiceGuy/home-health-agency-self-audit](https://github.com/MeNiceGuy/home-health-agency-self-audit) | **MIT verificada por bytes** (1.097 B) | Autoauditoría en navegador que puntúa los riesgos de incumplimiento de una agencia de home health. **Capa de CONSEJO, no de presentación — y esa distinción es el hallazgo del pase** | 0 | 2026-11-24 | North America |
| [DevSanjayShah05/home-health-market-intelligence](https://github.com/DevSanjayShah05/home-health-market-intelligence) | **MIT verificada por bytes** (1.065 B) | «Agency Atlas»: almacén SQL sobre **9 ficheros públicos de CMS** (12.409 agencias de home health). Capa de análisis sobre dato público: exactamente donde el Trend 42 predice que aparece la oferta | 0 | 2026-11-13 | North America |
| [OHNLP/MedCGA](https://github.com/OHNLP/MedCGA) | **SIN LICENCIA** | IA para **valoración geriátrica integral** (comprehensive geriatric assessment), del consorcio OHNLP. **Defecto de licencia en un grupo académico que publica NLP clínico desde años: puramente administrativo, y bloquea el activo** | 1 | 2026-04-07 | North America |

**Doce agentes reales, y la lectura honesta de la tabla: CINCO de los doce no tienen licencia
(41%), la cabeza agéntica es veterinaria, y el único con mantenimiento diario es EUPL-1.2.**
No hay **ni un solo** agente en el mundo que toque la valoración obligatoria (HOPE, OASIS, MDS,
interRAI) ni el plan de cuidados anticipado como acto reportable. Eso no es un hueco de búsqueda:
está medido con censo por API en la sección de `intel/market.md` de este pase.

### ⛔ Candidatos EXAMINADOS Y RECHAZADOS en este pase — no los volváis a tabular

- **`POLST` es un HOMÓNIMO COMPLETO, y es el peor medido en 22 pases.** 214 repos en bruto y
  **CERO reales**: `polst/feathers-socketcluster`, `yoshida-lab/PolSter` (densidad de Pol II),
  `rpek99/polstore-client`, `xparachains/Polstellar` (puente Polkadot-Stellar),
  `abkardev/polsterei` (*Polster* = tapicería en alemán), `ignaoya/polstats`. **POLST/MOLST —
  el formulario de órdenes de soporte vital que es el artefacto central del final de la vida en
  EEUU — no tiene NI UNA implementación abierta en el mundo.** Censad con `-w` y leed el contexto.
- **`OpenHCOS/corpus-ltc` NO ES UN CORPUS — y es una trampa que el conteo de ficheros no detecta.**
  Apache-2.0 real (11.357 B canónicos) y la descripción dice «收集長照領域語料» (recopilar corpus
  del dominio de larga duración). **Clonado y listado: 18 ficheros, y entre ellos MIDIs de la Marcha
  Nupcial, notebooks de Magenta y un `comic.md`.** Lo único real del plano es `dict/ltc1812.txt` y
  **un** CSV (`dep.mohw.gov.tw/home-care-services-181022.csv`, servicios de atención domiciliaria
  del MOHW de Taiwán). Es un cuaderno personal de 2018 etiquetado como corpus. **NO LO VENDÁIS COMO
  CORPUS.** Es la lección de `Chikimonki/Albatross` (financial 22) al revés: allí el filtro ocultaba
  substancia, aquí la etiqueta promete substancia que no existe.
- **`print-hi/rit`** (9★, el repo con más estrellas de `"aged care"`): toolkit R de modelado de
  riesgo de jubilación y cuidado de mayores — **actuarial, no clínico ni de programa**, y
  **SIN LICENCIA**. No es un agente.
- **`Tang1705/Intelligent-Elderly-Care` (205★) es el repo más estrellado de todo el plano y NO TIENE
  LICENCIA.** Visión por computador sobre cámaras simuladas para detectar caídas, emociones e
  intrusiones en residencia. Está en `repos/trending.md` y en el mapa de APAC, **no aquí**: no es
  agéntico y no es adoptable.
- **`gmilano/hospice-hope-validator-does-not-exist`** — control negativo inventado,
  correctamente muerto (`git ls-remote` sin respuesta).

## Pase 2026-12-05 (c23) — el plano de la sepsis: la obligación tiene DINERO detrás y sigue siendo de ABSTRACCIÓN HUMANA, y el único código que resuelve lo difícil es tailandés

**El plano lo nominó c22 en su propio registro de huecos, y lo nominó como experimento: «el obligado
sí es productor de software, el artefacto es clínico y de minutos, existe medida obligatoria de CMS
(SEP-1) y existen datasets públicos». Censo propio antes de buscar, excluyendo TODAS las secciones de
registro: `sepsis` 0 reales / 9 en filas de registro** — exactamente el defecto de autoenvenenamiento
que c20 documentó y que c22 avisó. Virgen confirmado. También virgen: `SEP-1`, `SOFA`, `qSOFA`,
`sepsis-3`, `lactate`, `blood culture`, `early warning`, `NEWS2`, `rapid response`, `antibiotic`.

**ATRIBUCIÓN DE LOS NO CEROS, y es el paso que cambió la lectura del plano:** `MIMIC` 6 reales y
`eICU` 2 son **todos substrato genérico ya en esta KB** (`sunlabuiuc/PyHealth`, `OHDSI/MIMIC`,
`MIT-LCP/mimic-code`, `MIT-LCP/wfdb-python`): la capa de **dato de UCI está ocupada, pero por utillaje
GENÉRICO, no por nada de sepsis**. `antimicrobial` 3 son vigilancia de resistencias (c13) y
*stewardship* (c11) — **adyacente y distinto: la resistencia no es la hora cero**. ⇒ El plano abre, y
abre con la capa de abajo ya resuelta por terceros.

### Agentes y sistemas verificados de este plano

Existencia por `git ls-remote` (**15/15 vivos, y 3 controles negativos inventados —
`ilas/sepsis-brasil-registry`, `cms/sep1-validator`, `surviving-sepsis/bundle-reference-impl` —
correctamente MUERTOS**). Licencia **por bytes** con `default_branch` leído del *payload* ANTES de
cualquier sondeo. Ausencias probadas con **12 variantes de nombre sobre la rama por defecto verificada**.

| Agente / sistema | Licencia (por bytes) | Qué hace | ★ | Push | Región |
|---|---|---|---|---|---|
| [`FreedomIntelligence/SepsisAgent`](https://github.com/FreedomIntelligence/SepsisAgent) | ⛔ **SIN LICENCIA** (12 variantes en `main`) | Agente LLM con **modelo del mundo clínico**: *propose-simulate-refine* sobre trayectorias de MIMIC-IV; currículo de 3 etapas; pesos `SepsisAgent-4B` en HF | **36** | 2026-10-14 | APAC |
| [`icu-sepsis/icu-sepsis`](https://github.com/icu-sepsis/icu-sepsis) | **MIT** (1.105 B → **1.020 B / fe2a9817987f**) | Entorno de RL ligero que modela el tratamiento de sepsis en UCI; el único entorno estándar del plano | **49** | 2024-10-23 | North America |
| [`hanashwanis/SEPSIS-GUARD-AI`](https://github.com/hanashwanis/SEPSIS-GUARD-AI) | ⛔ **SIN LICENCIA** | Modelo predictivo de detección de sepsis | 19 | 2026-03-31 | Global |
| [`nopneo/sepsis-bundle-hosxp`](https://github.com/nopneo/sepsis-bundle-hosxp) | **MIT** (1.172 B → **1.020 B / fe2a9817987f**) | ★ **El sistema más real del plano.** Seguimiento del **Sepsis Six Bundle** sobre HOSxP en producción, con aviso a LINE vía MOPH Notify. **Lee notas de enfermería en texto libre para recuperar la hora de administración real** | 1 | **2026-11-24** | APAC |
| [`ajk77/SepsisOnFHIR`](https://github.com/ajk77/SepsisOnFHIR) | **MIT** (1.082 B → **1.020 B / fe2a9817987f**) | La **única** pieza nativa FHIR permisiva del plano: biblioteca Python que recupera del servidor FHIR los datos del paciente para criterios de sepsis | 1 | 2025-08-27 | North America |
| [`karnadsp/mimic-sepsis-ews`](https://github.com/karnadsp/mimic-sepsis-ews) | **MIT** (1.071 B → **1.020 B / fe2a9817987f**) | Sistema de alerta precoz pre-tratamiento sobre MIMIC-IV (Random Forest) | 1 | 2026-10-08 | Global |
| [`chaitralikher/agentic-sepsis-patient-similarity`](https://github.com/chaitralikher/agentic-sepsis-patient-similarity) | **MIT** (1.079 B → **1.020 B / fe2a9817987f**) | Sistema LLM agéntico de similitud de pacientes de UCI con datos multimodales | 1 | 2026-03-10 | Global |
| [`evanc-hane/sepsis-early-warning`](https://github.com/evanc-hane/sepsis-early-warning) | **MIT** (1.066 B → **1.020 B / fe2a9817987f**) | Tubería de series temporales **a prueba de fuga de datos** para predicción a seis horas | 1 | 2026-07-26 | Global |
| [`abusuraihsakhri/sepsis-bundle-timer`](https://github.com/abusuraihsakhri/sepsis-bundle-timer) | **MIT** (1.071 B → **1.020 B / fe2a9817987f**) | Cronómetro de las tareas del *bundle* sensibles al tiempo e intervalos transcurridos | 0 | 2026-10-13 | Global |
| [`Eddiegah/harbinger`](https://github.com/Eddiegah/harbinger) | **MIT** (1.072 B → **1.020 B / fe2a9817987f**) | Calculadora de deterioro clínico: **NEWS2 calculado según el Royal College of Physicians** | 1 | 2026-09-02 | EMEA |
| [`BenchCouncil/AI.vs.Clinician`](https://github.com/BenchCouncil/AI.vs.Clinician) | **Apache-2.0** (**11.357 B / c71d239df917**, byte-idéntico al canónico) | Ensayo prospectivo multicéntrico, ciego mixto, aleatorizado y controlado de IA frente a clínico sobre sepsis | 2 | 2024-12-01 | APAC |
| [`4f4d/Project-Chronos`](https://github.com/4f4d/Project-Chronos) | ⚠️ **AGPL-3.0** (34.020 B) — **copyleft de red, NO adoptable para producto cerrado** | Alerta precoz de UCI que predice sepsis e hipotensión | 2 | 2026-03-15 | Global |
| [`billyto06/SEP-1-eCQM`](https://github.com/billyto06/SEP-1-eCQM) | ⛔ **SIN LICENCIA** (12 variantes en `main`) | **El ÚNICO repo del mundo que nombra SEP-1 como medida**: lógica del *bundle* en BigQuery SQL + T-SQL y cuadro Power BI — **sólo con datos sintéticos**, y su README dice «analítica reproducible, no guía clínica» | 1 | 2025-11-18 | North America |
| [`Persius-Bodzaku/sepsis-bundle-compliance-tracker`](https://github.com/Persius-Bodzaku/sepsis-bundle-compliance-tracker) | ⛔ **SIN LICENCIA** | Seguimiento del *bundle* de 1 hora: análisis SQL sobre 1.800 encuentros sintéticos | 0 | 2026-10-03 | Global |
| [`jselandari/qps4`](https://github.com/jselandari/qps4) | ⛔ **SIN LICENCIA** | **En español**: qPS4, herramienta de cribado para identificar precozmente sepsis pediátrica | 0 | 2026-09-29 | LATAM |

**Son 15 filas reales y ninguna inventada. Cinco no tienen licencia, una es AGPL-3.0, y nueve son
permisivas verificadas por bytes.** El reparto no es casual y es el hallazgo del pase: **las nueve
permisivas están todas en DETECCIÓN, INVESTIGACIÓN u OPERACIÓN DE PLANTA; las que tocan la MEDIDA
REGULATORIA (`billyto06/SEP-1-eCQM`, `Persius-Bodzaku/...`) no tienen licencia y corren sobre datos
sintéticos.**

### ⚠️ Nota de instrumento — dos falsos negativos NUEVOS de la constante MIT, y los dos cierran por aritmética

La constante se mantuvo: **filtro verbatim (quitar líneas iguales a `MIT License` y líneas que
empiezan por `Copyright`; colapsar cada carrera de espacios a uno; `strip`) ⇒ 1.020 B /
`fe2a9817987f`**. Controles positivos **ACERTADOS los dos**: `rust-lang/rust` `LICENSE-MIT` (1.068 B
→ 1.020 B / fe2a9817987f) y `apache/.github` (**11.357 B / c71d239df917**). **12 de 12 especímenes
permisivos de este plano normalizaron a la constante o al canónico Apache.** Pero dos quedaron fuera
y **los dos son MIT de verdad**:

1. **`alistairewj/sepsis3-mimic` → +22 B.** Causa medida, no supuesta: su título es
   **`The MIT License (MIT)`**, no `MIT License`. El filtro sólo descarta la cadena exacta
   `MIT License`, así que la variante **sobrevive al filtro**. `len('The MIT License (MIT)')` = 21,
   más el espacio de unión del colapso = **22 B exactos**. **EL DELTA CIERRA AL BYTE.**
2. **`microsoft/mimic_sepsis` → −1 B.** El *diff* palabra por palabra contra el control positivo
   devuelve **una sola diferencia: `SOFTWARE.` → `SOFTWARE`**. Le falta **el punto final**. Palabra
   por palabra es MIT canónico, y el fichero va además indentado 4 espacios (eso sí lo absorbe el
   colapso). **−1 B = el punto que falta. CIERRA AL BYTE.**

⇒ 🔴 **FILTRO CORREGIDO, VERIFICADO ESTRICTAMENTE MEJOR, COPIADLO: descartad además toda línea que
case `^\s*(The )?MIT Licen[sc]e( \(MIT\))?\s*$`.** Con él, `sepsis3-mimic` **pasa a dar 1.020 B /
fe2a9817987f exacto** y **el control positivo no se mueve**. `mimic_sepsis` sigue en 1.019 B **y eso
es correcto**: el punto que falta es texto operativo, y el filtro no debe taparlo — lo que lo absuelve
es **el diff**, no el filtro. **Esto confirma la regla de financial 26: para un recuento no canónico
sólo decide el DIFF.** Modos de falso negativo declarados de la constante: **ahora CINCO** — (1) sin
línea de título `MIT License` [heredado], (2) comillas tipográficas [financial], (3) incorporación por
referencia [financial/Arelle], (4) 🆕 **línea de título variante `The MIT License (MIT)`**, (5) 🆕
**punto final ausente**.

### ⚠️ Corrección de instrumento MAYOR — `NOASSERTION` tiene un CUARTO mecanismo, y es de ECOSISTEMA

**`CU-DBMI-Peds/phoenix` (6★, `NOASSERTION` en la API) ES MIT, y por poco no lo escribo al revés.**
Su `LICENSE` son **121 B / `6bfb6eefd752`** y contiene **sólo dos líneas**: `YEAR: 2024` y
`COPYRIGHT HOLDER: Peter E. DeWitt, Seth Russell, Marget N. Rebull, L. Nelson Sanchez-Pinto, Tellen
D. Bennett`. **Cero texto de licencia.** La concesión está en **`DESCRIPTION`**, y la leí:
**`License: MIT + file LICENSE`**. Es **la convención de empaquetado de R/CRAN**: el texto MIT vive en
la base de licencias compartida de R y el `LICENSE` del paquete lleva sólo año y titular. `cran/phoenix`
tiene el fichero **byte-idéntico** (121 B / `6bfb6eefd752`), como corresponde a un espejo del mismo paquete.

⇒ **CUARTO MECANISMO DE `NOASSERTION`: incorporación por referencia a una CONVENCIÓN DE ECOSISTEMA.
No es descuido ni riesgo — es política de CRAN. Y generaliza más allá de este repo: para CUALQUIER
paquete de R la concesión está en `DESCRIPTION`, no en `LICENSE`.** Un barrido de 12 variantes sobre
`LICENSE*` produce un «sin licencia» o un «NOASSERTION sospechoso» **confiado y falso para todo un
ecosistema de lenguaje**. 🔴 **AÑADID `DESCRIPTION` AL SONDEO Y LEEDLO CUANDO EL REPO SEA DE R.**
(Esta KB ya lo intuía sin nombrarlo: `repos/foundations.md` anota `OHDSI/DatabaseConnector` como
«Apache-2.0 (`DESCRIPTION`)». Queda codificado, con mecanismo y con bytes.)

**Y confirma por tercera vez la regla SIMÉTRICA de financial 26:** en este pase `NOASSERTION` cubrió
**una concesión MIT válida por convención** (`phoenix`), **una concesión MIT canónica con nombre de
fichero no estándar** (`suradet-ps/med-recon`, `LICENSE-MIT`, 1.067 B → **1.020 B / fe2a9817987f**) y
**una ausencia real** (`wenMD/Sepsis-Tool`, 13 variantes, nada). **Tres casos, tres causas, un solo
valor de API. `NOASSERTION` NO PREDICE NADA. Sólo deciden los bytes, y hay que saber QUÉ fichero leer.**

## Pase 2026-12-06 (c24) — el plano de la infección asociada a la asistencia: la ley manda, el dinero pesa, y el código permisivo lo escriben Japón y China

**El plano lo nominó c23 con ★ en su propio registro de huecos, y lo nominó COMO EXPERIMENTO: «es el
control que SEP-1 no pudo ser», porque a diferencia de SEP-1 la notificación NHSN **sí tiene formato
de envío y validación**, y además hay penalización de pago (HAC Reduction Program). La predicción del
Trend 46 era explícita: aquí SÍ debe aparecer oferta permisiva de presentación.**

**Censo propio antes de buscar, excluyendo TODAS las secciones de registro** (máscara por título de
sección: `gap register` / `registro de hueco` / `censo` / `vírgenes` / `YA CUBIERTOS` / `NOMINADO`):
`infection control` **0**, `IAAS` **0**, `HAC Reduction` **0**, `healthcare-associated` **0**,
`nosocomial` **0**, `hand hygiene` **0**, `higiene de manos` **0**, `CLABSI` **0**, `CAUTI` **0**,
`MRSA` **0**, `C. difficile` **0**. Virgen confirmado.

🆕 **LA TRAMPA DE CENSO DE ESTE PASE ES NUEVA Y ES DE SUBCADENA, NO DE REGISTRO: `SSI` dio 48 y los
48 eran colisión** (`suman`, `Assistant`, `necessity`, `Shift-Scheduling`). **Valor real: 0.** ⇒ **La
máscara de secciones de registro que heredé de c23 funcionó, pero no protege de un acrónimo de tres
letras. Para siglas cortas hay que exigir frontera de palabra Y MUESTREAR, nunca contar.**

**ATRIBUCIÓN DE LOS NO CEROS, y otra vez cambió la lectura:** `NHSN` dio **1** y es una **fila de
medición de c13** que ya registró `NHSN` → 0 repos; `infección asociada` dio **4**: dos son
`CDCgov/phoenix` (tubería genómica de resistencias, c13) y dos son menciones en `compose/patterns.md`
al hospital **como parte obligada** del plano de población (P35). `surveillance` dio **10**, todo
vigilancia poblacional (c13) y `CDCgov/Rnssp`. ⇒ **Adyacente y distinto: c13 cubrió la vigilancia de
POBLACIÓN y la genómica de resistencias, c11 el *stewardship* antimicrobiano. La notificación de
IAAS y su capa de presentación NO estaban. El plano abre, y abre con el dato microbiológico ya
cubierto por debajo.** Quinto pase consecutivo en que la atribución cambia la decisión.

### Agentes y sistemas verificados de este plano

Existencia por `git ls-remote` (**18/18 vivos, y 3 controles negativos inventados —
`cdc/nhsn-cda-validator`, `anvisa/iras-notificacao`, `ecdc/hai-net-reference` — correctamente
MUERTOS**). Licencia **por bytes** con `default_branch` leído del *payload* de `search/repositories`.
Ausencias probadas con **14 variantes de nombre sobre la rama por defecto verificada** — ⚠️ **y una
de esas pruebas de ausencia era MÍA Y FALSA: ver la nota de instrumento.**

| Agente / sistema | Licencia (por bytes) | Qué hace | ★ | Push | Región |
|---|---|---|---|---|---|
| [`chasebuilds/hai-rates`](https://github.com/chasebuilds/hai-rates) | **MIT** (1.084 B → **1.020 B / fe2a9817987f**) | ★★★ **El activo central del plano.** Motor de vigilancia estilo NHSN: tasas por 1.000 días-dispositivo y 10.000 días-paciente con **intervalos de Poisson exactos y mid-p**, **SIR con intervalo**, razones de utilización, gráficos **u y g** con reglas de causa especial, 12 reglas de calidad citables `HR001`–`HR012`, marca «no interpretar» si el predicho < 1. **Sólo *stdlib*.** Datos sintéticos, PHI declarado ausente | **0** | **2026-12-06** | North America |
| [`nexorin9/ssi-surveillance-review`](https://github.com/nexorin9/ssi-surveillance-review) | **MIT** (1.093 B → **1.020 B / fe2a9817987f**) | ★★★ **El único juicio-Y-ENVÍO regulatorio del mundo en este plano.** Determinación de infección de sitio quirúrgico contra **WS/T 312—2023 附录B**, **WS 670—2021** y **卫医发〔2001〕9号**; ordena **lo más dudoso primero**; la evidencia que falta es **columna propia y NO cuenta como negativo**; escritura **con compuerta** (「确认上报」); corrección sin borrado; **degrada a reglas y lo declara** si el modelo cae; **cada juicio cita cláusula, lugar del código y test** | **0** | 2026-11-17 | APAC |
| [`genkidesu7/agentic-star-hospital-infection-control-outbreak-investigation-report-agent`](https://github.com/genkidesu7/agentic-star-hospital-infection-control-outbreak-investigation-report-agent) | ⚠️ **MIT** (1.071 B → **1.020 B / fe2a9817987f**) **PERO CAUTIVO DE PLATAFORMA** | Informes de investigación de brote en **formato MHLW**: tasa de ataque, cronología, exposición, clasificación **感染症法/JANIS**, base de conocimiento **NIID/JANIS**, **nodo obligatorio de purga de PII** y salida con compuerta. ⛔ **Levanta `PlatformRequired` sin AGENTIC STAR (SoftBank). Se adopta el DISEÑO, no el software** | **0** | 2026-09-24 | APAC |
| [`anandapurva55/antimicrobial-stewardship-causal-inference-llm-agent-benchmark`](https://github.com/anandapurva55/antimicrobial-stewardship-causal-inference-llm-agent-benchmark) | **MIT** (1.069 B → **1.020 B / fe2a9817987f**) | ★★ **El más estrellado permisivo del plano, y es un BANCO, no un producto.** Mide si un agente LLM sabe evaluar un programa de *stewardship*: supervivencia (KM, Cox), **diferencias en diferencias (Callaway–Sant'Anna)**, T-learner y X-learner, mixtos. 11.830 ingresos sintéticos, 15 hospitales, 2017-2022. Solución de referencia: **14/14 tests, estima 2,96 días ahorrados contra 3,18 reales** | **23** | 2026-12-01 | Global |
| [`yuriak/AMSAgent`](https://github.com/yuriak/AMSAgent) | **Apache-2.0** (10.280 B → **10.178 B / 0649bc87ac07**) | Marco agéntico de extremo a extremo para **revisión de hemocultivo** y *stewardship* antimicrobiano | **0** | **2026-12-05** | Global |
| [`abusuraihsakhri/antimicrobial-steward-agent`](https://github.com/abusuraihsakhri/antimicrobial-steward-agent) | **MIT** (1.078 B → **1.020 B / fe2a9817987f**) | Revisa la terapia antimicrobiana contra microbiología, espectro y criterios de *stewardship*. Rama `master` | **0** | 2026-09-03 | Global |
| [`ian-mungai/healthcare-hai-prediction`](https://github.com/ian-mungai/healthcare-hai-prediction) | **MIT** (1.067 B → **1.020 B / fe2a9817987f**) | Predice tasas de IAAS a partir de datos públicos de **CMS, Census y BLS** — es decir, **sin datos clínicos** | **0** | **2026-12-06** | North America |
| [`zkleong/mdr_dashboard_xls`](https://github.com/zkleong/mdr_dashboard_xls) | **MIT** (1.072 B → **1.020 B / fe2a9817987f**), rama **`master`** | **El competidor real de cualquier propuesta: un LIBRO DE EXCEL.** Se teclea cada aislamiento MDRO y el total de ingresos del mes; devuelve incidencia y prevalencia mensual por microorganismo, gráficos y un informe de una página para imprimir. **Sin cuenta de GitHub, sin instalación** | **0** | 2026-12-03 | Global |
| [`matteospata/Early-Warning-of-New-Healthcare-Associated-Infections-in-Long-Term-Care-Facilities`](https://github.com/matteospata/Early-Warning-of-New-Healthcare-Associated-Infections-in-Long-Term-Care-Facilities) | **MIT** (1.068 B → **1.020 B / fe2a9817987f**) | Cuaderno que **simula** IAAS en centros de larga estancia para alerta precoz. ⚠️ **Es simulación, no vigilancia** | **0** | 2026-11-30 | Global |
| [`cailanga/dcims`](https://github.com/cailanga/dcims) | **Apache-2.0** (11.357 B → **10.178 B / 0649bc87ac07**) | Sistema completo de monitorización de información de infección hospitalaria (SpringBoot + Vue + ElementUI, Redis, Solr) con manual de operación. ⚠️ **Proyecto de fin de carrera, dos años sin tocar**. Rama `master` | 1 | 2024-03-22 | APAC |
| [`sechan9999/infection-prevention-ai`](https://github.com/sechan9999/infection-prevention-ai) | ⛔ **SIN LICENCIA** (14 variantes en `main` verificado) | ★★ **La mejor ARQUITECTURA del plano, y no es redistribuible.** `skills/` (`infection-prevention-fde` con SKILL.md + knowledge.md + safety_rules.md + output_templates.md; `clabsi-retrospective-validation` con compuertas pre-registradas) y `agents/` (vigilancia; **brote con investigación de 12 pasos**; *stewardship* con **14 tipos de aviso**). Premisa declarada: **el PCI de un hospital comunitario corre con 0,5–2,0 FTE** | **0** | 2026-08-20 | Global |
| [`nexorin9/nosocomial-infection-warning`](https://github.com/nexorin9/nosocomial-infection-warning) | ⛔ **SIN LICENCIA** (14 variantes en `main`) | Aviso en tiempo real de 院感 desde el LIS (cultivos y antimicrobianos), motor de reglas configurable con **niveles de alerta R1–R4**, desglose por servicio/sala/patógeno, informes automáticos | **0** | 2026-04-08 | APAC |
| [`nexorin9/infection-spc-monitor`](https://github.com/nexorin9/infection-spc-monitor) | ⛔ **SIN LICENCIA** (14 variantes en `main`) | Detección de anomalías en indicadores de 院感 con **gráficos de control SPC**: series por servicio de UTI/CLABSI/VAP, aviso de deriva y de brote, ensayo con datos sintéticos | **0** | 2026-04-15 | APAC |
| [`nexorin9/hand-sanitizer-spc-monitor`](https://github.com/nexorin9/hand-sanitizer-spc-monitor) | ⛔ **SIN LICENCIA** (14 variantes en `main`) | Adherencia a higiene de manos medida por **consumo de solución hidroalcohólica** con **reglas Western Electric**, correlacionada con el cuadrante de turnos para localizar el turno responsable | **0** | 2026-05-13 | APAC |
| [`nexorin9/infection-contact-chain-visualizer`](https://github.com/nexorin9/infection-contact-chain-visualizer) | ⛔ **SIN LICENCIA** (14 variantes en `main`) | Cadena de contacto intrahospitalaria **al estilo de un plano de metro** desde los traslados del HIS: grafo dirigido, marcado automático de contactos de alto riesgo, informe de rastreo | **0** | 2026-05-08 | APAC |
| [`XaraKar/AID4HAI`](https://github.com/XaraKar/AID4HAI) | ⛔⛔ **USO ACADÉMICO ÚNICAMENTE** — `LICENSE.txt` de **90 B** | Detección automática de ideas para control de IAAS. ⚠️ **Ver la nota de instrumento: la API dice `NOASSERTION` y aquí eso NO significa «desconocido», significa PROHIBIDO COMERCIALMENTE** | 1 | 2022-11-11 | EMEA |
| [`dplachouras/HAINET-ICU-surveillance-analysis`](https://github.com/dplachouras/HAINET-ICU-surveillance-analysis) | ⛔ **SIN LICENCIA** (14 variantes en `main`) | El único repo del mundo que nombra **HAI-Net** en su título: análisis de vigilancia de UCI | **0** | 2026-10-15 | EMEA |
| [`UKHSA-Internal/coronavirus-hospital-onset-dashboard`](https://github.com/UKHSA-Internal/coronavirus-hospital-onset-dashboard) | **MIT** (1.078 B → **1.020 B / fe2a9817987f**), rama **`master`** | Panel R Shiny con recuentos **a nivel de *Trust*** de COVID de inicio hospitalario. ⚠️ **El único repo de agencia sanitaria europea con licencia permisiva del plano, y está PARADO desde 2020** | 3 | 2020-09-03 | EMEA |

**Son 18 filas reales y ninguna inventada. Nueve son permisivas verificadas por bytes, ocho no
tienen licencia y una prohíbe el uso comercial.** Y el reparto vuelve a no ser casual, pero esta vez
**el patrón de c23 se INVIERTE y hay que decirlo**: en sepsis las permisivas estaban en detección y
las que tocaban la medida regulatoria no tenían licencia. **Aquí las DOS que tocan directamente al
regulador —`nexorin9/ssi-surveillance-review` (WS/T 312) y `genkidesu7/...` (MHLW)— SÍ son MIT, y
las que no tienen licencia son las de monitorización interna.** ⇒ **Lo que se licencia es lo que
tiene que ser auditado por un tercero.**

### ⚠️ Nota de instrumento — me falsifiqué una prueba de ausencia y la cacé

🔴 **Declaré `zkleong/mdr_dashboard_xls` SIN LICENCIA con 14 variantes, y la API decía `MIT`. La API
tenía razón: su rama por defecto es `master`, mi sonda asumió `main`, y mis 14 variantes eran
CATORCE 404 FABRICADOS POR MÍ.** Lo cacé porque `git ls-remote --heads` devolvió **sólo**
`refs/heads/master`; cloné y el `LICENSE` estaba ahí, **1.072 B → 1.020 B / `fe2a9817987f`, MIT
canónica.** Re-sondeé **las 15 ausencias** contra `default_branch` leído del *payload*: **14 se
sostienen, 1 era mía.** ⇒ 🔴 **UNA PRUEBA DE AUSENCIA SÓLO VALE SOBRE LA RAMA POR DEFECTO
*VERIFICADA*, Y CUANDO LA API AFIRMA LICENCIA Y TUS BYTES DICEN QUE NO, SOSPECHA DE TU RAMA ANTES
QUE DE LA API.** La regla de financial 26 («`NOASSERTION` no predice nada») necesita su simétrica:
**un SPDX POSITIVO tampoco predice nada, pero falla en la dirección que te hace DESCARTAR un activo
bueno — que es la dirección caraepeor.**

### ⛔ Corrección de instrumento MAYOR — `NOASSERTION` tiene un QUINTO mecanismo y es el PRIMERO PELIGROSO

**`XaraKar/AID4HAI` aparece como `NOASSERTION`. Su `LICENSE.txt` son 90 B y dice, entero:**
«*Usage of the data and code shared in this repository is free only for academic purposes.*»

⇒ ⛔⛔ **Eso NO es una licencia ausente ni una concesión válida por convención: es una PROHIBICIÓN
COMERCIAL EXPLÍCITA, y la API la etiqueta IGUAL que una MIT válida escrita a la manera de R.** Los
cinco mecanismos de `NOASSERTION` conocidos hasta hoy:

1. concesión MIT válida **por convención de R/CRAN** (grant en `DESCRIPTION`) — c23, `CU-DBMI-Peds/phoenix`
2. MIT canónica con **nombre de fichero no estándar** (`LICENSE-MIT`) — c23, `suradet-ps/med-recon`
3. **ausencia real** probada con N variantes — c23, `wenMD/Sepsis-Tool`
4. **incorporación por referencia** — financial/Arelle
5. 🆕 **concesión propia RESTRICTIVA de uso académico** — **c24, `XaraKar/AID4HAI`**

🔴 **CONSECUENCIA OPERATIVA: un `NOASSERTION` sin leer no es un riesgo de «quizá no se pueda
redistribuir». Es un riesgo de «quizá esté prohibido usarlo en un cliente». Son 90 bytes. Léelos.**

### ⚠️ Y el mecanismo de `DESCRIPTION` de c23 tiene su INVERSO, que también es nuevo

c23 añadió `DESCRIPTION` a la sonda para los paquetes de R, y acertó. **Pero `areedv/epivakt`
(Noruega, vigilancia de IAAS) devuelve `DESCRIPTION` y dentro está el ESQUELETO SIN EDITAR de
`usethis`:** `License: \`use_mit_license()\`, \`use_gpl3_license()\` or friends to pick a license`,
con `Title: What the Package Does (One Line, Title Case)`. ⇒ **La regla de c23 es correcta pero
INSUFICIENTE: hay que comprobar si el valor de `License:` es una CONCESIÓN o la propia instrucción
de la plantilla. `epivakt` no tiene licencia; tiene un `DESCRIPTION` recién generado.**

## Pase 2026-12-06 (c25) — el plano del registro de tumores: la obligación está COMPLETA en las cuatro regiones, el formato está PUBLICADO, y la capa permisiva de abstracción es CERO porque el canal de proveedores ya la ocupa

**El plano lo nominó c24 con ★ en su registro de huecos, y era el ÚNICO candidato que combinaba
obligación estatal, criterio codificado y cero oferta. Llevaba CUATRO pases nominado sin que nadie
lo abriera.** Se abre aquí, y **confirma la QUINTA precondición que c24 formuló sobre la IAAS, en un
plano independiente**.

**Censo propio antes de buscar, con la máscara de secciones de registro de c24** (`gap register` /
`registro de hueco` / `censo` / `vírgenes` / `YA CUBIERTOS` / `NOMINADO` / `Capa de corrección`, cada
sección excluida desde su encabezado hasta el siguiente de profundidad igual o menor): **23 de 25
términos a CERO** — `tumor registry` 0, `cancer registry` 0, `registro de tumores` 0, `registro de
cáncer` 0, `NAACCR` 0, `SEER` 0, `NCDB` 0, `ICD-O` 0, `ENCR` 0, `IARC` 0, `CanReg` 0, `RCBP` 0,
`AJCC` 0, `TNM` 0, `staging` 0, `histolog` 0, `morpholog` 0, `neoplas` 0, `abstracting` 0,
`Commission on Cancer` 0, `cancer surveillance` 0, `tumour registry` 0, `RHC` 0. **Virgen
confirmado.**

**ATRIBUCIÓN DE LOS DOS NO CEROS, y el segundo es una colisión de nombre propio que había que
mirar:** `oncolog` dio **2** y las dos son la oncología de precisión como SEGMENTO DE CLIENTE
(`compose/patterns.md:616` y `:1025`), no el registro. `registrar` dio **13** y son **el verbo
castellano «registrar»** más —y esto es lo que obligaba a abrir la fila—
[`bochen2029-pixel/REGISTRAR`](https://github.com/bochen2029-pixel/REGISTRAR) en `intel/market.md:460`,
que **NO es un registro de tumores: es el gestor de expediente de DONANTE del plano del órgano (c19),
citado por 42 CFR 486.330.** Colisión de nombre, plano distinto. Y el control más fino:
`cancer`/`cáncer` dio **6** y ninguna es un registro — MatchMiner-AI (emparejamiento a ensayos, c9),
`sigven/pcgr` (interpretación de variantes), dosificación, y
[`IKNL/PZP-FHIR-R4`](https://github.com/IKNL/PZP-FHIR-R4) del plano del final de la vida (c22).
⚠️ **IKNL ES la organización que opera el Registro de Cáncer de Países Bajos: esta KB ya había
tocado a la ENTIDAD por otro plano y nunca su registro.** ⇒ **Adyacencia máxima sin solapamiento.
Sexto pase consecutivo en que la atribución cambia la decisión.**

### Agentes y sistemas verificados de este plano

Existencia por `git ls-remote --exit-code -h`: **33/33 vivos, y 3 controles negativos inventados —
`naaccr/naaccr-reference-abstractor`, `iarc/canreg6-core`, `encr/encr-registry-toolkit` —
correctamente MUERTOS.** Licencia **por bytes** (`curl -s -o f; wc -c < f; sha256sum f`, nunca por
variable de shell) y **por SECUENCIA DE PALABRAS tras colapsar espacios**, no por longitud.
Ausencias probadas con **11 variantes de nombre sobre `HEAD`** más `README.md` como control positivo.
⚠️ **Este pase halló TRES formas distintas de defecto de licencia y las dos comprobaciones de
contenido heredadas dispararon, cada una sobre una forma diferente: ver las notas de instrumento.**

| Agente / sistema | Licencia (por bytes) | Qué hace | ★ | Push | Región |
|---|---|---|---|---|---|
| [`DeepPhe/DeepPhe-Release`](https://github.com/DeepPhe/DeepPhe-Release) | **Apache-2.0** (11.357 B / `c71d239df917`, **canónico EXACTO**) | ★★★ **El activo central del plano y el único con pedigrí de registro.** Extracción de fenotipo profundo de cáncer desde texto de patología e informes clínicos: resumen por paciente, por cáncer y por tumor, con ontología propia. La variante **DeepPhe-CR** está construida explícitamente **para la abstracción de casos por registradores de cáncer** | **31** | 2026-07-22 | North America |
| [`imsweb/naaccr-xml`](https://github.com/imsweb/naaccr-xml) | ⚠️ **BSD-3-Clause leído por bytes** (1.699 B / `ac454d7a0261`) — **la API dice `NOASSERTION` y se equivoca: ver nota de instrumento** | ★★★ **El lector/escritor del formato obligatorio.** Librería Java del formato **NAACCR XML**, el artefacto que todo registro central de EEUU y Canadá debe producir. Publicada por **IMS**, el contratista de NCI/SEER. ⚠️ Lleva un párrafo extra sobre el **JRE empaquetado** (OpenJDK), que es lo que rompe el reconocimiento de plantilla | **21** | 2026-10-07 | North America |
| [`imsweb/staging-client-java`](https://github.com/imsweb/staging-client-java) | ⚠️ **BSD-3-Clause por bytes** (1.577 B / `71bb86b05984`) — **API dice `NOASSERTION`** | ★★★ **La estadificación, que es la parte del trabajo con criterio codificado.** Cliente de estadificación de cáncer (TNM, EOD, CS) en Java. **Pusheado hace 4 días.** La cláusula de no-endoso nombra **«the National Cancer Institute, the SEER program, Information Management Services»** | **19** | **2026-12-02** | North America |
| [`imsweb/data-generator`](https://github.com/imsweb/data-generator) | ⚠️ **BSD-3-Clause por bytes** (1.577 B / `71bb86b05984`, **idéntico al anterior**) | ★★ **Cómo se desarrolla este plano sin PHI, y eso decide la arquitectura del encargo.** Genera ficheros **NAACCR sintéticos (fabricados)**. ⇒ Un estudio puede construir y probar el canal completo **sin tocar un dato de paciente ni firmar un BAA** | **7** | 2026-10-09 | North America |
| [`imsweb/staging-client-csharp`](https://github.com/imsweb/staging-client-csharp) | **BSD-3-Clause** (1.537 B / `4306d482143f`) — **y aquí la API SÍ lo reconoce** | La misma estadificación para Windows/.NET. **Es el control interno del hallazgo de licencia: mismo editor, mismo otorgamiento, veredicto de API distinto** | 4 | 2026-09-30 | North America |
| [`CDCgov/cancer-report-validator`](https://github.com/CDCgov/cancer-report-validator) | **Apache-2.0** (11.325 B / `cb5e8e7e5f4a`, **−32 B por formato, otorgamiento intacto, `APPENDIX`=1**) | ★★★ **El validador del ENVÍO, publicado por el propio regulador.** Cancer Report Validator (CRV): valida el contenido de informes electrónicos de cáncer. ⇒ **La compuerta de salida del canal existe, es permisiva y es del CDC** | 4 | 2026-11-03 | North America |
| [`nexorin9/tumor-registry-sync`](https://github.com/nexorin9/tumor-registry-sync) | **MIT** (1.094 B → **1.020 B / 162 palabras / `fe2a9817987f`**, canónico palabra por palabra) | ★★★ **EL MISMO AUTOR QUE c24 PUSO COMO ACCIÓN Nº1, UN PLANO DESPUÉS, Y OTRA VEZ EN MIT.** Sincronización incremental de registro de tumores: macro de **Excel/WPS** más motor local Node/TS; busca por lotes el registro FHIR autoritativo del hospital por índice maestro de registro, **marca la diferencia campo a campo con valor sugerido**, y **sólo escribe los campos cambiados, de forma idempotente, tras confirmación humana** | **0** | 2026-11-17 | APAC |
| [`ExaNLP/sket`](https://github.com/ExaNLP/sket) | **MIT** (1.063 B → **1.020 B / `fe2a9817987f`**) | ★★ **La pieza EMEA del plano.** *Semantic Knowledge Extractor Tool*: extracción de conocimiento semántico de informes de **patología** con enlace a ontologías, del proyecto europeo **ExaMode**. ⚠️ **Parado desde 2023-04-18** | **13** | 2023-04-18 | EMEA |
| [`tatonetti-lab/tnm-stage-classifier`](https://github.com/tatonetti-lab/tnm-stage-classifier) | **MIT** (1.070 B → **1.020 B / `fe2a9817987f`**) | ★★ Extrae la **estadificación TNM** desde notas de patología en texto libre. Es la tarea de abstracción más citada del plano resuelta como clasificador. ⚠️ **Parado desde 2024-08-02** | **15** | 2024-08-02 | North America |
| [`uc-cdis/gdc-qag`](https://github.com/uc-cdis/gdc-qag) | **Apache-2.0** (11.357 B / `c71d239df917`, **canónico EXACTO**) | ★★ **Lo más cercano a un agente permisivo sobre dato oncológico nacional.** *Query Augmented Generation* sobre el **Genomic Data Commons** del NCI | 1 | 2026-11-04 | North America |
| [`mcode/mcode-coverage-checker`](https://github.com/mcode/mcode-coverage-checker) | **Apache-2.0** (11.357 B / `c71d239df917`) | Comprueba la **cobertura mCODE** de un *bundle* FHIR de paciente. ⚠️ **La HERRAMIENTA es Apache; la NORMA que comprueba no tiene licencia — ver `HL7/fhir-mCODE-ig` abajo** | 2 | 2023-08-02 | Global |
| [`mcode/mcode-omop`](https://github.com/mcode/mcode-omop) | **Apache-2.0** (11.357 B / `c71d239df917`) | Correspondencia de **mCODE a OMOP Oncology CDM**. El puente entre el modelo clínico oncológico y el modelo común de investigación | 2 | 2022-07-22 | Global |
| [`WerthPADOH/naaccr`](https://github.com/WerthPADOH/naaccr) | **MIT, y el fichero son 63 BYTES** (`a17056999822`: sólo `YEAR` + `COPYRIGHT HOLDER: Pennsylvania Department of Health`) — **`DESCRIPTION` dice `License: MIT + file LICENSE`, convención de CRAN. ES MIT** | ★★ Paquete R que **lee registros de cáncer en formato NAACCR** (v3.2.0). ⇒ **Confirma el «stub de licencia de R» que esta KB catalogó en c20, ahora en un plano nuevo y con un departamento de salud estatal como titular** | **10** | 2026-09-03 | North America |
| [`IHE-SDC-WG/NAACCRVolV-SDCtoolkit`](https://github.com/IHE-SDC-WG/NAACCRVolV-SDCtoolkit) | **Apache-2.0** (11.357 B / `c71d239df917`, **canónico EXACTO**) | Utillaje Python para convertir, validar y usar **SDC y NAACCR Vol V** — el volumen de **patología estructurada**. ⚠️ **Un solo commit, parado desde 2024-05-13, 0★** | **0** | 2024-05-13 | North America |
| [`UNMC-CRANE/PCORNET_CDM_TUMOR_Load`](https://github.com/UNMC-CRANE/PCORNET_CDM_TUMOR_Load) | **MIT** | Carga la tabla `TUMOR` del **CDM de PCORnet** desde ficheros **NAACCR XML**. La pieza que lleva el dato del registro a la red de investigación | 1 | 2022-08-30 | North America |
| [`IARC-CSU/CanReg5`](https://github.com/IARC-CSU/CanReg5) | ⚠️ **GPL-3.0** (35.141 B / `589ed823e9a8`) — **copyleft fuerte** | ★★★ **El sistema de registro poblacional de referencia MUNDIAL, y es de la IARC (OMS).** Multiusuario y multiplataforma: entrada, almacenamiento, **control de calidad** y análisis de datos de cáncer poblacional. **Pusheado 2026-12-01, 38★/19 forks — el más vivo y más adoptado del plano.** ⛔ **No forkear: correr al lado** | **38** | **2026-12-01** | Global |
| [`hls-frontier-ai/cancer-registry-agent-harness`](https://github.com/hls-frontier-ai/cancer-registry-agent-harness) | ⛔ **SIN LICENCIA** (11 variantes en `HEAD`, `README.md`=200 como control) | ★★★ **EL ÚNICO ARNÉS AGÉNTICO DEL PLANO EN TODO GITHUB, Y NO ES REDISTRIBUIBLE.** Identifica casos **potencialmente notificables** y prepara **borradores de abstracción CITADOS** para revisión del registrador. ⇒ **Es exactamente la arquitectura que pide NAACCR, y la licencia lo deja inutilizable: ni se puede citar como base** | **0** | 2026-09-15 | Global |
| [`Shashank-Sund/databricks-cancer-registrar-app`](https://github.com/Shashank-Sund/databricks-cancer-registrar-app) | ⛔⚠️ **DICE «Apache License» Y NO ES Apache-2.0 CANÓNICO: 10.012 B / `c9a52096af66`, `APPENDIX`=0 y la CLÁUSULA 4(d) RECORTADA** — ver nota de instrumento | Implementación de referencia de abstracción de **cáncer de mama** contra ítems **NAACCR v25**. ⚠️ **No adoptar la licencia tal cual: las condiciones de redistribución están editadas** | **0** | 2026-11-03 | North America |
| [`CCQResearch/CaRDO`](https://github.com/CCQResearch/CaRDO) | ⛔ **CC BY-NC-SA 4.0** (1.600 B / `741d0c770617`, licencia en prosa Markdown — de ahí el `NOASSERTION`) | Paquete R para cuadros de mando Shiny de datos **poblacionales** de cáncer, del **Cancer Council Queensland**. ⛔⛔ **NonCommercial + ShareAlike: INUTILIZABLE para trabajo de cliente.** ⚠️ **Y la licencia INVITA a registros de bajos recursos y ofrece personalización «de recuperación de costes» por correo: el NC es un foso comercial deliberado, no un descuido** | 3 | **2026-11-30** | APAC |
| [`HL7/fhir-mCODE-ig`](https://github.com/HL7/fhir-mCODE-ig) | ⛔ **SIN LICENCIA** (11 variantes en `HEAD`, `README.md`=200; **el README tampoco declara licencia**) | ★★★ **La NORMA del plano — *Minimal Common Oncology Data Elements* — y es la pieza sin licencia.** 27★/15 forks. ⚠️ **Parado desde 2025-08-20, más de un año** | **27** | 2025-08-20 | Global |
| [`syslab-cl/CIE-O-3.1`](https://github.com/syslab-cl/CIE-O-3.1) | ⛔⛔ **LICENCIA TRUNCADA: 132 BYTES.** Dice `MIT License`, trae la PRIMERA línea del otorgamiento y **acaba en unos puntos suspensivos literales** (`od -c`: `\n . . .`). **14 palabras donde MIT tiene 162** | Catálogos oficiales de **topografía y morfología de la CIE-O 3.1** (ICD-O-3.1). El README **afirma MIT en prosa** y declara que sólo publica **datos derivados** | 2 | 2025-11-22 | LATAM |
| [`VigilanciaOIIS/regina`](https://github.com/VigilanciaOIIS/regina) | **MIT** (1.126 B → **1.020 B / `fe2a9817987f`**, canónico) | **La única pieza LATAM del plano con licencia permisiva limpia.** «Metodología para registro de cáncer», de una oficina de **inteligencia e información sanitaria**. ⚠️ **Es METODOLOGÍA (HTML), no un sistema** | **0** | 2026-01-26 | LATAM |
| [`yeeeeeehhh/jiangxi-tumor-platform-new`](https://github.com/yeeeeeehhh/jiangxi-tumor-platform-new) | ⛔ **SIN LICENCIA** | Frontal de la **plataforma de registro de tumores de Jiangxi** (江西肿瘤登记平台): control de calidad, informe anual, alerta, base de conocimiento, compartición de datos. **Pusheado 2026-11-30** | **0** | **2026-11-30** | APAC |
| [`am-moffitt/path-report-viewer`](https://github.com/am-moffitt/path-report-viewer) | ⛔ **SIN LICENCIA** (11/11 404 en `HEAD`, `README.md`=200) | «Hackathon 2024 Cancer Registry LLM»: visor de informes de patología. **Del Moffitt Cancer Center** | 3 | 2024-12-14 | North America |
| [`Analytics-Unisanitas/breast-cancer-pathology-information-extraction`](https://github.com/Analytics-Unisanitas/breast-cancer-pathology-information-extraction) | ⛔ **SIN LICENCIA** | Extracción estructurada desde informes de patología de mama **en texto libre**, con recursos de reproducibilidad. **Colombia** | **0** | 2026-08-25 | LATAM |

**Son 26 filas reales y ninguna inventada. Nueve son permisivas verificadas por bytes y por
secuencia de palabras** (4 Apache-2.0 canónicas exactas, 4 MIT canónicas, 1 MIT por `stub` de CRAN),
**cuatro más son BSD-3-Clause que la API no reconoce**, **una es GPL-3.0**, **una es CC BY-NC-SA
(descartable)**, **tres tienen la licencia defectuosa de tres formas distintas** y **siete no tienen
licencia ninguna, entre ellas la NORMA del plano y el ÚNICO arnés agéntico.**

⇒ 🥇🥇 **EL HALLAZGO DEL PASE, Y CONFIRMA LA QUINTA PRECONDICIÓN DE c24 EN UN PLANO INDEPENDIENTE:
aquí la obligación es COMPLETA (ley estatal y estándares de consenso NAACCR/NPCR), el artefacto está
PUBLICADO (NAACCR XML), el criterio está CODIFICADO (estadificación TNM/EOD), hay DINERO, y la capa
permisiva de abstracción sigue siendo CERO. La causa no es la dificultad: es que el regulador
organizó un canal de PROVEEDORES para esa tarea exacta.** Localizados **seis** con producto de
auto-abstracción comercial (Inspirata *E-Path Plus* — «220+ elementos NAACCR»; Oncora — «>95% de
exactitud en codificación NAACCR»; Onvera — «AI-native cancer registry», **ceñido a los diseños
NAACCR v22–v25**; Samba Scientific; John Snow Labs; y **Synapsis AI de Dyania Health, con resumen en
ASCO 2026** comparando su abstracción de cáncer colorrectal contra la del registrador). **El único
arnés agéntico abierto del mundo en este plano no tiene licencia. c24 midió esta forma en el NHSN y
predijo que se repetiría; se repite, y con un canal comercial aún más denso. SEGUNDA INSTANCIA: DEJA
DE SER ANÉCDOTA.**

## Pase 2026-12-07 (c26) — el plano de la enfermedad rara: el ÚNICO plano de esta KB donde la obligación es DÉBIL EN LAS CUATRO REGIONES y la oferta permisiva es la MÁS RICA jamás medida aquí — y eso INVIERTE la tesis de la propia KB

**El plano lo nominó `c23` y lo arrastraron `c24` y `c25` con ★ en el registro de huecos: «`rare disease`
(enfermedad rara) — heredado virgen, NO censado por mí». Llevaba SEIS pases nominado sin que nadie lo
abriera. Se abre aquí.**

**Censo propio antes de buscar, con la máscara de secciones de registro de c24** (excluyendo cada
sección `gap register` / `NOMINADO` / `YA CUBIERTOS` / `censo` desde su encabezado hasta el siguiente de
profundidad igual o menor): **16 de 16 instrumentos del plano a CERO** — `Orphanet` 0, `ORPHAcode` 0,
`HPO` 0, `Human Phenotype` 0, `Phenopacket` 0, `Exomiser` 0, `Monarch` 0, `Mondo` 0, `OMIM` 0,
`undiagnosed` 0, `European Reference Network` 0, `難病` 0, `指定難病` 0, `Ricarte Soto` 0, `26.689` 0,
`ICF` 0. **Virgen confirmado sobre 16.922 líneas.**

**ATRIBUCIÓN DE LOS NO CEROS, y es el caso de autoenvenenamiento MÁS LIMPIO que ha medido esta KB:**
`rare disease` dio **8** y `enfermedad rara` dio **7** — **y las 8 están en `intel/market.md` y las 8 son
NOMINACIONES DEL PROPIO REGISTRO DE HUECOS** (líneas 4233, 4329, 4352, 4485, 4597, 4718, 4851, 4971).
**CERO contenido real. El término sólo aparece porque pases anteriores lo nominaron: contado sin la
máscara, el plano se habría declarado «ya cubierto» por su propia nominación.** ⇒ **ES LA PRUEBA
EMPÍRICA DE POR QUÉ LA MÁSCARA DE c24 ES OBLIGATORIA, no una precaución.**

**Y los dos no ceros que SÍ son contenido real, atribuidos uno a uno:** `GA4GH` dio **6** y `Beacon`
dio **7**, y son [`ga4gh/vrs`](https://github.com/ga4gh/vrs) y
[`ga4gh-beacon/beacon-v2`](https://github.com/ga4gh-beacon/beacon-v2) en `repos/foundations.md:324-325`
— **la capa de FEDERACIÓN GENÓMICA, no el plano de la enfermedad rara.** Adyacencia máxima: misma
organización de estándares, capa distinta. **`phenotyp` dio 2 y es `digital phenotyping` de salud
conductual (c14), que es un homónimo exacto y de otro dominio.** ⇒ **Séptimo pase consecutivo en que la
atribución cambia la decisión: sin ella este plano se descarta por 21 apariciones de las que 19 son ruido.**

### Agentes y sistemas verificados de este plano

Existencia por **`git ls-remote --exit-code <url> HEAD`, SIN `-h`**: **36/36 vivos**, más **2 controles
negativos inventados** (`gmilano/this-repo-does-not-exist-zzz99`, `obophenotype/no-such-repo-xyz`)
**correctamente MUERTOS**. Licencia **por bytes** (`curl -s -o f; wc -c < f; sha256sum f`) y por
**ESCALERA DE NORMALIZACIÓN DE TRES ETAPAS**, reportando la etapa en que se alcanza la identidad.
⚠️ **Este pase halló CUATRO formas de defecto de licencia y DOS defectos de instrumento propios, uno de
ellos en la escalera heredada: ver las notas de instrumento al final.**

| Agente / sistema | Licencia (por bytes) | Qué hace | ★ | Push | Región |
|---|---|---|---|---|---|
| [`berntpopp/hpo-link`](https://github.com/berntpopp/hpo-link) | **MIT** (1.067 B / `70de6154da63`) | Servidor **MCP** para la Human Phenotype Ontology: búsqueda de término, jerarquía, tesauro. **La pieza que conecta un agente al vocabulario del plano** | 1★ | **2026-12-07** | Global |
| [`berntpopp/orphanet-link`](https://github.com/berntpopp/orphanet-link) | **MIT** (1.067 B / `70de6154da63`, **idéntico byte a byte al anterior**) | Servidor **MCP** para Orphanet/Orphadata: nomenclatura y relación gen–enfermedad | 1★ | **2026-12-07** | EMEA |
| [`berntpopp/mondo-link`](https://github.com/berntpopp/mondo-link) | **MIT** (1.067 B / `70de6154da63`, **el mismo fichero**) | Servidor **MCP** para la Mondo Disease Ontology: término y jerarquía `is_a` | 0★ | **2026-12-07** | Global |
| [`phentrieve/phentrieve`](https://github.com/phentrieve/phentrieve) | **MIT** (1.067 B / `45795f67a024`) | Mapea **texto clínico libre a términos HPO**. Es el paso que convierte una nota en fenotipo consultable | 7★ | **2026-12-07** | Global |
| [`P2GX/phenoboard`](https://github.com/P2GX/phenoboard) | **MIT** (1.071 B / `468bda948616`) | Curación de HPO con Phenopackets. ⚠️ **El titular del copyright es `Peter Robinson`, autor de la propia HPO: la herramienta es MIT mientras la ontología que cura NO TIENE CONCESIÓN LEGIBLE** | 9★ | **2026-12-07** | Global |
| [`OpenRare2026/OpenRare`](https://github.com/OpenRare2026/OpenRare) | **MIT** (**1.090 B / `35f14f1cb3bd`**; ⚠️ **CRLF — 21 bytes `CR`**, ver nota de instrumento) | Sistema abierto de análisis genético para diagnóstico de enfermedad rara. **El artefacto agéntico más estrellado del plano Y SÍ TIENE LICENCIA USABLE** | **34★** | 2026-11-27 | Global |
| [`populationgenomics/talos`](https://github.com/populationgenomics/talos) | **MIT** (1.087 B / `d0808921e11a`) | **REANÁLISIS** de variantes de enfermedad rara. El único motor permisivo de volumen del plano | **91★** | 2026-12-06 | APAC |
| [`andrawaag/rare-disease-reconciliator`](https://github.com/andrawaag/rare-disease-reconciliator) | **MIT** (1.090 B / `7724fe860772`) | Reconcilia enfermedad rara desde **Orphanet hacia OMIM y MONDO**: el problema de identidad del plano | 0★ | **2026-12-07** | Global |
| [`kemval/rarepath-ai`](https://github.com/kemval/rarepath-ai) | **MIT** (1.081 B / `46ae5ee67ef7`) | Sistema **multiagente** de diagnóstico: agrega síntomas y busca literatura médica | 2★ | 2026-12-03 | Global |
| [`open-goat/rare-diseases`](https://github.com/open-goat/rare-diseases) | **Apache-2.0** (**11.358 B / `cfc7749b96f6`**, canónico **exacto**, `APPENDIX` presente) | Agentes que vinculan **fármacos** con enfermedades raras en abierto | 15★ | 2026-12-04 | Global |
| [`thetahealth/mirobody-rare`](https://github.com/thetahealth/mirobody-rare) | **Apache-2.0** (10.762 B / `4d5a2b0aae89`; **otorgamiento íntegro, apéndice sustituido por el aviso de copyright relleno**) | Codifica narrativa clínica a **HPO**, lee **VCF/Phenopacket** de trío | 11★ | 2026-10-02 | Global |
| [`Wilhelm-Foundation/rare-archive`](https://github.com/Wilhelm-Foundation/rare-archive) | ⚠️ **Apache-2.0 MODIFICADO** (11.232 B / `6ffb8cf666aa`; **3 desvíos en el otorgamiento**, `excluding those` → `excluding any` en la 4(d)) | IA agéntica de diagnóstico para enfermedad genética rara | 6★ | 2026-05-01 | Global |
| [`jeffjjohnston/genomics-rare-disease-ai-workflow`](https://github.com/jeffjjohnston/genomics-rare-disease-ai-workflow) | **MIT** (1.072 B / `2f8c1735af40`) | Flujo agéntico experimental de genómica de enfermedad rara | 17★ | 2025-10-11 | North America |
| [`EclipseCN/PhenoBERT`](https://github.com/EclipseCN/PhenoBERT) | **MIT** (1.066 B / `5d8aadd6264a`) | Reconocimiento automático de términos HPO con aprendizaje profundo | 29★ | 2022-11-29 | APAC |
| [`anergictcell/pyhpo`](https://github.com/anergictcell/pyhpo) | **MIT** (1.070 B / `6b7254268ea8`) | Librería Python para analizar y filtrar la HPO. **La dependencia práctica de casi toda la capa de arriba** | 29★ | 2025-03-09 | Global |
| [`monarch-initiative/oncopacket`](https://github.com/monarch-initiative/oncopacket) | **MIT** (1.079 B / `e787f333033b`) | Convierte dato de cáncer a **Phenopacket GA4GH**. ⚠️ **PUENTE DIRECTO AL PLANO DE c25** | 10★ | 2025-08-05 | Global |
| [`SDH-Lab/Evo-RAD`](https://github.com/SDH-Lab/Evo-RAD) | ⛔ **SIN LICENCIA** (18 nombres, `README.md`=200 de control) | Diagnóstico agéntico **auto-evolutivo** de enfermedad **retiniana** rara. ⚠️ **Toca la nominación `ophthalmolog` de c24 y NO ES ADOPTABLE** | 10★ | 2026-10-22 | APAC |

**17 filas, todas con repo real, licencia leída por bytes el 2026-12-07 y región atribuida. 0 filas de
cabecera como dato, 0 filas de relleno.**

### 🥇 El hallazgo central del pase, y contradice la ley que esta KB venía construyendo

**Desde `c10` esta KB ha medido quince planos y en TODOS la forma era la misma: una obligación estatal
fuerte, un formato publicado, y una capa agéntica VACÍA o SIN LICENCIA. La conclusión acumulada era que
la obligación ARRASTRA la oferta y el hueco está donde la obligación existe y el código no.**
**Este plano es el contraejemplo, y es nítido en las dos variables a la vez:**

- **La obligación es DÉBIL EN LAS CUATRO REGIONES.** North America **no tiene mandato federal de
  registro** (la capa de registro es de una ONG); EMEA tiene la infraestructura de codificación pero el
  ORPHAcode es **voluntario-pero-recomendado y NO está en el texto legal del EHDS**; LATAM lo tiene en
  **una portaria** (norma infralegal, revocable); **sólo Japón tiene un deber duro y nominal**.
- **La oferta permisiva es la MÁS RICA que ha medido esta KB:** `rare disease` devuelve **1.640** repos
  —contra los **26** de NAACCR en c25 y el **1** de `healthcare agent created:>2026-08-01 stars:>=50`—
  y **17 filas adoptables con licencia leída por bytes**, siete de ellas pusheadas esta semana.

==> ***!!! **LA LEY HAY QUE REESCRIBIRLA, Y LA VARIABLE QUE FALTABA NO ES LA OBLIGACIÓN SINO QUIÉN PAGA
EL ERROR. En los quince planos anteriores el entregable era EVIDENCIA PARA UN TERCERO —un regulador, un
pagador, un supervisor— y la evidencia sólo se construye cuando alguien la exige, así que sin exigencia
no hay código. Aquí el entregable es DIAGNÓSTICO, y lo paga el que lo necesita: el hueco diagnóstico de
la enfermedad rara se mide en AÑOS por paciente, y ese coste lo soporta el clínico y la familia, NO un
regulador. ⇒ DONDE EL BENEFICIARIO DEL ACIERTO ES EL MISMO QUE SUFRE EL ERROR, LA OFERTA ABIERTA APARECE
SIN QUE NADIE LA MANDE. DONDE EL BENEFICIARIO ES UN TERCERO QUE INSPECCIONA, NO APARECE HASTA QUE HAY
MULTA.** Y la consecuencia comercial invierte la de los quince pases anteriores: **en este plano un
studio NO vende un paquete de evidencia de inspección — vende RENDIMIENTO DIAGNÓSTICO MEDIDO, y lo
vende contra una línea base que el cliente ya tiene.** !!!***

### ⚠️ Notas de instrumento — DOS defectos propios, uno en la escalera heredada

🔴 **(1) `gh api repos/<slug>/contents` DEVUELVE 403 PARA TODO REPO NO ADJUNTADO A LA SESIÓN, Y PASAR
ESE 403 POR `grep` PRODUCE SILENCIO, QUE ES INDISTINGUIBLE DE «NO HAY FICHERO DE LICENCIA».** Lo corrí
para descubrir nombres de fichero en `muccg/rdrf` y `Orphanet/Orphadata_aggregated` y obtuve salida
vacía en los dos; **la salida vacía era el cuerpo de un error de autorización, no un listado.**
⇒ **EN ESTA SESIÓN SÓLO `search/*` Y `raw.githubusercontent.com` ALCANZAN REPOS AJENOS. NUNCA PASES LA
SALIDA DE `gh api` POR `grep` SIN COMPROBAR EL CÓDIGO: el filtro convierte un error en una ausencia.**

🔴 **(2) EL CONTROL DE CANAL DE UN SOLO `README.md` ES ÉL MISMO UN FALSO NEGATIVO.** `muccg/rdrf` da
`README.md` = **404** y el repo está **VIVO**: su fichero es `README.rst`. Con el control heredado de un
solo nombre habría declarado el canal roto y descartado una medición correcta. ⇒ **EL CONTROL DE CANAL
NECESITA VARIOS NOMBRES (`README.md`, `README.rst`, `README`, `setup.py`, `package.json`): basta UNO en
200 para que la ausencia de licencia sea afirmable.**

🔴🔴 **(3) LA ESCALERA DE TRES ETAPAS DE `financial` 26 ES CORRECTA EN SU VEREDICTO Y SU COLUMNA DE
BYTES ES FALSA PARA FICHEROS CRLF, Y LO CACÉ SÓLO PORQUE CRUCÉ DOS INSTRUMENTOS.** Implementada leyendo
en MODO TEXTO de Python, `OpenRare2026/OpenRare` midió **1.069 B / `7d8e374e80c6`**; el canal de bytes
(`curl` + `wc -c` + `sha256sum`, estable en **3 lecturas y 3 refs**) da **1.090 B / `35f14f1cb3bd`**.
**CAUSA: el modo texto de Python aplica *universal newlines* y descarta los `CR` en silencio. El fichero
tiene 21 `CR`; 1.090 − 21 = 1.069, la aritmética cierra EXACTA.** Es **1 de 15** ficheros de este pase
con CRLF. ⇒ ***!!! **LA ESCALERA SIGUE SIENDO VÁLIDA PORQUE S1/S2/S3 COLAPSAN ESPACIOS Y SON INMUNES AL
CR —los 10 cuerpos MIT coincidieron igualmente— PERO SU COLUMNA `raw`/`bytes` HAY QUE CALCULARLA EN MODO
BINARIO (`open(p,'rb')`), NUNCA EN MODO TEXTO. REPORTAR UN HASH DE BYTES OBTENIDO POR LECTURA DE TEXTO ES
PUBLICAR UNA HUELLA DEL DECODIFICADOR, NO DEL FICHERO — y es el MISMO modo de fallo que `financial` 26
denunció del `sha256` crudo, cometido dentro del instrumento que lo sustituía.** !!!***

🟢 **(4) CONFIRMACIÓN CRUZADA DE LAS DOS ANCLAS DE `financial` 26, EN UNA INDUSTRIA SIN RELACIÓN.**
**MIT: 10 de 10 cuerpos** (`berntpopp` ×3, `phentrieve`, `OpenRare`, `talos`, `rd-cdm`, `phenoboard`,
`pyhpo`, `oncopacket`) dan **UN SOLO hash ya en S1 (`fe2a9817987f`, 162 tokens)** pese a 10 hashes crudos
distintos y 1.067–1.121 B de dispersión, **y el S3 es `d39f4bb1c6e7` con 162 tokens, EXACTAMENTE el ancla
que `financial` 26 publicó.** **Identidad alcanzada en S1, que es evidencia MÁS FUERTE que S3.**
**Apache-2.0: `open-goat/rare-diseases` da 11.358 B / `cfc7749b96f6` / S1 `59d8f0ba87ad` / 1.413 tokens,
las CUATRO cifras idénticas a las de `financial` 26.**

## Pase 2026-12-08 (c27) — el plano de la rehabilitación y la CIF: el instrumento obligatorio de la primera región del mundo tiene **CERO** implementaciones, y la capa agéntica de la CIF **sí existe, es permisiva y cabe en dos servidores MCP de ≤1★**

> **Plano elegido por censo, no por intuición.** Antes de escribir una línea corrí un censo de 30 términos
> sobre las 17.981 líneas de esta KB **con máscara de secciones de registro** (la disciplina de c26, que
> demostró que `rare disease` daba 8 apariciones y **las 8 eran nominaciones del propio registro**).
> Resultado: `rehabilitat` **0 real / 8 nominaciones**, y **TODO el vocabulario del plano a CERO**:
> `CIF` 0, `IRF-PAI` 0, `FIM` 0, `Barthel` 0, `terapia ocupacional` 0, `occupational therapy` 0,
> `fisioterap` 0, `logoped` 0, `discapacidad` 0, `disability` 0, `wheelchair` 0, `protesis` 0,
> `WHO-FIC` 0, `Rehabilitation 2030` 0, `goal attainment scaling` 0.
> **Y las CUATRO colisiones que el registro avisaba quedaron CONFIRMADAS por medición, no supuestas:**
> `dental` 9 → **todas** `África occidental` / `GPL incidental` / el propio aviso de colisión;
> `APTA` 15 → **todas** `adaptador` / `adaptación` / `captación`; `ICHI` 7 → **todas** `Michigan`;
> `ICF` 1 → **la nominación de c26 en su propio registro**. `physiotherap` 4 → **2 apariciones × 2
> ficheros de UNA fila del pipeline horario** (`...physiotherapy-requirement-`, 0★), que no es
> tratamiento de plano. ⇒ **Plano VIRGEN con atribución completa de cada hit.**

### El hallazgo del pase, en una frase

**La región con la obligación más dura y más monetizada del plano (North America: el IRF-PAI de CMS, con
Sección GG, versión 4.4 vigente desde el 2026-10-01) tiene CERO repositorios en todo el mundo —
`IRF-PAI` devuelve 0, `section GG CMS` devuelve 0 — mientras que la CAPA DE VOCABULARIO de la CIF sí
tiene oferta agéntica permisiva: DOS servidores MCP, uno MIT y uno Apache-2.0, de 1★ y 0★.**
⇒ **Es el primer plano de esta KB donde el hueco NO está en la capa agéntica sino EXACTAMENTE en el
instrumento que paga.** La capa que un roundup llamaría «lo difícil» (que un LLM hable CIF) está
resuelta y es adoptable; la capa que factura (rellenar el formulario del regulador) no existe.

### Agentes verificados de este plano — 14 filas, todas permisivas y medidas por bytes

**Método de este pase, y los DOS canales llevan control vivo-vs-inexistente ejecutado ANTES de medir
(ver `intel/trends.md` Trend 80 para por qué el canal heredado `curl -sI github.com` está prohibido):**
existencia por `git ls-remote -h` (vivo = 1–24 refs; control inexistente
`gmilano/this-repo-does-not-exist-c27-control` = **0 refs**); licencia por lectura de **BYTES** sobre
`raw.githubusercontent.com/<slug>/HEAD/<fichero>` con **lectura de los PRIMEROS 400 BYTES antes de usar
la longitud** (enmienda T189 de `financial`, y este pase la CONFIRMA sobre un fichero que todo el mundo
conoce: `torvalds/linux` `COPYING` son **496 B** —banda «MIT» por longitud— y es **GPL-2.0 por etiqueta
SPDX**). Stars/`pushed_at`/`archived` por `search/repositories`: **24 de 24 resolvieron, 0 fallos 422
este pase** (el canal metadato falló ~9% en `financial` 27; aquí no falló, y eso también se registra).

| Agente / repo | Licencia (bytes verificados) | ★ | push | Qué hace, y el límite que medí yo |
|---|---|---|---|---|
| [introlab/opentera](https://github.com/introlab/opentera) | **Apache-2.0** (`LICENSE.txt`, 11.358 B, md5 `3b83ef96387f`, **canónico**) | 25 | 2026-11-24 | Servidor y microservicios de **telerrehabilitación**: sesiones, participantes, dispositivos, vídeo. **Es la pieza permisiva más seria del plano** y la publica el IntRoLab de la **Université de Sherbrooke (Canadá)**, un laboratorio con `rtabmap` a 4.149★. |
| [knowledge-ukraine/medlocalgpt](https://github.com/knowledge-ukraine/medlocalgpt) | **BSD-3-Clause-Clear** (`LICENSE`, 1.687 B, abre «The Clear BSD License», © 2023 Kyrylo Malakhov) | 15 | 2025-09-11 | Agentes LLM para **rehabilitación física y telerrehabilitación**, con RAG sobre corpus de dominio. **Origen ucraniano ⇒ EMEA.** La variante *Clear* es la BSD con la concesión de patentes **negada explícitamente**: no es la BSD-3 corriente y hay que decírselo al cliente. |
| [eigenbau/mcp-icf-browser](https://github.com/eigenbau/mcp-icf-browser) | **Apache-2.0 MODIFICADO** (`LICENSE`, **10.759 B**, md5 `441679bf7a0d`) ⚠️ ver defecto abajo | 0 | 2026-05-13 | Servidor **MCP** de la CIF: búsqueda por texto libre, jerarquía, escalas de calificador, **parseo de notación calificada `d450.2.3`**, Core Sets de 20 condiciones y emisión de metadato **FHIR/openEHR/OID**. **La pieza más capaz del plano, y la de 0★.** |
| [stayce/icf-mcp-server](https://github.com/stayce/icf-mcp-server) | **MIT** (`LICENSE`, 1.056 B, md5 `954ed4abd6e8`) | 1 | 2026-07-04 | Servidor **MCP** de la CIF sobre la ICD-API de la OMS. **LO EJECUTÉ Y LO ABRÍ: exige credenciales OAuth2 de la OMS y NO TRAE NI UN BYTE DE CIF** (`server.py:45-51` aborta sin `WHO_ICD_CLIENT_ID`/`_SECRET`; `find` de datos = **vacío**). |
| [cltl/aproof-icf17-classifier](https://github.com/cltl/aproof-icf17-classifier) | **MIT** (`LICENSE`, 1.103 B, © 2021 CLTL) | 0 | 2026-09-29 | Clasificador que lee **nota clínica en NEERLANDÉS** y asigna el **nivel de funcionamiento** CIF descrito en el texto. VU Amsterdam ⇒ **EMEA**. Es el único del plano que ataca la nota real y no el código aislado. |
| [cltl-students/Susana_Chen_From_9_to_17_Categories_Weakly_Supervised_Sentence-Level-ICF_Classification](https://github.com/cltl-students/Susana_Chen_From_9_to_17_Categories_Weakly_Supervised_Sentence-Level-ICF_Classification) | **MIT** (`LICENSE`, 1.103 B, © 2020 CLTL) | 0 | 2026-02-24 | Clasificación CIF **a nivel de frase, débilmente supervisada, de 9 a 17 categorías**, en neerlandés. **Es el experimento de ESCALADO de categorías del anterior**, y por eso va en pareja con él y no suelto. |
| [ahmedTmersal/PhysioTrack](https://github.com/ahmedTmersal/PhysioTrack) | **MIT** (`LICENSE`, 1.069 B) | 8 | 2026-09-20 | Fisioterapia con **IMU + sensores de presión** y realimentación en tiempo real, con capa VR. 24 refs ⇒ desarrollo real, no volcado único. |
| [Kaminyou/PathoOpenGait](https://github.com/Kaminyou/PathoOpenGait) | **MIT** (`LICENSE`, 1.069 B) | 7 | 2026-09-10 | Sistema de **análisis de marcha con imagen 3D**, publicado en **IEEE JBHI 2024**. Es la pieza del plano con revisión por pares y licencia permisiva a la vez, que es una combinación rara aquí. |
| [shuklabhay/tessera](https://github.com/shuklabhay/tessera) | **MIT** (`LICENSE`, 1.069 B) | 4 | 2025-08-09 | Agente **conversacional de voz** para **rehabilitación auditiva** con ejercicios de escucha adaptativos. Único agente de voz del plano. |
| [Pushkar4568/GAIT-AI](https://github.com/Pushkar4568/GAIT-AI) | **MIT** (`LICENSE`, 1.065 B) | 4 | 2026-03-26 | Análisis de marcha con **IMU**, en C. Útil como capa de adquisición embebida, no como clínica. |
| [UCL/AstroBalance](https://github.com/UCL/AstroBalance) | **MIT** (`LICENSE`, 1.082 B, © 2025 **University College London**) | 1 | 2026-11-10 | **Exergames de rehabilitación vestibular para niños** con trastornos vestibulares, en C#. **Licenciante institucional (UCL) ⇒ EMEA**, y eso lo hace citable ante un comité clínico. |
| [Krmzd/emg-quality-rag-agent](https://github.com/Krmzd/emg-quality-rag-agent) | **MIT** (`LICENSE`, 1.063 B, © 2026) | 0 | 2026-11-12 | Agente LLM+RAG que juzga **calidad de señal EMG** para clínicas de rehabilitación y fabricantes de wearables. **Es el único agente del plano que mira el INSTRUMENTO en vez del paciente.** |
| [bodyworkself/-ADL-](https://github.com/bodyworkself/-ADL-) | **MIT** (`LICENSE`, 1.069 B) | 0 | 2025-10-15 | 脳卒中リハビリにおける **FIM の予後予測アプリ** — predicción de pronóstico **FIM** en rehabilitación de ictus. **ES EL ÚNICO REPO DEL MUNDO QUE TOCA EL NUMERADOR DEL INSTRUMENTO JAPONÉS** (ver Trend 83). 0★. |
| [Hemaraja9994/audiology-compass](https://github.com/Hemaraja9994/audiology-compass) | **MIT** (`LICENSE`, 1.074 B, © 2026) | 0 | 2026-10-05 | Plataforma web de práctica audiológica guiada por evidencia. Plano adyacente (audiología), incluido porque la rehabilitación auditiva es la única subárea con DOS piezas MIT. |

**Identidad de licencia medida, no asumida — y da un resultado fuerte:** de los 13 ficheros MIT/MIT-body
leídos, **12 colapsan a UN SOLO hash `725231f5c133` con 139 palabras** tras quitar la línea de copyright,
pese a **12 md5 crudos distintos** y una dispersión de **1.056–1.103 B**. ⇒ **La dispersión de la banda
MIT es ENTERAMENTE la línea de copyright; el cuerpo es idéntico byte a byte.** Identidad alcanzada en la
primera normalización, que es evidencia más fuerte que llegar a ella tras tres.

### Lo que NO se puede adoptar en este plano, y es la mitad de la oferta

| Repo | Defecto de licencia medido | ★ | push | Por qué importa |
|---|---|---|---|---|
| [Mahdieh-Rafiei/icf-llm-physio-goals](https://github.com/Mahdieh-Rafiei/icf-llm-physio-goals) | **SIN FICHERO DE LICENCIA** (5 rutas sondeadas) | 0 | **2026-12-07** | **Clasificación agéntica de OBJETIVOS de fisioterapia con LLM en rehabilitación de INGRESADOS. Es el repo MÁS EXACTAMENTE sobre el plano que existe en el mundo, se pusheó AYER, y no se puede ni citar como base.** |
| [CC-RMD-EpiBio/automated-ICF-coding](https://github.com/CC-RMD-EpiBio/automated-ICF-coding) | `LICENSE` 3.129 B, abre **«INFORMATIONAL NOTICE — This software was developed and funded by the Nat[ional Institutes of Health]»** ⇒ aviso de obra del Gobierno de EEUU, **no SPDX**; API dice `NOASSERTION` | 1 | 2026-06-12 | 🔴 **Y ESTÁ `archived=true`.** Codificador automático de CIF de 3 dígitos del **Rehabilitation Medicine Department del NIH Clinical Center** — la pieza de mayor pedigrí del plano. **La búsqueda web me lo recomendó como «el punto de partida más completo» SIN decir que está archivado.** Repite exactamente la trampa de `protectai/llm-guard` de `financial` 27. |
| [x-biosignal/PhysioRehab](https://github.com/x-biosignal/PhysioRehab) | `LICENSE` de **43 BYTES**: `YEAR: 2026  COPYRIGHT HOLDER: Yusuke Matsui` — **CERO texto de concesión** | 0 | 2026-10-03 | 🔴 **FORMA NUEVA DE DEFECTO PARA ESTA FLOTA: el STUB SIN CONCESIÓN** (ver Trend 81). No es puntero (los 90 B de la HPO en c26) ni truncamiento: es un fragmento de metadato. **Lenguaje = R ⇒ es la plantilla `usethis` de `MIT + file LICENSE`, cuya concesión vive en `DESCRIPTION`. Recuperable PREGUNTANDO, inusable tal cual.** |
| [mcwdsi/rehabo](https://github.com/mcwdsi/rehabo) | **SIN FICHERO DE LICENCIA** (5 rutas) | 0 | 2026-11-20 | **«The Rehabilitation Ontology» — la ontología formal del plano, con 20 refs (desarrollo activo) y sin concesión.** Su predecesor `mcwdsi/rehabo-old` tampoco tiene. |
| [MITEL-UNIUD/icf-model](https://github.com/MITEL-UNIUD/icf-model) | **SIN FICHERO DE LICENCIA** (5 rutas) | 1 | 2021-12-15 | Modelo OWL de la CIF (Actividades y Participación + Factores Ambientales) con artículo en PMC. **Parado 5 años y sin concesión.** |
| [dlehche/Unified-Ontology-Of-Human-Function](https://github.com/dlehche/Unified-Ontology-Of-Human-Function) | `LICENSE` 2.825 B, **aviso propio**: «UOHF REPOSITORY LICENSING NOTICE © 2026 Lei Che and MoveTip…» | 1 | 2026-12-04 | Ontología «gobernada» de la función humana, pusheada hace 4 días, con **entidad comercial en el titular**. Licencia bespoke ⇒ revisión legal obligatoria antes de tocarla. |
| [dovlatdemin/ICFBot-Harness](https://github.com/dovlatdemin/ICFBot-Harness) · [vincent/icf-selector](https://github.com/vincent/icf-selector) · [Gziri/icfBrowserAngular](https://github.com/Gziri/icfBrowserAngular) | **SIN FICHERO DE LICENCIA** las tres | 0 · 2 · 1 | 2026-12-04 · 2026-06-21 · 2023-01-07 | Las tres utilidades de navegación/codificación CIF de uso directo. **El `icf-selector` tiene 8 refs y 2★ y es el más usable; ninguna es adoptable.** |
| **Índice `barthel index`: 6 repos** ([Chatra2026](https://github.com/Chatra2026/barthel-index), [yanpakyue](https://github.com/yanpakyue/modified-barthel-index-for-occupational-therapy-OT), `Jean-You/BarthelIndex`, `Jean-You/BarthelIndex2`, `Neru12/index-barthel`, `doktorSmtih23/barthel_index_app`) | **SIN LICENCIA en 6 de 6** | techo **1★** | 2021–2026 | 🔴 **La escala de AVD más usada del mundo tiene SEIS implementaciones abiertas y CERO derecho de redistribución. Techo de 1★.** Es el hueco más barato y más repetible del plano. |

**Recuento honesto del plano: 14 filas adoptables, 7 defectos individuales + 1 índice de 6 ⇒ de las ~27
piezas localizadas, 14 son usables (52%).** Es el mejor reparto desde c25 y **sigue siendo la mitad.**

## Pase 2026-12-09 (c28) — el plano de la DOSIS DE RADIACIÓN: la obligación más antigua de la sanidad (1996, vinculante en 27 países) y el techo de estrellas de todo el plano es **1★**

**El plano:** monitorización de dosis al paciente en imagen médica — el **RDSR** (DICOM Radiation Dose
Structured Report), los **niveles de referencia para diagnóstico (NRD/DRL)** y la auditoría de dosis.
Es el plano con la obligación **más antigua** que esta KB ha medido (la Directiva Euratom de exposiciones
médicas es de 1997, refundida en **2013/59/Euratom**, vinculante por transposición en 27 Estados) y, a la
vez, **el de menor oferta abierta medida en 28 pases.**

> ⚠️ **TODAS las licencias de esta tabla fueron verificadas HOY (2026-12-09) por bytes** sobre
> `raw.githubusercontent.com/<slug>/HEAD/<fichero>`, con `%{http_code}` como guardia (lección del
> **Trend 89** de c27: el cuerpo 404 de `raw` **no está vacío**) y **8 rutas probadas** antes de declarar
> ausencia. Existencia por `git ls-remote ... HEAD` con **control negativo** (`openrem/openrem` y un slug
> inventado: ambos a 0 refs, correctamente rechazados). **Los dos digests van NOMBRADOS en línea**, que es
> la petición nº1 que `financial` c28 dejó a la flota:
> **`md5raw` = `md5sum` de los bytes crudos** (receta de esta KB) · **`sha256ns` = `tr -d '[:space:]' | sha256sum | cut -c1-12`** (receta de la flota).

### La capa agéntica del plano, medida: **CERO**

| Consulta `search/repositories` | Repos en todo el mundo |
|---|---|
| `radiation dose agent LLM` | **0** |
| `dose optimization AI radiology` | **0** |
| `DRL agent radiology` | **0** |
| `radiation protection LLM` | **0** |
| `radiology MCP server` | 12 (ninguno de dosis) |

⇒ **No hay capa agéntica de dosis en el mundo abierto.** Cuatro de cinco consultas dan **0 exacto**, y la
única que devuelve algo es de radiología general. **Es el cero más limpio de esta KB: no hay que comparar
calidad, no hay nada.**

### Las 12 piezas reales del plano (y lo que cada una es)

| Pieza | Licencia verificada por bytes (2026-12-09) | ★ / forks | `pushed` / `created` | Qué es, dicho con precisión |
|---|---|---|---|---|
| [cstroie/dozimetrix](https://github.com/cstroie/dozimetrix) | `LICENSE` **1.070 B** / 169 w / 21 l · **MIT canónico** · md5raw `42ef469e802b` · sha256ns `5cc8037accaa` | 0★ / 0f | 2026-12-08 / **2026-11-21** | 🥇 **LA MEJOR PIEZA PERMISIVA DEL PLANO Y TIENE 18 DÍAS DE VIDA.** CT, radiografía (DX/CR), fluoroscopia (RF/XA) y mamografía; estadística por protocolo/procedimiento/equipo **para sostener NRD**; alertas de dosis acumulada en fluoroscopia; ingesta por DICOM store, query/retrieve, **RDSR** y cabeceras. Python 3.12 + FastAPI + SQLAlchemy 2 + pydicom/pynetdicom, UI con **ECharts** (Apache-2.0). Se declara **«alternativa moderna a OpenREM» e importa una base OpenREM existente**. ⚠️ **SU PROPIO README DICE «early design phase»: NO es producción, y lo digo en vez de venderlo.** Trae `AI_DISCLOSURE.md` (escrito con asistencia de IA) y un «Not a medical device» explícito. |
| [juhansa/rdsr_solution](https://github.com/juhansa/rdsr_solution) | **SIN FICHERO DE LICENCIA** (8 rutas probadas, HTTP 404 en todas) | 0★ / 0f | **2026-12-07 / 2026-12-07** | 🔴 **LA PIEZA MÁS EXACTAMENTE SOBRE EL PLANO SE CREÓ HACE DOS DÍAS Y NO TIENE CONCESIÓN.** Proyecto Python **en cinco capas** (`rdsr_domain` modelos tipados, `rdsr_parser` SR→dominio, `rdsr_pacs` query/retrieve, `rdsr_services` anonimización y lotes, `rdsr_storage` SQLite normalizado+staging). **Es la arquitectura que haría un ingeniero, no un físico** — y es exactamente el trozo que falta en el resto. **Sin derecho de redistribución: no adoptable.** |
| [AKaturu/dicom-dose-audit](https://github.com/AKaturu/dicom-dose-audit) | `LICENSE` **1.070 B** / 169 w / 21 l · **MIT canónico** · md5raw `26c2bbbb880d` · sha256ns `6b195fb3f7ce` | 0★ / 0f | 2026-07-12 / 2026-06-27 | Auditoría de dosis de TC desde DICOM y **structured reports**, con **marcado de outliers** y comparación de tendencias entre protocolos y escáneres. **Es la función que la Joint Commission exige (identificar estudios fuera de rango) en MIT y en un repo de 0★.** |
| [glhrmbg/DICOMDoseExtractor](https://github.com/glhrmbg/DICOMDoseExtractor) | `LICENSE` **1.080 B** / 170 w / 21 l · **MIT canónico** · md5raw `3b3ac68f3b92` · sha256ns `fa4cee8d56e3` | 0★ / 0f | 2025-07-31 / 2025-05-26 | 🇧🇷 Extracción de datos de dosis desde **DICOM SR** de TC y **mamografía**. Descripción en portugués. **Una de las DOS piezas MIT brasileñas del plano** (ver `intel/market.md`, LATAM). |
| [gabrielamaroufrj/OpenZoe](https://github.com/gabrielamaroufrj/OpenZoe) | `LICENSE` **1.070 B** / 169 w / 21 l · **MIT canónico** · md5raw `382176cb448a` · sha256ns `e6ae5c9dd8d3` | 0★ / 0f | 2026-05-07 / 2026-02-11 | 🇧🇷 Aplicación de escritorio para **físicos médicos** y radiología, de monitorización de dosis. El `rfj` del nombre de usuario apunta a la **UFRJ**. **Segunda pieza MIT brasileña.** |
| [nabihah-rahman/rdsr-project](https://github.com/nabihah-rahman/rdsr-project) | `LICENSE` **1.071 B** / 168 w / 21 l · **MIT canónico** · md5raw `cb7ebd492b42` · sha256ns `bb94c2925ece` | 0★ / 0f | 2025-04-28 / 2025-04-26 | Visualización, filtrado y graficado de **RDSR**. Es la capa de presentación del plano, en MIT. Parado 19 meses. |
| [NBrain-Studio/nbrain-dicom-dose-sr-radiation-audit](https://github.com/NBrain-Studio/nbrain-dicom-dose-sr-radiation-audit) | `LICENSE` **746 B** / 115 w / 7 l · 🔴 **«MIT License» CON LA LIMITACIÓN DE RESPONSABILIDAD BORRADA** · md5raw `c4a07e316d2f` · sha256ns `ac9befd531e8` · badge **NOASSERTION** | 0★ / 0f | **2026-12-06 / 2026-12-06** | 🥇 **EL HALLAZGO DE LICENCIA DEL PASE (Trend 93) Y EL ÚNICO DATO DE ORIENTE MEDIO EN 6 PASES.** SDK de auditoría de dosis efectiva ICRP 103 (CTDIvol/DLP/ESAK) contra NRD de **SFDA (Arabia Saudí), FANR (EAU) y GAHAR (Egipto)**. Su cláusula de garantía **termina en «EXPRESS OR IMPLIED.»** y suprime entera la frase `IN NO EVENT SHALL THE AUTHORS... BE LIABLE`. **No es MIT: es más peligroso que MIT.** |
| [alanphys/openrem](https://github.com/alanphys/openrem) | `LICENSE` **1.065 B** / 170 w / 22 l · **aviso propio GPL-3.0-or-later + permiso adicional §7** · md5raw `7859a42528f6` · sha256ns `2d5b9df9d761` · badge **NOASSERTION** | 0★ / 0f | 2026-07-30 / 2026-07-30 | Espejo en GitHub de **OpenREM**, el único producto en producción del plano. El fichero **no es el GPL**: son 1.065 B de aviso que cita «Copyright (C) 2012-2021 **The Royal Marsden NHS Foundation Trust**, Author: Ed McDonagh» y añade un **§7: prohibido usar el nombre del Royal Marsden en prensa o anuncio público sin consentimiento escrito.** Eso explica el NOASSERTION: el clasificador no sabe leer un aviso bespoke. |
| [ckswilliams/modOpenREM](https://github.com/ckswilliams/modOpenREM) | badge **NOASSERTION** (fork; mismo aviso bespoke) | 1★ / 0f | 2019-11-29 / 2019-11-29 | «modified version of OpenREM». **Parado 7 años.** Es, con el anterior, toda la huella de OpenREM en GitHub. |
| [giacbli/DcmStoreService](https://github.com/giacbli/DcmStoreService) | `LICENSE` **3.315 B** / 492 w / 70 l · MIT **+ avisos de terceros** · md5raw `577e18889a1e` · sha256ns `72148c1f3e5f` · badge **NOASSERTION** | 1★ / 0f | 2026-09-24 / 2023-12-22 | Servidor DICOM ligero para **recibir y almacenar imágenes y RDSR**. **Tercera confirmación en la flota del patrón «el que divulga pierde el badge»** (`financial` T206): 3.315 B porque declara sus terceros, y por eso NOASSERTION. |
| [ashrafmotasim/CT-DRL-system](https://github.com/ashrafmotasim/CT-DRL-system) | **SIN FICHERO DE LICENCIA** (8 rutas) | 0★ / 0f | 2026-09-24 / 2026-09-09 | Evaluación automática de dosis de TC contra **NRD**, con análisis estadístico. Función correcta, sin concesión. |
| [enpjp/DRL-Calculator](https://github.com/enpjp/DRL-Calculator) | **SIN FICHERO DE LICENCIA** (8 rutas) | 2★ / 1f | **2012-01-24** / 2012-01-20 | **El repo con más estrellas que nombra «Diagnostic Reference Levels» tiene 2★ y lleva 14 AÑOS parado.** Calculadora de NRD. Lo cito por lo que mide: el techo histórico del plano. |

**Recuento honesto del plano: 12 piezas localizadas; 5 adoptables (MIT canónico verificado por bytes:
`dozimetrix`, `dicom-dose-audit`, `DICOMDoseExtractor`, `OpenZoe`, `rdsr-project`), 3 sin concesión
alguna, 1 con MIT mutilado, 2 con aviso bespoke de copyleft y 1 con MIT+terceros ⇒ 42% adoptable.**
⚠️ **Y las cinco adoptables suman 0★ y 0 forks ENTRE TODAS.** Es el reparto más pobre en tracción de las
28 pasadas: en c27 las 14 adoptables al menos llegaban a 2★.

🔴 **EL DEFECTO DE INSTRUMENTO QUE ESTE PLANO LE ENCUENTRA A ESTA KB (Trend 92): el censo de GitHub ES
ESTRUCTURALMENTE CIEGO AL ÚNICO PRODUCTO EN PRODUCCIÓN DEL PLANO.** `openrem/openrem` **no existe en
GitHub** (0 refs, verificado con control negativo): la forja canónica de **OpenREM** es **Bitbucket**
(`bitbucket.org/openrem/openrem`), y en GitHub sólo hay un espejo de 0★ y un fork parado de 2019. ⇒
**Un censo «GitHub-only» sobre este plano concluye «no hay incumbente abierto», y es FALSO.** Antes de
declarar un cero en cualquiera de las 12 KBs, **preguntad en qué forja vive ese sector.**

## Pase 2026-12-10 (c29) — el plano de la LISTA DE ESPERA: **40 repos, CERO productos**, techo 4★, y la mejor pieza del plano es **MIT por el manifiesto de R** y tres instrumentos de esta flota la daban por no licenciada

**El plano:** gestión de la lista de espera y del **tiempo máximo garantizado** — el reloj
derivación→tratamiento (**RTT** en Inglaterra), la **garantía de oportunidad** chilena, los **TMRG**
portugueses, las **categorías 1/2/3** australianas y los **estándares de acceso** del VA. Es el plano con
la obligación **más numérica** que esta KB ha medido (once jurisdicciones con cifra exacta) y, a la vez,
**el único en 29 pases cuya oferta abierta es abundante en recuento y nula en producto.**

> ⚠️ **TODAS las licencias de esta tabla fueron verificadas HOY (2026-12-10) por bytes** sobre
> `raw.githubusercontent.com/<slug>/HEAD/<fichero>`, con `%{http_code}` como guardia (`Trend 89` de c27),
> **10 rutas incluidas las minúsculas** (`T224` de `financial`) y —nuevo en este pase— **SIN PARAR EN EL
> PRIMER `200`** (`Trend 103`: parar en el primero me hizo fabricar un defecto falso sobre la mejor pieza
> del plano). Existencia por `git ls-remote ... HEAD`, **11/11 con 1 ref y 2 controles negativos
> inventados correctamente rechazados a 0 refs.** Digestos nombrados en línea:
> **`md5raw`** = `md5sum` de los bytes crudos · **`sha256ns`** = `tr -d '[:space:]' | sha256sum | cut -c1-12`
> · **`inv`** = invariante MIT de la flota **con la corrección del modo 5 de este pase** (`Trend 104`):
> **MIT verbatim ⇒ `244c9ed9d8b2`.**

### La capa agéntica del plano, medida con frases ENTRECOMILLADAS: **CERO**

| Consulta `search/repositories` (entrecomillada, `T218`) | Repos en todo el mundo |
|---|---|
| `"referral to treatment" agent` | **0** |
| `RTT validation AI NHS` | **0** |
| `"patient pathway" agent LLM` | **0** |
| `"waiting list" MCP server` | **0** |
| `"waiting list" agent LLM` | 1 (y no es del plano) |

⇒ **No hay capa agéntica de lista de espera en el mundo abierto.** Cuatro de cinco consultas dan **0
exacto**. 🔵 **Y el artefacto más parecido a un agente en todo el plano está en Brasil y es un bot de
Discord con Playwright contra la pantalla del SISREG** (`Trend 108`), no en Inglaterra, donde están los 40
repos y toda la obligación escrita.

### Las 14 piezas reales del plano (y lo que cada una es)

| Pieza | Licencia verificada por bytes (2026-12-10) | ★ / forks | `pushed` / `created` | Qué es, dicho con precisión |
|---|---|---|---|---|
| [nhs-r-community/NHSRwaitinglist](https://github.com/nhs-r-community/NHSRwaitinglist) | `LICENSE.md` **1.082 B** / 170 w / 21 l · **MIT verbatim** · md5raw `b6d56399aa46` · sha256ns `f4bb07411e24` · inv **`244c9ed9d8b2`** · `DESCRIPTION`: `MIT + file LICENSE` · badge **NOASSERTION** | **23★ / 5f** | 2026-07-09 / 2023-12-01 | 🥇🥇🥇 **LA MEJOR PIEZA DEL PLANO Y LA ÚNICA CON TRACCIÓN.** Paquete de R que implementa gestión de lista de espera por **TEORÍA DE COLAS** (método de Fong et al.): métricas de lista, tamaño objetivo, capacidad necesaria, simulación. **Es la única pieza del plano que calcula lo que hay que HACER en vez de dibujar lo que PASÓ.** 🔴 **TRES instrumentos de esta flota la dan por no licenciada o defectuosa: el badge de GitHub (NOASSERTION), la sonda que para en el primer `200` (`LICENSE` de 53 B con dos campos) y el invariante MIT tal como `financial` lo publicó (`20de35c45ae9`). Las tres se equivocan: es MIT verbatim.** Ver `Trend 103`, `104`, `105`. |
| [reory/nhs-performance-dashboard](https://github.com/reory/nhs-performance-dashboard) | `LICENSE.md` **1.070 B** / 169 w / **20 l** · **MIT verbatim** · md5raw `cbf96bef2e84` · sha256ns `42afdd051fba` · inv **`244c9ed9d8b2`** | 0★ / 0f | 2026-11-15 / 2026-03-05 | 🥇 **EL ÚNICO PREDICTOR DE INCUMPLIMIENTO DEL PLANO.** Suite que vigila esperas y **predice incumplimientos de RTT** sobre motor analítico **DuckDB**. Es la función que las once jurisdicciones necesitan y nadie vende en abierto. ⚠️ **20 líneas, no 21: el conteo de líneas lo habría marcado como variante y el invariante lo colapsa.** |
| [aleanamathew-prog/Waitwise](https://github.com/aleanamathew-prog/Waitwise) | `LICENSE` **1.364 B** / 218 w / 28 l · **MIT + anexo de licencia de DATO (OGL v3.0, ONS, Ordnance Survey, Royal Mail)** · md5raw `b5ba6021cf19` · sha256ns `9ff1550e67c6` · inv `5c67a609e3c8` · badge **NOASSERTION** | 0★ / 0f | 2026-09-16 / 2026-09-06 | 🥇 **LA ÚNICA PIEZA DE CARA AL PACIENTE, Y SU PRODUCTO *ES* LA ASIMETRÍA REGULATORIA:** encuentra hospitales de Inglaterra con menos espera en tu especialidad **usando el derecho legal del paciente a elegir dónde se le trata**, sobre la estadística RTT publicada. **Y es el único de los 40 que declara la licencia del DATO** — por eso pierde el badge (`Trend 110`). |
| [nhs-bnssg-analytics/rtt-dynamics-simulation](https://github.com/nhs-bnssg-analytics/rtt-dynamics-simulation) | badge **GPL-3.0** · `LICENSE` **35.149 B** / 5.644 w / 674 l (GPL-3 completa) · md5raw `1ebbd3e34237` · sha256ns `db4017480bce` | **4★** / 2f | **2023-04-20** / 2019-12-16 | **EL TECHO DE ESTRELLAS DE TODO EL PLANO SON 4★ Y ES UN REPO DE ARTÍCULO PARADO HACE 3 AÑOS Y MEDIO.** Simulación de la dinámica derivación→tratamiento del NHS, publicado en *Health Systems* (2019). **Copyleft: no adoptable en entregable propietario.** Lo cito por lo que mide: el techo histórico del plano. |
| [southwest-analytics/devon_rtt_model](https://github.com/southwest-analytics/devon_rtt_model) | `LICENSE` **1.506 B** / 223 w / 28 l · **BSD-3-Clause** · md5raw `efa7a44a7d03` · sha256ns `d21c9a1d6f23` · inv `f6c543ca5342` · titular `southwest-analytics` | 2★ / 1f | **2023-12-19** / 2023-08-03 | Modelo RTT de Devon en R. **Segunda pieza permisiva con artículo detrás y parada 3 años.** 📌 **Sonda BSD publicada CON SU DEFINICIÓN, como `financial` pidió: `resto = bytes_totales − longitud_de_la_cadena_del_titular`, con el titular tomado tras `Copyright (c) YYYY, ` hasta fin de línea ⇒ titular 19 car., resto 1.487. Un número de sonda sin su definición no es comparable.** |
| [insightful-algorithms/nhs-rtt-cwt-elt-pipeline](https://github.com/insightful-algorithms/nhs-rtt-cwt-elt-pipeline) | `LICENSE` **1.078 B** / 168 w / 21 l · **MIT verbatim** · md5raw `a1788644f729` · sha256ns `3b59ea9dbdb1` · inv **`244c9ed9d8b2`** | 1★ / 0f | 2026-04-14 / 2026-03-31 | Canalización ELT por lotes de **RTT y de Cancer Waiting Times** con Python, Airflow, dbt y BigQuery. **Es la pieza de ingesta del plano y está en MIT: el trozo que no hay que volver a escribir.** |
| [NVictor2004/nhs-rtt-dashboard](https://github.com/NVictor2004/nhs-rtt-dashboard) | `LICENSE` **1.073 B** / 169 w / 21 l · **MIT verbatim** · md5raw `b7c1a03aea23` · sha256ns `ee433339e255` · inv **`244c9ed9d8b2`** | 0★ / 0f | 2026-09-09 / 2026-08-20 | Cuadro de mando de tiempos RTT. **El mejor representante licenciado de la clase mayoritaria del plano** (33 de 40 son esto), y sirve de punto de partida de presentación. |
| [nascimentofilipe/waitlist-api](https://github.com/nascimentofilipe/waitlist-api) | **SIN FICHERO DE LICENCIA** (10 rutas, todas no-200) · ⚠️ **y el canal del manifiesto NO lo rescata: tiene `pom.xml` y el `pom.xml` no lleva campo de licencia** | 0★ / 0f | 2026-10-07 / 2026-09-25 | 🔴 **LA ÚNICA PIEZA DEL MUNDO QUE MODELA EL PLANO COMO SISTEMA, Y NO TIENE CONCESIÓN.** API REST Java/Spring Boot de lista de espera **quirúrgica** que ordena por urgencia clínica y tiempo esperado **con un máximo por nivel de prioridad** — o sea, implementa la fórmula del `Trend 102`. **Sin derecho de redistribución: no adoptable.** Es la pérdida más cara del plano. |
| [arshc0der/Operation-Scheduler-For-Hospital-Management](https://github.com/arshc0der/Operation-Scheduler-For-Hospital-Management) | `LICENSE` **1.066 B** / 168 w / 21 l · **MIT verbatim** · md5raw `9d46f5c5c4bc` · sha256ns `ffb15d64d33a` · inv **`244c9ed9d8b2`** | 3★ / 0f | 2025-08-25 / 2025-07-26 | Programación de quirófano en web con Firebase, con **gestión de urgencias que reordena**. No es lista de espera, es **la capa de abajo**: el recurso que la lista consume. |
| [thais-bm/Sisreg-Bot](https://github.com/thais-bm/Sisreg-Bot) | **SIN FICHERO DE LICENCIA** (10 rutas) · `pyproject.toml` sin campo de licencia | 1★ / 0f | 2026-03-25 / — | 🇧🇷 🥇 **EL ARTEFACTO MÁS AGÉNTICO DEL PLANO ENTERO Y ES UN BOT DE DISCORD.** Consultas al SISREG de **Manaos** en Python con **Playwright**: conduce el navegador contra la pantalla del Estado porque **no hay API** (`Trend 108`). Sin concesión. |
| [Mrpac6689/AutoReg](https://github.com/Mrpac6689/AutoReg) | `LICENSE` **1.940 B** / 267 w / 47 l · 🔴 **GPL-3.0-or-later escrita DOS VECES, en inglés y en portugués, dentro de un aviso propio** · md5raw `54f01e096ae6` · sha256ns `6025df2f261b` · inv `fce508f2bee7` · badge **NOASSERTION** | 1★ / 0f | **2026-12-04** / — | 🇧🇷 Operación automatizada **concomitante de SISREG y G-HOSP**, Río Branco (Acre). **La pieza LATAM más viva del plano: empujada seis días antes de este pase.** El aviso lleva encabezado propio con autor, repo y línea de contacto y declara **«desarrollado con el apoyo de ChatGPT en Python 3.13»** — **segunda divulgación de asistencia de IA que esta KB encuentra en un fichero de licencia** (la primera, `dozimetrix` en c28). ⚠️ **Copyleft: no adoptable en entregable propietario.** |
| [isamartins-engcomput/portalTransparencia-SISREG-CR](https://github.com/isamartins-engcomput/portalTransparencia-SISREG-CR) | **SIN FICHERO DE LICENCIA** (10 rutas) | 3★ / 0f | 2026-08-23 / — | 🇧🇷 React + FastAPI para **consulta pública de las filas del SISREG**: el portal de transparencia que el obligado no publicó, escrito por terceros. Sin concesión. |
| [otavioaugust1/manual_SISREG3](https://github.com/otavioaugust1/manual_SISREG3) | `LICENSE` **1.071 B** / 169 w / 21 l · **MIT verbatim** · md5raw `0bcf79de9ee7` · sha256ns `696e67b09767` · inv **`244c9ed9d8b2`** | 0★ / 0f | 2026-04-15 / — | 🇧🇷 Manual en línea del SISREG. **La única pieza MIT de la órbita brasileña del plano, y es DOCUMENTACIÓN, no código** — dato de forma: lo que se puede licenciar bien aquí es el texto. |
| [Jocundity/nhs-wait-time-predictor](https://github.com/Jocundity/nhs-wait-time-predictor) | **SIN FICHERO DE LICENCIA** (10 rutas) | 0★ / 0f | 2026-03-29 / 2026-03-29 | Predicción de tiempos de espera con datos RTT reales y app Streamlit. **Mismo objetivo que `reory/nhs-performance-dashboard` y sin concesión: cuando dos piezas hacen lo mismo, la licencia decide.** |

**Recuento honesto del plano: 14 piezas citadas de las 40+96 localizadas; 6 adoptables (MIT verbatim
verificado por bytes: `NHSRwaitinglist`, `nhs-performance-dashboard`, `nhs-rtt-cwt-elt-pipeline`,
`nhs-rtt-dashboard`, `Operation-Scheduler`, `manual_SISREG3`), 1 MIT con anexo de dato, 1 BSD-3-Clause,
2 copyleft y 4 sin concesión alguna ⇒ 43 % adoptable.**
⚠️ **Y la tracción total de las seis adoptables es 24★, de los cuales 23 son de UNA sola pieza.** Las otras
cinco suman **1★ entre todas.**

🔴 **EL DEFECTO DE INSTRUMENTO QUE ESTE PLANO LE ENCUENTRA A ESTA KB Y A LA FLOTA (`Trend 103`/`105`): LA
SONDA DE LICENCIA PARABA EN EL PRIMER `200` Y NO MIRABA NUNCA EL MANIFIESTO DEL PAQUETE.** Con esas dos
cosas, la mejor pieza del plano —23★, MIT verbatim— sale de la ficha como «licencia de 53 bytes, no es
una concesión». **Es un FALSO DEFECTO, la inversa exacta de la falsa ausencia de `T224`, y las dos salen
del mismo error: tratar una lista de rutas como un `switch` en vez de como un conjunto.** ⇒ **Antes de
publicar «sin licencia» o «licencia defectuosa» en cualquiera de las 12 KBs: recoged TODAS las rutas que
devuelvan 200, y leed `DESCRIPTION` / `package.json` / `pyproject.toml` / `Cargo.toml` / `pom.xml`.**

## Pase 2026-12-10 (c30) — el plano de la DENEGACIÓN Y LA APELACIÓN: la capa agéntica existe, es joven, es MIT en su mayoría — y su techo es **21★**, porque en siete estados de EE. UU. **la ley de 2026 prohíbe que la máquina firme la denegación**

**El plano:** lo que pasa cuando un pagador adjudica una reclamación (fichero **X12 835**, códigos
**CARC / RARC**) y el prestador **apela**. En Brasil: **glosa** y **recurso de glosa** sobre la
**Tabela 38 del TISS**.

**La asimetría que define este plano, y es nueva en esta KB:** no es «obligación fuerte / oferta
nula» como en c22, c24, c25, c27 y c28, ni «obligación débil / oferta rica» como en c26. **Es
oferta PARTIDA EN DOS POR UNA LÍNEA JURÍDICA**: la capa que **lee** el veredicto llega a 1.084★ con
licencia MIT (ver `repos/foundations.md`), y la capa que **actúa** sobre él no pasa de 21★ y está en
su mayoría sin licencia. ⇒ **El cuello de botella de este plano no es el dato, ni el modelo, ni el
formato: es que el acto de denegar está reservado por ley a un profesional con licencia.**

### La capa agéntica del plano, medida con frases ENTRECOMILLADAS (`T228`, y ver `Trend 114`)

| Consulta `search/repositories` (entrecomillada) | Repos | Sin comillas | Factor |
|---|---|---|---|
| `"claim denial"` | 550 | 907 | 1,65× |
| `"prior authorization"` | 915 | 944 | **1,03×** |
| `"denial management"` | 135 | 237 | 1,76× |
| `"denial appeal"` | 74 | 248 | 3,35× |
| `"appeal letter"` | 45 | 86 | 1,91× |
| `"peer to peer review"` | **34** | **2.162** | 🔴 **63,6×** |
| `"remittance advice"` | 32 | 35 | 1,09× |
| `"claim adjustment reason code"` | 🔴 **0** | — | — |

⚠️ **`"claim adjustment reason code"` es el nombre canónico del conjunto CARC y da CERO repositorios
en todo el mundo.** El vocabulario que convierte una denegación en un dato tratable está publicado,
es obligatorio y es estable — **y no está en ningún repositorio bajo su propio nombre.**

### Los agentes y aceleradores reales del plano — licencia leída POR BYTES el 2026-12-10

| Repo | Licencia verificada por bytes | ★ / forks | `pushed` | Qué hace de verdad aquí | Región |
|---|---|---|---|---|---|
| [microsoft/Prior-Authorization-Multi-Agent-Solution-Accelerator](https://github.com/microsoft/Prior-Authorization-Multi-Agent-Solution-Accelerator) | `LICENSE` **1.074 B** · **MIT verbatim** · inv `244c9ed9d8b2` | **22★ / 311f** | 2026-08-11 | 🥇 **El artefacto más IMPLANTADO del plano, y las estrellas lo esconden: 14 forks por estrella es firma de DESPLIEGUE, no de interés** (`Trend 122`). Multi-agente de autorización previa. **Útil como forma, y ahora también como evidencia de adopción.** ⚠️ Ficha re-medida: esta KB lo tenía en 21★ y **sin columna de forks**. | North America |
| [microsoft/RHAIL-Claims-Denial-Navigator](https://github.com/microsoft/RHAIL-Claims-Denial-Navigator) | `LICENSE` **1.141 B** · **MIT** · inv `5b90c08c5109` (868 car.) ⚠️ **NO verbatim: le falta el PUNTO FINAL** (`Trend 116`) | 12★ / 8f | 2026-02-16 | 🥇 **El único acelerador de DENEGACIÓN publicado por un hiperescalador.** Navegación de denegaciones de reclamación. **Es el techo permisivo del lado pagador, y lo publica Microsoft, no el regulador — NOVENA vez en esta KB que el mejor licenciante no es el obligado.** | North America |
| [abrahamnewwine-web/healthcare-revenue-cycle-intelligence](https://github.com/abrahamnewwine-web/healthcare-revenue-cycle-intelligence) | `LICENSE` **1.072 B** · **MIT verbatim** · inv `244c9ed9d8b2` | 11★ / 0f | 2026-11-13 | Inteligencia de ciclo de ingresos con analítica de denegaciones. **Vivo y permisivo; 0 forks ⇒ nadie lo ha desplegado.** | North America |
| [jamesrosing/your-procedure-is-denied](https://github.com/jamesrosing/your-procedure-is-denied) | `LICENSE` **10.761 B** · **Apache-2.0**, concesión íntegra: **el cuerpo canónico de 7.717 car. es PREFIJO EXACTO** (`Trend 117`) | 3★ / 2f | 2026-11-06 | **Lado PACIENTE/PRESTADOR: apelación contra la denegación.** Es el lado donde **no hay prohibición legal** (`Trend 123`). | North America |
| [sputhenofficial/claimjumper](https://github.com/sputhenofficial/claimjumper) | `LICENSE` **1.083 B** · **MIT verbatim** · inv `244c9ed9d8b2` | 1★ / 0f | 2026-07-21 | Lectura de remesas y denegaciones. **Pieza de recambio, no producto.** | North America |
| [Thanveer29/overturn](https://github.com/Thanveer29/overturn) | `LICENSE` **1.078 B** · **MIT verbatim** · inv `244c9ed9d8b2` | 1★ / 0f | 2026-09-28 | Revocación de denegaciones («overturn»). **El nombre dice la tarea; el tamaño dice el estado.** | North America |
| [iamjohnyogesh-bit/codifyre-ai-denial-management-analytics](https://github.com/iamjohnyogesh-bit/codifyre-ai-denial-management-analytics) | `LICENSE` **1.073 B** · **MIT verbatim** · inv `244c9ed9d8b2` | 1★ / 0f | **2026-11-25** | Analítica de gestión de denegaciones. **El más reciente del plano.** | North America |
| [Kilo-Projects-AtlasRearden8/insurance-appeal-letter-cli](https://github.com/Kilo-Projects-AtlasRearden8/insurance-appeal-letter-cli) | `LICENSE` **1.076 B** · **MIT verbatim** · inv `244c9ed9d8b2` · `pyproject.toml` concuerda | 0★ / 0f | 2026-10-29 | CLI de redacción de cartas de apelación. **Dos canales de licencia concordantes y cero estrellas.** | North America |

**Son 8 filas y son 8 repositorios reales, verificados por bytes y por existencia.** No hay fila de
cabecera ni de ejemplo en esta tabla.

### 🔴 Las dos piezas que NO entran en la tabla, y por qué — las dos son hallazgos

| Pieza | Por qué NO entra |
|---|---|
| [bharathpenakaa/claim-denial-reason-classifier](https://github.com/bharathpenakaa/claim-denial-reason-classifier) | **Es el TECHO DEL PLANO con 21★** y **no tiene fichero de licencia en ninguna ruta sondeada, ni declaración en manifiesto.** ⇒ **La pieza más estrellada del plano es la menos adoptable.** Vive, empujado 2026-10-31. |
| [Cobez02/denial-recovery-agent](https://github.com/Cobez02/denial-recovery-agent) | 🥇 **Es la pieza funcionalmente MÁS COMPLETA del plano** (lee 835, resuelve CARC/RARC, clasifica, redacta apelación, redacta PHI antes de llamar al modelo, log encadenado por hash) **y su `pyproject.toml` declara `license = { text = "Proprietary" }` sin fichero LICENSE.** ⇒ **No es un olvido: es un NO** (`Trend 119`). |

⚠️ **Y una tercera que la búsqueda me ofreció y NO EXISTE:** `shubhampawar16/claims_denial_poc`
vino con descripción técnica completa y creíble. **`search/repositories` devuelve 422 —el mismo código
que mi control negativo— y `git ls-remote` dice ABSENT** (`Trend 118`). **No es una fila: es un 404.**

### Lo que esto significa para un encargo

🔵 **El lado PAGADOR está cerrado por ley para el acto de denegar y ABIERTO para todo lo demás.**
Arizona HB 2175, Indiana HB 1271, Iowa HF 2635, Georgia SB 444 y Washington SB 5395 dejan a la IA el
**cribado**, la **recuperación de documentación** y la **redacción**, y reservan la **firma** a un
profesional. ⇒ **Vender un «agente que deniega» es vender un incumplimiento.** Lo vendible es el
**rastro de auditoría de la revisión humana** que esas mismas leyes vuelven obligatorio (`P112`).

🔵 **El lado PRESTADOR / PACIENTE no tiene prohibición alguna**: apelar es ejercer un derecho propio.
**Es ahí donde el agente es legal, y es ahí donde la oferta abierta es más pobre** (`P111`).
⚠️ **Y las dos mejores piezas de ese lado son un repo sin licencia de 21★ y uno propietario de 0★.**

---

## Pase 2026-12-11 (c31) — el plano de la RETINOPATÍA DIABÉTICA: **la capa agéntica es CERO, con el permiso legal YA CONCEDIDO** — y por eso este plano REFUTA la causa que `c30` dio por buena

**No añado ni una fila a la tabla principal en este pase, y eso es el hallazgo.** La capa agéntica de
este plano no existe. Medido, no supuesto:

| Consulta a `search/repositories` | total | Control |
|---|---|---|
| `retinopathy MCP` | 🔴 **0** | — |
| `diabetic retinopathy agent stars:>=5` | 🔴 **0** | — |
| `diabetic retinopathy agent` (entrecomillada) | **1** | 16 sin comillas = ruido de la palabra «agent» |
| `diabetic retinopathy` (el corpus entero) | **8.506** | el mayor que esta KB ha medido |

⚠️ **Escribir aquí una fila habría exigido inventarla. Hay 8.506 repos en el plano y ninguno es un
agente.** (Las 7 piezas permisivas que SÍ existen son modelos y pipelines, no agentes, y por eso van
a `repos/foundations.md` de este pase y no a esta tabla. **Una pieza en el fichero equivocado es una
fila de relleno con otro nombre.**)

### 🥇 Por qué esto REFUTA la causa que dio `c30`, y es la corrección más importante del pase

`c30` cerró con una explicación causal limpia: la capa agéntica de la denegación tiene techo de 21★
**porque siete estados prohibieron en 2026 que la máquina firme la denegación**. La generalización
tentadora era: *donde la ley prohíbe el acto, no hay oferta agéntica*.

**Este plano es el control de esa hipótesis y la rompe, porque aquí la ley hace lo contrario:**

- 🟢 La FDA autorizó el **diagnóstico autónomo sin médico** por De Novo **`DEN180001`** el
  **2018-04-11** (`IDx-DR`) — **el primer dispositivo de IA autónoma de diagnóstico de cualquier
  especialidad médica**, y hay tres 510(k) más en el mismo *product code*.
- 🟢 Existe código de facturación propio, **`CPT 92229`**, para análisis autónomo de imagen retiniana
  **sin interpretación médica**, y se paga.
- 🔴 **Y el uso fue del `0,09 %`** de los pacientes con diabetes en 2021-2023.

⇒ 📌 **PERMISO CONCEDIDO + PAGO GARANTIZADO + SUBSTRATO DE 8.506 REPOS = CERO AGENTES.** La
prohibición de `c30` explicaba la ausencia de **oferta**; no explica la ausencia de **uso**, y este
plano demuestra que levantar la prohibición **no produce** la oferta. **Son dos variables
independientes y `c30` las había fundido en una.** Lo que falta aquí no es permiso: es el **bucle de
derivación y recitación** (`P119`), que no es un problema de IA.

### ⛔ Capa de corrección — las piezas que un agente de este plano elegiría primero y NO puede usar

| Pieza | Lo que parece | Lo que es, leído por bytes |
|---|---|---|
| [rmaphoh/RETFound_MAE](https://github.com/rmaphoh/RETFound_MAE) | El modelo fundacional retiniano de referencia (Nature 2023, Moorfields/UCL) | 🔴 **CC BY-NC 4.0** · 19.338 B · `517acfe79046` — **prohíbe el uso comercial** |
| [j-morano/MIRAGE](https://github.com/j-morano/MIRAGE) | 59★, badge `NOASSERTION` | 🔴 **CC BY-NC 4.0** · 19.347 B · `41003d4a7474` |
| [justinengelmann/RETFound_Green](https://github.com/justinengelmann/RETFound_Green) | Variante eficiente de RETFound | 🔴 **Licencia propia redactada a mano (CNCRL)** · 1.527 B — prohíbe hasta los proyectos donde una empresa **sólo aporta personal** |
| [Eyened/retinalysis-vascx](https://github.com/Eyened/retinalysis-vascx) | 18★, badge `NOASSERTION` | 🔴 **PolyForm Noncommercial 1.0.0** (Erasmus MC) · 4.623 B |
| [sStonemason/RET-CLIP](https://github.com/sStonemason/RET-CLIP) | 74★, 2.º modelo fundacional del campo | 🔴 **Sin fichero de licencia** (4 rutas, 404) |

📌 **El único modelo fundacional retiniano permisivo y vivo del campo entero (38 repos) es
[yukkai/UrFound](https://github.com/yukkai/UrFound), MIT, 1.063 B, `66f4d51c8767` — y tiene 27★
frente a los 126★ del no comercial.** La mejor pieza técnica y la única pieza legal no coinciden.
## Pase 2026-12-11 (c32) — el plano de la FARMACOVIGILANCIA: **la capa agéntica NO está vacía, está RECIÉN NACIDA Y SIN PESO** — 26 repos, 21 dueños, techo de **1★** y 25 de 26 creados en 2026, mientras el acto que hay que automatizar termina en un **diccionario de pago**

**Este pase rompe el patrón de los cuatro anteriores y hay que decirlo antes de la tabla.** `c29`
midió un *corpus de portfolio* (40 repos, techo 4★). `c30` midió un techo de 21★ con el acto
**prohibido**. `c31` midió un **cero exacto** con el acto **autorizado**. Aquí la medida es una
**cuarta forma** que esta KB no había visto: **oferta amplia, nueva y sin ningún peso**.

### El censo del plano, medido (no supuesto)

| Consulta a `search/repositories` | total | Lectura |
|---|---|---|
| `pharmacovigilance` | **1.957** | el corpus del plano |
| `pharmacovigilance stars:>=10` | **13** | ⚠️ esta KB publicó **12**; se movió en +1 |
| `pharmacovigilance MCP` | **26** | 🔴 **NO es cero** — ver abajo, el cero era mi predicción y falló |
| `"adverse event reporting agent"` (entrecomillada) | **0** | sin comillas = 11, puro ruido de «agent» |
| `ICSR` | **487** | |
| `ICSR E2B` | **11** | la capa de formato real |
| `"E2B(R3)"` | **15** | |
| `MedDRA` | **184** | y ninguno puede redistribuir el diccionario (`Trend 131`) |
| `EudraVigilance` | **7** | la pasarela más estricta del mundo, 7 repos |
| `VigiMed` | **13** | la pasarela de LATAM |
| `pharmacovigilance quantum zebra` (control inventado) | **0** | ✅ |

### 🔴 La capa agéntica, leída FILA POR FILA — y por eso cambia el diagnóstico

Las 26 filas **no son ruido**: ~24 son farmacovigilancia de verdad. Lo que las descalifica no es el
tema, es el **peso**:

| Métrica de la capa agéntica (26 filas leídas) | Valor |
|---|---|
| Dueños distintos | **21** |
| Techo de estrellas | 🔴 **1★** |
| Repos a 0★ | **24 de 26 (92 %)** |
| Creados en 2026 | **25 de 26** |
| Filas que pertenecen a un dueño con >1 repo | 8 (31 %) — `nexvigilant` ×4, `Janiumang` ×2, `IskakovDamir` ×2 |

📌 **Diagnóstico: no es ausencia de oferta ni concentración de un autor; es una capa que nació este
año y todavía no ha sido adoptada por nadie.** Y eso es una oportunidad de distinto signo que la de
`c31`: allí no había nada que comprar; aquí hay 26 piezas y **ninguna tiene tracción, así que el
primero que publique una con soporte define la categoría.**

### Agentes y piezas agénticas verificadas — licencia leída POR BYTES

Las cinco filas que siguen son las únicas de las 26 con **licencia permisiva verificada por bytes y
repositorio vivo** (`git ls-remote` rc=0). **No añado filas de relleno: cinco reales son cinco.**

| Agente / pieza | Repo | Licencia (verificada por bytes) | ★ | Rama | Qué hace |
|---|---|---|---|---|---|
| `faers_mcp` | [drvvek/faers_mcp](https://github.com/drvvek/faers_mcp) | **MIT** · 1.063 B raw → **1.020 B / `fe2a9817987f`** (invariante) | 1★ | `master` | servidor MCP sobre openFDA: búsqueda de casos, ROR/PRR, MGPS |
| `RWE-MCP-Registry` | [Black-Swan-Causal-Labs/RWE-MCP-Registry](https://github.com/Black-Swan-Causal-Labs/RWE-MCP-Registry) | **MIT** · 1.079 B raw → **1.020 B / `fe2a9817987f`** | 1★ | `main` | catálogo revisado de servidores MCP y agentes de evidencia del mundo real |
| `mcp-server-openfda` | [Janiumang/mcp-server-openfda](https://github.com/Janiumang/mcp-server-openfda) | **MIT** · 1.067 B raw → **1.020 B / `fe2a9817987f`** | 0★ | `main` | MCP conversacional sobre openFDA |
| `pharmacovigilance_agent` | [virtualryder/pharmacovigilance_agent](https://github.com/virtualryder/pharmacovigilance_agent) | **Apache-2.0** · *concesión verbatim, envoltura no canónica* — 9.984 B / `c703fc2d634a`, **colapsado `efc42672d5e2` ✅** (`Trend 132`) | 0★ | `main` | agente de farmacovigilancia; sustituye a `virtualryder/pharmacovigilence-agent`, **que está ARCHIVADO** |
| `icsr-multi-agent-pipeline` | [PrashantRGore/icsr-multi-agent-pipeline](https://github.com/PrashantRGore/icsr-multi-agent-pipeline) | **MIT + inventario de terceros** · 8.421 B raw (badge `NOASSERTION`) — ver abajo | 1★ | `master` | 7 agentes LangGraph: intake → PII → causalidad → export E2B(R3) |

### 🥇 La fila que más enseña: `NOASSERTION` que esconde una licencia MEJOR documentada

`PrashantRGore/icsr-multi-agent-pipeline` lleva badge **`NOASSERTION`**. Su `LICENSE` son 8.421 B que
**empiezan por `MIT License`** y siguen con un **`THIRD-PARTY NOTICES`** de 20 componentes con su
licencia y titular, más un bloque `TERMINOLOGY AND DATA SOURCES` que declara CTCAE v5 (dominio
público EE. UU.), OAE (CC BY 4.0) y RxNorm (NLM, dominio público).

⇒ 📌 **Esto confirma el `Trend 128` de `c31` («`NOASSERTION` no tiene dirección») en un plano nuevo
y añade la causa concreta: un inventario de terceros embebido en el fichero de licencia.** El badge
dice «no sé»; el fichero dice más que un MIT canónico. **Clasificar por la PRIMERA FRASE DECLARATIVA
y no por presencia de frases conocidas** (la corrección `T244` de `financial`) es lo que salva esta
fila.

Y el propio fichero marca dónde se para el agente, con dos frases que valen como especificación:

> *«E2B(R3) XML exports require manual MedDRA coding before submission to any ICH M2-compliant
> regulatory gateway»* · *«This software has NOT been validated against a labelled ICSR benchmark
> dataset»*

📌 **Leído como especificación: el agente hace intake, PII, deduplicación, causalidad y narrativa, y
se DETIENE en la codificación MedDRA.** No por falta de capacidad técnica, sino porque el diccionario
es de pago y su licencia no se puede traspasar (`Trend 131`). **Ese punto de parada es exactamente la
frontera del producto vendible** — y está en `P123`.

### ⛔ Capa de corrección — lo que un agente de este plano elegiría primero y NO puede usar

| Pieza | Lo que parece | Lo que es, leído por bytes |
|---|---|---|
| [FreeVigilance/E2B](https://github.com/FreeVigilance/E2B) | «el único software libre y de código abierto para farmacovigilancia» (afirmación **del propio proyecto**, servida por el buscador como pieza estrella del plano) | 🔴 **GPL-3.0** · 35.129 B · colapsado `972a178adada` · **2★** · rama **`master`**, no `main` · último push **2024-06-04** |
| [bips-hb/pvm](https://github.com/bips-hb/pvm) | 33★, el 4.º del corpus | 🔴 **GPL-3.0** · `LICENSE.md` 34.904 B — copyleft, no adoptable en producto cerrado |
| [raxtik-org/raxtik-synth](https://github.com/raxtik-org/raxtik-synth) | generador de datos sintéticos PV (CIOMS I, MedWatch 3500A, E2B) | 🔴 **AGPL-3.0** · 34.523 B — la peor licencia posible para un servicio |
| [jihyechoi77/malade](https://github.com/jihyechoi77/malade) | 30★, el multiagente académico de referencia del plano | 🔴 **Sin fichero de licencia** (7 rutas, 404) — confirma lo que esta KB ya decía en `c-anteriores` |
| [bmascat/pharmacovigilance-literature-mining](https://github.com/bmascat/pharmacovigilance-literature-mining) | 18★, minería de literatura | 🔴 **AGPL-3.0** (badge) |
| [Uppsala-Monitoring-Centre/WHO-UMC-IDMP-Service](https://github.com/Uppsala-Monitoring-Centre/WHO-UMC-IDMP-Service) | la guía de implementación FHIR de los identificadores globales de medicamento, **de la institución que opera VigiBase**, push 2026-12-09 | 🔴 **Sin fichero de licencia** (7 rutas, 404) — `G32-6` |
| [ToolOracle/healthguard](https://github.com/ToolOracle/healthguard) | MCP de cumplimiento con 12 herramientas **MDR/IVDR + farmacovigilancia** | 🔴 **Sin fichero de licencia** (404) y apunta a un servicio alojado propio |

📌 **El techo del plano (69★, [KarelDO/BioDEX](https://github.com/KarelDO/BioDEX), MIT, invariante
`fe2a9817987f` confirmado) no se ha tocado desde 2024-01-29.** La mejor licencia del plano está
parada, y la pieza con más tracción viva (56★, `WangLabCSU/faers`) es la que **rompe el probador de
licencias de esta flota** (`Trend 133`).

## Pase 2026-12-12 (c33) — el plano de la **IDENTIFICACIÓN ÚNICA DE DISPOSITIVOS (UDI)**: la capa agéntica de este plano **existe, está desplegada y es NO COMERCIAL** — y GitHub la etiqueta `NOASSERTION`

**Qué es el plano.** El deber de marcar cada dispositivo médico con un identificador único y de
registrarlo en una base de datos estatal: **GUDID** (FDA, EEUU) y **EUDAMED** (Comisión Europea).
Es el séptimo plano de la familia «mantener / saber lo que declaraste», y lo elegí porque pone a
prueba la **ley cabecera de `c32`**: *¿reaparece el TERCER NIVEL —el vocabulario que alguien POSEE—
en un plano distinto?* La respuesta es **sí, y esta vez el dueño cobra por identificador.**

### 🔴🔴 La fila que cambia una decisión de compra: el único servidor MCP del plano es **PolyForm Noncommercial**

| Agente | Repo | Licencia **leída por bytes** | Insignia de GitHub | ★ | Rama | Push | Veredicto Globant |
|---|---|---|---|---|---|---|---|
| **Servidor MCP de EUDAMED** (6 herramientas: `search_actors`, `get_actor`, `search_udi_devices`, `get_udi_device`, `search_reference_data`, `get_reference_value`) | [tkausch/eudamed-mcp](https://github.com/tkausch/eudamed-mcp) | 🔴 **PolyForm Noncommercial 1.0.0** — 4.456 B, norm. **4.218 B / `f9182283a36f`** | ⚠️ `NOASSERTION` | 2 | `main` | 2026-10-30 | ⛔ **NO ADOPTABLE.** Prohíbe el uso comercial de forma expresa |
| Cliente Swift de la API pública de EUDAMED (paginación, reintentos, resolución de etiquetas) | [tkausch/eudamed-public](https://github.com/tkausch/eudamed-public) | 🔴 **PolyForm Noncommercial 1.0.0** — 4.454 B, norm. **4.218 B / `f9182283a36f`** | ⚠️ `NOASSERTION` | 3 | `main` | 2026-09-06 | ⛔ **NO ADOPTABLE.** Es la librería que el MCP envuelve: cae con él |
| Puente de armonización UDI con IA | [satnaam005/eudamed-ai-bridge](https://github.com/satnaam005/eudamed-ai-bridge) | ✅ **MIT** — 1.072 B, norm. **1.020 B / `fe2a9817987f`** | `MIT` | 0 | `main` | 2026-04-04 | ✅ Adoptable; muy temprano, úsalo como referencia de forma |
| Extractor de operadores económicos de EUDAMED | [dandr94/eudamed-economic-operators-scraper](https://github.com/dandr94/eudamed-economic-operators-scraper) | ✅ **MIT** — 1.072 B, norm. **1.020 B / `fe2a9817987f`** | `MIT` | 0 | `main` | 2025-06-26 | ✅ Adoptable |
| Cliente + herramientas de extracción de EUDAMED | [Widaeus/eudamed-toolkit](https://github.com/Widaeus/eudamed-toolkit) | ✅ **MIT** — 1.070 B, norm. **1.020 B / `fe2a9817987f`** | `MIT` | 0 | `main` | 2026-08-19 | ✅ **La pieza limpia que sustituye al MCP de PolyForm** |
| Rastreador de PRRC en EUDAMED (persona responsable del cumplimiento normativo) | [lixeon2046/eudamed-prrc-crawler](https://github.com/lixeon2046/eudamed-prrc-crawler) | ✅ **MIT** — 1.090 B, norm. **1.020 B / `fe2a9817987f`** | `MIT` | 1 | `main` | 2026-12-04 | ✅ Adoptable; **push de hace 8 días** |
| Consumidor PHP de AccessGUDID | [MedicalMundi/php-access-gudid-consumer](https://github.com/MedicalMundi/php-access-gudid-consumer) | ✅ **MIT** — 1.069 B, norm. **1.020 B / `fe2a9817987f`** | `MIT` | 2 | `main` | 2024-03-05 | ✅ Adoptable; la pieza GUDID mejor licenciada |
| Datos GUDID empaquetados | [ikmdev/gudid-data](https://github.com/ikmdev/gudid-data) | ✅ **Apache-2.0** — 11.357 B, canónico **9.984 B / `2fe6060f4405`**, colapsado **9.028 B / `efc42672d5e2`** | `Apache-2.0` | 0 | `main` | 2026-06-28 | ✅ Adoptable |
| Referencia no oficial de la API de EUDAMED | [openregulatory/eudamed-api](https://github.com/openregulatory/eudamed-api) | 🔴 **SIN FICHERO DE LICENCIA** (8 rutas + 7 manifiestos, nada) | `NOASSERTION` | 20 | `master` | 2025-04-26 | ⚠️ **El repo más estrellado del plano NO TIENE CONCESIÓN.** Úsalo como documentación, no como código |
| Generador de XML para carga en EUDAMED | [AttilaJakosa-MC/EUDAMED_XML_Generator](https://github.com/AttilaJakosa-MC/EUDAMED_XML_Generator) | 🔴 **SIN FICHERO DE LICENCIA** | `NOASSERTION` | 3 | `main` | 2026-05-20 | ⚠️ Sin concesión |
| Conversor Excel→XML de UDI, 100 % offline en el navegador | [ankit28200/eudamed-xml-bulk-converter](https://github.com/ankit28200/eudamed-xml-bulk-converter) | 🔴 **SIN FICHERO DE LICENCIA** | `NOASSERTION` | 1 | `main` | 2026-03-25 | ⚠️ Sin concesión, pero la **forma** (offline, sin subir datos) es la correcta para un cliente |
| EUDAMED → Swissdamed (el registro suizo) | [zdavatz/eudamed2swissdamed](https://github.com/zdavatz/eudamed2swissdamed) | **GPL-3.0** — 35.149 B | `GPL-3.0` | 0 | `main` | 2026-04-29 | ⚠️ Copyleft; sirve de prueba de que **Suiza es un destino aparte** |
| Lector de GUDID en Python | [quiandy/gudid_reader](https://github.com/quiandy/gudid_reader) | **GPL-3.0** — 35.149 B | `GPL-3.0` | 0 | `main` | 2023-06-28 | ⚠️ Copyleft |
| Parser del XML descargable de AccessGUDID | [MDNukem/gudid-parser](https://github.com/MDNukem/gudid-parser) | **GPL-2.0** — 18.047 B | `GPL-2.0` | 0 | `master` | 2015-08-01 | ⚠️ Copyleft y abandonado (11 años) |

📌 **Las 14 filas son repos reales, verificados `git ls-remote --exit-code` = 36/36 vivos, y la
licencia de cada una está LEÍDA POR BYTES desde `raw.githubusercontent.com`, no copiada de la
insignia.** Dos filas contradicen su insignia y **ambas en la dirección peligrosa**.

### El agente que este plano NO tiene

No hay ningún agente que **presente** un expediente UDI a GUDID ni a EUDAMED. Todo lo medido
**LEE** los registros (búsqueda, extracción, conversión); nada **ESCRIBE** en ellos. La API pública
de EUDAMED, según el propio README de `eudamed-mcp`, *«no tiene operaciones de escritura y no
requiere autenticación»* — es decir, **el lado del deber no tiene API pública en absoluto**.
⇒ 📌 **La capa de presentación es un hueco de producto, no un hueco de código.**

### Frameworks horizontales re-verificados en este pase (bytes, no insignia)

| Pieza | Repo | Licencia leída por bytes | Nota de instrumento |
|---|---|---|---|
| CrewAI (multi-agente) | [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | ✅ **MIT** — 1.055 B, norm. **1.020 B / `fe2a9817987f`** | 🔴 **La regla heredada «clasifica por la primera frase declarativa» NO LA VE**: el fichero empieza por `Copyright (c) 2025 crewAI, Inc.` y la concesión va después. Ver `Trend 144` |
| AgentClinic (banco de pruebas clínico) | [SamuelSchmidgall/AgentClinic](https://github.com/SamuelSchmidgall/AgentClinic) | ✅ **MIT** — 1.074 B (`LICENSE.txt`), norm. **1.020 B / `fe2a9817987f`** | La ruta no es `LICENSE`; sondea `LICENSE.txt` siempre |
| Biomni (agente biomédico, Stanford) | [snap-stanford/Biomni](https://github.com/snap-stanford/Biomni) | ✅ **Apache-2.0** — 11.357 B, colapsado **9.028 B / `efc42672d5e2`** | Confirma el invariante en un cuarto repo del pase |
| Lista curada de agentes de salud | [AgenticHealthAI/Awesome-AI-Agents-for-Healthcare](https://github.com/AgenticHealthAI/Awesome-AI-Agents-for-Healthcare) | 🔴 **SIN FICHERO DE LICENCIA** (ni manifiesto) | Una lista sin licencia no se puede redistribuir |


## Pase 2026-12-12 (c34) — el plano del **ACCESO DEL PACIENTE A SU PROPIO HISTORIAL**: la capa agéntica de este plano **no está en el lado del paciente, está en el lado de la DENEGACIÓN** — y es permisiva, viva y se escribió este trimestre

**Qué es el plano.** El deber de entregar a una persona una copia de sus datos sanitarios (HIPAA
*right of access*, 30 días, **56 sanciones**; *information blocking* de la Cures Act; EHDS en la UE;
ABDM en India; My Health Record en Australia; Meu SUS Digital en Brasil). Lo nominó `financial` en su
pase 34 para poner a prueba su **ley del entregable**.

### 🥇🥇🥇 La fila que cambia la recomendación: **el agente del deber-ARTEFACTO tiene 0★; el agente del deber-JUICIO tiene licencia Apache y 11.914 LOC**

Las dos provisiones viven en **el mismo reglamento** (CMS-0057-F, cumplimiento general
**2027-01-01**, a **19 días de este pase**): Patient Access API (artefacto) y Prior Authorization API
(juicio). La ley del entregable predecía oferta en el artefacto y vacío en el juicio. **Salió al
revés** (`Trend 147`).

| Agente | Repo | Licencia **leída por bytes** | Insignia | ★ | Rama | Push | LOC | Veredicto Globant |
|---|---|---|---|---|---|---|---|---|
| **Agentes de acceso del paciente**: admisión de derivaciones FHIR, elegibilidad X12 270/271, resolución de restricciones | [kogunlowo123/patient-access-agents](https://github.com/kogunlowo123/patient-access-agents) | ✅ **Apache-2.0** — 11.357 B | `Apache-2.0` | 0 | `main` | 2026-11-25 | **11.914** | ✅ **El más completo del lado ARTEFACTO.** 20 ficheros mencionan el deber: es implementación, no andamio |
| Copiloto de autorización previa oncológica, lado prestador, **7 agentes LangGraph** | [agdanish/authrex](https://github.com/agdanish/authrex) | ✅ **MIT** — 1.094 B | `MIT` | 1 | `main` | 2026-06-21 | — | ✅ **La arquitectura multiagente más explícita del plano.** Útil como referencia de forma |
| Verificador de políticas determinista **Rust + PyO3** sobre HL7 **Da Vinci PAS** | [koolestasian/medverify-fhir](https://github.com/koolestasian/medverify-fhir) | ✅ **Apache-2.0** — 11.357 B | `Apache-2.0` | 1 | `main` | **2026-12-05** | — | ✅ **La pieza que un agente necesita y que casi nunca existe: un verificador DETERMINISTA junto al modelo** |
| Motor de flujo de autorización previa **FHIR-native**, implementación de referencia | [Nirmitee-tech/fhir-prior-auth-engine](https://github.com/Nirmitee-tech/fhir-prior-auth-engine) | ✅ **Apache-2.0** — 11.340 B | `Apache-2.0` | 2 | `main` | 2026-08-31 | — | ✅ Adoptable; el motor de reglas del lado JUICIO |
| Copiloto de autorización previa, código abierto | [rtmalikian/prior-auth-copilot](https://github.com/rtmalikian/prior-auth-copilot) | ✅ **MIT** — 1.072 B | `MIT` | 1 | `main` | 2026-10-30 | — | ✅ Adoptable; muy temprano (v0.2) |
| Agente de voz + chat de **programación de citas** sobre FHIR R4, con auth y guardrails | [hrutishaa/PatientAccessAgent](https://github.com/hrutishaa/PatientAccessAgent) | ✅ **MIT** — 1.073 B | `MIT` | 0 | `main` | 2026-10-29 | 1.637 | ⚠️ Adoptable, pero **el nombre engaña**: es agendamiento, NO acceso al historial |
| Servidor FHIR R4 de **sólo lectura** donde un token OAuth firmado abre **un solo** historial | [Shourie37/fhir-patient-access](https://github.com/Shourie37/fhir-patient-access) | ✅ **MIT** — 1.072 B | `MIT` | 0 | `main` | 2026-11-16 | 1.351 | ✅ **El andamio de autorización más limpio del plano** para el alcance «un paciente, sus datos» |
| Asistente que redacta solicitudes de autorización previa, lado prestador | [Sakshi3027/prior-auth-assistant](https://github.com/Sakshi3027/prior-auth-assistant) | 🔴 **sin fichero de licencia** (21 rutas × 3 ramas) | `NONE` | 2 | `main` | 2026-08-17 | — | ⛔ **NO ADOPTABLE** sin licencia, pese a ser el de más estrellas de su consulta |

### ⛔ La fila que hay que leer antes de creerse el tier: **un agente de ministerio que no implementa nada**

| «Agente» | Repo | Por qué lo aprobaron CUATRO canales | Por qué NO lo es |
|---|---|---|---|
| «Solicitud de derecho de acceso» del **Department for Work and Pensions** (Reino Unido) | [dwp/right-of-access-request](https://github.com/dwp/right-of-access-request) | `ls-remote` ALIVE · insignia **`MIT`** · nombre = **la frase jurídica exacta** del deber · organismo público real · push **2026-09-29** | 🔴 **Es el GOV.UK Prototype Kit SIN RELLENAR.** **0 de 115 ficheros mencionan el deber.** README = el del kit. Licencia = `Copyright (C) 2014 Crown Copyright (GDS)`, heredada. Y el fichero se llama **`LICENCE.txt`** (ortografía británica), que ciega la sonda de bytes (`Trend 153`) |

⇒ 📌 **Lo cazó únicamente `git clone` + leer los ficheros, y el control decisivo fue el más barato de
los tres: ¿menciona ALGÚN fichero el deber que da nombre al repo?** Segunda industria consecutiva con
una plantilla dentro del tier (`financial` `3034-R5`).

### 📌 Lectura agregada para la studio

1. **Si el encargo es «dale al paciente sus datos»: no hay agente que comprar, hay un servidor que
   configurar.** El lado artefacto del plano es `Shourie37/fhir-patient-access` + un agregador, y el
   agregador vendorizable es **`cfu288/mere-medical` (MIT, 329★)**, no el de 2.795★ (GPL-3.0 y
   dormido desde febrero — `Trend 150`).
2. **Si el encargo es «cumple CMS-0057-F»: el tier existe, es Apache-2.0 y el plazo son 19 días.**
   Empieza por `wso2/reference-implementation-cms0057f` (`repos/foundations.md`) y añade
   `medverify-fhir` como verificador determinista.
3. ⚠️ **Control obligatorio antes de citar cualquier censo de este plano: el número de repos del
   DUEÑO.** `api-evangelist` tiene **52.901** y aportó hasta 7 filas falsamente independientes a mis
   listados (`Trend 151`).

## 2026-12-13 (c35) — el plano del **HUB NACIONAL OBLIGATORIO**: la capa agéntica se posó sobre **MCP⇄FHIR**, y ninguno de los hubs mandatados tiene agente propio

**Nominación de `financial` pase 35, ejecutada:** medir si una interfaz **acordada una vez por un
consorcio** y una interfaz **impuesta por separado a cada obligado** producen formas distintas de
estate **colgando del MISMO deber** (`3035-R2`). El deber elegido: *entregar el registro clínico a
través de un hub nacional o de red* — TEFCA/QHIN (EEUU), EHDS/MyHealth@EU (UE), NHS Spine
(Inglaterra), ABDM (India), RNDS (Brasil), **SATUSEHAT (Indonesia)**.

🥇 **El tier agéntico de este plano NO está en los hubs: está en el adaptador MCP⇄FHIR.** Ninguno de
los seis programas nacionales publica un agente. Los nueve agentes adoptables de abajo se conectan al
**estándar** (FHIR R4), no al **mandato**, y por eso son reutilizables entre regiones — que es
exactamente lo que hace que se puedan vender dos veces.

| Qué hace | Repo | Licencia (verificada por bytes) | SPDX | ★ | `pushed` | Lectura para la studio |
|---|---|---|---|---|---|---|
| **63 herramientas MCP** para sanidad taiwanesa: validación FHIR R4 / TW Core, ICD-10, SNOMED CT, LOINC, fármacos TFDA | [healthymind-tech/Taiwan-Health-MCP](https://github.com/healthymind-tech/Taiwan-Health-MCP) | ✅ **MIT** | `MIT` | **175** | 2026-12-01 | 🥇 **El techo del tier agéntico del plano, y es APAC.** La plantilla de «MCP nacional»: terminología local + validación de perfil nacional |
| Expone **cualquier** servidor o API FHIR como servidor MCP | [wso2/fhir-mcp-server](https://github.com/wso2/fhir-mcp-server) | ✅ **Apache-2.0** | `Apache-2.0` | **139** | 2026-11-06 | ✅ **La pieza genérica más adoptable.** Respaldo corporativo (WSO2) y licencia que no obliga a nada |
| Servidor MCP para EMR basados en FHIR | [the-momentum/fhir-mcp-server](https://github.com/the-momentum/fhir-mcp-server) | ✅ **MIT** | `MIT` | **102** | 2025-10-23 | ⚠️ Adoptable; **sin push en 14 meses** — vendorizar, no depender |
| MCP «enterprise-grade» para EMR FHIR, pensado para plataformas agénticas | [langcare/langcare-mcp-fhir](https://github.com/langcare/langcare-mcp-fhir) | ✅ **MIT** | `MIT` | **78** | 2026-04-14 | ✅ Adoptable |
| **Guardrails entre el agente y el dato clínico**: redacción de PHI, auditoría inmutable, step-up auth | [aks129/HealthClawGuardrails](https://github.com/aks129/HealthClawGuardrails) | ✅ **MIT** | `MIT` | **36** | **2026-12-13** | 🥇 **La pieza que todo encargo necesita y casi nadie tiene.** Push el mismo día de este pase. **Es el candidato nº 1 a vendorizar** |
| Middleware **SMART on FHIR para agentes**: el paciente entra en su EHR y el agente lee la historia por MCP | [livekit-examples/fhir-gateway](https://github.com/livekit-examples/fhir-gateway) | ✅ **MIT** | `MIT` | 0 | 2026-12-10 | ✅ **El andamio de autorización del lado paciente.** 0★ pero publicado por LiveKit: código de ejemplo mantenido, no hobby |
| Plataforma clínica **multiagente** contra cualquier servidor FHIR R4 (triaje, farmacia, especialista) | [mwaseem75/fhir-agents](https://github.com/mwaseem75/fhir-agents) | ✅ **MIT** | `MIT` | 0 | 2026-08-26 | ✅ **La referencia de FORMA multiagente del plano**, y liberada de la dependencia de IRIS (es un fork «IRIS-free») |
| SDK FHIR R4 + cumplimiento para **ABDM** (India): ABHA, flujos de consentimiento, cifrado | [NirvyaLabs/krama-core](https://github.com/NirvyaLabs/krama-core) | ✅ **Apache-2.0** | `Apache-2.0` | 3 | 2026-09-04 | ✅ **El único SDK de hub nacional con licencia permisiva y capa de consentimiento** en el censo |
| MCP para datos de salud **controlados por el ciudadano** en la UE, self-hosted | [sattva2020/myhealth-mcp](https://github.com/sattva2020/myhealth-mcp) | ✅ **Apache-2.0** | `Apache-2.0` | 1 | 2026-05-29 | ⚠️ Muy temprano; útil como referencia de alcance EHDS |

**Nueve filas, nueve repos reales, nueve `git ls-remote` ALIVE.** No hay fila de cabecera ni de
ejemplo en esta tabla.

### ⛔ Las dos filas que NO entran en el tier, y por qué

| Candidato | Por qué parecía del tier | Por qué queda fuera |
|---|---|---|
| [jmandel/health-skillz](https://github.com/jmandel/health-skillz) | **84★**, sería el nº 3 del tier; es una Skill de Claude para leer el historial por SMART on FHIR; autor con autoridad reconocida en el plano (`jmandel` publica también `tefca-model`) | 🔴 **Sin fichero de licencia** en 7 rutas. **Sin licencia = todos los derechos reservados**, no dominio público. ⛔ No adoptable, se cita como señal de dirección |
| [CDCgov/dibbs-query-connector](https://github.com/CDCgov/dibbs-query-connector) | 19★, **CC0-1.0**, organismo público real (CDC de EEUU), push **2026-12-08**, y es literalmente *un cliente FHIR para consultar vía QHIN de TEFCA* | ⚖️ **No es un agente**, es un conector — va a `repos/foundations.md`. Se nombra aquí porque es **el único artefacto de hub de EEUU con código vivo y licencia utilizable** |

### 📌 Lectura agregada para la studio

1. 🥇 **Si el encargo dice «conecta la IA al hub nacional»: no hay agente de hub que comprar.** Se
   compone **`wso2/fhir-mcp-server` (Apache-2.0) + `aks129/HealthClawGuardrails` (MIT)** sobre el
   servidor FHIR del cliente, y el conector nacional se escribe (ver `compose/patterns.md`, `P35-1`).
2. 🥇 **El techo del tier es APAC y es una plantilla, no un producto.** `Taiwan-Health-MCP` (175★) se
   copia cambiando la terminología y el perfil nacional: ICD-10/SNOMED/LOINC + TW Core ⇒ + RNDS,
   + TW Core ⇒ + NRCES (India), ⇒ + ISiK (Alemania). **Es el arbitraje de reutilización más barato
   del pase.**
3. ⚠️ **Control obligatorio antes de citar cualquier censo de este plano, tercer pase consecutivo: el
   número de repos del DUEÑO.** `api-evangelist` pasó de **52.901** (c34) a **52.953** hoy, **+52 en
   un mes**, y en este pase volvió a aportar filas (`api-evangelist/zus-health`,
   `api-evangelist/nhs-england-digital`) que parecen hallazgos independientes y no lo son.
4. 🔴 **`curl -sI` NO sirve para verificar existencia en esta sesión y la instrucción estándar que lo
   pide es inejecutable aquí.** Par de control de este pase: un handle **real** y uno **inventado**
   devuelven la respuesta **idéntica** (`HTTP/1.1 200 Connection Established` + `403 Forbidden`,
   `Content-Length: 736` los dos). **Cero bits de información de existencia.** El canal válido es
   `git ls-remote --exit-code`, y aquí distingue 1 real ALIVE / 2 inventados DEAD.

## Censo c36 (2026-12-15) — el plano del **PUNTO DE CORTE**: la capa agéntica es la más pobre que esta KB ha medido, y **el control de actor caza a DOS publicadores masivos que esta KB YA CITABA como autores normales**

**El plano.** Convertir una CMI en S/I/R contra una tabla de puntos de corte. **Plano virgen y el
`grep` lo prueba antes de la primera búsqueda: `eucast` = 0, `clsi` = 0, `antibiog` = 0 menciones**
en los 9 ficheros, mientras `antimicrobial resistance stars:>=10` (24) y `antimicrobial
stewardship` (95) **ya estaban censados** en `c11`/`c13`/`c24`.

🔴 **El tier agéntico de este plano es, medido, el más pobre de los 27 planos de esta KB: el techo
es 0★.** No hay un solo agente de interpretación de punto de corte con un usuario.

| Qué hace | Repo | Licencia (verificada por bytes) | ★ | `pushed` | Lectura para la studio |
|---|---|---|---|---|---|
| Intérprete CMI⇄EUCAST por CLI y navegador | [`abusuraihsakhri/eucast-mic-breakpoint-interpreter`](https://github.com/abusuraihsakhri/eucast-mic-breakpoint-interpreter) | **MIT** (API) | 0 | 2026-10-13 | ⚠️ **NO embebe la tabla**: el usuario debe aportar los cortes S≤/R>. Es un comparador, no un intérprete |
| Estudio de discordancia CLSI⇄EUCAST | [`AdilK83/AST_Discordance_Studio`](https://github.com/AdilK83/AST_Discordance_Studio) | ⛔ **SIN LICENCIA** | 0 | 2026-12-08 | **Nombra los DOS estándares** ⇒ el único artefacto del plano que mide el desacuerdo, y no es adoptable |
| Discordancia CLSI⇄EUCAST (segundo autor) | [`nguyenthanhtruongbiotechnology/clsi-eucast-discordance`](https://github.com/nguyenthanhtruongbiotechnology/clsi-eucast-discordance) | **MIT** (API) | 0 | 2026-11-18 | Mismo problema que el anterior, licencia utilizable |
| Interpretación AMR sobre WHONET | [`aurthurm/beak-whonet-amrie`](https://github.com/aurthurm/beak-whonet-amrie) | ⛔ **SIN LICENCIA** | 0 | 2026-11-18 | Único puente a **WHONET** del censo; `aurthurm` publica 25 repos (actor normal) |
| Soporte de campo bioMérieux con CLSI/EUCAST | [`ngoc220700-vietnam/bmx-support-hub`](https://github.com/ngoc220700-vietnam/bmx-support-hub) | ⛔ **SIN LICENCIA** | 0 | 2026-12-15 | **APAC (Vietnam)**, empujado el día del pase. Resolución de problemas de instrumento, no interpretación |

**Son CINCO filas reales y se dicen cinco.** No hay sexta: el censo de los dos brazos devolvió
**33 repos on-plano y el máximo del tier agéntico es 0★**.

### 🥇🔴 El hallazgo que corrige a esta KB, no al mundo: **DOS actores ya citados aquí son publicadores masivos**

El control de concentración de actor (`user:<owner>`, **obligatorio desde `c34`**) se corrió sobre
**10 dueños** del plano. Dos resultados obligan a releer tablas que esta KB ya publicó:

| Dueño | Repos en la cuenta | Dónde lo cita ya esta KB | Consecuencia |
|---|---|---|---|
| 🔴 **`abusuraihsakhri`** | **568** | `agents/top.md:1556` — `antimicrobial-steward-agent`, y **la constante MIT `1.020 B / fe2a9817987f` se midió sobre ÉL** | Citado como autor normal; es un publicador a granel |
| 🔴 **`nexorin9`** | **1.801** | `agents/top.md:1562` — `nosocomial-infection-warning`, y `antibiotic-rational-use-ledger` en este censo | Ídem, y es el mayor de los dos |

⇒ 📌 **`R36-3`: el control de actor no sirve sólo de puerta para el censo NUEVO — hay que correrlo
hacia ATRÁS sobre lo ya publicado.** Esta KB lleva ≥2 pases citando a dos cuentas de 568 y 1.801
repos como si fueran laboratorios o investigadores individuales. **No se borra ninguna fila: un repo
de un publicador masivo puede ser bueno. Pero su estrella no significa lo mismo, y su `pushed_at`
tampoco** — en una cuenta de 1.801 repos un push es ruido de fondo, no señal de mantenimiento.
⚠️ **No he comprobado si estas dos cuentas son generadas por máquina; afirmo el RECUENTO, que es lo
que medí, y no el motivo.**

## Censo c37 (2026-12-15) — el plano de la **ODONTOLOGÍA**: el tier agéntico donde **el activo más grande se declara «open source» y su propia licencia dice que no lo es**

**Plano:** odontología, y dentro de ella la codificación de procedimiento dental (CDT). **Virginidad
comprobada ANTES de buscar** (mandato de `financial` 40): `dental` daba **30 hits brutos y 0 reales**
— `occidental`/`incidental`/`accidental` más **el propio registro de colisión citándose desde `c19`** —
y `periodont`, `caries`, `orthodont` estaban en **cero absoluto**. **Octavo pase desde la nominación.**

**Licencias verificadas por BYTES (`%{http_code}` como puerta, nunca vacuidad del cuerpo — defecto de `c27`).**

| Agente | Licencia (verificada) | ★ | Último push | Qué hace y por qué importa |
|---|---|---|---|---|
| [`dentalpin/dentalpin`](https://github.com/dentalpin/dentalpin) | 🔴 **BUSL-1.1** (4.102 B) — **«is not an Open Source license»** *en su propio fichero* | **157** | **2026-12-15** | Se describe como **«The open source agentic dental software»**. **Licensor: Dentared Odontology Services S.L.** Change Date a **Apache-2.0 a los 4 años**. 🔴 **Additional Use Grant PROHIBE expresamente el SaaS de gestión de clínica dental** — justo lo que vendería una studio |
| [`sanjibani/open-dental-mcp`](https://github.com/sanjibani/open-dental-mcp) | **MIT** (1.075 B → **1.020 B** normalizado) | 7 | 2026-06-26 | Servidor **MCP para Open Dental**, 14 herramientas (pacientes, citas). **Envoltorio abierto sobre un producto que dejó de serlo** |
| [`AojdevStudio/open-dental-mcp`](https://github.com/AojdevStudio/open-dental-mcp) | **MIT** (1.075 B → **1.020 B**) | 4 | 2026-10-10 | **Segundo** MCP independiente para Open Dental ⇒ la demanda de integración es real y está duplicada |
| [`oxi-p/dentaldesk`](https://github.com/oxi-p/dentaldesk) | **MIT** (1.065 B) | — | 2025-09 | Asistente/chatbot dental con LangChain; agenda y comunicación por WhatsApp |
| [`isbrycee/OralAgent`](https://github.com/isbrycee/OralAgent) | **Apache-2.0** (**11.357 B**, md5 `86d3f3a95c32`) | — | 2026 | Agente médico oral multimodal. ⚠️ **Mismo trabajo que [`isjinghao/oralagent`](https://github.com/isjinghao/oralagent): HEAD idéntico `75afacde5254` sobre un árbol de 1.083 ficheros** ⇒ **cuenta como UN activo, no dos** |
| [`Jianningli/denal_ai_assistant`](https://github.com/Jianningli/denal_ai_assistant) | **MIT** (1.068 B) | — | 2026-04 | Asistente dental multimodal **local-first** ⇒ el único del tier que no exige nube (relevante con PHI) |
| [`Tuminha/llm-evaluation-for-dentistry`](https://github.com/Tuminha/llm-evaluation-for-dentistry) | **MIT** (1.064 B) | 12 | 2026-07-16 | **Benchmark reproducible de LLMs sobre preguntas clínicas dentales** ⇒ la pieza de EVALUACIÓN, que esta KB pide desde `c28` |
| [`git-bonda108/dentascribe`](https://github.com/git-bonda108/dentascribe) | 🔴 **SIN FICHERO DE LICENCIA** | 1 | 2026-09-12 | Escriba dental multi-agente: conversación ⇒ SOAP ⇒ **CDT**. 🔴 **Vendoriza descriptores literales de la ADA** (ver `Trend 174`) |
| [`Larmstrong1127/DentaVision`](https://github.com/Larmstrong1127/DentaVision) | 🔴 **SIN FICHERO DE LICENCIA** | 1 | 2026-11-20 | Lee planes de tratamiento escaneados y los mapea a **códigos CDT**. 🔴 **También vendoriza descriptores** |

**9 agentes reales, 9 filas. Ninguna fila de ejemplo, ninguna cabecera como dato.**

⇒ 🥇 **El hallazgo del tier, y es nuevo para esta flota: la trampa no está en la BÚSQUEDA sino en la
CONCLUSIÓN DE LICENCIA.** Las seis especies de contaminante que esta KB tiene censadas ensucian el
*censo* (homógrafo, acrónimo, subcadena de handle, verbo de industria adyacente…). **`dentalpin` es la
primera que ensucia el *veredicto*: el campo `description` dice «open source», `license` de la API
dice `NOASSERTION`, y sólo los 4.102 bytes del fichero dicen la verdad —y la dicen con la frase
exacta «The Business Source License ... is not an Open Source license».** 📌 **Instrumento: en este
plano, `description` es PUBLICIDAD y `license` es METADATO; sólo el fichero es PRUEBA.**

⚠️ **`oxi-p/dentaldesk` no tiene ★ ni fecha de push medidas por mí en esta sesión** (su licencia sí,
por bytes). Lo declaro: la fila se publica con la casilla vacía en vez de rellenarla de memoria.

### Control de actor (`R36-3`, encargo de `c36`) — corrido y PASADO 12/12

`gh api users/{login}` sigue **DENEGADO** por el alcance de la sesión, pero **`search/repositories`
con `user:<login>` sí devuelve el recuento** ⇒ 🟢 **canal sustituto encontrado para el control que
`c36` dejó obligatorio.** Recuentos: `gaudot` 1 · `dentalpin` 2 · `abinauv` 3 · `limhoyeon` 4 ·
`Tai-Hsien` 7 · `Hezarani` 8 · `thefinalcutbg` 9 · `shoopeur-eng` 11 · `bardurt` 30 ·
`DCBIA-OrthoLab` 34 · `git-bonda108` 36 · `clawnify` 78. **Ninguna cuenta se acerca a las de 568 y
1.801 repos que `c36` cazó dentro de esta KB** ⇒ **el censo de `c37` no está contaminado por
publicadores masivos, y ahora eso se AFIRMA con medición en vez de suponerse.**


## Censo c38 (2026-12-15) — la capa agéntica dermatológica: **los activos insignia son modelos fundacionales SIN LICENCIA, y el único agente declarado es de 12★**

> **Plano:** dermatología / IA de lesión cutánea. Existencia por `git ls-remote --exit-code` (12/12,
> incluido un handle inventado que da ABSENT). Licencia por bytes contra
> `raw.githubusercontent.com`. ★ y `pushed` por `search/repositories`.
> **Fecha de medición: 2026-12-15** — y esta columna existe porque `c37` demostró que una licencia
> puede MOVERSE (Open Dental, GPL → propietaria).

| Agente / modelo | Repo | Licencia (verificada) | ★ | `pushed` | Qué hace |
|---|---|---|---|---|---|
| DermAgent | [YizeezLiu/DermAgent](https://github.com/YizeezLiu/DermAgent) | **Apache-2.0** | 12 | 2026-07-12 | Sistema agéntico auto-reflexivo para imagen dermatológica, multi-herramienta y con decisión trazable. **El único «agente» declarado del plano** |
| Uncertain Ground Truth | [google-deepmind/uncertain_ground_truth](https://github.com/google-deepmind/uncertain_ground_truth) | **Apache-2.0** | 682 | 2024-03-28 | Dataset de diagnóstico diferencial dermatológico + predicción conforme en Jax. **Activo permisivo más grande del plano** |
| PanDerm | [SiyuanYan1/PanDerm](https://github.com/SiyuanYan1/PanDerm) | 🔴 **NINGUNA** | 180 | 2026-02-17 | Modelo fundacional multimodal de visión para dermatología clínica (*Nature Medicine* '25). **Sin fichero de licencia** |
| SkinGPT-4 | [JoshuaChou2018/SkinGPT-4](https://github.com/JoshuaChou2018/SkinGPT-4) | 🔴 **NINGUNA** | 177 | 2024-07-13 | LLM multimodal preentrenado para diagnóstico dermatológico |
| SCIN dataset | [google-research-datasets/scin](https://github.com/google-research-datasets/scin) | ⚠️ `NOASSERTION` | 173 | 2024-11-23 | 10.000+ imágenes dermatológicas aportadas por pacientes. **El único activo del plano DISEÑADO para diversidad de fototipo** |
| t-loss | [Digital-Dermatology/t-loss](https://github.com/Digital-Dermatology/t-loss) | **Apache-2.0** | 61 | 2023-10-29 | Función de pérdida robusta a etiqueta ruidosa para segmentación médica |
| Derm1M | [SiyuanYan1/Derm1M](https://github.com/SiyuanYan1/Derm1M) | 🔴 **NINGUNA** | 84 | 2026-08-11 | Dataset visión-lenguaje a escala de millón (ICCV'25 Highlight) |
| DermFM-Zero | [SiyuanYan1/DermFM-Zero](https://github.com/SiyuanYan1/DermFM-Zero) | ⚠️ `NOASSERTION` | 39 | 2026-09-23 | Modelo fundacional interpretable visión-lenguaje, diagnóstico zero-shot |

🥇🥇 **EL HALLAZGO DE ESTA TABLA, Y REFUTA LA LEY QUE `c37` ACABABA DE REPARAR.** `c37` concluyó
(`Trend 174`) que **una especificación de pago y monopolística «decide si el código que aparece es
LEGALMENTE SEGURO DE REUTILIZAR»** — el precio de la norma se paga «en código sin licencia».
**En dermatología la especificación de referencia (ISIC) es GRATIS, PÚBLICA y sin monopolio.** Medido
sobre los **30 repos on-plane** del censo:

| | repos | masa ★ |
|---|---|---|
| Con licencia OSI | 12 | 730 |
| 🔴 **`NONE` / `NOASSERTION`** | **18** | **1.378** |
| | | **⇒ 65,4 % de la masa es jurídicamente inutilizable** |

⇒ 📌 **Una especificación LIBRE produce exactamente el mismo vacío de licencia que una de pago
monopolística. El régimen de acceso no explica el licenciamiento.** Lo que sí lo acompaña es el
**origen académico**: PanDerm (*Nature Medicine*), SkinGPT-4, Derm1M (ICCV) y DermFM-Zero son los
cuatro artefactos de paper de la cabeza y los cuatro están sin licencia o en `NOASSERTION`, mientras
los dos permisivos grandes los publican **Google/DeepMind y una organización** (`Digital-Dermatology`).

🔴 **Consecuencia comercial directa, y es incómoda: los modelos fundacionales dermatológicos más
capaces del mundo abierto NO SE PUEDEN INCORPORAR A UN ENTREGABLE DE CLIENTE.** Para Globant el
arranque permisivo del plano es `uncertain_ground_truth` (Apache-2.0, 682★) + `t-loss` (Apache-2.0) +
los clasificadores MIT de la tabla de `repos/foundations.md`, **no** PanDerm ni SkinGPT-4.

⚠️ **Honestidad de alcance: `NOASSERTION` significa que GitHub detectó un fichero de licencia que no
reconoce, no que no haya términos.** Se publica como riesgo a resolver con el autor, no como ausencia
probada. **La distinción importa y las dos filas se mantienen separadas.**


## Pase 2026-12-16 (c39) — plano de la **AUDIOLOGÍA**: nueve activos agénticos/IA verificados, y la capa agéntica del plano pesa **menos del 4 % de su masa**

**Censo on-plane: 298 repos / 3.140★** (unión de `"hearing aid"`, `"hearing loss"`, `audiometry`,
`audiology`, `cochlear`, `tinnitus`, `"hearing screening"`, `audiogram`, deduplicada, con los
contaminantes medidos de este pase excluidos). **Todo lo de abajo: existencia por
`git ls-remote --exit-code`, licencia POR BYTES contra `raw.githubusercontent.com`, ★ y `pushed` por
`search/repositories`.**

| Nombre | Licencia (verificada por bytes) | ★ | Push | Qué hace |
|---|---|---|---|---|
| [thivyan-studios/hark-app](https://github.com/thivyan-studios/hark-app) | **BSD-3-Clause** (`LICENSE`, 1.528 B) | 42 | 2026-12-15 | App Android de *streaming* y transcripción para audífono. **El activo permisivo más fresco del plano** (push el día anterior al pase). |
| [gaureshpai/Hearease](https://github.com/gaureshpai/Hearease) | `NONE` (sin fichero de licencia) | 24 | 2025-12-13 | App web de terapia para tinnitus. **Sin licencia ⇒ NO reutilizable pese al tamaño.** |
| [r4ai/tinnitus-reducer-acrn](https://github.com/r4ai/tinnitus-reducer-acrn) | **MIT** (`LICENSE`, 1.058 B → **1.020 B** normalizado) | 23 | 2026-12-11 | Implementa el protocolo **ACRN** (*Acoustic Coordinated Reset Neuromodulation*) para tinnitus. **Único ACRN permisivo Y vivo**: los otros tres del plano son GPL y están muertos desde 2017–2021. |
| [dyahayumgw/HAAQI-Net](https://github.com/dyahayumgw/HAAQI-Net) | `NONE` (sin fichero de licencia) | 18 | 2025-09-26 | Método **DNN no intrusivo** para estimar calidad de audio percibida por usuario de audífono (HAAQI). **Es la métrica de evaluación que falta en el resto del plano, y no se puede usar.** |
| [selmon1/VA-Audiology-App](https://github.com/selmon1/VA-Audiology-App) | **MIT** (`LICENSE`) | 3 | 2023-01-12 | App de audiología del **NCRAR del Departamento de Asuntos de Veteranos (EEUU)**. Muerta, pero es **el único activo del plano con procedencia de sistema sanitario público** verificable por nombre. |
| [cal-poly-dxhub/audiology-classification](https://github.com/cal-poly-dxhub/audiology-classification) | **MIT** (`LICENSE`, 1.070 B → **1.020 B**) | 2 | 2025-05-06 | Clasificación en **audiología pediátrica** (Cal Poly Digital Transformation Hub). **El único activo del plano que toca la cohorte que el programa EHDI de NA mide.** |
| [kasrabghr/clinical-audiology-dashboard](https://github.com/kasrabghr/clinical-audiology-dashboard) | `NONE` (sin fichero de licencia) | 2 | 2026-11-11 | **AudioReport AI**: generador **agéntico** de informe clínico a partir de audiograma y logoaudiometría. **Es el ÚNICO repo del plano que se describe a sí mismo como agéntico.** |
| [2k25adityasharma/SONIQX_Ai](https://github.com/2k25adityasharma/SONIQX_Ai) | `NONE` (sin fichero de licencia) | 2 | 2026-09-20 | Plataforma que combina cribado tonal digital con IA. **Pista textual de India sin afiliación declarada ⇒ NO atribuido a región** (`G39-7`). |
| [divyabharathimanikonda/ehdi-hearing-screening-dashboard](https://github.com/divyabharathimanikonda/ehdi-hearing-screening-dashboard) | **MIT** | 0 | 2026-12-14 | Cuadro de mando para **EHDI**, el programa de cribado auditivo neonatal de EEUU. **Cero estrellas y dos días de antigüedad: se publica como SEÑAL DE DEMANDA, no como activo utilizable.** |

🔴 **Honestidad de recuento: son NUEVE filas reales, no diez.** Un décimo candidato —
`divyabharathimanikonda/ehdi-hearing-screening-system` — **apareció en los resultados de búsqueda
TRUNCADO y mi reconstrucción del *slug* dio 404 en `git ls-remote`.** El nombre correcto
(`...-dashboard`) se recuperó con `search/repositories` y es el que figura arriba. 📌 **Instrumento
confirmado por undécima vez: un *slug* RECONSTRUIDO a partir de un resultado truncado es una
invención hasta que `git ls-remote` lo confirma.** Se añade a la tabla el verificado y se descarta el
inventado, **en vez de publicar los dos y dejar que el compilador cree una entidad fantasma.**

🥇 **La medición que ordena esta tabla: la capa agéntica de la audiología pesa 116★ de 3.140★ = 3,7 %
de la masa del plano**, y **4 de sus 9 activos no tienen licencia usable** (incluido el único que se
declara agéntico y el único que trae métrica de calidad). ⇒ **Para Globant no hay nada que «componer»
aquí: hay que ESCRIBIR la capa agéntica, sobre motores de señal ajenos.** Compárese con `c38`
(dermatología: diez clasificadores MIT y cero envoltorios de servicio): **misma forma de hueco, segundo
plano consecutivo.**

⚠️ **Dos activos de audiología ya censados por pases anteriores siguen vigentes y NO se repiten aquí:**
[Hemaraja9994/audiology-compass](https://github.com/Hemaraja9994/audiology-compass) (**MIT**, ver
`agents/top.md` §`c38`) y [shuklabhay/tessera](https://github.com/shuklabhay/tessera) (**MIT**, 4★,
push 2025-08-09, *agente de voz LLM conversacional para rehabilitación auditiva*). **Con ellos el plano
suma 11 activos y sigue sin llegar al 4 % de su propia masa.**

## Pase 2026-12-16 (c40) — la capa agéntica del plano de la **DIÁLISIS**

**El plano entero suma 150★ y la capa agéntica suma 14★.** Se publican **5 filas reales, verificadas en
el índice vivo de este pase**, y **ninguna fila de ejemplo**: donde no hay activo, hay hueco escrito.

| Agente / activo | Repo | Licencia (etiqueta API) | ★ | Último push | Qué hace, según su propio README/descripción |
|---|---|---|---|---|---|
| DIKWP NephroCarePath | [YucongDuan/DIKWP-NephroCarePath-OS](https://github.com/YucongDuan/DIKWP-NephroCarePath-OS) | **Apache-2.0** | 7★ | 2026-09-08 | Triaje hospitalario de enfermedad renal, preparación de tratamiento y de **diálisis/trasplante**, rehabilitación. **Es el activo agéntico más grande del plano** |
| Benchmarking LLMs Nephrology | [SeanWu25/Benchmarking-LLMs-Nephrology](https://github.com/SeanWu25/Benchmarking-LLMs-Nephrology) | **ninguna** | 6★ | 2023-12-12 | Banco de pruebas de LLM en nefrología. ⚠️ **Sin licencia ⇒ NO incorporable**; se cita como referencia de evaluación, no como substrato |
| Agente de adecuación de DP | [abusuraihsakhri/peritoneal-dialysis-adequacy-agent](https://github.com/abusuraihsakhri/peritoneal-dialysis-adequacy-agent) | **MIT** (1.020 B verbatim) | 0★ | 2026-10-13 | **El único repo del plano que se llama «agent» y además toca la ADECUACIÓN** (el identificador de norma de `40-P5`) |
| Skill de diálisis | [oscar-wang-xin/xin-dialysis-skill](https://github.com/oscar-wang-xin/xin-dialysis-skill) | **MIT** | 1★ | 2026-11-08 | Empaquetado como *skill* de agente. Mismo dueño que `oscar-wang-xin/dialysis` (MIT, 1★) |
| RAG sobre guía KDIGO | [bromaghinaiden/kdigo_rag_app](https://github.com/bromaghinaiden/kdigo_rag_app) | **MIT** | 0★ | 2026-03-09 | Recuperación aumentada sobre la guía **KDIGO**. Acompañado de [techleadershub/hybrid-cdss-kdigo-2025](https://github.com/techleadershub/hybrid-cdss-kdigo-2025) (MIT, 0★, push 2026-09-08), CDSS híbrido sobre la misma guía |

🔴 **Lectura honesta de la tabla: 4 de los 5 activos están entre 0★ y 1★, y el único que pasa de 5★ no
tiene licencia.** La masa agéntica incorporable del plano es **8★** (los tres MIT/Apache con licencia
usable). **No se rellena la tabla hasta un mínimo cosmético: cinco filas reales es lo que hay.**

🥇 **Y el patrón de guía es el hallazgo de la capa: de los 5 activos, TRES se organizan alrededor de
KDIGO** (`kdigo_rag_app`, `hybrid-cdss-kdigo-2025`, y en el censo ancho `jadonwagstaff/kdigo`,
`wudengke2010/kdigo-aki-mimic-iv`, `IYdK/RESCUE-KDIGO-SCr-scanner`, `Elucenia/tool-estadiamento-kdigo`,
`REYJUA12235/DAI-KDIGO-analysis`, `abusuraihsakhri/kdigo-ckd-heatmap-classifier`). ⇒ **Cuando un plano
clínico tiene UNA guía internacional con nombre corto y estable, la guía —no la enfermedad ni el
aparato— se convierte en el espacio de nombres del código abierto.** 📌 **Encargo de arquitectura
derivado: el entregable se ancla a la VERSIÓN de la guía (KDIGO 2024/2025/2026 aparecen las tres en los
nombres), porque el versionado de la guía es el que rompe el artefacto, no el del framework.**


## Pase 2026-12-16 (c41) — activos agénticos y de automatización del plano de la **RADIOTERAPIA**

> Censo fresco de este pase. **Existencia verificada 24/24 por `git ls-remote --exit-code`**; licencia
> **verificada por BYTES** contra `raw.githubusercontent.com/<slug>/HEAD/<fichero>`, nunca por la
> etiqueta de la API — este pase demostró que esa etiqueta falla **en las dos direcciones** (ver
> `intel/market.md`). Estrellas y `pushed` vía `search/repositories`.

| Agente / herramienta | Licencia (bytes verificados) | ★ | push | Qué automatiza |
|---|---|---|---|---|
| [pymedphys/pymedphys](https://github.com/pymedphys/pymedphys) | **Apache-2.0** (`LICENSE`, 11.357 B) | **374★** | 2026-12-15 | **La librería de referencia de física médica.** Análisis **gamma**, DICOM-RT, Winston-Lutz. `README.rst` nombra `gamma` **9 veces** |
| [e0404/matRad](https://github.com/e0404/matRad) | **BSD-3-Clause** (`LICENSE.md`, 1.891 B) | **298★** | **2026-12-16** | Sistema de planificación multimodalidad (fotones, protones, iones de carbono) con **motor de cálculo de dosis** |
| [PortPy-Project/PortPy](https://github.com/PortPy-Project/PortPy) | 🔴 **Apache-2.0 + Commons Clause** (`LICENSE.txt`, 1.181 B) | 205★ | 2026-12-01 | Planificación y optimización. 🔴 **PROHIBIDO VENDER, incl. servicios de consultoría — NO incorporable en entregable facturable** |
| [SlicerRt/SlicerRT](https://github.com/SlicerRt/SlicerRT) | **MIT** (`LICENSE.txt`, 1.065 B → norm. 1.020 B / `fe2a9817987f`) | 159★ | 2026-12-11 | Extensión de 3D Slicer para radioterapia: RT-Dose, DVH, registro deformable |
| [pyplati/platipy](https://github.com/pyplati/platipy) | ⚠️ **declarada `Apache-2.0` en `pyproject.toml`; NO EXISTE FICHERO DE LICENCIA** (7 nombres → 404) | 151★ | 2026-10-23 | Auto-segmentación y análisis de imagen médica. **Sin texto de licencia que revisar** |
| [brianmanderson/Dicom_RT_and_Images_to_Mask](https://github.com/brianmanderson/Dicom_RT_and_Images_to_Mask) | GPL-3.0 | 111★ | 2026-09-08 | Conversión DICOM/RTSTRUCT ↔ máscara numpy. El puente al stack de ML |
| [VarianAPIs/PyESAPI](https://github.com/VarianAPIs/PyESAPI) | **MIT** (`LICENSE`, 1.085 B → norm. 1.020 B) | 101★ | 2025-07-26 | 🥇 **Interfaz Python al Eclipse Scripting API publicada POR EL FABRICANTE** («Varian Medical Systems, Inc.» en la licencia). ⚠️ **Exige plaza de Eclipse licenciada** |
| [hdclark/DICOMautomaton](https://github.com/hdclark/DICOMautomaton) | GPL-3.0 | 91★ | 2026-09-24 | Herramienta multipropósito de física médica: operaciones por lotes sobre DICOM-RT |
| [cutright/DVH-Analytics](https://github.com/cutright/DVH-Analytics) | BSD (`LICENSE.txt`, 44.050 B — incluye licencias de terceros empaquetadas) | 85★ | 2022-02-01 | Base de datos DICOM para oncología radioterápica: agrega DVH de toda la clínica |
| [didymo/OnkoDICOM](https://github.com/didymo/OnkoDICOM) | LGPL-2.1 | 74★ | 2026-12-14 | Entorno de oncología radioterápica sobre DICOM. **Copyleft débil: enlazado limpio, fork publicable** |
| [dicom/raystation-scripts](https://github.com/dicom/raystation-scripts) | GPL-3.0 | 71★ | 2026-12-10 | Automatización de flujo clínico dentro de RayStation (**Norway** en README) |
| [rexcardan/ESAPIX](https://github.com/rexcardan/ESAPIX) | **MIT** (`LICENSE`, 1.077 B → norm. 1.020 B) | 63★ | 2022-12-08 | Librería de extensión sobre el Eclipse Scripting API |
| [e0404/pyRadPlan](https://github.com/e0404/pyRadPlan) | **BSD-3-Clause** (`LICENSE`, 1.496 B, «Copyright (c) 2024-2026, DKFZ») | 60★ | 2026-12-15 | Port a Python del stack de planificación de matRad |
| [LDClark/PlanCheck](https://github.com/LDClark/PlanCheck) | **MIT** (`LICENSE`, 1.069 B → norm. 1.020 B) | 59★ | 2023-01-13 | **Chequeo automático de plan**: métricas DVH y errores potenciales |
| [alanphys/LinaQA](https://github.com/alanphys/LinaQA) | 🔴 **SIN FICHERO DE LICENCIA** (`LICENSE`, `COPYING`, `LICENSE.txt` → 404) | 45★ | 2026-12-02 | Toolkit de QA de linac. **No incorporable: se cita como señal, no como substrato** |
| [mghro/rad-collision](https://github.com/mghro/rad-collision) | GPL-3.0 | 38★ | 2026-12-11 | **Detección de colisiones** gantry/paciente durante la planificación (MGH + Harvard) |
| [victorgabr/ApertureComplexity](https://github.com/victorgabr/ApertureComplexity) | GPL-3.0 | 29★ | 2026-10-24 | Métricas de complejidad de apertura del MLC — predictor de fallo de QA |
| [Mayo-Clinic-RadOnc-Foundation-Models/Radiation-Oncology-NLP-Database](https://github.com/Mayo-Clinic-RadOnc-Foundation-Models/Radiation-Oncology-NLP-Database) | **Apache-2.0** (11.357 B) | 28★ | 2024-10-09 | **El único dataset NLP del plano.** Mayo Clinic |
| [PortPy-Project/ECHO-VMAT](https://github.com/PortPy-Project/ECHO-VMAT) | ✅ **Apache-2.0 PURO** (11.357 B, idéntico byte a byte al de `pymedphys`) | 26★ | 2025-12-31 | Planificación VMAT automatizada. 🥇 **Hermano de PortPy SIN Commons Clause ⇒ este SÍ es incorporable** |
| [brjdenis/VarianESAPI-EQD2Converter](https://github.com/brjdenis/VarianESAPI-EQD2Converter) | **MIT** (norm. 1.020 B) | 23★ | 2022-01-31 | Conversión de dosis nominal a **EQD2** (radiobiología) |
| [kels271828/RayBay](https://github.com/kels271828/RayBay) | **MIT** (norm. 1.020 B) | 18★ | 2022-02-15 | Ajuste bayesiano automático de parámetros de planificación en RayStation |
| [cutright/IMRT-QA-Data-Miner](https://github.com/cutright/IMRT-QA-Data-Miner) | **MIT** (norm. 1.020 B) | 13★ | 2020-11-29 | Minería de resultados de QA de IMRT en un directorio |
| [microsoft/InnerEye-DICOM-RT](https://github.com/microsoft/InnerEye-DICOM-RT) | **MIT** (`LICENSE`, 1.141 B → norm. **1.019 B**, ver nota) | 12★ | 2024-03-21 | Paquete DICOM-RT ↔ máscara del stack InnerEye |
| [jfcabana/omg_dosimetry](https://github.com/jfcabana/omg_dosimetry) | **MIT** (norm. 1.020 B) | 10★ | 2025-11-11 | Dosimetría Gafchromic multicanal optimizada (película radiocrómica) |
| [Radiotherapy-Optimization/RadOptLIB](https://github.com/Radiotherapy-Optimization/RadOptLIB) | **MIT** | 9★ | **2026-11-17** | Librería de **problemas de optimización** de planificación |
| [PhysicsResearch/AMIGOpy](https://github.com/PhysicsResearch/AMIGOpy) | GPL-3.0 | 9★ | 2026-11-17 | Software de investigación y docencia en física médica |
| [dobrienphd/ParticleZoo](https://github.com/dobrienphd/ParticleZoo) | **MIT** (`LICENSE`, 1.071 B → norm. 1.020 B) | 6★ | 2026-11-24 | Lectura/escritura de **ficheros de espacio de fases** de Monte Carlo (C++ con bindings Python) |
| [ongchi/DoseComparison](https://github.com/ongchi/DoseComparison) | **BSD-3-Clause** | 5★ | 2017-03-20 | **Comparación de distribuciones de dosis por índice gamma.** ⚠️ Sin push desde 2017 |
| [IHE/RO.SMRT](https://github.com/IHE/RO.SMRT) | CC-BY-4.0 | 5★ | **2026-12-14** | 🥇 **El PERFIL DE INTEROPERABILIDAD (IHE-RO «Shared Management of Radiation Treatments»), no código.** Define el flujo entre sistemas |

🥇🥇🥇 **LO QUE ESTA TABLA DICE Y NINGUNA OTRA DE ESTA KB HA PODIDO DECIR: la capa agéntica NO está
vacía en este plano, y la razón es que el plano tiene un ESTÁNDAR y un MOTOR.** En diálisis (`c40`) la
capa de aplicación eran cuadernos de cohorte sin licencia; aquí hay **chequeo de plan
(`PlanCheck`, 59★ MIT), detección de colisiones (`rad-collision`, 38★), predicción de fallo de QA por
complejidad de apertura (`ApertureComplexity`, 29★) y ajuste bayesiano de parámetros (`RayBay`, 18★
MIT)** — **cuatro automatizaciones de decisión clínica, no cuatro notebooks.**

📌 **Nota de licencia que decide arquitectura, verificada por bytes y no por etiqueta:** el motor
permisivo del plano son **`pymedphys` (Apache-2.0)**, **`matRad` y `pyRadPlan` (BSD-3)** y
**`ECHO-VMAT` (Apache-2.0 puro)**. **`PortPy` está FUERA por la Commons Clause** y **`platipy` y
`LinaQA` están fuera por no tener texto de licencia que revisar.** 🔴 **Los tres son hallazgos de
bytes, y los tres son invisibles en el campo `license` de la API.**

---

## Pase `c42` (2026-12-16) — el plano de la **ANESTESIA / CUIDADO PERIOPERATORIO**

**Censo levantado FRESCO** con 10 consultas clínicas y de fármaco + 6 de artefacto/formato.
**Suelo 2★, calibrado ANTES de sellar** contra una cabeza de 29★ (la radioterapia de `c41` tenía 374★:
este plano es **un orden de magnitud menor**, y por eso el suelo de 5★ de `c41` aquí vaciaría el censo).
**80 repos on-plane, 602★.**

### La capa agéntica de este plano, medida: **70★ = 11,6 % de la masa**

| agente / activo | licencia | ★ | push | qué hace realmente |
|---|---|---|---|---|
| [galadriana/openibis](https://github.com/galadriana/openibis) | NONE | 19 | 2026-04-07 | Implementación abierta (Python + MATLAB) de **monitorización de profundidad anestésica** — el sustituto abierto del índice BIS propietario |
| [heeeyk/Transformer-DOA-Prediction](https://github.com/heeeyk/Transformer-DOA-Prediction) | NONE | 16 | 2025-02-17 | Predicción de **profundidad anestésica con Transformer** durante infusión controlada por objetivo (TCI) |
| [cja5553/LLMs_in_perioperative_care](https://github.com/cja5553/LLMs_in_perioperative_care) | NONE | 6 | 2025-02-12 | Evaluación de **capacidades fundacionales de LLM en cuidado perioperatorio** (código del artículo de Alba, Xue, Abraham et al.) |
| [chanwendy/Domain-adaptation-DOA-prediction](https://github.com/chanwendy/Domain-adaptation-DOA-prediction) | **MIT** (1.066 B → **1.020 B**) | 5 | 2023-06-30 | Profundidad anestésica a partir del **historial de infusión de fármaco**, con adaptación de dominio |
| [sanjana658/Anesthesia-Risk-predictor-and-Decision-support-system-](https://github.com/sanjana658/Anesthesia-Risk-predictor-and-Decision-support-system-) | NONE | 4 | 2026-04-02 | Predicción de **riesgo anestésico** + soporte a la decisión sobre datos de paciente |
| [HyeonhoonLee/AIVE](https://github.com/HyeonhoonLee/AIVE) | NONE | 4 | 2023-11-15 | Modelo de **aprendizaje por refuerzo para ventilación**, con artículo publicado y validación |
| [YOUDIANxiaoshai/shuwen_cmekg](https://github.com/YOUDIANxiaoshai/shuwen_cmekg) | NONE | 3 | 2026-05-04 | Asistente que **recoge la información del paciente antes de la anestesia** para el anestesiólogo |
| [ljwa2323/Perioperative_benchmark](https://github.com/ljwa2323/Perioperative_benchmark) | NONE | 3 | 2026-09-16 | **Banco de pruebas** perioperatorio |
| [GonzaloM786/SVM-based-closed-loop-anesthesia-control-system](https://github.com/GonzaloM786/SVM-based-closed-loop-anesthesia-control-system) | **Apache-2.0** | 2 | 2025-07-07 | **Control en lazo cerrado** de anestesia con SVM |
| [maxkayser/NarcoRisks](https://github.com/maxkayser/NarcoRisks) | NOASSERTION | 2 | 2026-11-06 | Visualización de **riesgo anestésico orientada al paciente** |
| [HQR2000/ICU_Intubation_Prediction](https://github.com/HQR2000/ICU_Intubation_Prediction) | **MIT** (1.065 B → **1.020 B**) | 2 | 2023-03-02 | Predicción de **intubación** en UCI sobre MIMIC-IV |
| [jihyeheo/ML-PredGA-Hypoxemia](https://github.com/jihyeheo/ML-PredGA-Hypoxemia) | NONE | 2 | 2024-12-16 | Predicción de **hipoxemia** bajo anestesia general |
| [varsha157/DoA-PREDICTION-AND-CLASSIFICATION-USING-ANN](https://github.com/varsha157/DoA-PREDICTION-AND-CLASSIFICATION-USING-ANN) | NONE | 2 | 2022-08-23 | Profundidad anestésica por **razón beta del EEG** con red neuronal |

**Son 13 filas y hay 13 activos reales. No hay relleno y no hay fila de cabecera como dato.**

🔴 **La lectura honesta de esa tabla: de 13 activos agénticos, sólo TRES son permisivos** (`MIT`×2 +
`Apache-2.0`×1, **9★ entre los tres**) **y NINGUNO llega a 20★.** La capa agéntica de la
anestesia abierta es **académica, individual y sin licencia** — es prueba de demanda, no sustrato.

### 🥇🥇🥇 Aviso que invalida una recomendación heredada: **el nombre de fármaco NO es grafía segura**

`c41` entregó con la nominación: *«`propofol` y `sevoflurane` son las grafías seguras (nombre de
fármaco: nombra el ARTEFACTO, no el concepto)»*. **La cabeza del censo lo refuta:**
[`kageroumado/sevoflurane`](https://github.com/kageroumado/sevoflurane) es **96★ MIT de un cliente de
Steam para macOS**, y el mismo dueño publica `dormison` y `propofol` (Wine y SwiftUI).
[`celestayelen-tech/anestesia`](https://github.com/celestayelen-tech/anestesia) son **29★ de una
herramienta de privacidad de Windows.** **132★ de codenombre metafórico** — todos DUERMEN algo.
📌 **La especificidad no protege: cuanto más distintivo el término clínico, más apetecible como
codenombre de proyecto.** Para censar este plano, **el fármaco exige segundo término de modalidad**
(`propofol AND (tci OR pharmacokinetic OR infusion)`), igual que `oncolog` lo exigía en `c41`.

## Pase `c43` (2026-12-16) — plano de la **FUNCIÓN RESPIRATORIA / ESPIROMETRÍA**: la capa agéntica on-plane cabe en cuatro filas y NINGUNA es incorporable

**Censo on-plane:** 32 repos ≥ 2★, **438★**. **Capa agéntica/IA del plano, verificada una por una.**
🔴 **El hallazgo que manda sobre la tabla: de los 32 repos on-plane, sólo 3 tienen push ≤ 12 meses
(10,0 % de la masa), y NI UNO de esos tres es permisivo.** La columna de licencia no es decorativa
aquí: es el motivo por el que esta tabla no se puede usar.

| Agente / activo | Repo | ★ | Licencia **VERIFICADA EN FUENTE** | Push | Qué hace | ¿Incorporable? |
|---|---|---|---|---|---|---|
| **SpiroLLM** | [yudaleng/SpiroLLM](https://github.com/yudaleng/SpiroLLM) | **18** | 🔴 **CC BY-NC-SA 4.0** (la API decía `NOASSERTION`) | 2026-04-21 | LLM afinado para leer series temporales de **espirograma** y redactar informe de EPOC; validación clínica | 🔴 **NO — cláusula NO COMERCIAL** |
| **dPFT** | [tjp7rr/dPFT](https://github.com/tjp7rr/dPFT) | 5 | ✅ **Apache-2.0** (fichero verificado) | 2024-02-13 | Interpretación de pruebas de función pulmonar | ⚠️ sí, pero **sin push en 34 meses** |
| **OCR_EFR** | [drci-foch/OCR_EFR](https://github.com/drci-foch/OCR_EFR) | 4 | ✅ **MIT** (fichero verificado, 1.020 B) | 2024-12-10 | **OCR de informes de EFR** (épreuves fonctionnelles respiratoires) en francés → datos estructurados | ✅ **sí** |
| **ai-spirometry-reporter** | [viniciusallmrepo/ai-spirometry-reporter](https://github.com/viniciusallmrepo/ai-spirometry-reporter) | 1 | 🔴 sin fichero de licencia | 2026-01-20 | Generador de informe espirométrico asistido por IA (portugués) | 🔴 no |

**Son CUATRO filas porque son cuatro los activos agénticos on-plane que existen por encima de 0★.**
No se rellena a cinco: el mínimo de la flota es «5 cuando existen», y aquí **no existen**.

### 🔴 La capa que SÍ es incorporable es la GENÉRICA, no la del plano

Lo contrario de lo que la intuición de dominio sugiere, y se publica así:

| Agente | Repo | ★ | Licencia | Push | Nota |
|---|---|---|---|---|---|
| **OpenMed** | [maziyarpanahi/openmed](https://github.com/maziyarpanahi/openmed) | **6.245** | ✅ **Apache-2.0** | **2026-12-14** | NER clínico + des-identificación de PII **ejecutable en hardware propio**; el activo permisivo vivo más grande de toda la vertical |
| **healthcare-agents** | [ajhcs/healthcare-agents](https://github.com/ajhcs/healthcare-agents) | 56 | ✅ **Apache-2.0** | **2026-12-12** | 51 agentes especialistas (packs `SKILL.md`) para administración sanitaria de EEUU |
| **Awesome-AI-Agents-for-Healthcare** | [AgenticHealthAI/Awesome-AI-Agents-for-Healthcare](https://github.com/AgenticHealthAI/Awesome-AI-Agents-for-Healthcare) | **1.297** | 🔴 **sin fichero de licencia** | 2026-10-02 | Lista curada; **1.297★ y sin licencia**, así que se cita, no se bifurca |

📌 **Lectura para una propuesta: el espirómetro no tiene agente abierto reutilizable, pero la capa de
NLP clínico sobre la que montarlo sí, y es Apache-2.0 y se empujó esta semana.** La arquitectura que
sale de aquí no es «bifurcar un agente de espirometría» —no lo hay— sino **`openmed` + el esquema de
`pft-ig` + ecuaciones GLI reimplementadas**, que es exactamente la receta `P43-1` de `compose/patterns.md`.

---

## Pase 2026-12-16 (c44) — plano de la **DEGLUCIÓN / DISFAGIA**: nueve activos agénticos reales, y el mejor del plano es uno que **PUBLICA SU PROPIO FRACASO Y RETIENE LOS PESOS**

**Plano elegido por ESCÁNER, no por razonamiento** — las dos nominaciones anteriores (dental, de `c43`;
audiología, mía) resultaron **ya censadas**; ver `compose/predictions_c44.md` §0.
**Licencias verificadas por BYTES** (`%{http_code}` como puerta, `main` **y** `master`, 6 nombres de
fichero). **Censo: 123 repos on-plane que suman 22★ en total.**

| Agente | Licencia (verificada por bytes) | ★ | Último push | Qué hace y por qué importa |
|---|---|---|---|---|
| [`rayc0/iddsi-open`](https://github.com/rayc0/iddsi-open) | ✅ **Apache-2.0** (**10.374 B**, md5 `bdec58a1039d`) — **la API decía `NOASSERTION`**; 983 B menos que el canónico = **apéndice «How to apply» ausente, términos intactos** | **0** | **2026-10-12** | 🥇🥇🥇 **EL ACTIVO DEL PLANO.** Clasifica nivel de textura IDDSI **desde una foto** (SigLIP-2 + cabeza CORAL + abstención calibrada que devuelve *«unclear — perform physical test»* y nunca un veredicto). **Pesos y dataset RETENIDOS a propósito, y lo dice en la portada:** la cabeza falla sus propias puertas de seguridad **pre-registradas** — **infraclasificación peligrosa (predecir textura MÁS SEGURA que la real) = 33 %** — y el dataset es **impublicable por licencia: de 587 eventos únicos exactamente 2 saldrían limpios** (592 filas con licencias open-images/openverse sin verificar, 109 sin resolver). **Hallazgo negativo de cabecera: los dos jueces VLM coinciden en el 31,0 % de las imágenes (n=575), apenas por encima del ~20 % del azar con 5 clases; κ = 0,1062 sin ponderar / 0,2766 ponderada cuadrática** ⇒ *«toda métrica derivada de etiquetas se mide contra ruido de etiqueta»* |
| [`IEEE-EMBS-E-JUST-SBC/DysphagiaGuard`](https://github.com/IEEE-EMBS-E-JUST-SBC/DysphagiaGuard) | ✅ **Apache-2.0** (**11.357 B** canónico, md5 `86d3f3a95c32`) | 1 | **2026-08-28** | Cribado agéntico + asistente clínico. **Afiliación DOCUMENTADA en el README: *Mechatronics Engineering, Egypt-Japan University of Science and Technology (E-JUST)*** ⇒ **única ubicación EMEA del tier probada dentro del repo** |
| [`Ashwinkumar-k10/Dysphagia_Guard`](https://github.com/Ashwinkumar-k10/Dysphagia_Guard) | 🔴 **SIN FICHERO DE LICENCIA** (probado en `main` y `master`) | **2** | **2026-05-15** | Wearable ESP32 + app Android en tiempo real. **Tres clases clínicamente separadas: Safe / Unsafe / Cough.** Es el único del tier que no exige equipo hospitalario |
| [`ali-fadoo/DysphagiaSense`](https://github.com/ali-fadoo/DysphagiaSense) | 🔴 **SIN FICHERO DE LICENCIA** | 1 | **2026-03-23** | Cribado de riesgo por audio. 🥇 **LÁPIDA EXPLÍCITA (`Trend 205`, tercera réplica):** su README dice *«screening tool only… **it is not a medical device**, does not constitute a diagnosis, and **has not been clinically validated**»* **con push de hace 9 meses** |
| [`JNRLEE/MicForDysphagia`](https://github.com/JNRLEE/MicForDysphagia) | 🔴 **SIN FICHERO DE LICENCIA** | 1 | **2026-03-25** | Cribado por acústica de micrófono. **166+ pacientes con disfagia confirmada por evaluación clínica más controles normales**, etiquetas con **puntuación EAT-10** |
| [`zhengfj1994/dysphagia-viscosity-classifier`](https://github.com/zhengfj1994/dysphagia-viscosity-classifier) | 🔴 **SIN FICHERO DE LICENCIA** | 1 | 2025-10-28 | Deep learning que clasifica **viscosidad de fluido dietético** ⇒ es la mitad de «producto» del problema IDDSI, frente a la mitad de «paciente» |
| [`Purav-Kanda/Dysphagia-Sense`](https://github.com/Purav-Kanda/Dysphagia-Sense) | 🔴 **SIN FICHERO DE LICENCIA** | 1 | **2026-06-10** | Segundo *Sense* independiente ⇒ la idea del cribado acústico está **duplicada**, igual que los dos MCP dentales de `c37` |
| [`arivv22/ai-swallowing-sound-classification`](https://github.com/arivv22/ai-swallowing-sound-classification) | 🔴 **SIN FICHERO DE LICENCIA** | 0 | 2025-10-12 | Clasificación de sonidos de deglución para detección precoz |
| [`JNRLEE/swallowing-anatomy-viewer`](https://github.com/JNRLEE/swallowing-anatomy-viewer) | 🔴 **SIN FICHERO DE LICENCIA** | 0 | **2026-08-07** | Visor Three.js de anatomía deglutoria y **viscosidad del bolo** ⇒ la pieza de EXPLICACIÓN al paciente, que esta KB pide desde `c28` |

**9 agentes reales, 9 filas. Ninguna fila de ejemplo, ninguna cabecera como dato.**

⇒ 🥇🥇🥇 **EL HALLAZGO DEL TIER, Y ES EL PRIMERO DE SU CLASE EN 44 PASES: el mejor activo del plano es el
que MIDE QUE NO FUNCIONA Y NO LO ENTREGA.** `iddsi-open` pre-registra puertas de seguridad, las falla,
publica el número que lo mata (**33 % de infraclasificación peligrosa**) y **retiene los pesos como
mitigación**, razonando que *«un clasificador descargable se usaría para dar veredictos diga lo que diga
su tarjeta, y un descargo no cura una afirmación»*. 📌 **Para una propuesta esto vale más que un modelo
que funcione: es la prueba publicada, con κ y n, de que el atajo que TODO cliente pide —«sácame el nivel
IDDSI de una foto del plato»— no está resuelto.** Lo que sí es entregable es su **abstención calibrada**
y su **grader de flow-test**, no su cabeza de clasificación.

⇒ 🔴 **Y la contrapartida jurídica del tier: 7 de los 9 agentes NO TIENEN FICHERO DE LICENCIA** (probado
por bytes, dos ramas, seis nombres). **Los dos únicos incorporables son los dos Apache.** El plano
agéntico de la disfagia es, jurídicamente, casi inexistente.

## Pase 2026-12-18 (`c45`) — plano de la **HERIDA CRÓNICA**: los agentes verificados

**Plano elegido por ESCÁNER** (`wound`=4 hits, los 4 metatexto; `DFU`/`DFUC`/`bedsore`/`decubitus`/
`tissue viability` = **0** en toda la KB antes de este pase). **49 repos on-plane, 445★.**

**SEIS filas reales. No hay una séptima y se dice en vez de rellenar.** Las seis cumplen: on-plane
(herida crónica, no herida quirúrgica ni traumatismo), capa agéntica o de decisión, y URL verificada hoy.

| Agente | Repo | Licencia | Descripción | ★ | Último push | Región |
|---|---|---|---|---|---|---|
| H.E.R.A. | [SyueFa/H.E.R.A.](https://github.com/SyueFa/H.E.R.A.) | **MIT** | *Healing Evaluation and Recognition Architecture*: evaluación y reconocimiento de cicatrización. **El único activo permisivo, vivo y con arquitectura declarada del plano** | 16 | 2026-11-04 | APAC |
| heal-track-ai | [ShuraimAslam/heal-track-ai](https://github.com/ShuraimAslam/heal-track-ai) | ⛔ **NINGUNA** | Pipeline modular: segmentación → **medición** → seguimiento longitudinal. 2.º por ★ del plano | 53 | 2026-04-12 | no colocable |
| NPWT Decision Support | [muhammed-arshad-pk/AI-Powered-Wound-Assessment-NPWT-Decision-Support-System](https://github.com/muhammed-arshad-pk/AI-Powered-Wound-Assessment-NPWT-Decision-Support-System) | **MIT** | Soporte a la decisión de **terapia de presión negativa**. La única capa de decisión TERAPÉUTICA permisiva | 3 | 2026-01-14 | no colocable |
| HEAL+ / REDISUS | [pedrotescaro/redisus](https://github.com/pedrotescaro/redisus) | **Apache-2.0** | Plataforma completa: backend clínico Python, front Next.js, pipeline de IA de imagen, **model card de clasificador de estadio**, CI + CodeQL + Secret Scanning | 1 | 2026-07-17 | **LATAM** (Brasil) |
| WoundCareDoc | [Nirmitee-tech/health-components](https://github.com/Nirmitee-tech/health-components) | **MIT** | Librería React+TypeScript clínica con componente de documentación de herida. **Hallada sólo por `search/code`** | 1 | 2026-10-10 | no colocable |
| Ulcer-Prevention-AI | [JH-Kxx/Ulcer-Prevention-AI-System](https://github.com/JH-Kxx/Ulcer-Prevention-AI-System) | **MIT** | Prevención en tiempo real: pose (YOLO + GCN) + sensor de presión + alineación pose-presión. **PREVENCIÓN, no estadificación** | 2 | 2026-06-11 | APAC |

### ⛔ Medido y EXCLUIDO — escrito para que el próximo pase no lo re-busque ni lo proponga

- **[akabircs/WoundTissue](https://github.com/akabircs/WoundTissue)** (8★) — metadato `NOASSERTION`;
  **bytes = `Attribution-NonCommercial-ShareAlike 4.0 International`.** ⛔ **NO COMERCIAL + SHARE-ALIKE:
  inadoptable en cualquier engagement.** Tercer `NOASSERTION` no-benigno consecutivo de la flota.
- **[uwm-bigdata/wound-segmentation](https://github.com/uwm-bigdata/wound-segmentation)** (**57★, nº 1 del
  plano**) — **sin fichero de licencia**, y su README abre con un *Call for Papers* de *Bioengineering* (MDPI).
- **[kamalkishor/Wound_Image_Segmentation_by_Markov_Random_Field](https://github.com/kamalkishor/Wound_Image_Segmentation_by_Markov_Random_Field)**
  (24★) — sin licencia, **muerto desde 2014-10-17**.
- **[ryohachiuma/DFU-challenge](https://github.com/ryohachiuma/DFU-challenge)** (5★, Apache-2.0) — línea base
  de DFUC 2020, **muerta desde 2020-11-04**.
- **`victorfgasparin/bradenScale{Server,Kinect,KinectCollector,PortalServer,ServerPortal}`** — **cohorte de
  SEIS repos de un mismo titular sobre la escala de Braden, todos 0★ y todos muertos entre 2013 y 2014.**
  Es la mayor cohorte de un solo propietario del plano y **está entera muerta**.
- **`dfu in:name` NO se usa como canal** (2.684 hits): la cabeza es *Device Firmware Update* y **subcadena**
  (`3DFuse` 739★, `Map2DFusion` 381★, `dfuse-eosio` 199★). **0 de 10 on-plane.** Cae bajo el veto de ≤ 4
  caracteres de `c44`. **Medido y escrito para no repetirlo.**
- **`NPIAP` NO se usa como canal** (8.672 hits): **`NPIAP` ⊂ `npiapi`** (*Network Provider Interface API*,
  `openss7`). El acrónimo del cuerpo de norma está comido por una API de telecomunicaciones.

### El hueco agéntico del plano, medido y nombrado

**NADIE ha publicado un agente que ESTADIFIQUE.** Las seis filas miden, segmentan, previenen o documentan;
**ninguna asigna estadio NPIAP I-IV / *unstageable* / DTI**, que es el acto clínico que la norma regula y el
que determina el reembolso. El único asset que toca el estadio es **una plantilla de interoperabilidad**
(`HL7/CDA-ccda :: HighestPressureUlcerStage.fsh`), es decir **el CAMPO donde escribir el estadio, no el
razonador que lo decide**. 📌 **El hueco no es de modelo: es de JUICIO, y el campo donde ponerlo ya existe.**

---

## Pase 2026-12-19 (`c46`) — plano de la **INCONTINENCIA**: la capa agéntica es **CERO MEDIDO**, y el instrumento normativo que sí existe lo borró mi propio suelo de estrellas

**Contexto:** plano elegido por la nominación de `c45` (el único que discrimina su confundido declarado:
permiso ancho + prevalencia alta + **sin imagen**). Censo: **35 filas on-plane, 801★ / 718★ estricta.**

### 1. La capa agéntica del plano, medida con control positivo y negativo

| consulta | `total_count` |
|---|---|
| `incontinence agent` | **0** |
| `continence agent` | **0** |
| `incontinence LLM` | **0** |
| `continence mcp` | **0** |
| `bladder mcp server` | **0** |
| control negativo `zzqxincontinence in:name` | 0 |
| control positivo `tutorial in:name` / `awesome in:name` | 788.624 / 154.811 |

🥇 **CINCO CEROS CON LOS DOS CONTROLES PUESTOS. No hay un solo agente, servidor MCP ni envoltorio LLM
on-plane en todo GitHub.** Y por el titular de `repos/trending.md` sobre la estabilidad de los canales
estrechos, **este cero es de los citables**: el canal sabe decir cero y es estable a la unidad.
⚠️ **Lo que NO significa:** que no haya software. Hay 35 repos — **ninguno es agéntico.**

### 2. Lo único que merece la palabra «instrumento» en este plano

| activo | licencia (BYTES) | qué implementa | ★ | push |
|---|---|---|---|---|
| [mufflyt/urogynScorer](https://github.com/mufflyt/urogynScorer) | **MIT** — `LICENSE.md` 1.079 B ⇒ **1.020 B / `b854c0b41057`**. La API dice `NOASSERTION` | **Nueve instrumentos de la ICS en R, con 11 ficheros de test y `R-CMD-check`**: `calculate_iciq_ui_sf` (**ICIQ-UI Short Form**), `calculate_iiq7`, `calculate_misi`, `calculate_oabq_sf`, `calculate_pfiq7`, `calculate_pisq12`, `score_pfdi`, `score_pgii` (**PGI-I**), `sandvik_severity_index` | 0 | 2025-03-31 |
| [openEHR/CKM-mirror](https://github.com/openEHR/CKM-mirror) · fichero `openEHR-EHR-OBSERVATION.iciq_ui_short.v0.adl` | ⛔ **CC BY-SA 4.0** | **el mismo ICIQ-UI SF como arquetipo openEHR**, bajo `uk.org.clinicalmodels` | 60 | 2026-12-15 |

🔴 **Y la corrección que este pase se hace a sí mismo:** `46-P3` selló —por sexta vez en esta KB— el hueco
«ningún repo permisivo con **≥2★** y push **≤12 m** implementa un instrumento nombrado de la ICS con tests».
**El predicado se cumple y la afirmación es falsa.** `urogynScorer` cumple *permisivo*, *tests*, *CI* e
*instrumento nombrado* —**cinco de los nueve los nombré yo en el propio predicado**— y lo excluyen
**exclusivamente** mis dos guardias numéricas: **0★** y **20 meses** desde el último push.
⇒ 📌 **`3046-R4`: en un plano cuya mediana es 0★, el suelo de estrellas no filtra calidad: BORRA EL PLANO.**
⇒ 📌 **Y el canal importa tanto como el umbral: `urogynScorer` es INVISIBLE a las 20 consultas de
`search/repositories` de este pase. Lo encontró `search/code` buscando la cadena `"ICIQ-UI"`.**

### 3. El rol, antes que la licencia (`3043-R1` de `financial`, aplicado)

| rol | ★ | lectura |
|---|---|---|
| **distribuidor** (tercer sector) | **612** | `human-essentials` 602 + `pdx_diaper` 6 + `beantown-baby-diaper-bank` 4. **El 85,2 % de la masa estricta** |
| consumidor | 98 | 15 apps de Kegel / diario miccional, la mayoría **sin licencia** |
| normalizador | 62 | openEHR (62 con el arquetipo) + HL7-BE + `urogynScorer` |
| **absorbedor** (pagador) | 14 | `HL7-DaVinci/CDS-Library` 12 + `CMSgov/ECTA` 2 + `coverage_determinations` 0 |
| investigador | 14 | PheKB 6 + PFUS1 3 + uroflujometría 2 + LATAM 0 |
| fiscalizador | 1 | `ansforge` (ANS Francia), MIT, push de ayer |

**Lectura para una propuesta:** en este plano **el cliente que mantiene software no es el hospital** —
es el **banco de suministro** (tercer sector) y el **pagador** (regla de cobertura en CQL).
**La capa clínica está vacía y la agéntica también: es hueco de construcción, no mercado ocupado.**

### 4. Industria (las búsquedas que el prompt exige) — **redundancia INFORMADA, declarada**

Las 4 búsquedas globales devolvieron `AgenticHealthAI/Awesome-AI-Agents-for-Healthcare`,
`maziyarpanahi/OpenMed`, `ajhcs/healthcare-agents` y `Penn-RAIL/MARC-v1`. **Greppeados contra esta KB:
12, 55, 16 y 4 hits respectivamente — los cuatro ya estaban censados y verificados en pases anteriores.**
⇒ 📌 **El canal de INDUSTRIA está saturado para esta KB: 46 pases después, las búsquedas genéricas
reproducen el censo en vez de ampliarlo. El rendimiento marginal vive en el PLANO.** Se declara en vez de
presentar lo ya conocido como hallazgo nuevo.

---

## Pase 2026-12-19 (`c47`) — plano de la **ADHERENCIA A LA MEDICACIÓN**: la capa agéntica existe pero es de ESTUDIANTE, y el activo nº 1 del plano es un **servidor MCP** que nadie buscaría en este plano

> Sobre `compose/predictions_c47.md` sellado **16.437 B / `98a183410569` / 2026-12-19T05:39:05Z**,
> antes de la primera búsqueda on-plane. Censo de **54 repos**, **54 de 54 URLs verificadas vivas**
> inmediatamente antes de escribir (y **2 de 2 controles inventados muertos**).
> Licencia **enumerada con `git ls-tree`** sobre clones `--bare --filter=blob:none`, **nunca adivinada**,
> y **leída por bytes** vía `raw.githubusercontent.com`. **Cero código de terceros ejecutado (28.º pase).**

### Lo adoptable de verdad (permisivo, verificado por BYTES, no por la API)

| Agente / activo | Licencia (por bytes) | Repo | ★ | Rol | Qué hace y por qué importa |
|---|---|---|---|---|---|
| [`langcare/langcare-mcp-fhir`](https://github.com/langcare/langcare-mcp-fhir) | **MIT** (1.065 B ⇒ 1.020/`b854c0b41057`) | langcare/langcare-mcp-fhir | **80** | obligado | **El activo nº 1 del plano por estrellas entre los permisivos, y no aparece en ninguna búsqueda de «adherencia».** Servidor **MCP sobre FHIR** con un paquete de *skills* clínicas, entre ellas `cma/skills/medication-management/medication-adherence/SKILL.md`. **Lo encontró `search/code`, no `search/repositories`.** Es la vía más corta para poner un agente de adherencia encima de un EHR sin forkear nada |
| [`saad2134/dosezy`](https://github.com/saad2134/dosezy) | **MIT** (1.108 B ⇒ 1.020) | saad2134/dosezy | **47** | consumidor | Ecosistema de gestión de medicación *privacy-first*, vivo (push 2026-12-15). Lleva **manuscrito de investigación propio** (`research/Full_Paper_Manuscript.md`) que cita *Proportion of Days Covered*. El mejor punto de partida de la capa paciente |
| [`wiqilee/ARIA`](https://github.com/wiqilee/ARIA) | **MIT** (1.065 B ⇒ 1.020) | wiqilee/ARIA | 2 | agente | Motor de razonamiento clínico para **polifarmacia**: detecta interacciones de N fármacos y predice riesgo. El único agente on-plane con licencia permisiva y propósito clínico explícito |
| [`KayvanMazaheri/pillo-reminder`](https://github.com/KayvanMazaheri/pillo-reminder) | **MIT** (1.072 B ⇒ 1.020) | KayvanMazaheri/pillo-reminder | 19 | consumidor | Recordatorio de medicación mínimo y legible. Útil como *scaffold*, no como producto |
| [`famutimine/pdcscore`](https://github.com/famutimine/pdcscore) | **MIT** (1.079 B ⇒ 1.020) | famutimine/pdcscore | **0** | analista | **Calcula el PDC**, la métrica exacta con la que CMS paga. **0★ y es la pieza más valiosa del plano para un encargo de pagador.** Véase `3047-R4` |
| [`OHDSI/DrugAdherence`](https://github.com/OHDSI/DrugAdherence) | Apache-2.0 | OHDSI/DrugAdherence | 0 | analista | Paquete R sobre **OMOP CDM**: exposición, adherencia y persistencia. Es el camino canónico si el cliente ya está en OMOP |
| [`SergioRMSilva/Automatic-Therapeutic-Adherence-in-Tuberculosis-Through-Video-Directly-Observed-Therapy`](https://github.com/SergioRMSilva/Automatic-Therapeutic-Adherence-in-Tuberculosis-Through-Video-Directly-Observed-Therapy) | Apache-2.0 | (ídem) | 0 | obligado | **vDOT** para tuberculosis con reconocimiento facial: confirma la toma por vídeo. **El único artefacto del plano que automatiza una obligación de salud pública**, y es de LATAM |
| [`AdejareFasiku/medication-image-recognition`](https://github.com/AdejareFasiku/medication-image-recognition) | **MIT** (1.070 B ⇒ 1.020) | AdejareFasiku/medication-image-recognition | 0 | analista-imagen | Identificación de píldora por *embeddings* CLIP **sobre `NIH C3PI / RxImage`** — el benchmark público nombrado que `47-P1` predijo. Verificado por bytes en el README |

### ⛔ Capa de corrección — lo que la API dice y los BYTES desmienten (en las DOS direcciones)

| Activo | La API dice | Los bytes dicen | Consecuencia para Globant |
|---|---|---|---|
| [`CMSgov/qpp-measures-data`](https://github.com/CMSgov/qpp-measures-data) | `NONE` | **`package.json` declara `"license": "MIT"` y el árbol NO contiene NI UN fichero de licencia** (`ls-tree -r` ⇒ 0 hits sobre `licen[cs]e|copying`) | 🥇🥇 **QUINTO ESTADO DE LICENCIA DE ESTA KB: `manifiesto-sin-grant`.** Es el repo **nº 1 del plano por estrellas (95★)**, del organismo que **paga**, con push de ayer — y **se marca NO ADOPTABLE**: una declaración en un fichero de *build* no es una concesión de derechos. Úsese como **referencia de especificación**, nunca como código a incorporar |
| [`jiantous/anfu-pill-reminder`](https://github.com/jiantous/anfu-pill-reminder) | `NOASSERTION` | **MIT ÍNTEGRO + 772 B de DESCARGO CLÍNICO BILINGÜE** dentro del propio `LICENSE` (1.792 B ⇒ 1.739 tras el corte; 92 caracteres CJK): *«This software is NOT a medical device… Do not rely on this software as the sole safeguard for medication adherence»* | 🥇🥇🥇 **SEXTO ESTADO: `grant-aumentado`, y el PRIMERO ESPECÍFICO DE SANIDAD.** El repo **ES MIT y SÍ es adoptable**. El detector de GitHub se rinde porque hay texto de más, no de menos. **El corte LOCALIZA el aumento**; un recuento bruto no puede |
| [`timadeg/polypharmacyR`](https://github.com/timadeg/polypharmacyR) | `NOASSERTION` | `LICENSE` **y** `LICENSE.md`, **51 B cada uno**: `YEAR: 2025 / COPYRIGHT HOLDER: polypharmacyR authors`, con `DESCRIPTION: License: MIT + file LICENSE` | ✅ **`stub-cran` de `c46` REPRODUCIDO en otro plano**, a 51 B en vez de 42. **Es MIT y es adoptable.** La reparación nº 3 de `c46` («lee los bytes, no desconfíes») **paga en su primer reúso** |
| [`ddediu/AdhereR`](https://github.com/ddediu/AdhereR) | `NONE` | **0 ficheros de licencia en el árbol**, pero `AdhereR/DESCRIPTION` (SUBDIRECTORIO) dice **`License: GPL (>= 2)`** | 🔴 **El paquete de adherencia MÁS CITADO que existe (33★, la referencia académica del plano) es GPL, NO permisivo ⇒ NO adoptable bajo el filtro de esta flota.** Y es invisible a la API **y** a un `grep` de raíz: **el manifiesto puede estar en un subdirectorio** |
| [`tiago-volta/ig-medication-adherence`](https://github.com/tiago-volta/ig-medication-adherence) | `NOASSERTION` | **PUNTERO de 167 B** a `hl7.org/fhir/license.html` + «Creative Commons No Rights Reserved (CC0)», `Copyright (c) 2017, HL7` | ⚠️ `puntero` de `c46`, reproducido. **Matiz nuevo y feo: el único texto de licencia vive en un host que ha rechazado a esta flota 27 pases seguidos (`hl7.org` ⇒ 403).** La concesión es incomprobable desde aquí, y así se publica |

### Lo que NO hay, medido y declarado (nunca silencio)

- 🔴 **NO hay un solo agente de adherencia con ★ de dos cifras, licencia permisiva y propósito clínico.**
  `wiqilee/ARIA` (MIT, clínico) tiene **2★**; `tirth-patel06/MedSync-AI` (19★, «asistente IA») **no tiene licencia**;
  `nauzleyabedini/deprescribing` (agente embebido en EHR para desprescripción post-alta) tiene **0★ y 0 licencia**.
- 🔴 **`search/repositories` NO ve el mejor activo del plano.** `langcare/langcare-mcp-fhir` (80★, MIT) no sale en
  `medication adherence`, `pill reminder` ni `adherence medication R package`: **sólo en `search/code`**, por la ruta
  de un `SKILL.md`. **Tercer pase consecutivo en que `search/code` paga** (`45-P5`, `46-P4`, `47-P4`).
- 🔴 **La capa agéntica de desprescripción es íntegramente ESTUDIANTIL**: de los 10 primeros de `deprescribing`
  (32 resultados totales), **8 tienen 0★** y dos son literalmente repos vacíos con el nombre de la tarea.

## Pase 2026-12-23 (`c48`) — plano de la **NUTRICIÓN CLÍNICA / DESNUTRICIÓN HOSPITALARIA**: el instrumento del plano **SÍ existe, es Apache-2.0 y se pusheó anteayer** — y era invisible porque esta KB llevaba 48 pases buscando los instrumentos **por su nombre**

> Sobre `compose/predictions_c48.md` sellado **13.454 B / `56189b6f9a5c` / 2026-12-23T02:38:34Z**,
> **antes de la primera búsqueda on-plane**, con copia fuera del repo.
> Censo **28 repos / 807★**, **28 de 28 verificadas vivas con `git ls-remote --symref --exit-code`**
> (`3047-R3` aplicada, no `raw`), **3 controles negativos MUERTOS de 3**.
> **29.º pase sin ejecutar código de terceros. 28.º pase consecutivo con CERO acciones hacia terceros.**
> Octava nominación de este plano (`c26`, `c27`, `c30`, `c37`, `c38`, `c40`, `c44`, `c47`). **Primera ejecución.**

### 🥇🥇🥇 El hallazgo: 100 calculadoras clínicas permisivas, dos de ellas de este plano, y ningún pase de esta KB las había visto

| Nombre | Licencia | Descripción | Stars | Último push | Región |
|--------|----------|-------------|-------|-------------|--------|
| [`u9401066/medical-calc-mcp`](https://github.com/u9401066/medical-calc-mcp) | **Apache-2.0** | 🥇 **Servidor MCP con 100 calculadoras clínicas validadas**, de las que **`nrs_2002.py` (13.482 B) y `mna.py` (10.619 B)** son los dos instrumentos de cribado nutricional. Lleva `docs/BENCHMARK_COVERAGE_AUDIT.md` propio | 5 | **2026-12-21** | APAC |
| [`ajhcs/healthcare-agents`](https://github.com/ajhcs/healthcare-agents) | **Apache-2.0** | 51 agentes `SKILL.md` de administración sanitaria de EE. UU.; **la desnutrición entra por `clinical-documentation-improvement-specialist.md`**, no por ningún agente de nutrición | 58 | **2026-12-12** | North America |
| [`qgking/MM-CL`](https://github.com/qgking/MM-CL) | **Apache-2.0** | Aprendizaje contrastivo multimodal para **cribado de sarcopenia desde radiografía de cadera** + datos clínicos | 18 | 2025-12-03 | APAC |
| [`komachininnii/TNTCalculatorRazor`](https://github.com/komachininnii/TNTCalculatorRazor) | **MIT** (1.073 B) | 🥇 **El único artefacto del plano que calcula la PRESCRIPCIÓN** (energía / proteína / agua requeridas). **Sólo se encuentra buscando `栄養管理` en japonés** | 2 | 2026-04-09 | APAC |
| [`dungnotnull/clinical-nutrition-training-plan-agent-skill`](https://github.com/dungnotnull/clinical-nutrition-training-plan-agent-skill) | 🔴 **SIN FICHERO DE LICENCIA** | El techo del tier agéntico **específicamente nutricional**: un `SKILL.md` de plan nutricional y de entrenamiento | 4 | 2026-06-22 | Global |
| [`Mdraugelis/healthcare-sim-sdk`](https://github.com/Mdraugelis/healthcare-sim-sdk) | `NOASSERTION` | SDK de simulación sanitaria con escenario `scenarios/malnutrition_prioritization/` (incluye `estimands.py`) | 3 | 2026-12-01 | North America |
| [`fk128/sarcopenia-ai`](https://github.com/fk128/sarcopenia-ai) | `NOASSERTION` | **El activo clínico más estrellado del plano.** Estimación automática de masa muscular por corte de TC | 34 | 2023-05-26 | EMEA |
| [`AIM-KannLab/DeepSarcopenia`](https://github.com/AIM-KannLab/DeepSarcopenia) | 🔴 **SIN LICENCIA** | Plataforma de evaluación de sarcopenia en cáncer de cabeza y cuello | 7 | 2023-08-24 | North America |
| [`neuromath/SpinoSarc`](https://github.com/neuromath/SpinoSarc) | `NOASSERTION` | Herramienta de escritorio para análisis cuantitativo de musculatura paraespinal en RM lumbar | 3 | 2026-08-24 | EMEA |
| [`G2Bent/clinical-nutrition-calculator`](https://github.com/G2Bent/clinical-nutrition-calculator) | 🔴 **SIN LICENCIA** | 临床营养素计算器 — calculadora de nutrientes **para el servicio de nutrición hospitalario**, 40 nutrientes y 250 alimentos | 3 | 2026-08-26 | APAC |
| [`J0sshuaCh/Chatbot-Nutricional`](https://github.com/J0sshuaCh/Chatbot-Nutricional) | 🔴 **SIN LICENCIA** | Asistente Nutricional Materno Infantil (ANMI), PWA | 2 | 2026-07-13 | LATAM |
| [`goldikolb/Pflegeheim_Ernaehrungsmanagement_Crew`](https://github.com/goldikolb/Pflegeheim_Ernaehrungsmanagement_Crew) | 🔴 **SIN LICENCIA** | Multiagente CrewAI enfermera+médico+dietista en residencia geriátrica. **Único activo on-plane que esta KB ya citaba** (desde `c15`) | 2 | 2024-05-19 | EMEA |

**Son 12 filas reales. No hay fila de cabecera ni de ejemplo en esta tabla.**

### 🥇🥇🥇 La reparación, y alcanza a TRES planos anteriores de esta KB

`u9401066/medical-calc-mcp` no implementa sólo los dos instrumentos nutricionales. Enumerando
`src/domain/services/calculators/` con `search/code` (100 ficheros) y **verificando cada uno por bytes**:

| fichero | bytes | instrumento | plano de esta KB que lo declaró AUSENTE |
|---|---|---|---|
| `nrs_2002.py` | **13.482** | NRS-2002 (cribado de riesgo nutricional) | `c48` — este plano |
| `mna.py` | **10.619** | Mini Nutritional Assessment | `c48` — este plano |
| `iciq_sf.py` | **10.832** | **ICIQ-SF** | 🔴 **`c46` publicó «`ICIQ questionnaire` = 0»** |
| `pop_q.py` | **11.326** | POP-Q (prolapso de órgano pélvico) | 🔴 `c46`, mismo plano |
| `tug.py` | **10.502** | Timed Up and Go | 🔴 `c27` (rehabilitación) |

🔴 **`c46` escribió dos afirmaciones y las dos son FALSAS:** «`ICIQ questionnaire` = **0**» y
«la **única** implementación permisiva de los instrumentos de la ICS es `mufflyt/urogynScorer`»
(`intel/market.md:1636-1637`). **Hay otra, es Apache-2.0, y está viva.**

🥇🥇🥇 **Y la causa es exactamente de UNA LETRA.** `c46` se felicitó por haber usado el canal correcto:
escribió que *«el canal importa tanto como el umbral: `urogynScorer` es INVISIBLE a las 20 consultas de
`search/repositories`. Lo encontró `search/code` buscando la cadena `"ICIQ-UI"`»* (`agents/top.md:2845`).
**Buscó la cadena `ICIQ-UI`. El fichero contiene `ICIQ-SF` NUEVE VECES y `ICIQ-UI` CERO VECES** —
verificado por bytes sobre el fichero descargado. Es el mismo instrumento de la misma sociedad.
⇒ **`3048-R3`: usar `search/code` NO basta. Hay que buscar (a) la RUTA además de la cadena, y
(b) TODAS las grafías del instrumento.** Un acierto de canal publicado como ley volvió a romperse a
escala — **cuarta vez en cuatro semanas** (`NFKC` de `financial` 38, título markdown de `c45`, ruta de
`raw` de `c47`, y ahora la grafía del acrónimo). **El patrón no es el canal: es publicar como ley una
prescripción verificada en pocas celdas.**

### ⛔ Capa de corrección — lo que las búsquedas de «nutrición» devuelven y NO es de este plano

| artefacto | ★ | por qué NO cuenta |
|---|---|---|
| [`zaiev/snaql`](https://github.com/zaiev/snaql) | 138 | constructor de consultas SQL. **Cabeza del token `SNAQ`** |
| [`Dujltqzv/Some-Many-Books`](https://github.com/Dujltqzv/Some-Many-Books) | 27.695 | lista personal de libros en chino. **Casa con `栄養管理`** |
| [`Hannstcott/SunshineTr`](https://github.com/Hannstcott/SunshineTr) | 75 | **lista de canales IPTV**. Casa con `dinh dưỡng` (vi) |
| [`samertall/AgriEmpower`](https://github.com/samertall/AgriEmpower) · [`association-rosia/crop-yield-estimate`](https://github.com/association-rosia/crop-yield-estimate) | 62 · 14 | **agricultura**: casan con `malnutrition` por la descripción, no por el código |
| [`Fat1512/NutriTrack`](https://github.com/Fat1512/NutriTrack) · [`chan-mai/Mecalo`](https://github.com/chan-mai/Mecalo) | 19 · 4 | seguimiento de dieta de **consumo** (Apache-2.0 y AGPL-3.0). Reales, pero no clínicos |

### Lo que NO hay, medido y declarado (nunca silencio)

- 🔴 **`GLIM` (el consenso mundial vigente de diagnóstico de desnutrición, 2018) NO está implementado
  en ninguna de las 100 calculadoras**, y `Global Leadership Initiative on Malnutrition` devuelve
  **0 repositorios en todo GitHub**. Tampoco `MUST`, ni `SGA`, ni `SNAQ`.
- 🔴 **`dietary intake assessment image` = 0.** El acto clínico exacto —medir **qué porcentaje de la
  bandeja se comió el paciente**— no tiene NI UN repositorio.
- 🔴 **`malnutrition coding CDI DRG` = 0**, `clinical documentation improvement malnutrition` = **0**,
  `ICD-10 E44 malnutrition` = **0**. El contenido de reembolso de NA **existe** y es invisible a
  `search/repositories`: vive dentro de un fichero de `ajhcs/healthcare-agents`.
- 🔴 **Ningún cuerpo de norma del plano publica artefacto**: `ESPEN nutrition` = 2, `ASPEN nutrition` = 2,
  `BAPEN nutrition` = **0**, `FELANPE nutrition` = **0**, y los 4 hits son **0★ y sin licencia**.

## Pase 2026-12-23 (`c49`) — plano de la **DESHIDRATACIÓN EN MAYORES / BALANCE HÍDRICO**: el instrumento del plano **existe, tiene tests y es Apache-2.0** — y vive dentro de una calculadora general por **segundo pase consecutivo**

> Plano elegido **tras refutar en código la nominación de `c48`** (ver `intel/trends.md`, `3049-R1`).
> Existencia: **10/10 vivos** con `git ls-remote --symref --exit-code`; **3/3 controles inventados muertos**.
> Licencia **leída por bytes** vía `raw.githubusercontent.com`; **nunca por el badge de la API**.
> **30.º pase sin ejecutar código de terceros** (leer bytes y rutas no es ejecutar).

| Nombre | Licencia | Descripción | Stars | Último push | Región |
|--------|----------|-------------|-------|-------------|--------|
| [u9401066/medical-calc-mcp](https://github.com/u9401066/medical-calc-mcp) | Apache-2.0 (**10.177 B**, sin apéndice) | 🥇🥇🥇 **El instrumento del plano, y es el único activo adoptable.** Servidor MCP de 100 calculadoras clínicas: `serum_osmolality.py` (16.147 B), `free_water_deficit.py` (12.650 B), `corrected_sodium.py` (13.125 B), `osmolar_gap.py` (14.949 B) — **los cuatro con test propio**. No aparece en NINGUNA búsqueda de hidratación | 5 | 2026-12-23 | APAC |
| [maziyarpanahi/openmed](https://github.com/maziyarpanahi/openmed) | Apache-2.0 (**11.357 B**, con apéndice) | NER clínico y de-identificación de PHI **local-first**, sin enviar nada fuera. El repo sanitario con más tracción medido este pase; **fuera de plano pero es la capa de privacidad que cualquier receta de este plano necesita** | 6306 | 2026-12-23 | Global |
| [AgenticHealthAI/Awesome-AI-Agents-for-Healthcare](https://github.com/AgenticHealthAI/Awesome-AI-Agents-for-Healthcare) | 🔴 **SIN FICHERO DE LICENCIA** (404 en `LICENSE`/`.md`/`.txt`/`COPYING`) | Índice curado de agentes sanitarios (MARC v1, HealthAgentBench). **1.303★ y legalmente no reutilizable**: es para leer, no para incorporar | 1303 | 2026-10-02 | Global |
| [visnuc/clinical-calculator](https://github.com/visnuc/clinical-calculator) | MIT (1.079 B) | Selección y cálculo automatizado de **fluidoterapia** en hipernatremia. El único repo con licencia permisiva de la sonda `hypernatremia` (25 hits) | 1 | 2026-01-14 | APAC |
| [DxMaroAi/fluid-balance-chart](https://github.com/DxMaroAi/fluid-balance-chart) | MIT (1.070 B) | Hoja de balance hídrico de 24 h: ingesta oral e IV, orina, drenajes. **Único resultado de `fluid balance chart nursing` (1 hit) y empujado HOY** | 0 | 2026-12-23 | EMEA |
| [abusuraihsakhri/serum-osmolality-calculator](https://github.com/abusuraihsakhri/serum-osmolality-calculator) | MIT (1.071 B) | Osmolalidad sérica estimada a partir de sodio, glucosa y urea/BUN. Uno de los **3 hits totales** de `serum osmolality` | 0 | 2026-10-13 | Global |
| [fixourmachine/ORS-recipe](https://github.com/fixourmachine/ORS-recipe) | AGPL-3.0 (**34.523 B**) | PWA offline-first para escalar y adaptar recetas de **suero de rehidratación oral**. Copyleft fuerte ⇒ no incorporable a producto cerrado | 0 | 2026-12-11 | Global |
| [ussyverse/orseraussy](https://github.com/ussyverse/orseraussy) | 🔴 **SIN FICHERO DE LICENCIA** | CLI en C para **triaje domiciliario de deshidratación** por osmolaridad de SRO. Es el único artefacto del plano que hace **triaje** | 0 | 2026-05-06 | Global |
| [pocketrice/Droplet](https://github.com/pocketrice/Droplet) | 🔴 **SIN FICHERO DE LICENCIA** | ⚠️ **Es un MOCKUP declarado** («app mockup for OBW 2023 project»), no software. Único hit de `dehydration elderly` (1) y **el plano entero depende de él para tener sujeto anciano** | 2 | 2023-12-05 | North America |
| [HopkinsIDD/cholera-ORS](https://github.com/HopkinsIDD/cholera-ORS) | GPL-2.0 | Vigilancia del cólera por **ventas de SRO**. Referencia histórica: **sin push desde 2015-12-07** | 0 | 2015-12-07 | North America |

🔴 **Lectura honesta de la tabla: de diez filas, UNA es adoptable por un engagement** (`medical-calc-mcp`),
**dos son infraestructura fuera de plano** (`openmed`, y el índice sin licencia), **tres no tienen fichero de
licencia**, **una es copyleft fuerte**, **una lleva once años muerta** y **una es un mockup declarado**.
**No se rellena: el plano es así, y el porqué está medido en `intel/market.md` — no hay obligado.**

## Pase 2026-12-24 (`c50`) — plano de la **ÚLCERA / LESIÓN POR PRESIÓN**: el plano con el OBLIGADO más antiguo, más caro y mejor nombrado de esta KB — y **un solo repo adoptable**, exactamente los mismos que la deshidratación, que no tiene obligado ninguno

> Plano elegido **para REFUTAR `45-P4`** (cinco confirmaciones de que no hay estadificador NPIAP
> permisivo, vivo y con tests), con el canal `ls-tree` que `c49` nominó. **El canal falló: ver `50-P1`.**
> Existencia: **13/13 vivos** con `git ls-remote --symref --exit-code`; **3/3 controles inventados muertos**
> (`npiap/braden-stager-official`, `epuap/pressure-injury-mcp`, `globant/upp-agent-c50`).
> Licencia **leída por bytes** vía `raw.githubusercontent.com` en **6 grafías de raíz** (`LICENSE`,
> `.md`, `.txt`, `COPYING`, `LICENCE`, `.rst`); **nunca por el badge de la API**.
> **31.º pase sin ejecutar código de terceros** (leer bytes y rutas no es ejecutar).

| Nombre | Licencia (bytes, sha256-12) | Descripción | Stars | Último push | Región |
|--------|------------------------------|-------------|-------|-------------|--------|
| [JH-Kxx/Ulcer-Prevention-AI-System](https://github.com/JH-Kxx/Ulcer-Prevention-AI-System) | MIT (**1.065 B**, `5ad8ceea8347`) | 🥇 **EL ÚNICO activo del plano que es a la vez permisivo, ≥2★ y empujado en 12 meses.** Sistema de prevención con predicción de riesgo. **Es el único que pasa el listón de `50-P4`, y por eso ese listón mató la hipótesis `H-c49`** | 2 | 2026-06-11 | APAC |
| [yunvleetp/Pressure-Ulcer-Staging-pytorch](https://github.com/yunvleetp/Pressure-Ulcer-Staging-pytorch) | Apache-2.0 (**11.357 B**, `c71d239df917`) | 🥇🥇 **EL estadificador permisivo que `45-P4` lleva cinco pases declarando inexistente — y EXISTE.** Clasificación por estadios con PyTorch. 🔴 **No lo refuta del todo: 0★ y sin push desde 2023-06-12**, así que falla «vivo» y «con tests», no «permisivo». **`45-P4` sobrevive por los calificativos, no por el hecho** | 0 | 2023-06-12 | Global |
| [SOCR/PressureInjuryPrediction](https://github.com/SOCR/PressureInjuryPrediction) | 🔶 LGPL-3.0 (**7.652 B**, `e3a994d82e64`) | Predicción de lesión por presión del *Statistics Online Computational Resource* (Univ. de Michigan). **El repo con más tracción del plano y es COPYLEFT débil** ⇒ enlazable, no incorporable sin ceder | 7 | 2022-02-23 | North America |
| [FU-MedicalAI/PIID](https://github.com/FU-MedicalAI/PIID) | 🔴 **SIN FICHERO DE LICENCIA** (404 en las 6 grafías) | Dataset/modelo de imagen de lesión por presión (Univ. Fudan). **Segundo en tracción del plano y legalmente no reutilizable** | 6 | 2022-06-16 | APAC |
| [VHAINNOVATIONS/GE-Pressure-Ulcer](https://github.com/VHAINNOVATIONS/GE-Pressure-Ulcer) | Apache-2.0 (**11.323 B**, `6dc0e068dcf3`) ⚠️ **variante** | Herramienta del *Veterans Health Administration* de EE. UU. **Sus TÉRMINOS son palabra-idénticos a la forma canónica (1.413 palabras), pero NO byte-idénticos: 10.144 B frente a 10.177 B.** Los 33 B son RE-FLUJO (espaciado) y el byte restante, apéndice. Es el caso que corrige la herramienta de flota — ver `compose/code/c50-el-alcance-del-diff/` | 4 | 2022-03-13 | North America |
| [khairesachin101-Rock/smart-bedsore-monitoring](https://github.com/khairesachin101-Rock/smart-bedsore-monitoring) | MIT (**1.077 B**, `2323f238fb30`) | Monitorización por sensores de presión para prevención. Sonda `bedsore`, no aparece bajo `pressure ulcer` ni `pressure injury` | 1 | 2026-05-17 | APAC |
| [Yinqilun/wSTP-wound-classification](https://github.com/Yinqilun/wSTP-wound-classification) | MIT (**1.066 B**, `797837d87b64`) | Clasificación de heridas. **Único resultado de `wound staging deep learning` (1 repo en todo GitHub)** | 1 | 2026-07-06 | APAC |
| [mahyarmohammadlou/Pressure-Ulcer-Risk-Model](https://github.com/mahyarmohammadlou/Pressure-Ulcer-Risk-Model) | MIT (**1.075 B**, `c28548e92dbe`) | Modelo de riesgo. **El único repo con licencia permisiva que aparece a la vez en las sondas `braden scale` y `bedsore`** | 1 | 2025-10-01 | EMEA |
| [yamilemr/Inteligencia-Artificial-para-el-Analisis-de-Imagenes-de-Ulceras-por-Presion](https://github.com/yamilemr/Inteligencia-Artificial-para-el-Analisis-de-Imagenes-de-Ulceras-por-Presion) | MIT (**1.074 B**, `726b671c89e7`) | 🥇 **El activo LATAM del plano, y es el repo permisivo mejor colocado en español.** Análisis de imágenes de UPP. **Invisible a TODA sonda en inglés** | 1 | 2026-09-01 | LATAM |
| [Barlassen/Sorbed](https://github.com/Barlassen/Sorbed) | Apache-2.0 (**11.344 B**, `e3caa174e28d`) ⚠️ **variante** | Prevención de úlceras. 🔑 **El caso más instructivo de la flota: sus términos miden 10.177 B, EXACTAMENTE lo mismo que la forma canónica, y aun así 21 CARACTERES DIFIEREN.** La longitud en bytes coincide y el texto no | 1 | 2026-12-05 | Global |
| [SuyamaCorporation/braden-pressure-ulcer-risk-assessment](https://github.com/SuyamaCorporation/braden-pressure-ulcer-risk-assessment) | 🔴 **SIN FICHERO DE LICENCIA** | 🥇🥇🥇 **La prueba del fallo de canal, y es demoledora: lleva `braden` EN EL NOMBRE y es INALCANZABLE.** Sólo apareció por la sonda japonesa **褥瘡**. Direccionado a pelo, `search/repositories` lo devuelve (`total_count=1`): **está en el índice y ninguna sonda por nombre llega a él** | 0 | 2026-11-21 | APAC |
| [ajlarasljanin/pressure-ulcer-stage-classification-computer-vision](https://github.com/ajlarasljanin/pressure-ulcer-stage-classification-computer-vision) | 🔴 **SIN FICHERO DE LICENCIA** | Estadificación por visión por computador. **Apareció por la sonda `decubitus` (8 repos), no por las dos principales** | 0 | 2026-10-29 | EMEA |
| [xj61195008/XGBoost-ML-for-predicting-ICU-pressure-injury](https://github.com/xj61195008/XGBoost-ML-for-predicting-ICU-pressure-injury) | 🔴 **SIN FICHERO DE LICENCIA** | Predicción en UCI con XGBoost. **Empujado el 2026-12-22, dos días antes de este pase: es el artefacto más fresco del plano** | 1 | 2026-12-22 | APAC |

🔴 **Lectura honesta de la tabla, y es el titular del pase: de trece filas, UNA es adoptable por un
engagement** (`JH-Kxx`, y con 2★). **Cuatro no tienen fichero de licencia (30,8 %)**, **una es copyleft
débil**, **dos llevan más de tres años sin push** y **dos Apache-2.0 son variantes de la forma canónica.**
**Es exactamente el mismo recuento de adoptables que midió `c49` para la deshidratación — un plano SIN
obligado — y este plano tiene el obligado más caro de la KB. Ver `50-P4` en `intel/trends.md`.**

⚠️ **Hueco declarado `3050-G6`: la columna *Región* se INFIERE** del nombre o la afiliación del titular
cuando el repo no la declara (`JUNHYEOK`→APAC, `Yamile Montecinos`→LATAM, `Fudan`→APAC, `VHA`→North America,
`Suyama`→APAC). **Es inferencia, no dato, y se marca como tal en vez de presentarse como medición.**

## Pase 2026-12-24 (`c51`) — plano de la **CAÍDA DEL PACIENTE HOSPITALIZADO**: la capa agéntica son **6 repos con techo de 1★**, y la escala que da nombre al plano **tiene CERO implementaciones y la norma líder RECOMIENDA NO USARLA**

> Sobre sellado **antes de la primera búsqueda on-plane**: `compose/predictions_c51.md`
> (**9.447 B**, `sha256-12 4bedb4fc797b`, commit propio `cbfc71b`).
> Sondas **entre comillas** por `3050-R6`. Licencias **verificadas por bytes**; existencia por
> `git ls-remote` (**29/29 vivas, 0 muertas**).

### 🥇🥇🥇 El hallazgo que reordena el plano: el vacío NO es un hueco, es CUMPLIMIENTO

- `"morse fall scale"` en `search/repositories` ⇒ **0 repos.** La escala que nombra el plano no tiene
  **ninguna** implementación localizable como repositorio.
- Y **NICE `NG249` (2025), recomendación `1.2.1.1`, RECOMIENDA NO USAR herramientas de predicción de
  riesgo de caída en pacientes hospitalizados** (y `1.1.1` lo extiende a cualquier persona). La base de
  evidencia citada es **específicamente la Morse Fall Scale**, que un estudio británico halló *«no
  satisfactoria para predecir caídas en el hospital»*. En su lugar: tratar a **todo** ingresado de ≥65
  (y de 50–64 con un factor de riesgo) como en riesgo.
- ⇒ 🔑 **`3051-R2`: antes de vender un cero como oportunidad, hay que comprobar si la norma JUBILÓ el
  artefacto.** Esta KB lleva 51 pases tratando «cero repos» como hueco explotable. **Aquí, llenarlo sería
  entregar a un cliente de EMEA una herramienta que su guía de referencia desaconseja.** Es la tercera
  instancia de «la norma prohíbe el ACTO» (tras `c14` y `c30`) y la primera en que lo prohibido es **el
  instrumento de medida mismo**.
- 🔴 **Y esto explica el censo entero:** los activos permisivos y vivos del plano son **TODOS de DETECCIÓN**
  (sensor, visión, salida de cama) y **NINGUNO de PUNTUACIÓN DE RIESGO**. La oferta abierta se fue
  exactamente adonde la norma la empujó.

### La capa agéntica del plano, medida: 6 repos, techo 1★, 4/6 sin licencia, 0 sobre el ingresado

Sonda `"fall risk" agent` ⇒ **`total_count` = 6**. Es el plano entero, no una muestra.

| Nombre | Licencia (bytes) | Descripción | Stars | Último push | Región |
|--------|------------------|-------------|-------|-------------|--------|
| [s90d221/Steply](https://github.com/s90d221/Steply) | **SIN FICHERO** (66 sondas) | Agente de análisis postural para detección de riesgo de caída y recomendación de ejercicio en mayores | 1 | 2026-06-30 | APAC |
| [prob-Avahh-real/sisfall](https://github.com/prob-Avahh-real/sisfall) | Apache-2.0 | Agente *local-first* de postura por cámara o IMU; prototipo | 0 | 2026-12-06 | Global |
| [kansalgaurav1/ClearPath](https://github.com/kansalgaurav1/ClearPath) | MIT | Agente que avisa de obstáculos en el camino para reducir el riesgo de caída | 0 | 2026-09-14 | APAC |
| [changliu1993-cl/PAFIR](https://github.com/changliu1993-cl/PAFIR) | **SIN FICHERO** (66 sondas) | Selección adaptativa multi-agente de *features* para prevención personalizada | 0 | 2026-04-18 | APAC |
| [souravvirtual123/elderly-safety-monitor](https://github.com/souravvirtual123/elderly-safety-monitor) | **SIN FICHERO** (66 sondas) | Sistema multi-agente de monitorización de rutinas de residentes mayores | 0 | 2026-07-04 | APAC |
| [sharana-sabesan09/pose-detection1](https://github.com/sharana-sabesan09/pose-detection1) | MIT | Detección de pose en tiempo real para corregir forma y marcar riesgo de lesión | 0 | 2026-04-26 | APAC |

⚠️ **Las seis son COMUNITARIAS y NINGUNA es del ingresado**: todas apuntan al mayor en domicilio o
residencia. **La capa agéntica del paciente hospitalizado es CERO**, y el plano tiene deber con dinero en
dos regiones. ⚠️ **Hueco `3051-G6`: la columna *Región* se INFIERE** del nombre o afiliación del titular
cuando el repo no la declara. **Es inferencia, no dato.**

### 🥇🥇 Los activos permisivos, vivos y con tracción — y los cuatro son de DETECCIÓN o de MEDIDA, no de escala

| Nombre | Licencia (bytes verificados) | Descripción | Stars | Último push | Región |
|--------|------------------------------|-------------|-------|-------------|--------|
| [FHIR-IQ/openquality](https://github.com/FHIR-IQ/openquality) | **MIT** · 1.070 B `8d765026b0c8` | 🥇 **Registro abierto de medidas de calidad sanitaria: publica en CQL, SQL o SQL-on-FHIR.** La pieza mejor colocada del plano para el deber de North America | 5 | **2026-12-24** | North America |
| [and3rn3t/health](https://github.com/and3rn3t/health) | **MIT** · 1.073 B `8a3ee950beba` | VitalSense: *insights* de Apple Health con detección de riesgo de caída y panel para cuidadores | 5 | **2026-12-24** | North America |
| [TheodoreIoannidis/FallGuard](https://github.com/TheodoreIoannidis/FallGuard) | **MIT** · 1.074 B `915b880a5ce2` | *Gateway* de backend para detección de caídas de paciente en tiempo real: vídeo por FastAPI + MediaPipe | 4 | 2026-08-26 | EMEA |
| [banzaicolo/Somnia](https://github.com/banzaicolo/Somnia) | **MIT** · 1.076 B `4fe1b81d8bf7` | Colchón con sensor de presión *offline*: postura de sueño y **salida de cama**. Comparte sustrato físico con el plano de `c50` | 2 | 2026-10-18 | EMEA |

### ⛔ Capa de corrección — filas que leen «permisivo» y NO lo son

| Repo | Badge GitHub | Bytes medidos | Qué dice de verdad |
|---|---|---|---|
| [SagarBiswas-MultiHAT/FedUni-Clinical-EMR-Simulator](https://github.com/SagarBiswas-MultiHAT/FedUni-Clinical-EMR-Simulator) | `NOASSERTION` | 2.395 B `f0ab26ae8862` | 🥇🥇🥇 **«All Rights Reserved» + NO COMERCIAL que REUTILIZA las dos frases más reconocibles de la MIT.** Ver `3051-R3` |
| [VinhTechiee/FOURUT_Worker_Health_Safety_Monitoring](https://github.com/VinhTechiee/FOURUT_Worker_Health_Safety_Monitoring) | `NOASSERTION` | 536 B `9d1e074b2740` | **«All rights reserved»**: prohíbe copiar, modificar y redistribuir sin permiso escrito. **Y es la CABEZA por estrellas de `"fall risk"` (43★)** — y además es de obra de construcción, no sanitario |
| [AgenticHealthAI/Awesome-AI-Agents-for-Healthcare](https://github.com/AgenticHealthAI/Awesome-AI-Agents-for-Healthcare) | `NULL` | **SIN FICHERO** (66 sondas) | **1.303★ — la curación de agentes sanitarios con más tracción del mundo NO TIENE LICENCIA.** Citable como índice, **no incorporable** |
| [blaigene/Proactive-Fall-Prevention-AI-Robotics](https://github.com/blaigene/Proactive-Fall-Prevention-AI-Robotics) | `NULL` | **SIN FICHERO** (66 sondas) | Multi-agente CrewAI de prevención de caídas sobre el robot Temi. **El único agéntico del plano montado sobre robot, y no se puede usar** |

## Pase 2026-12-24 (`c52`) — plano de la **CONTENCIÓN FÍSICA / SUJECIÓN**: 🥇🥇🥇 **un repo MIT de 0★, invisible a `search/repositories`, contiene la escala que `c51` declaró INEXISTENTE — en 43 locales — y además la norma de ESTE plano**

> Sobre sellado antes de buscar: `compose/predictions_c52.md` (**10.609 B**, `sha256-12 57bc32d9f3e8`,
> commit propio `c334533`, verificado en el remoto antes de la primera sonda).
> Instrumento nuevo: `compose/code/c52-el-verbo-partido/` (banco adversarial **8/8** antes de usarse).

### 🥇🥇🥇 El hallazgo que corrige DOS pases seguidos de esta KB

`c51` publicó como titular que la **Morse Fall Scale** tiene *«CERO implementaciones»* y es
*«inalcanzable por nombre en cualquier orden y a cualquier profundidad de top-N»*. **Medido aquí:**

| canal | sonda | resultado |
|---|---|---|
| `search/repositories` | `"morse fall scale"` | **0** (lo que midió `c51`) |
| **`search/code`** | `"escala de morse"` | ✅ **`kauesp0007/calculadoras-de-enfermagem :: morse.html`** |

🔑 **La implementación existe, es MIT verificada por bytes (1.064 B), tiene push de 2026-10-27, y está
internacionalizada en 43 directorios de locale** (`nl/`, `id/`, `ru/`, `it/`, `vi/`, `sv/`, `es/`, `pl/`,
`ja/`…). Es **la Escala de Queda de Morse** con plan de cuidados **NANDA**, confirmado leyendo el `<title>`
y las `meta` del propio fichero. **1.236 ficheros** del repo casan `morse`.
⇒ 🔴 **El cero de `c51` era un artefacto del canal, no un hallazgo. Y la lectura que `c51` construyó
encima —«el vacío es OBEDIENCIA, no hueco»— se apoyaba en un vacío QUE NO EXISTÍA.** La jubilación de
`NG249` sigue siendo real; la inferencia *«por tanto no hay código»* era falsa.

### Agentes y piezas verificadas en este pase

Toda licencia **leída por bytes** y clasificada por **VERBO DE CONCESIÓN** (no por título, no por badge);
existencia por `git ls-remote`; metadatos por `search/repositories` con qualifier `repo:`.

| Nombre | Licencia (bytes) | Descripción | Stars | Último push | Región |
|--------|------------------|-------------|-------|-------------|--------|
| [kauesp0007/calculadoras-de-enfermagem](https://github.com/kauesp0007/calculadoras-de-enfermagem) | MIT (1.064 B) | 🥇 Calculadoras y escalas de enfermería en **43 locales**; trae **Morse** (`morse.html`) y un directorio **`LIVROS_PARA_O_AGENTE_LER`** con normas en Markdown + JSONL y **gate de derechos declarado** | 0 | 2026-10-27 | LATAM |
| [hastimal/open-healthcare-agentic-platform](https://github.com/hastimal/open-healthcare-agentic-platform) | Apache-2.0 (11.357 B) | Plataforma agéntica sanitaria vendor-neutral: LangGraph + MCP + vLLM + OpenTelemetry, auto-hospedada | 3 | 2026-10-28 | Global |
| [gw3d2un92-hub/Open-Source-Autonomous-Medical-Research-AI-Agent-Framework](https://github.com/gw3d2un92-hub/Open-Source-Autonomous-Medical-Research-AI-Agent-Framework) | MIT (1.060 B) | Agentes autónomos de investigación médica sobre PubMed: búsqueda, análisis y síntesis de evidencia | 0 | 2026-11-07 | Global |
| [cqframework/ecqm-content-qicore-2025](https://github.com/cqframework/ecqm-content-qicore-2025) | CC0-1.0 (7.048 B) | 🥇 **El CQL autoritativo de las medidas eCQM de CMS**, incluido `CMS1017FHIRHHFI.cql` (caídas) y `CMS826FHIRHHPI.cql` (úlcera). **Dominio público** | 3 | 2026-05-13 | North America |
| [jim-mckeown/Patient-Bed-Exit-Alarm](https://github.com/jim-mckeown/Patient-Bed-Exit-Alarm) | MIT (1.068 B) | Detección de salida de cama del paciente — la pieza adyacente al plano que SÍ es permisiva | 0 | 2026-11-11 | Global |
| [JuneYaooo/awesome-medical-ai](https://github.com/JuneYaooo/awesome-medical-ai) | CC0-1.0 (6.555 B) | Lista curada de IA médica open source: LLMs, imagen, multi-agente, software clínico | 45 | 2026-12-23 | APAC |
| [NAM-Beyond/Decompte-isocon](https://github.com/NAM-Beyond/Decompte-isocon) | GPL-3.0 (35.149 B) | 🔴 **El ÚNICO repo clínico del plano con licencia**: contador de tiempo acumulado de **aislamiento y contención** en psiquiatría. Copyleft fuerte, sin push desde 2021 | 1 | 2021-07-30 | EMEA |
| [markin98/clinref](https://github.com/markin98/clinref) | 🔴 **SIN FICHERO** (22 grafías) | Referencia clínica rápida en portugués; trae `condutas/agitacao.md` con contención mecánica | 0 | 2026-12-21 | LATAM |
| [UpaBrasicon/chefe-coruja](https://github.com/UpaBrasicon/chefe-coruja) | 🔴 **SIN FICHERO** (22 grafías) | App de enfermería con módulo de contención (`LACUNA-04-CONTENCAO-DIAGNOSTICO.md`) | 0 | 2026-11-25 | LATAM |

**Son 9 filas reales y se dicen como tales.** No se rellena: el plano **no tiene** una capa agéntica de
contención propiamente dicha, y eso se mide abajo, no se disimula aquí.

### ⛔ Capa de corrección — una fila que ESTA KB publicó y que su propia sonda habría borrado

[`SamuelSchmidgall/AgentClinic`](https://github.com/SamuelSchmidgall/AgentClinic) está catalogado en este
fichero como **MIT**. Con la sonda de 4 grafías (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`)
devuelve **ausencia**. Con las **22 grafías** aparece: sirve **`LICENSE.txt` = 1.074 B**, MIT genuina por
verbo. ⇒ **La fila es CORRECTA; la sonda corta era la defectuosa.** Es la reproducción en `healthcare`
del defecto que `financial` `48-L3` midió: **`raw` es CASE-SENSITIVE y una sonda corta MANUFACTURA
ausencias.** Ninguna fila se retira por esto; se retira la sonda corta.
