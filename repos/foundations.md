---
industry: healthcare
region: Global
updated: 2026-12-24
---

# 🏗️ Repos fundacionales — Healthcare

> Bases sobre las que construir: interoperabilidad, imagen médica, NLP clínico y datos sintéticos.
> Licencia verificada por bytes; existencia por `git ls-remote`. Última verificación: 2026-11-21.
>
> Este archivo **estaba vacío** en el remoto (una sola fila `| — | — | Por completar | — |`
> desde 2026-07-02). Las 20 filas siguientes son su primer contenido real.

## Interoperabilidad / FHIR — la capa que todo agente clínico necesita

| Repo | Licencia | Descripción | Stars | Último push | Región |
|------|----------|-------------|-------|-------------|--------|
| [medplum/medplum](https://github.com/medplum/medplum) | Apache-2.0 | Backend y plataforma FHIR-native completa (auth, subscripciones, bots); el open core más adoptable para construir encima | 2807 | 2026-11-21 | Global |
| [hapifhir/hapi-fhir](https://github.com/hapifhir/hapi-fhir) | Apache-2.0 | Implementación de referencia de FHIR en Java; el servidor FHIR de facto | 2448 | 2026-11-21 | Global |
| [microsoft/fhir-server](https://github.com/microsoft/fhir-server) | MIT | Servidor FHIR en .NET (base del Azure Health Data Services OSS) | 1396 | 2026-11-21 | North America |
| [gematik/api-erp](https://github.com/gematik/api-erp) | Apache-2.0 | **Especificación oficial** de la API de e-receta alemana, publicada por la agencia nacional de salud digital | 116 | 2026-11-20 | EMEA |
| [gematik/api-ePA](https://github.com/gematik/api-ePA) | Apache-2.0 | **Especificación oficial** de la historia clínica electrónica alemana (ePA) | 60 | 2025-11-20 | EMEA |
| [ma3u/MinimumViableHealthDataspacev2](https://github.com/ma3u/MinimumViableHealthDataspacev2) | Apache-2.0 | Implementación de referencia del European Health Data Space con grafo de conocimiento FHIR R4 | 11 | 2026-11-20 | EMEA |
| [Precisa-Saude/fhir-brasil](https://github.com/Precisa-Saude/fhir-brasil) | Apache-2.0 | Toolkit FHIR R4 brasileño (TypeScript): cliente RNDS con mTLS + **sandbox local de desarrollo** | 1 | 2026-11-20 | LATAM |
| [Voa-Health/rnds](https://github.com/Voa-Health/rnds) | Apache-2.0 | RNDS brasileña: identificadores, códigos y validación FHIR como lib Python, CLI **y servidor MCP para agentes** | 0 | 2026-11-18 | LATAM |
| [IgMiras/rnds-br-connect](https://github.com/IgMiras/rnds-br-connect) | Apache-2.0 | Framework Java que construye y valida documentos FHIR para la RNDS con mapeo de terminología enchufable | 1 | 2026-11-13 | LATAM |
| [kyriosdata/rnds](https://github.com/kyriosdata/rnds) | Apache-2.0 | Utilidades de integración RNDS en Java (sin push desde 2024-08; referencia, no base) | 51 | 2024-08-28 | LATAM |

> ⚠️ Los cuatro repos RNDS son **comunitarios, no oficiales**: cada uno declara explícitamente
> no estar afiliado al Ministério da Saúde ni al DATASUS. La RNDS no publica un paquete FHIR
> versionado, así que los perfiles se capturan de Simplifier. La acreditación DATASUS y el
> certificado ICP-Brasil siguen siendo responsabilidad del integrador.
> Esto contrasta con **gematik**, que sí es la agencia oficial alemana publicando bajo Apache-2.0.

## Imagen médica

| Repo | Licencia | Descripción | Stars | Último push | Región |
|------|----------|-------------|-------|-------------|--------|
| [Project-MONAI/MONAI](https://github.com/Project-MONAI/MONAI) | Apache-2.0 | Framework de deep learning para imagen médica (PyTorch); el estándar del dominio | 8858 | 2026-11-18 | Global |
| [TorchIO-project/torchio](https://github.com/TorchIO-project/torchio) | Apache-2.0 | Preprocesado y augmentation de imágenes médicas volumétricas | 2457 | 2026-11-13 | Global |
| [pydicom/pydicom](https://github.com/pydicom/pydicom) | MIT (con excepciones) | Lectura/escritura DICOM en Python puro. El LICENSE (3140 B) dice *"Except for portions outlined below, pydicom is released under an MIT license"*: GitHub lo reporta como NOASSERTION, pero el cuerpo es MIT con porciones de terceros acotadas | 2238 | 2026-11-20 | Global |

## NLP clínico y modelos médicos

| Repo | Licencia | Descripción | Stars | Último push | Región |
|------|----------|-------------|-------|-------------|--------|
| [maziyarpanahi/openmed](https://github.com/maziyarpanahi/openmed) | Apache-2.0 | NER clínico y **de-identificación de PII** local-first — la pieza que habilita trabajar sin enviar PHI a una API | 5833 | 2026-11-20 | Global |
| [sunlabuiuc/PyHealth](https://github.com/sunlabuiuc/PyHealth) | MIT | Toolkit de ML sanitario (UIUC): pipelines sobre MIMIC/eICU/OMOP | 1703 | 2026-11-20 | North America |
| [medspacy/medspacy](https://github.com/medspacy/medspacy) | MIT | NLP clínico sobre spaCy (negación, contexto, secciones) | 688 | 2026-06-04 | North America |
| [aphp/edsnlp](https://github.com/aphp/edsnlp) | BSD-3-Clause | NLP clínico **en francés**, de Assistance Publique – Hôpitaux de Paris | 168 | 2026-11-20 | EMEA |
| [apache/ctakes](https://github.com/apache/ctakes) | Apache-2.0 | Plataforma de NLP clínico de la Apache Software Foundation (UIMA) | 142 | 2026-11-04 | Global |
| [EPFLiGHT/FullyOpenMeditron](https://github.com/EPFLiGHT/FullyOpenMeditron) | Apache-2.0 | Corpus médico de entrenamiento **auditado por clínicos** y protocolo de evaluación abierta (EPFL LiGHT) | 19 | 2026-11-17 | EMEA |

## Datos sintéticos y modelo común — cómo se prueba sin PHI

| Repo | Licencia | Descripción | Stars | Último push | Región |
|------|----------|-------------|-------|-------------|--------|
| [synthetichealth/synthea](https://github.com/synthetichealth/synthea) | Apache-2.0 | Generador de pacientes sintéticos con historia longitudinal completa, exportable a FHIR. **Resuelve el primer bloqueo de todo engagement clínico: no se puede probar sobre datos reales de paciente** | 3472 | 2026-11-20 | Global |
| [OHDSI/Atlas](https://github.com/OHDSI/Atlas) | Apache-2.0 | UI de cohortes y analítica sobre el modelo común OMOP | 340 | 2026-09-16 | Global |

> `OHDSI/CommonDataModel` **no tiene archivo de licencia** (README 200 como control).
> Un ciclo anterior lo registró como `OMOP-CDM (Apache-2.0)`. La especificación OMOP es
> usable, pero el repo no la otorga por escrito: usar `OHDSI/Atlas` (Apache-2.0 verificado)
> como punto de entrada citable.

---
*Ver también: `verticals/solutions.md` para plataformas verticales completas.*

---

## Pase 2026-11-22 — la capa de formato de la facturación sanitaria

> Todas las licencias de abajo verificadas por bytes contra
> `raw.githubusercontent.com/<slug>/HEAD/<fichero>`; existencia por `git ls-remote`.
> Los NOASSERTION de GitHub se resolvieron abriendo el fichero: **8 de 8 resultaron
> permisivas genuinas**, acumulando la racha que abrió el ciclo 5.

Esta capa faltaba por completo en la KB. Es la capa de **formato** del ciclo de ingresos: X12,
HL7 v2 y los servidores de terminología. Es madura, permisiva y mantenida, y es exactamente lo
que **no hay que volver a escribir** en un *engagement*.

### X12 / EDI — el sobre de la reclamación sanitaria

| Nombre | Licencia | Bytes | Descripción | Stars | Push |
|--------|----------|-------|-------------|-------|------|
| [indice-co/EDI.Net](https://github.com/indice-co/EDI.Net) | MIT | 1074 | Serializador/deserializador EDI para .NET (X12, EDIFACT, TRADACOMS) | 491 | 2025-12 |
| [kputnam/stupidedi](https://github.com/kputnam/stupidedi) | BSD-3-Clause | 1483 | Parseo, generación y validación de X12 en Ruby; cláusula de *endorsement* presente | 293 | 2026-09 |
| [azoner/pyx12](https://github.com/azoner/pyx12) | BSD-3-Clause | 1426 | Validador y traductor X12↔XML en Python, orientado a 837/835 HIPAA | 190 | 2026-11 |
| [BerryWorksSoftware/edireader](https://github.com/BerryWorksSoftware/edireader) | GPL-3.0 | 35142 | Parser EDI en Java, muy usado para 837; **copyleft: no incorporar al entregable** | 142 | 2026-10 |
| [olmelabs/EdiEngine](https://github.com/olmelabs/EdiEngine) | MIT | 1065 | Motor EDI X12 en .NET con validación de esquemas | 109 | 2023-11 |
| [imsweb/x12-parser](https://github.com/imsweb/x12-parser) | BSD-3-Clause | 1577 | Parser X12 en Java de Information Management Services | 99 | 2026-06 |

### HL7 v2 — el formato que sigue moviendo los hospitales

| Nombre | Licencia | Bytes | Descripción | Stars | Push |
|--------|----------|-------|-------------|-------|------|
| [crs4/hl7apy](https://github.com/crs4/hl7apy) | MIT | 1054 | Librería HL7 v2 en Python del CRS4; GitHub la marcaba NOASSERTION | 284 | 2026-11 |
| [senaranya/HL7](https://github.com/senaranya/HL7) | MIT | 1082 | Parser HL7 v2 ligero en Python | 202 | 2026-10 |
| [Efferent-Health/HL7-V2](https://github.com/Efferent-Health/HL7-V2) | MIT | 1081 | Parser HL7 v2 en .NET, mantenido | 104 | 2026-11 |

### Terminología — servidores permisivos, contenido que **no** lo es

Léase junto a la advertencia de abajo: el **código** de estos servidores es Apache-2.0; el
**contenido** que sirven tiene su propia licencia y su propio coste.

| Nombre | Licencia | Bytes | Descripción | Stars | Push |
|--------|----------|-------|-------------|-------|------|
| [IHTSDO/snowstorm](https://github.com/IHTSDO/snowstorm) | Apache-2.0 | 9939 | Servidor de terminología SNOMED CT **oficial de SNOMED International**; sirve la edición internacional y ~14 nacionales | 401 | 2026-11 |
| [b2ihealthcare/snow-owl](https://github.com/b2ihealthcare/snow-owl) | Apache-2.0 | 11357 | Servidor de terminología multi-esquema (SNOMED, LOINC, ICD) con autoría; refs=2105 | 292 | 2026-07 |
| [StefanoTrv/simple_icd_10_CM](https://github.com/StefanoTrv/simple_icd_10_CM) | MIT | 1078 | Acceso programático al árbol ICD-10-CM completo | 94 | 2026-02 |
| [bryand1/icd10-cm](https://github.com/bryand1/icd10-cm) | MIT | 1052 | ICD-10-CM como librería consultable; texto MIT clásico sin línea de título | 97 | 2023-09 |

### ⚠️ La licencia del CÓDIGO no es la licencia del CONTENIDO

Este es el hallazgo que explica el hueco del ciclo 5 mejor que el propio ciclo 5. Un formato
abierto puede transportar un **conjunto de códigos propietario**, y la obligación de licencia
viaja con el contenido, no con el repositorio:

| Conjunto de códigos | Estado | Qué implica para el entregable |
|---------------------|--------|-------------------------------|
| **ICD-10-CM** | Dominio público (CMS / NCHS; los CDC publican cada actualización en PDF y XML) | Libre. Es donde deben ir los componentes abiertos. |
| **CPT** | **Copyright de la AMA, con cuotas por usuario.** Un calendario de licencias de 2026 cita ~18,50 USD/usuario para «CPT Standard»; otra fuente más antigua da 14 USD. Cifras en conflicto: citar la dirección, no el punto | Incorporar o redistribuir el conjunto CPT en un producto **exige licencia de la AMA**. Teclear un código CPT en una reclamación para facturar no la exige. |
| **SNOMED CT** | Licencia de Afiliado **obligatoria incluso donde es gratis**. Gratis en los 54 países Miembros (y en países de renta baja y proyectos de investigación cualificados); **con cuotas fuera**, calculadas por banda de renta del Banco Mundial. **Una licencia por país** | Un despliegue multi-país necesita una licencia por territorio. Afecta al coste de un *rollout* regional, no solo al legal. |
| **LOINC** | Gratis con registro de licencia | Sin fricción práctica. |

**La consecuencia comercial:** no puede existir una plataforma open source permisiva de ciclo
de ingresos de extremo a extremo en EE. UU., porque **su salida se expresa obligatoriamente en
CPT**, que es propietario. El hueco que el ciclo 5 llamó «la mayor oportunidad de
construir-frente-a-comprar» no es un descuido del mercado: es una **imposibilidad de
licenciamiento** en la capa del conjunto de códigos. No se puede comprar abierto y tampoco se
puede construir abierto sin pasar por la AMA.

Eso no cierra el negocio: lo **reubica**. El cliente licencia el conjunto de códigos (ya lo
hace para facturar) y Globant construye la capa de juicio encima. Lo que no se debe prometer
es un entregable «todo open source» que toque CPT.

> Nota de litigio: en 2026 hay una disputa viva sobre si el CPT debería estar en dominio
> público. **No está resuelta.** No construir un caso de negocio sobre que se resuelva.

### FHIR en volumen y clientes — piezas que faltaban

| Nombre | Licencia | Bytes | Descripción | Stars/Forks | Push |
|--------|----------|-------|-------------|-------------|------|
| [cds-hooks/docs](https://github.com/cds-hooks/docs) | Apache-2.0 | 11357 | Especificación CDS Hooks: el punto de enganche de un agente en el flujo clínico | 180★/67f | 2026-11 |
| [Vermonster/fhir-kit-client](https://github.com/Vermonster/fhir-kit-client) | MIT | 1071 | Cliente FHIR en JS/TS, maduro y mantenido | 188★/42f | 2026-10 |
| [google/bulk_fhir_tools](https://github.com/google/bulk_fhir_tools) | Apache-2.0 | 11358 | Herramientas de Bulk FHIR Export de Google | 68★/10f | 2024-12 |
| [microsoft/fhir-loader](https://github.com/microsoft/fhir-loader) | MIT | 1141 | Carga masiva de recursos FHIR; 43 forks sobre 56 estrellas | 56★/43f | 2025-09 |
| [smart-on-fhir/sample-bulk-fhir-datasets](https://github.com/smart-on-fhir/sample-bulk-fhir-datasets) | Apache-2.0 | 11357 | Datasets Bulk FHIR de muestra de SMART, sin PHI | 48★/5f | 2026-10 |

---

## Pase 2026-11-25 — imagen médica y salud pública: los dos planos que faltaban

Dos capas enteras que la KB no tenía y que son, medidas, **las más grandes del open source
sanitario**. Todas las cifras medidas el 2026-11-25; toda licencia confirmada abriendo el fichero.

### Imagen médica — capa de modelo y de visor: permisiva y enorme

| Repo | Licencia | Bytes lic. | Descripción | ★/forks | Último push |
|---|---|---|---|---|---|
| [MIC-DKFZ/nnUNet](https://github.com/MIC-DKFZ/nnUNet) | Apache-2.0 | 11428 | Segmentación médica auto-configurable; la referencia contra la que se comparan los demás | 9069★/2521f | 2026-11-25 |
| [Project-MONAI/MONAI](https://github.com/Project-MONAI/MONAI) | Apache-2.0 | 11357 | Framework de *deep learning* para imagen médica; estándar de facto del sector | 8865★/1735f | 2026-11-25 |
| [OHIF/Viewers](https://github.com/OHIF/Viewers) | MIT | 1087 | Visor DICOM web *zero-footprint* de la Open Health Imaging Foundation; habla DICOMweb con cualquier archivo | 4424★/**4395f** | 2026-11-24 |
| [wasserth/TotalSegmentator](https://github.com/wasserth/TotalSegmentator) | Apache-2.0 | 11357 | Segmentación de ~120 estructuras anatómicas en TC/RM, lista para usar | 3183★/507f | 2026-11-25 |
| [pydicom/pydicom](https://github.com/pydicom/pydicom) | MIT con porciones (3140 B) | 3140 | Lectura/escritura DICOM en Python. El metadato decía `NOASSERTION`; el fichero dice MIT salvo porciones acotadas | 2241★/570f | 2026-11-24 |
| [InsightSoftwareConsortium/ITK](https://github.com/InsightSoftwareConsortium/ITK) | Apache-2.0 | 11357 | Toolkit de segmentación y registro, base de media industria de imagen | 1677★/763f | 2026-11-25 |
| [Project-MONAI/research-contributions](https://github.com/Project-MONAI/research-contributions) | Apache-2.0 | 11357 | Implementaciones de referencia (Swin UNETR y otras) sobre MONAI | 1227★/389f | 2026-11-01 |
| [cornerstonejs/cornerstone3D](https://github.com/cornerstonejs/cornerstone3D) | MIT | 1083 | Librería de renderizado sobre la que está construido OHIF | 1174★/542f | 2026-11-25 |
| [Project-MONAI/MONAILabel](https://github.com/Project-MONAI/MONAILabel) | Apache-2.0 | 11357 | Etiquetado asistido por IA con *plugin* para OHIF y 3D Slicer | 918★/281f | 2026-11-25 |
| [Project-MONAI/model-zoo](https://github.com/Project-MONAI/model-zoo) | Apache-2.0 | 11357 | Modelos preentrenados empaquetados en formato MONAI *bundle* | 350★/111f | 2026-11-23 |
| [InsightSoftwareConsortium/ITKElastix](https://github.com/InsightSoftwareConsortium/ITKElastix) | Apache-2.0 | 11357 | Registro de imagen (elastix) empaquetado para Python | 293★/30f | 2026-11-20 |
| [QIICR/dcmqi](https://github.com/QIICR/dcmqi) | BSD-3-Clause | 1500 | Convierte resultados de segmentación a objetos DICOM válidos: **la pieza que hace interoperable la salida de un modelo** | 282★/69f | 2026-11-16 |
| [Project-MONAI/monai-deploy-app-sdk](https://github.com/Project-MONAI/monai-deploy-app-sdk) | Apache-2.0 | 11357 | Empaqueta un modelo MONAI como aplicación de inferencia desplegable | 146★/72f | 2026-10-28 |

### ⚠️ Imagen médica — capa de archivo y servidor: **copyleft o sin licencia**

Esta tabla es la razón por la que el plano de imagen necesita una decisión de arquitectura y no
sólo una de modelo. Es el hallazgo central del pase; ver P13 en `compose/patterns.md`.

| Repo | Licencia **confirmada abriendo el fichero** | Qué implica en un entregable de cliente |
|---|---|---|
| [jodogne/OrthancMirror](https://github.com/jodogne/OrthancMirror) | **GPL-3.0** (`COPYING`, 35148 B) | Orthanc es el PACS ligero de referencia, pero es **copyleft fuerte**. Espejo en GitHub del proyecto de UCLouvain (`orthanc-server/orthanc` **no existe**, refs=0). Utilizable **sólo como proceso separado tras DICOMweb**, nunca enlazado ni incorporado |
| [dcm4che/dcm4che](https://github.com/dcm4che/dcm4che) | **Mozilla Public License** (`LICENSE.txt`, 25755 B) | Toolkit DICOM de grado industrial, el de los despliegues grandes. Copyleft débil **por fichero**: compatible con producto comercial si no se modifican sus ficheros. 1468★/720f, push 2026-11-19 |
| [Slicer/Slicer](https://github.com/Slicer/Slicer) | **Licencia propia estilo BSD** (`License.txt`, 10514 B) | «3D Slicer Contribution and Software License Agreement v1.0» del Brigham and Women's Hospital. Es **permisiva en espíritu pero no es una licencia OSI estándar**: requiere lectura legal antes de incorporarla. 2745★/813f |
| [fo-dicom/fo-dicom](https://github.com/fo-dicom/fo-dicom) | ⚠️ **ningún fichero de licencia encontrado** (9 variantes de nombre probadas; metadato `NOASSERTION`) | Librería DICOM de .NET muy usada (1220★/671f). Sin fichero de licencia localizable **no entra en un entregable**; si se necesita .NET, resolver la licencia con el proyecto antes de comprometerla |

### Salud pública y despliegue nacional — el bloque de menos estrellas y más instalaciones

| Repo | Licencia | Bytes lic. | Descripción | ★/forks | Último push |
|---|---|---|---|---|---|
| [dhis2/dhis2-core](https://github.com/dhis2/dhis2-core) | BSD-3-Clause | 1517 | Sistema de información sanitaria de referencia mundial; ministerios de salud de **más de 80 países**. Copyright Universidad de Oslo 2004-2025 | 361★/**411f** | 2026-11-25 |
| [dimagi/commcare-hq](https://github.com/dimagi/commcare-hq) | BSD-3-Clause | 1532 | Plataforma de agentes comunitarios de salud desplegada en países de renta baja y media | 527★/240f | 2026-11-25 |
| [dhis2/dhis2-android-capture-app](https://github.com/dhis2/dhis2-android-capture-app) | BSD-3-Clause | 1517 | Captura de datos DHIS2 en Android, con funcionamiento sin conexión | 66★/**142f** | 2026-11-25 |

### La razón estrellas/forks separa **sistemas desplegados** de **librerías** — refinamiento del ciclo 6

El ciclo 6 estableció que una razón ★/forks cercana a 1 indica gente que despliega y por encima
de ~50 atención sin uso. Este pase, con 30 repos medidos de golpe, muestra que la métrica dice
algo más preciso, y es útil para leer cualquier industria:

| Razón ★/forks | Qué es, medido | Ejemplos de este pase |
|---|---|---|
| **< 1** (más forks que estrellas) | **Sistema que instituciones operan.** Cada fork es un despliegue con parches locales. Pocas estrellas porque su público no son desarrolladores que navegan GitHub | openmrs-core 0,44 · OpenELIS-Global-2 0,43 · Bahmni 0,48 · canvas-hyperscribe 0,43 · dhis2-android 0,46 · dhis2-core 0,88 |
| **≈ 1** | Infraestructura que se despliega y además se mira | **OHIF/Viewers 1,006** (4424★/4395f) · HL7-DaVinci/test-ehr 0,7 |
| **3 – 6** | **Librería o modelo de adopción legítima.** Mucha gente la usa como dependencia, poca la bifurca | nnU-Net 3,6 · MONAI 5,1 · TotalSegmentator 6,3 · synthea 3,6 |
| **> 50** | Atención sin uso | `fabric-mlv-...-starter` **149** (149★/1f) |

La lectura operativa: **una razón baja no es señal de proyecto pequeño, es señal de proyecto
operado.** DHIS2 tiene 361 estrellas y lo usan los ministerios de salud de 80 países. Si se
descarta por número de estrellas, se descarta el sistema sanitario de medio mundo.

### Verificación de lo que ya estaba — la ley del ciclo 5 se confirma por quinta vez

«Medir sale barato, heredar sale caro.» Re-medido hoy contra lo que el ciclo 6 anotó el 22-nov:

| Repo | Ciclo 6 (2026-11-22) | Hoy (2026-11-25) | Veredicto |
|---|---|---|---|
| [cqframework/clinical-reasoning](https://github.com/cqframework/clinical-reasoning) | 52★/46f | 52★/46f | **exacto** |
| [HL7-DaVinci/prior-auth](https://github.com/HL7-DaVinci/prior-auth) | 38★/24f | 38★/24f | **exacto** |
| [IHTSDO/snowstorm](https://github.com/IHTSDO/snowstorm) | 401★ | 401★ | **exacto** |
| [synthetichealth/synthea](https://github.com/synthetichealth/synthea) | 3477★ | 3487★ | +10 en 3 días, coherente |
| [medplum/medplum](https://github.com/medplum/medplum) | 2812★ | 2818★ | +6, coherente |
| [maziyarpanahi/openmed](https://github.com/maziyarpanahi/openmed) | 5833★ | 5845★ | +12, coherente |
| [genomoncology/biomcp](https://github.com/genomoncology/biomcp) | 683★ | 685★ | +2, coherente |
| [FreedomIntelligence/OpenClaw-Medical-Skills](https://github.com/FreedomIntelligence/OpenClaw-Medical-Skills) | 3120★, sin licencia, sin push desde 2026-07-21 | 3128★, **sigue sin licencia**, sigue sin push | reconfirmado: el repo médico con más estrellas de los inutilizables |

Añadidos de contexto medidos hoy: [hapifhir/hapi-fhir](https://github.com/hapifhir/hapi-fhir)
2454★/1515f (Apache-2.0) y [openmrs/openmrs-core](https://github.com/openmrs/openmrs-core)
2002★/**4501f** — la razón 0,44 más extrema de la KB.

### Capa de NLP clínico en español — el hueco (c) **se refina, no se cierra**

El ciclo 6 lo dejó abierto «sin hallazgos nuevos». Hay activos, y medirlos explica por qué el
hueco sigue siendo un hueco:

| Repo / recurso | Licencia | ★/forks | Último push | Estado real |
|---|---|---|---|---|
| [PlanTL-GOB-ES/lm-biomedical-clinical-es](https://github.com/PlanTL-GOB-ES/lm-biomedical-clinical-es) | Apache-2.0 | 28★/2f | **2022-11-16** | Modelos biomédico-clínicos en español del Gobierno de España, corpus >1 000 M de tokens. **Permisivo pero abandonado hace cuatro años**; los pesos siguen vivos en Hugging Face |
| [lcampillos/medspaner](https://github.com/lcampillos/medspaner) | ⚠️ **GPL-3.0** | 8★/1f | 2025-03-03 | NER médico en español con corpus anotado. **Copyleft y diminuto** |

Es decir: lo permisivo está muerto y lo vivo es copyleft y de un solo autor. Para un grupo
hospitalario hispanohablante **sigue siendo trabajo a medida con pocos competidores**, y ahora
se puede decir exactamente por qué. Recursos adicionales localizados pero no verificados aquí
por no ser repos: ClinText-SP y RigoBERTa Clinical (arXiv 2503.18594), y los corpus SPACCC,
MEDDOCAN, CodiEsp y E3C.

### Tooling de ABDM (India) — el hueco (f) era en parte **un artefacto del canal de búsqueda**

El ciclo 6 concluyó que India «tiene pila nacional de salud digital y prácticamente ninguna
herramienta permisiva que la hable», a partir de una consulta que devolvió 1 resultado. Medido
por organización en lugar de por palabras clave, la National Health Authority **sí publica**:

| Repo | Licencia | ★/forks | Último push | Nota |
|---|---|---|---|---|
| [NHA-ABDM/ABDM-wrapper](https://github.com/NHA-ABDM/ABDM-wrapper) | **Apache-2.0** (11357 B) | invisible a `search` | existencia por `ls-remote`: **refs=37** | Envoltorio oficial de las APIs de ABDM. **`org:NHA-ABDM` devuelve 7 repos y este no está entre ellos**: séptimo falso negativo de `search` registrado en la KB |
| [NHA-ABDM/UHI](https://github.com/NHA-ABDM/UHI) | CC0-1.0 | 164★/43f | 2024-09-05 | Unified Health Interface. Dominio público pero **parado desde 2024** |
| [NHA-ABDM/ABDM-ABHA-APP](https://github.com/NHA-ABDM/ABDM-ABHA-APP) | MIT | 8★/8f | 2023-11-03 | App de identidad sanitaria ABHA |
| [NHA-ABDM/ABDM-MOCK-HIP](https://github.com/NHA-ABDM/ABDM-MOCK-HIP) | MIT | 3★/2f | 2023-11-03 | HIP simulado: útil como *fixture* de desarrollo |
| [NHA-ABDM/nhcx](https://github.com/NHA-ABDM/nhcx) | ⚠️ sin licencia | 5★/0f | 2024-09-27 | National Health Claims Exchange |

Conclusión corregida y más útil que la del ciclo 6: **India publica tooling oficial permisivo
—incluido un envoltorio Apache-2.0— pero está mayormente parado desde 2024 y una parte no tiene
licencia.** No es ausencia de material, es material oficial sin mantener. Eso cambia la
propuesta: no hay que construir desde cero, hay que **adoptar y mantener** lo que la NHA ya
publicó, que es un encargo más pequeño y más defendible. Y el contraste con el hueco (b) del
NHS se afina: el NHS publica **sin licencia**; India publica **con licencia y sin mantenimiento**.

---

## Pase 2026-11-25 (c8) — uso secundario del dato: el stack OMOP/OHDSI y el substrato genómico

Plano nuevo en la KB. Dos bloques: el **modelo común de datos observacionales** (OMOP) con su
ecosistema de análisis, y el **substrato genómico**, que el EHDS aplaza a 2031 y por tanto es el
de plazo más largo del sector. Todas las cifras **medidas 2026-11-25**; toda licencia **abierta**.

### Stack OMOP/OHDSI — `org:OHDSI` = **398 repos**

| Repo | Papel en el stack | Licencia (canal) | ★/forks | Último push |
|---|---|---|---|---|
| [OHDSI/CommonDataModel](https://github.com/OHDSI/CommonDataModel) | La especificación del modelo: DDL por dialecto de base de datos | Apache-2.0 (`DESCRIPTION`) | 1 103★/518f | 2026-10-28 |
| [OHDSI/Broadsea](https://github.com/OHDSI/Broadsea) | **Por aquí se empieza**: todo el stack en Docker Compose | Apache-2.0 (11358 B) | 94★/81f | 2026-11-10 |
| [OHDSI/Atlas](https://github.com/OHDSI/Atlas) | Interfaz de cohortes, caracterización y estudios | Apache-2.0 (11358 B) | 340★/155f | 2026-09-16 |
| [OHDSI/WebAPI](https://github.com/OHDSI/WebAPI) | Backend REST de Atlas. **Razón 0,83: más forks que estrellas** | Apache-2.0 (11325 B) | 154★/185f | 2026-11-23 |
| [OHDSI/WhiteRabbit](https://github.com/OHDSI/WhiteRabbit) | Escaneo del origen + **Rabbit-in-a-Hat** (módulo interno) para diseñar el ETL | Apache-2.0 (11346 B) | 230★/103f | 2026-10-13 |
| [OHDSI/Usagi](https://github.com/OHDSI/Usagi) | Mapeo de códigos locales a conceptos estándar. **La herramienta del cuello de botella LATAM** | Apache sólo en README ⚠️ | 122★/35f | 2026-05-26 |
| [OHDSI/Vocabulary-v5.0](https://github.com/OHDSI/Vocabulary-v5.0) | Código que **construye** el vocabulario | **Unlicense** (1210 B, dominio público) ⚠️ ver nota | 276★/76f | 2026-11-23 |
| [OHDSI/Athena](https://github.com/OHDSI/Athena) | Descarga de vocabularios | ⚠️ **sin licencia localizable** | 80★/25f | 2026-09-02 |
| [OHDSI/DataQualityDashboard](https://github.com/OHDSI/DataQualityDashboard) | **El entregable que se factura**: batería sistemática de comprobaciones de calidad sobre el CDM, con informe | Apache-2.0 (`DESCRIPTION`) | 195★/124f | 2026-11-23 |
| [OHDSI/Achilles](https://github.com/OHDSI/Achilles) | Caracterización y perfilado de la base convertida | Apache-2.0 (`DESCRIPTION`) | 156★/138f | 2026-10-09 |
| [OHDSI/ETL-Synthea](https://github.com/OHDSI/ETL-Synthea) | Synthea → OMOP. **La pierna firme para construir sin datos reales** | Apache-2.0 (`DESCRIPTION`) | 131★/80f | 2026-03-23 |
| [OHDSI/PatientLevelPrediction](https://github.com/OHDSI/PatientLevelPrediction) | Modelos predictivos con protocolo estandarizado | Apache-2.0 (`DESCRIPTION`) | 227★/97f | 2026-11-24 |
| [OHDSI/CohortMethod](https://github.com/OHDSI/CohortMethod) | Estimación de efectos comparativos | Apache-2.0 (`DESCRIPTION`) | 94★/69f | 2026-11-25 |
| [OHDSI/Strategus](https://github.com/OHDSI/Strategus) | Ejecución de estudios en red. **Razón 0,81** | Apache-2.0 (`DESCRIPTION`) | 13★/16f | 2026-11-24 |
| [OHDSI/Hades](https://github.com/OHDSI/Hades) | Índice del conjunto de paquetes R del ecosistema | Apache-2.0 | 32★/19f | 2026-10-05 |
| [OHDSI/SqlRender](https://github.com/OHDSI/SqlRender) | Traduce un SQL a 10+ dialectos. **Razón 0,99** | Apache-2.0 | 90★/91f | 2026-10-19 |
| [OHDSI/DatabaseConnector](https://github.com/OHDSI/DatabaseConnector) | Conexión homogénea. **Razón 0,60, la más baja del pase** | Apache-2.0 (`DESCRIPTION`) | 58★/96f | 2026-10-19 |
| [OHDSI/Capr](https://github.com/OHDSI/Capr) | Definición de cohortes **como código** (versionable, revisable en PR) | Apache-2.0 | 24★/20f | 2026-09-23 |
| [OHDSI/OncologyWG](https://github.com/OHDSI/OncologyWG) | Extensión oncológica del CDM | Apache-2.0 | 68★/24f | 2026-10-30 |
| [OHDSI/MIMIC](https://github.com/OHDSI/MIMIC) | ETL de MIMIC a OMOP: dataset de UCI de referencia | Apache-2.0 | 101★/42f | 2026-08-21 |
| [OHDSI/Criteria2Query](https://github.com/OHDSI/Criteria2Query) | Lenguaje natural → cohorte. **Precursor agéntico oficial** | Apache-2.0 (11357 B) | 81★/22f | 2026-03-01 |
| [OHDSI/Perseus](https://github.com/OHDSI/Perseus) | ETL a OMOP por interfaz web | Apache-2.0 | 44★/12f | 2023-11-10 ⚠️ parado |

> ⚠️ **`Vocabulary-v5.0` es Unlicense, y eso es sobre el CÓDIGO, no sobre el CONTENIDO.** El
> vocabulario cargado incorpora SNOMED CT, CPT y otros conjuntos **con sus propias
> obligaciones**. Que los scripts de construcción sean dominio público **no dice nada** sobre
> redistribuir el vocabulario resultante. Es la misma trampa que el ciclo 6 documentó con CPT,
> ahora en el plano de investigación. Ver `compose/patterns.md` P11 y P19.

### Substrato genómico — plazo EHDS: **2031-03-26**

| Repo | Papel | Licencia (fichero abierto) | ★/forks | Último push |
|---|---|---|---|---|
| [nextflow-io/nextflow](https://github.com/nextflow-io/nextflow) | Motor de workflows de facto en bioinformática | Apache-2.0 | 3 535★/825f | 2026-11-25 |
| [nf-core/sarek](https://github.com/nf-core/sarek) | Pipeline de variantes germinales y somáticas listo para producción. **Razón 1,11** | MIT | 623★/564f | 2026-11-23 |
| [broadinstitute/gatk](https://github.com/broadinstitute/gatk) | El estándar de llamada de variantes | Apache-2.0 (`LICENSE.TXT`, 10966 B) | 2 013★/632f | 2026-11-25 |
| [samtools/samtools](https://github.com/samtools/samtools) | Manipulación de alineamientos SAM/BAM/CRAM | **MIT/Expat** (1706 B) | 1 983★/629f | 2026-11-12 |
| [samtools/htslib](https://github.com/samtools/htslib) | La librería C que sostiene todo lo anterior | MIT/Expat, excepción acotada en `cram/` (3540 B) | 961★/490f | 2026-11-25 |
| [galaxyproject/galaxy](https://github.com/galaxyproject/galaxy) | Plataforma de análisis con interfaz para no programadores. **Razón 1,59** | **MIT** (1590 B) | 1 902★/1 196f | 2026-11-25 |
| [hail-is/hail](https://github.com/hail-is/hail) | Genómica a escala poblacional sobre Spark | MIT | 1 082★/268f | 2026-11-24 |
| [scverse/scanpy](https://github.com/scverse/scanpy) | Análisis de célula única | BSD-3-Clause | 2 622★/810f | 2026-11-24 |
| [sigven/pcgr](https://github.com/sigven/pcgr) | **Interpretación clínica** de variantes en cáncer con informe | MIT | 285★/51f | 2026-11-10 |
| [Illumina/hap.py](https://github.com/Illumina/hap.py) | Benchmarking de variantes: **el oráculo** del plano | BSD + MIT (3507 B) | 474★/136f | 2023-12-07 |
| [ga4gh/vrs](https://github.com/ga4gh/vrs) | Especificación GA4GH de representación de variantes | Apache-2.0 | 101★/43f | 2026-11-24 |
| [ga4gh-beacon/beacon-v2](https://github.com/ga4gh-beacon/beacon-v2) | Protocolo de descubrimiento federado de datos genómicos | CC0-1.0 | 36★/21f | 2026-11-25 |

**Por qué importa el oráculo:** `hap.py` con los *truth sets* de GA (Genome in a Bottle) permite
dar precisión/sensibilidad **numéricas** de un pipeline. Es, estructuralmente, lo mismo que el
ciclo financiero encontró con QuantLib/ORE en valoración: **cuando existe oráculo, el entregable
defendible es el benchmark diferencial**, no la demo. Ver `compose/patterns.md` P20.

### Nota de método: el canal de licencia depende del lenguaje

Diez repos de la primera tabla aparecen como **`NONE`** en el metadato de GitHub y **los diez son
Apache-2.0** declarada en el `DESCRIPTION` de R. Una puerta que sólo lea `LICENSE` descarta el
stack HADES completo. Orden correcto: `LICENSE*` → `DESCRIPTION` → `pyproject.toml`/`setup.py` →
`pom.xml` → `package.json` → `README`. Patrón **P18**. Y en sentido inverso, `NOASSERTION` siguió
resolviendo a permisiva genuina: **10 de 10** en la historia de la KB.

---

## Pase 2026-11-25 (c9) — investigación clínica: el substrato de sumisión (permisivo) y el de captura (copyleft)

Plano nuevo. La frontera de licencia de este plano **no cae por tecnología, cae por función**:
lo que se **somete** al regulador es permisivo; lo que **captura** el dato es copyleft o no tiene
licencia medible. Esa línea decide la arquitectura, y se puede dibujar con los bytes.

### Substrato de sumisión regulatoria — permisivo, maduro y activo

| Repo | Licencia (canal abierto) | ★/forks | Último push | Función |
|---|---|---|---|---|
| [pharmaverse/admiral](https://github.com/pharmaverse/admiral) | Apache-2.0 (`LICENSE.md`) | 328★ | 2026-11-24 | ADaM in R Asset Library. **La pieza más estrellada del plano** |
| [pharmaverse/teal](https://github.com/pharmaverse/teal) | Apache-2.0 (`LICENSE`) | 268★ | **2026-11-25** | Apps web exploratorias sobre datos de ensayo. GitHub: `NOASSERTION` |
| [pharmaverse/rtables](https://github.com/pharmaverse/rtables) | **MIT** (`LICENSE`) | 262★ | 2026-10-01 | Tablas de reporte. GitHub: `NOASSERTION` |
| [pharmaverse/tern](https://github.com/pharmaverse/tern) | Apache-2.0 | 108★ | 2026-11-22 | Librería TLG (tablas, listados, gráficos) de ensayo clínico |
| [pharmaverse/sdtm.oak](https://github.com/pharmaverse/sdtm.oak) | Apache-2.0 (`LICENSE.md`) | 79★ | 2025-06-24 | Motor de transformación ODM→SDTM agnóstico de EDC |
| [pharmaverse/cards](https://github.com/pharmaverse/cards) | Apache-2.0 (`LICENSE.md`) | 61★ | **2026-11-25** | CDISC Analysis Results Data |
| [pharmaverse/cardinal](https://github.com/pharmaverse/cardinal) | Apache-2.0 (`LICENSE.md`) | 61★ | 2026-11-22 | **Tablas y figuras de seguridad de la FDA** |
| [cdisc-org/analysis-results-standard](https://github.com/cdisc-org/analysis-results-standard) | MIT (`LICENSE`) | 74★ | 2026-11-04 | Analysis Results Standard (ARS) |
| [cdisc-org/DDF-RA](https://github.com/cdisc-org/DDF-RA) | MIT (`LICENSE`) | 58★ | 2026-11-20 | Digital Data Flow Reference Architecture: **el protocolo como dato estructurado** |
| [cdisc-org/DataExchange-DatasetJson](https://github.com/cdisc-org/DataExchange-DatasetJson) | MIT (`LICENSE`) | 40★ | 2026-03-11 | Dataset-JSON: el sustituto de SAS XPT |
| [cdisc-org/COSMoS](https://github.com/cdisc-org/COSMoS) | MIT (`LICENSE`) | 35★ | 2026-11-11 | Metadatos conceptuales y operacionales de los estándares |
| [cdisc-org/usdm](https://github.com/cdisc-org/usdm) | MIT (`LICENSE`) | 26★ | 2026-07-06 | Unified Study Definitions Model |
| [atorus-research/xportr](https://github.com/atorus-research/xportr) | **MIT** (`DESCRIPTION`) | 56★ | 2026-11-02 | Escritura de XPT conforme a sumisión. GitHub: `NOASSERTION` |
| [atorus-research/metacore](https://github.com/atorus-research/metacore) | **MIT** (`DESCRIPTION`) | 53★ | 2026-08-19 | Metadatos de especificación legibles por máquina |
| [atorus-research/datasetjson](https://github.com/atorus-research/datasetjson) | Apache-2.0 (`LICENSE.md`) | 27★ | 2026-10-22 | Lectura/escritura de Dataset-JSON en R |
| [cdisc-org/cosa](https://github.com/cdisc-org/cosa) | MIT (`LICENSE`) | 19★ | 2026-11-05 | **Directorio de la CDISC Open Source Alliance**: el índice del propio plano |
| [cdisc-org/conformance-rules-editor](https://github.com/cdisc-org/conformance-rules-editor) | MIT (`LICENSE`) | 14★ | 2026-05-11 | Editor de las reglas que ejecuta CORE |

Diecisiete filas, todas con licencia abierta por bytes. **Cinco con push en los últimos seis días.**

### ⚠️ La tercera trampa de licencia del sector, y la peor para automatizar: el stub de R

`R` es **el lenguaje del ensayo clínico**, y su convención de empaquetado rompe cualquier puerta
de licencia que mire el fichero `LICENSE`. En un paquete R con `License: MIT + file LICENSE`, el
fichero `LICENSE` **no contiene texto de licencia**: contiene dos líneas.

```
YEAR: 2021
COPYRIGHT HOLDER: GSK/Atorus JPT
```

Eso es todo el fichero `LICENSE` de `pharmaverse/logrx`. Un gate que haga
`grep -q "MIT License" LICENSE` **devuelve falso en todo paquete R del plano** y lo clasifica
como «sin licencia». El campo autoritativo es `DESCRIPTION:` → `License:`.

Y es exactamente por esto que **la API de GitHub devuelve `NOASSERTION`** en diez repos de este
pase: `teal`, `rtables`, `cards`, `cardinal`, `logrx`, `metatools`, `xportr`, `metacore`,
`cdiscdata` y `coreval`. Todos tienen licencia permisiva real. **Diez falsos negativos de
licencia en un solo pase, todos del mismo lenguaje.**

Esto **extiende P18** (puerta de licencia consciente del lenguaje) con la regla concreta que
faltaba: para R, leer `DESCRIPTION`, y tratar un `LICENSE` de dos líneas como *stub*, no como
ausencia. Verificados con esta regla:

| Repo | API GitHub | `DESCRIPTION` (byte real) |
|---|---|---|
| [pharmaverse/logrx](https://github.com/pharmaverse/logrx) | `NOASSERTION` | `MIT + file LICENSE` → **MIT**, 49★ |
| [pharmaverse/metatools](https://github.com/pharmaverse/metatools) | `NOASSERTION` | `MIT + file LICENSE` → **MIT**, 25★ |
| [humanpred/cdiscdata](https://github.com/humanpred/cdiscdata) | `NOASSERTION` | `MIT + file LICENSE` → **MIT**, terminología CT versionada |
| [hrach-gevorgyan/coreval](https://github.com/hrach-gevorgyan/coreval) | `NOASSERTION` | `MIT + file LICENSE` → **MIT**, 3★, 1.054 reglas |

### Substrato de captura de datos (EDC) — copyleft, sin licencia medible, o parado

| Repo | Licencia (por bytes) | ★/forks | Último push | Lectura |
|---|---|---|---|---|
| [OpenClinica/OpenClinica](https://github.com/OpenClinica/OpenClinica) | **ningún fichero de licencia en el repo** | 519★/317f | 2025-10-28 | El EDC open source de referencia. **No hay LICENSE/COPYING: los seis candidatos dan 404 y el `README.md` da 200, así que la ausencia está MEDIDA.** El README enlaza a una página del *vendor* («GNU LGPL»): eso es una promesa comercial, no un fichero. Y está parado 13 meses |
| [ddRPB/LibreClinica](https://github.com/ddRPB/LibreClinica) | **GPL** (`LICENSE`) | — | — | Fork comunitario de OpenClinica 3.14. Copyleft. `search` lo devuelve nulo; `ls-remote` confirma que existe |
| [LabKey/platform](https://github.com/LabKey/platform) | **Apache-2.0** (`LICENSE`) | 13★ | **2026-11-25** | **La única pieza permisiva y activa del plano de captura.** Push el día del pase |
| [LabKey/labkey-api-python](https://github.com/LabKey/labkey-api-python) | Apache-2.0 (`LICENSE.txt`) | 26★ | 2026-11-02 | Cliente Python de LabKey |
| [senaite/senaite.core](https://github.com/senaite/senaite.core) | **GPL-2.0** (`LICENSE`) | 412★ | **2026-11-25** | LIMS clínico muy activo, copyleft. *Corrección de este pase: una primera clasificación automática lo marcó «LGPL»; el fichero dice `GNU GENERAL PUBLIC LICENSE Version 2`. La API tenía razón y el regex no* |
| [krishagni/openspecimen](https://github.com/krishagni/openspecimen) | **BSD-3-Clause** (`LICENSE.md`) | — | — | Biobanco/biorepositorio (ex caTissue Plus). Permisivo. `search` nulo, `ls-remote` OK |

**REDCap no entra en esta tabla y hay que decirlo en voz alta: no es open source.** Se distribuye
a instituciones consorciadas bajo acuerdo de licencia y se autoaloja; no hay repositorio público.
Aparece en listados de «EDC open source» de terceros, y es un error que conviene no heredar.

### El dominio público como cuarta categoría de licencia

Dos activos de este plano no son ni permisivos ni copyleft: **no tienen copyright**.

| Repo | Instrumento | ★ | Lectura para Globant |
|---|---|---|---|
| [FDA/openfda](https://github.com/FDA/openfda) | **CC0-1.0** (`COPYING.txt`, abierto por bytes) | 720★ | Dedicación al dominio público. *Nota de canal: los cuatro `LICENSE*` dan 404; el fichero se llama `COPYING.txt` y sólo apareció al clonar* |
| [ncbi-nlp/TrialGPT](https://github.com/ncbi-nlp/TrialGPT) | **NCBI Public Domain Notice** (obra del Gobierno de EE.UU., no copyrightable) | 185★ | Uso sin restricción declarada; parado desde 2025-01-24 |

Uso máximo, **y ninguna cláusula de garantía**: para una entrega de cliente hay que envolverlos
en el propio aseguramiento. La taxonomía de licencia de esta KB pasa así a **seis categorías**:
permisiva · copyleft · contenido no libre · ausencia medible · **dominio público** ·
**CC-NC-ND presentada como open source**.

---

## Pase 2026-11-25 (c10) — el plano del dispositivo: señal permisiva, comunicación muerta, y un artefacto obligatorio que se construye con herramientas de fuera del sector

Cuarto plano del día. Tres capas, tres licencias distintas, y la del medio está **abandonada**.

### Capa de señal fisiológica — permisiva, madura y con push de hoy

Es la capa de **formato** de este plano, y la ley del ciclo 6 («el open source permisivo sigue al
formato, no a la decisión») **se confirma por sexta vez**, ahora en la forma de onda:

| Repo | Qué resuelve | Licencia (por bytes) | ★ / forks | Push |
|---|---|---|---|---|
| [`mne-tools/mne-python`](https://github.com/mne-tools/mne-python) | EEG/MEG: lectura, filtrado, análisis. El estándar de facto | BSD-3-Clause (`LICENSE.txt`, 1.467 B) | 3.618 / 1.651 | 2026-11-25 |
| [`MIT-LCP/mimic-code`](https://github.com/MIT-LCP/mimic-code) | Código de referencia sobre MIMIC (UCI, incluida forma de onda) | MIT (`LICENSE`, 1.100 B) | 3.442 / 1.742 | 2026-11-23 |
| [`neuropsychology/NeuroKit`](https://github.com/neuropsychology/NeuroKit) | ECG, PPG, EDA, respiración: procesado neurofisiológico | MIT (`LICENSE`, 1.077 B) | 2.437 / 568 | 2026-11-24 |
| [`paulvangentcom/heartrate_analysis_python`](https://github.com/paulvangentcom/heartrate_analysis_python) | HeartPy: análisis de PPG y frecuencia cardiaca | MIT (`LICENSE`, 1.072 B) | 1.156 / 350 | 2025-12-30 |
| [`MIT-LCP/wfdb-python`](https://github.com/MIT-LCP/wfdb-python) | WFDB: el formato de señal de PhysioNet, leer y escribir | MIT (`LICENSE`, 1.110 B) | 863 / 333 | 2026-11-25 |
| [`PIA-Group/BioSPPy`](https://github.com/PIA-Group/BioSPPy) | Biosignal Processing in Python (repo original) | BSD-3 (`LICENSE`, 1.580 B) | 645 / 289 | 2022-08-02 |
| [`raphaelvallat/yasa`](https://github.com/raphaelvallat/yasa) | Estadificación automática del sueño sobre polisomnografía | BSD-3-Clause (`LICENSE`, 1.521 B) | 602 / 130 | 2026-10-25 |
| [`openmhealth/schemas`](https://github.com/openmhealth/schemas) | Esquemas abiertos de datos de salud móvil (el «FHIR» del wearable) | Apache-2.0 (`LICENSE`, 11.324 B) | 82 / 49 | 2026-08-26 |

Ocho filas, ocho licencias permisivas verificadas por bytes. **Cuatro con push esta semana.** Esta
capa no es un hueco: está resuelta, y es la base sobre la que se construye (P25).

> **Nota de procedencia sobre `BioSPPy`:** existe un segundo *slug* mantenido,
> [`scientisst/BioSPPy`](https://github.com/scientisst/BioSPPy), **BSD-3 verificada por bytes**
> (`LICENSE`, 1.585 B) y existencia confirmada por `ls-remote`. No se citan sus estrellas porque
> `search/repositories` **es ciego a ese repo** (HTTP 422). Se declara la cifra ausente en vez de
> heredarla: ver la nota de canal al final.

### ⚠️ Capa de comunicación con el dispositivo — el hueco más limpio del pase

El estándar de comunicación de dispositivo médico es **IEEE 11073**. Su implementación de
referencia abierta es [`signove/antidote`](https://github.com/signove/antidote):

| Repo | Licencia (por bytes) | ★ / forks | Último push | Veredicto |
|---|---|---|---|---|
| [`signove/antidote`](https://github.com/signove/antidote) | **LGPL** (`LICENSE`, 26.998 B) | 51 / 34 | **2021-05-14** | Copyleft débil **y parado hace 4,5 años** |
| [`mdpnp/mdpnp`](https://github.com/mdpnp/mdpnp) | BSD-2-Clause (`LICENSE`, 1.294 B) | 145 / 79 | 2026-05-07 | **OpenICE**, lo único permisivo y vivo de la capa |

Tamaño medido de la capa: `IEEE 11073` = **30 repos en total**; `medical device interoperability`
= **15 repos**. Para comparar: la capa FHIR que esta KB documentó en el ciclo 5 se cuenta por
millares. **La interoperabilidad de dispositivo es, medida, dos órdenes de magnitud más pequeña
que la interoperabilidad de dato clínico**, y su implementación de referencia está abandonada.

`mdpnp/mdpnp` (OpenICE, del programa MD PnP) es por tanto **la única base permisiva viva** para
integración multi-dispositivo a pie de cama. 145 estrellas: pequeño, pero es lo que hay, y la
razón ★/forks de 1,8 dice que quien lo coge lo despliega.

### La capa que la norma obliga a producir — y que se construye con herramientas de fuera del sector

**Este es el segundo hallazgo del pase.** La FDA, por la sección **524B** de la FD&C Act, exige en
la sumisión de todo *cyber device* (510(k), PMA, De Novo, PDP, HDE) un **SBOM legible por máquina**
que cubra componentes comerciales, **open source** y *off-the-shelf*. Es un artefacto computable y
obligatorio: exactamente la condición que el ciclo 6 (P12) identificó como la que hace aparecer
oferta permisiva. **Y la oferta apareció — pero no es sanitaria:**

| Repo | Qué produce | Licencia (por bytes) | ★ / forks | Push |
|---|---|---|---|---|
| [`aquasecurity/trivy`](https://github.com/aquasecurity/trivy) | Escaneo de vulnerabilidades y SBOM | Apache-2.0 (`LICENSE`, 11.357 B) | 39.740 / 939 | 2026-11-24 |
| [`anchore/syft`](https://github.com/anchore/syft) | Generación de SBOM desde imágenes y árboles de fuentes | Apache-2.0 (`LICENSE`, 11.357 B) | 9.967 / 1.083 | 2026-11-25 |
| [`DependencyTrack/dependency-track`](https://github.com/DependencyTrack/dependency-track) | Plataforma de inventario y vigilancia continua de componentes | Apache-2.0 (`LICENSE.txt`, 11.357 B) | 4.521 / 881 | 2026-11-25 |
| [`CycloneDX/cyclonedx-cli`](https://github.com/CycloneDX/cyclonedx-cli) | Conversión, mezcla y validación de SBOM CycloneDX | Apache-2.0 (`LICENSE`, 11.341 B) | 564 / 90 | 2026-10-19 |
| [`CycloneDX/cdxgen`](https://github.com/CycloneDX/cdxgen) | Generador de SBOM multi-lenguaje | Apache-2.0 (`LICENSE`, 11.357 B) | *no medible* | — |

Cinco herramientas, **todas Apache-2.0, ninguna de salud**. Y la medición que lo cierra:
`medical device cybersecurity` = **58 repos**; `medical device SBOM` = **12 repos**; `SBOM` a
secas = **6.638**.

**La regla nueva, y es generalizable a las doce industrias:** cuando el artefacto que el regulador
exige es **genérico** (un SBOM, no un juicio clínico), la oferta permisiva **ya existe y viene de
fuera del sector**. El hueco no es de herramienta, es de **vínculo**: nadie ha atado esas cinco a
la sumisión sanitaria. Ahí está el margen, y es un entregable, no una plataforma (ver P26).

> `CycloneDX/cdxgen` existe (`ls-remote` OK) y su licencia está verificada por bytes, pero
> `search/repositories` devuelve 422 para ese *slug*: **sin cifra de estrellas, y se dice**.

### Substrato regional de este plano — con las dos regiones que suelen quedar sin colocar

| Repo | Región | Qué es | Licencia (por bytes) | ★ / forks | Push |
|---|---|---|---|---|---|
| [`antonior92/automatic-ecg-diagnosis`](https://github.com/antonior92/automatic-ecg-diagnosis) | LATAM | Diagnóstico automático de ECG de 12 derivaciones (UFMG, Brasil; cohorte CODE) | MIT (`LICENSE`, 1.078 B) | 458 / 142 | 2023-03-25 |
| [`vitaldb/vitalutils`](https://github.com/vitaldb/vitalutils) | APAC | Utilidades para VitalDB: señal intraoperatoria de alta resolución (Seoul National University) | BSD-3-Clause (`LICENSE`, 1.507 B) | 22 / 18 | 2026-07-24 |
| [`ehrbase/ehrbase`](https://github.com/ehrbase/ehrbase) | EMEA | Repositorio clínico openEHR (Alemania); alternativa de arquitectura al dato FHIR | Apache-2.0 (`LICENSE`, 11.357 B) | 390 / 154 | 2026-11-25 |

Las dos primeras son **substrato de dato, no producto**: 458★ y 22★. Pero son permisivas, existen y
están colocadas, y en LATAM y APAC esta KB llevaba varios pases registrando ausencias. El brasileño
**no tiene push desde 2023-03-25**: se cita como dato y modelo de referencia, no como dependencia.

`ehrbase` entra como nota de borde: `openEHR` = **698 repos**, una arquitectura de dato clínico
que esta KB no había medido en diez pases y que en Alemania y el norte de Europa compite con FHIR.
No es plano de dispositivo; se anota aquí para que el próximo pase decida si merece plano propio.

### Nota de método — la puerta de licencia necesita una **versión 6**, y por un falso positivo propio

Este pase encontró un defecto en la propia puerta de CI que esta KB venía recomendando (P8/P16/P24),
y conviene decirlo sin adornos porque habría producido datos erróneos:

**El texto de la GPL-3.0 y de la AGPL-3.0 contiene la palabra «noncommercial» exactamente una vez.**
Una puerta que haga `grep -i noncommercial` para bloquear CC-NC **bloquea como "no comercial" a
todo repo AGPL o GPL**. En este pase produjo **cinco falsos positivos** (`cgm-remote-monitor`,
`AndroidAPS`, `xDrip`, `get-based`, y los dos de `codeforjapan`) frente a **dos positivos
genuinos** (`openregulatory/templates`, CC-BY-NC-SA con 9 apariciones; `thinkwee/HiMe`, PolyForm NC
con 5).

El discriminante medido y barato: **anclar en las tres primeras líneas (el título) y exigir ≥2
apariciones**. 1 aparición sin título = texto GPL incidental. Código en `compose/patterns.md` P28.
La taxonomía de licencia de esta KB pasa a **nueve categorías**: permisiva · copyleft · contenido
no libre · ausencia medible · dominio público · CC-NC-ND como open source · **manifiesto de
submódulos sin licencia** · **permisiva con reserva de activos** · **`NOASSERTION` no comercial**.

---

## Pase 2026-11-25 (c11) — el substrato del medicamento: datos federales en dominio público, terminología gravada, y una capa de juicio vacía

Este plano tiene la **separación más limpia** que esta KB ha medido entre *dato*, *terminología* y
*juicio*. Las tres capas tienen licencias de naturaleza distinta y hay que tratarlas por separado en
una propuesta.

### Capa de dato de seguridad — federal, dominio público y mantenida

| Repo | Licencia (bytes) | ★/forks | Push | Qué aporta |
|---|---|---|---|---|
| [`FDA/openfda`](https://github.com/FDA/openfda) | **CC0-1.0** — `COPYING.txt`, **7.047 B** | 721★/173f | 2026-06-08 | La plataforma de la FDA sobre FAERS, etiquetado, retiradas y dispositivo. refs=48 |
| [`FDA/open.fda.gov`](https://github.com/FDA/open.fda.gov) | MIT (1.076 B) | 178★/76f | **2026-11-25** | El portal y su documentación. **Push de hoy** y razón ★/forks de **2,3** → se forkea para usarlo |
| [`coderxio/sagerx`](https://github.com/coderxio/sagerx) | Apache-2.0 (552 B, *puntero*) | 82★/23f | 2026-04-21 | Pipeline de datos de medicamento: RxNorm + NDC + DailyMed en una base consultable. refs=208 |
| [`neksa/openfda-faers`](https://github.com/neksa/openfda-faers) | MIT (1.883 B) | 20★/2f | 2026-10-22 | Extracción y normalización de FAERS |
| [`WangLabCSU/faers`](https://github.com/WangLabCSU/faers) | **MIT** vía `DESCRIPTION` | 55★/10f | 2026-11-12 | Paquete R de FAERS. **Undécima instancia del *stub* de R** (ver más abajo) |

**Corrección a la nota de canal del ciclo 9.** La KB registró que la licencia CC0 de `FDA/openfda`
«sólo apareció al clonar». **Es alcanzable por `raw`**: el fichero se llama `COPYING.txt`, y basta
añadirlo a la lista de nombres de la puerta. Medido este pase: `COPYING.txt` → **HTTP 200, 7.047 B**,
texto canónico de CC0 1.0. El clon no era necesario; la lista de nombres estaba corta. Eso es lo que
arregla la **puerta v7** (P32), y es un defecto de la propia puerta que esta KB recomendaba.

### Capa de terminología — y aquí el contenido **no** es libre

| Conjunto | Quién lo publica | Coste real, medido en la fuente oficial |
|---|---|---|
| **MedDRA** | ICH / MSSO | Escala por ingresos del grupo: **reguladores y entidades sin ánimo de lucro, 0 USD**; Nivel 0 (ingresos < 1 M USD) **139 USD**; Nivel 5 (1–5 mil M USD) **37.035 USD**. **Las tarifas de 2027 suben un 3 %** en las renovaciones. Por encima de 5 mil M no hay tramo publicado |
| **WHODrug** | Uppsala Monitoring Centre | Suscripción, **sin precio público localizado**. Existe una *Limited Study License* para promotores con ingresos < 10 M USD en fases I–II. Se cita la existencia de cuota, **no una cifra** |
| **VigiBase** | Uppsala Monitoring Centre | Extracto bajo licencia. `vigicaen` trabaja sobre extractos que **el cliente debe licenciar** |
| **DrugBank** | DrugBank (Canadá) | Los *datasets* se publican bajo **CC BY-NC 4.0**; el uso comercial **exige licencia pagada**. Las descargas académicas estaban **pausadas** al consultar |
| **RxNorm, NDC, DailyMed, ICD-10-CM** | NLM / FDA / CMS | **Gratis**; RxNorm requiere la licencia UMLS, que es registro sin coste |
| **CPIC** | CPIC (marca de servicio registrada del HHS) | **CC0 1.0**, dedicación al dominio público, verificado en los bytes de `cpicpgx/cpic-data` |

**Esto es la misma trampa del CPT del ciclo 6, en un segundo conjunto de códigos — y por eso deja
de ser una anécdota y pasa a ser un patrón del sector.** Con una diferencia metodológica a favor:
donde las cifras del CPT venían de fuentes secundarias **en conflicto** (18,50 frente a 14 USD), la
escala de MedDRA está publicada por la fuente oficial con tramo y cifra exacta. **Es citable ante un
CFO.** La regla de CI de P11 se extiende: si una ruta puede **emitir un término MedDRA** y no hay
identificador de suscripción MSSO en el manifiesto, el *build* falla.

### Capa de juicio — medida, y el resultado es un campo vacío

| Consulta (canal `search/repositories`) | Resultados | Lo que hay realmente arriba |
|---|---|---|
| `drug interaction stars:>=50` | 15 | **Todo es predicción molecular de DTI** (MolTrans, DTINet, ConPLex…), investigación de descubrimiento de fármacos, y **casi todo parado entre 2019 y 2022**. Ninguno es un comprobador clínico |
| `clinical decision support drug` | 191 | Los **diez primeros por estrellas suman ~42★**; el máximo es **8★**; la mayoría sin licencia. El único institucional es `HL7/PDDI-CDS` |
| `medication reconciliation` | 130 | Nada propio por encima del ruido |
| `signal detection pharmacovigilance` | 159 | `vigipy` (MIT, 20★) y `pvm` (GPL-3.0, 33★) son el techo |
| `disproportionality` | 122 | Mismo techo |

**No confundir los dos «drug interaction».** El plano de *descubrimiento* (interacción
fármaco-diana, grafos moleculares) está poblado y es académico; el plano *clínico* (¿puedo dar estos
dos fármacos a este paciente?) está vacío. Un listicle que mezcle los dos hace creer que el segundo
está resuelto. **No lo está, y la razón es que el contenido clínico de interacciones es propietario.**

| Repo del juicio clínico que **sí** existe | Licencia (bytes) | ★/forks | Push | Descripción |
|---|---|---|---|---|
| [`HL7/PDDI-CDS`](https://github.com/HL7/PDDI-CDS) | **CC0-1.0** (7.048 B) | 5★/2f | 2026-06-17 | Guía de implementación de CDS de interacciones potenciales fármaco-fármaco, de **HL7**. refs=9. Dominio público, diminuto, y es **el único ancla normativa del sub-plano** |

### Substrato del plano por región — con las cuatro colocadas, incluidas las que salen vacías

#### North America
Es la región **con el mejor substrato de todo el plano** y la única con fuentes oficiales en dominio
público: `FDA/openfda` (CC0), `FDA/open.fda.gov` (MIT, push de hoy), `coderxio/sagerx` (Apache-2.0),
`HL7/PDDI-CDS` (CC0), `PharmGKB/PharmCAT` (MPL-2.0) y `cpicpgx/cpic-data` (CC0). **Canadá** aparece
con pieza propia: [`ReyemTech/mcp-canada`](https://github.com/ReyemTech/mcp-canada) (MIT, 1.067 B,
63★/9f, push 2026-10-22), MCP sobre datos públicos canadienses incluido el registro de medicamentos.
Hueco de la región: `HHS/pillbox-engine` **sin licencia**.

#### EMEA
Substrato **real pero copyleft o abandonado**, y con una licencia que conviene no confundir:

| Repo | Licencia (bytes) | ★/forks | Push | Nota |
|---|---|---|---|---|
| [`pharmacologie-caen/vigicaen`](https://github.com/pharmacologie-caen/vigicaen) | ⚠️ **CeCILL 2.1** (21.780 B) | — | activo | Desproporcionalidad sobre VigiBase, del servicio de farmacología del **CHU de Caen**. **CeCILL es la licencia libre francesa (CEA/CNRS/Inria) y es copyleft compatible con GPL** — un nombre desconocido que *no* es permisivo. **Banda de licencia nueva en esta KB** |
| [`bips-hb/pvm`](https://github.com/bips-hb/pvm) | ⚠️ GPL-3.0 (34.904 B) | 33★/6f | 2025-02-10 | Métodos de farmacovigilancia del **BIPS de Bremen**. Copyleft |
| [`bmascat/pharmacovigilance-literature-mining`](https://github.com/bmascat/pharmacovigilance-literature-mining) | ⚠️ AGPL-3.0 (34.522 B) | 18★/0f | 2025-03-08 | Minería de literatura. **AGPL: límite de red** (ver P25) |
| [`FreeVigilance/E2B`](https://github.com/FreeVigilance/E2B) | ⚠️ GPL-3.0 (35.129 B) | refs=82 | — | **El único sistema abierto que cubre E2B de verdad, y es copyleft fuerte** |
| [`hpi-dhc/PharMe`](https://github.com/hpi-dhc/PharMe) | **MIT** (1.082 B) | 23★/9f | 2025-08-20 | Hasso-Plattner-Institut. **La única pieza permisiva EMEA del plano** |

#### APAC — hueco medido, no silencio

| Consulta | Resultado |
|---|---|
| `PMDA drug japan` | **3 repos**; el primero tiene **1★**. Lo único usable: [`pipeworx-io/mcp-jp-pmda-approvals`](https://github.com/pipeworx-io/mcp-jp-pmda-approvals) (MIT, 1.070 B, **0★**, push 2026-11-18) — MCP sobre aprobaciones de la PMDA, **siete días de vida** |
| `NMPA drug china` | **2 repos**, ambos con **0★** |
| `medicine database india stars:>=20` | **1 resultado**, y es un proyecto de curso en Django de 2021 |

Único asset APAC con masa: [`martinuslee/oh-my-kegg-mcp`](https://github.com/martinuslee/oh-my-kegg-mcp)
(MIT, 8★/1f). **APAC no tiene substrato de medicamento propio en código abierto permisivo**, y el que
empieza a aparecer (Japón) tiene días de vida. Dicho explícitamente para que no se lea como cobertura.

#### LATAM — hueco medido, con un ancla real y parada

| Repo | Licencia (bytes) | ★/forks | Push | Nota |
|---|---|---|---|---|
| [`iuryLandin/bulario-api`](https://github.com/iuryLandin/bulario-api) | **MIT** (1.067 B) | 100★/28f | **2025-02-07** | API sobre el **bulário de ANVISA** (registro oficial brasileño de prospectos). **El único asset LATAM del plano con masa — y está parado** |
| [`Diorgerb/dbulario`](https://github.com/Diorgerb/dbulario) | Apache-2.0 (11.357 B) | 4★/1f | 2026-11-20 | Activo y diminuto. refs=12 |

Y la medición que importa decir entera: `farmacovigilancia` (en español y portugués) devuelve
**69 repos**, y **los seis primeros suman 7 estrellas** (2, 1, 1, 1, 1, 0) con **una sola licencia**
entre todos ellos. Es un campo de repos vacíos, igual que el `medical necessity` del ciclo 6.

**Pero no hay penalización regional, y es importante no venderlo como retraso**: la población
mundial del sub-plano son **12 repos con ≥10★**. LATAM no va por detrás de un sector poblado; el
sector no está poblado en ninguna región. Misma estructura que midió el pase financiero.

### Confirmación del *stub* de R — undécima instancia de P18

`WangLabCSU/faers` devuelve `NOASSERTION` en la API y su `LICENSE` pesa **43 bytes**:

```
YEAR: 2023
COPYRIGHT HOLDER: faers authors
```

`DESCRIPTION` dice `License: MIT + file LICENSE` → **es MIT**. Exactamente el patrón que el ciclo 9
documentó con los diez paquetes de `pharmaverse`. **La farmacovigilancia y la bioestadística clínica
son dominios de R**, así que esta regla no es un detalle: sin ella, una puerta de licencia descarta
por error la mitad del substrato del plano.

### Nota de canal — el término de búsqueda contaminado

`E2B` como consulta devuelve **2.460 repos** y es **inservible**: `e2b.dev` es una empresa de
*sandboxes* para IA y domina el término. Para este plano hay que consultar `ICSR` (468) o
`adverse event reporting` (415). Se registra junto al hallazgo del ciclo 6 («si una consulta
plausible da 0, acortarla») su simétrico: **si una consulta da un número implausiblemente alto,
el término está capturado por otro sector.**

Sin falsos negativos nuevos de `search/repositories` medidos este pase. Todas las URLs nuevas
resuelven por `ls-remote`.

---

## Pase 2026-11-28 (c12) — el substrato del diagnóstico: una puerta LGPL por la que entra todo el plano

Las tres capas de este plano se midieron por separado y la conclusión arquitectónica cabe en una
frase: **todo lector de laminillas del mundo depende de OpenSlide, y OpenSlide es LGPL-2.1**, que
permite enlazado dinámico desde código cerrado. Es la única puerta permisiva-suficiente al plano, y
está justo debajo de las piezas GPL que un buscador pone primero.

### Capa de lectura de WSI — la puerta de entrada

| Repo | Licencia (bytes) | ★ / forks | Push | Para qué |
|---|---|---|---|---|
| [openslide/openslide](https://github.com/openslide/openslide) | **LGPL-2.1** (`COPYING.LESSER`) | 525★ / 276f | 2026-11-02 | Lector C de los formatos propietarios de escáner (SVS, MRXS, NDPI, SCN…). Enlazado dinámico ⇒ no contamina el entregable. |
| [openslide/openslide-python](https://github.com/openslide/openslide-python) | **LGPL-2.1** (`COPYING.LESSER`, 26419 B) | 436★ / 186f | 2026-11-02 | Enlace Python oficial. |
| [rapidsai/cucim](https://github.com/rapidsai/cucim) | Apache-2.0 (`LICENSE`, 11425 B) | 476★ / 96f | 2026-11-25 | Lector y primitivas de imagen **en GPU** (NVIDIA/RAPIDS). La alternativa enteramente permisiva a OpenSlide. |
| [cgohlke/tifffile](https://github.com/cgohlke/tifffile) | BSD-3 (`LICENSE`, 1529 B) | 678★ / 164f | 2026-11-27 | TIFF/OME-TIFF piramidal sin pasar por C. |
| [PABannier/WSIStreamer](https://github.com/PABannier/WSIStreamer) | MIT (`LICENSE`, 1079 B) | 183★ / 6f | 2026-01-17 | Teselado en *streaming*; evita materializar la pirámide. |
| [ome/bioformats](https://github.com/ome/bioformats) | **GPL-2.0** (`LICENSE.txt`, 17987 B) | 436★ / 266f | 2026-11-20 | Lee ~150 formatos. Copyleft fuerte: útil en el laboratorio, **no** en el entregable. |

### Capa de tubería y análisis — permisiva y con push de esta semana

| Repo | Licencia (bytes) | ★ / forks | Push | Para qué |
|---|---|---|---|---|
| [computational-cell-analytics/micro-sam](https://github.com/computational-cell-analytics/micro-sam) | MIT (`LICENSE`, 1131 B) | 785★ / 127f | 2026-11-27 | SAM afinado para microscopía; segmentación interactiva de célula y núcleo. |
| [TissueImageAnalytics/tiatoolbox](https://github.com/TissueImageAnalytics/tiatoolbox) | **BSD-3** (`LICENSE`, 1683 B) | 568★ / 118f | **2026-11-28** | *Toolbox* de referencia (Universidad de Warwick). ⚠️ Su propio `LICENSE` advierte: «Model weights are provided under a different license». |
| [FAST-Imaging/FAST](https://github.com/FAST-Imaging/FAST) | BSD-2 (`LICENSE`, 1369 B) | 522★ / 113f | 2026-11-27 | Procesamiento de imagen médica en tiempo real (NTNU + SINTEF). Incluye inferencia WSI en GPU. |
| [histolab/histolab](https://github.com/histolab/histolab) | Apache-2.0 (`LICENSE.txt`, 10141 B) | 467★ / 68f | 2026-11-27 | Preprocesado reproducible: detección de tejido, teselado, filtros. |
| [binli123/dsmil-wsi](https://github.com/binli123/dsmil-wsi) | MIT (`LICENSE`, 1063 B) | 466★ / 100f | 2024-04-29 | MIL de doble flujo; la referencia de clasificación débilmente supervisada. Parado. |
| [slideflow/slideflow](https://github.com/slideflow/slideflow) | Apache-2.0 (`LICENSE`, 11357 B) | 376★ / 69f | 2026-10-05 | Pipeline completo de aprendizaje profundo en WSI, con validación y despliegue. |
| [rendeirolab/LazySlide](https://github.com/rendeirolab/LazySlide) | MIT (`LICENSE`, 1069 B) | 333★ / 31f | 2026-10-06 | WSI como objeto `AnnData`/`scverse`: conecta patología con el ecosistema de *single-cell*. |
| [EIDOSLAB/torchstain](https://github.com/EIDOSLAB/torchstain) | MIT (`LICENSE`, 1065 B) | 194★ / 31f | 2025-11-13 | Normalización de tinción (Macenko/Reinhard/Vahadane) en tensor. Pieza pequeña y decisiva: sin ella el modelo aprende el escáner, no la biología. |
| [okunator/cellseg_models.pytorch](https://github.com/okunator/cellseg_models.pytorch) | MIT (`LICENSE`, 1072 B) | 110★ / 5f | 2026-11-01 | Modelos de segmentación de núcleo con cabezas intercambiables. |
| [ratschlab/DeepSpot](https://github.com/ratschlab/DeepSpot) | MIT (`LICENSE`, 1070 B) | 108★ / 21f | 2026-11-23 | Predice expresión espacial desde H&E (ETH Zúrich). |
| [andreped/NoCodeSeg](https://github.com/andreped/NoCodeSeg) | MIT (`LICENSE`, 1072 B) | 58★ / 17f | 2024-06-14 | Entrenamiento de segmentación sin código, acoplado a QuPath. |

### Capa de visor y plataforma — y aquí la licencia decide la arquitectura

| Repo | Licencia (bytes) | ★ / forks | Razón ★/f | Push | Lectura |
|---|---|---|---|---|---|
| [camicroscope/caMicroscope](https://github.com/camicroscope/caMicroscope) | **BSD-3** (`LICENSE`, 1517 B) | 293★ / 304f | **0,96** | 2026-08-19 | Visor y plataforma **web** permisiva. Razón < 1 ⇒ **sistema que instituciones despliegan**, no librería. La pieza más valiosa del plano para un entregable comercial. |
| [qupath/qupath](https://github.com/qupath/qupath) | **GPL-3.0** (`LICENSE`, 35147 B) | 1478★ / 363f | 4,07 | 2026-11-27 | El estándar de facto en escritorio. Copyleft fuerte: **no se forkea para un cliente**. |
| [mahmoodlab/CLAM](https://github.com/mahmoodlab/CLAM) | GPL-3.0 (`LICENSE.md`, 34915 B) | 1779★ / 524f | 3,39 | 2025-04-14 | El más estrellado y el más citado; GPL-3.0 y sin push en 19 meses. |
| [Dana-Farber-AIOS/pathml](https://github.com/Dana-Farber-AIOS/pathml) | GPL-2.0 (`LICENSE`, 18092 B) | 469★ / 87f | 5,39 | 2026-08-14 | Toolkit de Dana-Farber. Copyleft. |
| [oncologylab/histopia](https://github.com/oncologylab/histopia) | BSD-3 (`LICENSE`, 1534 B) | 772★ / 6f | **128,7** | 2026-11-22 | Nuevo (copyright 2025-2026) y permisivo, pero razón 128,7 ⇒ por la regla del ciclo 6, **promoción o librería joven**, no despliegue. Vigilar, no apoyarse. |
| [computationalpathologygroup/ASAP](https://github.com/computationalpathologygroup/ASAP) | **no verificable por bytes** | 689★ / 179f | 3,85 | 2023-09-12 | El metadato de GitHub dice GPL-2.0; ninguna de las 14 rutas probadas respondió 200. Parado desde 2023. **No usar sin clonar y verificar.** |

### Capa de laboratorio clínico — el hueco más limpio del pase, y es pequeño pero real

Esta KB ya tenía el LIS (OpenELIS, SENAITE) por el lado de la *captura* del ciclo 9. Lo que faltaba
medir es **el protocolo con el que habla el analizador**, que es a la patología lo que HL7 v2 es al
hospital:

| Repo | Licencia (bytes) | ★ / forks | Push | Para qué |
|---|---|---|---|---|
| [pafirmin/go-astm](https://github.com/pafirmin/go-astm) | MIT (`LICENSE`, 1055 B) | 2★ / 0f | 2026-10-18 | **ASTM E1394 / LIS2-A2** en Go: el protocolo que emiten los analizadores de laboratorio. Único repo permisivo del registro que implementa la trama. |
| [sanger/sequencescape](https://github.com/sanger/sequencescape) | MIT (`LICENSE`, 1088 B) | 111★ / 35f | **2026-11-28** | LIMS en producción del Wellcome Sanger Institute. MIT y con push de hoy. |
| [DIGI-UW/OpenELIS-Global-2](https://github.com/DIGI-UW/OpenELIS-Global-2) | MPL-2.0 | 297★ / **691f** | 2026-11-27 | Remedición de hoy: razón **0,43**, la más baja de toda la KB. Es el LIS más desplegado del open source sanitario. |

**El hueco, medido y no supuesto:** `topic:clinical-laboratory` tiene **34** repos en total y, salvo
OpenELIS, ninguno pasa de 2★. `laboratory information system in:name` da 127, casi todo abandonado.
La capa de **interfaz con el analizador** tiene exactamente un repo permisivo mantenido en todo
GitHub. Para un cliente con 40 analizadores y un LIS propietario, ese *middleware* es trabajo a
medida: no hay nada que forkear.

### Tamaño de cada capa, medido hoy (`search/repositories`, cualificadores separados por espacio)

| Registro | Repos |
|---|---|
| `topic:pathology` | 509 |
| `topic:histopathology` | 415 |
| `topic:digital-pathology` | 376 |
| `topic:computational-pathology` | 364 |
| `topic:whole-slide-imaging` | 221 |
| `topic:lims` | 235 |
| `laboratory information system in:name` | 127 |
| `topic:clinical-laboratory` | **34** |
| `topic:cytology` | **19** |

Y el corte por licencia dentro de `topic:digital-pathology`, que es el dato que cambia la lectura
del plano: **MIT 136 · Apache-2.0 41 · GPL-3.0 17**. La masa del plano **es permisiva**; lo que es
copyleft son las *cabezas* (QuPath, CLAM, pathml, bioformats). Quien ordena por estrellas ve un
plano GPL; quien mide la población ve un plano MIT. Las dos cosas son verdad y la segunda es la
que decide si hay entregable.

### Nota de método — `COPYING.LESSER` entra en la puerta de licencia (versión 7)

OpenSlide y openslide-python dieron «sin fichero de licencia» en la primera pasada: las 9 rutas
probadas no incluían la convención LGPL. Ambos tienen la licencia en **`COPYING.LESSER`**
(26419 B en el caso de Python). La lista de rutas de la puerta de licencia pasa a incluir
`COPYING.LESSER` y `COPYING.LIB`. Es el segundo falso «sin licencia» de origen propio de este
pase, y confirma por duodécima vez la regla P18: **la ausencia sólo está medida cuando un fichero
de control responde 200.**

## Pase 2026-11-29 (c13) — fundaciones de vigilancia poblacional: permisivo abajo, copyleft en el medio, vacío arriba

> Toda licencia de esta sección **leída por bytes** (15 nombres × 2 ramas) y toda existencia
> re-resuelta por `git ls-remote` DESPUÉS de escribir: **61/61 vivas, 0 muertas**.
> La estructura del plano es de tres pisos y conviene verla antes de la tabla:
> **captura/transporte = permisivo** · **bioinformática = copyleft** · **juicio = inexistente**.

### Piso 1 — captura y transporte de la notificación (PERMISIVO, y es el piso adoptable)

| Repo | Licencia (bytes) | Señal | Por qué es fundacional |
|---|---|---|---|
| [dhis2/dhis2-core](https://github.com/dhis2/dhis2-core) | **BSD-3-Clause** (1.517 B) | 362★/410f · push 2026-11-28 | **El activo permisivo más importante del plano.** Sistema de información sanitaria de ~80 países. `org:dhis2 stars:>=20` → 17 repos, **BSD-3 en todos** |
| [CDCgov/prime-reportstream](https://github.com/CDCgov/prime-reportstream) | **CC0-1.0** (6.554 B) | 84★/43f | Intermediario de notificación de laboratorio → salud pública. Dominio público efectivo |
| [CDCgov/prime-simplereport](https://github.com/CDCgov/prime-simplereport) | **CC0-1.0** | 62★/63f | Registro de resultados en punto de cuidado |
| [CDCgov/Rnssp](https://github.com/CDCgov/Rnssp) | **Apache-2.0** (11.357 B) | 48★/19f · push 2026-11-03 | Paquete R *de firma* del National Syndromic Surveillance Program |
| [CDCgov/pynssp](https://github.com/CDCgov/pynssp) | **Apache-2.0** (10.255 B) | 11★/12f · push 2026-11-04 | El mismo NSSP en Python — **el par R/Python mantenido en paralelo por la agencia** |
| [google/ground-android](https://github.com/google/ground-android) | Apache-2.0 | 299★/157f · push 2026-11-23 | Recogida de datos de campo offline-first, genérica y viva |
| [CDCgov/cdc-open-viz](https://github.com/CDCgov/cdc-open-viz) | Apache-2.0 | 58★/30f · push 2026-11-27 | Librería React de visualización de la propia CDC |

**Corrección a un patrón de esta KB, y va en dirección favorable.** c11 registró tres
«agencias nacionales que publican sin licenciar» (NHS, NHA India, HHS/pillbox) frente a una
sola que lo hacía bien (gematik). **La CDC es la segunda, y a escala:** `org:CDCgov stars:>=30`
→ 16 repos, con Apache-2.0 y CC0-1.0 verificados por bytes. El patrón «agencia = sin licencia»
**no es general**; depende de la agencia, y conviene medir antes de asumir.

### Piso 2 — bioinformática de patógeno (VIVA pero COPYLEFT; el reparto importa)

| Repo | Licencia (bytes) | Señal | Nota de adopción |
|---|---|---|---|
| [nextstrain/ncov](https://github.com/nextstrain/ncov) | **MIT** (1.067 B) | 1365★/409f · push 2026-11-11 | El *build* es MIT |
| [nextstrain/nextclade](https://github.com/nextstrain/nextclade) | **MIT** (1.078 B) | 266★/69f · push 2026-11-25 | Alineamiento, clados, QC — MIT |
| [nextstrain/augur](https://github.com/nextstrain/augur) | **AGPL-3.0** (32.387 B) | 281★/142f · push 2026-11-20 | **El pipeline es AGPL** |
| [nextstrain/auspice](https://github.com/nextstrain/auspice) | **AGPL-3.0** (32.387 B) | 312★/174f · push 2026-11-25 | **El visor web es AGPL — y es una app web** |
| [nf-core/pathogensurveillance](https://github.com/nf-core/pathogensurveillance) | **MIT** (1.097 B) | 64★/7f · push 2026-11-17 | **El permisivo mantenido del piso**; `genomic surveillance stars:>=20` = sólo 7 repos EN EL MUNDO |
| [CDCgov/phoenix](https://github.com/CDCgov/phoenix) | Apache-2.0 (11.357 B) | 113★/41f · push 2026-11-24 | Pipeline de infección asociada a cuidados + AMR |
| [CDCgov/mycosnp-nf](https://github.com/CDCgov/mycosnp-nf) | Apache-2.0 | 98★/45f | WGS de hongos (Candida auris) |
| [CDCgov/SARS-CoV-2_Genomic_Surveillance](https://github.com/CDCgov/SARS-CoV-2_Genomic_Surveillance) | Apache-2.0 | 29★/16f | Referencia de vigilancia genómica |
| [INSaFLU/INSaFLU](https://github.com/INSaFLU/INSaFLU) | GPL-3.0 (35.149 B) | 44★/13f · push 2026-11-26 | Plataforma web instalable (Portugal, INSA) |
| [MDHHS-Bioinformatics/corge](https://github.com/MDHHS-Bioinformatics/corge) | **MIT** (1.086 B) | 12★/1f · push 2026-11-10 | Clustering/linkage bacteriano — laboratorio estatal de Michigan |
| [GenEpiO/genepio](https://github.com/GenEpiO/genepio) | **CC BY 3.0 Unported** (19.467 B) | 26★/10f | Ontología de epidemiología genómica. **Contenido con atribución, usable** |

**La trampa concreta y cara de este piso:** `auspice` es **AGPL-3.0 y es una aplicación web**.
Alojar el visor para un cliente activa la obligación de ofrecer fuente — la distinción
GPL/AGPL que el pase financiero marcó como «la confusión CARA» aquí **no es teórica**: es
exactamente el artefacto que un encargo querría desplegar. `nextclade` y `ncov` (MIT) sí se
empaquetan sin esa carga. **El reparto de Nextstrain es deliberado: el dato y el build son
MIT, el motor y el visor son AGPL.**

### Piso 3 — resistencia antimicrobiana (24 repos ≥10★ en todo el mundo)

| Repo | Licencia (bytes) | Señal | Nota |
|---|---|---|---|
| [pha4ge/hAMRonization](https://github.com/pha4ge/hAMRonization) | **LGPL-3.0** (7.653 B) | 183★/37f · push 2026-11-19 | Normaliza salidas de predictores AMR. **Banda LGPL en forma corta** (7.653 B, no 35 K) |
| [msberends/AMR](https://github.com/msberends/AMR) | **GPL-2.0** (13.170 B) | 118★/30f · push 2026-11-28 | El paquete R de referencia. **Search dice NOASSERTION y es FALSO** (ver trends c13) |
| [tseemann/abricate](https://github.com/tseemann/abricate) | GPL-2.0 | 525★/106f · push 2026-07-17 | **El más estrellado del sub-plano** · cribado masivo AMR/virulencia |
| [tseemann/nullarbor](https://github.com/tseemann/nullarbor) | GPL-2.0 | 145★/38f · push 2025-12-09 | «Reads to report» para salud pública |
| [sanger-pathogens/ariba](https://github.com/sanger-pathogens/ariba) | **GPL-3.0** (35.213 B) | 186★/61f | Wellcome Sanger · **parado 2023-10** · search dice NOASSERTION, es GPL-3 |
| [Microbial-Ecology-Group/AMRplusplus](https://github.com/Microbial-Ecology-Group/AMRplusplus) | GPL-3.0 | 61★/21f · push 2026-11-03 | Pipeline AMR sobre lecturas crudas |
| [genomicepidemiology/ARGprofiler](https://github.com/genomicepidemiology/ARGprofiler) | **Apache-2.0** | 33★/10f | **El permisivo del sub-plano** (DTU) |
| [pha4ge/pipeline-resources](https://github.com/pha4ge/pipeline-resources) | **Apache-2.0** | 68★/37f · push 2026-11-19 | Buenas prácticas de pipeline de salud pública |
| [BorgwardtLab/maldi_amr](https://github.com/BorgwardtLab/maldi_amr) | **BSD-3-Clause** | 47★/16f | Predicción AMR desde MALDI-TOF · parado 2022-10 |

**El sub-plano AMR es el más copyleft de toda esta KB**: de nueve piezas medidas, **seis son
GPL/LGPL** y sólo tres son permisivas (ARGprofiler, pipeline-resources, maldi_amr), de las
cuales una está parada. No es casual: la bioinformática académica nació en GPL.

### Piso 1b — vigilancia ambiental / aguas residuales (7 repos ≥5★ en el mundo)

| Repo | Licencia (bytes) | Señal | Nota |
|---|---|---|---|
| [PHES-ODM/PHES-ODM](https://github.com/PHES-ODM/PHES-ODM) | **CC BY-SA 4.0** (20.198 B) | 61★/18f · push 2026-11-02 | Modelo de datos abierto de vigilancia ambiental. **Su primera línea dice `cc-by-4.0` y su cuerpo dice ShareAlike** (ver trends) |
| [BCCDC-PHL/WasteFlow](https://github.com/BCCDC-PHL/WasteFlow) | GPL-3.0 | 9★/3f | Nextflow para patógenos en aguas residuales (Columbia Británica) |
| [cbg-ethz/cowwid](https://github.com/cbg-ethz/cowwid) | **CC BY-NC-SA 4.0** (19.128 B) | 9★/0f · push 2026-11-16 | ETH Zúrich · SARS-CoV-2/RSV/influenza. **NonCommercial = NO adoptable** |

**Segunda instancia del patrón «CC-NC sobre software»** que c11 registró por primera vez
(israel-drugs-mcp-server): `cowwid` no es un dataset, es *el procedimiento* de vigilancia, y
NonCommercial lo bloquea por completo para un encargo. Y `PHES-ODM` con **ShareAlike sobre un
modelo de datos** significa que un esquema derivado hereda la obligación — importa cuando el
entregable es precisamente un esquema.

## Pase 2026-11-29 (c14) — el substrato de la salud conductual: medición, fenotipado y formulario

El plano de la mente no tiene agentes (ver `agents/top.md`), pero **sí tiene base**, y la base
es buena: permisiva, viva y mantenida por instituciones. Es exactamente la asimetría que
research2guidance tituló en 2026 — *"clinical infrastructure wins the funding race and wellness
apps are priced out"*. Lo que sigue es esa infraestructura, medida.

| Repo | Licencia | Qué aporta al plano | Stars | Último push | Región |
|------|----------|---------------------|-------|-------------|--------|
| [medplum/medplum](https://github.com/medplum/medplum) | Apache-2.0 | Backend FHIR completo (API, auth, bots, subscripciones) sobre el que montar una app conductual sin escribir el EHR. **Push hoy mismo** | 2827 | 2026-11-29 | North America |
| [hapifhir/hapi-fhir](https://github.com/hapifhir/hapi-fhir) | Apache-2.0 | Implementación FHIR de referencia en Java; la que valida el `Questionnaire`/`QuestionnaireResponse` de un PHQ-9 antes de persistirlo | 2458 | 2026-11-29 | Global |
| [StanfordSpezi/Spezi](https://github.com/StanfordSpezi/Spezi) | MIT | Framework de Stanford para apps de salud digital interoperables; módulos de consentimiento, cuestionarios, HealthKit y LLM. **Toda la constelación es MIT** | 261 | 2026-11-22 | North America |
| [onnela-lab/beiwe-backend](https://github.com/onnela-lab/beiwe-backend) | BSD-3-Clause | Backend de *digital phenotyping* de Harvard (Onnela Lab): recoge sensores y uso de móvil como señal conductual longitudinal. La pieza que convierte "cómo está" en una serie temporal | 77 | 2026-11-10 | North America |
| [StanfordSpezi/SpeziHealthKit](https://github.com/StanfordSpezi/SpeziHealthKit) | MIT | Puente a HealthKit: sueño, actividad y variabilidad cardiaca, que son los proxies conductuales que sí existen en el teléfono | 40 | 2026-11-29 | North America |
| [onnela-lab/forest](https://github.com/onnela-lab/forest) | BSD-3-Clause | Librería de análisis de los datos de Beiwe (movilidad, sociabilidad, sueño). Sin ella, Beiwe es almacenamiento | 38 | 2026-11-24 | North America |
| [PlanTL-GOB-ES/lm-biomedical-clinical-es](https://github.com/PlanTL-GOB-ES/lm-biomedical-clinical-es) | Apache-2.0 | Modelos de lenguaje biomédicos y **clínicos en español** del Plan TL del Gobierno de España. El único ancla permisiva en español del plano — y lleva sin push desde 2022-11 | 28 | 2022-11-16 | EMEA |
| [StanfordBDHG/phoenix](https://github.com/StanfordBDHG/phoenix) | MIT | Constructor web de `Questionnaire` HL7 FHIR. **Es la vía limpia al formulario** — ver el aviso de procedencia abajo | 27 | 2026-11-27 | North America |
| [dermatologist/fhirformjs](https://github.com/dermatologist/fhirformjs) | MIT | Convierte un `Questionnaire` FHIR a JSON Schema para renderizarlo en web. Pieza pequeña, licencia limpia, resuelve el render | 23 | 2026-04-21 | APAC |
| [som-shahlab/psych-audio](https://github.com/som-shahlab/psych-audio) | MIT | Análisis del **lenguaje de la psicoterapia** (Stanford SOM/Shah Lab): ASR y métricas sobre sesión real. Único repo MIT del plano que mira la sesión en sí; sin push desde 2020 | 22 | 2020-06-03 | North America |
| [StanfordSpezi/SpeziKt](https://github.com/StanfordSpezi/SpeziKt) | MIT | Versión Kotlin/Android de Spezi. Importa para LATAM y APAC, donde Android domina | 17 | 2026-09-13 | North America |
| [neurobooth/neurobooth-os](https://github.com/neurobooth/neurobooth-os) | BSD-3-Clause | Sincronización y adquisición multimodal para fenotipado digital en cabina (voz, ojo, motor) | 10 | 2026-11-05 | North America |
| [BIDMCDigitalPsychiatry/LAMP-cortex](https://github.com/BIDMCDigitalPsychiatry/LAMP-cortex) | BSD-3-Clause | Pipeline de análisis de mindLAMP. **La única pieza del stack mindLAMP que se puede usar** — ver aviso | 5 | 2026-05-18 | North America |

**Trece filas reales, cero filas de ejemplo.** Existencia por `git ls-remote` (13/13 vivas);
licencia leída por bytes del `LICENSE` real, no del badge.

### 🔴 Aviso 1 — la plataforma de referencia del plano es legalmente inservible

**mindLAMP**, del Division of Digital Psychiatry del Beth Israel Deaconess Medical Center
(Harvard), es *la* plataforma open source de psiquiatría digital: la que cualquier estudio
buscaría primero. Su estado de licencia, verificado fichero a fichero hoy:

| Repo mindLAMP | Licencia real (verificada por bytes) |
|---------------|--------------------------------------|
| [LAMP-dashboard](https://github.com/BIDMCDigitalPsychiatry/LAMP-dashboard) | **AGPL-3.0** (`LICENSE.md`, 35.438 B, "GNU AFFERO GENERAL PUBLIC LICENSE … Version 3") |
| [LAMP-server](https://github.com/BIDMCDigitalPsychiatry/LAMP-server) | **SIN FICHERO DE LICENCIA** (probado `LICENSE`, `LICENSE.md`, `.txt`, `COPYING` en `main` y `master`) |
| [LAMP-platform](https://github.com/BIDMCDigitalPsychiatry/LAMP-platform) | **SIN LICENCIA** (metadato `license` nulo en la API) |
| [LAMP-cortex](https://github.com/BIDMCDigitalPsychiatry/LAMP-cortex) | BSD-3-Clause ✅ |

Conclusión operativa: **el dashboard es AGPL** (copyleft de red: si se ofrece como servicio,
hay que entregar el fuente al usuario), y **el servidor no tiene licencia en absoluto**, lo que
por defecto significa *todos los derechos reservados* — no es "open source permisivo por estar
en GitHub". Para un producto de cliente, el stack mindLAMP **no es un punto de partida**; sólo
`LAMP-cortex` y `LAMP-py` (BSD-3) son reutilizables. Es el mismo error que este KB ya documentó
en el plano del dispositivo (c10): *la cabeza del plano está en copyleft*.

### 🟡 Aviso 2 — procedencia de `phoenix`, y por qué igual es la opción correcta

El constructor de formularios FHIR del plano tiene dos encarnaciones:

- [helsenorge/structor](https://github.com/helsenorge/structor) (91★, 35f, push 2026-06-16),
  de **Norsk Helsenett** (servicio nacional de salud noruego): `license` = **null** en la API y
  **ningún fichero de licencia** en `master`/`main` bajo ningún nombre probado; el README no
  menciona licencia.
- [StanfordBDHG/phoenix](https://github.com/StanfordBDHG/phoenix) (27★, push 2026-11-27): ships
  un `LICENSE` **MIT** de 1.133 B cuyo encabezado dice literalmente *"Original Work Copyright (c)
  2020 Norsk Helsenett SF / Modified Work Copyright (c) 2022 CardinalKit"*.

Es decir: el original nacional está sin licenciar y el derivado de Stanford llega con MIT
explícito. **Recomendación: usar `phoenix`**, no `structor`. Y como la ausencia de licencia hoy
en `structor` no prueba cuál era su estado en 2020, **que legal confirme la procedencia** antes
de empotrarlo en un entregable. No es un hallazgo de incumplimiento; es un hallazgo de que la
cadena de licencia hay que mirarla hacia arriba, no sólo en el repo que se clona.

### 🟡 Aviso 3 — `lforms` del NLM no es OSI, aunque lo parezca

[LHNCBC/lforms](https://github.com/LHNCBC/lforms) (128★, 73f, push 2026-11-19) es el widget del
*National Library of Medicine* que renderiza cuestionarios FHIR — incluido el PHQ-9 canónico — y
la API de GitHub lo marca como `NOASSERTION`. Su `LICENSE.md` real (4.042 B) empieza con
*"Licensing and Copyright Notice and Terms of Use / Owner Notice"*: son **términos de uso propios
del gobierno estadounidense, no MIT ni Apache**. Usable con lectura previa; **no catalogable como
permisivo**. Para un render permisivo limpio existe `fhirformjs` (MIT), en la tabla.

## Pase 2026-11-30 (c15) — el substrato de la plantilla: el solucionador es industrial y el registro de personal lo sostienen 41 estrellas

Capas medidas: **solucionador de cuadrantes**, **registro de plantilla (HRIS)**, **directorio de
profesionales** y **última milla comunitaria**. Licencias leídas por bytes en
`raw.githubusercontent`; existencia verificada con `git ls-remote` (**28/28 vivos, 0 muertos**).

### Capa de solucionador — Apache-2.0, enorme y con push el día del pase

Es la capa permisiva más madura de este plano y una de las más maduras de toda la KB.
**No se construye: se adopta.**

| Repo | Licencia (bytes) | ★ | Forks | Push | Qué aporta |
|------|------------------|---|-------|------|------------|
| [google/or-tools](https://github.com/google/or-tools) | Apache-2.0 (12.419 B) | 14.474 | 2.570 | 2026-11-30 | CP-SAT. El motor de satisfacción de restricciones de referencia; resuelve cuadrantes de enfermería como caso de libro |
| [TimefoldAI/timefold-solver](https://github.com/TimefoldAI/timefold-solver) | Apache-2.0 (11.358 B) | 1.887 | 246 | 2026-11-30 | Solver de planificación para Java/Kotlin/Python, sucesor de OptaPlanner. Trae el **ejemplo de nurse rostering definido sobre la INRC 2010** |
| [TimefoldAI/timefold-quickstarts](https://github.com/TimefoldAI/timefold-quickstarts) | Apache-2.0 (11.357 B) | 609 | 180 | 2026-11-30 | Plantillas ejecutables, entre ellas *employee scheduling*. Es el punto de partida real de un piloto |
| [dwave-examples/nurse-scheduling](https://github.com/dwave-examples/nurse-scheduling) | Apache-2.0 (11.357 B) | 56 | 42 | 2026-02-27 | Formulación del problema de enfermería como QUBO. Útil como **segunda formulación de contraste** |
| [dwave-examples/employee-scheduling](https://github.com/dwave-examples/employee-scheduling) | Apache-2.0 (11.357 B) | 34 | 28 | 2026-07-06 | Disponibilidad + demanda prevista + reglas de gestión |
| [dvorka/shifts-solver](https://github.com/dvorka/shifts-solver) | Apache-2.0 (11.358 B) | 35 | 7 | 2018-08-30 | Turnos con preferencias de empleado. **Parado desde 2018**: citar como referencia, no como dependencia |

⚠️ **Aviso de licencia específico de Timefold:** el repo es Apache-2.0 (*Community Edition*),
pero el proyecto distribuye además una *Enterprise Edition* **que no es open source**. El
entregable tiene que fijar la edición Community explícitamente; si no, el cliente descubre el
límite al escalar.

### Capa de dominio sanitario del cuadrante — MIT, viva y pequeña

Aquí está el valor diferencial: el solver no sabe qué es un *skill mix*.

| Repo | Licencia (bytes) | ★ | Push | Qué aporta |
|------|------------------|---|------|------------|
| [galojix/roster-wizard](https://github.com/galojix/roster-wizard) | MIT (1.068 B) | 65 | 2026-11-28 | **La mejor pieza permisiva del plano.** Django; modela mezcla de competencias (*skill mix*), peticiones del personal y reglas de turno. Vivo: push dos días antes del pase |
| [lab-core/NurseScheduler](https://github.com/lab-core/NurseScheduler) | MIT (1.103 B) | 35 | 2026-11-14 | *Branch and price* sobre la definición de la **INRC-II**. Es el algoritmo de competición, licenciado MIT |
| [aI-lab-glider/nurse-scheduling-frontend](https://github.com/aI-lab-glider/nurse-scheduling-frontend) | MPL-2.0 (16.725 B) | 17 | 2023-01-11 | Front de edición de cuadrantes para fundaciones médicas (Polonia). **MPL-2.0: copyleft por fichero**, aislable |
| [j3soon/nurse-scheduling](https://github.com/j3soon/nurse-scheduling) | AGPL-3.0 (34.523 B) | 15 | 2026-11-26 | Webapp de optimización con backend sustituible. **AGPL: el alojamiento obliga a publicar fuente** — no incorporar al entregable |
| [tuliotoffolo/nrp](https://github.com/tuliotoffolo/nrp) | GPL-3.0 | 2 | 2017-10-06 | Solver académico (Brasil). Copyleft y parado; valor como referencia bibliográfica |

### Capa de registro de plantilla — y aquí el dato incómodo

| Repo | Licencia (bytes) | ★ | Forks | Push | Lectura |
|------|------------------|---|-------|------|---------|
| [iHRIS/iHRIS](https://github.com/iHRIS/iHRIS) | LGPL-3.0 (7.652 B) | 41 | 60 | 2026-11-16 | **El registro de personal sanitario de ministerios de salud, sostenido por 41 estrellas** |
| [UMEC/healthcare-workforce](https://github.com/UMEC/healthcare-workforce) | BSD-2-Clause (1.340 B) | 2 | 3 | 2022-12-09 | Modelado de plantilla sanitaria. Permisiva y parada |
| [gallowayevan/health-workforce-supply-vue](https://github.com/gallowayevan/health-workforce-supply-vue) | MIT (1.070 B) | 3 | 0 | 2026-06-30 | Visualización de oferta de profesionales (Carolina del Norte). Ejemplo real de **dato de oferta publicado por un estado** |

**`org:dhis2 human resource` = 0.** El substrato sanitario más desplegado del Sur Global
—DHIS2, sistema nacional de ~80 países según el pase c13— **no cubre la plantilla**. Quien la
cubre es iHRIS, y su ratio es **60 forks / 41★ = 1,46 forks por estrella**.

Por la regla de los ciclos 6-7 de esta KB (ratio ★/forks separa *sistema desplegado* de
*librería*), iHRIS es inequívocamente un **sistema desplegado**: nadie forkea 60 veces una
librería de 41 estrellas, se forkea porque **cada ministerio mantiene su instancia**. Es el
segundo caso más extremo medido en la KB, tras el del plano de dispositivo (25 forks por
estrella). Consecuencia práctica: el registro de quién puede ejercer la medicina en decenas de
países depende de un proyecto que, por métrica de GitHub, parecería abandonable.

### Capa de directorio de profesionales — tres anclas oficiales, una por región

Es el hallazgo regional del pase: la misma función (*¿quién es este profesional y qué puede
hacer?*) tiene artefacto permisivo en tres regiones, **y las tres lo publica el Estado o el
organismo de estándares nacional**.

| Repo | Región | Licencia (bytes) | ★ | Push | Qué es |
|------|--------|------------------|---|------|--------|
| [ansforge/IG-fhir-repertoire-offre-ressources-sante](https://github.com/ansforge/IG-fhir-repertoire-offre-ressources-sante) | EMEA (Francia) | MIT (1.105 B) | 2 | 2026-11-26 | Guía de implementación FHIR del **Répertoire national de l'Offre et des Ressources en santé (ROR)**, publicada por la **Agence du Numérique en Santé**. Oficial y MIT |
| [hl7au/au-fhir-pd](https://github.com/hl7au/au-fhir-pd) | APAC (Australia) | MIT (1.062 B) | 5 | **2026-11-30** | Perfiles FHIR australianos de directorio de profesionales, de HL7 Australia. **Push el día del pase** |
| [klaritylabs-us/klarity-exhibit-18-plan-net-directory](https://github.com/klaritylabs-us/klarity-exhibit-18-plan-net-directory) | North America | MIT (1.069 B) | 0 | 2026-10-13 | Valida JSON de `PractitionerRole` de **Da Vinci Plan-Net**. Nuevo (oct-2026) y sin tracción, pero es el único validador permisivo del perfil |
| [andrewallenbruce/provider](https://github.com/andrewallenbruce/provider) | North America | **MIT** (ver trampa de R) | 32 | 2026-11-21 | Interfaz *tidy* a las APIs públicas de CMS/NPPES. **La API lo reporta `NOASSERTION`: es MIT** |
| [neilharvey94044/NPPES-Data-Load](https://github.com/neilharvey94044/NPPES-Data-Load) | North America | MIT (1.068 B) | 16 | 2020-05-14 | Carga el volcado completo de NPPES a base de datos. Parado, pero el formato del volcado apenas cambia |
| [dmccallie/nppes_fhir_demo](https://github.com/dmccallie/nppes_fhir_demo) | North America | Apache-2.0 | 16 | 2018-08-20 | Expone NPPES como servicio FHIR. **Demo de 2018**: valor arquitectónico, no dependencia |

`FHIR Practitioner PractitionerRole` → **2 resultados en todo el mundo**, y los dos son los dos
primeros de esta tabla. Es una de las consultas con TOTAL más bajo que esta KB ha registrado para
una función que **todo sistema sanitario necesita**.

### Capa de última milla comunitaria — copyleft fuerte, y es la que está desplegada

| Repo | Licencia (bytes) | ★ | Forks | Push | Lectura |
|------|------------------|---|-------|------|---------|
| [medic/cht-core](https://github.com/medic/cht-core) | AGPL-3.0 (34.520 B) | 565 | 438 | **2026-11-30** | *Community Health Toolkit*. La plataforma de trabajadores comunitarios de salud; 0,78 forks/★ = sistema desplegado. **AGPL: no incorporar al entregable** |
| [sys6-exe/SanRaksha](https://github.com/sys6-exe/SanRaksha) | Apache-2.0 (11.357 B) | 4 | 3 | 2026-06-10 | Plataforma de salud materna para trabajadoras ASHA (India) |
| [somuai/Saasthi](https://github.com/somuai/Saasthi) | MIT (1.072 B) | 2 | 0 | 2026-08-18 | *Offline-first* para el millón de trabajadoras ASHA de India |

**El patrón ASHA, dicho sin adornos:** India tiene más de un millón de trabajadoras sanitarias
comunitarias y su oferta open source es un **enjambre de repos de escala hackathon** —
`Intelli-Asha` (MIT, 4★, creado jun-2026), `Saasthi` (MIT, 2★, creado ago-2026), `SanRaksha`
(Apache-2.0, 4★), y una decena a 0★. Licencias permisivas, cero durabilidad. La plataforma que
**sí** está desplegada en esa capa es `cht-core`, y es AGPL-3.0.

### Dos ceros genuinos de este plano, dichos explícitamente

No son silencio de búsqueda: son huecos medidos, y en los dos casos el acortamiento devuelve
**colisión, no oferta**.

- **`continuing professional development health` → 4 resultados en todo el mundo**, y los cuatro
  son colisiones: un repo de *coaching* personal, un informe de tendencias sanitarias de India de
  2016, un README de perfil y un repo de documentación. **La formación continua obligatoria del
  clínico es ley en casi todos los países y no tiene software abierto.**
- **`task shifting health` → 4 resultados**, todos colisión (`Shift from reactive...`, una app de
  tareas de estudio, una nota de vacunación). La delegación de tareas es la recomendación central
  de la OMS para la escasez de personal y **no tiene un solo artefacto**.

## Pase 2026-12-01 (c16) — fundaciones del plano de la cadena de suministro

Nueve piezas fundacionales verificadas por bytes de licencia y por `pushed_at`. La estructura es
**capa de norma permisiva / capa vertical copyleft sin excepción**, y se detalla en
`repos/trending.md` (c16).

| Repo | Licencia (bytes) | ★ | Forks | Push | Para qué sirve en un encargo |
|------|------------------|---|-------|------|------------------------------|
| [gs1/gs1-syntax-engine](https://github.com/gs1/gs1-syntax-engine) | Apache-2.0 | 54 | — | — | **Parsea y valida** *element strings* y Application Identifiers GS1. Es la pieza que decide si un DataMatrix leído en un almacén es válido |
| [gs1/gs1-barcode-engine](https://github.com/gs1/gs1-barcode-engine) | Apache-2.0 | 41 | — | — | **Genera** simbología (GS1 DataMatrix, GS1-128). La mitad emisora de la anterior |
| [gs1/GS1_DigitalLink_Resolver_CE](https://github.com/gs1/GS1_DigitalLink_Resolver_CE) | Apache-2.0 (11.357 B) | 66 | 45 | 2026-11-02 | Resolver de GS1 Digital Link: de un código a la ficha, el prospecto o el lote |
| [gs1/WebVoc](https://github.com/gs1/WebVoc) | Apache-2.0 | 54 | — | — | Vocabulario web de GS1: el puente a datos enlazados |
| [openepcis/epcis-repository-ce](https://github.com/openepcis/epcis-repository-ce) | Apache-2.0 (11.357 B) | 18 | 6 | 2026-11-28 | **Repositorio de eventos EPCIS 2.0.** El libro mayor de «qué, cuándo, dónde, por qué» de cada unidad |
| [openepcis/openepcis-epc-digitallink-translator](https://github.com/openepcis/openepcis-epc-digitallink-translator) | Apache-2.0 (11.357 B) | 7 | 4 | 2026-11-28 | Traduce EPC URN ⇄ GS1 Digital Link. Lib Java + extensiones Quarkus |
| [openepcis/openepcis-event-hash-generator](https://github.com/openepcis/openepcis-event-hash-generator) | Apache-2.0 | 13 | — | — | Hash canónico de eventos: **integridad y no repudio** sin blockchain |
| [louisaxel-ambroise/epcis](https://github.com/louisaxel-ambroise/epcis) | **Apache-2.0 en aviso corto de 560 B** (la API dice `NOASSERTION`) | 36 | 14 | **2026-11-23** | Implementación **viva** de EPCIS v1.x + 2.0 en .NET 11. La alternativa a la anterior si la casa es Microsoft |
| [openboxes/openboxes](https://github.com/openboxes/openboxes) | **EPL-1.0** (11.447 B) | **938** | 521 | **2026-11-30** | WMS sanitario desplegado en centros y respuesta a desastres. El incumbente abierto del plano |

### Dos piezas más que hay que conocer para NO usarlas mal

| Repo | Licencia (bytes) | ★ | Push | Por qué entra con advertencia |
|------|------------------|---|------|-------------------------------|
| [OpenLMIS/openlmis-ref-distro](https://github.com/OpenLMIS/openlmis-ref-distro) | AGPL-3.0 (34.520 B) | 74 | 2026-11-30 | Sistema de información de last-mile vivo y serio, **pero es una app web bajo AGPL**: alojarla para un cliente activa la cesión de fuente ante sus usuarios |
| [msupply-foundation/open-msupply](https://github.com/msupply-foundation/open-msupply) | **mSupply OSL v1 (6.274 B)** | 45 | 2026-11-30 | LMIS de referencia en el Pacífico y África, **pero su concesión depende de que el beneficiario viva en una economía de ingreso bajo o medio del Banco Mundial** (P37) |

### Huecos de fundación, medidos

- **`FHIR supply chain` = 1 repo en el mundo** (`gabzsmallz/chp-scis-prototype`, 0★). Los recursos
  `SupplyRequest`, `SupplyDelivery` e `InventoryReport` existen en la norma y **no tienen una sola
  implementación abierta con tracción**, mientras `FHIR` aparece 236 veces en esta KB. Es el hueco
  de fundación más nítido del pase: el estándar clínico y el estándar logístico **no se tocan**.
- **`GDSN product data healthcare` = 0** y **`UDI device identifier FDA` = 0.** El catálogo maestro
  de producto —la tabla sin la cual ninguna trazabilidad cuadra— no tiene capa abierta.
- **`inventory forecasting open source stars:>=100` = 0.** No hay ni un repo de previsión de
  inventario, de ningún sector, por encima de 100★.
- **`EPCIS repository stars:>=10` = 4 EN TODO EL MUNDO**, y **dos de los cuatro están parados**
  (`FasTnT` 2023-02, `Fosstrak` 2019-01). La norma que sostiene la trazabilidad farmacéutica
  mundial tiene **dos implementaciones vivas**.

## Pase 2026-12-01 (c17) — el plano del registro civil: la capa de implementación es permisiva y la ESPECIFICACIÓN no lo es

### Fundacionales del plano — 13 repos, licencia establecida por lectura de bytes

| Repo | Licencia (bytes + sha256-12) | Qué es, medido | Tracción | Región |
|---|---|---|---|---|
| [opencrvs/opencrvs-core](https://github.com/opencrvs/opencrvs-core) | **MPL-2.0** (18.494 B, `baf71bd9842d`) | Plataforma de registro civil completa: notificación → declaración → registro → certificado. **Buque insignia del plano** | **123★ / 114f** · push **2026-12-01 (hoy)** | Global |
| [nightingaleproject/vrdr-dotnet](https://github.com/nightingaleproject/vrdr-dotnet) | **Apache-2.0** (11.351 B, `9f2822819277`) | Produce y consume el estándar FHIR **VRDR**; convierte a/desde el formato **IJE** de mortalidad | 13★ / 13f · push **2026-11-30** | North America |
| [nightingaleproject/canary](https://github.com/nightingaleproject/canary) | **Apache-2.0** (11.351 B, `9f2822819277`) | *Framework* de prueba de VRDR para productores **y** consumidores: verificador de sintaxis, generador de registros, conversor IJE | 11★ / 6f · push 2026-02-14 | North America |
| [nightingaleproject/Reference-NCHS-API](https://github.com/nightingaleproject/Reference-NCHS-API) | **Apache-2.0** (11.357 B, `c71d239df917`) | Implementación de referencia de la API FHIR del NCHS | 10★ / 3f · push 2026-03-12 | North America |
| [nightingaleproject/VRDR_javalib](https://github.com/nightingaleproject/VRDR_javalib) | **Apache-2.0** (11.357 B, `c71d239df917`) | Librería Java de VRDR y de *VRDR Messaging* | 3★ / 1f · push 2025-05-09 | North America |
| [nightingaleproject/vital-records-dotnet](https://github.com/nightingaleproject/vital-records-dotnet) | **Apache-2.0** (11.351 B, `9f2822819277`) | Sucesor unificado .NET de registros vitales (muerte + nacimiento) | 3★ / 1f · push **2026-11-24** | North America |
| [verbal-autopsy-software/interva](https://github.com/verbal-autopsy-software/interva) | **GPL-3.0** (35.149 B, `3972dc9744f6`) | Puerto **Python** del algoritmo InterVA de asignación de causa de muerte | 0★ · push 2025-05-07 | Global |
| [verbal-autopsy-software/InterVA5](https://github.com/verbal-autopsy-software/InterVA5) | **GPL-3.0** (35.141 B, `589ed823e9a8`) | Paquete R de InterVA-5 | 0★ · push **2026-06-11** | Global |
| [verbal-autopsy-software/openVA](https://github.com/verbal-autopsy-software/openVA) | **GPL-2** — `DESCRIPTION`, **sin fichero de licencia** | *Suite* que orquesta InterVA4/5, InSilicoVA, NBC y Tariff. **Cabeza del ecosistema de autopsia verbal** | 1★ / 3f · push 2025-09-24 | Global |
| [verbal-autopsy-software/openva_pipeline](https://github.com/verbal-autopsy-software/openva_pipeline) | **GPL-3.0** (32.472 B, `c61f12da7cda`) | Automatiza el procesado de datos de autopsia verbal (ODK → algoritmo → DHIS2) | 2★ · push 2025-05-07 | Global |
| [AlertaDengue/PySUS](https://github.com/AlertaDengue/PySUS) | **GPL-3.0** (35.149 B, `3972dc9744f6`) | Descarga SIM (mortalidad) y SINASC (nacidos vivos) de DATASUS. **El repo más estrellado del plano en LATAM** | **257★ / 103f** · push 2026-11-23 | LATAM |
| [ONSdigital/crvs.pkg](https://github.com/ONSdigital/crvs.pkg) | **MIT** (1.068 B, `8e8264456814`) | Paquete R de la **ONS británica** para producir estadística vital a partir de datos de registro civil | 0★ / 1f · push 2026-05-29 | EMEA |
| [HMPO/death-registration](https://github.com/HMPO/death-registration) | **MIT** (1.105 B, `6dc768320ae8`) — `LICENCE.txt`, *Crown Copyright (Government Digital Service)* | «Register a death online» del **Passport Office británico**. 14 ficheros: es delgado, **no es un EDRS** | 0★ / 1f · push 2026-10-29 | EMEA |

**13 filas, 13 repos vivos, 13 licencias establecidas.** Sin fila de cabecera convertida en dato y
sin relleno.

### El hallazgo central del pase: la IMPLEMENTACIÓN es permisiva y la ESPECIFICACIÓN no tiene licencia

Esta es la inversión exacta del patrón de c16 («quien publica la norma, la licencia bien»), y por
eso **c16 queda matizado, no confirmado**:

| Capa | Artefacto medido | Licencia |
|---|---|---|
| **Especificación** | [HL7/vrdr](https://github.com/HL7/vrdr) — la IG de VRDR, **251 ficheros** | **SIN fichero de licencia** (probado: 2 ramas × 11 nombres + listado del árbol) |
| **Instrumento** | [SwissTPH/WHO-VA](https://github.com/SwissTPH/WHO-VA) — el **Instrumento de Autopsia Verbal OMS 2022**, 7 ficheros, todo XLSForm/ODK + xlsx | **SIN licencia**, y es el cuestionario contra el que hay que recoger |
| **Implementación** | nightingaleproject × 6 | **Apache-2.0 / MIT** |
| **Algoritmo** | verbal-autopsy-software × 11 | **GPL-2 y GPL-3 mezclados** (ver abajo) |
| **Plataforma** | opencrvs-core | **MPL-2.0** |

⇒ **La regla de c16 falla en este plano en su forma fuerte.** Quien publica la norma (HL7) **no la
licencia**; quien publica el instrumento (OMS/SwissTPH) **tampoco**. Lo permisivo es la capa
*cliente* que escribe el gobierno federal a través de MITRE. La formulación que sobrevive es más
débil y más útil: **quien tiene que ser implementado por terceros licencia bien; quien sólo tiene
que ser obedecido, no.** Un cliente puede implementar VRDR con código Apache-2.0 y, aun así, **la
IG que debe cumplir no le concede derechos de redistribución**.

### El riesgo de licencia concreto del plano: GPL-2 y GPL-3 en el mismo grafo de dependencias

Medido paquete por paquete, con la ubicación de la concesión en cada caso:

| Paquete | Dónde está la concesión | Versión |
|---|---|---|
| `openVA` (la cabeza) | `DESCRIPTION` raíz, **sin LICENSE** | **GPL-2** |
| `InSilicoVA` | `InSilicoVA/DESCRIPTION` — **anidado un nivel** | **GPL-2** |
| `Tariff` | `Tariff/DESCRIPTION` — **anidado** (790 B, `b5fc6ebcf142`) | **GPL-2** |
| `InterVA4` | `DESCRIPTION` raíz | **GPL-3** |
| `InterVA5` | `LICENSE` (35.141 B, `589ed823e9a8`) | **GPL-3** |
| `interva`, `pyCrossVA`, `CrossVA`, `vacheck`, `openva_pipeline` (puertos Python y utilidades) | `LICENSE` | **GPL-3** |

**`openVA` es GPL-2 y declara como dependencias paquetes GPL-3.** GPL-2-sólo y GPL-3 son
licencias **mutuamente incompatibles**; esto no es una opinión sobre el resultado legal —que
corresponde a asesoría— sino **la constatación de que la cuestión existe en la cabeza del
ecosistema** y de que nadie la ha resuelto en el repositorio. **Consecuencia operativa y
accionable: para una construcción nueva, usar los puertos Python (`interva`, `pyinsilicova`,
`pyCrossVA`), que son GPL-3 de forma uniforme**, y no vendorizar la pila R. Y en los dos casos es
copyleft fuerte ⇒ **servicio separado, nunca dentro de un entregable propietario**.

Añadido: **`verbal-autopsy-software/nbc4va`, que la propia documentación de `openVA` lista como
dependencia requerida, es un slug MUERTO** (`git ls-remote` = fallo). El espejo `cran/nbc4va`
existe. Una dependencia declarada del paquete cabecera no resuelve en GitHub.

### Cuatro formas NUEVAS de fallo del chequeo de licencia, todas cazadas en este pase

Las 8-10 formas registradas en pases anteriores de esta flota (ausencia, abreviación,
solo-metadatos, fuera-de-raíz, tres-en-uno, cuerpo-dañado, plantilla-sin-titular, delegación-a-404,
y el siete-en-uno de 155 KB de automotive) **no cubren ninguna de estas cuatro**:

1. **Concesión en el manifiesto del lenguaje, no en un fichero de licencia.** `openVA` (GPL-2),
   `InterVA4` (GPL-3) y `WHOicd` (MIT) **no tienen licencia localizable por nombre de fichero**:
   está en `DESCRIPTION`. Igual en npm: `opencrvs/dci-crvs-api` → `package.json` dice **MIT**;
   `opencrvs/mosip` → **MPL-2.0**. Cinco repos, cero ficheros de licencia, cinco concesiones
   válidas. **Esta forma es SISTEMÁTICA POR ECOSISTEMA, no accidental por repo**: en R y en npm es
   la ubicación *normal*, así que un chequeo de fichero-en-raíz **falla en bloque** sobre
   ecosistemas enteros.
2. **La concesión de 43 bytes por referencia.** `WHOicd/LICENSE` = 43 B con sólo `YEAR:` y
   `COPYRIGHT HOLDER:`; la concesión es `MIT + file LICENSE` en el `DESCRIPTION`. El fichero
   existe, se lee, y **por sí solo no concede nada**.
3. **`LICENCE.txt` — ortografía británica MÁS extensión.** Costó **dos** repos en este mismo pase:
   `HMPO/death-registration` (MIT, Crown Copyright) y `verbal-autopsy-software/DHIS2_VA_program`
   (GPL-3.0, 35.141 B `589ed823e9a8`). Un barrido de 11 nombres × 2 ramas que incluía `LICENCE` y
   `LICENCE.md` **pero no `LICENCE.txt`** los declaró «sin licencia» a los dos. **El hueco era la
   lista de nombres, no el repo.**
4. **El manifiesto anidado.** `InSilicoVA/DESCRIPTION` y `Tariff/DESCRIPTION` están **un nivel por
   debajo de la raíz**: ni el fichero de licencia ni el manifiesto estaban donde se buscaba.

### Control de bytes: la etiqueta de la API no es función del fichero — probado

El pase anterior de automotive dejó escrito que «`NOASSERTION` ni siquiera engaña de forma
consistente». **Este pase lo prueba de la forma más fuerte posible:**

> [getodk/collect](https://github.com/getodk/collect) y [getodk/central](https://github.com/getodk/central)
> tienen **el MISMO fichero de licencia, byte a byte**: 10.493 B, `c93c2d53df30`, Apache-2.0 en
> formato markdown. La API etiqueta **`collect` como `NOASSERTION`** y **`central` como
> `Apache-2.0`**. **Mismos bytes, dos etiquetas, misma organización.**

Eso cierra la cuestión: la etiqueta **no es una lectura del fichero** y no sirve ni como *prior*.
Y `NOASSERTION` suma aquí su **cuarto significado distinto** en tres industrias de esta flota:
en automotive fue BSL-1.1 / *all rights reserved* / propietaria de proveedor; en education fue MIT
y LGPL; **aquí es MPL-2.0 y Apache-2.0 perfectamente limpias** (`opencrvs-core`, `getodk/collect`).

**Variantes de bytes de la MISMA licencia, acumuladas por esta flota:**

| Licencia | Variantes medidas |
|---|---|
| **Apache-2.0** | **cinco**: 10.493 B `c93c2d53df30` (markdown, getodk ×2) · 11.317 B `7915fc5b0477` · 11.351 B `9f2822819277` (×3) · 11.357 B `c71d239df917` (×3) · 11.358 B `cfc7749b96f6` (registrada por automotive y education) |
| **MPL-2.0** | **dos, y la misma licencia separada por 1.619 B**: `opencrvs-core` 18.494 B `baf71bd9842d` (markdown, abre con `# Mozilla Public License Version 2.0`) vs `opencrvs-countryconfig` 20.113 B `a19c63485444` (texto plano) |
| **GPL-3.0** | 35.149 B `3972dc9744f6` · 35.147 B `8ceb4b9ee5ad` · 35.141 B `589ed823e9a8` · 34.904 B `585e25ef8f59` (markdown) · **32.472 B `c61f12da7cda`** (`openva_pipeline`: **2,7 KB más corto que el texto completo** — cuerpo posiblemente recortado, se marca y no se da por bueno) |
| **MIT** | ocho tamaños entre 1.063 y 1.105 B; **1.063 B con dos hashes distintos** (`5036e4463aab` vs `97fce0b2ba0e`) y **1.068 B con tres** |

**La cadena de control canónico ahora cruza TRES industrias:** el GPL-3.0 de **35.149 B
`3972dc9744f6`** es byte-idéntico en `interva`, `vacheck`, `samirarman/brazil-death-data` y
`AlertaDengue/PySUS` (healthcare) **y es el mismo hash que automotive registró** para
`mbolaric/esm-parser` y `lfeabreu/cronotacografoAPI`. Seis repos, dos industrias, dos continentes,
un hash. ⇒ **El formateo (markdown vs. texto plano) explica más varianza de bytes que la licencia
misma, y el conteo de bytes sigue sin identificar una concesión.**

## Pase 2026-12-02 (c18) — repos fundacionales del plano de la ambulancia

**Diez repos reales, verificados uno por uno.** Todas las URLs resueltas con `git ls-remote`
(**53/53 del pase, 0 muertas**) y **todas** las licencias leídas por bytes con sha256, con el test
correcto (**código HTTP + tamaño**, para no confundir `404` con `200-con-0-bytes`).

| Repo | Licencia (leída por bytes) | ★/forks | Último push | Lenguaje | Para qué sirve de base |
|---|---|---|---|---|---|
| [Resgrid/Core](https://github.com/Resgrid/Core) | Apache-2.0 11.331 B `ce3eb20818c0` | 240/95 | 2026-11-30 | C# | **El mejor substrato permisivo del plano.** CAD completo: despacho, personal, turnos, AVL, logística |
| [openises/TicketsCAD](https://github.com/openises/TicketsCAD) | GPL-2.0 17.982 B `91df39d1816b` | 16/6 | 2026-11-27 | PHP | CAD «keyboard-first» para bomberos voluntarios, ARES/RACES, CERT y EMS. Activo; sucede a `openises/tickets` (v3.44) |
| [crowdcad/crowdcad](https://github.com/crowdcad/crowdcad) | AGPL-3.0 34.523 B `8486a10c4393` | 9/11 | 2026-11-30 | TypeScript | CAD moderno específico de EMS. **AGPL: sólo como servicio separado, nunca enlazado en el entregable** |
| [uoa-ems-research/JEMSS.jl](https://github.com/uoa-ems-research/JEMSS.jl) | Apache-2.0 11.357 B `c71d239df917` | 18/6 | 2024-06-28 | Julia | Simulación de despacho y **ubicación óptima de ambulancias** (Univ. de Auckland). Permisivo pero congelado desde 2024 |
| [Jython1415/zolltools](https://github.com/Jython1415/zolltools) | MIT 1.065 B `678e47b21a1f` | 1/0 | 2025-02-06 | Python | Única herramienta permisiva que **parsea el dataset nacional NEMSIS**. 20 issues abiertos sobre 1★: mide el racionamiento del dato |
| [IHE/EMS](https://github.com/IHE/EMS) | CC-BY-4.0 18.656 B `9e5f1b3c610b` | 9/2 | 2026-06-25 | XSLT | Perfil de interoperabilidad EMS del subgrupo **IHE PCC**. La especificación, no la implementación |
| [Schrolli91/BOSWatch](https://github.com/Schrolli91/BOSWatch) | GPL-2.0 18.046 B `db296f2f7f35` | 133/57 | 2022-07-07 | Python | **Decodifica el busca del despacho alemán (POCSAG/FMS) por SDR.** Integración por radio donde no hay API |
| [abrain/einsatzverwaltung](https://github.com/abrain/einsatzverwaltung) | GPL-2.0 18.026 B `39db8f9acf03` | 66/16 | 2026-11-28 | PHP | Informe **público** de intervenciones (WordPress). 54 issues abiertos: mantenimiento real |
| [SituationBoard/SituationBoard](https://github.com/SituationBoard/SituationBoard) | AGPL-3.0 34.523 B `0d96a4ff68ad` | 28/6 | 2025-10-01 | Python | Panel de alarma para parques de bomberos |
| [rodneygauna/emberstone](https://github.com/rodneygauna/emberstone) | GPL-3.0 35.149 B `3972dc9744f6` | 3/0 | 2025-11-14 | JavaScript | Gestión full-stack de servicios de bomberos y EMS. Joven, copyleft fuerte |

### Lo que NO sirve de base, dicho con el motivo
- [AxialExchange/nemsis](https://github.com/AxialExchange/nemsis) (5★, **sin licencia**, 2017-12-18),
  [twodawg/Nemsis34](https://github.com/twodawg/Nemsis34) (3★, sin licencia, 2017, y es **v3.4**, dos
  versiones por detrás del v3.5 exigido) y [ami-kl/nemsis-md](https://github.com/ami-kl/nemsis-md)
  (1★, sin licencia): **es TODO lo que GitHub ofrece con el nombre del estándar.** Sin licencia y
  entre siete y nueve años sin tocar.
- [cmertz11/OpenTraumaRegistry](https://github.com/cmertz11/OpenTraumaRegistry) (5★, MIT 1.068 B
  `accd2c10286b`): licencia ideal, **abandonado desde 2022-12-08**. Se cita como referencia de modelo
  de datos, no como base de entrega.
- [jenkstom/AwesomeEMS](https://github.com/jenkstom/AwesomeEMS) (27★, Apache-2.0 11.357 B
  `b40930bbcf80`): lista curada útil **pero de 2016-11-08**; sus enlaces hay que reverificar uno a uno.

### ⚠️ CONTROLES DE BYTES — y este pase da el resultado más limpio de la flota sobre MIT
**DIEZ ficheros MIT, DIEZ HASHES DISTINTOS, SIETE TAMAÑOS DISTINTOS**, todos en este mismo pase (contado, no estimado):

| Tamaño | sha256 (12) | Repo |
|---|---|---|
| 1.064 B | `23fc97542120` | dowon-1/CPR_Clustering |
| 1.065 B | `678e47b21a1f` | Jython1415/zolltools |
| 1.065 B | `d232df42f545` | monajm36/nlp-ohca-classifier |
| 1.067 B | `00349037bb05` | ohnaeun111/Pre_hospital_mortality |
| 1.067 B | `831dccd84052` | ohnaeun111/Patient-Adaptive-…-RL |
| 1.068 B | `accd2c10286b` | cmertz11/OpenTraumaRegistry |
| 1.068 B | `a1472d7eca1d` | Rhune-Druid/nocitrak |
| 1.070 B | `df951a93c8f5` | alluriv2/911CallSight |
| 1.072 B | `5886e3f394d4` | rupeshbharambe24/RapidEMS |
| 1.108 B | `7d2ce5f1de7b` | SnailyCAD/snaily-cadv4 |

**TRES tamaños aparecen con más de un hash** (1.065, 1.067, 1.068) — y el par de 1.067 B es
**del MISMO AUTOR** (`ohnaeun111`), dos repos, mismo tamaño, hashes distintos. Súmese que legal
registró **cuatro MIT de 1.071 B con cuatro hashes**: **ni la etiqueta ni el tamaño identifican una
concesión; sólo el hash.**

**Cruces entre industrias, y uno llega a tres industrias y seis países:**
- **GPL-3.0 35.149 B `3972dc9744f6`** aparece aquí en `emberstone` (US) y
  `advanced-mobile-location` (DE), y ya estaba en `openXJV` (DE) y `ecourts` (IN) de **legal**, y en
  `esm-parser` (IT) y `cronotacografoAPI` (BR) de **automotive** ⇒ **6 repos, 3 industrias, 6 países.**
- **AGPL-3.0 34.523 B** da **DOS formas de bytes distintas en este mismo pase**:
  `0d96a4ff68ad` en `SituationBoard` —**idéntico** al de `open-legal-products/mike` (legal) y
  `OCA/fleet` (automotive)— y **`8486a10c4393`** en `crowdcad`. **Mismo tamaño exacto, bytes
  distintos**: el control más fino que ha producido la flota.
- **Apache-2.0 va ya por SIETE formas**, y **11.357 B aparece con DOS hashes aquí mismo**:
  `c71d239df917` (`JEMSS.jl`, ya visto en legal) y `b40930bbcf80` (`AwesomeEMS`). Con las previas
  —11.358 `cfc7749b96f6`, 11.381 `7377ca5a1bd8`, 11.331 `ce3eb20818c0` (nueva, `Resgrid`),
  11.314 `a0a36f656691` y 10.293 `cb3734cc8c17`.
- **CC-BY-4.0, dos formas**: 18.656 B `9e5f1b3c610b` (`IHE/EMS`) y 18.649 B `95df2e956486`
  (`Taktische-Zeichen`) — **7 bytes de diferencia** entre dos ficheros de la misma licencia.

## Pase 2026-12-02 (c19) — el substrato del órgano: tres tiers, tres licencias, y el mejor simulador de EMEA sin licencia

Todo lo de abajo está **resuelto con `git ls-remote` en el momento de publicar** y su licencia
**medida por bytes** (tamaño + sha256 de 12), no leída de la insignia ni del campo de la API — que
en este plano **se contradicen entre sí dos veces** (ver más abajo).

### Tier 1 — Inmunogenética: el acto central del plano, y es COPYLEFT en bloque
`py-ard` hace la **reducción ARD** de alelos HLA (la operación sin la cual dos tipajes no son
comparables). Es el repo con más tracción del plano entero y está **activo**.

| Repo | Qué es | Licencia (MEDIDA) | ★/forks | Último push |
|---|---|---|---|---|
| [nmdp-bioinformatics/py-ard](https://github.com/nmdp-bioinformatics/py-ard) | Reducción ARD de HLA en Python | **LGPL-3.0**: `LICENSE` 7.652 B `e3a994d82e64` **+** `COPYING` 35.147 B `8ceb4b9ee5ad` | **20★/17f** | 2026-11-21 |
| [nmdp-bioinformatics/GFE](https://github.com/nmdp-bioinformatics/GFE) | Gene Feature Enumeration | **LGPL-3.0** 7.652 B `e3a994d82e64` | — | — |
| [nmdp-bioinformatics/gfe-db](https://github.com/nmdp-bioinformatics/gfe-db) | IPD-IMGT/HLA como grafo | **GPL-3.0** 35.141 B `589ed823e9a8` | 11★/14f | 2026-08-08 |
| [nmdp-bioinformatics/py-gfe](https://github.com/nmdp-bioinformatics/py-gfe) | Notación GFE desde secuencia | **GPL-3.0**, `LICENSE` == `COPYING` 35.147 B `8ceb4b9ee5ad` | — | — |

**Dos licencias no son licencia dual.** GitHub informa de py-ard «LGPL-3.0, GPL-3.0 licenses found»
y eso asusta sin motivo: **LGPL-3 es un addendum que exige distribuir el texto de GPL-3 al lado**,
así que `LICENSE`(LGPL) + `COPYING`(GPL) es la **forma canónica de UNA licencia LGPL-3**, no un dual.
⇒ Leed los DOS ficheros antes de escalar un hallazgo de licencia.

**Y una contradicción real, en sentido contrario:** el README de `py-gfe` dice *«Free software:
LGPL 3.0»* y **sus bytes dicen GPL-3 dos veces** (`LICENSE` y `COPYING` byte a byte idénticos,
35.147 B `8ceb4b9ee5ad`). Para una integración, **manda el fichero**: es GPL-3, no LGPL-3, y la
diferencia es exactamente si podéis enlazarlo desde código propietario.

### Tier 2 — Intercambio cruzado de riñón (KPD): el tier más denso, y la frontera de licencia cae en el medio
Es la capa **algorítmicamente más rica** del plano (ILP, ciclos y cadenas de donante altruista) y la
única con oferta permisiva real.

| Repo | Qué es | Licencia (MEDIDA) | ★/forks | Push | Región |
|---|---|---|---|---|---|
| [jamestrimble/kidney_solver](https://github.com/jamestrimble/kidney_solver) | Solver de ciclos/cadenas; **es el matching que otros repos declaran reutilizar** | **GPL-2.0** 18.049 B `f148a40cd03c` | 9★/**12f** | 2023-05-01 | EMEA (RU) |
| [JohnDickerson/KidneyExchange](https://github.com/JohnDickerson/KidneyExchange) | Solvers max-weight, failure-aware, fairness-aware + simulador dinámico | **GPL-2.0** 18.376 B `07cb855f792a` | **17★/17f** | 2020-05-16 | North America |
| [ndurvasula/OpenKPD](https://github.com/ndurvasula/OpenKPD) | Plataforma de simulación KPD | **GPL-2.0** 18.376 B `07cb855f792a` ⟵ **byte a byte idéntico al anterior** | — | — | North America |
| [sukolsak/kpd_opt](https://github.com/sukolsak/kpd_opt) | Matching óptimo, cadenas largas (Anderson et al. 2015), Julia+Python | **MIT 1.077 B** `e7bb9ebb6ac0` | 0★ | 2021-04-14 | North America |
| [armandocantovar-a11y/kpd-mexico-optimizer](https://github.com/armandocantovar-a11y/kpd-mexico-optimizer) | ILP (HiGHS) de ciclos + cadenas **calibrado a distribuciones epidemiológicas mexicanas** | **MIT 1.077 B** `ec02bacec9bc` | 0★ | **2026-11-25** | **LATAM** |
| [9t8/quantum_kidney](https://github.com/9t8/quantum_kidney) | Intercambio por computación cuántica | **MIT** 1.083 B `af8e551cd1ac` | 0★ | — | — |
| [arcaulfield/KidneyPairedDonation](https://github.com/arcaulfield/KidneyPairedDonation) | Simulador de programa KPD | **NINGUNA en la raíz** | — | — | North America |
| [ptoulis/kidney-exchange](https://github.com/ptoulis/kidney-exchange) | Modelo de grafo aleatorio y mecanismo | **NINGUNA en la raíz** | — | — | — |
| [jackferreir/witness-kidney-exchange](https://github.com/jackferreir/witness-kidney-exchange) | Búsqueda de incentivos de ocultación hospitalaria | **NINGUNA en la raíz** | — | — | — |

**El descargo más honesto del plano, y conviene citarlo en propuesta:** el README de
`JohnDickerson/KidneyExchange` dice que **NO es el código usado en el UNOS Kidney Paired Donation
Pilot Program**. El mejor solver académico de EE. UU. declara por escrito que no es el de producción.

### ★★★ Tier 3 — El simulador de asignación: el artefacto que SÍ se abre, en tres regiones a la vez, con TRES licencias distintas
No se puede abrir el registro nacional (es custodia legal monopolista). **Sí se abre el
contrafactual**: el simulador que responde «¿y si cambiáramos la regla?».

| Repo | Jurisdicción | Licencia (MEDIDA) | ★ | Push |
|---|---|---|---|---|
| [jojal5/KidneyAllocation.jl](https://github.com/jojal5/KidneyAllocation.jl) | **Transplant Québec** (score combinado real) | **MIT** 1.133 B `fac42fd27809` | 0★ | 2026-11-18 |
| [hansdeferrante/Eurotransplant_ETKidney_simulator](https://github.com/hansdeferrante/Eurotransplant_ETKidney_simulator) | **Eurotransplant** (ETKAS **y** ESP, reglas desde 2021), Python 3.12, **validado contra resultados reales 2021-2024**, publicado en *Health Care Management Science* (`s10729-026-09799-x`) | **★ NINGUNA ★** (ni fichero ni campo) | 0★ | **2026-08-05** |
| [hansdeferrante/Eurotransplant_ELAS_simulator](https://github.com/hansdeferrante/Eurotransplant_ELAS_simulator) | Eurotransplant, hígado (ELAS) | **GPL-3.0** 35.149 B `3972dc9744f6` | 0★ | 2025-04-08 |
| [Swisstransplant/EXAM](https://github.com/Swisstransplant/EXAM) | **Swisstransplant** — monitorización ex-vivo de injerto (perfusión hipotérmica), Quarto+Shiny, publicado en *PLOS Digital Health* | **AGPL-3.0** 34.523 B `8486a10c4393` | 2★ | 2026-11-16 |
| [Swisstransplant/swt](https://github.com/Swisstransplant/swt) | Paquete R de Swisstransplant (lee datos crudos de máquinas LifePort) | **GPL-3.0** 35.149 B `3972dc9744f6` | 1★ | 2026-11-04 |

**EL HALLAZGO QUE DECIDE UNA ARQUITECTURA: el mismo autor licenció el simulador de hígado y NO
licenció el de riñón.** `ELAS` (2025) es GPL-3.0; `ETKidney` (2026-08) **no tiene licencia ninguna**
— confirmado por bytes (escalera agotada en la raíz) **y** por el campo de la API (`NO-FIELD`). Y el
no licenciado es **el más nuevo, el publicado en revista y el validado contra cuatro años de
resultados reales de 8 países**. ⇒ **El mejor simulador de asignación de EMEA no se puede usar.**
No es un hueco de oferta: es un hueco de **gobernanza sobre oferta que ya existe**, y se arregla con
un correo al autor. Es la acción de menor coste y mayor retorno de todo este plano.

### Tier 3b — Índices de riesgo y estadística (donde está el dato normalizado)
| Repo | Qué es | Licencia (MEDIDA) | ★ | Push |
|---|---|---|---|---|
| [cran/kidney.epi](https://github.com/cran/kidney.epi) | `ktx.kdpi.optn()`: KDRI/KDPI **según el algoritmo OPTN**, tablas 2014-2024 | **LGPL (>= 2) — declarada SÓLO en `DESCRIPTION`, sin fichero de licencia** | 0★ | 2025-05-31 |
| [johnasher/transplantr](https://github.com/johnasher/transplantr) | US-KDRI, UK-KDRI 2012/2019, UK-KRRI, `kdpi_lookup()` | **GPL-3.0** 35.149 B `3972dc9744f6` | 4★/3f | **2022-06-01 ⟵ ABANDONADO (4,5 años)** |
| [enriqew/transplant-atlas](https://github.com/enriqew/transplant-atlas) | Tasas mundiales (CENATRA, Eurotransplant, PDFs de registro) a un modelo DuckDB | **MIT + reserva de datos**, 1.214 B `b325763ef50d` ⟵ **la API dice `NOASSERTION`** | 0★ | 2026-10-05 |
| [bochen2029-pixel/REGISTRAR](https://github.com/bochen2029-pixel/REGISTRAR) | Registro electrónico de donante para OPO, local, zero-egress | **MIT 1.064 B** `75dff1b18b3e` | 0★ | 2026-08-30 (creado 2026-08-26) |

**⚠️ `REGISTRAR` se anota por licencia y por encaje normativo, NO por adopción.** Su propio README
dice que **nada de esto ha corrido dentro de una OPO**. Se cita como candidato, no como hallazgo de
despliegue.

### ★★★ LA REGLA DE LICENCIA QUE ESTE PLANO CORRIGE EN LOS DOS SENTIDOS A LA VEZ
Este plano produce **las dos contradicciones opuestas entre el campo de la API y los bytes**, y por
eso ninguna de las dos fuentes sirve sola:

1. **El campo dice MENOS que los bytes.** `transplant-atlas` **tiene MIT verbatim** y la API dice
   **`NOASSERTION`**. Causa medida: tras el texto MIT hay un `---` y dos frases —*«This license
   covers the source code only. The upstream data sources retain their own licenses»*. El
   mantenedor hizo **exactamente lo correcto** (separar licencia de código de licencia de datos, que
   es LA distinción crítica en un repo de atlas) y **el detector automático lo castiga informando de
   que no hay licencia**.
2. **El campo dice MÁS que los bytes.** Los cuatro agentes con insignia MIT del `agents/top.md` de
   este pase no tienen fichero: ahí la *imagen* dice MIT y no hay grant.

⇒ **Consecuencia operativa para la puerta de CI de Globant (P8/P57): un gate que lea el campo
`license` de la API suspende a quien hizo bien las cosas y aprueba a quien no hizo nada.** Hay que
leer bytes, y ante `NOASSERTION` **leer el fichero antes de descartar el repo**.

### LA REGLA «(etiqueta, tamaño) NO IDENTIFICA UN FICHERO» — CUARTA CAUSA, Y ES LA MÁS LIMPIA QUE HA DADO LA FLOTA
Dos MIT de **exactamente 1.077 bytes** y **sha distinto**:

```
sukolsak/kpd_opt                 1.077 B  e7bb9ebb6ac0   "Copyright (c) 2021 kpd_opt contributors"
armandocantovar-a11y/kpd-...     1.077 B  ec02bacec9bc   "Copyright (c) 2026 armandocantovar-a11y"
```

Las dos líneas de copyright **miden lo mismo** (39 caracteres cada una), así que el fichero entero
coincide en tamaño y difiere en contenido. Causas ya registradas por la flota: línea en blanco
inicial, salto de línea movido, cuerpo duplicado. **Nueva: dos titulares cuyos nombres miden igual.**
⇒ **Hash o nada.** Y en este plano hay **cinco tamaños MIT distintos** (1.064 / 1.077×2 shas /
1.083 / 1.133 / 1.214), que es la mejor ilustración posible de por qué el tamaño no basta.

### ★ AUTOCALIBRACIÓN POR BYTES, 3 VÍAS Y CRUZANDO TRES PAÍSES
El GPL-3 **35.149 B `3972dc9744f6`** aparece **idéntico** en tres repos sin relación alguna:
`johnasher/transplantr` (RU), `Swisstransplant/swt` (Suiza) y
`hansdeferrante/Eurotransplant_ELAS_simulator` (Países Bajos). Tres mantenedores, tres países, tres
años distintos, **mismos bytes**. Y el GPL-2 **18.376 B `07cb855f792a`** es idéntico en
`KidneyExchange` y `OpenKPD` — **lo que PRUEBA por bytes la relación de fork** que el README declara.
⇒ El método de bytes vuelve a ser estable, y además **detecta linaje**, no sólo identidad.

## Pase 2026-12-04 (c20) — el substrato del plano de la sangre, y el defecto de licencia Nº 17 está en el EMR abierto más implantado del mundo

Ningún repo fundacional del sector trae banco de sangre. **Medido, no supuesto:
`openmrs/openmrs-module-bloodbank` NO EXISTE** (404) — la organización OpenMRS **no tiene módulo de
banco de sangre**, y el único que existe para OpenMRS es el de HISP India, de 2014 y GPL-3.0. Esto
coloca al plano: el substrato es sólido y la capa vertical está vacía, por quinta vez en esta KB.

### Substrato utilizable, con licencia medida por BYTES

| Repo | Licencia (bytes, sha) | Para qué sirve en ESTE plano | Último commit |
|---|---|---|---|
| [hapifhir/hapi-fhir](https://github.com/hapifhir/hapi-fhir) | Apache-2.0, 11.357 B, `c71d239df917` + NOTICE 563 B | La capa clínica del lado del paciente (petición, administración, reacción). **15ª aparición del Apache-2.0 canónico en esta estirpe**; NOTICE sin cláusula añadida | 2026-12-03 |
| [dhis2/dhis2-core](https://github.com/dhis2/dhis2-core) | BSD-3-Clause, 1.517 B, `4fc00af93f1b` | Agregación y notificación nacional/subnacional: la capa donde vive la hemovigilancia de ministerio. **La licencia más permisiva del substrato sanitario** | 2026-12-03 |
| [openmrs/openmrs-core](https://github.com/openmrs/openmrs-core) | **MPL-2.0 CON cláusula añadida**, 18.199 B, `cdac49b80fab` + `NOTICE.md` 5.958 B | El EMR en que se apoya la petición transfusional. **Ver el defecto Nº 17 abajo antes de citar su licencia** | 2026-12-02 |
| [senaite/senaite.core](https://github.com/senaite/senaite.core) | **GPL-2.0**, 18.092 B, `8177f9751321` | LIMS para el cribado serológico (TTI). Copyleft ⇒ **fuera de un entregable propietario** | 2026-12-03 |
| [openelisglobal/openelisglobal-core](https://github.com/openelisglobal/openelisglobal-core) | MPL-2.0, 15.977 B, `bef1747eda88` | LIMS de laboratorio de referencia en implantaciones de país. **AVISO: este espejo lleva desde 2021-03-15 sin commit (5,7 años); el desarrollo vivo NO está aquí** | 2021-03-15 |
| [hispindia/his-bloodbank](https://github.com/hispindia/his-bloodbank) | GPL-3.0, 35.147 B, `8ceb4b9ee5ad` | **El único módulo de banco de sangre para OpenMRS que existe**, y es de OpenMRS 1.6. Valor arqueológico: su modelo de datos, no su código | 2014-01-20 |

### ★★ DEFECTO DE METADATOS DE LICENCIA Nº 17: LA VARIANTE QUE *AÑADE* ÁMBITO EN EL EMR MÁS IMPLANTADO

`openmrs/openmrs-core` se etiqueta **`MPL-2.0` a secas** y su licencia **no es la MPL-2.0 a secas**. En
la **línea 368** del fichero empieza una sección titulada **`Healthcare Disclaimer`** cuyo texto dice
que «*In the United States, or any other jurisdictions where they may apply, the following additional
disclaimer of warranty and limitation of liability are **hereby incorporated into the terms and
conditions of MPL 2.0***». No es un aviso de cortesía: **se incorpora a las condiciones**. La prueba
por bytes está en este mismo barrido: la otra MPL-2.0 medida hoy (`openelisglobal`) ocupa 15.977 B y
la de OpenMRS **18.199 B, +2.222 B**, y su propio `NOTICE.md` lo confirma en una línea —
«*licensed under the Mozilla Public License 2.0 **with Healthcare Disclaimer***».

⇒ **Operativo:** se reutiliza con normalidad, **y el descargo viaja con el código**: en un entregable
sanitario hay que propagarlo, no absorberlo en un «MPL-2.0» genérico del inventario de licencias.
Es el **inverso del Nº 13** (el `NOTICE` de enterprise 36 que *restaba* ámbito) y la tercera
confirmación de la regla de retail: **`NOTICE` Y EL CUERPO DE LA LICENCIA ENTRAN EN TODO BARRIDO,
PORQUE LA ETIQUETA SPDX NO REPRESENTA UNA VARIANTE CON CLÁUSULA.**

### ★ CORRECCIÓN AL MATCHER DE LICENCIAS DE LA FLOTA (tercera iteración, y esta vez falló el mío)

retail 23 → financial 20 dejó el matcher en `^(licen[cs]e|copying|unlicense|notice)[^/]*$`.
**`hispindia/his-bloodbank` lo derrota**: su licencia está en la raíz y se llama **`gpl-3.0.txt`**, es
decir **lleva el nombre DE LA LICENCIA, no la palabra «license»**. Mi primer barrido lo declaró
«**NONE IN ROOT**» y era **falso**. Matcher corregido, y hay que heredarlo:

```
^((licen[cs]e|copying|unlicense|notice)[^/]*|(a?gpl|lgpl|apache|mit|bsd|mpl|epl|cc0|cc-by|isc)[-_.0-9]*(\.(txt|md|rst))?)$
```

Aplicado a los 18 repos de este pase dio **exactamente 1 divergencia**, la de HISP India: la corrección
es barata y de rendimiento bajo pero **no nulo**, y el fallo que evita es el peor de los dos signos
—declarar «sin licencia» un repo **que sí la tiene**, que es como se pierde un activo utilizable.

## Pase 2026-12-04 (c21) — el substrato del cribado neonatal: DOS LIS se pushearon HOY, y son el MISMO código con licencias incompatibles

Este plano no se construye de cero: el cribado neonatal **vive dentro de un LIS de laboratorio**.
Las 8 filas siguientes son el substrato real, con licencia medida por bytes vía
`raw.githubusercontent.com` y existencia re-resuelta con `git ls-remote` al publicar (8/8 vivas).

| Repo | Licencia | Descripción | Stars | Último push | Región |
|---|---|---|---|---|---|
| [DIGI-UW/OpenELIS-Global-2](https://github.com/DIGI-UW/OpenELIS-Global-2) | **MPL-2.0 verificada por bytes** (16.727 B) | LIS/LIMS de laboratorio clínico pensado para laboratorios de referencia con recursos limitados; base de despliegues nacionales. **Copyleft POR FICHERO: se puede empotrar junto a código propietario.** El activo de substrato más importante del plano | 302 | 2026-12-04 | Global |
| [senaite/senaite.core](https://github.com/senaite/senaite.core) | GPL-2.0 (18.092 B, md5 canónico `b234ee4d69f5`) | LIMS empresarial open source sobre Plone. Más estrellas que OpenELIS, **pero GPL-2.0: no empotrable en entregable propietario** | 415 | 2026-12-04 | Global |
| [crs4/hl7apy](https://github.com/crs4/hl7apy) | **MIT** (1.054 B, © 2012-2018 CRS4) | Librería Python para parsear, crear y manejar **mensajes HL7 v2** — el formato en que viaja el resultado de cribado. **La pieza permisiva clave del plano** | 284 | 2026-11-16 | EMEA |
| [Bahmni/OpenElis](https://github.com/Bahmni/OpenElis) | **AGPL-3.0** (853 B, forma de cabecera) + **NOTICE de 418 B** | Fork de OpenELIS para flujos de laboratorio dentro de Bahmni. **MISMO ORIGEN que la fila 1 y licencia INCOMPATIBLE con entregable cerrado.** Su LICENSE añade un segundo titular: *«The Original Code is OpenELIS Global code. Copyright (C) The Minnesota Department of Health»* | 33 | 2026-10-07 | Global |
| [openelisglobal/openelisglobal-core](https://github.com/openelisglobal/openelisglobal-core) | MPL-2.0 | El núcleo histórico de OpenELIS Global. **Parado desde 2021-03-15**: el desarrollo vivo está en `DIGI-UW/OpenELIS-Global-2`, no aquí. Fila incluida para que nadie parta del repo equivocado | 50 | 2021-03-15 | Global |
| [bikalims/bika.lims](https://github.com/bikalims/bika.lims) | GPL-2.0 | LIMS web del que SENAITE es descendiente; suite Docker viva | 21 | 2026-11-23 | Global |
| [OpenLMIS/openlmis-ref-distro](https://github.com/OpenLMIS/openlmis-ref-distro) | AGPL-3.0 | Distribución de referencia de OpenLMIS: logística de insumos de última milla — **los kits y tarjetas de cribado son un insumo con cadena de frío y caducidad** | 74 | 2026-11-30 | Global |
| [LabKey/platform](https://github.com/LabKey/platform) | **Apache-2.0** | Módulos núcleo de LabKey Server: gestión de datos de laboratorio y cohortes de investigación. Permisivo y pusheado hoy | 13 | 2026-12-04 | Global |

### ★★★ El hallazgo del substrato: el MISMO LIS, dos forks, dos posturas de licencia opuestas

`DIGI-UW/OpenELIS-Global-2` (**MPL-2.0**, 302★) y `Bahmni/OpenElis` (**AGPL-3.0**, 33★) son
**el mismo linaje de código** — el `NOTICE` de Bahmni lo dice literalmente: *«This software contains
code derived from the OpenELIS Global»*, apuntando al archivo de Google Code. Y la cadena de título
pasa por **un departamento de salud de un estado de EE.UU.** (Minnesota).

⇒ **OPERATIVO, Y ES LA DECISIÓN MÁS CARA DE EQUIVOCAR DEL PLANO: para una capa de cribado neonatal
entregable a cliente, el LIS es `DIGI-UW/OpenELIS-Global-2` (MPL-2.0, copyleft por fichero), NUNCA el
fork de Bahmni (AGPL-3.0, copyleft de red).** Los dos resuelven el mismo problema funcional y la
diferencia no se ve en el README: **está en 853 bytes.** Y confirma por enésima vez la regla de
retail: **`NOTICE` ENTRA EN TODO BARRIDO DE LICENCIAS** — aquí es lo único que revela la derivación.

### ⚠️ Nota de instrumento — `raw.githubusercontent.com` SÍ FUNCIONA, y es mejor que clonar

c20 midió las licencias «por bytes en clones locales». **Medido en este pase:
`raw.githubusercontent.com/<slug>/HEAD/<fichero>` responde 200 y sirve el fichero.** Es el mismo rigor
(bytes reales, md5, no etiqueta) a **una fracción del coste**: sin pack, sin `index-pack`, sin disco.
**RECOMENDACIÓN PARA LA FLOTA: barrer licencias con `raw` + `curl -s -w '%{http_code}'` sobre
`LICENSE LICENSE.md LICENSE.txt COPYING NOTICE`, y clonar sólo cuando haya que leer el árbol.**

## Pase 2026-12-05 (c22) — el substrato del final de la vida: el grupo de normalización licencia su HERRAMIENTA en Apache y su NORMA sin licencia, dentro del MISMO programa

**El hallazgo de substrato de este pase es una frontera de licencia que no sigue al programa ni al
regulador: sigue a la ORGANIZACIÓN DE GITHUB.** El programa **PACIO** (Post-Acute Care
Interoperability, el esfuerzo de interoperabilidad del cuidado post-agudo en EEUU, que es donde viven
hospice, residencia y home health) publica en dos sitios:

- en la organización **`paciowg`**, su **utillaje**: y es **Apache-2.0 en 6 de 6 repos medidos, los
  seis a 11.357 B exactos** — el mismo constante canónico que financial 22 midió en otra industria,
  replicado aquí;
- en la organización **`HL7`**, sus **guías de implementación**: y es **SIN LICENCIA en 3 de 3**,
  incluida la de Directivas Anticipadas, **pusheada el 2026-12-04, el día antes de este pase**.

**Mismo programa, mismas personas, mismo acto regulatorio, y el derecho de redistribución depende de
en qué organización cayó el repo.** Es el defecto de licencia Nº 18 de esta KB y la primera vez que
la frontera es *organizativa* en vez de jurisdiccional (c17), de tier (c19) o de fichero (c20).

| Repo | Licencia | Descripción | Stars | Último push | Región |
|---|---|---|---|---|---|
| [paciowg/pseudo-ehr](https://github.com/paciowg/pseudo-ehr) | **Apache-2.0 verificada por bytes** (11.357 B canónicos) | Simulador de EHR de centro asistencial sobre FHIR. **Clonado y medido: 380 ficheros, 163 de código.** Es el banco de pruebas del plano: permite desarrollar contra las IG de PACIO sin tocar un EHR real ni PHI | 6 | 2026-08-25 | North America |
| [paciowg/pacio-test-kit](https://github.com/paciowg/pacio-test-kit) | **Apache-2.0 verificada por bytes** (11.357 B) | **Test kit de Inferno** para evaluar conformidad de una API con las IG de PACIO. **169 ficheros, 133 de código.** El activo más vendible del plano: es la pieza que convierte «cumplimos» en evidencia ejecutable | 1 | 2026-01-05 | North America |
| [paciowg/del](https://github.com/paciowg/del) | **Apache-2.0 verificada por bytes** (11.357 B) | IG FHIR de la **Data Element Library de CMS** — el diccionario de los elementos de las valoraciones obligatorias post-agudas. Parado desde 2022, pero es el puente entre el ítem de la valoración y FHIR | 4 | 2022-12-09 | North America |
| [paciowg/PACIO-Project](https://github.com/paciowg/PACIO-Project) | **Apache-2.0 verificada por bytes** (11.357 B) | Documentos administrativos del grupo: carta, agendas, actas y grabaciones. **Donde se lee qué va a ser obligatorio antes de que lo sea** | 7 | 2026-11-24 | North America |
| [HL7/fhir-pacio-adi](https://github.com/HL7/fhir-pacio-adi) | **SIN LICENCIA** (LICENSE/.md/.txt/COPYING los cuatro 404, rama `master`) | **IG FHIR de Interoperabilidad de Directivas Anticipadas** (Advance Directive Interoperability). Es **la norma central del final de la vida en EEUU** y el repo más activo de los tres de HL7 en este plano. **Pusheado el 2026-12-04 y sin derecho de redistribución** | 7 | 2026-12-04 | North America |
| [Bedrock-Billing/Myelin](https://github.com/Bedrock-Billing/Myelin) | **MIT verificada por bytes** (1.065 B, copyright «LibrePPS») | Toolkit Python con acceso unificado a los **groupers y pricers de CMS** — incluido el de hospice. **La capa de PAGO del plano SÍ tiene oferta permisiva y mantenida, al contrario que la de presentación: la diferencia es que CMS publica la lógica del pricer** | 9 | 2026-11-20 | North America |
| [russjohnson09/iqies-vut-examples](https://github.com/russjohnson09/iqies-vut-examples) | **CC0-1.0 verificada por bytes** (6.555 B) | **El ÚNICO artefacto del mundo que toca el Validation Utility Tool de iQIES.** 24 ficheros, 18 de código: `vut.js`, `processor.js` y XML de prueba `VUT-TEST-OASIS-{GOOD,BAD}*.xml`. ⚠️ **Es de OASIS (home health), NO de HOPE (hospice)** — ver el Trend 42. Personal, 0★, abandonado en 2020, dominio público | 0 | 2020-02-24 | North America |
| [BioDream-LLC/perfuse](https://github.com/BioDream-LLC/perfuse) | **Apache-2.0 verificada por bytes** (11.358 B) | Motor de integración sanitaria con **HL7 v2, FHIR, DICOM, X12 y CDA en un solo binario estático**. X12 es lo que importa aquí: es el formato de la facturación de hospice. Pusheado el 2026-12-04 | 3 | 2026-12-04 | Global |
| [Coronasafe/arike](https://github.com/Coronasafe/arike) | **MIT verificada por bytes** (1.075 B) | **El único sistema de PROGRAMA de cuidados paliativos del mundo con licencia permisiva.** Gestión de visitas domiciliarias, equipos y seguimiento, construido para el programa de paliativos de Kerala (India). **456 ficheros, 218 de código** — substancia real. ⚠️ **Parado desde 2023-01-07** | 12 | 2023-01-07 | APAC |
| [kmcconeghy/mdsR](https://github.com/kmcconeghy/mdsR) | **GPL-3.0 verificada por bytes** (34.904 B, variante markdown) | Paquete R para trabajar con las valoraciones **MDS** de residencias. **Copyleft fuerte: sirve para analizar, no para empotrar.** Es el único paquete nombrado del dato de valoración de larga duración | 1 | 2019-03-17 | North America |
| [sdhealthconnect/leap-consent-ui](https://github.com/sdhealthconnect/leap-consent-ui) | **GPL-3.0 verificada por bytes** (35.149 B, texto plano) | Interfaz de gestión de **consentimiento** del proyecto LEAP, que cubre directivas anticipadas. GPL-3.0: despliegue sí, empotrado no | 9 | 2022-11-08 | North America |
| [thoughtworks/lcm-sayu](https://github.com/thoughtworks/lcm-sayu) | **Apache-2.0 verificada por bytes** (10.759 B — **APÉNDICE ELIMINADO**, 598 B menos que el canónico) | Herramienta de cuidados paliativos publicada por **Thoughtworks**. **El único activo de este plano publicado por una consultora global, y el único de origen hispanohablante con licencia permisiva.** Parado desde 2021-01-08 | 1 | 2021-01-08 | LATAM |
| [COVID19Tracking/ltc-data-processing](https://github.com/COVID19Tracking/ltc-data-processing) | **Apache-2.0 verificada por bytes** (11.357 B canónicos) | API de procesamiento de los datos de **centros de larga duración** del COVID Tracking Project. Archivado de hecho (2022), pero es el mejor ejemplo medido de tubería permisiva sobre dato público de residencias | 4 | 2022-03-14 | North America |
| [claudiumio/geronticare](https://github.com/claudiumio/geronticare) | **MIT verificada por bytes** (1.070 B) | EHR especializado en **cuidado geriátrico**. Joven y vivo (2026-11-19). Es el candidato más limpio a base empotrable del plano residencial | 4 | 2026-11-19 | Global |
| [RegioneUmbria-RCB/SISO](https://github.com/RegioneUmbria-RCB/SISO) | **EUPL-1.2 verificada por bytes** (13.865 B, en `LICENSE.md`) | *Sistema Informativo Servizi Sociali* de la **Regione Umbria** (Italia). **Un gobierno regional europeo publicando el sistema de servicios sociales — el acto de licenciamiento más limpio de EMEA en este plano**, aunque el repo esté a 0★ | 0 | 2026-06-17 | EMEA |

**Quince repos de substrato, y la cuenta de licencias es el dato:** 6 Apache-2.0 (todos del mismo
grupo de trabajo), 4 MIT, 2 GPL-3.0, 1 EUPL-1.2, 1 CC0-1.0 y **1 sin licencia que es justamente la
norma central del plano**.

### Substrato EMEA y APAC: existe, y está peor licenciado que el de NA

Tabulado aparte porque **ninguno de los cuatro es adoptable y los cuatro son el mejor activo de su
país** — es el patrón que c19 vio en el simulador de Eurotransplant, repetido en cuatro países:

| Repo | Licencia (medida) | Qué es | ★ | Push | Región |
|---|---|---|---|---|---|
| [IKNL/PZP-FHIR-R4](https://github.com/IKNL/PZP-FHIR-R4) | **SIN LICENCIA** | IG FHIR R4 de **Proactieve Zorgplanning** (planificación anticipada de cuidados) del IKNL, el instituto del cáncer de Países Bajos. **Es la IG nacional de ACP de un país entero** | 3 | 2026-08-18 | EMEA |
| [jokkehasathl/icare4old_crosswalks](https://github.com/jokkehasathl/icare4old_crosswalks) | **SIN LICENCIA** | **Crosswalk MDS ↔ interRAI** desarrollado en el proyecto **I-CARE4OLD** (Horizonte Europa). La pieza que permitiría comparar valoraciones entre EEUU y Europa, y no se puede redistribuir | 1 | 2023-08-10 | EMEA |
| [connexiadev/Vodamep](https://github.com/connexiadev/Vodamep) | **SIN LICENCIA** (NOASSERTION en el escáner) | *Vorarlberger Datenmeldung Pflege*: el **reporte obligatorio de datos de cuidados del Land de Vorarlberg** (Austria). **El ÚNICO repo del mundo que implementa una presentación regulatoria real de este plano** — y no tiene licencia. Vivo (2026-02-11) | 1 | 2026-02-11 | EMEA |
| [YuriCrystal/caretaiwan](https://github.com/YuriCrystal/caretaiwan) | **MIT verificada por bytes** (1.080 B) | PWA de larga duración + bot de LINE del lado familiar **para cuidadoras migrantes en Taiwán**. Permisivo, vivo y resuelve una barrera real de APAC | 10 | 2026-07-18 | APAC |

⇒ **`connexiadev/Vodamep` merece un correo.** Es, literalmente, el único precedente abierto de la
cosa que todo el plano necesita (presentar la valoración obligatoria al ingestor del regulador), y el
bloqueo es administrativo, no técnico. **Acción de mayor valor que deja este pase.**

### Nota de instrumento — dos constantes confirmadas y una trampa NUEVA de signo contrario

1. **Apache-2.0 canónico a 11.357 B se replica a través de industrias: 9 de 9 medidos en este pase**
   (6 de `paciowg`, `OpenHCOS/corpus-ltc`, `COVID19Tracking/ltc-data-processing`,
   `Mareep-YANG/ws63-elderly-care-system`), más `BioDream-LLC/perfuse` a 11.358 B. **Es el mismo par
   11.357/11.358 que financial 22 midió.** La constante del BYTE sirve; el hash de 12 hex no.
2. **Segunda instancia medida de Apache con el APÉNDICE eliminado, y NO converge con la primera.**
   `thoughtworks/lcm-sayu` da 10.759 B: `grep -c APPENDIX` = 0 y el fichero termina en
   *«limitations under the License.»*, exactamente 598 B por debajo del canónico. financial 22 midió
   el mismo defecto en `iuriikogan/Audit-Agent` a **10.173 B**. ⇒ **Las variantes truncadas NO tienen
   constante propia: el punto de corte cambia. Sólo el canónico es constante.**
3. **★ TRAMPA NUEVA, y es la primera que INFLA el contador en vez de encogerlo.**
   `samrickman/evaluate-llm-gender-bias-ltc` sirve un `LICENSE` de **47.701 B** — **46 veces** la
   constante MIT — que **empieza con el grant MIT canónico íntegro** y después dice *«This project
   also makes use of the following libraries, which are licensed as follows»* seguido de **85
   encabezados de licencia** de sus dependencias. **El proyecto ES MIT y el efecto legal está
   intacto.** GitHub lo reporta **NOASSERTION**: una mentira de escáner por un fichero *demasiado
   completo*. ⇒ **Quinta causa medida de un MIT no canónico, tras cosecha (gaming 37), replegado
   (legal 25), truncamiento (financial 22) y BOM (este pase, `dungnotnull/elderly-tech-...`, 1.120 B).
   CUATRO de las cinco son benignas y UNA cambia el efecto legal. El recuento de bytes acota el
   conjunto de candidatos; NUNCA identifica la licencia. Leed la primera línea y buscad el verbo de
   concesión.**
4. **`gh api repos/{owner}/{repo}` sigue BLOQUEADO para repos fuera del alcance de la sesión**
   («GitHub access to this repository is not enabled»), tal como avisó financial 22 — y lo volví a
   pagar con una llamada perdida de 40 repos. **El sustituto que SÍ funciona y que esta KB debe usar
   siempre: `search/repositories` con `repo:owner/name` concatenado, hasta ~20 por consulta**, que
   devuelve `stargazers_count` y `pushed_at` en una sola llamada.
5. **Rama por `git ls-remote --symref`, otra vez imprescindible: 9 de los 19 repos verificados por
   bytes están en `master`** (los 4 de `HL7`, `paciowg/del`, `paciowg/PACIO-Project`,
   `paciowg/CSV-to-FSH-app`, `paciowg/sample-data`, `thoughtworks/lcm-sayu`, `kmcconeghy/mdsR`,
   `sdhealthconnect/leap-consent-ui`, `OpenHCOS/corpus-ltc`, `connexiadev/Vodamep`,
   `RegioneUmbria-RCB/SISO`, `caxambas/multiprog`, `kmacman/Palliative-Consult-NLP`,
   `Tang1705/Intelligent-Elderly-Care`). **Usar `HEAD` en la URL de `raw` evita el problema de raíz y
   es lo que hace esta KB desde c21: no fijéis `main`.**

## Pase 2026-12-05 (c23) — el substrato de la sepsis: la capa de dato ya estaba resuelta por utillaje GENÉRICO, y por eso el plano abre arriba

**Lo primero que midió este pase no fue oferta, fue OCUPACIÓN.** El censo de términos dio `sepsis` 0
reales, pero `MIMIC` **6** y `eICU` **2**, y **atribuí todos**: son `sunlabuiuc/PyHealth`,
`OHDSI/MIMIC`, `MIT-LCP/mimic-code` y `MIT-LCP/wfdb-python`, **ya en esta KB desde los pases
fundacionales**. ⇒ **La capa de dato de UCI está ocupada, pero por herramienta GENÉRICA sin nada de
sepsis dentro.** Es la misma estructura que financial 23 midió en XBRL (*«un formato prescrito que
instancia un estándar de propósito general no recluta código específico, porque la cadena genérica ya
lo cubre»*) **y aquí se replica en una industria distinta y sobre un dato distinto: el substrato
genérico cubre la lectura, así que el trabajo específico del plano tiene que estar por ENCIMA.**

### Cimientos verificados de este plano

Licencia **por bytes**; existencia por `git ls-remote`; `default_branch` leído del *payload* antes de
sondear. **Filtro MIT corregido** (ver `agents/top.md`): descarta también `The MIT License (MIT)`.

| Repo | Qué resuelve | Licencia (por bytes) | ★ | Push | Región |
|---|---|---|---|---|---|
| [`CU-DBMI-Peds/phoenix`](https://github.com/CU-DBMI-Peds/phoenix) | ★ **El mejor activo del plano.** Criterios **Phoenix y Phoenix-8** (consenso internacional de sepsis pediátrica, JAMA 2024) en **R, Python y SQL**. En CRAN, con `R-CMD-check` y `codecov`, v1.1.3.9000 | **MIT** — y hay que saber dónde mirar: `DESCRIPTION` dice `License: MIT + file LICENSE`; el `LICENSE` son **121 B / 6bfb6eefd752** con sólo año y titular (convención CRAN). **La API dice `NOASSERTION` y se equivoca** | 6 | **2026-11-20** | North America |
| [`alistairewj/sepsis3-mimic`](https://github.com/alistairewj/sepsis3-mimic) | Evaluación de las guías **Sepsis-3** sobre MIMIC-III: la referencia de cómo se operacionaliza el criterio adulto | **MIT** (1.083 B → 1.042 B con el filtro viejo, **+22 B por el título `The MIT License (MIT)`**; **1.020 B / fe2a9817987f con el filtro corregido**) | **203** | ⚠️ 2022-06-21 **parado** | North America |
| [`microsoft/mimic_sepsis`](https://github.com/microsoft/mimic_sepsis) | Cohorte de sepsis extraída de MIMIC: el paso que todo el mundo reimplementa | **MIT** (1.141 B → **1.019 B, −1 B: le falta el punto final de `SOFTWARE.`**; *diff* palabra por palabra = MIT canónico) | **131** | ⚠️ 2023-07-06 **parado** | North America |
| [`aniruddhraghu/sepsisrl`](https://github.com/aniruddhraghu/sepsisrl) | Aprendizaje por refuerzo para políticas óptimas de tratamiento de sepsis | ⛔ **SIN LICENCIA** (12 variantes en `master`) | **107** | ⚠️ 2017-12-18 **parado** | North America |
| [`BorgwardtLab/mgp-tcn`](https://github.com/BorgwardtLab/mgp-tcn) | Predicción de sepsis con procesos gaussianos multitarea + TCN: el modelo académico de referencia | **BSD-3-Clause** (1.471 B; abre en `Copyright 2019 Michael Moor` + «Redistribution and use in source and binary forms» = plantilla BSD genuina) | 71 | ⚠️ 2021-11-10 **parado** | EMEA |
| [`nerajbobra/sepsis-prediction`](https://github.com/nerajbobra/sepsis-prediction) | Predicción sobre el **PhysioNet Computing in Cardiology Challenge**: la vía de entrada al plano | **MIT** (1.068 B → **1.020 B / fe2a9817987f**) | 32 | 2021-06-12 | Global |
| [`cbmi-uthsc/sepsisPrediction`](https://github.com/cbmi-uthsc/sepsisPrediction) | Predicción desde datos de alta frecuencia (grupo de informática biomédica de UTHSC) | ⚠️ **GPL-3.0** (35.149 B) — **copyleft, no adoptable para producto cerrado** | 33 | 2022-01-13 | North America |
| [`mmr12/MGP-AttTCN`](https://github.com/mmr12/MGP-AttTCN) | Modelo **interpretable** de predicción de sepsis (atención sobre MGP-TCN) | **MIT** (1.067 B → **1.020 B / fe2a9817987f**) | 25 | 2023-03-25 | EMEA |
| [`wzwxh2023/SaAki_Sofa_benchmark`](https://github.com/wzwxh2023/SaAki_Sofa_benchmark) | **SOFA-2 frente a SOFA-1**: banco de mortalidad en sepsis de UCI sobre MIMIC-IV. El único que compara las dos versiones del score | **MIT** (1.088 B → **1.020 B / fe2a9817987f**) | 16 | **2026-07-02** | APAC |
| [`suradet-ps/med-recon`](https://github.com/suradet-ps/med-recon) | Aplicación de escritorio de **sólo lectura** para consultas inter-hospitalarias sobre medicación de un paciente (ecosistema HOSxP) | **MIT canónica** (`LICENSE-MIT`, 1.067 B → **1.020 B / fe2a9817987f**) — **la API dice `NOASSERTION` por el nombre del fichero** | 2 | **2026-11-28** | APAC |
| [`nopneo/er-dashboard-wnk`](https://github.com/nopneo/er-dashboard-wnk) | Cuadro de mando de urgencias sobre HOSxP (el repo más estrellado del ecosistema HOSxP) | **MIT** (1.100 B → **1.020 B / fe2a9817987f**) | 13 | **2026-11-25** | APAC |
| [`ratchanonnoknoy/hosxp-schema-explorer`](https://github.com/ratchanonnoknoy/hosxp-schema-explorer) | CLI Python para **ingeniería inversa del esquema de HOSxP** — la pieza que hace integrable un EMR sin documentación pública | ⛔ **SIN LICENCIA** (12 variantes en `main`) | 2 | **2026-12-04** | APAC |

**Son 12 filas reales.** Nueve permisivas (ocho MIT verificadas contra la constante, una BSD-3), dos
sin licencia y una GPL-3.0 marcada.

### ⚠️ Lo que estas cifras NO dicen, y hay que decirlo antes de que alguien construya sobre ellas

**Los tres repos más estrellados del plano están PARADOS** (2022-06, 2023-07, 2017-12) y el tercero no
tiene licencia. **La tracción de este plano es histórica, no actual.** Lo vivo es pequeño: los repos
empujados en las últimas semanas tienen **1, 2, 6, 13 y 16 estrellas**. ⇒ **Para un encargo, el
substrato reutilizable real de este plano son `CU-DBMI-Peds/phoenix` (pediátrico, vivo, MIT, en CRAN) y
el utillaje genérico de UCI que ya estaba en esta KB (`PyHealth`, `mimic-code`). El resto son papers
con código: se leen, no se despliegan.**

## Pase 2026-12-06 (c24) — el substrato de la IAAS NO existe: este plano no tiene «MIMIC de la infección», y lo que hay son NORMAS y HOJAS DE CÁLCULO

**Lo primero que midió este pase fue OCUPACIÓN, como c23, y el resultado es el OPUESTO.** En sepsis
la capa de dato estaba resuelta por utillaje genérico (MIMIC, PyHealth, OHDSI) y por eso el plano
abría arriba. **Aquí NO hay capa de dato: la vigilancia de IAAS se alimenta de HIS/EMR/LIS/PACS en
vivo, no de un corpus público.** `MDRO surveillance` **2**, `device days infection` **0**,
`IPC surveillance DHIS2` **0**, `dhis2 AMR module` **0**, `openmrs infection module` **0**,
`AMR dictionary R package` **0**, `epidemiology control chart SPC healthcare` **0**.

⇒ 🔴 **CONSECUENCIA DE DISEÑO, Y HAY QUE DECIRLA ANTES DE QUE ALGUIEN PROMETA UN PILOTO: en este
plano no se puede hacer la demo con un dataset público. El `hai-rates` resuelve esto generando datos
sintéticos con semilla, y `nexorin9/ssi-surveillance-review` lo resuelve exigiendo cuatro endpoints
internos. NO HAY TERCERA VÍA. Cualquier propuesta que diga «empezamos con datos abiertos» en IAAS
está prometiendo algo que no existe.**

### Cimientos verificados de este plano

Licencia **por bytes**; existencia por `git ls-remote` (**18/18 vivos, 3 controles negativos
inventados correctamente muertos**); `default_branch` leído del *payload* **antes** de sondear
— ⚠️ **y en una fila fallé y lo registro: ver la nota de instrumento.**

| Repo | Qué resuelve | Licencia (por bytes) | ★ | Push | Región |
|---|---|---|---|---|---|
| [`chasebuilds/hai-rates`](https://github.com/chasebuilds/hai-rates) | ★★★ **El único cimiento de CÁLCULO del plano.** SIR observado/predicho con intervalo, tasas por 1.000 días-dispositivo y 10.000 días-paciente con **Poisson exacto y mid-p**, razones de utilización, gráficos **u y g** con reglas de causa especial, agregados y tendencias. **Cuantiles gamma y chi-cuadrado escritos en el repo y probados contra valores publicados** | **MIT** (1.084 B → **1.020 B / fe2a9817987f**) | **0** | **2026-12-06** | North America |
| [`nexorin9/ssi-surveillance-review`](https://github.com/nexorin9/ssi-surveillance-review) | ★★★ **El único cimiento de CRITERIO TRAZABLE.** Implementa **WS/T 312—2023 附录B**, **WS 670—2021** y **卫医发〔2001〕9号** con tabla de correspondencia cláusula → código → test, para re-verificar cuando la norma cambie | **MIT** (1.093 B → **1.020 B / fe2a9817987f**) | **0** | 2026-11-17 | APAC |
| [`cailanga/dcims`](https://github.com/cailanga/dcims) | Arquitectura completa de un módulo 院感 escrita en abierto: SpringBoot + Vue + ElementUI, Redis, Solr, con manual de operación. ⚠️ **Proyecto de fin de carrera, dos años parado — es PRECEDENTE, no base** | **Apache-2.0** (11.357 B → **10.178 B / 0649bc87ac07**) | 1 | ⚠️ 2024-03-22 **parado** | APAC |
| [`CDCgov/nowcastNHSN`](https://github.com/CDCgov/nowcastNHSN) | *Nowcasting* de las señales de hospitalización del NHSN: **el único repo del propio CDC en este plano**, y es de señal poblacional, no de IAAS | **Apache-2.0** — ⚠️ **tres declaraciones del mismo permiso**: `LICENSE` 11.357 B (**byte-idéntico a `apache/.github`, sha256 `c71d239df917`**), `LICENSE.md` 10.480 B (**variante Markdown con 16 comillas tipográficas**) y `DESCRIPTION` (`Apache License (>= 2)`) | 6 | **2026-11-17** | North America |
| [`anandapurva55/antimicrobial-stewardship-causal-inference-llm-agent-benchmark`](https://github.com/anandapurva55/antimicrobial-stewardship-causal-inference-llm-agent-benchmark) | ★★ **El cimiento de EVALUACIÓN**: banco de inferencia causal (KM, Cox, **Callaway–Sant'Anna**, T/X-learner, mixtos) sobre 11.830 ingresos sintéticos de 15 hospitales, con **solución de referencia que pasa 14/14** | **MIT** (1.069 B → **1.020 B / fe2a9817987f**) | **23** | **2026-12-01** | Global |
| [`zkleong/mdr_dashboard_xls`](https://github.com/zkleong/mdr_dashboard_xls) | **El cimiento que nadie quiere admitir: una hoja de cálculo.** Incidencia y prevalencia MDRO mensual por microorganismo con informe imprimible, sin instalación ni cuenta | **MIT** (1.072 B → **1.020 B / fe2a9817987f**), rama **`master`** | **0** | 2026-12-03 | Global |
| [`UKHSA-Internal/coronavirus-hospital-onset-dashboard`](https://github.com/UKHSA-Internal/coronavirus-hospital-onset-dashboard) | Precedente de agencia pública europea: panel R Shiny de recuentos de inicio hospitalario **a nivel de *Trust***. ⚠️ **Parado desde 2020** | **MIT** (1.078 B → **1.020 B / fe2a9817987f**), rama **`master`** | 3 | ⚠️ 2020-09-03 **parado** | EMEA |
| [`yuriak/AMSAgent`](https://github.com/yuriak/AMSAgent) | Marco agéntico de extremo a extremo de revisión de hemocultivo y *stewardship*: la pieza adyacente que conecta el plano con c11 | **Apache-2.0** (10.280 B → **10.178 B / 0649bc87ac07**) | **0** | **2026-12-05** | Global |

**Son 8 filas reales y ninguna inventada.** ⚠️ **Y la honestidad obliga a decir lo que esta tabla
NO es: de los ocho, DOS están parados, UNO es una hoja de Excel, UNO es un trabajo de fin de carrera
y UNO es del CDC pero no trata de IAAS. Los cimientos VIVOS Y ESPECÍFICOS del plano son TRES
(`hai-rates`, `ssi-surveillance-review`, el banco de `anandapurva55`), y los tres tienen menos de
tres semanas de push.** Esa es la frase defendible, no «hay ocho cimientos».

### ⚠️ Lo que estas cifras NO dicen, y hay que decirlo antes de que alguien construya sobre ellas

- **`infection control` = 437 NO es el tamaño del plano. Es un homónimo casi total**: domina
  *malware*/*ransomware* («prevent an **infection** with Bad Rabbit and Petya»), epidemiología COVID,
  y hasta **cribado forestal** (`bcgov/silviculture-ipc`, que usa literalmente las siglas IPC para
  *Infection Prevention and Control* en el **sector maderero**). Ninguno de los ocho cimientos de
  arriba aparece en esa consulta.
- **`CAUTI` = 16.467 es el peor homónimo medido por esta KB en 24 pases**, peor que el `SEP-1`
  = 17.804 de c23, y por la misma razón: es una subcadena de palabras comunes. **Inservible.**
- **`NHSN` = 108 y los CINCO primeros por estrellas son validadores del *NHS Number* británico**
  (`pfwd/NHSNumber-Validation` 13★, `sellorm/nhsnumber` 10★, `mattseymour/NhsNumberValidation`,
  `rowellx68/valid-nhsnum`). ⇒ **Para medir NHSN hay que usar `NHSN CDC` (10) o `NHSN CDA` (0), y
  los 10 de `NHSN CDC` son análisis de datasets COVID, no notificación de IAAS.**
- **El ÚNICO número de este plano que soporta un *pitch* es un CERO: `NHSN CDA` = 0.** Lo demás son
  recuentos contaminados.

## Pase 2026-12-06 (c25) — el substrato del registro de tumores SÍ existe, es BSD-3-Clause, y lo publica el contratista del propio regulador: es el primer plano de esta KB cuyo substrato obligatorio es permisivo de origen

**c24 cerró diciendo que el plano de la IAAS NO TENÍA substrato («no hay MIMIC de la infección»).
Este plano es el contrario exacto: el substrato está completo, es oficial y es permisivo — y aun así
la capa de arriba está vacía. Los dos planos juntos prueban que la ausencia de substrato NO es la
causa del hueco agéntico.**

### El substrato obligatorio, verificado por bytes

| Repo | Licencia (por bytes) | Qué aporta | ★ / forks | Push | Región |
|---|---|---|---|---|---|
| [`imsweb/naaccr-xml`](https://github.com/imsweb/naaccr-xml) | **BSD-3-Clause** (1.699 B / `ac454d7a0261`; **API dice `NOASSERTION`**) | **El formato de cable del plano.** Lectura y escritura de **NAACCR XML**, el artefacto que los registros centrales deben producir. Del contratista de NCI/SEER | **21★** / 7f | 2026-10-07 | North America |
| [`imsweb/staging-client-java`](https://github.com/imsweb/staging-client-java) | **BSD-3-Clause** (1.577 B / `71bb86b05984`) | **El criterio codificado**: estadificación TNM / EOD / CS como librería. **Pusheado hace 4 días** | **19★** / 5f | **2026-12-02** | North America |
| [`imsweb/staging-client-csharp`](https://github.com/imsweb/staging-client-csharp) | **BSD-3-Clause** (1.537 B / `4306d482143f`; **API SÍ lo reconoce**) | La misma estadificación en .NET. **Control interno del hallazgo de licencia del pase** | 4★ / 4f | 2026-09-30 | North America |
| [`imsweb/data-generator`](https://github.com/imsweb/data-generator) | **BSD-3-Clause** (1.577 B / `71bb86b05984`) | **Ficheros NAACCR sintéticos.** Permite construir y probar el canal entero **sin PHI y sin BAA** | 7★ / 1f | 2026-10-09 | North America |
| [`CDCgov/cancer-report-validator`](https://github.com/CDCgov/cancer-report-validator) | **Apache-2.0** (11.325 B / `cb5e8e7e5f4a`; −32 B de formato, `APPENDIX`=1, otorgamiento intacto) | **La compuerta de salida, publicada por el regulador.** Valida el contenido de informes electrónicos de cáncer | 4★ / 6f | 2026-11-03 | North America |
| [`DeepPhe/DeepPhe-Release`](https://github.com/DeepPhe/DeepPhe-Release) | **Apache-2.0** (11.357 B / `c71d239df917`, canónico exacto) | **La extracción.** Fenotipo profundo de cáncer desde patología y notas clínicas; la variante **DeepPhe-CR** es para abstracción por registradores | **31★** / 11f | 2026-07-22 | North America |
| [`WerthPADOH/naaccr`](https://github.com/WerthPADOH/naaccr) | **MIT por `stub` de CRAN** (63 B: `YEAR` + `COPYRIGHT HOLDER: Pennsylvania Department of Health`; `DESCRIPTION` = `MIT + file LICENSE`) | Lectura de registros NAACCR **en R** (v3.2.0), que es el idioma real de la epidemiología de registro | **10★** / 2f | 2026-09-03 | North America |
| [`IARC-CSU/CanReg5`](https://github.com/IARC-CSU/CanReg5) | ⚠️ **GPL-3.0** (35.141 B / `589ed823e9a8`) | **El sistema de registro POBLACIONAL de referencia mundial, de la IARC (OMS):** entrada, almacenamiento, control de calidad y análisis. **El repo más adoptado y más vivo del plano** | **38★** / **19f** | **2026-12-01** | Global |
| [`IHE-SDC-WG/NAACCRVolV-SDCtoolkit`](https://github.com/IHE-SDC-WG/NAACCRVolV-SDCtoolkit) | **Apache-2.0** (11.357 B / `c71d239df917`) | Conversión y validación de **SDC + NAACCR Vol V** (patología estructurada). ⚠️ **Un commit, 0★, parado desde 2024** | 0★ / 0f | 2024-05-13 | North America |
| [`UNMC-CRANE/PCORNET_CDM_TUMOR_Load`](https://github.com/UNMC-CRANE/PCORNET_CDM_TUMOR_Load) | **MIT** | Carga la tabla `TUMOR` del **CDM de PCORnet** desde NAACCR XML: el puente registro → red de investigación | 1★ | 2022-08-30 | North America |
| [`kumc-bmi/naaccr-tumor-data`](https://github.com/kumc-bmi/naaccr-tumor-data) | ⛔ **SIN LICENCIA** | Usa dato NAACCR en **i2b2 / PCORnet CDM**. ⚠️ **Parado desde 2022-12-08 y su propia nota dice que el ETL se basaba en una base Access de NAACCR v12 que ya no se mantiene** | 5★ / 3f | 2022-12-08 | North America |
| [`HL7/fhir-mCODE-ig`](https://github.com/HL7/fhir-mCODE-ig) | ⛔ **SIN LICENCIA** (11 variantes, `README`=200 de control) | **La NORMA del plano**: *Minimal Common Oncology Data Elements*. ⚠️ **Parado más de un año** | **27★** / **15f** | 2025-08-20 | Global |

### Lo que el substrato NO tiene, y es la medida que abre el encargo

**El substrato cubre el FORMATO (`naaccr-xml`), el CRITERIO (`staging-client`), la PRUEBA SIN PHI
(`data-generator`), la EXTRACCIÓN (`DeepPhe`) y la VALIDACIÓN DE SALIDA (`cancer-report-validator`).
Lo que NO existe permisivo es la PIEZA QUE LOS UNE: el flujo «hallazgo de caso → borrador de
abstracción citado → confirmación del registrador → NAACCR XML → validación → envío».** Ese orquestador
es lo que venden los seis proveedores comerciales del Trend 60, y el único abierto del mundo
([`hls-frontier-ai/cancer-registry-agent-harness`](https://github.com/hls-frontier-ai/cancer-registry-agent-harness))
**no tiene licencia.**

⇒ **Encargo, en una frase: el orquestador permisivo entre cinco piezas permisivas que ya existen. No
hay que escribir el formato, ni la estadificación, ni la extracción, ni el validador. Hay que
escribir el pegamento y la traza, y eso es ingeniería de semanas, no de años.**

⚠️ **AVISO DE LICENCIA SOBRE ESTE SUBSTRATO, Y ES CONTRAINTUITIVO: `CanReg5` es GPL-3.0 y es el
sistema más adoptado del plano, mientras las librerías BSD-3-Clause de IMS son las que un filtro
automático habría DESCARTADO por decir `NOASSERTION` (Trend 61). El reparto correcto es: se CONSTRUYE
sobre las de IMS, y se corre AL LADO de CanReg5 hablando por sus exportaciones, nunca forkeándolo.**

## Pase 2026-12-07 (c26) — el substrato de la enfermedad rara es el más completo de esta KB y su pieza MÁS CENTRAL es la ÚNICA sin concesión legible: la ontología que define el plano tiene un `LICENSE` de 90 BYTES que es un PUNTERO

**`c24` cerró diciendo que el plano de la IAAS NO TENÍA substrato. `c25` midió un substrato completo,
oficial y permisivo. Este plano tiene el substrato MÁS RICO de los tres — y el defecto se ha mudado al
VOCABULARIO: el formato es BSD-3-Clause, el corpus es BSD-3-Clause, el modelo común es MIT, y la
ONTOLOGÍA, que es de lo que dependen todos, no tiene concesión que leer.**

### El substrato del plano, verificado por bytes

| Repo | Licencia (por bytes) | Qué aporta | ★ / forks | Push | Región |
|---|---|---|---|---|---|
| [`obophenotype/human-phenotype-ontology`](https://github.com/obophenotype/human-phenotype-ontology) | ⛔ **PUNTERO, NO CONCESIÓN** — `LICENSE.md` = **90 B / `534f0ba30b74`**, cuyo contenido íntegro es *«Please read the license explanation at the [HPO website](https://hpo.jax.org/app/license)»*. **API: `NOASSERTION`, Y LA API TIENE RAZÓN** | **El vocabulario del plano.** La ontología de rasgos clínicos humanos sobre la que se construye TODO lo demás | **391★** | **2026-12-07** | Global |
| [`ga4gh/phenopacket-schema`](https://github.com/ga4gh/phenopacket-schema) | **BSD-3-Clause** (1.544 B / `e719a5083705`) | **El formato de cable del plano.** Esquema GA4GH de Phenopacket: el paquete de fenotipo + genotipo que se intercambia entre centros | **105★** | **2026-12-07** | Global |
| [`monarch-initiative/phenopacket-store`](https://github.com/monarch-initiative/phenopacket-store) | **BSD-3-Clause** (1.505 B / `fbf52d70fd8b`) | **El banco de pruebas.** Colección de Phenopackets reales de enfermedad mendeliana: permite construir y evaluar el canal entero **sin PHI** | **44★** | **2026-12-07** | Global |
| [`BIH-CEI/rd-cdm`](https://github.com/BIH-CEI/rd-cdm) | **MIT** (1.121 B / `c9359cbff49a`) | **El modelo común de datos** de enfermedad rara basado en ontologías, armonizando registros internacionales. Del Berlin Institute of Health / Charité | 9★ | **2026-12-07** | EMEA |
| [`orphanet-rare-diseases-issues/RD-CODE`](https://github.com/orphanet-rare-diseases-issues/RD-CODE) | **CC BY 4.0** (376 B / `f0d3734b6fa3`; **API dice `NOASSERTION`: FALSO NEGATIVO**) | **Los ficheros de codificación ORPHAcode** del proyecto RD-CODE, incluido el código **`ORPHA:616874`** para el paciente **sin diagnóstico determinado** | 14★ | 2026-07-02 | EMEA |
| [`exomiser/Exomiser`](https://github.com/exomiser/Exomiser) | ⚠️ **AGPL-3.0** (34.519 B / `d8de517917a5`) | **El priorizador de variantes de referencia mundial.** El motor que convierte fenotipo + exoma en una lista ordenada de genes candidatos | **275★** | 2026-11-04 | Global |
| [`populationgenomics/talos`](https://github.com/populationgenomics/talos) | **MIT** (1.087 B / `d0808921e11a`) | **REANÁLISIS** de variantes: el caso de uso recurrente del plano. **El único motor permisivo de volumen** | **91★** | 2026-12-06 | APAC |
| [`anergictcell/pyhpo`](https://github.com/anergictcell/pyhpo) | **MIT** (1.070 B / `6b7254268ea8`) | Librería Python de análisis, filtrado e inspección de la HPO: la dependencia práctica de la capa de arriba | 29★ | 2025-03-09 | Global |
| [`TheJacksonLaboratory/HPOworkbench`](https://github.com/TheJacksonLaboratory/HPOworkbench) | **BSD-3-Clause** (1.522 B / `ee366a16c6d2`) | Banco de trabajo de la HPO, **del laboratorio que la publica**. ⚠️ **Parado desde 2023-09-17** | 22★ | 2023-09-17 | North America |
| [`P2GX/ga4ghphetools`](https://github.com/P2GX/ga4ghphetools) | **BSD-3-Clause** (1.501 B / `11c271891b32`) | Implementación en **Rust** del utillaje del esquema Phenopacket | 1★ | 2026-12-02 | Global |
| [`phenopackets/phenopacket-tools`](https://github.com/phenopackets/phenopacket-tools) | ⚠️ **GPL-3.0** (35.244 B / `692ed23d3940`) | Construcción, conversión y validación de Phenopackets. ⚠️ **MISMA FAMILIA QUE EL ESQUEMA BSD-3 Y LICENCIA INCOMPATIBLE CON UN ENTREGABLE CERRADO** | 21★ | 2026-06-15 | Global |
| [`Orphanet/Orphadata_aggregated`](https://github.com/Orphanet/Orphadata_aggregated) | ⛔ **SIN FICHERO DE LICENCIA** (18 nombres; `README.md` = 200 de control) | Extracción oficial de la base de conocimiento de **Orphanet**: la nomenclatura de referencia europea | **63★** | 2026-06-29 | EMEA |

**12 filas reales, licencia leída por bytes el 2026-12-07, existencia por `git ls-remote <url> HEAD`.**

### 🔴 El hallazgo de substrato, y es una forma de defecto de licencia que esta KB no tenía

**`pointer` daba CERO apariciones en las 16.922 líneas de esta KB antes de este pase.** El
`LICENSE.md` de la HPO son **90 bytes** y **no concede nada**: remite a una página web.

==> ***!!! **LA PIEZA MÁS CENTRAL DEL PLANO ES LA ÚNICA QUE NO SE PUEDE RESOLVER POR EL CANAL QUE ESTA KB
USA PARA TODO LO DEMÁS. Y es peor que «sin licencia»: un repo SIN fichero deja claro que no hay concesión,
mientras un PUNTERO de 90 B PARECE una licencia, pasa cualquier comprobación de existencia de fichero, y
sólo se descubre leyendo los bytes.** ⇒ **UN INGESTOR QUE COMPRUEBA «¿existe LICENSE?» MARCA ESTE REPO
COMO LICENCIADO. UN FILTRO SPDX LO MARCA «SIN LICENCIA». LAS DOS RESPUESTAS SON FALSAS: LA CORRECTA ES
«LA CONCESIÓN ESTÁ FUERA DEL REPOSITORIO Y HAY QUE IR A BUSCARLA».** !!!***

🔴 **Y NO PUDE IR A BUSCARLA: `hpo.jax.org` da `getaddrinfo ENOTFOUND` por la política de red de la
sesión, igual que `obofoundry.org`. PARÉ EN EL SEGUNDO HOST por la disciplina heredada en vez de
acumular fallos.** Lo que sí se midió por canal secundario, **y las fuentes SE CONTRADICEN, así que queda
como CONFLICTO REGISTRADO Y NO RESUELTO**: una guía describe la HPO como **CC BY 4.0**; **OBO Foundry
lista la licencia como `hpo`, es decir CUSTOM Y NO ESTÁNDAR**; y texto antiguo reproducido por HL7 y NIF
dice que se puede usar **«sin licencia para cualquier propósito»** con condiciones de atribución y de
**no alterar el contenido ni las relaciones lógicas**. ⚠️⚠️ **LA ÚLTIMA CONDICIÓN, SI SIGUE VIGENTE, ES
LA QUE IMPORTA Y NO TIENE NADA QUE VER CON LO COMERCIAL: «no alterar las relaciones lógicas» CHOCA
DIRECTAMENTE CON PODAR O EXTENDER LA ONTOLOGÍA, QUE ES LO PRIMERO QUE HACE CUALQUIER PROYECTO DE
INGENIERÍA SOBRE ELLA. NO SE LE DICE A UN CLIENTE QUE LA HPO ES CC BY 4.0 SOBRE ESTA EVIDENCIA.**
**ITEM ABIERTO Nº 1 DEL PASE: una ejecución con otra política de red cierra esto leyendo UNA página.**

### ⚠️ Lo que este substrato NO tiene, y es la medida que abre el encargo

- **CERO soporte de la codificación ORPHAcode en el punto de atención.** El substrato cubre
  INVESTIGACIÓN (esquema, corpus, priorizador) y NO cubre el acto administrativo de **codificar al
  paciente en el sistema del hospital**. `orphacode` devuelve **9 repos en todo el mundo**, el techo son
  **3★**, y **ninguno es un conector a un HIS**.
- **CERO implementaciones del instrumento japonés.** Ni del 臨床調査個人票, ni del canal de registro del
  指定難病患者データベース. **Es el único deber duro del plano y tiene cero código abierto** (Trend 76).
- **El `phenopacket-store` es el único banco de pruebas, y es de enfermedad MENDELIANA.** No hay corpus
  abierto de enfermedad rara NO genética, que es una parte grande del plano.

## Pase 2026-12-08 (c27) — el substrato de la rehabilitación: la OMS **SÍ** publica el paquete digital del plano, es **DHIS2**, y **NO ESTÁ EN GITHUB** — el artefacto gratuito existe y no está donde el ingeniero lo busca

> **El substrato de este plano se parte en tres capas y cada una tiene un dueño distinto:** el
> **vocabulario** (CIF/ICF, de la OMS, con la ICD-API como único canal programático), el **instrumento
> de medida** (IRF-PAI/Sección GG en EEUU, FIM en Japón, Barthel en el mundo), y la **señal física**
> (marcha, IMU, EMG). Las tres se midieron por separado y **las tres tienen un reparto de licencia
> distinto**, lo que es exactamente lo contrario de la uniformidad que un roundup presenta.

### 1. La capa de vocabulario — y el hallazgo que cambia la arquitectura

🔴 **LA OMS PUBLICA UN PAQUETE DIGITAL DE REHABILITACIÓN PARA DHIS2 Y `DHIS2 rehabilitation` DEVUELVE
CERO REPOSITORIOS EN GITHUB.** El *Routine health information systems – rehabilitation toolkit* de la
OMS trae **documento de guía + paquete digital configurado para DHIS2 con formularios de entrada y
cuadros de mando ya hechos**, y un módulo de **15 indicadores: 8 nucleares para toda instalación
sanitaria, 1 para atención primaria y 6 para instalaciones con sala de rehabilitación dedicada**.
⇒ **El artefacto es gratuito, está configurado, y se distribuye FUERA de GitHub.** `openmrs
rehabilitation` también da **0**. **Esto NO es «no hay substrato»: es «el substrato no está en el
índice que censamos», y es una corrección de método para toda la flota** (Trend 85).

| Repo / artefacto | Licencia (bytes verificados) | ★ | push | Papel en el plano |
|---|---|---|---|---|
| [eigenbau/mcp-icf-browser](https://github.com/eigenbau/mcp-icf-browser) | **Apache-2.0 modificado** (10.759 B, md5 `441679bf7a0d`) ⚠️ | 0 | 2026-05-13 | **La única pieza que trae CONTENIDO CIF**: `data/core-sets.json`, **30.476 B / 327 líneas, Core Sets de 20 condiciones.** Parsea el calificador (`d450.2.3`) y emite metadato FHIR/openEHR/OID. ⚠️ **El JSON se declara «ICF Research Branch in cooperation with WHO» y NO LLEVA LICENCIA** (ver abajo). |
| [stayce/icf-mcp-server](https://github.com/stayce/icf-mcp-server) | **MIT** (1.056 B, md5 `954ed4abd6e8`) | 1 | 2026-07-04 | Servidor MCP CIF **sin contenido propio**: proxy credencializado contra la ICD-API. **Verificado leyendo el código, no el README.** |
| [CamelotProject/who-icd-api-client](https://github.com/CamelotProject/who-icd-api-client) | **MIT** (`LICENSE.md`, 1.059 B) ⚠️ **sin línea de título** | 2 | 2022-09-20 | Cliente PHP de la ICD-API de la OMS. **Es el canal programático al vocabulario y está parado desde 2022.** |
| [sawirricardo/icd-api-php](https://github.com/sawirricardo/icd-api-php) | **MIT** | 1 | 2023-10-09 | Segundo cliente PHP de la misma API. **Dos clientes, los dos PHP, los dos parados ⇒ no hay cliente mantenido en Python ni TS fuera de los MCP.** |
| [mcwdsi/rehabo](https://github.com/mcwdsi/rehabo) | **SIN LICENCIA** | 0 | 2026-11-20 | «The Rehabilitation Ontology». **Activa (20 refs) y no redistribuible.** |

### 2. La capa de señal física — aquí el substrato SÍ existe y es permisivo

| Repo | Licencia (bytes verificados) | ★ | forks | push | Papel |
|---|---|---|---|---|---|
| [introlab/opentera](https://github.com/introlab/opentera) | **Apache-2.0** (11.358 B, md5 `3b83ef96387f`, canónico) | 25 | 12 | 2026-11-24 | **Servidor de telerrehabilitación: la base de sesión/participante/dispositivo del plano.** IntRoLab, Université de Sherbrooke (Canadá). |
| [introlab/OpenIMU](https://github.com/introlab/OpenIMU) | **GPL-3.0** | **326** | **76** | 2026-10-23 | Analítica y visualización de **unidades inerciales**. **Es la pieza más traccionada del substrato (326★/76 forks) y es COPYLEFT FUERTE**: sirve de herramienta interna, no de componente embebible en producto cerrado. Mismo laboratorio que OpenTera. |
| [mad-lab-fau/gaitmap-datasets](https://github.com/mad-lab-fau/gaitmap-datasets) | **MIT** (1.072 B, © 2022 MaD-Lab Erlangen) | 12 | 2 | 2026-10-23 | **Acceso normalizado a datasets ABIERTOS de marcha.** FAU Erlangen ⇒ **EMEA**. Es el `phenopacket-store` de este plano: el banco de pruebas sin paciente. |
| [Kaminyou/PathoOpenGait](https://github.com/Kaminyou/PathoOpenGait) | **MIT** (1.069 B) | 7 | 0 | 2026-09-10 | Análisis de marcha con imagen 3D, **IEEE JBHI 2024**. Revisión por pares + permisivo. |
| [admiralakber/physio-rom](https://github.com/admiralakber/physio-rom) | **AGPL-3.0** | **31** | 10 | **2018-08-02** | ⚠️ **El repo MÁS ESTRELLADO de `physiotherapy AI` en todo GitHub (31★) y lleva 8 AÑOS Y 4 MESES parado, además de ser AGPL.** Ganador del HealthHack 2017 Sydney. **Un roundup que ordena por estrellas lo pone primero; `pushed_at` lo descalifica.** |

### 3. El reparto de licencia de las tres capas, medido

- **Vocabulario:** 2 permisivos de ≤1★ (uno sin datos, otro con datos **sin licencia**), 2 clientes MIT parados, 1 ontología **sin licencia**. ⇒ **permisivo en la forma, encumbrado en el contenido.**
- **Señal física:** la tracción está en **copyleft** (`OpenIMU` 326★ GPL-3.0; `physio-rom` 31★ AGPL-3.0) y **lo permisivo es lo pequeño** (`gaitmap-datasets` 12★, `PathoOpenGait` 7★, `opentera` 25★). ⇒ **TERCER plano consecutivo de esta KB en que los motores son copyleft y el pegamento es MIT** (c25 lo midió 5 de 5, c26 lo repitió). **Confirmado por tercera vez, en una capa física y no analítica.**
- **Instrumento de medida:** **CERO.** `IRF-PAI` 0 repos, `section GG CMS` 0 repos, `goal attainment scaling` 0 repos, `barthel index` 6 repos **sin licencia en 6 de 6**.

### ⚠️ El defecto de licencia de contenido que repite el caso de la HPO, una capa más abajo

**`eigenbau/mcp-icf-browser` empaqueta `data/core-sets.json` (30.476 B) cuya primera clave es
`"source": "ICF Research Branch in cooperation with WHO"` y cuya única referencia es una URL.
NO HAY CONCESIÓN PARA ESE DATO.** El `LICENSE` Apache-2.0 del repo cubre **el código**; el README luce
una insignia «License: Apache 2.0» que un lector extiende al paquete entero. ⇒ **Es el mismo mecanismo
que c26 encontró en la HPO (licencia-puntero), pero un escalón peor: aquí el dato ya está VENDORIZADO
dentro de un repo permisivo, así que el defecto viaja con el `git clone`.**

🔴 **Y la vía «sin credenciales» NO es una vía sin licencia.** El README documenta el modo local como
contenedor Docker **`whoicd/icd-api` con `-e acceptLicense=true`**. ⇒ **«local, sin auth» significa SIN
CREDENCIAL, no SIN OBLIGACIÓN: hay una licencia de la OMS que se acepta al arrancar el contenedor.**
Un studio que leyera «runs locally, no auth» y concluyera «sin ataduras» se equivocaría, y esa
distinción decide si la pieza puede vivir dentro de la red cerrada de un hospital — que en APAC es
literalmente el caso (la frontera LGWAN de c26).

### Huecos del substrato que declaro, en vez de callarlos

- **El paquete DHIS2 de rehabilitación de la OMS NO LO DESCARGUÉ NI LO LEÍ.** Lo localicé por fuente secundaria (toolkit + caso de Uganda con **6 indicadores nucleares en DHIS2 en 25 instalaciones de referencia**). **No sé su licencia, su formato de metadato ni si es importable tal cual.** Es la acción nº1 que dejo abierta.
- **No leí el IRF-PAI v4.4.** Localicé el PDF de CMS (`irf-pai-version-4-4-effective-10-01-2026.pdf`) y **no lo abrí**: la especificación de los ítems GG0130/GG0170 queda **declarada no leída**.
- **No hay cliente mantenido de la ICD-API en Python ni TypeScript fuera de los dos MCP.** Los dos clientes independientes son PHP y están parados (2022, 2023).
- **`ICHI`** —la Clasificación Internacional de Intervenciones Sanitarias, que es el vocabulario de la INTERVENCIÓN de este plano— **da 1 repo en el mundo y es un trabajo de clase GPL-3.0 sobre CIE** (`SEBK4C/ICD-DB-Vec-NLP-Student-Project`). **El verbo del plano no tiene substrato.**

## Pase 2026-12-09 (c28) — el substrato de la DOSIS: el plano tiene un substrato de 4.454★ y una capa de aplicación de 0★, y la palabra «dose» en abierto significa RADIOTERAPIA

**Lo que hay que entender antes de leer la tabla:** en este plano el substrato **no es escaso** — es el
más fuerte de los 19 planos de esta KB después del de imagen. Lo que es cero es **la capa que lo usa
para cumplir la obligación.** Licencias verificadas por bytes hoy (2026-12-09), con los dos digests
nombrados: **`md5raw`** = `md5sum` de bytes crudos · **`sha256ns`** = `tr -d '[:space:]' | sha256sum | cut -c1-12`.

### El substrato: 6 bases reales

| Repo | Licencia verificada por bytes (2026-12-09) | ★ / forks | `pushed` | Por qué es base de ESTE plano |
|---|---|---|---|---|
| [pydicom/pydicom](https://github.com/pydicom/pydicom) | `LICENSE` **3.140 B** / 462 w / 59 l · texto propio tipo MIT · md5raw `62318a7278b7` · sha256ns `5d59ec7caadb` · badge **NOASSERTION** | **2.243★** / 576f | 2026-12-08 | **La base obligatoria: sin pydicom no se lee un RDSR en Python.** Es la dependencia declarada tanto de OpenREM (`pydicom==2.4.4`) como de `dozimetrix` y `rdsr_solution`. ⚠️ **Su badge es NOASSERTION por tener texto propio, no por riesgo** — cuarto caso del patrón en la flota. |
| [dcm4che/dcm4che](https://github.com/dcm4che/dcm4che) | `LICENSE.txt` **25.755 B** / 3.673 w / 470 l · **Mozilla Public License** · md5raw `bfe1f75d6069` · sha256ns `6eb4c11bffcc` · badge **NOASSERTION** | **1.469★** / 719f | 2026-11-19 | La pila DICOM de Java, con las herramientas de red (`storescp`, `findscu`) que hacen falta para **recibir RDSR de la modalidad**. 719 forks = el substrato más reutilizado del plano. **MPL es copyleft DÉBIL de fichero: se puede enlazar desde código propietario, al contrario que GPL.** Dato de compuerta, no de descarte. |
| [pymedphys/pymedphys](https://github.com/pymedphys/pymedphys) | `LICENSE` **11.357 B** / 1.581 w / 201 l · **Apache-2.0 canónico** · md5raw `86d3f3a95c32` · sha256ns `ddacef491153` | **374★** / 92f | 2026-12-07 | Librería de física médica en Python, **la única pieza Apache-2.0 con tracción del plano**. 🥇 **Y su fichero de licencia es el ANCLAJE que reconcilia las dos columnas de huella de la flota: ver `intel/trends.md` Trend 91.** |
| [ImagingDataCommons/highdicom](https://github.com/ImagingDataCommons/highdicom) | `LICENSE` **1.067 B** / 167 w / **7 l** · MIT reflujado · md5raw `44c4baf3885f` · sha256ns `a80c61f89fa7` | **246★** / 68f | **2026-12-09** | Escritura de **objetos DICOM derivados y Structured Reports** de alto nivel sobre pydicom. **Es la pieza para EMITIR un SR, no sólo leerlo** — y eso es lo que pide una auditoría que tiene que devolver un informe. Pusheado **hoy**. ⚠️ **Y mide algo: MIT en 7 líneas frente a 21 del canónico, con 1.067 B frente a 1.070 B. El recuento de LÍNEAS es la estadística de longitud MENOS estable de las tres.** |
| [hdclark/DICOMautomaton](https://github.com/hdclark/DICOMautomaton) | `LICENSE.txt` **35.147 B** / 5.644 w / 674 l · **GPL-3.0** · md5raw `d32239bcb673` · sha256ns `f88fd046907d` | **91★** / 26f | 2026-09-24 | Herramienta multipropósito de física médica. **Copyleft fuerte: sirve de referencia de cálculo, no de base de producto.** |
| [medicalphysics/OpenXRayMC](https://github.com/medicalphysics/OpenXRayMC) | `COPYING.txt` **35.149 B** / 5.644 w / 674 l · **GPL-3.0** · md5raw `1ebbd3e34237` · sha256ns `db4017480bce` | **31★** / 5f | 2026-10-14 | **Monte Carlo de dosis para rayos X DIAGNÓSTICOS** — no radioterapia. Es el único cálculo de dosis del lado correcto del plano con tracción. GPL-3.0. |

**Substrato: 4.454★ sumados. Capa de aplicación de dosis (tabla de `agents/top.md`): 0★ entre las cinco
piezas adoptables.** ⇒ **El cuello de botella de este plano NO es la base. Es que nadie ha escrito encima.**

### 🥇🥇 El incumbente del plano, y NO ESTÁ EN GITHUB

**OpenREM** (`bitbucket.org/openrem/openrem`, `openrem.org`, `docs.openrem.org`) es el único sistema de
monitorización de dosis open source en producción: importa **RDSR** (preferido) y cabeceras de imagen,
cubre TC, radiografía planar, fluoroscopia y mamografía, hace filtrado, gráficas, **mapas de dosis en
piel** y exportación a hoja de cálculo, y **por defecto no retiene datos identificativos del paciente.**
Licencia **GPL-3.0-or-later con permiso adicional §7** (Royal Marsden NHS Foundation Trust; prohibido
usar su nombre en anuncios públicos sin consentimiento escrito).

🔴 **Y AQUÍ VA LA CORRECCIÓN DE DATO MÁS VENDIBLE DEL PASE (Trend 94), QUE SALIÓ DE LEER EL FICHERO DE
DEPENDENCIAS EN VEZ DEL RESUMEN:** las fichas secundarias del producto (un agregador comercial y una
página de **NICE de ~9 años**) siguen advirtiendo que OpenREM usa **Highcharts**, que **sólo es gratis en
uso no comercial** — es decir, el único motivo por el que una consultora descartaría la única pieza
madura del plano. **Bajé su `requirements.txt` y Highcharts NO ESTÁ:**

```
django>=3.2.25,<4      django-filter==22.1     django-solo==2.0.0
django-crispy-forms==1.14.0                    django-js-reverse==0.9.1
pydicom==2.4.4         plotly==5.24.1
```

**`plotly==5.24.1` (MIT), cero apariciones de `highcharts` en `requirements.txt` o `setup.py`, y
`package.json` a 404.** El historial de versiones lo fecha: **«#477 Charts: replaced HighCharts with
open source Plotly library», 1.0.0b3, 2025-12-02.** ⇒ **EL BLOQUEO COMERCIAL SE QUITÓ HACE UN AÑO Y LA
WEB SIGUE DICIENDO QUE EXISTE.** Y `dozimetrix` resuelve lo mismo por otra vía: **ECharts (Apache-2.0).**

⚠️ **PERO EL MISMO FICHERO TRAE UNA DEUDA REAL QUE NADIE ANUNCIA: `django>=3.2.25,<4`.** Django 3.2 está
**fuera de soporte desde abril de 2024** y el pin **prohíbe** subir a 4.x. ⇒ **Quien despliegue OpenREM
hoy hereda un framework web EOL, y ése —no la licencia— es el argumento técnico honesto para partir de
`dozimetrix` o para presupuestar la migración.** 🟢 **Las dos cosas se midieron en el mismo fichero: la
que mata la objeción y la que crea el trabajo.**

### 🔴 La trampa de vocabulario de este plano: «dose» en abierto significa RADIOTERAPIA

Censo `search/repositories`, hoy:

| Token | Repos | Qué devuelve de verdad |
|---|---|---|
| `DICOM dose` | **84** | 🔴 **Radioterapia, no protección radiológica.** Top: `SlicerRt/SlicerRT` **159★ MIT**, `brianmanderson/Dicom_RT_and_Images_to_Mask` **110★ GPL-3.0**, `hdclark/DICOMautomaton` 91★. Son **RT-Dose, DVH y planificación**: otro significado de «dosis». |
| `dicom structured report` | 43 | SR en general, mayoría no de dosis. |
| `medical physics dose` | 17 | Mezcla RT/diagnóstico. |
| `radiation dose monitoring` | **12** | **El token del plano. Techo 1★.** |
| `dose structured report` | **8** | **El token MÁS PRECISO del plano: 6 de 8 son genuinos.** |
| `radiation dose structured report` | 3 | Preciso y casi vacío. |
| `skin dose map` | 3 | Función real de OpenREM; 3 repos en el mundo. |
| `dosimetry DICOM` | 5 | — |
| `RDSR DICOM` | 5 | — |
| `patient dose registry` | 2 | — |
| `radiation dose index` | 2 | — |
| `CTDIvol` | **2** | **La magnitud física central del plano tiene DOS repos en el mundo.** |
| `radiation protection software` | 1 | — |
| `dose tracking radiology` | 1 | — |
| `dose management DICOM` | **0** | **Cero exacto.** |
| `diagnostic reference level` | **26** | 🔴 **DOMINADO POR HOMÓNIMOS DE OTRAS INDUSTRIAS:** diagnóstico automovilístico (`DTC-Lab`, `RAMT` de ECU), *deep reinforcement learning*, toolkits de WordPress, un benchmark coránico y un servicio de redacción de tesis. **Genuinos: 4 de 26.** |

⇒ ***!!! **LA LEY DE VOCABULARIO SE ROMPE OTRA VEZ, Y AHORA POR UNA CAUSA NUEVA. `gaming` concluyó que los
acrónimos son señuelos; `legal` lo contrario; `financial` que el acrónimo (`cbom`) era limpio y la frase
de industria sucia. **Aquí el TÉRMINO DE ARTE COMPLETO Y CORRECTO —`diagnostic reference level`— es el
MÁS SUCIO de los 17 tokens (4/26), y lo ensucia una industria AJENA (automoción) más un homónimo de IA.
Y el token limpio no es ni acrónimo ni frase de industria: es el NOMBRE DEL FICHERO (`dose structured
report`, 6/8).** ⇒ **La regla que sobrevive a cuatro industrias es sólo ésta: EL TOKEN QUE NOMBRA EL
ARTEFACTO ES LIMPIO. Lo que nombra el CONCEPTO —aunque sea el término legal exacto— es ruido.*** !!!***
📌 **Y hay un segundo filo, nuevo: el homónimo peligroso de este plano está DENTRO de la medicina.**
«dose» = radioterapia tiene **159★/110★/91★**; «dose» = protección radiológica tiene **1★/1★/0★**.
**Dos órdenes de magnitud entre dos significados de la misma palabra en la misma especialidad.**

## Pase 2026-12-10 (c29) — el substrato de la LISTA DE ESPERA: el plano **no tiene substrato propio**, tiene **UN PAQUETE DE R DE 23★ Y UNA ESTADÍSTICA PÚBLICA** — y por primera vez en esta KB el cuello de botella es **la DEFINICIÓN del reloj**, no el dato ni el modelo

A diferencia de la dosis (c28), que tenía substrato de 4.454★ y aplicación de 0★, **este plano no tiene
una capa de substrato reconocible.** Lo que hay son tres cosas de naturaleza distinta: **un método**
(teoría de colas, en R), **un dato abierto** (la estadística RTT de NHS England) y **plataformas
genéricas** que podrían alojar el reloj y no lo implementan. **Lo que falta no es ninguna de las tres: es
la especificación ejecutable de las reglas de arranque y parada** (`Trend 102`).

### Las 7 piezas de substrato, por capa

| Pieza | Capa | Licencia verificada por bytes (2026-12-10) | ★ / forks | `pushed` | Para qué sirve de verdad aquí |
|---|---|---|---|---|---|
| [nhs-r-community/NHSRwaitinglist](https://github.com/nhs-r-community/NHSRwaitinglist) | **método** | `LICENSE.md` **1.082 B** · **MIT verbatim** · inv `244c9ed9d8b2` · `DESCRIPTION`: `MIT + file LICENSE` | **23★** / 5f | 2026-07-09 | 🥇 **EL ÚNICO SUBSTRATO REAL DEL PLANO.** Teoría de colas aplicada a listas de espera: tamaño objetivo, capacidad requerida, simulación. **Responde «¿cuánta capacidad hace falta para cumplir el umbral?», que es la pregunta que las once jurisdicciones plantean y ninguna responde.** |
| [dhis2/dhis2-core](https://github.com/dhis2/dhis2-core) | **agregación y reporte** | `LICENSE` **1.517 B** / 228 w / 29 l · **BSD-3-Clause** · titular **University of Oslo** (2004-2025) · md5raw `14f6b130a180` · sha256ns `addee667605a` | 362★ / 412f | **2026-12-10** | **Permisivo, vivo (empujado el día de este pase) y ya es el canal de reporte de la OMS en LATAM y África** (c27 lo encontró como vertical de rehabilitación). **Es donde cabe el indicador agregado por jurisdicción** sin construir nada nuevo. |
| [openemr/openemr](https://github.com/openemr/openemr) | **agenda y episodio** | `LICENSE` **35.147 B** · **GPL-3.0** · md5raw `d32239bcb673` · ⚠️ **`package.json` dice `"GNU GPL"` y `composer.json` dice `"GPL-3.0-or-later"`: DOS manifiestos, DOS grafías de la misma licencia en UN repo** | 5.683★ / 3.171f | **2026-12-09** | El EMR abierto más implantado, **vivo**. Tiene agenda; **no tiene reloj RTT ni umbral por prioridad.** ⚠️ **Copyleft: para un entregable propietario, sólo como sistema externo con el que se integra.** |
| [openmrs/openmrs-core](https://github.com/openmrs/openmrs-core) | **modelo clínico** | badge **NOASSERTION** (aviso propio, ver c20) | 2.020★ / 4.525f | **2026-12-09** | Núcleo clínico vivo y muy forkeado. Igual que OpenEMR: **la lista de espera no es un concepto del modelo.** |
| [HospitalRun/hospitalrun-frontend](https://github.com/HospitalRun/hospitalrun-frontend) | **front de hospital** | `LICENSE` **1.068 B** / 168 w / 21 l · **MIT verbatim** · inv `244c9ed9d8b2` · `package.json`: `"license": "MIT"` **(dos canales concuerdan)** | **6.884★** / 2.218f | **2023-01-09** | 🔴 **TRAMPA MEDIDA: es la plataforma sanitaria MIT MÁS ESTRELLADA de esta tabla —6.884★— Y ESTÁ MUERTA desde enero de 2023.** Casi cuatro años sin empujes. **Las estrellas no caducan y el proyecto sí: nadie debe partir de aquí en 2026, y un censo por estrellas lo pondría primero.** |
| [insightful-algorithms/nhs-rtt-cwt-elt-pipeline](https://github.com/insightful-algorithms/nhs-rtt-cwt-elt-pipeline) | **ingesta del dato** | `LICENSE` **1.078 B** · **MIT verbatim** · inv `244c9ed9d8b2` | 1★ / 0f | 2026-04-14 | Ingesta de **RTT y Cancer Waiting Times** con Airflow + dbt + BigQuery. **El único trozo del plano que no hay que volver a escribir.** |
| [southwest-analytics/devon_rtt_model](https://github.com/southwest-analytics/devon_rtt_model) | **modelo local** | `LICENSE` **1.506 B** · **BSD-3-Clause** · inv `f6c543ca5342` | 2★ / 1f | 2023-12-19 | Modelo RTT de una geografía concreta (Devon). **Vale como referencia de calibración regional; parado.** |

### Las dos piezas de substrato que **no son repositorios**

- 🥇 **La estadística RTT de NHS England.** Es el **único dato abierto, mensual, por *trust* y por
  especialidad de todo el plano en el mundo**, y es lo que explica por qué **33 de los 40 repos del plano
  son análisis de ese dato** (`Trend 107`). ⚠️ **Se publica bajo Open Government Licence v3.0, que EXIGE
  ATRIBUCIÓN, y un entregable construido encima HEREDA ese deber** (`Trend 110`).
- **El cuerpo de reglas RTT de NHS England** (*Recording and reporting referral to treatment waiting times
  for consultant-led elective care*, v5.0, feb. 2025). **Es la única especificación ejecutable de arranque
  y parada de reloj publicada por un regulador en el mundo medido** — arranque por derivación a servicio
  dirigido por consultant o a *interface service*, parada por primer tratamiento definitivo o alta a
  lista de trasplante, parada sin tratamiento por *active monitoring* / rechazo del paciente / retorno a
  primaria, y **anulación por DNA de la primera cita.** 🔴 **NO LA ABRÍ (`G29-1`): el host está en la
  lista negra del entorno** (`Trend 111`). **Pero es gratis, es pública y es el artefacto más reutilizable
  del plano: quien la lea una vez tiene la configuración de nueve de las once jurisdicciones.**

### Lo que NO existe, dicho para que no se busque dos veces

| Lo que se buscó (frase entrecomillada) | Repos |
|---|---|
| `"waiting list validation"` | **0** |
| `"maximum waiting time" health` | **0** |
| `"waiting list" prioritisation health` | **0** |
| `"planned care" waiting list` | **0** |
| `"lista de espera" cirugia` | **0** |

⇒ **CINCO CEROS EXACTOS, y el tercero es el que duele: la priorización de lista de espera —el término que
Australia regula y deja sin estandarizar (`Trend 112`)— no tiene NI UN repositorio en el mundo.**
Para contraste, `"theatre scheduling"` da **24** y `"operating room" scheduling optimization` da **19**:
**el quirófano sí tiene literatura abierta; la cola que lo alimenta, no.** Ahí está el hueco.

## Pase 2026-12-10 (c30) — el substrato de la DENEGACIÓN: **este plano NO tiene hueco de substrato, tiene el substrato permisivo más fuerte que esta KB ha medido** — 1.084★ en MIT para leer el veredicto, y nada permisivo para actuar sobre él

**El substrato de este plano es el formato EDI X12** (el 835 de remesa y el 837 de reclamación), y
**es la primera vez en 30 pases que el substrato de un plano de esta KB no sólo existe sino que es
abundante, permisivo, vivo y con un líder claro.** El hueco está una capa más arriba
(ver `agents/top.md`), y por eso este pase es el inverso exacto de c28.

### Las 11 piezas de substrato, por capa — licencia leída POR BYTES el 2026-12-10

| Pieza | Capa | Licencia verificada por bytes | ★ / forks | `pushed` | Para qué sirve de verdad aquí |
|---|---|---|---|---|---|
| [jf-tech/omniparser](https://github.com/jf-tech/omniparser) | **parser universal** | `LICENSE` **1.070 B** · **MIT verbatim** · inv `244c9ed9d8b2` | 🥇 **1.084★** / 82f | **2026-11-27** | 🥇 **LA PIEZA MÁS FUERTE DEL PLANO Y LA MÁS PERMISIVA.** Parser declarativo de EDI/X12, CSV, JSON, XML y fixed-width a JSON, con esquema. **Lee el 835 sin escribir un parser.** Vivo y MIT verbatim. **Es el punto de partida por defecto de cualquier encargo de este plano.** |
| [kputnam/stupidedi](https://github.com/kputnam/stupidedi) | **X12 completo (Ruby)** | `LICENSE` **1.483 B** · **BSD-3-Clause por BYTES** · inv `cee61006b2d3` · ⚠️ **la cadena `BSD` aparece 0 veces en el fichero** (`Trend 115`) | **294★** / 146f | 2026-09-16 | La implementación X12 más completa del ecosistema Ruby: gramáticas, validación, generación. **Permisiva y madura.** |
| [azoner/pyx12](https://github.com/azoner/pyx12) | **X12 ↔ XML (Python)** | `LICENSE.txt` **1.426 B** · **BSD-2-Clause por BYTES** (sólo 2 cláusulas) · `pyproject.toml`: `license = {text = "BSD"}` · 🔴 **badge GitHub: `NOASSERTION`** | **191★** / 106f | **2026-11-29** | 🥇 **FALSO DEFECTO CORREGIDO:** 191★ que el badge da por no licenciados y que **tienen concesión BSD legible en dos canales.** Validación y traducción X12 ↔ XML, específicamente HIPAA. **Vivo.** |
| [xlate/staedi](https://github.com/xlate/staedi) | **X12/EDIFACT (Java)** | `LICENSE` **11.357 B** · **Apache-2.0**, ***grant* `c3716932c584` / 7.717 car. — IDÉNTICO al ancla** · ⚠️ fichero entero `a049d520f910` ≠ ancla **sólo por `[]`→`{}` DENTRO del apéndice** (`Trend 117`) | **156★** / 45f | **2026-12-07** | Lectura/escritura/validación EDI por streaming con API tipo StAX. **Apache-2.0 limpio y vivo.** 🥇 **Y es el caso que valida el `T231` de `financial`: por hash del fichero entero lo habría publicado como ALTERADO, y es lawful.** |
| [BerryWorksSoftware/edireader](https://github.com/BerryWorksSoftware/edireader) | **X12/EDIFACT (Java)** | badge **GPL-3.0** (no leído por bytes en este pase) | 142★ / — | 2026-10-14 | Parser EDI maduro. ⚠️ **COPYLEFT: para un entregable propietario, sólo como sistema externo.** |
| [imsweb/x12-parser](https://github.com/imsweb/x12-parser) | **X12 (Java)** | `LICENSE` **1.577 B** · **BSD-3-Clause por BYTES** · inv `3a4f4b6ea50f` · 🔴 **badge GitHub: `NOASSERTION`** | 99★ / 45f | **2026-11-24** | 🥇 **SEGUNDO FALSO DEFECTO CORREGIDO EN ESTE PASE.** Parser X12 de un contratista de registros de cáncer (IMS). **Permisivo y vivo.** |
| [tastypackets/x12-parser](https://github.com/tastypackets/x12-parser) | **X12 (Node)** | `LICENSE` **1.071 B** · **MIT verbatim** · inv `244c9ed9d8b2` · `package.json` concuerda | 63★ / 12f | **2026-12-05** | Parser X12 en JS, **dos canales de licencia concordantes**, empujado esta semana. |
| [albmarin/badX12](https://github.com/albmarin/badX12) | **X12 (Python)** | `LICENSE` **1.074 B** · **MIT verbatim** · inv `244c9ed9d8b2` · `pyproject.toml` concuerda | 60★ / 29f | 2026-04-13 | Parser X12 a JSON/XML en Python puro. **MIT en dos canales.** |
| [owgreen-dev/x12sdk](https://github.com/owgreen-dev/x12sdk) | **SDK X12 + sintéticos** | `LICENSE` **11.357 B** · **Apache-2.0**, *grant* **`c3716932c584`** · `pyproject.toml`: `Apache-2.0` | 5★ / 1f | **2026-12-09** | SDK X12 con generación de datos **sintéticos**. **Empujado ayer.** 🟢 **Permite trabajar el plano SIN PHI.** |
| [jinger89/era](https://github.com/jinger89/era) | **835 específico** | `LICENSE` **1.065 B** · **MIT verbatim** · inv `244c9ed9d8b2` · `package.json`: `"MIT"` | 7★ / 1f | 2025-05-20 | Parser de **ERA (835) específico**, no genérico. **Más corto el camino que con un parser universal.** ⚠️ Parado desde mayo de 2025. |
| [diasks2/era_835_parser](https://github.com/diasks2/era_835_parser) | **835 específico** | `LICENSE.txt` **1.080 B** · **MIT verbatim con TÍTULO ANTIGUO** · inv **`dfc9fee713cb`** / 877 car. (`Trend 116`) | 3★ / 3f | 2026-09-30 | Parser 835 en Ruby. 🥇 **Define, junto a `tiss-ruby`, el SEGUNDO INVARIANTE MIT de esta flota: `The MIT License (MIT)` = +8 caracteres exactos sobre el canónico.** |

### Las dos piezas de contexto obligado, ya fichadas por esta KB y re-medidas hoy

| Pieza | Licencia por bytes | ★ / forks | `pushed` | Papel en este plano |
|---|---|---|---|---|
| [hapifhir/hapi-fhir](https://github.com/hapifhir/hapi-fhir) | `LICENSE.txt` **11.357 B** · **Apache-2.0** · *grant* **`c3716932c584`** · entero `ddacef491153` **(reproduzco el ancla de `financial` al dígito)** | **2.466★** / 1.526f | **2026-12-10** | **La capa de MENSAJE, y es enorme.** `FHIR` como término da **18.412 repos** frente a los 24 de `"X12 835"`. ⇒ **El transporte clínico está resuelto; el veredicto económico, no.** Es el objetivo de CMS-0057-F (FHIR R4 en la frontera de la API). |
| [openemr/openemr](https://github.com/openemr/openemr) | badge **GPL-3.0** (c29 lo leyó: `LICENSE` 35.147 B) | **5.683★** / 3.174f | **2026-12-10** | **El único sistema abierto con facturación X12 837P/835 NATIVA y certificación ONC.** ⚠️ **COPYLEFT.** ⇒ **Es el banco de pruebas del plano, no el entregable.** |

### El substrato de datos sintéticos, que es lo que permite trabajar este plano sin PHI

| Pieza | Licencia por bytes | ★ | `pushed` | Nota |
|---|---|---|---|---|
| [tuva-health/synthetic-data-generator](https://github.com/tuva-health/synthetic-data-generator) | `LICENSE` **11.358 B** · **Apache-2.0** · *grant* `c3716932c584` · `pyproject.toml`: `Apache-2.0` | 1★ / 0f | 2026-08-30 | Generador de reclamaciones sintéticas del proyecto Tuva. **Apache limpio.** |
| [focuscarellc/visera-synthetic-835-examples](https://github.com/focuscarellc/visera-synthetic-835-examples) | `LICENSE` **1.071 B** · **MIT verbatim** · inv `244c9ed9d8b2` | 0★ / 0f | 2026-11-13 | 🟢 **Ejemplos de 835 SINTÉTICOS en MIT.** **Es el fichero de entrada de `P110`: cero estrellas y exactamente lo que hace falta para correr el patrón sin paciente.** |
| [dustinevan/x12-835-parity-validator](https://github.com/dustinevan/x12-835-parity-validator) | `LICENSE` **6.505 B** · **CC0-1.0** | 0★ / 0f | **2026-12-01** | Validador de paridad de 835. **CC0 = dominio público, el grado más permisivo posible.** |
| [dustinevan/medica-tools](https://github.com/dustinevan/medica-tools) | `LICENSE` **11.358 B** · **Apache-2.0** · *grant* `c3716932c584` | 0★ / 0f | 2026-09-23 | Utillaje del mismo autor. Apache limpio. |

⇒ **13 piezas permisivas verificadas por bytes para LEER, VALIDAR y GENERAR el artefacto del
veredicto. Ni una sola permisiva, viva y con tracción para ACTUAR sobre él.** Ése es el plano.

---

## Pase 2026-12-11 (c31) — el substrato de la RETINOPATÍA DIABÉTICA: **8.506 repos y sólo SIETE piezas entregables a un cliente** — porque el valor está en los PESOS y los pesos de este plano son NO COMERCIALES

Este plano tiene el corpus más grande que esta KB ha medido (**8.506** repos, `Trend 126`) y la
proporción adoptable más baja. La razón no es la calidad: es que **la licencia se parte en tres capas
y la del medio —los pesos— es no comercial** (`Trend 127`). Todo lo de abajo está verificado por
`git ls-remote` y leído **por bytes** desde `raw.githubusercontent.com/<slug>/HEAD/<fichero>`.

### 🟢 Entregable a cliente — las 7 piezas permisivas, verificadas por bytes

| Repo | Licencia por bytes | ★ | `pushed` | Para qué sirve | Región |
|---|---|---|---|---|---|
| [uni-medical/Project-Imaging-X](https://github.com/uni-medical/Project-Imaging-X) | `LICENSE` **1.081 B** · **MIT** · `b89418277611` | 503★ | 2026-10-15 | La pieza con más tracción de todo el campo oftalmológico permisivo; utillaje de imagen médica general | Global |
| [rmaphoh/AutoMorph](https://github.com/rmaphoh/AutoMorph) | `LICENSE` **11.357 B** · **Apache-2.0** · `c71d239df917` · *eotc=1* | — | — | **Cuantificación morfológica retiniana de extremo a extremo** (calidad de imagen → segmentación → métricas vasculares). 🥇 **Del MISMO autor que RETFound y con licencia OPUESTA: lo que no puedes vender es el modelo, no el pipeline.** | EMEA |
| [HUANGLIZI/VisionUnite](https://github.com/HUANGLIZI/VisionUnite) | `LICENSE` **1.065 B** · **MIT** · `3e7f8b39bd72` | 63★ | 2026-07-03 | Modelo visión-lenguaje oftalmológico con capacidad conversacional | APAC |
| [j-morano/rrwnet](https://github.com/j-morano/rrwnet) | `LICENSE` **1.069 B** · **MIT** · `0e04ee50d07a` | 54★ | 2026-08-05 | Segmentación arteria/vena con corrección recursiva de refinamiento | EMEA |
| [yukkai/UrFound](https://github.com/yukkai/UrFound) | `LICENSE` **1.063 B** · **MIT** · `66f4d51c8767` | 27★ | 2025-12-28 | 🥇 **El ÚNICO modelo fundacional retiniano con licencia permisiva de todo el campo** (ver tabla de abajo) | APAC |
| [pharmaverse/admiralophtha](https://github.com/pharmaverse/admiralophtha) | `LICENSE.md` **10.467 B** · **Apache-2.0** · `26bd623fc4cd` · *eotc=1* | 22★ | 2026-12-09 | ADaM/CDISC para ensayos clínicos oftalmológicos; la capa de datos regulatoria del plano. 🔵 **Duodécima longitud Apache distinta de la flota** | Global |
| [mpairwe7/OptiscanAI](https://github.com/mpairwe7/OptiscanAI) | `LICENSE` **11.357 B** · **Apache-2.0** · `c71d239df917` | 1★ | 2026-11-21 | Cribado retiniano con ingesta **DICOM** y despliegue offline; nacido para Uganda, con facturación MTN MoMo | EMEA |

**7 filas, todas verificadas, ninguna de relleno.** Si una celda no se pudo medir, no se escribió:
`AutoMorph` no trae `★`/`pushed` porque su consulta de metadatos no los devolvió en esta corrida, y
**eso se dice en lugar de inventarlo** (es el defecto de canal de metadatos que esta KB documentó).

### 🔴 La capa de corrección — NO entregable, por mucho que sea la pieza estrella

| Repo | Licencia REAL leída por bytes | ★ | Por qué NO |
|---|---|---|---|
| [rmaphoh/RETFound_MAE](https://github.com/rmaphoh/RETFound_MAE) | **CC BY-NC 4.0** · 19.338 B · `517acfe79046` | — | 🔴 **El modelo fundacional retiniano de referencia (Nature 2023, Moorfields/UCL) PROHÍBE EL USO COMERCIAL.** Es la primera pieza que elegiría cualquiera y es inentregable |
| [openmedlab/RETFound_MAE](https://github.com/openmedlab/RETFound_MAE) | **CC BY-NC 4.0** · 19.338 B · `517acfe79046` (fichero **idéntico**) | 126★ | Mismo caso; el *fork* NO diverge. Badge `NOASSERTION` |
| [j-morano/MIRAGE](https://github.com/j-morano/MIRAGE) | **CC BY-NC 4.0** · 19.347 B · `41003d4a7474` | 59★ | 🔴 No comercial. Badge `NOASSERTION`. **Mismo autor que `rrwnet` (MIT): un autor, dos licencias opuestas según la capa** |
| [justinengelmann/RETFound_Green](https://github.com/justinengelmann/RETFound_Green) | 🔴 **Licencia PROPIA: «Justin's Custom Non-Commercial Research Licence (CNCRL)»** · 1.527 B · `4c048644d584` | — | Prohíbe explícitamente el uso por *Commercial Entity* y por *Industry-Involved Project*, **incluyendo proyectos donde una empresa sólo aporta personal o puede revisar resultados** — es decir, prohíbe el modelo de trabajo de un *studio* |
| [Eyened/retinalysis-vascx](https://github.com/Eyened/retinalysis-vascx) | **PolyForm Noncommercial 1.0.0** (Erasmus MC) · 4.623 B · `a8c69419f1ee` | 18★ | 🔴 No comercial. Badge `NOASSERTION` |
| [sStonemason/RET-CLIP](https://github.com/sStonemason/RET-CLIP) | 🔴 **SIN FICHERO DE LICENCIA** (4 rutas, 404) | 74★ | Sin concesión = todos los derechos reservados. Es el 2.º modelo fundacional por estrellas |
| [chehx/DGDR](https://github.com/chehx/DGDR) | 🔴 **SIN FICHERO DE LICENCIA** (4 rutas, 404) | 55★ | Uno de los dos únicos repos vivos con ≥50★ del corpus, y no se puede usar |

📌 **El campo de modelos fundacionales retinianos tiene 38 repos y UNO SOLO permisivo y vivo
(`UrFound`, 27★).** Censo: de los 15 primeros por estrellas, **7 `NOASSERTION` o `NONE`, 4 MIT
—y tres de esos cuatro MIT están por debajo de 3★—**. ⇒ **La pieza técnicamente mejor del plano y la
pieza legalmente usable NO son la misma, y la distancia entre ellas es de 126★ a 27★.**

### El substrato de DATOS — tercera capa de la compuerta, y la que nadie mira

| Dataset | Licencia del REPO | Licencia de los DATOS | Nota |
|---|---|---|---|
| [nkicsl/DDR-dataset](https://github.com/nkicsl/DDR-dataset) | **MIT** · 1.063 B · `af96932cf82f` | igual | 🟢 **13.673 imágenes. La opción más limpia del plano.** 135★, vivo (`2026-09-28`) |
| [luisnakayama/mBRSET](https://github.com/luisnakayama/mBRSET) | **MIT** · 1.070 B · `5a5f6e973c42` | 🟡 **PhysioNet Credentialed Health Data License 1.5.0** | 🥇 **Dataset retiniano BRASILEÑO, capturado con smartphone.** El `LICENSE` MIT cubre **el código, no las imágenes**: éstas exigen registro, formación en sujetos humanos y DUA firmada |
| BRSET (PhysioNet `brazilian-ophthalmological/1.0.2`) | — | 🟡 **Credentialed 1.5.0** (el *paper* dice **CC BY 4.0** — ⚠️ conflicto sin resolver) | Dataset oftalmológico multietiqueta brasileño. **La página de PhysioNet manda sobre el paper** |
| [deepdrdoc/DeepDRiD](https://github.com/deepdrdoc/DeepDRiD) | **CC BY-SA 4.0** · 20.139 B · `87a816969906` | igual | 🔴 **ShareAlike: vírica en los derivados.** Un modelo entrenado aquí puede arrastrar la obligación |

📌 **`mBRSET` es la razón por la que la compuerta necesita una tercera pasada: su `LICENSE` dice MIT,
es MIT de verdad, y las imágenes NO son MIT.** Un `grep` del `LICENSE` del repo da una respuesta
correcta a la pregunta equivocada.

⇒ **Resumen del substrato: 7 piezas entregables, 7 piezas estrella inentregables, 1 dataset
limpio, y 8.506 repos de los que el 40 % nació este año sin que ninguno pase de 50★.**
## Pase 2026-12-11 (c32) — el substrato de la FARMACOVIGILANCIA: **la institución que opera la base mundial publica en Apache-2.0, y tiene 3★** — más la prueba de que una corrección publicada en `c29` no se aplicó (ni por mí)

El substrato de este plano es **real, permisivo y diminuto**. No hay hueco de substrato: hay
substrato sin adopción. Y la pieza institucional más importante del plano **no se detecta con el
probador de licencias que esta flota ha venido usando** (`Trend 133`).

### Repos fundacionales verificados — los seis, con licencia leída por bytes

Seis filas reales, `git ls-remote --exit-code` rc=0 en las seis, licencia leída desde
`raw.githubusercontent.com`. **Mínimo de cinco cumplido con piezas reales, sin relleno.**

| Repo | Licencia (verificada por bytes) | ★ | Rama | Para qué sirve en este plano |
|---|---|---|---|---|
| [Uppsala-Monitoring-Centre/vigiTwin](https://github.com/Uppsala-Monitoring-Centre/vigiTwin) | **Apache-2.0** · 11.358 B raw → canónico **9.984 B / `2fe6060f4405`** (byte-idéntico a `apache.org`) | 3★ | `main` | **adjudicación de duplicados** de notificaciones de acontecimientos adversos + el marco de evaluación con que se mide. La deduplicación es el primer coste real de un departamento de seguridad |
| [Uppsala-Monitoring-Centre/sweep-omop-etl](https://github.com/Uppsala-Monitoring-Centre/sweep-omop-etl) | **Apache-2.0** · 11.304 B raw → **9.963 B / `44959c7aa814`**, colapsado **`efc42672d5e2` ✅** ⇒ *concesión verbatim, re-indentada* (`Trend 132`) | 3★ | `main` | ETL de registros nacionales suecos (Socialstyrelsen, SCB) a **OMOP CDM**: el puente entre registro público y modelo común |
| [Uppsala-Monitoring-Centre/phpid_granularity_script](https://github.com/Uppsala-Monitoring-Centre/phpid_granularity_script) | **MIT** · 1.060 B raw → **1.020 B / `fe2a9817987f`** (invariante) | 1★ | `main` | granularidad de los **PhPID** (identificador global de producto farmacéutico) de la UMC |
| [UtkaarshS/e2br3](https://github.com/UtkaarshS/e2br3) | **Apache-2.0** · 11.325 B raw → canónico **9.984 B / `2fe6060f4405`** | 0★ | `main` | parser **ICH E2B(R3)**: lee ICSR XML a modelos tipados, JSON/CSV, CLI y validación XSD. ⚠️ alfa y **sin escritura de R3** en 0.1 |
| [devopam/icsrmaker](https://github.com/devopam/icsrmaker) | **Apache-2.0** · 11.357 B raw → canónico **9.984 B / `2fe6060f4405`** | 0★ | `main` | el lado que a `e2br3` le falta: **generación** del sobre ICSR |
| [Shakesbeery/vigipy](https://github.com/Shakesbeery/vigipy) | **MIT** · 1.068 B raw → **1.020 B / `fe2a9817987f`** | 20★ | `master` | **desproporcionalidad**: PRR, ROR, BCPNN, MGPS. La matemática de la detección de señal, en MIT. Push 2026-10-21 (vivo) |

### 🔴🔴 El hallazgo de substrato del pase: `DESCRIPTION` es un canal de concesión, y nadie lo lee

`WangLabCSU/faers` es el **segundo repo más estrellado del plano (56★)**, está vivo (push
2026-11-12), y su badge en GitHub es **`NOASSERTION`**. Su `LICENSE` son **43 bytes**:

```
YEAR: 2023
COPYRIGHT HOLDER: faers authors
```

No hay concesión ahí. La concesión está en `DESCRIPTION`:

```
Package: faers
Title: R interface for FDA Adverse Event Reporting System
License: MIT + file LICENSE
```

**Es MIT.** Y el probador de licencias de esta flota —siete rutas: `LICENSE`, `LICENSE.md`,
`LICENSE.txt`, `license`, `COPYING`, `LICENCE`, `LICENSE-MIT`— **no incluye `DESCRIPTION`**, así que
devuelve «43 bytes sin texto de concesión» y la pieza se descarta.

Lo medí sobre 7 repos R del plano (de 64 que hay), y el resultado es peor que un caso aislado:

| Repo R | Badge GitHub | `LICENSE` | `DESCRIPTION: License:` | Veredicto |
|---|---|---|---|---|
| `WangLabCSU/faers` | `NOASSERTION` | **43 B (stub)** | `MIT + file LICENSE` | 🟢 **es MIT** |
| `Uppsala-Monitoring-Centre/PVgravID` | `NOASSERTION` | **46 B (stub)** | `MIT + file LICENSE` | 🟢 **es MIT** |
| `cran/PhViD` | `NONE` | **no existe** | `GPL-2` | 🔴 copyleft |
| `ngiangre/kidsides` | `NONE` | **no existe** | `CC BY 4.0` | ⚠️ licencia de datos sobre código |
| `pharmacologie-caen/vigicaen` | `NOASSERTION` | **no existe** | `CeCILL-2.1` | 🔴 copyleft francés |
| `waseem-medhat/openfda-ror` | `NONE` | no existe | — (no es paquete R) | 🔴 sin concesión real |
| `sid190/pharmacovigilance` | `NONE` | no existe | — (no es paquete R) | 🔴 sin concesión real |

📌 **4 de 7 declaran una licencia que el probador no ve**, y **2 de esos 4 son MIT adoptable**, uno de
ellos de la propia UMC. ⇒ **En R, `DESCRIPTION` ES el fichero de licencia.**

⚠️ **Y la atribución honesta: esto NO es nuevo en esta KB.** `c29` ya lo publicó como `Trend 103` y
`Trend 105`, con diez falsos negativos medidos y la instrucción de añadir el canal del manifiesto a
la sonda **en las doce KBs**. Lo de arriba es **confirmación independiente en otro plano**; lo
verdaderamente nuevo —y peor— es que **la sonda que traje a este pase seguía sin el canal**
(`Trend 133`). `P124` publica el probador ya corregido, con las constantes al lado, para que no haya
que reconstruirlo otra vez.

⚠️ **Y un `NOASSERTION` nuevo para el registro: `CeCILL-2.1`** (licencia nacional francesa,
copyleft, compatible con GPL pero **no permisiva**) en `pharmacologie-caen/vigicaen`, el toolbox R de
análisis de VigiBase. El detector no la conoce; el equipo jurídico sí debería.

### Huecos de substrato que declaro, en vez de callarlos

- 🔴 **`G32-6` — `Uppsala-Monitoring-Centre/WHO-UMC-IDMP-Service` no tiene fichero de licencia** (7
  rutas, 404), con push de **2026-12-09**. Es la guía FHIR de los identificadores globales de
  medicamento y sustancia (PhPID/GSID) de la institución del programa de la OMS. **Sin concesión no
  se puede construir encima, y es la pieza de identificación que todo lo demás necesita.**
- 🔴 El techo del plano, [KarelDO/BioDEX](https://github.com/KarelDO/BioDEX) (69★, **MIT**, 1.075 B
  → `fe2a9817987f`), lleva **sin push desde 2024-01-29**. La mejor licencia del plano está parada.
- ⚠️ `UtkaarshS/e2br3` **lee** R3 pero no lo **escribe** (declarado por su propio README en 0.1), y
  `devopam/icsrmaker` lo escribe pero tiene 0★. **La pareja funciona; ninguna de las dos mitades
  tiene usuarios.**

## Pase 2026-12-12 (c33) — el substrato de la **IDENTIFICACIÓN ÚNICA DE DISPOSITIVOS**: **la capa que LEE los registros existe y es permisiva; la que ESCRIBE en ellos no existe, y no por falta de código**

**Censo del plano, medido no supuesto.** 20 repos realmente sobre el plano, licencia leída por
bytes desde `raw.githubusercontent.com`, liveza por `git ls-remote`:

| Métrica del censo (N = 20) | Valor |
|---|---|
| **Permisivos verificados POR BYTES** (MIT ×7, Apache-2.0 ×1) | **8 — 40,0 %** |
| **SIN FICHERO DE LICENCIA** (8 rutas + 7 manifiestos sondeados) | **7 — 35,0 %** |
| Declaradamente NO permisivos (PolyForm-NC ×2, GPL-3.0 ×2, GPL-2.0 ×1) | **5 — 25,0 %** |

⇒ 📌 **Tercera industria consecutiva que refuta «el open source es permisivo por defecto»:
`financial` midió **45,0 %**, el plano de identidad de esta KB **29 %**, y UDI **40,0 %**. Sellé
`33-P4` = 55 % ± 13 pp y fallé por **2,0 pp** por debajo de la banda.** El fallo es útil: un acierto
en 42 % habría confirmado una creencia falsa.
⚠️ **Y la cifra es «de la población visible por búsqueda»** (`financial` `T257`), que en este pase
es más grave que nunca porque **`search/repositories` es ya el único canal de metadatos que queda**
(`Trend 143`).

### Piezas fundacionales del plano, por capa

| Capa | Repo | Licencia (bytes) | ★ | Rama | Push | Por qué es fundacional |
|---|---|---|---|---|---|---|
| **Carrier / sintaxis UDI** | [gs1/gs1-syntax-engine](https://github.com/gs1/gs1-syntax-engine) | **Apache-2.0** 10.173 B → colapsado `efc42672d5e2` | 54 | `main` | — | **Es del propio GS1**: la validación de referencia del identificador que la ley obliga a emitir |
| Carrier en Go, sin dependencias | [galenzo17/gs1-go](https://github.com/galenzo17/gs1-go) | **MIT** | 2 | — | — | Cabe en un *sidecar*; ya en esta KB |
| Resolutor de GS1 Digital Link | [gs1/GS1_DigitalLink_Resolver_CE](https://github.com/gs1/GS1_DigitalLink_Resolver_CE) | **Apache-2.0** 11.357 B | 66 | 🔴 **`master`** | 2026-11-02 | Comunidad oficial. ⚠️ **`main` NO EXISTE: ver la trampa de rama en `Trend 143`** |
| **Lectura de EUDAMED** | [Widaeus/eudamed-toolkit](https://github.com/Widaeus/eudamed-toolkit) | **MIT** 1.070 B → `fe2a9817987f` | 0 | `main` | 2026-08-19 | ✅ **La base limpia del plano europeo** |
| Documentación de la API de EUDAMED | [openregulatory/eudamed-api](https://github.com/openregulatory/eudamed-api) | 🔴 **ninguna** | 20 | `master` | 2025-04-26 | El más estrellado y **sin concesión**: documentación, no dependencia |
| Auditoría comunitaria de EUDAMED | [openregulatory/eudamed-audit](https://github.com/openregulatory/eudamed-audit) | 🔴 **ninguna** | 4 | `master` | 2024-11-07 | Útil como fuente de huecos del propio registro |
| **Lectura de GUDID** | [MedicalMundi/php-access-gudid-consumer](https://github.com/MedicalMundi/php-access-gudid-consumer) | **MIT** 1.069 B → `fe2a9817987f` | 2 | `main` | 2024-03-05 | La pieza GUDID mejor licenciada |
| Datos GUDID empaquetados | [ikmdev/gudid-data](https://github.com/ikmdev/gudid-data) | **Apache-2.0** 11.357 B → `efc42672d5e2` | 0 | `main` | 2026-06-28 | Substrato de datos con concesión limpia |
| **Mensajería AS4 (transporte UE)** | [phax/phase4](https://github.com/phax/phase4) | **Apache-2.0** 10.173 B → `efc42672d5e2` | **247** | `master` | 2026-12-11 | El repo más grande que la consulta devuelve, y **NO es del plano**: es AS4 genérico. Ver la nota de frontera |
| **Ontología del registro** | [shd8/eudamed-onto](https://github.com/shd8/eudamed-onto) · [mariaisabelsoler/eudamed-mdr-ivdr-ontology](https://github.com/mariaisabelsoler/eudamed-mdr-ivdr-ontology) | 🔴 ninguna | 0 | `main` | 2026 | Dos intentos independientes de ontologizar MDR/IVDR: señal de que el modelo de datos duele |

🔴 **NOTA DE FRONTERA, y la declaro porque es donde se esconde el razonamiento motivado.** Sellé
`33-P3` = «el techo de estrellas de la capa de REGISTRO es ≤ 60★». **Con frontera estricta
(artefactos de registro UDI) el techo es 20★ → ACIERTO. Incluyendo todo lo que la consulta devuelve,
`phax/phase4` tiene 247★ → FALLO.** Doy las dos lecturas en vez de elegir la que me conviene:
`phase4` es un cliente/servidor **AS4** de propósito general que aparece porque EUDAMED usa AS4 para
intercambio, no porque trate de UDI. ⇒ 📌 **Un «techo de estrellas» no está definido hasta que la
frontera del plano lo está, y la frontera es exactamente donde cabe hacer trampa.**

### El hueco de substrato, que es el hallazgo negativo del pase

**Las 20 piezas LEEN. Ninguna ESCRIBE.** Búsqueda, extracción, conversión a XML, ontologías,
vigilancia — todo del lado de la consulta. **Cero agentes de presentación.** La causa medida es que
la API pública de EUDAMED, según el README de `eudamed-mcp`, *«no tiene operaciones de escritura y
no requiere autenticación»*. ⇒ **El hueco no es de código: es de CANAL.** Mientras no se mida un
canal de escritura autenticado (`G33-7`, **nominado**), **ningún agente puede cerrar el bucle**, y
prometerlo en una propuesta sería prometer lo que no está verificado.


## Pase 2026-12-12 (c34) — el substrato del **ACCESO DEL PACIENTE A SU HISTORIAL**: **la cuota permisiva más alta que esta flota ha medido (79,3 %) — y la cifra NO es propiedad del plano, es propiedad de mis seis consultas**

**Censo del plano, medido y no supuesto.** 29 repos on-plano, liveza por `git ls-remote --exit-code`
(**29/29 ALIVE**), licencia leída **por bytes** desde `raw.githubusercontent.com` sobre **21 rutas ×
3 ramas** (con `LICENCE` británica añadida este pase, `Trend 153`):

| Métrica del censo (N = 29) | Valor |
|---|---|
| **Permisivos verificados POR BYTES** (MIT ×14, Apache-2.0 ×8, CC0-1.0 ×1) | **23 — 79,3 %** |
| Declaradamente NO permisivos (GPL-3.0 ×4, AGPL-3.0 ×2) | **6 — 20,7 %** |
| **SIN FICHERO DE LICENCIA** (21 rutas × 3 ramas sondeadas) | **3** (`ignite-endpoints` 27★, `fhir-ipa`, `PrivacyExport`) |
| De los permisivos, **con 0★** | **9** |

🔴🔴 **AVISO METODOLÓGICO QUE VA ANTES DE LA CIFRA, Y SIN ÉL LA CIFRA NO ES COMPARABLE (`G34-8`):**
el 79,3 % es la cuota permisiva **entre los repos on-plano que emergieron de 6 consultas nombradas,
ordenadas por estrellas, top-20 cada una**. **No es una muestra aleatoria del plano**, y yo perseguí
activamente los permisivos. `financial` midió 45,0 %, el plano de identidad de esta KB 29 % y UDI
(`c33`) 40,0 % — **con funciones de selección distintas.** Publico la función porque `legal`
`3038-R2` tiene razón: la cifra sola no vale nada.

### 🥇🥇🥇 La pieza que hay que clonar primero, y el plazo que la hace urgente

| Repo | Licencia por bytes | ★ | Rama | Push | LOC | Qué trae dentro | Veredicto |
|---|---|---|---|---|---|---|---|
| [wso2/reference-implementation-cms0057f](https://github.com/wso2/reference-implementation-cms0057f) | ✅ **Apache-2.0** — 11.356 B | **20** | `main` | 2026-10-27 | **37.107** (578 ficheros) | `bulk-export-client`, `cds-service`, `rule-engine`, `fhir-service`, `file-service`, `fhir-questionnaire-generation-pipeline`, `demo-backends` | 🥇 **EL ACTIVO DEL PASE.** Implementación de referencia de **todas** las provisiones de CMS-0057-F, de un vendor serio, Apache-2.0. **15 ficheros mencionan el deber: es implementación, no andamio** |

**Por qué ahora:** el cumplimiento general de CMS-0057-F es **2027-01-01**, a **19 días de este
pase**. ⚠️ Fecha **secundaria** y con variantes por tipo de pagador (`G34-3`).

### El substrato por capas, con licencia leída por bytes

**Capa 1 — exportación masiva (el mecanismo con el que se cumple el deber-artefacto)**

| Repo | Licencia por bytes | ★ | Rama | Push | Nota |
|---|---|---|---|---|---|
| [smart-on-fhir/fhir-bulk-data-docs](https://github.com/smart-on-fhir/fhir-bulk-data-docs) | 🔴 **sin fichero de licencia** | **79** | `master` | 2021-01-13 | 🔴 **El techo de la capa es la ESPECIFICACIÓN, sin licencia y dormida desde 2021.** No vendorizable |
| [smart-on-fhir/bulk-data-implementations](https://github.com/smart-on-fhir/bulk-data-implementations) | ✅ **Apache-2.0** — 11.356 B | 18 | `master` | 2026-08-03 | ✅ El índice oficial de clientes Bulk FHIR. Punto de partida |
| [aehrc/fhir-bulk-java](https://github.com/aehrc/fhir-bulk-java) | ✅ **Apache-2.0** — **9.155 B** | 6 | `main` | 2026-07-30 | ✅ Cliente Java de Bulk Data Export, del CSIRO australiano. ⚠️ **9.155 B: Apache recortado, no canónico** (`Trend 152`) |
| [trifork/hapi-fhir-export-client](https://github.com/trifork/hapi-fhir-export-client) | ✅ **MIT** — 1.063 B | 1 | `main` | 2026-11-16 | ✅ Exportación masiva sobre HAPI FHIR |

**Capa 2 — el agregador personal (lo que el paciente usa de verdad)**

| Repo | Licencia por bytes | ★ | Rama | Push | Veredicto |
|---|---|---|---|---|---|
| [cfu288/mere-medical](https://github.com/cfu288/mere-medical) | ✅ **MIT** — 1.061 B | **329** | `main` | **2026-12-12** | 🥇 **EL ÚNICO AGREGADOR PERSONAL VENDORIZABLE.** Agrega portales de pacientes por FHIR. ⚠️ **Su `LICENSE` NO contiene la cadena «MIT License»** y ciega a todo clasificador de título (`Trend 153`) |
| [fastenhealth/fasten-onprem](https://github.com/fastenhealth/fasten-onprem) | 🔴 **GPL-3.0** — 34.958 B (`LICENSE.md`) | **2.795** | `main` | **2026-02-13** | ⛔ **El techo del plano, y es copyleft Y lleva DIEZ MESES sin un commit** (`Trend 150`) |
| [LifeValue/HealthWallet.me](https://github.com/LifeValue/HealthWallet.me) | 🔴 **GPL-3.0** — 34.034 B | 76 | **`master`** | 2026-11-21 | ⛔ No vendorizable. Flutter, offline-first |
| [jwilleke/yourphr](https://github.com/jwilleke/yourphr) | 🔴 **GPL-3.0** — 34.958 B | 26 | `main` | 2026-12-12 | ⛔ No vendorizable. Importa *bundles* FHIR exportados; **visor, no agregador** |
| [nellcorp/medsource](https://github.com/nellcorp/medsource) | 🔴 **GPL-3.0** — 34.958 B | — | `main` | — | ⛔ No vendorizable |

⇒ 📌 **4 de 5 agregadores personales son GPL. La capa que toca el dato del paciente deriva a copyleft
de forma sistemática**, igual que la capa vertical de `c33` (`Trend 146`).

**Capa 3 — el esquema obligatorio (USCDI / US Core) y la conversión**

| Repo | Licencia por bytes | ★ | Push | Nota |
|---|---|---|---|---|
| [alvinhenrick/ccda2fhir](https://github.com/alvinhenrick/ccda2fhir) | ✅ **MIT** — 1.069 B | 1 | **2026-12-12** | ✅ Conversor C-CDA → FHIR R4 en **Rust**, US Core 6.1 / **USCDI v1 y v3**. Empujado hoy |
| [argonautproject/USCDIV7](https://github.com/argonautproject/USCDIV7) | ✅ **MIT** — 1.065 B | 0 | 2026-10-19 | ✅ Diseño de US Core V10 para los elementos de **USCDI V7**. Es el borde del esquema |
| [Healthedata1/USCDI5-Sandbox](https://github.com/Healthedata1/USCDI5-Sandbox) | ✅ **MIT** — 1.065 B | 1 | 2024-11-19 | ✅ IG de pruebas para perfiles USCDI5 |
| [TerminologyHub/open-termhub](https://github.com/TerminologyHub/open-termhub) | ✅ **Apache-2.0** — 11.356 B (`LICENSE.txt`) | 2 | 2026-12-10 | ✅ Servicio de terminología FHIR en un contenedor. **Cubre el «tercer nivel» que `c32` midió** |
| [onc-healthit/ccda-uscdi-certification-testdata](https://github.com/onc-healthit/ccda-uscdi-certification-testdata) | 🔴 **sin licencia** | 2 | 2026-08-28 | ⚠️ Datos de prueba de certificación, **del propio ONC** — y sin licencia |

**Capa 4 — integración y plataforma**

| Repo | Licencia por bytes | ★ | Push | Nota |
|---|---|---|---|---|
| [BioDream-LLC/perfuse](https://github.com/BioDream-LLC/perfuse) | ✅ **Apache-2.0** — 11.357 B | 3 | 2026-12-04 | ✅ Motor de integración sanitaria: HL7 v2, FHIR, DICOM **y X12**. El X12 es lo raro y lo que hace falta aquí |
| [SmartHealthNetwork/shn-sdk](https://github.com/SmartHealthNetwork/shn-sdk) | ✅ **Apache-2.0** — 11.349 B | 2 | 2026-12-06 | ✅ SDK y CLI en **Go** para elegibilidad |
| [node-on-fhir/node-on-fhir-v2](https://github.com/node-on-fhir/node-on-fhir-v2) | 🔴 **AGPL-3.0** — 31.678 B (`LICENSE.md`) | **90** | 2024-12-03 | ⛔ **El techo de la consulta `USCDI` y es AGPL.** Stack para apps «MACRA y 21st Century Cures compliant» |
| [msampath/cms-0057-sandbox](https://github.com/msampath/cms-0057-sandbox) | 🔴 **AGPL-3.0** — 34.522 B | 1 | 2026-12-03 | ⛔ Demo end-to-end de CMS-0057 con datos públicos de BCBS IL |

**Capa 5 — el dato sobre el incumplimiento (inusual y vendible)**

| Repo | Licencia por bytes | ★ | Push | Nota |
|---|---|---|---|---|
| [fastenhealth/information-blocking-complaints](https://github.com/fastenhealth/information-blocking-complaints) | ✅ **CC0-1.0** — 7.047 B | 7 | 2026-10-22 | 🥇 **Copias públicas de las reclamaciones de *information blocking* presentadas ante el ONC.** Es el único corpus del plano sobre quién NO cumple. **CC0 ⇒ usable sin restricción** |

### ⛔ Lo que parece substrato y no lo es

| Repo | Por qué aparece | Por qué se descarta |
|---|---|---|
| [oracle-samples/ignite-endpoints](https://github.com/oracle-samples/ignite-endpoints) | 27★, el más estrellado de `"patient access" fhir`, de Oracle | 🔴 **Sin fichero de licencia en 21 rutas × 3 ramas** |
| [HL7/fhir-ipa](https://github.com/HL7/fhir-ipa) | 6★, es la *International Patient Access IG* del propio HL7 | 🔴 **Sin fichero de licencia**; rama **`master`** |
| [NationsEmpire/PrivacyExport](https://github.com/NationsEmpire/PrivacyExport) | Exporta los datos personales de un usuario en ZIP «conforme al art. 20» | 🔴 **Sin fichero de licencia**. Genérico, no sanitario |
| [dwp/right-of-access-request](https://github.com/dwp/right-of-access-request) | MIT, organismo público, nombre = la frase jurídica | 🔴 **Plantilla GOV.UK sin rellenar; 0/115 ficheros mencionan el deber** (`Trend 154`) |
| `healthkey-ai/phrame-org` | Una fuente lo describió como «Apache 2.0, OMOP CDM 5.4, FHIR R4» | 🔴 **INADJUDICABLE: handle derivado por mí de una URL de Pages**, `ls-remote` DEAD, `search/repositories` NO-ROW y el host de Pages bloqueado (`G34-6`, `Trend 155`) |

## 2026-12-13 (c35) — las bases del plano del **HUB NACIONAL**: la masa NO está en el hub ni en el conector, está en el estándar que nadie mandató

🥇 **El hallazgo que reordena esta lista.** El tier del **hub mandatado** suma **44 repos / 394★** en
total. Dos repos del **estándar vendor-neutral** —que ningún Estado obligó a nadie a usar— suman
**3.872★**: `hapifhir/hapi-fhir` (2.469★) + `microsoft/fhir-server` (1.403★). Eso es **9,8× todo el
tier del hub** y **4,6× la muestra del tier conector** (846★).

⇒ 📌 **El mandato decide DÓNDE aparece el código; no crea la masa.** Para la studio esto es una
instrucción de presupuesto: **la base se elige por el estándar, nunca por el mandato**, y el mandato
se atiende con un conector escrito a medida (`compose/patterns.md`, `P35-1`).

### Capa 1 — el estándar (aquí va la base del proyecto, siempre)

| Base | Repo | Licencia verificada por bytes | SPDX | ★ | `pushed` | Nota |
|---|---|---|---|---|---|---|
| **El stack FHIR de referencia en Java.** Cliente + servidor + validador | [hapifhir/hapi-fhir](https://github.com/hapifhir/hapi-fhir) | ✅ **11.357 B** · `sha256₁₂ c71d239df917` | `Apache-2.0` | **2.469** | 2026-12-11 | 🥇 **El techo absoluto del sector.** Si el cliente es Java, no hay decisión que tomar |
| Servidor FHIR de Microsoft, el de más estrellas con licencia **MIT** | [microsoft/fhir-server](https://github.com/microsoft/fhir-server) | ✅ **1.162 B** · `27ebda9d51f0` | `MIT` | **1.403** | 2026-12-12 | 🥇 **La licencia más permisiva del techo del sector.** MIT, no Apache: ni cláusula de patentes ni aviso de cambios |
| Generador de **pacientes sintéticos** | [synthetichealth/synthea](https://github.com/synthetichealth/synthea) | ✅ **11.357 B** · `b40930bbcf80` | `Apache-2.0` | **3.518** | 2026-11-25 | 🥇 **El repo de más estrellas de todo el censo**, y el que permite demostrar sin tocar un dato real. **Obligatorio en cualquier demo** |
| Servidor FHIR con **motor CQL interno** | [samply/blaze](https://github.com/samply/blaze) | ✅ **11.358 B** · `568680731e1c` | `Apache-2.0` | **235** | **2026-12-13** | ✅ Si el encargo tiene lógica clínica (medidas de calidad, cohortes), CQL dentro del servidor ahorra una capa entera |
| Servidor FHIR en **.NET** | [FirelyTeam/spark](https://github.com/FirelyTeam/spark) | ✅ **1.594 B** · `22d1203144f6` | `BSD-3-Clause` | **284** | 2026-12-12 | ✅ La opción .NET viva. Firely es además el implementador de referencia del ecosistema |
| Implementación **REST segura** en Node | [bluehalo/node-fhir-server-core](https://github.com/bluehalo/node-fhir-server-core) | ✅ **1.073 B** · `a2b6b629a48c` | `MIT` | **416** | 2026-02-15 | ⚠️ Adoptable; **10 meses sin push** — vendorizar |
| Servidor FHIR en **Rust** | [HeliosSoftware/hfs](https://github.com/HeliosSoftware/hfs) | ✅ **1.068 B** · `99b586ab9e5e` | `MIT` | **68** | 2026-12-12 | ✅ La opción de rendimiento, viva y MIT |
| Servidor de **terminología** (SNOMED CT, LOINC, ICD) | [b2ihealthcare/snow-owl](https://github.com/b2ihealthcare/snow-owl) | ✅ **11.357 B** · `b40930bbcf80` | `Apache-2.0` | **292** | 2026-07-03 | 🔴 **ARCHIVADO.** Funciona, pero **no se puede prometer soporte**. Alternativa viva: [wardle/hades](https://github.com/wardle/hades) (`EPL-2.0`, 73★) |
| **ETL FHIR → analítica** (antes `google/fhir-data-pipes`) | [ohs-foundation/fhir-data-pipes](https://github.com/ohs-foundation/fhir-data-pipes) | ✅ `Apache-2.0` (metadatos) | `Apache-2.0` | **229** | 2026-12-08 | ⚠️ **CORRECCIÓN DE HANDLE:** Google **donó** este proyecto a la **Open Health Stack Foundation**. El handle viejo clona (git sigue el redirect) pero **`search/repositories` no lo encuentra** |

### Capa 2 — el conector del hub nacional (esto se escribe; aquí están los únicos puntos de partida reales)

| Programa / región | Repo | Licencia verificada | SPDX | ★ | `pushed` | Nota |
|---|---|---|---|---|---|---|
| **SATUSEHAT** (Indonesia) — gateway SIMRS⇄BPJS⇄SATUSEHAT con tester de API | [ahmadfauzirahman99/simrs-api](https://github.com/ahmadfauzirahman99/simrs-api) | ✅ **1.121 B** · `2b9be45c1c00` | `MIT` | **150** | 2026-12-08 | 🥇🥇 **EL CONECTOR DE HUB NACIONAL MÁS GRANDE Y MÁS VIVO DEL PLANO, EN CUALQUIER REGIÓN.** MIT. Es el punto de partida de APAC |
| **SATUSEHAT** — librería para construir recursos FHIR R4 | [ivanwilliammd/satusehat-integration](https://github.com/ivanwilliammd/satusehat-integration) | ✅ **1.102 B** · `f8aa80865d09` | `MIT` | **88** | 2026-11-21 | ✅ La capa de recursos, separada del transporte. Composición limpia con la fila anterior |
| **SATUSEHAT** — SDK de referencia para integrar instalaciones sanitarias | [bofandra/satusehat-integration-sdk](https://github.com/bofandra/satusehat-integration-sdk) | ✅ **11.357 B** · `c71d239df917` | `Apache-2.0` | **36** | 2026-11-18 | ✅ Tercer repo independiente del mismo mandato: **señal de tier real, no de autor único** |
| **SATUSEHAT** — cliente Node/Deno/Bun | [ssecd/ihs](https://github.com/ssecd/ihs) | ✅ **1.087 B** · `ae217766c6d1` | `MIT` | **18** | 2026-03-31 | ✅ La opción JS |
| **ABDM / UHI** (India) — protocolo abierto de la **National Health Authority** | [NHA-ABDM/UHI](https://github.com/NHA-ABDM/UHI) | ✅ **7.048 B** · `a2010f343487` | `CC0-1.0` | **165** | 2024-09-05 | 🥇 **La cabeza del tier del hub**, y es de un organismo público. ⚠️ **Sin push desde 2024-09** |
| **ABDM** — SDK FHIR R4 + consentimiento | [NirvyaLabs/krama-core](https://github.com/NirvyaLabs/krama-core) | ✅ **11.357 B** · `c71d239df917` | `Apache-2.0` | 3 | 2026-09-04 | ✅ La capa de consentimiento de India, permisiva |
| **RNDS** (Brasil) — integración con la Rede Nacional de Dados em Saúde | [kyriosdata/rnds](https://github.com/kyriosdata/rnds) | ✅ **11.357 B** · `c71d239df917` | `Apache-2.0` | **51** | 2024-08-28 | ✅ **El mayor repo permisivo de LATAM en este plano.** ⚠️ Sin push desde 2024-08 — es base, no dependencia |
| **TEFCA / QHIN** (EEUU) — cliente FHIR para que la salud pública consulte vía QHIN | [CDCgov/dibbs-query-connector](https://github.com/CDCgov/dibbs-query-connector) | ✅ **7.048 B** · `a2010f343487` | `CC0-1.0` | **19** | 2026-12-08 | 🥇 **El único artefacto de TEFCA con código vivo y licencia utilizable.** CDC de EEUU |
| **TEFCA** — prototipo de arquitectura FHIR de la **ONC/ASTP** | [onc-healthit/ASTP-TEFCA-FHIR-Architecture-Prototype](https://github.com/onc-healthit/ASTP-TEFCA-FHIR-Architecture-Prototype) | ✅ **7.048 B** · `a2010f343487` | `CC0-1.0` | 0 | 2025-08-29 | ⚠️ Evalúa la **etapa 3** del roadmap FHIR de TEFCA. 0★, pero es del regulador: vale como referencia normativa |
| **MyHealth@EU** (UE) — implementación **danesa** del eHDSI | [Sundhedsdatastyrelsen/ehdsi](https://github.com/Sundhedsdatastyrelsen/ehdsi) | ✅ **1.078 B** · `f45505567941` | `MIT` | 7 | 2026-12-07 | 🥇 **El único punto nacional de contacto del EHDS con código abierto, vivo y MIT.** Es la referencia de EMEA |
| **NHS Spine** (Inglaterra) — adaptadores a los servicios nacionales del NHS | [nhsconnect/integration-adaptors](https://github.com/nhsconnect/integration-adaptors) | ✅ **11.357 B** · `c71d239df917` | `Apache-2.0` | **19** | 2024-08-05 | 🔴 **ARCHIVADO.** El operador del hub publicó **UN** adaptador para todos los obligados y lo **abandonó**. Ver `intel/trends.md` `Trend 158` |
| **ISiK** (Alemania) — módulo «Connect» de `gematik` | [gematik/spec-ISiK-Connect](https://github.com/gematik/spec-ISiK-Connect) | ✅ **11.543 B** · `4f8af7432a34` | `Apache-2.0` | 4 | 2025-11-11 | ✅ Especificación **+** implementación de referencia en el mismo repo |
| **IHE ITI / MHD** — gateway de acceso móvil sobre HAPI | [i4mi/MobileAccessGateway](https://github.com/i4mi/MobileAccessGateway) | ✅ `Apache-2.0` (metadatos) | `Apache-2.0` | 14 | 2025-10-03 | ✅ El puente FHIR⇄IHE XDS, que es lo que de verdad hay en los hospitales europeos |

### ⛔ La base que NO se puede adoptar, y es de las más citadas del sector

| Repo | ★ | Problema | Consecuencia |
|---|---|---|---|
| [OHDSI/CommonDataModel](https://github.com/OHDSI/CommonDataModel) | **1.105** | 🔴 **Sin fichero de licencia en 7 rutas probadas** (`LICENSE`, `LICENSE.txt`, `LICENSE.md`, `LICENCE`, `LICENCE.txt`, `COPYING`, `license`) | ⛔ **La definición y los DDL del OMOP CDM —el modelo de datos de investigación clínica más usado del mundo— se publican SIN CONCESIÓN DE DERECHOS.** Sin licencia = todos los derechos reservados. **Esto hay que decírselo al cliente antes de meterlo en una arquitectura**, no después |
| [smart-on-fhir/client-js](https://github.com/smart-on-fhir/client-js) | **357** | ⚠️ Es un **FORK** (`fork: true`) y su licencia es un texto propio de **571 B** (`Copyright 2015 Boston Children's Hospital`), que GitHub clasifica como `NOASSERTION` | ⚠️ Adoptable con lectura jurídica previa; **y es invisible para `search/repositories`** salvo con `fork:true` (ver `repos/trending.md`) |

**26 filas de datos, 26 repos reales, 0 filas de cabecera o de ejemplo.** Las 26 verificadas ALIVE por
`git ls-remote`; **24 con licencia leída por bytes** desde `raw.githubusercontent.com`.

### Piso — el **PUNTO DE CORTE** de sensibilidad antimicrobiana (`c36`, 2026-12-15): el único experimento controlado de ACCESO que esta KB ha podido montar

**Por qué este plano es un experimento y no un censo más.** Dos estándares compiten por **la misma
función clínica** (CMI ⇒ S/I/R) y se diferencian en **una sola variable**: el precio de la
especificación. **EUCAST publica sus tablas gratis; el M100 del CLSI es un documento de pago.**
Misma industria, misma capa, mismo año, misma función ⇒ el régimen de acceso queda aislado.

**La cabeza del plano es AGNÓSTICA del estándar, y eso es lo primero que hay que decir porque
rompe la partición:**

| Repo | Licencia **leída por bytes** | SPDX de la API | ★ | `pushed` | Qué cubre |
|---|---|---|---|---|---|
| [`msberends/AMR`](https://github.com/msberends/AMR) | **GPL-2.0** (`LICENSE` **13.170 B / `9addde5c7390`**) | 🔴 **`NOASSERTION`** | **118** | **2026-12-15** | CLSI 2011-2026 **y** EUCAST 2011-2026 + ECOFFs; `as.sir()` interpreta CMI y halo. `DESCRIPTION` declara **v3.1.1.9003** |

🔴 **Corrección de licencia publicada, y es la cabeza del plano:** `search/repositories` devuelve
**`NOASSERTION`** para `msberends/AMR`. **Los bytes dicen GPL-2.0** sin ambigüedad. ⇒ **Un filtro por
`spdx_id` descarta la pieza más importante de este plano como «sin licencia determinable».** Es la
misma clase de error que `foundations.md:1727` ya documentó, ahora sobre la cabeza de un plano.

**Los tres brazos, medidos. El tercero no estaba en el sobre y es el que más enseña:**

| Brazo | Estándar | **Acceso a la spec** | Repos on-plano | ★ totales | **Mantenidos** (push ≥ 2025-12-15) | Sin licencia | Cabeza |
|---|---|---|---|---|---|---|---|
| **EUCAST** | tablas EUCAST v16.1 | 🟢 **GRATIS** | **23** | **28** | **18/23 = 78,3 %** | 12 (52,2 %) | [`AMRverse/AMRgen`](https://github.com/AMRverse/AMRgen) **23★** GPL-3.0 |
| **CLSI-M100** | CLSI M100 ED36:2026 | 🔴 **DE PAGO** | **10** | **0** | **7/10 = 70,0 %** | 8 (80,0 %) | [`DeboleenaAdhikary/Resistance-Prediction`](https://github.com/DeboleenaAdhikary/Resistance-Prediction) **0★** |
| 🥇 **CLSI-LIS** | CLSI LIS01-A2 / LIS2-A2 (= ASTM E1394) | 🔴 **DE PAGO, el MISMO publicador** | **14** | **185** | **6/14 = 42,9 %** | 3 (21,4 %) | [`kxepal/python-astm`](https://github.com/kxepal/python-astm) **67★** |

**Función de selección publicada, porque la cifra no es comparable sin ella** (disciplina de `G34-8`
y `G35-7`): brazo EUCAST = consulta `eucast` completa (28 brutos); brazo CLSI-M100 = unión de
`clsi breakpoint` + `clsi m100`; brazo CLSI-LIS = unión de `clsi lis` + `LIS2-A2` +
`ASTM 1394 in:name,description`. **Exclusiones declaradas una a una (7 contaminantes + 2 de doble
brazo), no agregadas.**

**Los repos del brazo CLSI-LIS que la studio puede usar mañana** (es el único brazo con masa):

| Repo | Licencia | ★ | `pushed` | Nota |
|---|---|---|---|---|
| [`kxepal/python-astm`](https://github.com/kxepal/python-astm) | `NOASSERTION` | 67 | 2024-04-11 | Cliente/servidor ASTM E1394 en Python. **Cabeza del brazo y parado hace 2 años** |
| [`roy-harmon/UniversaLIS`](https://github.com/roy-harmon/UniversaLIS) | ⛔ **SIN LICENCIA** | 61 | 2025-08-01 | Implementación LIS2-A2 en C#. **61★ y no es adoptable** |
| [`Chistousov/ASTM1394`](https://github.com/Chistousov/ASTM1394) | **MIT** | 25 | 2022-05-25 | Parser Java. **Licencia limpia** |
| [`SwatInc/SwatInc.Lis.Lis01A2`](https://github.com/SwatInc/SwatInc.Lis.Lis01A2) | **GPL-3.0** | 25 | 2024-03-22 | LIS01-A2 (capa de transporte) |
| [`senaite/senaite.lis2a`](https://github.com/senaite/senaite.lis2a) | **GPL-2.0** | 3 | 2024-08-04 | **Dentro de un LIMS desplegado** (SENAITE) ⇒ el único con vertical detrás |
| [`panates/node-astm-e1394`](https://github.com/panates/node-astm-e1394) | **MIT** | 0 | 2026-11-30 | El más reciente; Node |
| [`vheinitz/lisbench`](https://github.com/vheinitz/lisbench) | **MIT** | 0 | 2026-12-12 | Banco de pruebas de LIS, empujado esta semana |

⇒ 🥇 **El brazo con masa es el único cuya cabeza está PARADA (2024-04-11) y cuyo nº 2 (61★) no
tiene licencia.** El brazo pobre en masa (EUCAST) es el más vivo. **La masa y el mantenimiento
apuntan en direcciones opuestas en este plano**, que es exactamente el hueco que `financial` pase 40
dejó abierto.

## Censo c37 (2026-12-15) — repos fundacionales de la **ODONTOLOGÍA**: la masa está en la IMAGEN (76,3 %) y **la cabeza absoluta del plano no tiene licencia**

**Licencias verificadas por BYTES.** 🔴 **Tres correcciones a los metadatos de GitHub en este censo:**
la API dice `NOASSERTION` y los bytes dicen otra cosa en **dos** casos, y dice `NONE` donde **sí hay
ausencia real** en otros tres. **El metadato no es la licencia.**

| Repo | Licencia (bytes) | ★ | Push | Qué aporta |
|---|---|---|---|---|
| [`limhoyeon/ToothGroupNetwork`](https://github.com/limhoyeon/ToothGroupNetwork) | 🔴 **SIN FICHERO DE LICENCIA** (probado en `main` y `master`) | **351** | 2024-07-09 | **El activo más grande de todo el plano dental, y es INUTILIZABLE en producto.** Segmentación 3D de superficie dental; nace del challenge **3DTeethSeg/MICCAI** |
| [`Tai-Hsien/MeshSegNet`](https://github.com/Tai-Hsien/MeshSegNet) | ✅ **MIT** (1.219 B) — **la API decía `NOASSERTION`** | **335** | **2026-12-07** | 🥇 **El mayor activo PERMISIVO y VIVO del plano.** Segmentación de escaneo intraoral (malla/nube de puntos). **Es el punto de partida por defecto para cualquier encargo de escáner intraoral** |
| [`ErdanC/Tooth-and-alveolar-bone-segmentation-from-CBCT`](https://github.com/ErdanC/Tooth-and-alveolar-bone-segmentation-from-CBCT) | 🔴 **SIN FICHERO DE LICENCIA** | **288** | 2022-09-26 | Diente + hueso alveolar en CBCT. **Muerto y sin licencia: se cita como referencia, no como base** |
| [`gaudot/SlicerDentalSegmentator`](https://github.com/gaudot/SlicerDentalSegmentator) | ✅ **Apache-2.0** (10.762 B, `Copyright (c) 2024, Gauthier DOT`) — **la API decía `NOASSERTION`** | **212** | **2026-12-14** | 🥇 **Segmentación totalmente automática de CT/CBCT como extensión de 3D Slicer.** Permisivo, vivo y **desplegable sobre una plataforma clínica que ya existe** |
| [`DCBIA-OrthoLab/SlicerAutomatedDentalTools`](https://github.com/DCBIA-OrthoLab/SlicerAutomatedDentalTools) | ⚠️ **3D Slicer CSLA v1.0** (10.488 B) — «BSD style **with extensions**», Brigham and Women's Hospital, 2005 | **193** | **2026-12-15** | AMASSS + ALI-CBCT + ALI-IOS. **Estilo BSD pero NO es BSD liso: tiene cláusulas de contribución** ⇒ lectura jurídica antes de empaquetar |
| [`SerdarHelli/Segmentation-of-Teeth-in-Panoramic-X-ray-Image-Using-U-Net`](https://github.com/SerdarHelli/Segmentation-of-Teeth-in-Panoramic-X-ray-Image-Using-U-Net) | **GPL-3.0** | 169 | 2023-04-11 | U-Net sobre panorámica. **Copyleft ⇒ decide arquitectura** |
| [`ibrahimethemhamamci/DENTEX`](https://github.com/ibrahimethemhamamci/DENTEX) | 🔴 **SIN FICHERO DE LICENCIA** | 126 | **2026-06-08** | **El challenge MICCAI 2023 de enumeración y diagnóstico en panorámicas.** Es el DATASET de referencia del plano y **no declara licencia en el repo** |
| [`isjinghao/T-Mamba`](https://github.com/isjinghao/T-Mamba) | ✅ **MIT** (1.063 B → **1.020 B**) | 108 | 2026-04-01 | [IEEE TMM] Dependencia de largo alcance en doble dominio, 2D y 3D |
| [`DCBIA-OrthoLab/SlicerDentalModelSeg`](https://github.com/DCBIA-OrthoLab/SlicerDentalModelSeg) | **Apache-2.0** | 92 | 2026-06-19 | GUI de segmentación dental automática en Slicer |
| [`Hezarani/toothnotation`](https://github.com/Hezarani/toothnotation) | ✅ **MIT** (1.065 B → **1.020 B**) | **0** | 2026-10-13 | 🥇🥇 **EL HALLAZGO DEL PASE. Convierte entre FDI/ISO 3950, Universal y Palmer**, FDI como clave canónica única, **293 tests**, paquete Python sin dependencias + CLI + odontograma React, **DOI de Zenodo y publicado en PyPI** — con **CERO estrellas** |

**10 repos fundacionales reales, 10 filas.** Mínimo de 5 superado con holgura.

### La estructura, medida (no supuesta)

| Brazo | Repos | ★ | Mantenido (push ≤ 12 m) | Permisivo |
|---|---|---|---|---|
| **IMAGEN / IA** | 206 | **3.601** | 44,7 % repos · 39,2 % ★ | 18,0 % |
| **GESTIÓN DE CONSULTA** | 140 | **1.118** | 41,4 % repos · 29,1 % ★ | 13,6 % |

⇒ **La imagen se lleva el 76,3 % de la masa** (3.601 de 4.719★). **Ni trivial ni marginal:** mi sobre
declaró por adelantado que un resultado > 90 % se puntuaría como cumplimiento TRIVIAL. **Es 76,3 %, así
que informa.**

### 🥇 El corte que sí explica el mantenimiento — y NO es la licencia

Dentro del MISMO brazo de imagen, misma función clínica, mismo año:

| Sub-brazo | Repos | ★ | **Mantenido (★)** | Edad mediana |
|---|---|---|---|---|
| **Plugin de plataforma viva** (3D Slicer / MONAI / nnU-Net) | 9 | 567 | 🟢 **92,8 %** | 2,8 años |
| **Artefacto de paper** (todo lo demás) | 197 | 3.034 | 🔴 **29,2 %** | 1,7 años |

**Control del confundido «los plugins son más NUEVOS» — REFUTADO:** al cortar en ≥ 10★ los plugins
resultan **MÁS VIEJOS** (mediana **3,2** años contra **3,7**) y el efecto **se mantiene**: 92,7 %
contra 28,3 %. Al cortar en ≥ 25★: **92,7 % contra 31,7 %**, plugins de 3,2 años contra 4,1.
🔴 **Denominador declarado y pequeño: 5 repos y 565★ en el brazo plugin tras el corte.** El factor se
publica CON el denominador, nunca solo.

⇒ 📌 **Para un encargo: construir sobre la extensión de Slicer, no sobre el repo del paper.** La
licencia separa los dos grupos por **4,4 puntos** (18,0 % contra 13,6 % permisivo) y el mantenimiento
los separa por **63,6**. **El eje que esta flota lleva tres pases midiendo no es el que manda.**


## Pase 2026-12-15 (c38) — el substrato de la **DERMATOLOGÍA**: la capa de modelo es la más rica que esta KB ha medido y **dos tercios de su masa no se pueden reutilizar**

> Existencia verificada por `git ls-remote --exit-code`. Licencia verificada por bytes con la receta
> de normalización de `financial` 40 + la regla añadida por `c37`. **Fecha de medición: 2026-12-15.**

### Los repos fundacionales permisivos, verificados uno a uno

| Repo | Licencia (bytes) | ★ | `pushed` | Para qué sirve de base |
|---|---|---|---|---|
| [wurenkai/UltraLight-VM-UNet](https://github.com/wurenkai/UltraLight-VM-UNet) | **MIT** (1.066 B → 1.020 B norm.) | 366 | 2025-07-20 | Segmentación de lesión ultraligera (Mamba/VMamba). **Cabeza del plano** y el modelo más barato de desplegar |
| [JCruan519/EGE-UNet](https://github.com/JCruan519/EGE-UNet) | **Apache-2.0** | 341 | 2023-07-20 | Segmentación eficiente de lesión cutánea, orientada a bajo cómputo |
| [Tirth27/Skin-Cancer-Classification-using-Deep-Learning](https://github.com/Tirth27/Skin-Cancer-Classification-using-Deep-Learning) | **MIT** (1.068 B → 1.020 B) | 171 | 2022-02-16 | Clasificación multiclase sobre ISIC + Kaggle, con documentación extensa (43 KB de README) |
| [xmindflow/DermoSegDiff](https://github.com/xmindflow/DermoSegDiff) | **MIT** (1.074 B → 1.020 B) | 90 | 2024-06-27 | Segmentación por difusión con prior de frontera |
| [ashishpatel26/Skin-Lesions-Detection-Deep-learning](https://github.com/ashishpatel26/Skin-Lesions-Detection-Deep-learning) | **MIT** (1.065 B → 1.020 B) | 89 | 2020-12-01 | Detección de lesión, referencia didáctica |
| [ngessert/isic2019](https://github.com/ngessert/isic2019) | **MIT** (1.069 B → 1.020 B) | 121 | — | Solución al reto ISIC 2019, multi-resolución y ensemble |
| [GalAvineri/ISIC-Archive-Downloader](https://github.com/GalAvineri/ISIC-Archive-Downloader) | **Apache-2.0** (11.356 B) | 203 | — | **Descarga el archivo ISIC completo.** Pieza de INFRAESTRUCTURA: sin ella el resto del plano no tiene datos |
| [YtongXie/MB-DCNN](https://github.com/YtongXie/MB-DCNN) | **MIT** (→ 1.020 B) | 57 | 2024-09-17 | CNN acoplada mutual-bootstrapping: segmenta y clasifica a la vez |
| [Woodman718/FixCaps](https://github.com/Woodman718/FixCaps) | **MIT** (→ 1.020 B) | 35 | 2025-12-19 | Red cápsula para HAM10000, muy bajo coste de inferencia |
| [zylbuaa/ECL](https://github.com/zylbuaa/ECL) | **MIT** (→ 1.020 B) | 31 | 2024-04-07 | Aprendizaje contrastivo con equilibrado de clase (el plano está muy desbalanceado) |

**Diez filas, diez repos reales, diez licencias verificadas por bytes.** Ninguna fila de cabecera y
ninguna fila de ejemplo.

### 🥇 El hueco de substrato, que es el hallazgo negativo del pase y es DOBLE

**(a) No existe componente reutilizable de FOTOTIPO.** Sellado en `38-P7` y confirmado: con
`fitzpatrick in:name` (381) y `phototype in:name` (51) **no hay ni un solo repo con licencia OSI, push
≤ 12 meses y ≥ 5★** que implemente la escala Fitzpatrick como librería.

🔴 **Pero una sonda FUERA de los términos sellados encontró el activo, y hay que decirlo:**
[`ChenglongMa/SkinToneClassifier`](https://github.com/ChenglongMa/SkinToneClassifier) — **188★,
GPL-3.0 verificada por bytes (35.148 B), push 2026-11-04**, «an easy-to-use library for skin tone
classification». **Existe, está vivo y es el más mantenido de su categoría; es copyleft fuerte, así que
decide arquitectura** (servicio separado, no enlazado en el producto).

📌 **Instrumento, y corrige el de `c37` haciéndolo bidireccional.** `c37` descubrió que hay que
**censar por IDENTIFICADOR DE NORMA** y no sólo por tema (así apareció `toothnotation` con ISO 3950).
**Aquí pasa lo contrario: el identificador epónimo (`fitzpatrick`) y el término clínico (`phototype`)
devuelven basura, y el que encuentra el activo es el término de LENGUA CORRIENTE (`skin-tone`).**
⇒ **Censad por las tres vías —norma, término clínico y lengua corriente— porque cuál de ellas funciona
NO es predecible.**

**(b) La capa que CONVIERTE el hallazgo en acto clínico no existe en abierto.** Hay 10 repos
permisivos que segmentan y clasifican, y **ninguno** que produzca el artefacto que un servicio de
teledermatología necesita: informe estructurado, trazabilidad de decisión y vía de derivación.
`DermAgent` (Apache-2.0) es lo más cercano y tiene **12★**.

### 📐 La constante MIT: **15 de 15 a 1.020 B exactos — la corrida más limpia de la flota**

Aplicando la receta de `financial` 40 (quitar título MIT en ambas grafías + línea de copyright,
`NFKC`, plegar U+2018/19/1C/1D a comillas ASCII, corte de PALABRAS) **más la regla que `c37` añadió
explícitamente para este pase** (descartar una primera línea de título que no sea ni el título MIT ni
el copyright):

- **15/15 ficheros MIT → `1.020 B` exactos**, colapsando un rango bruto de **1.065–1.074 B**.
- **md5 `b854c0b41057` en los 15 — que es EXACTAMENTE el que publicó `c37`.**

📌 **Esto REFINA la regla de `c37`.** `c37` escribió: «el recuento de bytes es invariante de la RECETA;
el md5 es invariante de la IMPLEMENTACIÓN; dos implementaciones fieles coinciden en bytes y difieren
en hash» — porque su hash difería del de `financial` 40. **Yo implementé desde el texto de `c37` y
obtuve el hash de `c37`.** ⇒ **El md5 no mide la implementación: mide si la receta está escrita con
suficiente precisión. El de `financial` 40 difería porque su redacción era incompleta; la de `c37` no
lo era.** **El hash es un test de CALIDAD DE DOCUMENTACIÓN de esta KB sobre sí misma, y lo acaba de
aprobar.**


## Pase 2026-12-16 (c39) — plano de la **AUDIOLOGÍA**: catorce repos fundacionales, y el insignia es **AGPL-3.0**

**Todos verificados: existencia por `git ls-remote --exit-code`, licencia por BYTES contra
`raw.githubusercontent.com/<slug>/HEAD/<fichero>`, ★ y `pushed` por `search/repositories`.**

| Repo | Licencia (verificada por bytes) | ★ | Push | Función en el plano |
|---|---|---|---|---|
| [HoerTech-gGmbH/openMHA](https://github.com/HoerTech-gGmbH/openMHA) | **AGPL-3.0** (`COPYING`, 34.519 B) | 351 | 2026-08-05 | **El insignia.** Plataforma de investigación de audífono en tiempo real (< 10 ms), *beamformer* delay-and-sum y MVDR, reducción de ruido monocanal, cancelación adaptativa de realimentación, localización de fuente. 🔴 **Copyleft FUERTE Y DE RED.** |
| [3DTune-In/3dti_AudioToolkit](https://github.com/3DTune-In/3dti_AudioToolkit) | **LGPL-3.0** (`LICENSE`, 7.651 B) | 281 | 2026-09-25 | Librería C++ de audio 3D con **simulación de pérdida auditiva y de audífono**. **EU Horizon 2020** declarado. |
| [Tympan/Tympan_Library](https://github.com/Tympan/Tympan_Library) | **MIT** (`LICENSE`, 1.062 B → **1.020 B**) | 156 | 2026-11-16 | 🥇 **El mejor arranque PERMISIVO del plano.** Librería Arduino/Teensy del audífono abierto **Tympan**: hardware real, API de DSP, y MIT. |
| [google/carfac](https://github.com/google/carfac) | **Apache-2.0** (`LICENSE`, 11.357 B) | 148 | **2026-12-16** | 🥇 Modelo coclear **CARFAC** (*Cascade of Asymmetric Resonators with Fast-Acting Compression*). **Push el día del pase.** El modelo de periferia auditiva permisivo de referencia. |
| [m-r-s/hearingaid-prototype](https://github.com/m-r-s/hearingaid-prototype) | **GPL-3.0** | 137 | 2021-10-20 | Instrucciones para construir un prototipo de audífono con hardware casi de consumo. `HoerTech`/`Oldenburg` declarados. Muerto. |
| [woheller69/audiometry](https://github.com/woheller69/audiometry) | **GPL-3.0** (`LICENSE.txt`, 35.170 B) | 86 | 2026-09-29 | **El audiómetro vivo del plano.** App Android de prueba auditiva; README nombra `dB HL` y frecuencias. **Refuta `39-P5` por predicado y la sostiene por licencia** (`G39-6`). |
| [MuSAELab/SRMRToolbox](https://github.com/MuSAELab/SRMRToolbox) | `NOASSERTION` (sin fichero reconocible) | 76 | 2023-05-23 | Métrica objetiva **no intrusiva** de calidad e inteligibilidad para oyentes normales y con implante coclear. **Sin licencia usable** (`G38-5` reproducido). |
| [samuelgarcia/HearingLossSimulator](https://github.com/samuelgarcia/HearingLossSimulator) | **MIT** (`LICENSE`, 1.069 B → **1.020 B**) | 43 | 2020-05-29 | Simulador de pérdida auditiva casi en tiempo real en Python (*Compressive Gammachirp*). Muerto pero permisivo. |
| [CBMM/cochleagram](https://github.com/CBMM/cochleagram) | **BSD-3-Clause** (`LICENSE`, 1.515 B) | 37 | 2020-02-29 | Espectro coclear (*cochleagram*). Permisivo. |
| [vschaik/CARFAC](https://github.com/vschaik/CARFAC) | `NONE` | 36 | 2024-02-02 | Cuadernos Jupyter de modelado coclear. **Sin licencia ⇒ docencia, no producto.** |
| [HearingTechnology/CoNNear_periphery](https://github.com/HearingTechnology/CoNNear_periphery) | `NOASSERTION` (`LICENSE.txt`, 7.000 B no reconocido) | 26 | 2024-02-21 | Modelo **CoNNear** de periferia auditiva humana (coclear + células ciliadas internas). **Horizon 2020** declarado. |
| [SIP-Lab/Integrated-Hearing-Aid-App](https://github.com/SIP-Lab/Integrated-Hearing-Aid-App) | **MIT** (`LICENSE`, 1.087 B → **1.020 B**) | 24 | 2019-04-30 | App de audífono con CNN en *smartphone*. **University of Texas at Dallas** declarado en README. |
| [BUTSpeechFIT/torch_msbg_mbstoi](https://github.com/BUTSpeechFIT/torch_msbg_mbstoi) | `NONE` | 22 | 2021-11-19 | Implementación **diferenciable** del modelo de pérdida auditiva MSBG y de la métrica de inteligibilidad MBSTOI. **Sin licencia** pese a ser la pieza que permitiría entrenar extremo-a-extremo. |
| [GreenCUBIC/AudiogramDigitization](https://github.com/GreenCUBIC/AudiogramDigitization) | **MIT** (según API; **sin fichero `LICENSE` en HEAD**) | 21 | 2024-08-30 | 🥇 **Digitalización de audiogramas en papel.** Es el puente entre el archivo clínico existente y cualquier modelo. ⚠️ **Discrepancia declarada: GitHub reporta MIT pero no se recuperó el fichero ⇒ resolver con el autor antes de usar.** |

### 🥇 La medición que esta tabla existe para soportar

| clase | repos | % repos | ★ | **% masa** |
|---|---|---|---|---|
| Permisiva | 83 | 27,9 % | 834 | **26,6 %** |
| **Copyleft** | 33 | 11,1 % | 1.223 | **38,9 %** |
| Sin licencia usable | 182 | 61,1 % | 1.083 | **34,5 %** |

📌 **Primer plano de esta KB en que el COPYLEFT gana la masa.** Y el 61,1 % de los repos sin licencia
usable es **la proporción más alta jamás medida aquí** — por encima del 43,2 % de cuadernos y listas de
`financial` 40. 🔴 **El efecto neto: de 3.140★ de substrato, sólo 834★ son legalmente incorporables a
un entregable propietario, y 304★ de esos están en DOS repos** (`Tympan_Library`, `google/carfac`).

## Pase 2026-12-16 (c40) — substrato fundacional del plano de la **DIÁLISIS**

**Censo on-plane: 320 repos, 150★ de masa total.** Todas las filas verificadas contra el índice vivo
durante este pase; licencia = etiqueta de la API **y**, donde se indica `verbatim`, fichero medido.

| Repo | Qué es | Licencia (MEDIDA) | ★ | Push | Región (base de atribución) |
|---|---|---|---|---|---|
| [renalreg/radar](https://github.com/renalreg/radar) | **Registro renal EN PRODUCCIÓN** del UK Renal Registry. **El único activo de registro real del plano** | ⚠️ **AGPL-3.0** | 7★ | **2026-12-14** | EMEA (**organización documentada**: UK Renal Registry) |
| [mathworks/Dialysis-Machine-Simulink](https://github.com/mathworks/Dialysis-Machine-Simulink) | Modelo Simulink de máquina de diálisis | ⚠️ **NOASSERTION** (no resuelve a OSI) | 4★ | 2023-10-30 | — (dueño corporativo, sin región del artefacto) |
| [jjoehimself/Dialysis-Scheduler](https://github.com/jjoehimself/Dialysis-Scheduler) | **Planificación de turnos de sala de hemodiálisis**, local-first. **El único activo de FLUJO CLÍNICO con licencia permisiva** | **MIT 1.020 B** verbatim | 4★ | 2026-07-27 | APAC (idioma del README: chino simplificado) |
| [NiramayVaidya/Differential_Privacy_Hemodialysis_SBP_Prediction](https://github.com/NiramayVaidya/Differential_Privacy_Hemodialysis_SBP_Prediction) | Predicción de tensión sistólica intradiálisis con privacidad diferencial | **GPL-3.0** | 3★ | 2020-07-24 | — |
| [laithse1/PeritonealDialysisApplication](https://github.com/laithse1/PeritonealDialysisApplication) | App de gestión de diálisis peritoneal para paciente y clínico | **MIT 1.020 B** verbatim | 2★ | 2025-09-13 | — |
| [Jeevant010/Dialysis-Data-Mining-Model](https://github.com/Jeevant010/Dialysis-Data-Mining-Model) | Minería de datos sobre cohorte de diálisis | **Apache-2.0** | 2★ | 2025-09-05 | — |
| [HPIMS/COVID-Dialysis-Prediction](https://github.com/HPIMS/COVID-Dialysis-Prediction) | Predicción de necesidad de diálisis en COVID | **GPL-3.0** | 1★ | 2020-09-01 | North America (**organización documentada**: Hasso Plattner Institute for Digital Health at Mount Sinai) |
| [UBCECON567/Dialysis](https://github.com/UBCECON567/Dialysis) | Análisis econométrico de la industria de diálisis (material de curso) | **MPL-2.0** | 1★ | 2026-01-29 | North America — **CANADÁ** (handle institucional: UBC Economics 567) |
| [virtual-labs/exp-haemodialysis-machine-coep](https://github.com/virtual-labs/exp-haemodialysis-machine-coep) | **Laboratorio virtual de máquina de hemodiálisis** | ⚠️ **AGPL-3.0** | 0★ | 2022-05-04 | APAC — **INDIA** (**organización documentada**: Virtual Labs, COEP) |
| [GliaX/dialysis-machine-parts-ns](https://github.com/GliaX/dialysis-machine-parts-ns) | **STL y piezas pequeñas para las máquinas Nipro Surdial.** Hardware abierto de REPARACIÓN | **ninguna** 🔴 | 0★ | **2026-08-20** | — (GliaX = hardware médico abierto para entornos de bajos recursos) |
| [ohdsi-studies/NephrologyHealthEquity](https://github.com/ohdsi-studies/NephrologyHealthEquity) | Estudio OHDSI de equidad en nefrología sobre OMOP | **Apache-2.0** | 0★ | 2022-11-16 | Global (consorcio OHDSI) |

**11 filas reales. Cero filas de cabecera-como-dato, cero relleno.**

🔴 **El dato que manda sobre todos los demás: 270 de 320 repos (84,4 %) y 128★ de 150★ (85,3 %) NO
TIENEN LICENCIA.** Es el **récord absoluto de esta KB** — supera el 61,1 % de repos sin licencia que
`c39` publicó como récord en audiología. ⇒ **El substrato legalmente incorporable del plano más
intensivo en infraestructura de la medicina es de 22★ repartidos en 43 repos.**

🥇 **Y la pieza más interesante del plano es la que tiene 0★: `GliaX/dialysis-machine-parts-ns`.** Es
hardware abierto de **repuesto** para una máquina **comercial concreta** (Nipro Surdial), empujado en
2026-08-20. 📌 **Señala la forma real del hueco: donde el aparato es caro, propietario y de ciclo de
vida largo, el código abierto no compite con la máquina — le fabrica PIEZAS.** 🔴 **No tiene fichero de
licencia, así que NO es incorporable; se cita como señal de demanda, no como substrato.**


## Pase 2026-12-16 (c41) — el substrato de la **RADIOTERAPIA**: el primer plano médico de esta KB cuya base es PERMISIVA y está VIVA

> **El hallazgo estructural del pase está en el reverso del de `c28`.** `c28` (2026-12-09) midió este
> mismo índice **sin saberlo**, como contaminante del plano de protección radiológica, y publicó
> «"dose" en abierto significa RADIOTERAPIA» con 159★/110★/91★. **Este pase lo censa de frente y el
> resultado es que la cabeza es más grande todavía: 374★.**

### La base de interoperabilidad: DICOM-RT es el estándar que el plano SÍ tiene

| Repo | Licencia (verificada por bytes) | ★ / forks | push | Papel |
|---|---|---|---|---|
| [bastula/dicompyler](https://github.com/bastula/dicompyler) | 🔴 **SIN FICHERO DE LICENCIA** | 288★ / 104f | 2023-08-30 | **El visor/plataforma histórico de DICOM-RT.** 288★ y 104 forks ⇒ demanda probada; **no incorporable** |
| [dicompyler/dicompyler-core](https://github.com/dicompyler/dicompyler-core) | **BSD** (`LICENSE`, 1.506 B, «Copyright (c) 2009-2023 Aditya Panchal») | 162★ | 2025-01-10 | 🥇 **El núcleo SÍ está licenciado aunque la app no: DVH, RTSTRUCT, RTDOSE.** Es la pieza incorporable del par |
| [brianmanderson/Dicom_RT_and_Images_to_Mask](https://github.com/brianmanderson/Dicom_RT_and_Images_to_Mask) | GPL-3.0 | 111★ | 2026-09-08 | Puente DICOM-RT ↔ numpy. **Copyleft fuerte: condiciona el entregable** |
| [Abe404/mask_to_dicom_rtstruct](https://github.com/Abe404/mask_to_dicom_rtstruct) | GPL-3.0 | 13★ | 2023-02-28 | La dirección inversa: máscara → RTSTRUCT |
| [bwheelz36/DVH_from_dicomRT](https://github.com/bwheelz36/DVH_from_dicomRT) | GPL-3.0 | 13★ | 2021-08-05 | DVH por lotes desde ficheros RTDOSE |
| [IHE/RO.SMRT](https://github.com/IHE/RO.SMRT) | CC-BY-4.0 | 5★ / 9f | **2026-12-14** | **El perfil IHE-RO.** Documento normativo vivo, no código |

🥇 **EL PAR `dicompyler` / `dicompyler-core` ES EL HALLAZGO DE ARQUITECTURA MÁS BARATO DEL PASE: la
APLICACIÓN (288★) no tiene licencia y el NÚCLEO (162★) es BSD.** 📌 **La lectura operativa es
inmediata: no se forkea la app, se construye sobre el core.** ⇒ **Y es un patrón que esta KB puede
buscar en otros planos: cuando una app popular no tiene licencia, pregúntese si su core sí la tiene,
porque el autor que separa el core suele licenciarlo.**

### El motor: la física que `Trend 186` decía que no debía estar aquí

| Repo | Licencia (verificada por bytes) | ★ | push | Papel |
|---|---|---|---|---|
| [pymedphys/pymedphys](https://github.com/pymedphys/pymedphys) | **Apache-2.0** (11.357 B) | **374★** | 2026-12-15 | Análisis gamma, Winston-Lutz, MU density. **La cabeza del plano** |
| [e0404/matRad](https://github.com/e0404/matRad) | **BSD-3-Clause** (1.891 B) | 298★ | **2026-12-16** | Motor de dosis multimodalidad (fotón/protón/carbono) |
| [hdclark/DICOMautomaton](https://github.com/hdclark/DICOMautomaton) | GPL-3.0 | 91★ | 2026-09-24 | Operaciones por lotes y análisis de dosis |
| [nadeemlab/Physics-ArX](https://github.com/nadeemlab/Physics-ArX) | 🔴 **SIN LICENCIA** | 79★ | 2023-05-10 | Aumento de datos **basado en física** para CT/CBCT |
| [e0404/pyRadPlan](https://github.com/e0404/pyRadPlan) | **BSD-3-Clause** (1.496 B, DKFZ) | 60★ | 2026-12-15 | El stack de matRad en Python |
| [dobrienphd/ParticleZoo](https://github.com/dobrienphd/ParticleZoo) | **MIT** (norm. 1.020 B) | 6★ | 2026-11-24 | Espacio de fases de Monte Carlo (IAEA phsp y otros) |
| [medicalphysics/OpenXRayMC](https://github.com/medicalphysics/OpenXRayMC) | GPL-3.0 | 31★ | 2026-10-14 | ⚠️ **Heredado de `c28`: Monte Carlo de rayos X DIAGNÓSTICOS, NO radioterapia.** Se cita para marcar la frontera, no como on-plane |

### Lo que el censo mide, con el denominador delante

**43 repos on-plane verificados · 2.867★.** **Brazo MOTOR/FÍSICA/FORMATO: 37 repos · 2.646★ = 92,3 %.**
Brazo cohorte/predicción, con **techo generoso** (le regalo `platipy`, 151★, al brazo rival):
**6 repos · 221★ = 7,7 %.**

🥇🥇🥇 **`Trend 186` MUERE, Y NO POR POCO: 92,3 % contra un umbral de 50 %.** La ley heredada decía que
*«el índice recibe la capa BARATA DE ESCRIBIR, con independencia del capital físico del dominio»*, y
se probó en la diálisis, donde ganó. **La radioterapia es el par casi perfecto de la diálisis en
capital físico —búnker y acelerador en vez de planta de agua y máquina— y su índice es FÍSICA, no
cuadernos.** 🔴 **Y el confundido se declaró EN EL SOBRE antes de medir: la radioterapia tiene física
cara Y un estándar de intercambio publicado (DICOM-RT), y la diálisis no tiene ninguna de las dos.
Este pase FALSA `Trend 186`; NO puede nombrar a su sustituta.** Eso le toca a `c42` (ver la nominación
en `intel/market.md`).

🔴 **Nota de muestra, declarada en el sobre y cobrada aquí:** el sobre fijó que por debajo de **15
repos verificados** las fronteras se declararían no medibles. **Salieron 43.** El riesgo se declaró
BAJO por adelantado apoyándose en la cabeza heredada de `c28`, y la predicción de tamaño acertó.

---

## Pase `c42` (2026-12-16) — fundacionales del plano de la **ANESTESIA / CUIDADO PERIOPERATORIO**

**80 repos on-plane, 602★, suelo 2★.** El plano se reparte en cinco capas y **ninguna llega al 40 %**
— primer plano de esta KB sin centro de masa.

| capa | repos | ★ | cuota |
|---|---|---|---|
| FORMATO / ESTÁNDAR / PROTOCOLO | 11 | **215** | **35,7 %** |
| MODELO / SIMULADOR / PK-PD | 31 | 166 | 27,6 % |
| DISPOSITIVO / HARDWARE | 8 | 114 | 18,9 % |
| DOCENCIA / REFERENCIA | 14 | 56 | 9,3 % |
| COHORTE / PREDICCIÓN ML | 16 | 51 | 8,5 % |

### Los fundacionales que un encargo puede usar de verdad — **permisivos Y mantenidos en 2026**

**Son SIETE, suman 88★, y Dräger aporta 66★ de los 88 (75 %).**

| repo | licencia | ★ | push | por qué es fundacional |
|---|---|---|---|---|
| [Draegerwerk/sdc11073](https://github.com/Draegerwerk/sdc11073) | **MIT** (1.064 B → **1.020 B**) | 58 | 2026-12-11 | **La pieza del plano.** ISO/IEEE 11073 SDC publicado por **el fabricante de la máquina de anestesia**. Es la capa de integración de dispositivo que NO hay que escribir |
| [fedebarra/open-vent-sim](https://github.com/fedebarra/open-vent-sim) | **MIT** (1.119 B → **1.020 B**) | 10 | 2026-12-11 | Simulador de **ventilación mecánica y máquina de anestesia** para formación — TypeScript, desplegable en navegador |
| [Draegerwerk/microSDC](https://github.com/Draegerwerk/microSDC) | **BSD-3-Clause** | 8 | 2026-09-18 | SDC para **microcontroladores**: la vía cuando el dispositivo es pequeño |
| [HelenoPaiva/AnesthesiaTOC](https://github.com/HelenoPaiva/AnesthesiaTOC) | **MIT** (1.082 B → **1.020 B**) | 4 | 2026-12-15 | Índice curado de revistas de anestesiología — **capa de evidencia**, barata y viva |
| [stuthedew/open-anesthesia-sim](https://github.com/stuthedew/open-anesthesia-sim) | **Apache-2.0** | 3 | 2026-12-15 | Simulador **determinista** de captación y distribución de anestésico inhalado (PRE-RELEASE) |
| [Capno-Labs/capno-core](https://github.com/Capno-Labs/capno-core) | **Apache-2.0** | 3 | 2026-12-14 | Laboratorio de simulación: **monitor de paciente controlado por el docente** + motor de escenarios |
| [jplomas/paeds-anaesthesia](https://github.com/jplomas/paeds-anaesthesia) | **MIT** (1.064 B → **1.020 B**) | 2 | 2026-01-31 | Cálculo de dosis **pediátrica** |

🔴 **Fuera de esos siete, lo grande del plano no es incorporable:** `signove/antidote` (51★, pila
11073-20601) **lleva 5 años sin push**; `somno/einstein` (27★, lector del protocolo **nativo
propietario** de Philips IntelliVue) **no tiene licencia**; `surgitaix/sdclib` (26★, GPL-3.0) **se
declara muerto y «not suitable for medical devices» en su propio README**; y los tres inyectores de
microcontrolador que suman **66★** (`Sasirekha-1` 29★, `PUVITHA2611` 19★, `927621BEC157pruthiga` 18★)
son **proyectos de curso sin licencia, y los tres comparten la misma descripción palabra por palabra.**

### Régimen de licencia del plano, medido

| régimen | repos | ★ | cuota |
|---|---|---|---|
| **SIN licencia / NOASSERTION** | 51 | **376** | **62,5 %** |
| Permisiva (MIT / Apache-2.0 / BSD-3) | 17 | 141 | 23,4 % |
| Copyleft (GPL-3.0 / AGPL-3.0) | 12 | 85 | 14,1 % |

🔴 **Nota de muestra, declarada en el sobre y cobrada aquí:** fijé que por debajo de **12 repos
verificados** las fronteras se declararían no medibles, y declaré el riesgo **ALTO** por no haber
cabeza heredada (nadie había censado este plano nunca). **Salieron 80.** El riesgo era real y se
declaró antes de ver el número, no después.

🔴 **Y el sesgo de método que NO se esconde: la cuota del 35,7 % de la capa de formato depende de
cuántas consultas de formato se lancen.** Fueron **6 de formato contra 10 clínicas**, y las 6 de
formato rindieron 215★ frente a 387★ de las 10 clínicas ⇒ **el rendimiento por consulta es MAYOR en
la capa de infraestructura.** Es una propiedad medida del plano, pero el denominador es dependiente
del método y **se dice en vez de presentarse como un hecho del mundo.**

## Pase `c43` (2026-12-16) — plano de la **FUNCIÓN RESPIRATORIA / ESPIROMETRÍA**: el suelo de estrellas resulta ser un FILTRO DE MUERTE

**32 repos on-plane ≥ 2★, 438★.** Régimen de licencia de la masa: **sin licencia 363★ (82,9 %)**,
permisiva 33★ (7,5 %), copyleft 24★ (5,5 %), **no comercial 18★ (4,1 %)**.

### 🥇🥇🥇 El hallazgo estructural: **las estrellas están en los repos MUERTOS y la vida está por DEBAJO del suelo**

**3 de los 32 repos (10,0 % de la masa) tienen push ≤ 12 meses. Ninguno de los tres es permisivo.**

| repo vivo ≥ 2★ | ★ | licencia verificada | push |
|---|---|---|---|
| [thlytras/rspiro](https://github.com/thlytras/rspiro) | 24 | 🔴 **GPL (>= 2)** — la API decía `NONE` | 2026-04-11 |
| [yudaleng/SpiroLLM](https://github.com/yudaleng/SpiroLLM) | 18 | 🔴 **CC BY-NC-SA 4.0** — no comercial | 2026-04-21 |
| [prabhattripathi9351/COPD_PREDICTION_MODEL](https://github.com/prabhattripathi9351/COPD_PREDICTION_MODEL) | 2 | 🔴 sin licencia | 2026-12-13 |

⇒ **CERO activos on-plane permisivos, vivos y con ≥ 2★. El conjunto está vacío.** Mientras tanto, el
trabajo vivo y permisivo del plano existe **íntegramente por debajo del suelo de 2★**:

| activo vivo y permisivo (sub-suelo) | ★ | licencia | push | qué es |
|---|---|---|---|---|
| [Vanne11/FisioAccess](https://github.com/Vanne11/FisioAccess) | 1 | ✅ MIT | **2026-12-01** | Escritorio Tauri v2 (Rust) + React 19 para adquisición y análisis de señales biomédicas, **espirometría incluida** |
| [specifica1/copd-cardiometabolic-genetics](https://github.com/specifica1/copd-cardiometabolic-genetics) | 0 | ✅ MIT | **2026-12-14** | genética cardiometabólica en EPOC |
| [siddharth-32bit/smart-asthma-kit](https://github.com/siddharth-32bit/smart-asthma-kit) | 0 | ✅ MIT | 2026-07-09 | kit de asma instrumentado |
| [unharshly-harsh/copd_project](https://github.com/unharshly-harsh/copd_project) | 0 | ✅ MIT | 2026-06-26 | proyecto EPOC |
| [strug-hub/UKBB_spirometry_on_COPD](https://github.com/strug-hub/UKBB_spirometry_on_COPD) | 0 | ✅ MIT | 2025-09-18 | espirometría de UK Biobank sobre EPOC |
| [RebornTrack970/DLCO-Spirometry](https://github.com/RebornTrack970/DLCO-Spirometry) | 1 | ✅ MIT | 2026-05-20 | 🔴 **árbol de 2 ficheros: `LICENSE` + `index.html`, sin README** |

📌 **LEY DE INSTRUMENTO, y contradice una práctica que esta flota lleva 43 pases aplicando: el suelo
de estrellas se hereda como PUERTA DE CALIDAD, y en este plano es una PUERTA DE MUERTE.** Las ★ miden
atención ACUMULADA, que es un stock; el push mide actividad, que es un flujo. **En un plano cuya
actividad se desplomó hace una década, ordenar por stock selecciona sistemáticamente lo muerto.**
⇒ **Receta: en planos con cabeza < 100★, el censo se ordena por `pushed_at` ADEMÁS de por ★, o la
tabla describe un cementerio y lo presenta como catálogo.**

### Los repos fundacionales reales del plano — **las ecuaciones de referencia, y están todas abandonadas**

| repo | ★ | licencia verificada en fuente | push | papel |
|---|---|---|---|---|
| [thlytras/rspiro](https://github.com/thlytras/rspiro) | **24** | **GPL (>= 2)** (campo `License:` de `DESCRIPTION`) | 2026-04-11 | **El activo insignia del plano.** Paquete R: ecuaciones GLI-2012, GLI Global y NHANES III |
| [CPHCRD/gli-2012](https://github.com/CPHCRD/gli-2012) | 5 | 🔴 sin fichero | 2022-12-06 | implementación GLI-2012 |
| [Automate-Medical/gli2012](https://github.com/Automate-Medical/gli2012) | 3 | ✅ **MIT** (en rama `master`) | 2020-11-30 | **la única implementación GLI PERMISIVA que existe** |
| [Automate-Medical/gli2017](https://github.com/Automate-Medical/gli2017) | 2 | ✅ **MIT** | 2020-11-26 | GLI-2017 (transferencia de CO) |
| [Automate-Medical/pft-ig](https://github.com/Automate-Medical/pft-ig) | 3 | 🔴 **sin fichero de licencia** | 2025-03-08 | **Guía de implementación HL7 FHIR para pruebas de función pulmonar** |
| [snousias/avatree](https://github.com/snousias/avatree) | 20 | 🔴 sin fichero | 2020-04-06 | AVATREE: modelado computacional de árbol de vía aérea anatómicamente válido (PLoS ONE 2020) |
| [pefura/lung-function](https://github.com/pefura/lung-function) | 1 | GPL-3.0 | 2026-08-05 | 🥇 índices espirométricos previstos, LLN y z-score **para cameruneses y otros africanos negros** |

🔴 **La única implementación GLI permisiva del mundo lleva SIN TOCAR DESDE NOVIEMBRE DE 2020**, y el
cuerpo que publica la norma (ATS/ERS/GLI) **no publica código: `global lung function initiative`
devuelve 2 repos y los dos son de la MISMA empresa privada.** Ésa es la base de `43-P5`.

---

## Pase 2026-12-16 (c44) — plano de la **DEGLUCIÓN / DISFAGIA**: el plano donde la licencia modal es la **AUSENCIA**, y donde aparece un **TERCER estado de licencia** que esta KB no tenía catalogado

**Licencias verificadas por BYTES.** 🔴 **Dos correcciones a los metadatos de GitHub en este censo**
(`openmrs-core` y `rayc0/iddsi-open`, ver abajo y en `verticals/solutions.md`). **El metadato no es la
licencia** — por cuarta industria consecutiva.

| Repo | Licencia (bytes) | ★ | Push | Qué aporta |
|---|---|---|---|---|
| [`DysphagiaAnalysis/Dysphagia-Video-Classification`](https://github.com/DysphagiaAnalysis/Dysphagia-Video-Classification) | 🔴 **SIN FICHERO DE LICENCIA** | **4** | 2021-12-18 | **El activo con más ★ de todo el plano — y son 4.** Clasificación de disfagia sobre vídeo de **ecografía**. Muerto y sin licencia: referencia, no base |
| [`cerr/CT_SwallowingAndChewing_DeepLabV3`](https://github.com/cerr/CT_SwallowingAndChewing_DeepLabV3) | 🔴🔴 **SIN FICHERO, Y LICENCIA DECLARADA SÓLO EN PROSA DEL README: «GNU-GPL» + «(i) No Clinical Use, (ii) No Commercial Use, (iii) Dual Licensing»** ⇒ **NO es una licencia OSI, diga lo que diga el nombre** | 3 | **2025-10-17** | 🥇 **El activo clínicamente más serio del plano:** autosegmentación DeepLabV3 de **maseteros (izq./der.), pterigoideos mediales, laringe y músculo constrictor faríngeo** en CT. Nace del entorno **CERR** de investigación radiológica. 🔴 **Inutilizable en producto: prohíbe uso clínico Y comercial a la vez** |
| [`MinghaoSam/SwallowingFunctionAnalysis`](https://github.com/MinghaoSam/SwallowingFunctionAnalysis) | ✅ **MIT** (1.067 B → **1.020 B** normalizado) | 0 | 2024-05-29 | Código oficial de un método de segmentación de **dorso lingual en Cine-MRI** postoperatorio ⇒ la modalidad que nadie más del plano toca |
| [`ppalineee/SwallowingAppFlutter`](https://github.com/ppalineee/SwallowingAppFlutter) | ✅ **MIT** (1.070 B → **1.020 B**) | 2 | 2021-05-25 | App Flutter de ejercicios deglutorios. **Permisiva, multiplataforma y parada** |
| [`muhlep/swallowing-meg-connectivity`](https://github.com/muhlep/swallowing-meg-connectivity) | ✅ **MIT** (1.067 B → **1.020 B**) | 0 | **2026-01-07** | Pipeline MATLAB/FieldTrip de conectividad **MEG a nivel de fuente** durante la deglución |
| [`muhlep/swallowing-burst-analysis`](https://github.com/muhlep/swallowing-burst-analysis) | ✅ **MIT** (1.063 B → **1.020 B**) | 0 | **2026-11-25** | Análisis por eventos de ráfagas oscilatorias corticales. **Mismo autor ⇒ cuenta como un programa de investigación, no dos activos** |
| [`nestorcalvo/Swallowing_detection`](https://github.com/nestorcalvo/Swallowing_detection) | ✅ **MIT** (1.069 B → **1.020 B**) | 0 | 2024-08-14 | Detección de deglución |
| [`geroscience-ship-it/nhis-swallowing-care-use`](https://github.com/geroscience-ship-it/nhis-swallowing-care-use) | ✅ **MIT** (1.068 B → **1.020 B**) | 0 | **2026-12-01** | Análisis agrupado de **NHIS** sobre uso de atención en dificultad deglutoria |
| [`benlabeit/nhis-swallowing-2022-2025`](https://github.com/benlabeit/nhis-swallowing-2022-2025) | 🔴 **SIN FICHERO DE LICENCIA** | 0 | **2026-11-13** | Análisis reproducible de **NHIS 2022 y 2025, Sample Adult**. Su README **respeta explícitamente los términos de uso de NHIS y no redistribuye los ficheros** |
| [`benlabeit/nhis2025-swallowing-loneliness`](https://github.com/benlabeit/nhis2025-swallowing-loneliness) | 🔴 **SIN FICHERO DE LICENCIA** | 0 | **2026-12-10** | Deglución autodeclarada × soledad, NHIS 2025. **El push más fresco del plano** |
| [`tsukagoshi56/liquid_swallowing_segmentation`](https://github.com/tsukagoshi56/liquid_swallowing_segmentation) · [`…_meanteacher`](https://github.com/tsukagoshi56/swallowing_segmentation_meanteacher) · [`…_with_ssl_gru`](https://github.com/tsukagoshi56/swallowing_segmentation_with_ssl_gru) · [`…_in_daily_eating_settion`](https://github.com/tsukagoshi56/swallowing_detection_in_daily_eating_settion) | 🔴 **SIN FICHERO DE LICENCIA** (los 4) | 1 c/u | **2026-03-10/11** | **Cuatro repos del mismo dueño empujados en 48 h**: segmentación con *mean-teacher*, con *SSL-GRU*, de líquido, y detección en comida cotidiana. **El programa de investigación más completo del plano. 🔴 Sin afiliación declarada en repo y `gh api users/{login}` denegado ⇒ NO se le asigna región** |
| [`rayc0/dysphagia-knowledge-hub`](https://github.com/rayc0/dysphagia-knowledge-hub) | ✅ **CC-BY-4.0** (18.657 B) — licencia de **CONTENIDO**, no de código | 1 | **2026-11-15** | 🥇 **La capa de CONOCIMIENTO del plano, y la única con licencia reutilizable:** guía multilingüe de disfagia + IDDSI + **護食標準 de Hong Kong**. Afiliación DOCUMENTADA: **CareEZ / Editorial Team Limited (華瓏有限公司), proveedor de comidas de textura modificada con sede en Hong Kong** ⇒ **APAC probado dentro del repo** |
| [`Soolmaz-Abbasi/Detection-of-Swallowing-Abnormalities`](https://github.com/Soolmaz-Abbasi/Detection-of-Swallowing-Abnormalities) | 🔴 **SIN FICHERO DE LICENCIA** | 0 | 2025-10-14 | Detección automatizada de anormalidades deglutorias en **FEES pediátrica** |

**13 entradas reales (16 repos contando los cuatro de `tsukagoshi56`), 13 filas.** Mínimo de 5 superado.

### La estructura, medida (no supuesta)

| magnitud | medido |
|---|---|
| repos on-plane (clasificados por ROL, no por cadena) | **123** |
| masa total de ★ del plano | **22** |
| **sin fichero de licencia** | **100 / 123 = 81,3 %** · **14 de 14 confirmados POR BYTES** en la submuestra |
| masa ★ permisiva (MIT/Apache/BSD) | **≈ 3 / 22 = 13,6 %** |
| ficheros MIT recuperados y normalizados | **7 / 7 → 1.020 B / `b854c0b41057`** (rango bruto 1.063–1.077 B) |

🥇🥇🥇 **EL HALLAZGO ESTRUCTURAL: EL PLANO DONDE LA LICENCIA MODAL NO ES PERMISIVA NI COPYLEFT, SINO
NINGUNA.** 81,3 % sin fichero, con 14/14 confirmados por bytes en dos ramas y seis nombres. **En dental
(`c37`/`c38`) la ausencia era el hallazgo de tres filas; aquí es la REGLA.** 📌 **Consecuencia directa de
presupuesto: en este plano la primera semana de cualquier encargo no es técnica, es de SANEAMIENTO
JURÍDICO — y como casi nada es incorporable, lo barato es escribirlo de cero sobre los dos Apache.**

🥇🥇 **TERCER ESTADO DE LICENCIA, NUEVO EN ESTA KB: LA LICENCIA SÓLO-EN-PROSA CON CLÁUSULAS NO-OSI.**
Hasta hoy la taxonomía tenía dos estados —**fichero presente** (y se mide por bytes) y **fichero
ausente**. `cerr/CT_SwallowingAndChewing_DeepLabV3` es un tercero: **no hay fichero, el README declara
«GNU-GPL copyleft», y acto seguido añade «No Clinical Use», «No Commercial Use» y «Dual Licensing».**
⇒ **Un censo que sólo mire ficheros lo marca «sin licencia» (permisivo de hecho, en la lectura ingenua) y
un censo que sólo lea el nombre lo marca «GPL». Las dos lecturas son falsas y la verdadera es la peor de
las dos: prohíbe exactamente los dos usos que un encargo necesita.** 📌 **Regla añadida al censo: cuando
no hay fichero, hay que LEER EL README antes de escribir «sin licencia», porque la ausencia de fichero no
es ausencia de condiciones.**

## Pase 2026-12-18 (`c45`) — plano de la **HERIDA CRÓNICA**: repos fundacionales

**Seis repos fundacionales reales** (los que un engagement usaría como punto de partida, no como demo).
La licencia **modal del plano es NINGUNA**, así que la columna de licencia manda sobre la de ★.

| Repo | Licencia | Por qué es fundacional | ★ | Push | Región |
|---|---|---|---|---|---|
| [HL7/CDA-ccda](https://github.com/HL7/CDA-ccda) | NINGUNA (spec abierta) | **Define `HighestPressureUlcerStage` en FHIR Shorthand.** Es el CAMPO normalizado del estadio: cualquier agente que estadifique debe escribir aquí | 15 | 2026-08-13 | North America (HL7 Intl.) |
| [seihyoung/dfuc2024](https://github.com/seihyoung/dfuc2024) | **Apache-2.0** | Segmentación de instancias **auto-supervisada** del DFUC 2024. Permisivo y es la línea base viva más reciente del challenge | 7 | 2024-08-26 | APAC (Corea) |
| [subbareddy248/WSNET](https://github.com/subbareddy248/WSNET) | **MIT** | *Wound Image Segmentation* — red de segmentación permisiva y mantenida en 2025 | 7 | 2025-11-26 | APAC |
| [VHAINNOVATIONS/GE-Pressure-Ulcer](https://github.com/VHAINNOVATIONS/GE-Pressure-Ulcer) | **Apache-2.0** | Herramientas de prevención y evaluación del **US Dept. of Veterans Affairs**. **El único código publicado por una institución que OPERA el problema** | 4 | 2022-03-13 | North America (VA) |
| [pedrotescaro/redisus](https://github.com/pedrotescaro/redisus) | **Apache-2.0** | La **única plataforma completa y permisiva** del plano: backend + front + ML + model card + CI/CodeQL | 1 | 2026-07-17 | **LATAM** (Brasil) |
| [anumfatima427/cp-under-imbalance](https://github.com/anumfatima427/cp-under-imbalance) | NINGUNA | **Predicción conforme bajo desbalanceo** sobre DFUC2021: la única pieza del plano que entrega **incertidumbre calibrada**, que es lo que un uso clínico exige | 2 | 2026-10-08 | no colocable |

### Datasets del plano — **la capa que SÍ existe, y su trampa de licencia**

| Dataset | Licencia | Nota |
|---|---|---|
| **DFUC 2020 / 2021 / 2024** ([sitio](https://github.com/dfu-challenge/dfu-challenge.github.io)) | por registro del challenge | **El patrón de oro del plano.** Sitio vivo: push **2026-12-14** |
| [simatec-uis/CO2Wounds-V2](https://github.com/simatec-uis/CO2Wounds-V2) | NINGUNA | **Herida crónica en pacientes de LEPRA** (ICIP 2024, Univ. Industrial de Santander, Colombia). **El único dataset del plano de una enfermedad de la pobreza, y es de LATAM** | 
| [akabircs/WoundTissue](https://github.com/akabircs/WoundTissue) | ⛔ **CC BY-NC-SA 4.0** | Tejido etiquetado. **NO COMERCIAL.** El metadato decía `NOASSERTION` |

📌 **La asimetría que define el plano: el DATO abundante y el JUICIO ausente.** Hay al menos tres datasets
nombrados y un challenge con comité internacional, y **cero implementaciones permisivas, vivas y con tests
de la estadificación NPIAP** (`45-P4`, quinto intento consecutivo con el mismo resultado). **Censados antes
de afirmarlo** (reparación de `Trend 206`): cuerpos de norma `npiap`=9, `epuap`=22, `pppia`=5,
`braden scale`=16, `wagner ulcer grade`=5; proveedores `smith-nephew`=45, `molnlycke`=14, `coloplast`=16,
`convatec`=12. **Ninguno devuelve un repo permisivo, mantenido y con tracción.**

---

## Pase 2026-12-19 (`c46`) — plano de la **INCONTINENCIA**: los cimientos del plano no son repos, son **FICHEROS dentro de guías de implementación ajenas**

**El hallazgo estructural de este pase para esta sección: 7 de las 35 filas on-plane son CONTENEDORES.**
El artefacto reutilizable es un fichero dentro de un repo cuyo sujeto es otro, y por eso **toda consulta a
nivel de repositorio mide CERO** donde `search/code` mide seis.

### Base normativa / terminológica — lo que se puede reutilizar hoy

| Repo (y fichero, si es contenedor) | Licencia (bytes) | Descripción | ★ | Push | Región |
|---|---|---|---|---|---|
| [mufflyt/urogynScorer](https://github.com/mufflyt/urogynScorer) | **MIT** (`LICENSE.md` ⇒ 1.020 B / `b854c0b41057`); API `NOASSERTION` | **La base del plano**: 9 instrumentos de la ICS en R (ICIQ-UI SF, IIQ-7, MISI, OAB-q SF, PFIQ-7, PISQ-12, PFDI, PGI-I, Sandvik), 11 ficheros de test, `R-CMD-check` | 0 | 2025-03-31 | North America |
| [openEHR/CKM-mirror](https://github.com/openEHR/CKM-mirror) · `openEHR-EHR-OBSERVATION.iciq_ui_short.v0.adl` | ⛔ **CC BY-SA 4.0** | El ICIQ-UI SF como **arquetipo openEHR** (`uk.org.clinicalmodels`). Reutilizable como MODELO, con *share-alike* | 60 | 2026-12-15 | EMEA |
| [HL7-DaVinci/CDS-Library](https://github.com/HL7-DaVinci/CDS-Library) · `CRD-DTR/UrologicalSupplies/R4/files/UrologicalSuppliesPrepopulation-0.1.0.cql` | **NINGUNA** | **La pre-autorización de suministros urológicos como CQL ejecutable** (CRD/DTR pagador↔proveedor) | 12 | 2024-11-18 | North America |
| [CMSgov/ECTA](https://github.com/CMSgov/ECTA) · `Pressure_Reducing_Support/templates/cqls/SupportSurfaceGroup.cql` | **NINGUNA** | **CMS publicando sus propias plantillas de cobertura en CQL.** Push de ayer | 2 | 2026-12-18 | North America |
| [mettlesolutions/coverage_determinations](https://github.com/mettlesolutions/coverage_determinations) | **Apache-2.0** | **Las NCD de CMS transcritas a CQL**: estimulación del nervio sacro para incontinencia urinaria, biofeedback, bolsas de drenaje urinario. **Permisivo y MUERTO (2019)** | 0 | 2019-02-01 | North America |
| [PheMA/phekb-phenotypes](https://github.com/PheMA/phekb-phenotypes) · `phenotypes/1404.urinary-incontinence/cql/1404.urinary-incontinence.cql` | **NINGUNA** | **Fenotipo computable de incontinencia urinaria** (PheKB) en CQL + FHIR | 6 | 2022-09-28 | North America |
| [ansforge/IG-fhir-medicosocial-transfert-donnees-dui](https://github.com/ansforge/IG-fhir-medicosocial-transfert-donnees-dui) | **MIT** | **La agencia nacional francesa (ANS)**: IG FHIR médico-social con `TDDUIQuestionnaireSituationSSIADDefinition.fsh` — el cuestionario de situación del **cuidado de enfermería a domicilio (SSIAD)**. Push de ayer | 1 | 2026-12-18 | EMEA |
| [hl7-be/patient-monitoring](https://github.com/hl7-be/patient-monitoring) · `input/fsh/examples/other-quantitative/example-incontinence-score.fsh` | **CC0 / licencia FHIR de HL7** (bytes) | HL7 Bélgica: **el score de incontinencia como ejemplo FHIR normativo** | 2 | 2026-12-17 | EMEA |
| [dasolma/pfus1](https://github.com/dasolma/pfus1) | **NINGUNA** en el código · **CC BY** en los datos (Zenodo `10.5281/zenodo.10800787`) | **PFUS1: el primer dataset de segmentación de ecografía de suelo pélvico** (110 pacientes, 9 órganos, FPN+ResNet50) | 3 | 2025-12-01 | EMEA |
| [bcgov/moh-plr-fhir](https://github.com/bcgov/moh-plr-fhir) · `input/fsh/CodeSystems.fsh` | **Apache-2.0** | **Ministerio de Sanidad de la Columbia Británica (Canadá)**: especificación FHIR del PLR cuyo sistema de códigos incluye una entrada de incontinencia. 🥇 **Canadá aparece en este plano, y `c45` lo había declarado NO ENCONTRADO** | 6 | 2026-04-01 | North America |
| [rubyforgood/human-essentials](https://github.com/rubyforgood/human-essentials) | **MIT** (1.080 B ⇒ 1.020 B / `b854c0b41057`) | **El cimiento real por masa**: gestión de inventario de bancos de pañal/incontinencia. Rails, vivo a diario | 602 | 2026-12-18 | North America |

**11 filas, las 11 verificadas por bytes y por `ls-remote`. No hay filas de relleno.**
🔴 **Sólo DOS son permisivas y están vivas** (`human-essentials`, `ansforge`); `urogynScorer` es permisivo y
está **parado**; `mettlesolutions` es permisivo y está **muerto**; **cuatro no tienen licencia** y dos son
**copyleft de contenido**.

### La inversión de licencia que este plano exhibe, y que la flota no tenía censada

`dasolma/pfus1` publica **el código SIN licencia y los datos CON ella (CC BY)**. `financial` 43 encontró
`LICENSE-CODE` + `LICENSE-DATA` en el mismo repo; aquí la asimetría es **de signo contrario al habitual**:
normalmente el código es permisivo y el dato está cerrado. 📌 **Regla de lectura: en un plano de
investigación clínica sin challenge, el DATASET es el entregable y el código es el apéndice — y la licencia
lo delata.**

### Lo que se buscó y NO existe (hueco declarado, no silencio)

| consulta | `total_count` | lectura |
|---|---|---|
| `ICIQ questionnaire` | **0** | el instrumento global de la ICS no tiene repo propio |
| `MDS 3.0 nursing home` | **0** | **la sección H (vejiga e intestino) del instrumento obligatorio de las residencias de EEUU no tiene NI UNA implementación abierta** |
| `continence assessment` | 1 (0★, web de una clínica) | — |
| `fecal incontinence` | **2** (uno es una broma) | **la mitad fecal del plano está esencialmente vacía** |
| `interRAI` | 143, **cabeza = `interrail`** (viaje en tren europeo) | el instrumento internacional de valoración en residencias es **ilegible por colisión de subcadena con la industria del turismo** |

---

## Pase 2026-12-19 (`c47`) — plano de la **ADHERENCIA A LA MEDICACIÓN**: los cimientos del plano son **FORMATOS DE DOCUMENTO LEGISLADOS**, y el único rol 100 % permisivo es el que los implementa

> `47-P7` ✅: el fichero de licencia se **ENUMERA** con `git ls-tree -r` sobre clones
> `--bare --filter=blob:none` y **se filtra por profundidad de ruta DESPUÉS**. Adivinar habría
> fallado en **4 de 17**. Bytes leídos por `raw.githubusercontent.com`; **28.º pase sin ejecutar
> código de terceros**.

### 🥇🥇 El hallazgo estructural: donde el Estado define un **DOCUMENTO**, aparece código permisivo; donde define un **RESULTADO**, aparece analítica sin licencia; donde no define nada, aparecen apps de 0★

El plano se parte en tres según **qué** legisló el regulador, y la partición predice la licencia:

| Qué legisló el Estado | Instancia | Qué código produce | Licencia modal |
|---|---|---|---|
| **Un FORMATO DE DOCUMENTO** | 🇩🇪 *Bundeseinheitlicher Medikationsplan* (BMP, plan de medicación unificado, con código de barras 2D) · 🇯🇵 formato **JAHIS** de お薬手帳 (*okusuri techō*, libreta de medicación) | parsers, lectores, generadores | **PERMISIVA — 4 de 4** |
| **Un RESULTADO MEDIDO** | 🇺🇸 PDC → *Medication Adherence* de Part D → Star Ratings | calculadoras de métrica, pipelines de *claims* | **mezcla: MIT, GPL, NOASSERTION y AUSENCIA** |
| **Nada** | recordatorio de pastillas en general | apps móviles | **AUSENCIA (18 de 54 del censo)** |

### Cimientos del plano, verificados

| Repo | Licencia (por bytes) | ★ | Región | Qué es y por qué es cimiento |
|---|---|---|---|---|
| [`Utzel-Butzel/bmp-reader`](https://github.com/Utzel-Butzel/bmp-reader) | **MIT** (1.056 B ⇒ 1.020/`b854c0b41057`) | 2 | EMEA | Lector del **Bundeseinheitlicher Medikationsplan** alemán. Es la puerta de entrada al plan de medicación **estatutario** de Alemania |
| [`mhocquel/swift-medikationsplan`](https://github.com/mhocquel/swift-medikationsplan) | **MIT** (1.076 B ⇒ 1.020) | 2 | EMEA | Librería Swift para **parsear, serializar y transformar** planes de medicación alemanes. La pareja iOS del anterior |
| [`vivivanilla/medikationsplan-generator`](https://github.com/vivivanilla/medikationsplan-generator) | Apache-2.0 | 0 | EMEA | **Generador** del BMP: cierra el ciclo leer/escribir. Con los dos de arriba, el formato alemán está cubierto de punta a punta bajo licencia permisiva |
| [`oika/jahis-okusuri-unifier`](https://github.com/oika/jahis-okusuri-unifier) | **MIT** (1.061 B ⇒ 1.020) | 3 | APAC | 🥇 **Implementa la especificación JAHIS del お薬手帳 electrónico japonés.** **INVISIBLE AL CENSO EN INGLÉS** — es el hallazgo de `47-P12` y el primer instrumento normativo de APAC que esta KB consigue colocar |
| [`hl7germany/medikationsplanplusplus`](https://github.com/hl7germany/medikationsplanplusplus) | ⛔ ninguna (0 ficheros en el árbol) | 2 | EMEA | Correcciones técnicas al *Medikationsplan Plus*. **Normativo y NO adoptable**: léase, no se incorpore |
| [`hl7-be/medication`](https://github.com/hl7-be/medication) | **CC0-1.0** | 1 | EMEA | IG belga de medicación con `input/fsh/terminology/AdherenceStatusReason.fsh` — **el vocabulario de POR QUÉ no se toma el fármaco**, que es lo que un agente necesita para actuar y casi nadie modela |
| [`HL7/cqf-recommendations`](https://github.com/HL7/cqf-recommendations) | NOASSERTION (`LICENSE.md`) | 20 | Global | Trae `valueset-cpg-adherence-result.fsh` y `valueset-cpg-compliance-result.fsh`: **el resultado de adherencia como tipo del estándar**, no como campo ad-hoc |
| [`WorldHealthOrganization/smart-hiv`](https://github.com/WorldHealthOrganization/smart-hiv) | NOASSERTION (`LICENSE.md` **+** `input/pagecontent/license.md`) | 0 | Global | 🥇 **La OMS publica la lógica de adherencia en CQL** (`HIVD12DTLogic.cql`, `HIVIND29/32/33/34/54/55/57Logic.cql`). Push **de hoy**. Es el único cimiento del plano con alcance de salud pública global |
| [`OHDSI/DrugAdherence`](https://github.com/OHDSI/DrugAdherence) | Apache-2.0 | 0 | Global | Adherencia y persistencia sobre **OMOP CDM**. Si el cliente ya tiene OMOP, esto es el cimiento y no hay que discutirlo |
| [`famutimine/pdcscore`](https://github.com/famutimine/pdcscore) | **MIT** (1.079 B ⇒ 1.020) | 0 | North America | Cálculo eficiente del **PDC**. El cimiento del encargo de pagador |
| [`ultraub/WintEHR`](https://github.com/ultraub/WintEHR) | Apache-2.0 | 9 | Global | Trae `examples/cql/MedicationAdherence.cql`: un EHR abierto que ya **lleva la medida escrita en CQL** |

### 🔴 Lo que el censo dice sobre la licencia, y es peor que en `c46`

- **18 de 54 (33,3 %) sin fichero de licencia**, **17 MIT**, 8 Apache-2.0, 6 NOASSERTION, 4 GPL-3.0, 1 CC0.
- **De los 6 NOASSERTION, los bytes resuelven los 6 y NINGUNO es no-comercial**: 1 `stub-cran` (MIT real),
  1 `grant-aumentado` (MIT real), 1 `puntero` (CC0 incomprobable), 3 `LICENSE.md` legibles.
  ⇒ **`NOASSERTION` lleva dos pases sin esconder una cláusula NC. La regla de `c46` («lee los bytes, no
  desconfíes») se confirma y se mantiene.**
- 🔴 **El `AUSENCIA` que más duele no es de un estudiante: es de `CMSgov/qpp-measures-data`**, 95★, push de
  ayer, el repo con más estrellas del plano — **`manifiesto-sin-grant`**, estado nuevo (§`agents/top.md`).

### 🔴 Reparación de la puerta de existencia que esta KB llevaba DOS pases prescribiendo mal

`c45` descubrió que el **403 es del HOST** (`github.com`) y prescribió `curl -sI` sobre
`raw.githubusercontent.com`; `c46` lo reprodujo 4/4 y lo dio por bueno. **Este pase lo midió a escala y
encontró el defecto: `raw/HEAD/README.md` prueba UN FICHERO, no EL REPO.**

- **54 de 54 repos reales VIVOS**, pero **4 dieron `raw=404` estando vivos** —
  `BIH-CEI/MedikationsPlanOnFHIR`, `ddediu/AdhereR`, `nauzleyabedini/deprescribing`,
  `wm-watson/Medicare_Copay_Cap` — **simplemente no tienen `README.md` en la raíz de HEAD**.
- **Falso negativo del 7,4 %.** Los **2 controles inventados** fallan **los dos** canales.
- ⇒ **`3047-R3`: la puerta de EXISTENCIA es `git ls-remote --symref --exit-code` (prueba el REPO).
  `raw/HEAD/<path>` sólo sirve para verificar ESE FICHERO.** Gates `g7`-`g7d` en
  `compose/code/p47-adherence/adherence.py`.

## Pase 2026-12-23 (`c48`) — el substrato de la **NUTRICIÓN CLÍNICA**: el plano tiene **DOS cámaras**, y la que produce todo el código reutilizable **no apunta al plato**

> Censo **28 repos / 809★**. Existencia por `git ls-remote --symref --exit-code` (**28/28**),
> **3/3 controles inventados muertos**, licencia por bytes. **29.º pase sin ejecutar código de terceros.**

### 🥇🥇 El hallazgo estructural: la cámara del paciente produce proyectos de estudiante; la cámara del hospital produce el único tier medible

`c47` cerró con la hipótesis **`H-c47` — *el benchmark sigue a la CÁMARA*** y nominó este plano
precisamente porque **la comida se fotografía**. El plano tiene cámara. Pero tiene **dos**, y sólo una
produce substrato:

| cámara | dónde está | consulta | repos | techo ★ | licencia del techo |
|---|---|---|---|---|---|
| **la del plato** (teléfono del paciente) | bolsillo | `food image recognition nutrition dataset` | **15** | **9** | sin licencia |
| | | `food volume estimation nutrition` | **12** | **7** | MIT |
| | | **`dietary intake assessment image`** | 🔴 **0** | — | — |
| **la del músculo** (TC / Rx del hospital) | radiología | `sarcopenia` | **324** | **34** | `NOASSERTION` |

⇒ **La cámara que importa ya estaba dentro del flujo clínico y ya estaba pagada.** La foto del plato
produce 27 repos cuyo techo es 9★; el corte de TC produce el tier entero de imagen clínica del plano.
**Y el acto clínico exacto —`dietary intake assessment image`, medir qué porcentaje de la bandeja se
comió el paciente— tiene CERO repositorios**, pese a ser lo único que la cámara del plato podría hacer
que el hospital necesita. ⇒ **`3048-R4`: el benchmark no sigue a la cámara, sigue a la cámara que YA
ESTÁ EN EL FLUJO CLÍNICO Y YA ESTÁ REEMBOLSADA.**

### Cimientos del plano, verificados

| Repo | Licencia | Descripción | Stars | Último push | Región |
|------|----------|-------------|-------|-------------|--------|
| [`google-research-datasets/Nutrition5k`](https://github.com/google-research-datasets/Nutrition5k) | 🔴 **SIN FICHERO DE LICENCIA** | El dataset de referencia de estimación de nutrientes desde imagen de plato, de Google Research. **El 52,4 % de las estrellas del plano, y no concede nada** | 424 | **2021-06-23** | North America |
| [`Welthungerhilfe/ChildGrowthMonitor`](https://github.com/Welthungerhilfe/ChildGrowthMonitor) | GPL-3.0 | Antropometría infantil por imagen móvil (talla/peso sin báscula) para cribado de desnutrición | 85 | 2025-05-05 | Global |
| [`fk128/sarcopenia-ai`](https://github.com/fk128/sarcopenia-ai) | `NOASSERTION` | Estimación automática de masa muscular desde corte único de TC (Kanavati et al. 2020) | 34 | 2023-05-26 | EMEA |
| [`qgking/MM-CL`](https://github.com/qgking/MM-CL) | **Apache-2.0** | 🥇 **El cimiento permisivo más fuerte del plano**: aprendizaje contrastivo multimodal, sarcopenia desde Rx de cadera + datos clínicos | 18 | 2025-12-03 | APAC |
| [`sustentarea/nutritional-status`](https://github.com/sustentarea/nutritional-status) | GPL-3.0 | 🇧🇷 Pipeline de microdatos del **SISVAN**, el sistema nacional brasileño de vigilancia alimentaria y nutricional | 10 | 2025-12-15 | LATAM |
| [`csinva/clinical-rule-development`](https://github.com/csinva/clinical-rule-development) | 🔴 **SIN LICENCIA** | Corpus de desarrollo y validación de reglas de decisión clínica; incluye `nutrition-risk-screening-2002-nrs-2002.json` | 10 | 2025-07-14 | North America |
| [`WorldHealthOrganization/mnf-sdg-stunting-overweight`](https://github.com/WorldHealthOrganization/mnf-sdg-stunting-overweight) | CC-BY-4.0 | Estimaciones conjuntas UNICEF-OMS-Banco Mundial de desnutrición infantil (indicadores ODS) | 8 | 2025-05-16 | Global |
| [`AIM-KannLab/DeepSarcopenia`](https://github.com/AIM-KannLab/DeepSarcopenia) | 🔴 **SIN LICENCIA** | Evaluación automatizada de sarcopenia en cáncer de cabeza y cuello | 7 | 2023-08-24 | North America |
| [`AnuLikhithaImmadisetty/Food-Volume-And-Weight-Estimation`](https://github.com/AnuLikhithaImmadisetty/Food-Volume-And-Weight-Estimation) | **MIT** | El techo permisivo de la cámara del plato — y es un proyecto académico de 7★ | 7 | 2025-01-08 | APAC |
| [`FintelmannLabDevelopmentTeam/MuscleReferenceValuesFHS`](https://github.com/FintelmannLabDevelopmentTeam/MuscleReferenceValuesFHS) | GPL-3.0 | **Valores de referencia de músculo** derivados del Framingham Heart Study: el denominador que la sarcopenia necesita | 3 | 2023-01-13 | North America |
| [`neuromath/SpinoSarc`](https://github.com/neuromath/SpinoSarc) | `NOASSERTION` | Análisis cuantitativo de musculatura paraespinal y saco dural en RM lumbar | 3 | 2026-08-24 | EMEA |
| [`vinkius-labs/mcp-database`](https://github.com/vinkius-labs/mcp-database) | 🔴 **SIN LICENCIA** | Índice abierto de servidores MCP; incluye ficha `mcps/nutritional-risk-screening-nrs-2002.md` | 20 | 2026-10-09 | Global |

**Son 12 filas reales, verificadas vivas una por una. Ninguna fila es cabecera ni ejemplo.**

### 🔴 La inversión que este plano exhibe y la flota no tenía censada

En los 47 pases anteriores el patrón era: **el Estado define un deber ⇒ aparece código**. Aquí el deber
existe en las cuatro regiones (toda guía de acreditación hospitalaria exige cribado nutricional al
ingreso) **y el código del deber pesa 10★ en cinco repos**, mientras **437★ están en fotografiar comida,
que no se lo exige nadie.** ⇒ **la masa del plano está donde está la NOVEDAD TÉCNICA, no donde está la
obligación** — y es el inverso exacto de `c27` (rehabilitación), donde la obligación sin novedad
producía cero.

### Lo que se buscó y NO existe (hueco declarado, no silencio)

- 🔴 **`Global Leadership Initiative on Malnutrition` = 0 repositorios.** El **criterio diagnóstico de
  consenso mundial vigente** (GLIM, 2018) no tiene implementación abierta que lo nombre, y **no está
  entre las 100 calculadoras de `medical-calc-mcp`**, que sí implementa NRS-2002 y MNA.
- 🔴 **Expansiones de los instrumentos, medidas una a una:** `Malnutrition Universal Screening Tool` = **2**,
  `Mini Nutritional Assessment` = **2**, `Subjective Global Assessment` = **3**,
  `Nutritional Risk Screening` = **17**, `Short Nutritional Appetite Questionnaire` = **0**.
  **El plano es inalcanzable por su vocabulario profesional en las DOS direcciones**: el acrónimo está
  saturado (`MUST` = 93.273) y la expansión está vacía.
- 🔴 **`parenteral nutrition` = 29 repos en todo GitHub.** La terapia más cara y más peligrosa del plano
  —la que mata si la mezcla sale mal— tiene menos repos que cualquier librería de utilidades.

## Pase 2026-12-23 (`c49`) — el substrato de la **DESHIDRATACIÓN / BALANCE HÍDRICO**: el plano no tiene cimientos propios, y **la palabra que lo nombra está ocupada por un cliente TLS**

> Censo por sondas `search/repositories` con **lectura de cabezas en TODAS** (`3048-R2′`: prohibido
> declarar un token limpio por su número). Licencia por bytes. **10/10 existencias verificadas, 3/3
> controles negativos muertos.**

### Las sondas, con su `total_count` y sus cabezas leídas una por una

| sonda | `total_count` | on-plane en los 5 primeros | quién ocupa la palabra |
|---|---|---|---|
| `dehydration` | **730** | **0 / 5** | 🥇 **El cliente ACME/TLS `dehydrated`** (`letsencrypt-cloudflare-hook` 277★, `certbot-external-auth` 112★, `letsencrypt-manual-hook` 61★), un **módulo deshidratador de Redis** (64★) y una CLI de Ollama (116★) |
| `fluid balance` | **114** | **0 / 5** | **Dinámica de fluidos computacional** (PINNs, 34★), un EMR de simulación y un protocolo blockchain |
| `hidratacion` | **319** | **0 / 5** | 🥇 **`Incremental Hydration` de Angular 19** + apps de consumo para beber agua |
| `deshidratacion` | **25** | **0 / 5** | 🥇 **Agro y veterinaria**: deshidratación de **frutas**, deshidratación de **terneros**, collar IoT para ganado |
| `deshidratação` (pt) | **0** | — | **Nadie. Brasil no existe en este token.** |
| `suero oral` | **3** | 1 / 3 | Dos son el mismo trabajo escolar de «suero de plátano» |
| `hypernatremia` | **25** | 2 / 5 | Sonda limpia; techo **1★** |
| `oral rehydration` | **6** | **5 / 5** | ✅ **Sonda limpia al 100 %**, y la de menor `total_count` del censo |
| `serum osmolality` | **3** | **3 / 3** | ✅ Limpia; **las tres a 0★** |
| `dehydration elderly` | **1** | 1 / 1 | Un **mockup** declarado |
| `fluid balance chart nursing` | **1** | 1 / 1 | ✅ La perífrasis **RÉGIMEN + OBJETO**, empujada hoy |

🥇🥇🥇 **`3049-R2` — tercera industria consecutiva en que el `total_count` alto mide CAPTURA y no cobertura.**
`legal` lo enunció anteayer (`leg-3047-R4`: *273 repos : 0 útiles para `legal hold`, 3 repos : 1 útil para
`ediscovery preservation`*). Aquí: **730 : 0**, **114 : 0**, **319 : 0** frente a **6 : 5**, **3 : 3**, **1 : 1**.
⇒ **la regla se confirma fuera de su industria de origen y con seis puntos nuevos, y el número pequeño
vuelve a ser la señal buena.**

### Cimientos reales que existen (no son del plano, pero el plano se apoya en ellos)

| Repo | Licencia | Descripción | Stars | Último push | Región |
|------|----------|-------------|-------|-------------|--------|
| [u9401066/medical-calc-mcp](https://github.com/u9401066/medical-calc-mcp) | Apache-2.0 (10.177 B) | **El único cimiento on-plane**: cuatro calculadoras hídricas con test, expuestas como herramientas MCP | 5 | 2026-12-23 | APAC |
| [maziyarpanahi/openmed](https://github.com/maziyarpanahi/openmed) | Apache-2.0 (11.357 B) | NER clínico + de-identificación de PHI local-first; la capa que permite tocar notas de enfermería sin sacar datos | 6306 | 2026-12-23 | Global |
| [medplum/medplum](https://github.com/medplum/medplum) | Apache-2.0 | Backend FHIR-native. 🔴 **`osmolality` = 0 hits en su código**: el substrato de interoperabilidad **no modela este plano** | — | — | Global |
| [hapifhir/hapi-fhir](https://github.com/hapifhir/hapi-fhir) | Apache-2.0 | Servidor FHIR de referencia; el `Observation` de ingesta/diuresis hay que **definirlo**, no viene hecho | — | — | Global |
| [visnuc/clinical-calculator](https://github.com/visnuc/clinical-calculator) | MIT (1.079 B) | Fluidoterapia en hipernatremia; permisivo y vivo, pero 1★ | 1 | 2026-01-14 | APAC |

🔴 **No se alcanzan 5 cimientos ON-PLANE y se dice en vez de rellenar:** on-plane sólo hay **uno**
(`medical-calc-mcp`). Las otras cuatro filas son substrato general sanitario, marcado como tal.

## Pase 2026-12-24 (`c50`) — el substrato de la **ÚLCERA / LESIÓN POR PRESIÓN**: el canal `ls-tree` que encontró el instrumento en `c48` y `c49` **devuelve CERO aquí**, y la aljaba se enseña entera

> **Este bloque existe para pagar el suelo asimétrico `50-P2`.** El sobre prohibió expresamente la
> victoria barata: si `50-P1` salía negativo, **no puntuaba** salvo que se hiciesen `ls-tree` sobre
> **≥ 6 calculadoras generales DISTINTAS** y se registrasen **por nombre y con su recuento de ficheros**.
> Salió negativo. **Aquí están las siete, y por eso `50-P1` puntúa como REFUTADA y no como VOID.**

### Las siete aljabas, con `git ls-tree -r HEAD` y recuento real

Sonda sobre cada árbol: `braden|pressure|ulcer|norton|waterlow|decubit|bedsore`. **Clonado sin blobs
(`--filter=blob:none --no-checkout`): se leen RUTAS, no contenidos. No se ejecuta nada.**

| Repo | HEAD | Ficheros | Rutas del plano |
|---|---|---|---|
| [u9401066/medical-calc-mcp](https://github.com/u9401066/medical-calc-mcp) | `7c11fed` | **560** | 🔴 **0** |
| [OATH-md/OathMCP](https://github.com/OATH-md/OathMCP) | — | **415** | 🔴 **0** |
| [OpenClinicalAI/clinicalai-mcp](https://github.com/OpenClinicalAI/clinicalai-mcp) | — | **162** | 🔴 **0** |
| [NahButch/caliper-mcp](https://github.com/NahButch/caliper-mcp) | — | **84** | 🔴 **0** |
| [Cicatriiz/healthcare-mcp-public](https://github.com/Cicatriiz/healthcare-mcp-public) | — | **38** | 🔴 **0** |
| [LabSlope/labslope-mcp](https://github.com/LabSlope/labslope-mcp) | — | **10** | 🔴 **0** |
| [arkangelai/mcp](https://github.com/arkangelai/mcp) | — | **9** | 🔴 **0** |
| **TOTAL** | | **1.278** | 🔴 **0** |

🥇🥇🥇 **Y la explicación, que vale más que el recuento: el canal de `c48`/`c49` no es general — sirve
para planos cuyo instrumento es una FÓRMULA DE LABORATORIO.** `medical-calc-mcp` trae
`serum_osmolality.py`, `free_water_deficit.py`, `corrected_sodium.py`, `osmolar_gap.py` — **sodio, glucosa,
urea: entran números de un analizador y sale un número.** La escala de Braden **no es eso**: son **seis
subescalas ordinales que un profesional OBSERVA a pie de cama** (percepción sensorial, humedad, actividad,
movilidad, nutrición, fricción). **Una calculadora alimentada por el laboratorio no tiene ninguna razón
para traerla.** ⇒ **`3050-R1`: antes de aplicar el canal `ls-tree` a un plano, preguntar si su instrumento
se ALIMENTA DE UNA ANALÍTICA o de una OBSERVACIÓN. Si es observación, el canal no aplica y hay que decirlo
en vez de gastar siete clones.**

### Cimientos reales del plano (no son del plano, pero el plano se apoya en ellos)

- **[maziyarpanahi/openmed](https://github.com/maziyarpanahi/openmed)** — Apache-2.0, **~6.300★**,
  NER clínico y de-identificación de PHI *local-first*. Sigue siendo el repo sanitario con más tracción
  medido por esta KB. **Cualquier receta de este plano que toque una nota de enfermería lo necesita.**
- **[SOCR/PressureInjuryPrediction](https://github.com/SOCR/PressureInjuryPrediction)** — LGPL-3.0
  (**7.652 B**, `e3a994d82e64`). **El único cimiento del plano con respaldo institucional** (Univ. de
  Michigan) y es copyleft débil.
- **eCQM `CMS826v3` «Hospital Harm – Pressure Injury»** — **no es un repo**: es una medida electrónica de
  calidad publicada por eCQI para el año de medición **2026** (`cms0826v3`, con `v1` en 2025 y `v2` en
  2025/2026). 🔑 **Es el cimiento REAL del plano en North America y vive como ESPECIFICACIÓN, no como
  código abierto.** Hay un `Measure-CMS826HHPIFHIR.json` publicado en el registro FHIR de eCQI
  (`packages2.fhir.org`) ⇒ **el artefacto FHIR existe y es la pieza que un engagement debe implementar.**
- **Guía internacional EPUAP/NPIAP/PPPIA, 4.ª edición (2026)** — **descargable gratis y NO reimprimible**
  (ver `verticals/solutions.md`). **Es norma de lectura libre y de reutilización prohibida**, que para una
  KB que audita licencias es el caso límite: **acceso abierto ≠ derecho de uso.**

### Lo que se buscó y NO existe (hueco declarado, nunca silencio)

- **Ningún servidor MCP de úlcera/lesión por presión**: las siete calculadoras generales dan **0 rutas**, y
  `pressure injury license:apache-2.0` devuelve **1 repo** que resulta ser de **presión de conducción
  pulmonar y potencia mecánica** (ventilación), no de úlceras. **El plano no tiene capa MCP.**
- **Ningún repo de los cuerpos de norma.** La sonda `NPIAP` da **9 repos** y **0/9 son el NPIAP**: el captor
  es `npiapp` / «NPI API» (el identificador de proveedor de EE. UU.), **tal como `c49` ya lo midió. Reproduce.**
- **Ningún estadificador permisivo, vivo y con tests**: el único permisivo (`yunvleetp`, Apache-2.0) está a
  **0★ y sin push desde 2023**. **`45-P4` sobrevive a su SEXTA confirmación — pero por los calificativos
  «vivo» y «con tests», no por «permisivo», que este pase REFUTA.**

## Pase 2026-12-24 (`c51`) — el substrato de la **CAÍDA DEL PACIENTE HOSPITALIZADO**: 🥇🥇🥇 **`search/repositories` dice CERO y `search/code` dice 545 — el canal que esta KB lleva 51 pases usando NO VE el substrato de este plano**

> Licencia **verificada por bytes**; existencia por `git ls-remote` (**29/29 vivas**).
> **Control canónico en el lote** (`48-L3`: sin control, un *off-by-one* es invisible):
> `TauricResearch/TradingAgents` y `yunvleetp/Pressure-Ulcer-Staging-pytorch` = **11.357 B
> `c71d239df917`** los dos, **al byte**. 6.ª reproducción independiente de la flota. El contador es sano.

### 🥇🥇🥇 El fallo de canal, medido en una sola cifra

La medida que impone el deber en North America se llama **`CMS1017`** (*Hospital Harm – Falls with Injury*).

| canal | consulta | resultado |
|---|---|---|
| `search/repositories` | `"CMS1017"` y `CMS1017` | 🔴 **0** |
| `search/repositories` | `"Falls with Injury"` | 🔴 **0** |
| **`search/code`** | `CMS1017` | ✅ **545 ficheros** |

🔑 **`3051-R4`: `search/repositories` indexa nombre, descripción, README y *topics*; NO indexa el
contenido de los ficheros.** Un artefacto normativo vive **dentro** de repos cuyo nombre no lo menciona, así
que **toda estimación de «este plano no tiene implementaciones» hecha con `search/repositories` sobre un
identificador de norma es un ARTEFACTO DEL CANAL.** Es la generalización —y el abaratamiento— del canal
`ls-tree` que `c48` y `c49` usaron a mano: `search/code` hace lo mismo sobre todo GitHub en una consulta.
⚠️ **Esto pone en duda los ceros de identificador normativo de pases anteriores** (`CMS826v3` en `c50`,
`CMS0139`, etc.): **se midieron por el canal que no ve dentro de los ficheros.**

### Quién implementa de verdad la medida del plano (`search/code`, agrupado por repo)

| Repo | Licencia (bytes verificados) | Hits `CMS1017` | Qué es | Stars | Push | Región |
|------|------------------------------|---------------|--------|-------|------|--------|
| [fhir4ds/fhir4ds](https://github.com/fhir4ds/fhir4ds) | **AGPL-3.0** · 32.387 B `ce3fb82d9ee8` | **75** | Motor de medidas de calidad digitales sobre FHIR; trae `dqm/AGENTS.md` | 12 | **2026-12-24** | Global |
| [cqframework/ecqm-content-qicore-2025](https://github.com/cqframework/ecqm-content-qicore-2025) | **CC0-1.0** · 7.048 B `a2010f343487` | **62** | 🥇 Contenido oficial de eCQM sobre QI-Core, **dominio público** | 3 | 2026-05-13 | North America |
| [cqframework/dqm-content-cms-2025](https://github.com/cqframework/dqm-content-cms-2025) | **CC0-1.0** · 7.048 B `a2010f343487` | **23** | Borrador de las dQM digitales de CMS; **byte-idéntico al anterior** | 1 | 2026-12-10 | North America |
| [projecttacoma/deqm-test-kit](https://github.com/projecttacoma/deqm-test-kit) | **Apache-2.0** · 11.357 B `b40930bbcf80` | **5** | Batería de tests de las operaciones DEQM | 0 | 2026-09-22 | North America |
| [openemr/openemr](https://github.com/openemr/openemr) | GPL-3.0 | **4** | 🥇 **El EMR abierto más implantado del mundo YA trae la medida**: `tests/.../Cqm/Parity/fixtures/2026/CMS1017v2.json` y el `v1` de 2025, más dos `*_upgrade.sql` | — | — | Global |
| [FHIR-IQ/openquality](https://github.com/FHIR-IQ/openquality) | **MIT** · 1.070 B `8d765026b0c8` | **4** | Registro abierto de medidas en CQL / SQL / SQL-on-FHIR | 5 | **2026-12-24** | North America |
| [Bellese/Lenny](https://github.com/Bellese/Lenny) | **Apache-2.0** · 11.294 B `8cd3ca0b4715` | **4** | Estado de medidas de *connectathon* | 0 | — | North America |
| [MeasureAuthoringTool/madie-cypress](https://github.com/MeasureAuthoringTool/madie-cypress) | **SIN FICHERO** (66 sondas) | **3** | Tests del *Measure Authoring Tool* **oficial**; sin concesión legible | 0 | — | North America |

🔑 **Lectura vendible: el substrato del deber de este plano es PERMISIVO Y OFICIAL** — el contenido
normativo es **CC0 (dominio público)** y hay un registro **MIT** vivo encima. **Lo que no existe es la capa
clínica**, no la de cumplimiento.

### La aljaba completa — `51-P2` exige enseñarla, con `total_count` y entre comillas

| sonda (entre comillas) | `total_count` | captor / lectura |
|---|---|---|
| `"fall risk"` | **356** | cabeza = **obra de construcción** (43★); el nº 3 es **caída del CABELLO** (*hair fall*) |
| `"fall prevention"` | **158** | techo **5★**; 9/10 sin licencia |
| `"patient fall"` | **62** | todo **detección por visión**, nada de escala |
| `"hendrich"` | **47** | 🔴 **10/10 el APELLIDO**; 8/10 de **un solo estudiante**. Réplica exacta de `50-P5` |
| `"fall risk assessment"` | **38** | techo **3★**, el mejor sin push desde 2024 |
| `"bed exit"` | **33** | el sustrato **físico** del plano, compartido con `c50` |
| `"timed up and go"` | **18** | techo **4★**, sin push desde 2019 |
| `"risco de queda"` | **17** | 🥇 **6/10 NO son clínicos**: queda de **energía**, de **debêntures**, de **raios**, de **pontos** |
| `"escala de morse"` | **4** | 🥇 **4/4 brasileños · 4/4 a 0★ · 4/4 SIN LICENCIA** |
| `"prevencion de caidas"` | **4** | — |
| `"inpatient falls"` | **2** | 🔴 **el término clínico EXACTO del plano: dos repos, ambos 0★, ambos sin licencia** |
| `"morse fall scale"` | **0** | 🔴 **el instrumento que nombra el plano no existe como repo** |
| `"CMS1017"` / `"Falls with Injury"` | **0 / 0** | 🔴 y `search/code` da **545**. Ver `3051-R4` |

**13 sondas entre comillas registradas con su `total_count` ⇒ `51-P2` PAGADO** (el suelo pedía ≥ 8).

### ⛔ Lo que NO se pudo comprobar y se declara

- **`3051-G2`** — **No se sondeó el plano bajo `Johns Hopkins Fall Risk`, `Schmid` ni `Tinetti`.** Se midió
  Morse, STRATIFY y Hendrich. **No es lo mismo y no se mezcla.**
- **`3051-G3`** — **De los 545 hits de `search/code` se leyeron 3 páginas (300).** El agrupado por repo es
  de esa muestra; **la cola larga no está leída.**
- **`3051-G7`** — **La muestra de 19 repos on-plane se eligió A MANO** sobre 16 sondas. **No es censo
  exhaustivo.**

## Pase 2026-12-24 (`c52`) — el substrato de la **CONTENCIÓN FÍSICA / SUJECIÓN**: 🥇🥇🥇 **la deuda que `c51` abrió se paga y el resultado es PEOR que lo que `c51` esperaba: cambiar de canal no arregla el cero, lo cambia por un CAPTOR**

### 🪃 La aljaba entera, con denominador visible (`52-P2`)

`3050-R6`: **todas entre comillas.** 12 sondas distintas, `total_count` registrado por nombre.
**Suelo cumplido: 12 ≥ 8**, así que `52-P1` puntúa en vez de declararse VOID.

| sonda (`search/repositories`) | `total_count` |
|---|---|
| `"physical restraint"` | **5** |
| `"physical restraints"` | **5** |
| `"restraint reduction"` | **1** |
| `"bed exit alarm"` | **2** |
| `"seclusion and restraint"` | **0** |
| `"chemical restraint"` | **0** |
| `"patient restraint"` | **0** |
| `"restraint free"` | **0** |
| `"sujeción mecánica"` | **0** |
| `"contención mecánica"` | **0** |
| `"restrição física"` | **0** |
| `"contenção mecânica"` | **0** |

### 🥇🥇🥇 `52-P3` REFUTADA, y la refutación vale más que el acierto

`c51` nominó como **trabajo de mayor valor disponible** re-medir con `search/code` los ceros de
identificador normativo de esta KB, y predijo que **≥ 50 %** dejarían de ser cero. Denominador cerrado al
sellar: **5 identificadores.** Medido en los **dos** canales y **leyendo las cabezas**, no sólo el contador:

| identificador | `search/repositories` | `search/code` | cabezas reales | ¿cambia de verdad? |
|---|---|---|---|---|
| `CMS826v3` | 0 | **30** (ex-KB) | `cqframework/…/CMS826FHIRHHPI.cql`, `openemr/sql/*_upgrade.sql` | ✅ **SÍ — el cero era FALSO** |
| `CMS826` | 0 | **3.084** | `cqframework`, `fhir4ds`, `openemr` | ✅ **SÍ** |
| `PSI 03` | 21 | 789 | 🔴 `pandoc/data/docbook-entities.txt`, tablas de entidades HTML de PHP — **es la entidad `&psi;`** | 🔴 **NO: captor puro** |
| `PSI90` | 0 | 2.100 | 🔴 `barbagroup/petibm-rollingpitching/runs/…_psi90/` — **es el ángulo de cabeceo ψ = 90°** | 🔴 **NO: captor puro** |
| `CMS0139` | 0 | 33 | 🔴 `KEGG-DATA/kegg/cms.txt`, `users.txt`, clustering de ARN | 🔴 **NO: captor puro** |

**2 de 5 = 40 % < 50 % ⇒ `52-P3` es FALSA.** Y la lectura ingenua —*«5/5 dejaron de ser cero, 100 %»*— es
**exactamente lo que `3051-R4` habría producido**, y es errónea. **Leer las cabezas la bajó de 100 % a 40 %.**

🔑 **`3052-R2`: cambiar `search/repositories` por `search/code` NO paga la deuda de `c51` — sustituye un
SUBCONTEO por un CAPTOR.** Los dos canales miden cosas distintas y **ninguno mide la capa de
implementación de una norma**: el primero no indexa contenido; el segundo, sobre un identificador
normativo, devuelve mayoritariamente **el texto de la norma depositado en volcados legales**
(`divegeek/utahcode`, `lexifina/lean-us-law`, `legalize-dev/legalize-es`, políticas de distritos
escolares) **y hasta una ficha de rol de Pathfinder.** El discriminante que sí funciona es la **RUTA**:
una implementación real de un eCQM vive en **`.cql`**; un volcado de ley vive en `.txt`/`.md`.

### 🥇🥇 `3052-R3` — ESTA KB SE CUENTA A SÍ MISMA, y el sesgo es máximo donde más duele

| sonda | total | con `-repo:gmilano/healthcare-kb` | **propios** | contaminación |
|---|---|---|---|---|
| `"CMS826v3"` | 33 | 30 | **3** | **9,1 %** |
| `"CMS1017"` | 549 | 545 | **3** | 0,7 % |
| `"physical restraint"` | 22.048 | 22.048 | 0 | 0 % |

🔑 **Al publicar sus medidas en un repo público, esta KB se convirtió en término de su propia población.
La contaminación es del 9,1 % en un identificador RARO y de ~0 % en uno común — es decir, es MÁXIMA
exactamente donde la medida es más preciosa.** Remedio de una sola palabra: **`-repo:gmilano/healthcare-kb`
en toda sonda de `search/code`**, desde este pase.
⚠️ **Límite honesto:** `549 − 3 = 546`, pero el qualifier negativo devuelve **545**. **La aritmética no
cierra por 1** y no se fuerza: es inconsistencia del índice (consistencia eventual), y se declara.
Además, `c51` publicó **545** cuando la KB aún no había publicado el término: **aquel 545 era limpio, y el
de hoy ya no lo sería sin el qualifier.**

### El substrato REAL del plano, y es de dominio público

| Repo | Licencia (bytes, verbo) | Descripción | Stars | Push | Región |
|------|------------------------|-------------|-------|------|--------|
| [cqframework/ecqm-content-qicore-2025](https://github.com/cqframework/ecqm-content-qicore-2025) | CC0-1.0 (7.048 B) | CQL autoritativo de los eCQM de CMS. **`restraint` = 0 en TODA la organización** | 3 | 2026-05-13 | North America |
| [cqframework/ecqm-content-cms-2025](https://github.com/cqframework/ecqm-content-cms-2025) | CC0-1.0 (7.048 B) | Idem, línea CMS. **Mismo fichero de licencia byte a byte** (`a2010f343487`) | 6 | 2025-09-06 | North America |
| [kauesp0007/calculadoras-de-enfermagem](https://github.com/kauesp0007/calculadoras-de-enfermagem) | MIT (1.064 B) | 43 locales; `morse.html`; **23 ficheros con `contenção`**, entre ellos el texto de **COFEN 746/2024** | 0 | 2026-10-27 | LATAM |
| [Licitei/precedentes](https://github.com/Licitei/precedentes) | *(no censada por bytes en este pase — se dice)* | Volcado de precedentes de tribunales brasileños; trae `tribunais/CFM/pareceres/cfm-parecer-40-2003.md` | — | — | LATAM |

🥇 **El substrato de la capa de medida de calidad lleva 52 pases existiendo en CC0 y esta KB lo declaró
ausente dos pases seguidos.** `CMS1017` (caídas, `c51`) y `CMS826` (úlcera, `c50`) **tienen su CQL
autoritativo publicado en dominio público** en `cqframework`. **Es el repo fundacional más adoptable que
este KB ha encontrado para la capa de medida — y se encontró pagando una deuda, no buscando repos.**

### 🔴 Y el cero de ESTE plano SOBREVIVE al cambio de canal

| sonda | canal | resultado |
|---|---|---|
| `"restraint" org:cqframework` | `search/code` | **0** |
| `"restraint" repo:openemr/openemr` | `search/code` | **0** |
| `"restraint"` / `"seclusion"` en `openmrs-core`, `bahmni-core`, `medplum`, `care` | `search/code` | **0 / 0** |
| **CONTROL** `"CMS826" repo:openemr/openemr` | `search/code` | ✅ **5** |
| **CONTROL** `"patient" repo:openemr/openemr` | `search/code` | ✅ **4.464** |

🔑 **Los controles disparan, así que el cero es REAL y no un fallo de qualifier** (`financial` `48-L3`:
*un cero sin control en el lote es invisible*). ⇒ **`52-P5` CONFIRMADA: no existe implementación permisiva
de la medida de contención, y no existe porque CMS la está RETIRANDO** (ver `intel/market.md`).
