---
industry: healthcare
region: Global
updated: 2026-12-24
---

# 🏭 Verticales de partida — Healthcare

> Plataformas verticales reales y en producción, customizables con una capa agéntica arriba.
> Modelo: partir de algo que ya funciona clínicamente, no construir el EMR de cero.
> Licencia verificada por bytes. Última verificación: 2026-11-21.
>
> Este archivo **estaba vacío** en el remoto (`| — | — | — | — | Por completar |`). Primer contenido real.

## Plataformas recomendadas

| Plataforma | Licencia | URL | Stack | Caso de uso | Región |
|------------|----------|-----|-------|-------------|--------|
| OpenEMR | GPL-3.0 | [openemr/openemr](https://github.com/openemr/openemr) | PHP + MySQL | EMR completo **certificado ONC** con gestión de consulta y facturación; 5614★. El más completo funcionalmente | Global |
| OpenMRS | MPL-2.0 + Healthcare Disclaimer | [openmrs/openmrs-core](https://github.com/openmrs/openmrs-core) | Java + React | Plataforma EMR modular pensada para **construir encima**, no para usar tal cual; base de despliegues nacionales | Global |
| Medplum | Apache-2.0 | [medplum/medplum](https://github.com/medplum/medplum) | TypeScript | Backend FHIR-native con auth, bots y subscripciones; **la licencia más permisiva del grupo** | Global |
| Mirth Connect | MPL-2.0 | [nextgenhealthcare/connect](https://github.com/nextgenhealthcare/connect) | Java | Motor de integración HL7v2/FHIR/X12; el bus de mensajería hospitalario de facto; 1220★ | Global |
| dcm4chee Archive 5 | MPL-1.1 | [dcm4che/dcm4chee-arc-light](https://github.com/dcm4che/dcm4chee-arc-light) | Java + WildFly | Archivo DICOM / PACS de grado producción; 508★ | Global |
| Bahmni | MPL-2.0 | [bahmni/bahmni-core](https://github.com/bahmni/bahmni-core) | Java + OpenMRS + Odoo + dcm4chee | Distribución hospitalaria completa (EMR + ERP + PACS) para entornos de recursos limitados | Global |
| OpenELIS Global 2 | MPL-2.0 | [I-TECH-UW/OpenELIS-Global-2](https://github.com/I-TECH-UW/OpenELIS-Global-2) | Java + React | LIS (sistema de información de laboratorio) usado en programas de salud pública | Global |
| CARE | MIT | [ohcnetwork/care](https://github.com/ohcnetwork/care) | Python/Django | Gestión de capacidad hospitalaria y teleconsulta; **Digital Public Good**, nacido en India; 426★ | APAC |
| OHDSI ATLAS | Apache-2.0 | [OHDSI/Atlas](https://github.com/OHDSI/Atlas) | Java + JS | Analítica observacional y definición de cohortes sobre OMOP | Global |
| openIMIS | AGPL-3.0 | [openimis/openimis-be_py](https://github.com/openimis/openimis-be_py) | Python/Django | Gestión de seguros y claims de salud para sistemas públicos; respaldo de cooperación suiza/alemana | Global |
| open-health-sync | AGPL-3.0 | [soma-intelligence/open-health-sync](https://github.com/soma-intelligence/open-health-sync) | TypeScript | Sincronización de datos de salud entre fuentes; 71★, activo | Global |
| Frappe/Marley Health | GPL-3.0 (declarada en README) | [frappe/health](https://github.com/frappe/health) | Python/Frappe | HIS sobre el framework Frappe/ERPNext. **Ojo: el proyecto fue renombrado a "Marley Health"** y no hay archivo LICENSE en la raíz | Global |

### Lectura de licencias para esta tabla

- **Apache-2.0 / MIT (Medplum, CARE, ATLAS)** — se puede vendorizar y entregar al cliente sin fricción.
- **MPL-2.0 (OpenMRS, Mirth, Bahmni, OpenELIS)** — copyleft *por archivo*. Modificar el núcleo obliga a
  publicar esos archivos; **construir módulos al lado no contamina**. Es el patrón de OpenMRS por diseño.
- **GPL-3.0 / AGPL-3.0 (OpenEMR, openIMIS, open-health-sync, Marley)** — AGPL alcanza el uso en red.
  Para estos, la arquitectura sana es *agente al lado, no fork*: hablar con su API FHIR/REST y dejar
  la plataforma intacta. Así el entregable del cliente no hereda la obligación.
- **MPL-1.1 (dcm4chee)** — declarada en el README, **sin archivo LICENSE** en la raíz. Usable como
  servicio; pedir el fix de una línea upstream antes de vendorizar.

### Correcciones de slug y licencia respecto de ciclos anteriores

| Lo que se registró antes | Medición de este pase |
|--------------------------|------------------------|
| `Bahmni (AGPL-3.0)` | El LICENSE de [bahmni/bahmni-core](https://github.com/bahmni/bahmni-core) son 18072 B de **MPL-2.0** + disclaimer sanitario. Los listicles dicen AGPL; el archivo manda |
| `bahmni/openmrs-module-bahmnicore` | Slug muerto (refs=0). El real es `bahmni/bahmni-core` |
| `OpenELIS` (sin slug) | El slug real es `I-TECH-UW/OpenELIS-Global-2`; `OpenELIS-Global/OpenELIS-Global-2` tiene refs=0 |
| `MirthConnect (MPL-2.0)` | **Correcto**, y ahora byte-verificado: el LICENSE abre con *"Copyright (c) NextGen Healthcare. All rights reserved."* seguido del texto completo de MPL 2.0. El encabezado del vendor no cambia la licencia |
| `LibreHealthIO/lh-ehr` | Existe pero **sin archivo de licencia** y sin sección de licencia en el README; el upstream vivo está en GitLab. Degradado, no recomendado |

## Cómo customizar con AI (concreto, no genérico)

El error de arquitectura más común es forkear el EMR. No hace falta y, con GPL/AGPL, es caro.

1. **Hablar FHIR, no SQL.** OpenEMR, OpenMRS y Medplum exponen FHIR R4. El agente nunca toca la base.
2. **Poner un servidor MCP delante del FHIR.** [wso2/fhir-mcp-server](https://github.com/wso2/fhir-mcp-server)
   (Apache-2.0) o [the-momentum/fhir-mcp-server](https://github.com/the-momentum/fhir-mcp-server) (MIT)
   convierten los recursos FHIR en herramientas tipadas. Esto es lo que evita que el agente invente campos.
3. **De-identificar antes de salir del perímetro.** [openmed](https://github.com/maziyarpanahi/openmed)
   (Apache-2.0) corre local: NER clínico + PII de-ID antes de cualquier llamada a un LLM externo.
4. **Desarrollar contra pacientes sintéticos.** [synthea](https://github.com/synthetichealth/synthea)
   carga historias completas en el servidor FHIR: se construye y demuestra sin un solo dato real.
5. **Aprobación humana en todo paso consecuente.** El patrón de
   [Hospilot](https://github.com/Carer-Healthcare-AI/Hospilot) (MIT) sobre el FHIR de OpenEMR es la
   referencia: orquestación multi-agente con humano aprobando cada acción con efecto clínico.
6. **Dejar la traza desde el día uno.** Es requisito regulatorio en al menos tres regiones
   (ver `intel/market.md`), no una mejora opcional.

---

## Pase 2026-11-22 — el patrón «Odoo» no se traslada a salud

El guion de esta KB pide plataformas al estilo de Odoo para ERP: sistemas reales,
personalizables, con IA encima. **En salud ese patrón falla, y conviene decirlo antes de que
alguien lo prometa en una propuesta.**

Odoo *core* es open source, pero los módulos sanitarios de su marketplace **no lo son**: se
distribuyen bajo «Odoo Proprietary License v1.0» o, en el mejor caso, LGPL-3
(`ts_health`). Revisado el catálogo de módulos de salud de las versiones 10 a 19
(`pragtech_medical`, `oehealth`, `healthcare_management`, `abs_hospital_management_community`,
`healthcare_management_system_knk`, `tvs_hms`): son add-ons de terceros con licencia por
módulo, no una base comunitaria. **Un *engagement* que planee «Odoo + IA» para un hospital
hereda una licencia propietaria por cada módulo clínico.**

La alternativa correcta en salud no es un ERP con módulo médico, sino un sistema clínico
dedicado. Los que sí cumplen el criterio:

| Plataforma | Licencia | Bytes | Qué es | Stars / refs | Región |
|-----------|----------|-------|--------|--------------|--------|
| [medplum/medplum](https://github.com/medplum/medplum) | Apache-2.0 | 9765 | Backend FHIR-native con 1029 forks; **la base permisiva más adoptable para construir encima** | 2812★ / refs=9471 | Global |
| [openemr/openemr](https://github.com/openemr/openemr) | GPL-3.0 | — | EMR certificado ONC, el más instalado; consumir su FHIR, **no forkearlo** | 5618★ | Global |
| [DIGI-UW/OpenELIS-Global-2](https://github.com/DIGI-UW/OpenELIS-Global-2) | MPL-2.0 | 16727 | LIS de laboratorio de referencia; slug canónico nuevo | 294★ / refs=4795 | Global |
| [hmislk/hmis](https://github.com/hmislk/hmis) | GPL-3.0 | 35149 | HMIS hospitalario completo de Sri Lanka; **refs=12900**, actividad diaria | 245★ | APAC |
| [ZainZhao/HIS](https://github.com/ZainZhao/HIS) | Apache-2.0 | 11357 | Sistema de información hospitalaria completo, origen China; sin push desde 2025-02 | 1642★ | APAC |
| [IHTSDO/snowstorm](https://github.com/IHTSDO/snowstorm) | Apache-2.0 | 9939 | Servidor de terminología oficial de SNOMED International | 401★ | Global |
| [b2ihealthcare/snow-owl](https://github.com/b2ihealthcare/snow-owl) | Apache-2.0 | 11357 | Servidor de terminología multi-esquema con autoría | 292★ | Global |

### La regla de personalización, por licencia

| Licencia de la plataforma | Cómo se le pone IA encima |
|---------------------------|---------------------------|
| **Apache-2.0 / MIT** (medplum, snowstorm, snow-owl, ZainZhao/HIS) | Fork o dependencia directa. Sin restricción en el entregable. |
| **MPL-2.0** (OpenELIS, OpenMRS, Bahmni, Mirth) | Copyleft **por fichero**: añadir ficheros nuevos es seguro; modificar los suyos obliga a publicar esos ficheros. Arquitectura: módulos nuevos, no parches. |
| **GPL-3.0 / AGPL-3.0** (OpenEMR, hmis, GNU Health, openIMIS) | **No incorporar al entregable.** Consumir su API FHIR/REST desde un proceso separado. Es el patrón P2 y existe precisamente por esto. |
| **Odoo Proprietary v1.0** (módulos de salud de Odoo) | Fuera del perímetro. No hay forma de cumplir y entregar código abierto. |

> Y la advertencia que atraviesa todo lo anterior: la licencia de la plataforma **no cubre el
> contenido de terminología**. Un despliegue de snowstorm es Apache-2.0; el SNOMED CT que
> sirve necesita Licencia de Afiliado, una por país. Ver la tabla de conjuntos de códigos en
> `repos/foundations.md`.

---

## Pase 2026-11-25 — dos verticales reales que faltaban: salud pública y PACS

El guion de esta tarea pide «plataformas reales tipo Odoo que se puedan personalizar con IA
encima». El ciclo 6 demostró que **Odoo no se traslada a sanidad** (sus módulos clínicos son de
terceros con licencia propietaria o LGPL por módulo). Este pase aporta los dos sistemas que sí
cumplen ese papel y que la KB no tenía.

### DHIS2 — el equivalente sanitario real del patrón «plataforma personalizable»

| Plataforma | Repo | Licencia | ★/forks | Qué es y por qué encaja |
|---|---|---|---|---|
| DHIS2 | [dhis2/dhis2-core](https://github.com/dhis2/dhis2-core) | **BSD-3-Clause** (1517 B, Univ. de Oslo) | 361★/411f | Sistema de información sanitaria usado por los **ministerios de salud de más de 80 países**. Modelo de datos configurable por metadatos y **API de aplicaciones**: se le añaden módulos sin bifurcar el núcleo — exactamente el patrón que se buscaba en un ERP |
| DHIS2 Android Capture | [dhis2/dhis2-android-capture-app](https://github.com/dhis2/dhis2-android-capture-app) | BSD-3-Clause | 66★/142f | Captura en campo **sin conexión**, con sincronización posterior |
| CommCare HQ | [dimagi/commcare-hq](https://github.com/dimagi/commcare-hq) | BSD-3-Clause (1532 B) | 527★/240f | Plataforma de trabajadores comunitarios de salud; despliegues grandes en Asia del Sur y África |
| Bahmni | [Bahmni/openmrs-module-bahmniapps](https://github.com/Bahmni/openmrs-module-bahmniapps) | **MPL-2.0** (18072 B) | 160★/**336f** | Distribución clínica completa (HIS) sobre OpenMRS: consulta, farmacia, laboratorio, facturación. Razón 0,48 = se despliega de verdad. Copyleft débil por fichero: compatible con trabajo comercial encima |

**Por qué BSD-3 importa aquí más que en otros sitios:** el comprador de DHIS2 es un ministerio,
y la licencia BSD-3 permite entregar un módulo propietario encima sin obligación de liberarlo.
Es la combinación más limpia de toda la sanidad abierta: **plataforma permisiva + comprador
institucional + hueco de IA sin cubrir**. Las cifras de países varían por fuente (>80 en el
registro de Digital Public Goods y en el BID para uso ministerial, >100 en la web del propio
proyecto): usar **«más de 80 países»**, que es la cifra referida a ministerios.

### El *stack* PACS como vertical personalizable

Un servicio de imagen completo se compone hoy con piezas abiertas, pero **la frontera de
licencia cae en medio del stack** y eso decide la arquitectura (ver P13 en `compose/patterns.md`):

| Capa | Pieza | Licencia | ¿Dentro del producto? |
|---|---|---|---|
| Visor | [OHIF/Viewers](https://github.com/OHIF/Viewers) + [cornerstone3D](https://github.com/cornerstonejs/cornerstone3D) | MIT | **Sí** — se puede empotrar y modificar |
| Modelo / inferencia | [MONAI](https://github.com/Project-MONAI/MONAI), [nnU-Net](https://github.com/MIC-DKFZ/nnUNet), [TotalSegmentator](https://github.com/wasserth/TotalSegmentator) | Apache-2.0 | **Sí** |
| Empaquetado de inferencia | [monai-deploy-app-sdk](https://github.com/Project-MONAI/monai-deploy-app-sdk) | Apache-2.0 | **Sí** |
| Normalización de la salida | [QIICR/dcmqi](https://github.com/QIICR/dcmqi) | BSD-3-Clause | **Sí** |
| Etiquetado | [MONAILabel](https://github.com/Project-MONAI/MONAILabel) | Apache-2.0 | **Sí** |
| **Archivo / PACS** | [Orthanc](https://github.com/jodogne/OrthancMirror) | ⚠️ **GPL-3.0** | **No** — sólo como proceso separado tras DICOMweb |
| **Toolkit de grado industrial** | [dcm4che](https://github.com/dcm4che/dcm4che) | ⚠️ MPL | Sólo sin modificar sus ficheros |

### Recordatorio del ciclo 6 que este pase vuelve a confirmar

> Comprobar la licencia **del módulo**, no la del núcleo. Se cumplió otra vez aquí: el metadato
> de GitHub daba `NOASSERTION` para `pydicom`, `Slicer`, `dcm4che` y `Bahmni`, y abrir el fichero
> dio cuatro respuestas distintas — MIT con porciones, acuerdo propio del Brigham, MPL 1.1 y
> MPL-2.0. Cuatro de cuatro habrían sido mal clasificadas confiando en el metadato.

---

## Pase 2026-11-25 (c8) — plataformas de uso secundario del dato, personalizables con IA encima

El criterio de este fichero es el de Odoo/OpenMRS/Moodle: **sistema real, instalable, con
comunidad, que se personaliza y encima del cual se pone IA**. Las tres de abajo cumplen y
ninguna estaba en la KB. Medidas 2026-11-25, licencia abierta por fichero.

| Plataforma | Repo | Licencia | ★/forks | Qué es y por qué entra |
|---|---|---|---|---|
| **OHDSI Broadsea** | [OHDSI/Broadsea](https://github.com/OHDSI/Broadsea) | Apache-2.0 (11358 B) | 94★/81f | **El «Odoo» del dato observacional**: un `docker compose up` levanta Atlas + WebAPI + HADES + base de datos con el CDM. Es el punto de entrada de un nodo de uso secundario y lo que convierte OMOP de especificación en sistema desplegable |
| **Atlas** | [OHDSI/Atlas](https://github.com/OHDSI/Atlas) | Apache-2.0 (11358 B) | 340★/155f | La aplicación con la que un epidemiólogo define cohortes y caracteriza poblaciones sin escribir SQL. Es la superficie donde un copiloto aporta valor inmediato: **Criteria2Query ya hace texto→cohorte y es Apache-2.0** |
| **Galaxy** | [galaxyproject/galaxy](https://github.com/galaxyproject/galaxy) | **MIT** (1590 B) | 1 902★/**1 196f** | Plataforma de análisis bioinformático con interfaz web, gestión de herramientas y trazabilidad de ejecución. Razón **1,59** = se despliega de verdad. ⚠️ Se le atribuye a menudo Academic Free License: **el fichero dice MIT**, verificado |

### Lo que estas tres cambian en una propuesta

Las plataformas que ya tenía este fichero (OpenMRS, Bahmni, OpenELIS, medplum) son de **uso
primario**: atienden al paciente. Las tres de arriba son de **uso secundario**: explotan el dato
ya recogido. La distinción no es académica, porque **el comprador es otro** —dirección médica e
investigación, o un ministerio, no el CIO de operaciones— y **el calendario regulatorio es otro**
(EHDS: 2027-03-26 autoridades de acceso, 2029-03-26 uso secundario, 2031-03-26 genómica).

### Advertencia de licencia que afecta a este fichero

En `verticals/` se instalan sistemas, y ahí la licencia del **contenido** pesa tanto como la del
código. Un nodo Broadsea sin vocabulario cargado no sirve, y **el vocabulario no es Apache-2.0**:
incorpora SNOMED CT (licencia de Afiliado, obligatoria incluso donde es gratis) y, en EEUU, CPT
(propiedad de la AMA, con cuotas). `OHDSI/Vocabulary-v5.0` es **Unlicense en el código que lo
construye**, lo cual no cubre el contenido cargado. **Nunca prometer un nodo OMOP «todo open
source»** sin aclarar en qué país está el cliente y qué conjuntos de códigos usa.

---

## Pase 2026-11-25 (c9) — verticales de investigación clínica: dónde sí se puede poner IA encima

El patrón «plataforma real, personalizable, con IA encima» sí tiene equivalentes en este plano,
pero **la licencia decide si se personaliza o sólo se integra**. Las cuatro reales:

| Plataforma | Licencia (por bytes) | ★ | Push | Qué es | Modelo de personalización |
|---|---|---|---|---|---|
| [LabKey/platform](https://github.com/LabKey/platform) | **Apache-2.0** | 13★ | **2026-11-25** | Plataforma de datos de investigación (estudios, cohortes, ensayos, muestras) | **Personalizable y redistribuible.** Es el «Odoo» real de este plano |
| [krishagni/openspecimen](https://github.com/krishagni/openspecimen) | **BSD-3-Clause** | — | — | Biobanco: participantes, consentimientos, inventario, envíos, API REST | Personalizable; permisivo |
| [senaite/senaite.core](https://github.com/senaite/senaite.core) | **GPL-2.0** | 412★ | **2026-11-25** | LIMS clínico en producción, muy activo | **Integrar, no forkear.** Copyleft: una entrega derivada arrastra GPL-2.0 |
| [OpenClinica/OpenClinica](https://github.com/OpenClinica/OpenClinica) | **sin fichero de licencia** (ausencia medida) | 519★/317f | 2025-10-28 | EDC/CDM de referencia del sector | **No partir de aquí.** Sin fichero no hay procedencia, y lleva 13 meses parado |

### Lo que estas cuatro cambian en una propuesta

La regla arquitectónica de este plano, y es nítida:

> **La frontera de licencia cae entre CAPTURAR y SOMETER.** El plano de captura (EDC/LIMS) es
> copyleft o sin procedencia; el plano de sumisión (CDISC/pharmaverse) es permisivo y está
> mantenido por las propias farmacéuticas (GSK, Roche, Atorus, Bayer).

Consecuencia directa y vendible: **no se construye el EDC, se construye encima del EDC del
cliente.** Se integra la captura por su interfaz (ODM, API REST, Dataset-JSON) y se pone la
capa propia donde la licencia es permisiva y donde además está el entregable que el regulador
exige. `pharmaverse/sdtm.oak` existe precisamente para eso: es un motor ODM→SDTM
**agnóstico de EDC**, Apache-2.0. Es la bisagra entre los dos planos, y es la pieza que hace
que esta regla sea ejecutable y no un consejo.

### Advertencia que este fichero ya tenía y que aquí se repite con un caso nuevo

El ciclo 6 estableció que *la licencia del código no es la licencia del contenido*. En este
plano reaparece en su forma más caras: la **terminología controlada de CDISC** (los *codelists*
de SDTM/ADaM) se publica a través de CDISC Library y del NCI EVS con sus propias condiciones,
distintas del MIT del motor que las consume. [`humanpred/cdiscdata`](https://github.com/humanpred/cdiscdata)
(MIT vía `DESCRIPTION`) empaqueta terminología versionada, y conviene revisar la procedencia del
**contenido** antes de redistribuirlo con un entregable, aunque el **código** sea MIT.

---

## Pase 2026-11-25 (c10) — verticales de dispositivo y monitorización remota: cuatro personalizables y una que no se puede tocar

El modelo de este fichero —partir de algo que ya funciona y poner IA encima— **se cumple en este
plano, pero con una exclusión dura**: la plataforma más desplegada del sector es AGPL-3.0 y no
admite ese modelo si el resultado se ofrece como servicio.

| Plataforma | Qué es, en producción | Licencia (por bytes) | ★ / forks | Push | ¿IA encima? |
|---|---|---|---|---|---|
| [`tidepool-org/platform`](https://github.com/tidepool-org/platform) + [`blip`](https://github.com/tidepool-org/blip) + [`uploader`](https://github.com/tidepool-org/uploader) | Plataforma de datos de diabetes: ingesta desde bombas y medidores, almacenamiento y visualización clínica. Usada por clínicas reales | BSD-2-Clause (1.295 / 1.295 / 1.299 B) | 31 / 112 / 128 | 2026-11-25 | **Sí, sin fricción.** BSD-2 permite producto cerrado encima |
| [`mdpnp/mdpnp`](https://github.com/mdpnp/mdpnp) | **OpenICE**: entorno clínico integrado, agrega varios dispositivos de cabecera en un bus común | BSD-2-Clause (1.294 B) | 145 / 79 | 2026-05-07 | **Sí.** Es la única base permisiva viva de interoperabilidad de dispositivo |
| [`StanfordSpezi/Spezi`](https://github.com/StanfordSpezi/Spezi) | Framework de app de salud digital: consentimiento, cuestionarios, conexión a dispositivos, sincronización | MIT (1.121 B) | 261 / 27 | 2026-11-22 | **Sí**, y trae su propio módulo LLM (`SpeziLLM`, MIT) |
| [`DependencyTrack/dependency-track`](https://github.com/DependencyTrack/dependency-track) | Plataforma de inventario continuo de componentes. Es la vertical de **cumplimiento** del plano, no clínica | Apache-2.0 (11.357 B) | 4.521 / 881 | 2026-11-25 | **Sí**: sostiene el SBOM que la FDA exige (§524B) |
| [`nightscout/cgm-remote-monitor`](https://github.com/nightscout/cgm-remote-monitor) | Monitorización remota de glucosa. **73.399 forks**: la plataforma sanitaria open source más desplegada que esta KB ha medido | **AGPL-3.0** (34.521 B) | 2.867 / 73.399 | 2026-11-25 | **NO en producto propietario.** Ver el aviso de abajo |

### El aviso que decide la arquitectura: AGPL-3.0 y el límite de red

Nightscout es la tentación obvia de cualquier propuesta de monitorización remota: funciona, está
desplegado por decenas de miles de pacientes y lleva una década en producción. Y es **AGPL-3.0**,
que extiende la obligación de publicar fuente **al uso por red**: ofrecerlo modificado como
servicio obliga a entregar la fuente de la modificación a los usuarios de ese servicio.

**No es un «consultar con legal» de trámite, es una decisión de diseño.** Las dos salidas
correctas son: (1) construir sobre Tidepool (BSD-2) u OpenICE (BSD-2) y usar Nightscout sólo como
**fuente de interoperabilidad** detrás de una frontera de proceso, o (2) aceptar el AGPL y vender
servicio y evidencia en vez de licencia. Lo que no se puede es forkear y cerrar. P25 lo cablea.

### Lo que este plano confirma del recordatorio del ciclo 6

El ciclo 6 descubrió que **el patrón «Odoo» no se traslada a salud** (módulos clínicos con licencia
propietaria por módulo). Este plano añade la variante de dispositivo: **el patrón «plataforma
personalizable» sí se traslada, pero hay que comprobar la licencia de la plataforma MÁS el límite
que impone**. BSD-2 y MIT no imponen límite; AGPL-3.0 impone el límite de red; y
`LoopKit/LoopWorkspace`, con 8.859 forks, **no tiene fichero de licencia en absoluto** (verificado
por clon), por lo que no es una vertical de partida: es un manifiesto de submódulos.

### Advertencia nueva de este fichero: la vertical de QMS regulatorio es NonCommercial

Un proyecto de dispositivo médico necesita expediente técnico y sistema de calidad, y existe un
repo activo y conocido que los plantilla: [`openregulatory/templates`](https://github.com/openregulatory/templates)
(201★, push 2026-10-21). Su `LICENSE.md` (19.089 B) es **CC-BY-NC-SA-4.0**: *NonCommercial*.
**No se puede usar en un entregable facturado.** La opción permisiva,
[`innolitics/rdm`](https://github.com/innolitics/rdm) (MIT, 1.060 B, 145★), **no tiene push desde
2022-10-27**. En esta vertical, lo permisivo está parado y lo mantenido es no comercial: el
expediente se construye, no se adopta.

### La vertical regional que existe, es pública y está muerta

[`codeforjapan/remote-patient-monitoring-api`](https://github.com/codeforjapan/remote-patient-monitoring-api)
(AGPL-3.0, 34.504 B, 40★/16f) y su
[`dashboard`](https://github.com/codeforjapan/remote-patient-monitoring-dashboard) (AGPL-3.0,
13★/10f) son el sistema de monitorización domiciliaria que Code for Japan construyó para la
pandemia. **Último push: 2022-01-31.** Es el repo más estrellado que `search` devuelve para
`remote patient monitoring` con contenido genuino, y está abandonado hace casi cinco años:
APAC tiene precedente institucional de monitorización remota abierta, **y no tiene oferta viva**.

---

## Pase 2026-11-25 (c11) — la vertical de farmacia: dónde se puede poner IA encima, y por qué el juicio no se puede comprar abierto

Este plano rompe el supuesto de los pases anteriores. En salud pública (DHIS2) o en PACS había una
plataforma abierta personalizable. **En medicamento hay dos piezas separadas: un pipeline de datos
que sí se personaliza, y una base de conocimiento que no se puede comprar abierta en absoluto.**

### Lo que sí es una vertical personalizable

| Plataforma | Licencia (bytes) | ★/forks | Push | Qué es, y dónde encaja la IA |
|---|---|---|---|---|
| [`coderxio/sagerx`](https://github.com/coderxio/sagerx) | **Apache-2.0** (552 B, *puntero* a la licencia) | 82★/23f | 2026-04-21 | **La vertical real de este plano**: pipeline dbt/Airflow que normaliza RxNorm + NDC + DailyMed en una base consultable. Es el «Odoo» del dato de medicamento: se extiende con modelos propios. refs=208 |
| [`PharmGKB/PharmCAT`](https://github.com/PharmGKB/PharmCAT) | **MPL-2.0** (16.725 B) | 203★/68f | 2026-10-17 | Anotador farmacogenómico desplegable como servicio. Copyleft **débil por fichero**: se invoca y se distribuye junto a código propietario sin contaminarlo |
| [`WeDoCareGlobal/Pharma-Intelligence-Os-Production`](https://github.com/WeDoCareGlobal/Pharma-Intelligence-Os-Production) | Apache-2.0 (11.359 B) | **0★/1f** | 2026-11-24 | Flujo completo de PV: revisión de ICSR con verificación humana, E2B(R3), PRR/ROR, PSUR. **Cuatro días de vida.** Se registra como **lectura de diseño, no como dependencia** |
| [`hmislk/hmis`](https://github.com/hmislk/hmis) | ⚠️ GPL-3.0 | 245★/141f | **2026-11-25** | Ya estaba en la KB por APAC. **Tiene módulo de farmacia y almacén**, y es el HIS con más actividad real de la región. Copyleft: integrar por API, no incorporar |
| [`heshanera/HealthPlus`](https://github.com/heshanera/HealthPlus) | Apache-2.0 | 267★/136f | 2026-08-28 | HIS con módulo de farmacia. **Razón ★/forks 2,0** → se despliega |

### Lo que NO es una vertical, por mucho que lo parezca

| Candidato | Por qué no |
|---|---|
| [`FreeVigilance/E2B`](https://github.com/FreeVigilance/E2B) | **GPL-3.0** (35.129 B). Es el único sistema abierto que cubre E2B de verdad, y su licencia impide incorporarlo en un entregable cerrado. Se despliega **al lado**, nunca dentro |
| [`LalanaChami/Pharmacy-Mangment-System`](https://github.com/LalanaChami/Pharmacy-Mangment-System) · [`syedibrahim/Pharmacy-Management-System`](https://github.com/syedibrahim/Pharmacy-Management-System) | 675★/290f y 355★/152f: **las cifras más altas de `pharmacy management`** y ambos son **proyectos académicos sin mantenimiento** (2024-06 y 2020-12). Las estrellas vienen de estudiantes buscando un TFG, no de despliegues |
| «ERP de farmacia abierto» en general | Buscado y **no encontrado como categoría**: lo que aparece son módulos de farmacia dentro de un HIS (GNU Health, hmislk, HealthPlus, OpenMRS) o POS genéricos sobre iDempiere. **No hay un Odoo de la farmacia hospitalaria** |

### ⚠️ La advertencia que decide la propuesta en este plano: la base de conocimiento no se compra abierta

Las plataformas de arriba mueven **datos de medicamento**. Ninguna incluye **el juicio**: la
comprobación de interacciones, la gravedad, la codificación del evento adverso. Ese contenido es
licenciado, y el coste es una partida del proyecto:

- **MedDRA** (obligatorio para codificar en PV): reguladores y no lucrativos **0 USD**; comercial de
  **139 USD** (ingresos < 1 M) a **37.035 USD** (ingresos 1–5 mil M), **+3 % en 2027**. Fuente oficial.
- **WHODrug** y **VigiBase** (Uppsala Monitoring Centre): suscripción, **sin precio público**.
- **DrugBank**: los *datasets* son **CC BY-NC 4.0**; comercial exige licencia pagada.
- **First Databank / Multum** (el contenido de interacciones que usa un hospital): **propietario**.

**Lo que nunca hay que prometer:** una vertical de farmacovigilancia o de comprobación de
interacciones «enteramente open source». Es la misma imposibilidad que el ciclo 6 estableció para el
CPT en ciclo de ingresos, ahora en un segundo conjunto de códigos.

### La excepción, y es la única de este tipo en toda la KB

**La farmacogenómica sí se puede entregar abierta de punta a punta**, porque su base de conocimiento
—las guías del CPIC— está en **CC0 1.0**, dominio público, verificado en los bytes de
[`cpicpgx/cpic-data`](https://github.com/cpicpgx/cpic-data). Motor MPL-2.0, contenido CC0, cliente
MIT ([`hpi-dhc/PharMe`](https://github.com/hpi-dhc/PharMe)). Es el único sub-plano de una **tarea de
juicio clínico** del que esta KB puede afirmar eso.

### La vertical regional que existe, está licenciada y está parada

[`iuryLandin/bulario-api`](https://github.com/iuryLandin/bulario-api) (MIT, 1.067 B, 100★/28f) expone
el **bulário de ANVISA**, el registro oficial brasileño de prospectos. **Sin push desde 2025-02-07.**
Es el mismo encargo que el ciclo 7 identificó para India: no construir desde cero, **adoptar y
mantener** lo que ya existe y está licenciado — un alcance más pequeño y más defendible.
Activo y diminuto a su lado: [`Diorgerb/dbulario`](https://github.com/Diorgerb/dbulario)
(Apache-2.0, 4★/1f, push 2026-11-20).

---

## Pase 2026-11-28 (c12) — la vertical de patología: una plataforma web permisiva y un escritorio que no se puede tocar

Este plano tiene por fin algo que se parece de verdad al patrón «Odoo»: **una plataforma desplegada,
permisiva y personalizable**. Y tiene al lado la trampa inversa: la herramienta que todo patólogo
conoce es GPL-3.0 de escritorio, es decir, exactamente lo que no se personaliza para un cliente.

### Lo que sí es una vertical personalizable

| Plataforma | Repo | Licencia (bytes) | ★ / forks | Push | Por qué sí |
|---|---|---|---|---|---|
| caMicroscope | [camicroscope/caMicroscope](https://github.com/camicroscope/caMicroscope) | **BSD-3** (`LICENSE`, 1517 B) | 293★ / **304f** | 2026-08-19 | Visor WSI + anotación + gestión, **web** y permisiva. Razón ★/f = 0,96 ⇒ sistema que instituciones despliegan. Permite entregable cerrado encima. |
| OpenELIS Global 2 | [DIGI-UW/OpenELIS-Global-2](https://github.com/DIGI-UW/OpenELIS-Global-2) | MPL-2.0 | 297★ / **691f** | 2026-11-27 | LIS de laboratorio clínico. Razón **0,43**, la más baja de la KB. MPL-2.0 ⇒ copyleft **por fichero**: añadir ficheros nuevos es seguro. |
| Sequencescape | [sanger/sequencescape](https://github.com/sanger/sequencescape) | MIT (`LICENSE`, 1088 B) | 111★ / 35f | **2026-11-28** | LIMS en producción del Wellcome Sanger Institute, MIT. Rails: personalizable sin fricción de licencia. |
| Slideflow | [slideflow/slideflow](https://github.com/slideflow/slideflow) | Apache-2.0 (11357 B) | 376★ / 69f | 2026-10-05 | No es plataforma de usuario sino **tubería de producto**: entrenamiento, validación y despliegue de modelos WSI con licencia limpia. |
| STAMP | [KatherLab/STAMP](https://github.com/KatherLab/STAMP) | MIT (1071 B) | 134★ / 65f | 2026-08-21 | Protocolo completo de biomarcador en tumor sólido. MIT y con adopción real (razón 2,06). |

### Lo que NO es una vertical personalizable, por mucho que lo parezca

| Pieza | Licencia | Por qué no |
|---|---|---|
| [qupath/qupath](https://github.com/qupath/qupath) | **GPL-3.0** (35147 B) | Es el estándar de facto y la tentación obvia. Forkearlo para un cliente obliga a publicar el fork completo bajo GPL-3.0. ⚠️ Ojo al detalle que confunde: **las extensiones oficiales sí son Apache-2.0** (`qupath-extension-stardist`, `-instanseg`, `-wsinfer`, `qubalab`). Eso facilita *escribir* una extensión, pero una extensión que se enlaza con el núcleo GPL-3.0 y se distribuye es obra derivada. **El código de la extensión puede ser Apache-2.0; su distribución junto a QuPath no se libera de la GPL.** |
| [mahmoodlab/CLAM](https://github.com/mahmoodlab/CLAM) | GPL-3.0 | Igual, y sin mantenimiento desde 2025-04. |
| [Dana-Farber-AIOS/pathml](https://github.com/Dana-Farber-AIOS/pathml) | GPL-2.0 | Igual. |
| [ome/bioformats](https://github.com/ome/bioformats) | GPL-2.0 | Dependencia de laboratorio, no de producto. |
| [senaite/senaite.core](https://github.com/senaite/senaite.core) | GPL-2.0 | Ya estaba en este fichero por el ciclo 9; se reconfirma. |

### ⚠️ La advertencia que decide la propuesta en este plano: el modelo no se compra abierto

En los planos anteriores el aviso era «el contenido no es libre» (SNOMED, LOINC, vademécums). Aquí
el aviso es más duro porque afecta a la pieza que da la capacidad:

- **No hay ningún modelo fundacional de patología que se pueda desplegar comercialmente desde el
  conjunto abierto.** UNI y CONCH son CC-BY-NC-**ND** (el `ND` impide incluso afinarlos); TITAN y
  MUSK declaran lo mismo en el README sin fichero de licencia y **prohíben entrenar sobre sus
  salidas**; HEST es CC-BY-NC-SA; PathoDuet es CC-BY-NC. Prov-GigaPath **es** Apache-2.0 y aun así
  su README excluye «any deployed use case —commercial or otherwise—».
- **Consecuencia para la arquitectura:** el modelo es una **dependencia inyectada**, nunca parte del
  entregable. Las tres salidas que existen: (a) pesos del propio cliente, (b) licencia comercial
  directa con el laboratorio dueño del modelo, (c) proveedor con autorización regulatoria por API
  (Paige, PathAI, Ibex). El arnés —lectura, teselado, normalización de tinción, MIL, agente,
  informe, trazabilidad— sí se entrega entero y permisivo.
- **Decirlo en la propuesta, no en la integración.** Es la diferencia entre un alcance defendible y
  un hallazgo del jurídico del cliente a mitad de proyecto.

### La vertical de laboratorio que falta, y es trabajo a medida

`topic:clinical-laboratory` tiene **34 repos** en todo GitHub y `topic:cytology` **19**. La interfaz
con el analizador (ASTM E1394 / LIS2-A2) tiene **un único** repo permisivo mantenido:
[pafirmin/go-astm](https://github.com/pafirmin/go-astm) (MIT, 2★). Para un laboratorio con decenas
de analizadores y un LIS propietario **no hay plataforma que personalizar**: el *middleware* de
instrumento es desarrollo, y conviene presupuestarlo como tal en lugar de prometer una integración
que no tiene base abierta.

## Pase 2026-11-29 (c13) — verticales de vigilancia poblacional: tres plataformas reales, y la licencia decide cuál

> El plano de la población tiene **plataformas de verdad, en producción nacional**, no
> aceleradores. Es el equivalente a Odoo en ERP u OpenMRS en clínica: sistemas que ya corren
> en ministerios y sobre los que se pone una capa agéntica. Licencia leída por bytes.

| Plataforma | Repo | Licencia (bytes) | Señal | Dónde corre de verdad | Qué significa para un encargo |
|---|---|---|---|---|---|
| **DHIS2** | [dhis2/dhis2-core](https://github.com/dhis2/dhis2-core) | **BSD-3-Clause** (1.517 B) | 362★/410f · push 2026-11-28 | Sistema nacional de información sanitaria en ~80 países (África, Asia, LATAM) | **La única vertical PERMISIVA del plano.** Se extiende, se empaqueta y se revende sin carga copyleft. Punto de partida por defecto |
| **SORMAS** | [SORMAS-Foundation/SORMAS-Project](https://github.com/SORMAS-Foundation/SORMAS-Project) | **GPL-3.0** (35.147 B) | 333★/165f · push 2026-11-27 | Gestión de brotes en Alemania y despliegues en África occidental | **El más completo funcionalmente** (caso, contacto, laboratorio, tareas) y **el más vivo**. GPL-3: el despliegue para un cliente es legítimo, la *derivada distribuida* obliga |
| **Go.Data** | [WorldHealthOrganization/godata](https://github.com/WorldHealthOrganization/godata) | **GPL-3.0** (31.976 B) | 101★/53f · push 2026-06-03 | Herramienta de la OMS para investigación de brotes y rastreo de contactos (GOARN) | Respaldo institucional OMS = argumento de venta ante un ministerio. **Push semestral, no mensual** |
| Go.Data (cliente R) | [WorldHealthOrganization/godataR](https://github.com/WorldHealthOrganization/godataR) | **MIT** (stub de 45 B + DESCRIPTION) | 13★/3f | — | **El núcleo es GPL-3 y su cliente R es MIT**: reparto de licencia DENTRO de un mismo producto OMS |
| SORMAS↔DHIS2 | [SORMAS-Foundation/SORMAS-DHIS](https://github.com/SORMAS-Foundation/SORMAS-DHIS) | GPL-3.0 (35.149 B) | 3★/8f | — | **El puente entre las dos plataformas YA EXISTE** · parado 2023-04: es el punto de integración más obvio y el más abandonado |
| Nextstrain | [nextstrain/auspice](https://github.com/nextstrain/auspice) | **AGPL-3.0** (32.387 B) | 312★/174f · push 2026-11-25 | Visor filogenético estándar de facto | **AGPL sobre app web**: alojarlo para el cliente activa la cesión de fuente. Usar `nextclade` (MIT) si hay que empaquetar |

### La estructura de licencia de las verticales, en una frase

`org:SORMAS-Foundation` → **6 repos, CERO permisivos** (4 GPL-3.0, 2 sin medir).
`org:dhis2 stars:>=20` → **17 repos, BSD-3-Clause en todos**.
La elección de vertical en este plano **es una elección de licencia antes que de función**:
SORMAS hace más cosas, DHIS2 se puede empaquetar.

### Paneles nacionales como referencia de arquitectura (no como dependencia)

| Sistema | Repo | Licencia (bytes) | Señal | Nota |
|---|---|---|---|---|
| Panel COVID neerlandés | [minvws/nl-covid19-data-dashboard](https://github.com/minvws/nl-covid19-data-dashboard) | **EUPL-1.2** (13.826 B) | 174★/43f | **BANDA DE LICENCIA NUEVA EN ESTA KB**: la Licencia Pública de la Unión Europea. Copyleft con lista de compatibilidad |
| Datos COVID Canadá | [ccodwg/Covid19Canada](https://github.com/ccodwg/Covid19Canada) | CC BY 4.0 | 319★/133f | Dato, no software · parado 2022-05 |
| TCN (rastreo descentralizado) | [TCNCoalition/TCN](https://github.com/TCNCoalition/TCN) | MIT | 263★/31f | Protocolo de referencia · histórico |
| SwissCovid | [SwissCovid/swisscovid-app-ios](https://github.com/SwissCovid/swisscovid-app-ios) | MPL-2.0 | 145★/41f | MPL-2.0 = copyleft **débil por fichero** |
| Inspección alimentaria Chicago | [Chicago/food-inspections-evaluation](https://github.com/Chicago/food-inspections-evaluation) | **MIT** (1.198 B) | 470★/130f | **El repo más estrellado de `topic:public-health`** y está parado desde 2019-04. Modelo de priorización de inspecciones: el caso de uso municipal mejor documentado que existe |

**EUPL-1.2 es la primera licencia que esta KB encuentra que ENUMERA OTRAS LICENCIAS en su
propio texto** (su apéndice de compatibilidad nombra CC BY-SA 3.0, GPL-2, AGPL-3, EPL, MPL…).
Consecuencia metodológica en `intel/trends.md`: **ninguna licencia de ese tipo puede
identificarse por grep del cuerpo.**

## Pase 2026-11-29 (c14) — sobre qué se monta una línea conductual, y sobre qué no

Regla del fichero: partir de algo que ya funciona clínicamente. En salud conductual el aviso
es más duro que en otros planos, porque **la plataforma que parece la obvia es la que no se
puede usar** (mindLAMP, ver `repos/foundations.md`).

| Plataforma | Licencia (verificada por bytes) | Qué es y qué papel juega en lo conductual | Stars | Último push | Región |
|------------|--------------------------------|-------------------------------------------|-------|-------------|--------|
| [openemr/openemr](https://github.com/openemr/openemr) | GPL-3.0 (`LICENSE`, 35.146 B) | EHR/práctica completo y certificado, con módulos de *issues* y planes de cuidado reutilizables como historia conductual. **Copyleft: sirve para despliegue del cliente, no para empotrar en un SaaS propietario** | 5642 | 2026-11-29 | Global |
| [medplum/medplum](https://github.com/medplum/medplum) | Apache-2.0 | La opción **permisiva** para construir la app conductual: FHIR nativo, bots, auth, y `Questionnaire`/`QuestionnaireResponse` de serie para PHQ-9 y GAD-7 | 2827 | 2026-11-29 | North America |
| [hapifhir/hapi-fhir](https://github.com/hapifhir/hapi-fhir) | Apache-2.0 (`LICENSE.txt`, 11.356 B) | Servidor y validador FHIR en Java; la capa que hace que una escala puntuada sea un recurso clínico y no un JSON | 2458 | 2026-11-29 | Global |
| [openmrs/openmrs-core](https://github.com/openmrs/openmrs-core) | MPL-2.0 (`LICENSE`, 18.198 B) | EMR modular de referencia en mercados emergentes; MPL es copyleft **por fichero**, mucho más llevadero que GPL para añadir módulos propios | 2007 | 2026-11-28 | Global |
| [dimagi/commcare-hq](https://github.com/dimagi/commcare-hq) | BSD-3-Clause (`LICENSE`, 1.553 B) | Plataforma de agentes comunitarios de salud: formularios offline en Android y seguimiento longitudinal. **La vía realista para salud mental comunitaria en LATAM y África**, donde el psiquiatra no existe pero el promotor de salud sí | 527 | 2026-11-27 | Global |
| [dhis2/dhis2-core](https://github.com/dhis2/dhis2-core) | BSD-3-Clause (`LICENSE`, 1.516 B, Univ. de Oslo) | HMIS nacional en ~80 países; el sitio donde un programa público de salud mental ya reporta indicadores agregados | 362 | 2026-11-28 | Global |
| [StanfordSpezi/SpeziTemplateApplication](https://github.com/StanfordSpezi/SpeziTemplateApplication) | MIT | Plantilla de app de salud lista: onboarding, consentimiento, cuestionarios programados y cuenta. **El arranque más rápido y permisivo para medición conductual en móvil** | 142 | 2026-11-29 | North America |

**Siete filas reales.** Licencias leídas de los bytes del `LICENSE` de cada repo.

### 🔴 No partir de aquí: mindLAMP

La plataforma canónica de psiquiatría digital open source (BIDMC/Harvard) queda **excluida de
esta tabla a propósito**: `LAMP-dashboard` es AGPL-3.0 y `LAMP-server`/`LAMP-platform` **no
tienen fichero de licencia** (verificado en `main` y `master`, cuatro nombres de fichero).
Sin licencia ≠ permisivo: por defecto son todos los derechos reservados. Sólo `LAMP-cortex`
y `LAMP-py` (BSD-3) son reutilizables, y son la capa de análisis, no la plataforma.

### La elección, resumida en una línea

**Producto propietario de cliente → Medplum (Apache-2.0) + Spezi (MIT).**
**Despliegue en la infraestructura del cliente, sin empotrar → OpenEMR (GPL-3.0) u OpenMRS (MPL-2.0).**
**Programa público o comunitario, LATAM/África → CommCare (BSD-3) sobre DHIS2 (BSD-3).**

## Pase 2026-11-30 (c15) — verticales de plantilla: una vertical real en LGPL, el gigante en GPL, y un hueco que DHIS2 no tapa

El patrón «Odoo» —plataforma personalizable con IA encima— **sí tiene equivalente en este plano**,
a diferencia de lo que ocurrió en el pase c5 con el expediente clínico. Pero las tres verticales
reales son copyleft, en tres grados distintos, y el grado decide la arquitectura.

### Las tres verticales reales

| Plataforma | Licencia (bytes) | ★ | Forks | Push | Qué cubre | Grado de copyleft y qué implica |
|------------|------------------|---|-------|------|-----------|--------------------------------|
| [iHRIS/iHRIS](https://github.com/iHRIS/iHRIS) | LGPL-3.0 (7.652 B) | 41 | 60 | 2026-11-16 | Registro de personal sanitario: titulación, certificación y **licenciatura** (*Qualify*), despliegue y rotación (*Manage*), proyección de necesidades (*Plan*) | **LGPL: se puede ENLAZAR sin contagiar.** Es la licencia más favorable posible para esta forma: construir al lado y hablar por su API, nunca forkear el núcleo |
| [frappe/hrms](https://github.com/frappe/hrms) | GPL-3.0 | 9.135 | — | 2026-11-29 | RRHH y nóminas completo sobre Frappe/ERPNext: altas, ausencias, turnos, nómina | **GPL-3.0: no incorporar al entregable.** Se despliega como sistema del cliente y se integra por API/webhook |
| [medic/cht-core](https://github.com/medic/cht-core) | AGPL-3.0 (34.520 B) | 565 | 438 | 2026-11-30 | *Community Health Toolkit*: la plantilla comunitaria (CHW) — supervisión, tareas, formación en campo | **AGPL-3.0: alojarlo obliga a publicar fuente.** Despliegue del cliente, integración por frontera HTTP |

Y el genérico que sostiene a `frappe/hrms`:
[frappe/erpnext](https://github.com/frappe/erpnext) (GPL-3.0, **41.744★**, push 2026-11-30).
Es el único punto de esta KB donde el patrón «ERP genérico personalizado para sanidad» es real y
está vivo — pero **la licencia es GPL-3.0, no la Apache de Odoo Community**, así que el
argumento comercial no se traslada tal cual desde otras industrias.

### El hueco que hay que nombrar en cualquier propuesta del Sur Global

**`org:dhis2 human resource` = 0.** DHIS2 es el sistema nacional de salud de ~80 países
(verificado en c13, 17 repos todos BSD-3) y **no tiene módulo de recursos humanos**. La plantilla
la lleva iHRIS, que es un proyecto distinto, con otra licencia (LGPL frente a BSD-3) y **41
estrellas**.

Consecuencia directa para una propuesta: en un ministerio que ya corre DHIS2, el registro de
personal **no está integrado y no lo va a estar por actualización del substrato**. Ese puente
—iHRIS ↔ DHIS2— es trabajo de integración real, con dos licencias compatibles entre sí
(LGPL-3.0 y BSD-3 conviven sin problema en un despliegue), y es la pieza que nadie ha construido.

### Lo que NO es una vertical de este plano, por mucho que lo parezca

- **Los solucionadores.** OR-Tools y Timefold son **motores**, no verticales: no saben qué es una
  enfermera, un *skill mix* ni un convenio. Venderlos como «plataforma de cuadrantes» es el error
  de encuadre de este plano.
- **Los 1.131 servidores MCP de `scheduling`.** Son reserva de **citas de paciente**. No tocan el
  cuadrante de plantilla. Ver la regla CALENDARIO vs CUADRANTE en `agents/top.md`.
- **La credencialización.** No hay vertical porque no hay oráculo publicable (ver abajo).

### ⚠️ La advertencia que decide la propuesta en este plano: la verificación no se compra abierta

En el plano del medicamento (c11) esta KB concluyó que **la base de conocimiento no se compra
abierta**. Aquí el equivalente es más duro, porque no es contenido con licencia cara: es
**acceso gated a un registro de autoridad**.

Credencializar significa verificar en **fuente primaria** contra registros que no se publican:
boards estatales de EEUU, NPDB, FSMB. En Alemania el reconocimiento de títulos extracomunitarios
es competencia de **cada Land**, es decir **16 oráculos distintos** para la misma pregunta — y
varias fuentes señalan el reconocimiento, no el visado, como el verdadero cuello de botella.

Por eso `provider credentialing` da 100 resultados **todos a 0★** y `medical licensure` da **7 en
todo el mundo**. No es un hueco de mercado que Globant pueda llenar con open source: es un
**imposible de licenciamiento de datos**, igual que el conjunto de códigos CPT en el ciclo de
ingresos. Lo que **sí** es vendible es la capa de orquestación encima del acceso que el cliente ya
paga: seguimiento de expedientes, caducidades, recertificaciones y evidencia de auditoría.

### Cómo poner IA encima de estas tres, concreto

1. **Sobre iHRIS (LGPL):** servicio al lado que lee su API y responde preguntas de planificación
   («¿qué centros caen por debajo del umbral de densidad si se jubilan los mayores de 60?»).
   La LGPL permite enlazar; no hay que publicar el servicio.
2. **Sobre frappe/hrms (GPL):** el cliente despliega HRMS; el agente vive fuera y entra por API
   REST. Caso de uso con retorno inmediato: traducir el convenio colectivo a las reglas de turno
   que HRMS ya sabe aplicar.
3. **Sobre cht-core (AGPL):** nunca dentro. Frontera HTTP, el agente en proceso separado, igual
   que el patrón P13 del pase de imagen.

## Pase 2026-12-01 (c16) — plataformas reales de cadena de suministro sanitaria

Las tres verticales desplegadas del plano, con su licencia leída por bytes. **Ninguna es
permisiva**, y las tres se personalizan de forma distinta por ese motivo.

| Plataforma | Repo | Licencia (bytes) | ★ | Push | Qué es y dónde está desplegada | Cómo se le pone IA encima |
|-----------|------|------------------|---|------|-------------------------------|---------------------------|
| **OpenBoxes** | [openboxes/openboxes](https://github.com/openboxes/openboxes) | **EPL-1.0** (11.447 B) | **938** | 2026-11-30 | WMS sanitario en Groovy: inventario y movimientos de stock de centros de salud y respuesta a desastres | **EPL-1.0 es copyleft débil por FICHERO con concesión de patente.** Se puede combinar con módulos propietarios en una obra mayor; lo que se modifique de un fichero EPL hay que ofrecerlo. ⇒ extender por su API y por módulos nuevos, **no tocar ficheros del núcleo** |
| **OpenLMIS** | [OpenLMIS/openlmis-ref-distro](https://github.com/OpenLMIS/openlmis-ref-distro) | AGPL-3.0 (34.520 B) | 74 | 2026-11-30 | Sistema de información de commodities de salud de *last mile*; diseñado para entornos de bajos recursos, con despliegues en África | **Trampa cara: AGPL + app web.** El agente **nunca** dentro del proceso; frontera HTTP y proceso separado, igual que el patrón P13 del pase de imagen |
| **Open mSupply** | [msupply-foundation/open-msupply](https://github.com/msupply-foundation/open-msupply) | **mSupply OSL v1, 6.274 B — restringida por territorio y propósito** | 45 | 2026-11-30 | LMIS para medicamentos de gestión pública; referencia en el Pacífico y África | **Antes de arquitectura, puerta de elegibilidad** (P37): si el beneficiario del servicio de salud no vive en una economía de ingreso bajo o medio del Banco Mundial, **no hay concesión de ninguna clase** |

### El ERP generalista como alternativa cuando la vertical no se puede licenciar

Cuando la puerta de P37 cierra (encargo en Chile, Uruguay, Panamá, EE.UU., Canadá o Europa
occidental) o cuando el cliente rechaza AGPL, la salida medida de este plano **no es otra vertical
sanitaria** —no existe ninguna permisiva— sino el almacén de un ERP generalista con la capa GS1
encima:

- **Odoo / ERPNext** aportan ubicaciones, lotes, caducidades y números de serie ya resueltos.
  Esta KB ya los tiene fichados en pases anteriores de `verticals/solutions.md`; lo que c16 añade
  es que **la pieza que les falta para uso farmacéutico es exactamente `gs1/gs1-syntax-engine` +
  `openepcis/openepcis-epc-digitallink-translator`**, las dos Apache-2.0.
- El libro mayor de eventos regulatorios (lo que la ley pide conservar y poder presentar) va en
  `openepcis/epcis-repository-ce`, Apache-2.0, **fuera** del ERP.

Esta es la primera vez en esta KB que la recomendación de vertical es **«no uses la vertical del
sector»**, y el motivo es de licencia, no de funcionalidad.

## Pase 2026-12-01 (c17) — la vertical del registro civil: la primera de esta KB que NO es sanitaria

Las dieciséis verticales anteriores de este fichero son sistemas **clínicos** (EMR, LIS, PACS,
HIS, seguros). El plano del registro civil introduce una vertical que **el estudio no tenía
mapeada y que no es software sanitario**: el registro de hechos vitales es una función de
**gobierno civil** que recibe una notificación del sistema de salud y emite un **acto jurídico**.
Quien llegue a este encargo con el catálogo clínico llega con el catálogo equivocado.

| Plataforma | Licencia (byte-read) | Stack | Caso de uso | Tracción | Región |
|---|---|---|---|---|---|
| [opencrvs/opencrvs-core](https://github.com/opencrvs/opencrvs-core) | **MPL-2.0** (18.494 B, `baf71bd9842d`) | TypeScript / Node / React | Registro civil completo: notificación → declaración → validación → registro → **certificado**. *Digital Public Good*; diseñado para **baja conectividad y trabajo offline** | **123★ / 114 forks** · push **2026-12-01** | Global |
| [opencrvs/opencrvs-countryconfig](https://github.com/opencrvs/opencrvs-countryconfig) | **MPL-2.0** (20.113 B, `a19c63485444`) | TypeScript | **El punto de personalización real**: formularios (incl. declaración de defunción), plantillas de certificado, jerarquía administrativa, idiomas | 2★ / **83 forks** · push 2026-11-24 | Global |
| [opencrvs/dci-crvs-api](https://github.com/opencrvs/dci-crvs-api) | **MIT** (`package.json`, sin fichero) | TypeScript | API de interoperabilidad del estándar **DCI** (Digital Convergence Initiative) | 3★ · push 2026-09-15 | Global |
| [opencrvs/mosip](https://github.com/opencrvs/mosip) | **MPL-2.0** (`package.json`, sin fichero) | TypeScript | Capa de interoperabilidad **OpenCRVS ⇄ MOSIP** (identidad digital). Une el hecho vital con el padrón de identidad | 2★ / 5f · push 2026-09-18 | Global |
| [getodk/central](https://github.com/getodk/central) | **Apache-2.0** (10.493 B, `c93c2d53df30`) | Node / PostgreSQL | Servidor de recogida de formularios. **Es el substrato obligatorio de la autopsia verbal**: el Instrumento OMS 2022 se distribuye como XLSForm de ODK | **233★** · push **2026-12-01** | Global |
| [getodk/collect](https://github.com/getodk/collect) | **Apache-2.0** (10.493 B, `c93c2d53df30` — *bytes idénticos a `central`*) | Android | Cliente móvil offline de recogida. Lo que usa el entrevistador de autopsia verbal en campo | **808★** · push 2026-11-30 | Global |

### La regla de personalización, aplicada a esta vertical

**MPL-2.0 es copyleft por fichero**, y eso encaja con la arquitectura que el propio proyecto
propone: **toda la configuración de país es un repositorio aparte** (`countryconfig`, bifurcado 83
veces). ⇒ **El patrón correcto es bifurcar `countryconfig` y añadir ficheros nuevos, nunca parchear
`opencrvs-core`.** Un módulo nuevo en ficheros propios no arrastra obligación de publicación;
modificar los ficheros del núcleo sí obliga a publicar **esos ficheros**. Es la misma banda que
esta KB ya aceptó para OpenMRS, Bahmni, Mirth y OpenELIS, y aquí es **más cómoda que en ninguna
otra vertical** porque el proyecto ya separó el punto de extensión del núcleo.

ODK es **Apache-2.0**, es decir sin restricción en el entregable: la capa de recogida se puede
integrar directamente.

### Lo que esta vertical NO hace — y es, otra vez, la mitad facturable

Igual que en education y en automotive, la plataforma **gestiona el expediente y no determina el
deber**. OpenCRVS lleva el flujo de la declaración al certificado, y **no**:

- **no codifica la causa de muerte** (eso es DORIS/Iris/CIE-11, y ninguno es verificable como
  abierto — ver `agents/top.md`);
- **no aplica las reglas de selección de causa básica**;
- **no valida contra el formato que el regulador exige** (en EE.UU., VRDR/IJE: eso es
  `nightingaleproject`, Apache-2.0, y es **otro repositorio y otra organización**);
- **no resuelve la escrutinio médico previo al registro** que la reforma británica de 2024
  convirtió en obligatorio.

⇒ **El ensamblaje de un encargo de este plano son tres piezas de tres dueños distintos**
(OpenCRVS MPL-2.0 + Nightingale Apache-2.0 + un codificador de causa que **no existe en abierto**),
y la tercera es exactamente la que hay que construir o licenciar. Las recetas están en
`compose/patterns.md` **P46–P49**.

**No se tabula** el portal `opencrvs/spc-cod-portal` (0★, sin descripción, `NOASSERTION`) ni los
repos de demo por país (`opencrvs-euanland`, `opencrvs-lauriland`, `pankajland`): existen y están
vivos, pero son **entornos de ejemplo**, no verticales desplegables.

## Pase 2026-12-02 (c18) — plataformas reales del plano prehospitalario

La pregunta útil de este plano **no** es «¿qué plataforma hay?», sino **«¿hasta dónde le permiten
llegar?»**. Las cuatro plataformas abiertas reales **cubren el despacho y la gestión de la dotación,
y ninguna cubre el registro clínico del paciente** — porque en EE. UU. ese tramo exige software
certificado por el NEMSIS TAC. La columna «dónde se detiene» es, por eso, la columna de negocio.

| Plataforma | Licencia (leída por bytes) | ★/forks | Último push | Qué cubre | **Dónde se detiene** |
|---|---|---|---|---|---|
| [Resgrid/Core](https://github.com/Resgrid/Core) | Apache-2.0 11.331 B `ce3eb20818c0` | 240/95 | 2026-11-30 | CAD, personal, turnos, AVL, logística, mensajería | **No toca el ePCR**: `NEMSIS`/`ePCR`/`patient care report` = 0 menciones en el README |
| [openises/TicketsCAD](https://github.com/openises/TicketsCAD) | GPL-2.0 17.982 B `91df39d1816b` | 16/6 | 2026-11-27 | CAD «keyboard-first» para voluntarios, ARES/RACES, CERT, EMS | Despacho e incidente; sin registro clínico |
| [crowdcad/crowdcad](https://github.com/crowdcad/crowdcad) | AGPL-3.0 34.523 B `8486a10c4393` | 9/11 | 2026-11-30 | CAD moderno específico de EMS (TypeScript) | Igual; y **AGPL obliga a entregarlo como servicio separado** |
| [rodneygauna/emberstone](https://github.com/rodneygauna/emberstone) | GPL-3.0 35.149 B `3972dc9744f6` | 3/0 | 2025-11-14 | Gestión full-stack de bomberos y EMS | Joven (3★); copyleft fuerte |

### Cómo se personaliza con IA encima — y cuál es la elección correcta
- **Si el entregable es propietario: `Resgrid` es la única opción.** Apache-2.0 permite enlazar,
  modificar y no abrir el derivado, **y añade concesión expresa de patentes** (lo que CC-BY y MIT no
  dan). Es el equivalente en este plano de lo que `ef-cms` fue en legal.
- **`crowdcad` y `emberstone` (AGPL/GPL) sólo como servicio separado**, detrás de una frontera de
  red y de proceso, nunca enlazados en el producto. `TicketsCAD` (GPL-2.0) igual.
- **La capa de IA se monta FUERA del CAD, sobre tres entradas que ya existen:** (1) el audio de la
  llamada → [alluriv2/911CallSight](https://github.com/alluriv2/911CallSight) (MIT) para
  transcripción y estructuración; (2) el protocolo → el banco de pruebas de
  [Bunch0fAtoms/protocol_analysis](https://github.com/Bunch0fAtoms/protocol_analysis) (**sin
  licencia: reimplementar el concepto, no forkear**); (3) la narrativa →
  [paramedic-narrative-skill](https://github.com/The-Paramedic-Foundation/paramedic-narrative-skill)
  (CC BY 4.0 por resumen a mano; resolver por correo antes de usar).
- **Para el dimensionamiento de flota, no se improvisa:**
  [uoa-ems-research/JEMSS.jl](https://github.com/uoa-ems-research/JEMSS.jl) (Apache-2.0) ya resuelve
  ubicación y despacho simulados. Congelado desde 2024-06-28, pero el modelo es correcto y permisivo.

### La especificación, que no es plataforma pero decide la integración
[IHE/EMS](https://github.com/IHE/EMS) (CC-BY-4.0 18.656 B `9e5f1b3c610b`, push 2026-06-25) es el
perfil de interoperabilidad EMS del subgrupo **IHE PCC**: es **la vía documentada para que la
ambulancia entregue datos al hospital**, y es lo que hay que anclar en un encargo de *handover*.
En Reino Unido el conjunto equivalente (`FHIR-R4-AMBULANCE-DATA-SET`) **sólo existe en GitHub como
espejo de un tercero** ([uk-gov-mirror](https://github.com/uk-gov-mirror/nhsdigital.FHIR-R4-AMBULANCE-DATA-SET),
0★, sin licencia): **riesgo de procedencia, no base de dependencia.**

### Lo que NO existe como plataforma, dicho con la consulta en la mano
**Cero** plataformas abiertas de **ePCR** que transmitan a un repositorio estatal o nacional, en
ninguna de las cuatro regiones. El único registro de trauma abierto
([OpenTraumaRegistry](https://github.com/cmertz11/OpenTraumaRegistry), MIT) está **abandonado desde
2022-12-08**, y `Utstein resuscitation registry` **devuelve 0 resultados en GitHub**. Hueco, no
cobertura.

## Pase 2026-12-02 (c19) — la vertical del órgano: no hay «Odoo» posible, porque el registro es un monopolio de custodia legal

**La pregunta correcta no es «¿hay una plataforma abierta de trasplante?» sino «¿qué capa permite el
regulador?»** (unidad de análisis que esta KB usa desde c16-c18 y que este plano confirma). En
donación de órganos, la asignación nacional es **una lista única operada por un organismo designado
por ley**. No existe —ni puede existir— una vertical abierta que la sustituya. Lo que sí se puede
montar está **a los lados**: el simulador, el registro de donante del procurador, el dashboard de
calidad del injerto y el optimizador de intercambio cruzado.

### Plataformas reales sobre las que SÍ se puede construir
| Plataforma | Qué es de verdad | Licencia (medida) | Dónde se pone IA encima | Región |
|---|---|---|---|---|
| [Swisstransplant/EXAM](https://github.com/Swisstransplant/EXAM) + [swt](https://github.com/Swisstransplant/swt) | Dashboard de **monitorización ex-vivo de injerto** (perfusión hipotérmica de riñón de donante fallecido), Quarto+Shiny; `swt` **lee los datos crudos binarios/ASCII de las máquinas LifePort**. Publicado en *PLOS Digital Health* | **AGPL-3.0** 34.523 B `8486a10c4393` / **GPL-3.0** 35.149 B `3972dc9744f6` | Predicción de función del injerto sobre la curva de perfusión; control de calidad automatizado. **OJO: AGPL ⇒ si lo ofrecéis como servicio, el código va con él** | EMEA (Suiza) |
| [bochen2029-pixel/REGISTRAR](https://github.com/bochen2029-pixel/REGISTRAR) | **Registro electrónico de donante (EDR)** para OPO, local y zero-egress. **Encaja con una obligación vigente**: 42 CFR 486.330 exige a la OPO un sistema electrónico de gestión de información, 7 años de retención y **formato transferible a la OPO sucesora** | **MIT** 1.064 B `75dff1b18b3e` | Es el único candidato abierto para el acto obligatorio. **Su README admite que NADA ha corrido dentro de una OPO** ⇒ candidato, no referencia | North America |
| [JohnDickerson/KidneyExchange](https://github.com/JohnDickerson/KidneyExchange) / [jamestrimble/kidney_solver](https://github.com/jamestrimble/kidney_solver) | Motores de **intercambio cruzado** (ciclos + cadenas altruistas) de grado académico | **GPL-2.0** 18.376 B `07cb855f792a` / 18.049 B `f148a40cd03c` | Predicción de fallo de emparejamiento, priorización equitativa. **GPL-2 ⇒ servicio aislado, no librería enlazada** | North America / EMEA |
| [nmdp-bioinformatics/py-ard](https://github.com/nmdp-bioinformatics/py-ard) | **Reducción ARD de HLA**: la normalización sin la cual dos tipajes no son comparables | **LGPL-3.0** 7.652 B `e3a994d82e64` (+`COPYING`) | Capa de normalización previa a cualquier matching. **LGPL ⇒ enlazable sin contaminar**, y es la mejor noticia de licencia del plano | North America (NMDP) |
| [cran/kidney.epi](https://github.com/cran/kidney.epi) | `ktx.kdpi.optn()`: KDRI/KDPI **según el algoritmo OPTN**, tablas 2014-2024 | **LGPL (>=2), declarada sólo en `DESCRIPTION`** | Scoring de donante reproducible y auditable | North America |

### Lo que NO es una vertical, y conviene decirlo en la primera reunión
- **OPTN/UNOS (EE. UU.)**: el sistema de matching **no es abierto**. Y el simulador oficial
  (**KPSAM**) **no se descarga: se solicita** a SRTR. Mismo patrón que el dataset NEMSIS de c18:
  **el regulador publica el formato y raciona el instrumento.**
- **Eurotransplant, ONT (España), SNT (Brasil), NOTTO (India), KONOS (Corea), JOTNW (Japón)**: cero
  código publicado ubicado en este pase. El simulador de Eurotransplant es **de un investigador**,
  no del organismo.
- **Los nueve «sistemas de trasplante» de GitHub** (ver `agents/top.md` de este pase) **no son
  verticales**: ★0-1, sin licencia, trabajos de curso. Montar un cliente sobre ellos es
  irresponsable, y cuatro de ellos **parecen MIT porque llevan una insignia**.

### El patrón «Odoo» en este plano: se aplica al CONTRAFACTUAL, no al sistema
La vertical adoptable de este plano es **el simulador de política de asignación**: Québec
(`KidneyAllocation.jl`, **MIT**), Eurotransplant (`ETKidney`, **sin licencia**), Suiza (`EXAM`,
AGPL). Es lo que un ministerio o una organización de procura **puede** encargar, porque no toca la
custodia del registro: responde «¿qué pasaría si cambiáramos la regla?» sobre datos sintéticos o
propios. **Ahí es donde esta KB sitúa el entregable.**

## Pase 2026-12-04 (c20) — el plano de la sangre: el nivel de entrada NO está inmaduro, está OCUPADO POR UN SISTEMA ESTATAL GRATUITO

El registro de huecos de c19 exigió aplicar el **refinamiento N110** antes de llamar inmaduro a un
nivel vacío: *comprobad si el nivel de entrada ya lo ocupa una herramienta gratis y bendecida por el
incumbente, y si el canal de envío está abierto.* **Se aplicó, y la respuesta es que las dos
condiciones de N110 se cumplen a la vez — y es la explicación completa de por qué no hay producto
abierto de banco de sangre.**

### La capa de plataforma real, por región

| Sistema | Quién lo publica | Estatuto de código | Consecuencia para construir encima |
|---|---|---|---|
| **eRaktKosh / BBMIS** | NIC (Gobierno de India) | No abierto. **Gratuito para los bancos de sangre públicos**, integrado con eRaktKosh | El nivel de entrada en India está dado. Lo vendible es lo que eRaktKosh **no** hace: pronóstico, captación, calidad del dato |
| **BloodNet** | National Blood Authority (Australia) | No abierto; especificación de interfaz **LIS publicada** | **El canal SÍ está abierto aquí**: hay spec de interfaz contra la que programar sin ser el sistema |
| **VBECS** | Department of Veterans Affairs (EE. UU.) | **Código obtenible por FOIA** — y ver el aviso de abajo, que es el hallazgo del pase | Mirar, no forkear |
| **Hemovida / DATASUS** | Ministério da Saúde (Brasil) | ⚠️ **NO LOCALIZADO en este pase — hueco declarado**, no ausencia probada | Pendiente para el próximo pase de healthcare |
| **EU SoHO Platform** | Comisión Europea | Plataforma digital obligatoria; especificaciones técnicas en el **Reglamento de Ejecución (UE) 2025/1467**. **No publica código** | Integración contra una plataforma que aún no tiene SDK público: ventana de servicio |

### ★★★ EL AVISO DE VBECS, Y ES UN TIPO DE PUERTA QUE LA FLOTA NO TENÍA CATALOGADO

El código de VBECS —el único sistema de banco de sangre **maduro y despejado por la FDA** cuyo fuente
es legalmente obtenible— **se pide por la Freedom of Information Act**. No hay cuota, ni acreditación,
ni lista aprobada: el acceso está *garantizado por ley*. Y la propia guía técnica y de seguridad del
VA advierte dos cosas que lo cambian todo:

1. quien obtiene el software por FOIA **se convierte en fabricante registrado de un producto
   sanitario**, sujeto a la regulación de la FDA; y
2. **las modificaciones no autorizadas convierten el dispositivo en un producto sanitario ADULTERADO**
   a efectos de las Medical Device Amendments.

⇒ **SEXTO TIPO DE PUERTA PARA EL CATÁLOGO DE LA FLOTA: EL ARTEFACTO OBTENIBLE QUE CONTAMINA AL
RECEPTOR.** Tras ACREDITACIÓN (DSA art. 40), INCORPORACIÓN/NACIONALIDAD (CAC), CERTIFICACIÓN/LISTA
APROBADA (DPP/AMWA), INCUMBENTE A ÉXITO (retail 23) y ESQUEMA CONTROLADO POR UN TERCERO
(enterprise 36), aquí **la barrera no está en obtener el artefacto sino en RECIBIRLO: el acto de
adquisición transfiere un ESTATUTO REGULATORIO al receptor.** Forkear es adulterar.
**Es la única de las seis puertas en que el artefacto es gratis, legalmente exigible, y aun así
intocable** — y explica, sin recurrir a la inmadurez, por qué EE. UU. no tiene un BECS abierto.

### Lo que sí se puede customizar con IA encima, sin cruzar ninguna puerta

- **DHIS2 (BSD-3-Clause)** para la notificación agregada de hemovigilancia de ministerio: es la
  licencia más permisiva del substrato y el caso de uso encaja con lo que DHIS2 ya hace.
- **HAPI FHIR (Apache-2.0)** para la petición y la administración junto a la cama.
- **RedLink (MIT)** como columna de un banco de sangre regional **fuera de EE. UU.**, aceptando su
  esquema de IDs propio y **sin afirmar conformidad ISBT 128**.
- **SENAITE / OpenELIS** para el cribado serológico — **los dos copyleft o MPL**: sirven para una
  implantación de país, no para empotrar en un producto propietario.

## Pase 2026-12-04 (c21) — verticales donde el cribado neonatal realmente corre

El cribado neonatal no tiene plataforma vertical propia (ver el hueco medido abajo). Corre **dentro
de un LIS o de un HMIS ministerial**. Estas son las plataformas reales sobre las que se puede poner
la capa agéntica, con licencia medida por bytes.

| Plataforma | Licencia | URL | Stack | Caso de uso | Región |
|---|---|---|---|---|---|
| OpenELIS Global 2 | MPL-2.0 (16.727 B verificados) | [DIGI-UW/OpenELIS-Global-2](https://github.com/DIGI-UW/OpenELIS-Global-2) | Java + React | **El LIS del laboratorio de cribado**: recepción de espécimen, resultados, puntos de corte. La opción empotrable del plano | Global |
| SENAITE | GPL-2.0 (canónico) | [senaite/senaite.core](https://github.com/senaite/senaite.core) | Python/Plone | LIMS de laboratorio con gestión de muestras y analitos. **Copyleft fuerte: sirve para desplegar, no para empotrar** | Global |
| DHIS2 | **BSD-3-Clause verificada por bytes** (1.517 B, © 2004-2025 University of Oslo) — **la plataforma más permisiva del plano, 362★, pusheada hoy** | [dhis2/dhis2-core](https://github.com/dhis2/dhis2-core) | Java + React | HMIS ministerial: el sistema donde los ministerios de LATAM, África y APAC agregan cobertura de cribado. **Es la vía de entrada a un programa nacional**, y admite apps web propias (ver `mljadama/maternal-health-risk-alert`, BSD-3) | Global |
| Bahmni | Suite; **su módulo de laboratorio es AGPL-3.0** | [Bahmni/OpenElis](https://github.com/Bahmni/OpenElis) | Java + OpenMRS + Odoo | HIS integrado (OpenMRS + OpenELIS + Odoo) para hospitales de recursos limitados. **Útil como referencia de arquitectura; su capa de laboratorio NO es empotrable en cerrado** | Global |
| LabKey Server | Apache-2.0 | [LabKey/platform](https://github.com/LabKey/platform) | Java | Gestión de datos de laboratorio y cohortes: encaja con los **pilotos de cribado genómico** (BEACONS, Generation Study), que son estudios antes que programas | Global |
| OpenLMIS | AGPL-3.0 | [OpenLMIS/openlmis-ref-distro](https://github.com/OpenLMIS/openlmis-ref-distro) | Java | Logística de insumos: tarjetas de cribado, kits y cadena de frío de última milla | Global |

### ★ El hueco vertical, MEDIDO con consultas de catálogo

No es una impresión, son cuentas de `search/repositories`:

| Consulta | Repos |
|---|---|
| `newborn screening LIMS` | **0** |
| `newborn screening HL7` | **0** |
| `LOINC newborn screening` | **0** |
| `newborn screening dashboard` | 1 (Power BI de un analista, sin licencia) |
| `neonatal registry open source` | 1 (un registro «blockchain», sin licencia) |
| `tandem mass spectrometry newborn` | **0** |
| `neonatal hearing screening` | **0** |
| `cystic fibrosis newborn` | **0** |

⇒ **NO EXISTE NINGUNA PLATAFORMA VERTICAL DE CRIBADO NEONATAL ABIERTA, NI SIQUIERA UN ADD-ON DE
TERCEROS.** Lo que existe es: (a) LIS genéricos que hay que configurar, (b) los sistemas propietarios
de los programas estatales, y (c) un único puente publicado por un regulador —
[CDCgov/artemis](https://github.com/CDCgov/artemis), Apache-2.0 por bytes— que **no es una
plataforma, es un reconciliador de 2 fuentes**. Séptima industria de la flota con la misma forma:
substrato permisivo vivo + capa vertical vacía.

## Pase 2026-12-05 (c22) — la vertical del final de la vida: no hay «Odoo» porque el nivel de entrada lo ocupa un OLIGOPOLIO de cuatro, y ese es el hallazgo vendible

**El patrón «Odoo» falla aquí por una razón distinta a los 21 pases anteriores, y es la razón que
explica todo el plano.** En c19 (órgano) el centro estaba *prohibido* por custodia legal. En c20
(sangre) el nivel de entrada estaba *ocupado por un sistema estatal gratuito*. En c21 (cribado) la
capa vertical estaba simplemente *vacía*. **Aquí está ocupada por un oligopolio privado de cuatro
plataformas, y la obligación regulatoria es precisamente lo que las protege.**

Una guía sectorial de 2026 lo formula así: **cuatro plataformas concentran la mayoría del mercado de
EMR de hospice — dos de propósito específico y dos plataformas post-agudas donde hospice es un
módulo.** Homecare Homebase afirma en su propio material comercial un **42% de cuota en home health
y hospice combinados** (⚠️ **cifra autodeclarada por el proveedor, no medición independiente — no la
coticéis como dato de mercado**). No se localizó cuota específica de hospice para PointClickCare,
WellSky ni MatrixCare: **declarado como hueco, no rellenado.**

⇒ **Consecuencia operativa para el estudio: en este plano NO se parte de una vertical abierta, porque
no existe. Se parte del SIMULADOR y del TEST KIT** (`paciowg/pseudo-ehr` + `paciowg/pacio-test-kit`,
ambos Apache-2.0) **y se integra contra el EMR que el cliente ya tiene.** Es la primera vez en 22
pases que la recomendación de entrada de esta KB es un banco de pruebas en vez de una plataforma.

| Plataforma | Licencia | URL | Stack | Caso de uso | Región |
|---|---|---|---|---|---|
| Arike | MIT (1.075 B verificados) | [Coronasafe/arike](https://github.com/Coronasafe/arike) | Ruby on Rails | **La única vertical de PROGRAMA de paliativos abierta del mundo**: visitas domiciliarias, equipos, seguimiento longitudinal. 456 ficheros / 218 de código. Construida para el programa de Kerala (India) ⚠️ **parada desde 2023-01-07: se adopta como base de fork, no como producto mantenido** | APAC |
| GeronticCare | MIT (1.070 B verificados) | [claudiumio/geronticare](https://github.com/claudiumio/geronticare) | — (EHR geriátrico) | EHR especializado en cuidado geriátrico. **Joven y vivo (2026-11-19): el candidato más limpio a base empotrable del nivel residencial** | Global |
| PACIO Pseudo-EHR | Apache-2.0 (11.357 B) | [paciowg/pseudo-ehr](https://github.com/paciowg/pseudo-ehr) | Rails + servidor FHIR | **El punto de partida real del plano en NA**: simula el EHR del centro para desarrollar y demostrar contra las IG obligatorias **sin PHI y sin licencia de proveedor** | North America |
| PACIO Test Kit (Inferno) | Apache-2.0 (11.357 B) | [paciowg/pacio-test-kit](https://github.com/paciowg/pacio-test-kit) | Inferno (Ruby) | Conformidad ejecutable contra las IG de PACIO. **Convierte «cumplimos» en un informe reproducible: es el entregable, no el medio** | North America |
| SISO — Sistema Informativo Servizi Sociali | EUPL-1.2 (13.865 B) | [RegioneUmbria-RCB/SISO](https://github.com/RegioneUmbria-RCB/SISO) | — | Sistema de servicios sociales de la **Regione Umbria**. La vertical pública europea del plano; EUPL-1.2 ⇒ **desplegar y modificar sí, empotrar en cerrado no** | EMEA |
| Perfuse | Apache-2.0 (11.358 B) | [BioDream-LLC/perfuse](https://github.com/BioDream-LLC/perfuse) | Binario estático | Motor de integración HL7 v2 / FHIR / DICOM / **X12** / CDA. X12 es la facturación de hospice: **la pieza de interoperabilidad empotrable del plano** | Global |
| Myelin | MIT (1.065 B) | [Bedrock-Billing/Myelin](https://github.com/Bedrock-Billing/Myelin) | Python | Acceso unificado a **groupers y pricers de CMS**, incluido hospice. **La capa de pago ES abierta y permisiva** — úsese para estimación y conciliación de reembolso | North America |
| OpenELIS / DHIS2 / OpenMRS | MPL-2.0 / BSD-3 / MPL-2.0 (medidas en c20-c21) | ver `repos/foundations.md` | Java / React | **Vía de entrada en LATAM, EMEA y APAC donde NO hay oligopolio de EMR post-agudo**: el programa de paliativos se monta como programa de salud pública, no como EMR de hospice. Es la lógica de P65 (c21) trasladada | Global |

### ⛔ Lo que NO existe, declarado con lo que se buscó

**NO existe ninguna plataforma vertical abierta de hospice, de residencia de larga duración ni de
planificación anticipada de cuidados.** Buscado y medido por API: `"hospice item set"` 0,
`HQRP hospice` 0, `"hospice quality reporting"` 0, `"HOPE assessment" hospice` 0, `POLST` 214 brutos
y **0 reales** (homónimo total), `"advance care planning"` 96 brutos cuya cabeza real es una IG sin
licencia. Lo que existe es: **(a)** un oligopolio privado de cuatro EMR, **(b)** un simulador y un
test kit permisivos del propio grupo de normalización, **(c)** una vertical de paliativos india
parada desde 2023, y **(d)** una población grande de gestores de residencia en chino, casi toda sin
licencia. **Octava industria de la flota con la misma forma — substrato permisivo vivo + capa
vertical vacía — pero la PRIMERA en la que el hueco está defendido por un oligopolio con la
obligación regulatoria a favor.**

## Pase 2026-12-05 (c23) — la vertical de la sepsis: no hay «Odoo de la sepsis» y NO DEBE HABERLO, porque la sepsis no es un sistema, es un CRONÓMETRO dentro de otro sistema

**Conclusión primero, porque ahorra una mala propuesta:** en los planos anteriores esta sección busca
la plataforma customizable (OpenMRS, Odoo, Moodle). **Aquí la búsqueda da cero y el cero es correcto,
no un hueco.** La sepsis **no tiene vertical propia y no puede tenerla**: es un *bundle* de cuatro
actos con reloj que ocurre **dentro** del EMR, el laboratorio y la farmacia que ya están instalados.
Un producto «plataforma de sepsis» obliga a duplicar la historia clínica — que es exactamente lo que
ningún hospital va a hacer. ⇒ **La vertical de este plano es SIEMPRE un módulo sobre un sistema ajeno.**

### Las plataformas reales sobre las que se monta, medidas

| Plataforma | Licencia | Por qué es el anfitrión correcto | Adopción medida |
|---|---|---|---|
| **HOSxP** (Tailandia) | ⚠️ **propietario**, pero con esquema MySQL accesible | ★ **El único caso del mundo con un módulo de sepsis permisivo REAL encima** (`nopneo/sepsis-bundle-hosxp`, MIT). Domina los hospitales públicos tailandeses | **121 repos** de utillaje abierto alrededor, incluido un explorador de esquema empujado el 2026-12-04 |
| [`openmrs/openmrs-core`](https://github.com/openmrs/openmrs-core) | **MPL-2.0 + disclaimer sanitario** | Plataforma EMR modular pensada para construir encima; ya en esta KB | 2.002★ |
| [`openemr/openemr`](https://github.com/openemr/openemr) | ⚠️ **GPL-3.0** | EMR certificado ONC completo — **relevante para SEP-1 porque es el único EMR abierto con certificación estadounidense**, pero copyleft | 5.614★ |
| **Bahmni** (distribución) | compuesta (OpenMRS + OpenELIS + Odoo) | **El único paquete que trae ya el laboratorio (OpenELIS)**, que es donde viven lactato y hemocultivo — los dos elementos del *bundle* que más cuesta cablear | — |
| [`CU-DBMI-Peds/phoenix`](https://github.com/CU-DBMI-Peds/phoenix) | **MIT** (vía `DESCRIPTION`) | No es plataforma: es **la librería de criterio** que cualquier vertical pediátrica debe llamar en lugar de reimplementar | 6★, en CRAN |

### ⚠️ El hueco de vertical que sí existe, y es concreto

**El laboratorio es el eslabón que decide SEP-1 y nadie lo ha empaquetado.** Los dos elementos de las
tres horas que fallan en la práctica son **lactato** y **hemocultivo antes del antibiótico**, y los dos
viven en el LIS, no en el EMR. El caso tailandés lo demuestra por la vía dura: en ese hospital
**el hemocultivo no se pide por el sistema de laboratorio, sino como un código de cargo (`icode`
3071625)**, y el autor tuvo que descubrirlo leyendo el esquema. ⇒ **Producto vendible y sin competencia
abierta: un módulo de *bundle* que se conecte a OpenELIS/LIS y resuelva la SECUENCIA (cultivo → ATB),
no sólo la presencia.** `sepsis bundle` da **3 repos reales en todo el mundo** y ninguno hace esto.

**Y lo que NO hay que vender, dicho igual de claro:** una «plataforma SEP-1». La medida es de
**abstracción humana** (ver `intel/trends.md`, Trend 46), así que no existe un envío que automatizar.
Lo que se vende es **apoyo al abstractor y defensa de validación**, no una tubería de presentación.

## Pase 2026-12-06 (c24) — la vertical de la IAAS SÍ existe, se llama «módulo 院感», y el competidor real al que hay que ganar es un LIBRO DE EXCEL

**Conclusión primero, porque invierte la de c23 y ahorra dos malas propuestas.** En sepsis la
respuesta fue «no hay vertical y no debe haberla». **Aquí hay vertical, está escrita en abierto, y
no es la que se esperaba:** el control de infecciones **sí es un sistema propio** —tiene su propio
servicio (el 感控科 chino, la *IPC team* anglosajona, la CCIH brasileña), su propio registro, su
propio calendario de seguimiento y su propia notificación al Estado. **`cailanga/dcims` es
literalmente eso, en Apache-2.0: un sistema de información de infección hospitalaria completo.**

⚠️ **Y la segunda mitad de la conclusión es la que de verdad decide una propuesta: el competidor en
un hospital comunitario NO es un proveedor. Es un fichero `.xlsx`.** `zkleong/mdr_dashboard_xls`
(**MIT**, 1.072 B → **1.020 B / fe2a9817987f**, rama `master`, push **2026-12-03**) hace incidencia
y prevalencia MDRO mensual por microorganismo con gráficos y un informe de una página para
imprimir, **sin instalación y sin cuenta de GitHub**. Y la premisa declarada por
`sechan9999/infection-prevention-ai` explica por qué gana: **el PCI de un hospital comunitario corre
con 0,5 a 2,0 FTE y revisión manual de historias.** ⇒ 🔴 **Toda propuesta en este plano se mide
contra Excel, no contra Epic. Si no ahorra horas de enfermera de control de infecciones en la
primera semana, pierde contra un fichero que ya funciona.**

### Las plataformas reales sobre las que se monta, medidas

| Plataforma | Licencia | Por qué es el anfitrión correcto | Adopción medida |
|---|---|---|---|
| [`cailanga/dcims`](https://github.com/cailanga/dcims) | **Apache-2.0** (11.357 B → **10.178 B / 0649bc87ac07**) | ★ **La única vertical de 院感 completa en abierto del mundo**: SpringBoot + Vue + ElementUI, Redis, Solr, con manual de operación. ⚠️ **Fin de carrera y parado desde 2024-03** — se usa como **mapa del dominio**, no como base | 1★ |
| [`nexorin9/ssi-surveillance-review`](https://github.com/nexorin9/ssi-surveillance-review) | **MIT** (→ **1.020 B / fe2a9817987f**) | No es plataforma: es **el módulo de juicio-y-envío** que una vertical debe llamar. Implementa **WS/T 312—2023 附录B** y **WS 670—2021** con trazabilidad cláusula → código → test | 0★, push 2026-11-17 |
| [`chasebuilds/hai-rates`](https://github.com/chasebuilds/hai-rates) | **MIT** (→ **1.020 B / fe2a9817987f**) | Tampoco es plataforma: es **el motor de cálculo** (SIR, Poisson exacto, gráficos u y g). **Sólo *stdlib*, así que entra en cualquier anfitrión sin arrastrar dependencias** | 0★, push **2026-12-06** |
| [`openmrs/openmrs-core`](https://github.com/openmrs/openmrs-core) | **MPL-2.0 + disclaimer sanitario** | Anfitrión EMR modular, ya en esta KB. ⚠️ **`openmrs infection module` = 0: NO hay módulo de IAAS para OpenMRS. Es hueco, no solución** | 2.002★ |
| **Bahmni** (distribución) | compuesta (OpenMRS + OpenELIS + Odoo) | **Trae el laboratorio (OpenELIS)**, que es de donde salen los cultivos y las sensibilidades: el dato que define una IAAS | — |
| **WHONET** (WHO) | ⚠️ **gratuito, de escritorio, NO en GitHub** | **El estándar de facto mundial del dato microbiológico de laboratorio**, y la puerta a GLASS. Es el anfitrión del dato, no del proceso | **28 repos** a su alrededor y ⛔ **los puentes a DHIS2 (`Julhas08/whonet-dhis2-importer-app`, `hispindia/whonet-importer`) NO tienen licencia** (14 variantes en `master`) |
| **`hyFive`** (ECDC) | ⚠️ **no localizado en GitHub** | Herramienta digital oficial de monitorización de **higiene de manos** de la UE: el único artefacto de software que publica el regulador europeo en este plano | — |

**Son 7 filas reales y ninguna inventada.**

### ⚠️ El hueco de vertical que sí existe, y es doble

1. **No hay módulo de IAAS para ninguna plataforma de salud abierta.** Medido:
   `openmrs infection module` **0**, `dhis2 AMR module` **0**, `IPC surveillance DHIS2` **0**. Y los
   dos puentes WHONET→DHIS2 que existen **no tienen licencia**, lo que los hace inútiles como base.
   ⇒ **Producto vendible y sin competencia abierta: un módulo de vigilancia de IAAS para OpenMRS o
   Bahmni que lea cultivos de OpenELIS y calcule con `hai-rates`.** Las tres piezas existen
   permisivas y **nadie las ha unido**.
2. **La capa de ENVÍO no existe en ninguna jurisdicción occidental.** `NHSN CDA` **0**,
   `IRAS notificacao ANVISA` **0**, `HAI-Net ECDC` **0** — mientras el CDC publica cuatro
   *implementation guides* y ANVISA un formulario electrónico nacional.

**Y lo que NO hay que vender, dicho igual de claro:** una «plataforma de prevención de infecciones»
nueva. El hospital ya tiene HIS, EMR, LIS y PACS, y `nexorin9/ssi-surveillance-review` demuestra que
el trabajo real es **cablear cuatro endpoints y hacer el juicio trazable**, no sustituir nada.
**Tampoco hay que vender «vigilancia con datos abiertos»: en IAAS no existe corpus público** (ver
`repos/foundations.md`) — se trabaja contra el dato vivo del cliente o contra datos sintéticos
declarados como tales.

## Pase 2026-12-06 (c25) — la vertical del registro de tumores SÍ existe y tiene nombre propio: `CanReg5` es el «Odoo» de este plano, y por primera vez en esta KB el nivel de entrada lo ocupa un organismo de la ONU en copyleft

**c22 halló que la vertical del final de la vida no tenía «Odoo» porque el nivel de entrada lo ocupaba
un OLIGOPOLIO de cuatro privados; c23 que la sepsis no debía tener «Odoo» porque no es un sistema
sino un cronómetro; c24 que la vertical de la IAAS era un módulo 院感 compitiendo contra un libro de
Excel. Este plano tiene un «Odoo» real, oficial y gratuito — y la pregunta cambia de «¿existe?» a
«¿qué licencia tiene y qué se puede poner encima?».**

| Plataforma | Licencia (por bytes) | Qué es | Tracción | Push | Región |
|---|---|---|---|---|---|
| [`IARC-CSU/CanReg5`](https://github.com/IARC-CSU/CanReg5) | ⚠️ **GPL-3.0** (35.141 B / `589ed823e9a8`) | **La vertical de referencia MUNDIAL del registro poblacional de cáncer, de la IARC (OMS):** entrada de casos, almacenamiento, **control de calidad**, *deduplicación* y análisis. Multiusuario y multiplataforma (Java) | **38★ / 19 forks** — el más adoptado del plano | **2026-12-01** | Global |
| [`CCQResearch/CaRDO`](https://github.com/CCQResearch/CaRDO) | ⛔ **CC BY-NC-SA 4.0** (1.600 B / `741d0c770617`) | Cuadros de mando **Shiny** para publicar datos poblacionales de cáncer, del **Cancer Council Queensland** | 3★ | **2026-11-30** | APAC |
| [`yeeeeeehhh/jiangxi-tumor-platform-new`](https://github.com/yeeeeeehhh/jiangxi-tumor-platform-new) | ⛔ **SIN LICENCIA** | **Plataforma provincial china completa** (江西肿瘤登记平台): vigilancia, alerta, control de calidad, informe anual, base de conocimiento y compartición de datos | 0★ | **2026-11-30** | APAC |
| [`VigilanciaOIIS/regina`](https://github.com/VigilanciaOIIS/regina) | **MIT** (1.126 B → 1.020 B / `fe2a9817987f`) | **Metodología** de registro de cáncer publicada por una oficina de inteligencia sanitaria. No es un sistema: es el *cómo* | 0★ | 2026-01-26 | LATAM |

### Cómo se pone IA encima de `CanReg5` sin tocar su licencia

**`CanReg5` es GPL-3.0, que es copyleft fuerte: enlazar contra él contagia.** Y es, a la vez, el
sistema que los registros poblacionales de medio mundo ya corren, incluidos los de la red de la
**GICR** de la IARC, cuyo nodo regional latinoamericano apoya registros en **19 países de habla
hispana y portuguesa**. ⇒ **La arquitectura correcta no es negociable y es la misma que esta KB ya
aplicó a `iHRIS` y a DHIS2:**

1. **`CanReg5` se queda como SISTEMA DE REGISTRO.** No se forkea, no se enlaza, no se vendoriza.
2. **El agente vive en un proceso aparte** y se comunica por **exportaciones e importaciones de
   ficheros** — que es el modo nativo de trabajo de un registro poblacional, no un apaño.
3. **El entregable propietario del studio es el orquestador**, construido sobre las librerías
   **BSD-3-Clause de IMS** y **Apache-2.0 del CDC**, que no contagian.
4. **El control de calidad de `CanReg5` se usa como ORÁCULO**, no se reimplementa: si el borrador que
   propone el agente no pasa el QC del propio CanReg5, no se le presenta al registrador.

⚠️ **`CaRDO` queda FUERA para trabajo de cliente** — **NonCommercial + ShareAlike** — y conviene
decirlo con precisión porque es una decisión y no un olvido: su propia licencia **invita** a registros
de bajos recursos y **ofrece personalización bajo «acuerdos de recuperación de costes» por correo**.
⇒ **El NC es un foso comercial deliberado. Se puede LEER para diseño de panel; no se puede entregar.**

⚠️ **Y el aviso de alcance que este plano obliga a hacer: `CanReg5` es registro POBLACIONAL
(incidencia de una población definida), y la obligación que paga en Norteamérica es la del registro
HOSPITALARIO/CENTRAL que abstrae y notifica caso a caso. SON DOS VERTICALES, NO UNA. CanReg5 no
abstrae historias clínicas: recibe casos ya abstraídos. No se propone CanReg5 como respuesta a un
encargo de auto-abstracción.**

## Pase 2026-12-07 (c26) — la vertical de la enfermedad rara EXISTE, se llama `RDRF`, y es el primer «Odoo» de esta KB que está MUERTO: 3 años y medio sin push y SIN FICHERO DE LICENCIA

**`c25` encontró en `CanReg5` un «Odoo» vivo, adoptado y GPL-3.0. Este plano tiene la figura equivalente
y está en el estado opuesto: la plataforma de registro de referencia está abandonada, y las que SÍ están
vivas son registros de UNA enfermedad o de UN país, no plataformas generales.**

### Las plataformas reales del plano, medidas

| Plataforma | Repo | Licencia (por bytes) | Estado medido | Qué es |
|---|---|---|---|---|
| **RDRF** (Rare Disease Registry Framework) | [`muccg/rdrf`](https://github.com/muccg/rdrf) | ⛔ **SIN FICHERO DE LICENCIA** (18 nombres; canal controlado por **`README.rst` = 200**). **API afirma `AGPL-3.0`: AFIRMACIÓN NO VERIFICADA** | ⛔ **MUERTO: último push 2023-07-19**, 18★ | La herramienta de propósito general para **crear registros de enfermedad rara** sin programar. Es la figura «Odoo» del plano |
| **RADAR** | [`renalreg/radar`](https://github.com/renalreg/radar) | ⚠️ **AGPL-3.0** (34.280 B / `45bd5efa5e66`) | 🟢 **VIVO: push 2026-12-07**, 7★ | Registro de enfermedad rara **renal** del Reino Unido, en producción |
| **Rosalution** | [`uab-cgds-worthey/rosalution`](https://github.com/uab-cgds-worthey/rosalution) | ⚠️ **GPL-3.0** (35.149 B / `3972dc9744f6`) | 🟢 **VIVO: push 2026-12-03**, 10★ | Workbench que asiste al investigador en el estudio de variación genética caso a caso |
| **Katsu** (Bento) | [`bento-platform/katsu`](https://github.com/bento-platform/katsu) | ⚠️ **LGPL-3.0** (7.652 B / `e3a994d82e64`) | 🟢 **VIVO: push 2026-12-06**, 5★ | Servicio de metadatos **basado en Phenopackets** de la plataforma Bento |
| **seqr** | [`broadinstitute/seqr`](https://github.com/broadinstitute/seqr) | ⚠️ **AGPL-3.0** (34.520 B / `57c8ff33c9c0`) | 🟢 **VIVO: push 2026-12-07**, **222★** | **La plataforma de análisis de genómica de enfermedad rara más adoptada del mundo**, del Broad Institute |
| **RDP** | [`PavlidisLab/rdp`](https://github.com/PavlidisLab/rdp) | **Apache-2.0** (**11.357 B / `c71d239df917`**) | 🟡 push 2026-06-16, 5★ | Registro de **investigadores** por gen, del programa canadiense de modelos de enfermedad rara |
| **Saúde Raras** | [`josircg/saudesraras`](https://github.com/josircg/saudesraras) | ⚠️ **EUPL-1.2** (13.865 B / `6e5399ad2f45`) | 🟡 push 2026-11-02, 1★ | Plataforma web brasileña que registra y da soporte a doenças raras. ⚠️ **Proyecto brasileño bajo la licencia pública de la UNIÓN EUROPEA** |

**7 filas reales, licencia por bytes el 2026-12-07.**

### 🔴 El hallazgo de arquitectura de licencia, y decide cómo se customiza

**De las 7 plataformas, SEIS son copyleft (AGPL ×2, GPL, LGPL, EUPL) y la única permisiva —`rdp`— es un
registro de INVESTIGADORES, no de pacientes.** ==> ***!!! **NO HAY NINGUNA PLATAFORMA DE REGISTRO DE
PACIENTES DE ENFERMEDAD RARA CON LICENCIA PERMISIVA EN EL MUNDO. La regla de personalización de esta KB
se aplica en su forma más estricta: `seqr`, `radar`, `rosalution` y `katsu` SE CORREN AL LADO y se habla
con ellos por sus interfaces; NO SE FORKEAN. Y el candidato obvio a forkear —`RDRF`, que es la única
plataforma GENERAL— es justamente el que NO TIENE FICHERO DE LICENCIA Y LLEVA TRES AÑOS Y MEDIO PARADO:
forkearlo sería heredar un proyecto muerto sin concesión que leer.** !!!***

🟢 **Dónde SÍ se pone IA encima sin tocar la licencia: `seqr` es AGPL y es el sistema que el cliente YA
TIENE.** La capa agéntica se monta **fuera**, consumiendo y devolviendo **Phenopackets** —que son
**BSD-3-Clause**— y los Phenopackets son exactamente el contrato que `katsu` ya habla. ⇒ **El Phenopacket
es la frontera de licencia del plano: a un lado el copyleft del sistema del cliente, al otro el MIT del
pegamento del studio, y en medio un esquema BSD-3-Clause que ninguno de los dos contamina.**

### ⚠️ El hueco de vertical que sí existe, y es concreto

**NINGUNA de las 7 plataformas codifica ORPHAcode en el punto de atención, y NINGUNA emite al canal de
un registro nacional.** Las 7 son plataformas de **investigación o de cohorte**, no de **notificación**.
⇒ **La vertical ausente es el CODIFICADOR ADMINISTRATIVO: la pieza que mira la historia del paciente, se
pronuncia sobre el ORPHAcode y deja la decisión firmada por una persona. `orphacode` devuelve 9 repos en
el mundo, techo 3★, y ninguno hace esto.**

## Pase 2026-12-08 (c27) — la vertical de la rehabilitación: el «Odoo» de este plano **lo publica la OMS, es un paquete de DHIS2, y es el primero de esta KB que NO se distribuye por GitHub**

**Pregunta de este pase: ¿hay un sistema de rehabilitación open source, en producción, customizable con
una capa agéntica encima? Respuesta medida: SÍ, y no está donde esta KB lleva 27 pases mirando.**

| Plataforma | Licencia | Estado | Qué cubre | Veredicto para un encargo |
|---|---|---|---|---|
| **WHO RHIS – Rehabilitation toolkit** (paquete digital **DHIS2**) | ⚠️ **NO VERIFICADA** — no descargué el paquete | Publicado por la OMS; **recogida global de datos ABIERTA de nov-2026 a ene-2027** | Guía + **paquete DHIS2 preconfigurado** con formularios de entrada y cuadros de mando; **15 indicadores (8 nucleares toda instalación, 1 primaria, 6 con sala de rehabilitación)** | 🥇 **ES EL NIVEL DE ENTRADA DEL PLANO Y LA VENTANA ESTÁ ABIERTA AHORA.** Caso real: **Uganda priorizó 6 indicadores nucleares y los lanzó en DHIS2 en 25 instalaciones de referencia.** No es una plataforma clínica: es el **sistema de información de gestión**, que es exactamente la capa que el regulador mira. |
| [introlab/opentera](https://github.com/introlab/opentera) | **Apache-2.0** (11.358 B, canónico, verificado) | **Vivo** (push 2026-11-24, 25★, 12 forks) | Servidor + microservicios de **telerrehabilitación**: sesiones, participantes, dispositivos, vídeo, servicios acoplables | 🥇 **El único «producto» permisivo y vivo del plano.** Laboratorio universitario serio (Sherbrooke, con `rtabmap` a 4.149★). **Es la plataforma sobre la que se monta la capa agéntica, no el EMR.** |
| **DHIS2** (núcleo) | **BSD-3-Clause** (núcleo, heredado de pases anteriores de esta KB) | Vivo, despliegues nacionales | Sistema de información sanitaria de nivel ministerial | **Es el huésped del paquete de rehabilitación de la OMS.** Esta KB ya lo tenía mapeado desde c15; **lo nuevo de c27 es que el plano de la rehabilitación tiene módulo oficial para él.** |
| **OpenMRS / OpenEMR / Medplum** | heredado de pases anteriores | Vivos | EMR genérico | ⚠️ **`openmrs rehabilitation` da CERO repos.** Sirven de historia clínica, **no traen nada de rehabilitación**: la CIF, el FIM y la Sección GG hay que construirlos encima. |
| [admiralakber/physio-rom](https://github.com/admiralakber/physio-rom) | **AGPL-3.0** | 🔴 **MUERTO: 8 años y 4 meses sin push** (2018-08-02) | Informes de rango de movimiento por visión computacional | ❌ **El más estrellado de su búsqueda (31★) y el más muerto.** Se cita como antecedente, no se adopta. |
| **RDRF** (heredado de c26) | sin fichero de licencia | muerto | — | ❌ Registro de enfermedad rara, no de rehabilitación. **Se nombra sólo para que nadie lo reutilice por proximidad.** |

### El hallazgo vendible de la vertical

**NINGUNA de las plataformas de la tabla produce el documento que el pagador exige, y los dos pagadores
más duros del plano piden documentos DISTINTOS E INCOMPATIBLES:**

- **North America** quiere el **IRF-PAI v4.4** (vigente 2026-10-01), con **Sección GG** codificada en escala de 6 puntos al ingreso y al alta, **15 ítems, puntuación 15–90**. **Cero implementaciones abiertas en el mundo.**
- **APAC (Japón)** quiere el **実績指数** (índice de resultado) del 回復期リハビリテーション病棟: un **COCIENTE** cuyo numerador es la suma de **ganancia de ítems motores del FIM** y cuyo denominador es la suma de **días de estancia corregidos por el tope de días del tipo de sala**. **Cero implementaciones abiertas en el mundo.**

⇒ **LA VERTICAL AUSENTE DE ESTE PLANO ES EL GENERADOR DE INSTRUMENTO DEL PAGADOR: la pieza que lee la
evolución funcional del paciente, calcula el instrumento de SU jurisdicción y deja la firma en un
clínico.** Es la misma forma de hueco que c25 encontró en el registro de tumores (abstracción NAACCR) y
que c26 encontró en la enfermedad rara (codificador ORPHAcode) — **TERCER plano consecutivo con la misma
ausencia, y es la tercera vez que el hueco está en el ACTO ADMINISTRATIVO y no en el acto clínico.**

**La diferencia comercial de ESTE plano respecto a los dos anteriores:** aquí el instrumento **no es una
etiqueta, es una CUENTA**, y en Japón **esa cuenta fija el precio de la cama**. ⇒ **El cliente no compra
«cumplimiento», compra aritmética auditable.** Eso es más fácil de vender y mucho más fácil de
equivocar, y por eso `P93` especifica la prueba de aceptación antes que el producto.

### ⚠️ Lo que NO pude verificar de esta vertical, dicho en vez de rellenado

- **No descargué el paquete DHIS2 de la OMS**, así que **su licencia, su formato y su importabilidad quedan DECLARADOS NO VERIFICADOS.** Toda la fila nº1 descansa en fuente secundaria (toolkit + caso de Uganda).
- **No encontré ni un solo módulo de rehabilitación de un EMR open source.** No es que no lo liste: **lo busqué (`openmrs rehabilitation`, `openemr therapy`, `rehabilitation EHR module`) y las tres consultas dan CERO.**
- **No hay oligopolio medido aquí**, al contrario que en el final de la vida (c22, donde el nivel de entrada lo ocupaban cuatro propietarios). **No censé el mercado propietario de rehabilitación (WebPT, Raintree, Net Health): sólo vi la huella de `api-evangelist/webpt`, que es un perfil de API de terceros, sin licencia.** ⇒ **Hueco declarado: no sé contra quién se compite en el nivel de entrada de North America.**

## Pase 2026-12-09 (c28) — la vertical de la DOSIS: hay UN producto open source en producción, y la obligación se está comprando como SERVICIO, no como software

**Modelo de esta vertical:** no se construye el monitor de dosis de cero. El plano tiene **un** sistema
abierto desplegado en hospitales reales y **cuatro** suites propietarias de fabricante. Lo que no tiene
nadie —ni abierto ni cerrado— es la capa que convierte el dato de dosis en **el informe que el inspector
pide**. Licencias verificadas por bytes (2026-12-09); digests nombrados en línea
(**`md5raw`** = `md5sum` crudo · **`sha256ns`** = `tr -d '[:space:]' | sha256sum | cut -c1-12`).

| Plataforma | Licencia / modelo | Estado real | Qué permite poner encima |
|---|---|---|---|
| **OpenREM** — `bitbucket.org/openrem/openrem` · espejo [alanphys/openrem](https://github.com/alanphys/openrem) | **GPL-3.0-or-later + permiso adicional §7** (Royal Marsden NHS FT; prohibido usar su nombre en anuncio público sin consentimiento escrito). Verificado por bytes: `LICENSE` **1.065 B** / 170 w / 22 l · md5raw `7859a42528f6` · sha256ns `2d5b9df9d761` | **EN PRODUCCIÓN.** Importa RDSR y cabeceras; TC, radiografía planar, fluoroscopia y mamografía; filtros, gráficas, **mapas de dosis en piel**, exportación a hoja de cálculo; **por defecto no retiene nombre ni fecha de nacimiento.** ⚠️ **Pin `django>=3.2.25,<4`: Django 3.2 está EOL desde abril de 2024** (medido en su `requirements.txt`). 🟢 **Y Highcharts YA NO está: `plotly==5.24.1` desde 1.0.0b3 (2025-12-02) ⇒ la objeción de licencia comercial que repiten sus fichas secundarias es FALSA HOY.** | La base evidente. **Copyleft fuerte ⇒ lo que se le cuelgue por GPL se contagia; la vía limpia es un SERVICIO SEPARADO que consuma su base de datos o su exportación, no un fork.** |
| [cstroie/dozimetrix](https://github.com/cstroie/dozimetrix) | **MIT canónico** verificado por bytes: `LICENSE` **1.070 B** / 169 w / 21 l · md5raw `42ef469e802b` · sha256ns `5cc8037accaa` | ⚠️ **«Early design phase» por declaración de su propio README. NO es producción.** Creado 2026-11-21, pusheado 2026-12-08. Python 3.12/FastAPI/SQLAlchemy 2, pydicom+pynetdicom, MariaDB o SQLite, UI con **ECharts (Apache-2.0)**. **Importa una base OpenREM existente.** | 🥇 **La única ruta PERMISIVA de la vertical, y su función «importa OpenREM» es la bisagra: permite migrar de copyleft a MIT sin perder el histórico de dosis.** Riesgo honesto: es un proyecto de un autor, 0★, en diseño. |
| [giacbli/DcmStoreService](https://github.com/giacbli/DcmStoreService) | MIT **+ avisos de terceros**, `LICENSE` **3.315 B** / 492 w / 70 l · md5raw `577e18889a1e` · sha256ns `72148c1f3e5f` · badge NOASSERTION | Mantenido (2026-09-24), 1★. Servidor DICOM ligero para **recibir y almacenar imágenes y RDSR**. | La **puerta de entrada** cuando no se quiere tocar el PACS: la modalidad envía el RDSR aquí y el pipeline lo lee de disco. |
| **Bayer Radimetrics** · **Siemens teamplay Dose** · **GE DoseWatch** · **Sectra DoseTrack** · **Qaelum DOSE** | Propietario | El nivel de entrada real. Las fichas de mercado describen a Radimetrics como monitorización, analítica, **benchmarking** y gestión de protocolos multi-modalidad, y teamplay Dose como gestión de dosis **en nube** de ámbito empresarial. Qaelum y Volpara aparecen catalogadas como proveedores de nicho frente a GE y Siemens como mayores. | **Contra esto se compite.** ⚠️ **No medí precios ni cuota: las cuatro suites vienen de informes de pago resumidos, y lo digo en vez de inventar un ranking.** |

### 🥇🥇 El dato de compra del pase, y es un hecho de licitación, no una opinión

En Reino Unido la obligación de **IR(ME)R 2017** (el empleador debe tener un procedimiento de evaluación
de dosis al paciente, Anexo 2(e); la CQC inspecciona) **no se está satisfaciendo comprando software: se
está comprando como servicio de física médica.** Un anuncio de licitación del NHS de 2025 pide a un
proveedor de física médica entregar un **«annual dose survey — data extraction, analysis and report»** y
**asistir a las visitas de la CQC**, con contrato del **2026-01-01 al 2028-12-31.**

⇒ ***!!! **ESTA ES LA FORMA COMERCIAL DEL PLANO Y CONTRADICE LA TESIS DE COMPRA DE 18 PASES DE ESTA KB:
el obligado NO está buscando un producto, está comprando HORAS DE EXPERTO que terminan en un INFORME
ANUAL. El entregable vendible no es un monitor de dosis —ya lo tiene, o lo tiene el fabricante— es la
EXTRACCIÓN, el ANÁLISIS y el INFORME, repetidos cada año y defendibles ante el inspector.*** !!!***
🟢 **Y eso es exactamente lo que automatizan las cinco piezas MIT de `agents/top.md`: un servicio
recurrente con margen, no una licencia.** 📌 **Es además la primera vez en esta KB que localizo el
PRESUPUESTO del plano en un documento de contratación en vez de en un informe de mercado.**

### ⚠️ Lo que NO pude verificar de esta vertical, dicho en vez de rellenado

- **NO desplegué OpenREM ni `dozimetrix`.** Todo lo funcional viene de su documentación, su README y sus
  **ficheros de dependencias** (eso sí lo bajé y lo leí). **No corrí una importación de RDSR de prueba, y
  por tanto no he comprobado que `dozimetrix` importe de verdad una base OpenREM:** es una afirmación de
  su README y la marco como tal. **Es la acción nº1 que dejo abierta y es ejecutable sin paciente.**
- **El pliego del NHS lo leí en resumen de buscador, no en `find-tender.service.gov.uk`.** El importe del
  contrato **no lo tengo**. La ventana de fechas y el objeto sí aparecen citados.
- **No censé el mercado propietario con cifras propias**: las cuatro suites y sus funciones vienen de
  resúmenes de informes de pago. **No sé la cuota de ninguna.**
- **No hay módulo de dosis en ningún EMR abierto**, y no es que no lo liste: busqué el sustrato de
  aplicación con 17 tokens (ver `repos/foundations.md`) y la capa no existe.

## Pase 2026-12-10 (c29) — la vertical de la LISTA DE ESPERA: **no hay «Odoo» y la razón es nueva en esta KB** — el nivel de entrada lo ocupa **un módulo dentro del sistema de otro**, y en LATAM lo ocupa **un robot que teclea en la pantalla del Estado**

En 28 pases esta KB ha encontrado cuatro razones para que no haya un «Odoo» de un plano: el nivel de
entrada está **prohibido** (c19, órgano), **ocupado por un sistema estatal gratuito** (c20, sangre),
**ocupado por un oligopolio** (c22, final de la vida) o **el plano no es un sistema** (c23, sepsis).
**Este plano aporta la quinta: la lista de espera NO ES UN PRODUCTO EN NINGÚN MERCADO, es un MÓDULO del
sistema de admisiones que el hospital ya tiene** — y por eso no hay nada que instalar, ni abierto ni
cerrado.

### Lo que realmente ocupa el nivel de entrada, por región

| Región | Qué ocupa el nivel de entrada | Licencia / naturaleza | Qué puede hacer un estudio encima |
|---|---|---|---|
| **EMEA** (Inglaterra) | El módulo de *patient administration* del **PAS/EPR** ya instalado, más **la estadística RTT publicada** como fuente de verdad externa | propietario (el PAS) + **OGL v3.0** (el dato) | **Validación y predicción de incumplimiento al lado**, sin tocar el PAS: es exactamente lo que hace [reory/nhs-performance-dashboard](https://github.com/reory/nhs-performance-dashboard) (**MIT verbatim**, inv `244c9ed9d8b2`) con DuckDB. **El reloj vive en el PAS; la alarma puede vivir fuera.** |
| **EMEA** (Portugal, España) | El sistema de gestión hospitalaria del SNS, con los **TMRG** / el **SILE** como obligación de reporte | propietario / estatal | **La tabla de parámetros por jurisdicción y el motor de umbral por prestación** (`P103`): en Portugal el umbral es por prestación y prioridad, y eso es configuración, no desarrollo. |
| **APAC** (Australia, Nueva Zelanda) | El sistema de *elective surgery waiting list* de cada jurisdicción estatal | propietario / estatal | **Auditor de consistencia de CATEGORÍA** (`P106`), porque el umbral es exacto y el criterio de entrada al umbral no lo es. En NZ, **reconstruir los indicadores de flujo que el regulador retiró** (`P107`). |
| **LATAM** (Brasil) | 🔴 **El SISREG del DATASUS — cerrado, sin API pública, y el nivel de entrada abierto lo ocupan ROBOTS DE INTERFAZ** | el sistema es estatal; los robots, **sin concesión o GPL-3.0** | **Es el único sitio del plano donde el nivel de entrada abierto está REALMENTE ocupado, y por RPA.** [Mrpac6689/AutoReg](https://github.com/Mrpac6689/AutoReg) (GPL-3.0 bilingüe, empujado 2026-12-04) y [thais-bm/Sisreg-Bot](https://github.com/thais-bm/Sisreg-Bot) (Playwright, sin concesión). ⚠️ **Ninguno de los dos es adoptable como está**: uno es copyleft, el otro no tiene licencia. **La oportunidad es escribir el equivalente en MIT.** |
| **LATAM** (Chile) | El sistema de gestión del GES en los 29 Servicios de Salud + **Hospital Digital** | estatal | **El expediente de la garantía incumplida**, porque en Chile el incumplimiento genera un **derecho exigible con ruta de reclamo a la Superintendencia** (`P105`). |
| **North America** | El EHR (Epic / Cerner / Oscar en Canadá) y, para veteranos, el sistema del **VA** | propietario | **El disparador de elegibilidad**: en EE. UU. el incumplimiento de los 20 / 28 días **habilita atención pagada fuera**, así que el cálculo del umbral **mueve dinero** (`P104`). |

### Las plataformas abiertas que **podrían** alojar el reloj, y lo que les falta exactamente

| Plataforma | Licencia (verificada por bytes 2026-12-10) | ★ / `pushed` | Lo que ya trae | Lo que le falta para este plano |
|---|---|---|---|---|
| [openemr/openemr](https://github.com/openemr/openemr) | **GPL-3.0**, `LICENSE` 35.147 B, md5raw `d32239bcb673` | 5.683★ / **2026-12-09** | agenda, episodios, derivaciones | **el reloj**: no hay arranque/parada configurable ni umbral por prioridad |
| [openmrs/openmrs-core](https://github.com/openmrs/openmrs-core) | badge **NOASSERTION** (aviso propio) | 2.020★ / **2026-12-09** | modelo clínico extensible | la lista de espera **no es un concepto del modelo** |
| [dhis2/dhis2-core](https://github.com/dhis2/dhis2-core) | **BSD-3-Clause**, `LICENSE` 1.517 B, titular University of Oslo | 362★ / **2026-12-10** | agregación, indicadores, reporte territorial | el caso **individual**: DHIS2 agrega, no sigue a un paciente por el reloj |
| [HospitalRun/hospitalrun-frontend](https://github.com/HospitalRun/hospitalrun-frontend) | **MIT verbatim**, inv `244c9ed9d8b2`, `package.json` concuerda | 6.884★ / 🔴 **2023-01-09** | front de hospital completo | **está muerto hace casi cuatro años.** No partir de aquí. |
| [arshc0der/Operation-Scheduler-For-Hospital-Management](https://github.com/arshc0der/Operation-Scheduler-For-Hospital-Management) | **MIT verbatim**, inv `244c9ed9d8b2` | 3★ / 2025-08-25 | programación de quirófano con reordenación por urgencia | es **la capa de abajo**: el recurso, no la cola |

⇒ 📌 **LA RECOMENDACIÓN DE VERTICAL DE ESTE PLANO, Y ES DISTINTA A LAS 28 ANTERIORES: NO SE PARTE DE UNA
PLATAFORMA. Se parte de `NHSRwaitinglist` (MIT, teoría de colas) + la estadística pública + una tabla de
parámetros por jurisdicción, y se ENTREGA AL LADO del sistema de admisiones que el cliente ya tiene.**
El motivo es el `Trend 102`: lo regulado es el reloj, el reloj ya vive en el PAS del cliente, y **sustituir
el PAS no está en el perímetro de ningún encargo razonable.** 🔵 **Lo que sí está es la alarma, la
validación, el auditor de categoría y el expediente de incumplimiento** — cuatro entregables que no
requieren tocar el sistema de registro.

## Pase 2026-12-10 (c30) — la vertical de la DENEGACIÓN: **el «Odoo» de este plano existe, se llama OpenEMR, es el ÚNICO sistema abierto del mundo con facturación X12 837P/835 nativa y certificación ONC — y es GPL-3.0**, así que el nivel de entrada está ocupado por una pieza que no se puede entregar cerrada

**La pregunta de esta sección, como en los 29 pases anteriores: ¿qué ocupa hoy el nivel de entrada, y
qué puede hacer un estudio ENCIMA sin reescribirlo?**

### Lo que realmente ocupa el nivel de entrada, por región

| Región | Qué ocupa el nivel de entrada | Licencia / naturaleza | Qué puede hacer un estudio encima |
|---|---|---|---|
| **North America** | El **RCM del EHR** (Epic, Cerner/Oracle) y, en abierto, **[openemr/openemr](https://github.com/openemr/openemr)** — el único con **837P/835 nativo + certificación ONC** | propietario; OpenEMR **GPL-3.0** | 🔴 **El nivel de entrada abierto está OCUPADO y es COPYLEFT.** ⇒ **No se parte de OpenEMR para entregar: se usa como BANCO DE PRUEBAS y como sistema externo con el que se integra.** Lo que se entrega al lado es el **rastro de auditoría de revisión humana** que exigen AZ/IN/IA/GA/WA (`P112`), que no toca el sistema de registro. |
| **North America** (incumbentes de denegación) | **Waystar, R1 RCM, Experian Health, Epic** como suites de *denials intelligence* | propietario | **Competir con la suite es perder.** Lo que la suite no da es la **prueba de que una PERSONA revisó**: eso es nuevo de 2026 y es un expediente, no un *dashboard*. |
| **EMEA** | 🔴 **NADA, Y ES UNA AUSENCIA CON SENTIDO.** En pagador único no hay adjudicación comercial reclamación a reclamación, así que **no existe el equivalente del 835 ni de CARC** | — | **El plano no se traslada.** Lo que EMEA regula es el **dato** (EHDS) y el **riesgo** (AI Act), no el veredicto. ⚠️ **Alemania (DRG/MDK), Países Bajos y Suiza SÍ tienen pagador múltiple y NO los medí** (`G30-8`). |
| **APAC** | 🔴 **NO MEDIDO EN ESTE PLANO** (`G30-9`) | — | Declarado como hueco, no como ausencia. |
| **LATAM** (Brasil) | 🥇 **El par ANS: el padrão TISS (julho/2026) y la Tabela 38 de códigos de glosa**, dentro del sistema de faturamento del hospital o de la operadora | el padrão es **estatal y publicado**; el software, propietario | 🥇 **ES EL HUECO MÁS LIMPIO DEL PASE.** La obligación es **nacional, codificada y con plazo contractual** (RN 503/2022), hay **tasa publicada** (Anahp: 1,96 % en 2024) — y **el mejor artefacto abierto del mundo sobre la Tabela 38 tiene 3★ y está parado desde 2022** (`P113`). |
| **LATAM** (Colombia, México) | 🔴 **NO MEDIDOS** (`G30-10`) | — | Colombia tiene régimen de glosas propio; declarado sin medir. |

### Las plataformas abiertas que **podrían** alojar este plano, y lo que les falta exactamente

| Plataforma | Licencia | ★ / forks | `pushed` | Qué tiene y qué le FALTA para este plano |
|---|---|---|---|---|
| [openemr/openemr](https://github.com/openemr/openemr) | **GPL-3.0** | **5.683★** / 3.174f | **2026-12-10** | 🥇 **TIENE lo que ninguna otra: 837P/835 nativo, certificación ONC, portal, FHIR R4.** **LE FALTA** la capa de denegación: clasificación CARC/RARC, cola de apelación, expediente de revisión humana. ⚠️ **Y es copyleft: la capa nueva se entrega AL LADO, por API.** |
| [openmrs/openmrs-core](https://github.com/openmrs/openmrs-core) | MPL-2.0 w/ Healthcare Disclaimer (badge `NOASSERTION`, aviso propio — ver c20) | ~2.020★ | vivo | **NO tiene módulo de facturación ni de reclamaciones en el núcleo**; la ruta habitual es **Bahmni**, que añade **Odoo** para facturar. ⇒ **Para este plano OpenMRS entra por Bahmni/Odoo, no por su núcleo.** |
| [hapifhir/hapi-fhir](https://github.com/hapifhir/hapi-fhir) | **Apache-2.0** (*grant* `c3716932c584`) | **2.466★** / 1.526f | **2026-12-10** | 🟢 **La pieza PERMISIVA sobre la que sí se puede construir cerrado.** Es la frontera que CMS-0057-F exige (FHIR R4 / US Core / SMART) **a 22 días**. **LE FALTA** todo el lado X12: HAPI habla FHIR, el veredicto viaja en 835. ⇒ **El puente 835 ↔ FHIR es trabajo de estudio, y es `P110`.** |
| [jf-tech/omniparser](https://github.com/jf-tech/omniparser) | **MIT verbatim** | **1.084★** / 82f | 2026-11-27 | 🟢 **Es el «Odoo» del PARSEO, no de la vertical**: resuelve la lectura del 835 de forma declarativa y permisiva. **LE FALTA** todo lo clínico y todo lo de negocio. **Es cimiento, no plataforma.** |

### 🔴 El hallazgo de vertical de este pase, y es nuevo en esta KB

**En los 29 pases anteriores, cuando esta KB encontraba el nivel de entrada OCUPADO, lo ocupaba un
propietario (c22: oligopolio de cuatro), un organismo de la ONU en copyleft (c25: CanReg5), un
paquete de la OMS fuera de GitHub (c27: DHIS2) o un robot de interfaz (c29: SISREG).**

**Aquí lo ocupa, por primera vez, el EMR abierto más implantado del mundo — con la funcionalidad
exacta del plano ya dentro — y el problema no es que falte: es que es GPL-3.0 y está empujado HOY.**

⇒ **La consecuencia práctica es la inversa de la de c29.** En la lista de espera la oportunidad era
*escribir en MIT lo que sólo existía en GPL o sin licencia*. **Aquí no hace falta reescribir nada: el
substrato permisivo YA existe y es abundante** (`repos/foundations.md`: 13 piezas verificadas).
**Lo que hay que escribir es la capa de ARRIBA, y hay que escribirla sabiendo que en siete estados la
decisión no la puede firmar la máquina.** 🔵 **Es la primera vertical de esta KB donde el límite del
entregable lo fija el DERECHO ADMINISTRATIVO y no la licencia del software.**

---

## Pase 2026-12-11 (c31) — el vertical de la RETINOPATÍA DIABÉTICA: **no existe una plataforma open source de programa de cribado** — los verticales reales de este plano son PROGRAMAS NACIONALES, y el más antiguo es de LATAM

**Lo buscado y no encontrado, dicho explícitamente:** una plataforma abierta que haga lo que un
programa de cribado necesita —convocatoria de la cohorte diabética, captura, control de calidad de
imagen, gradación, **derivación** y **recitación a 12 meses** con trazabilidad—. **No existe.**
Lo más cercano medido:

| Pieza | Licencia por bytes | ★ | `pushed` | Qué hace de verdad | Región |
|---|---|---|---|---|---|
| [clinicedc/edc-retinopathy](https://github.com/clinicedc/edc-retinopathy) | `LICENSE` **35.149 B** · **GPL-3.0** | **0★** | 2026-09-23 | 🥇 **Lo único con forma de flujo**: expone una API para cámara de fondo de ojo; resuelve el sujeto, sube imágenes, **ficheros DICOM** e informes, y consulta estado. Módulo del EDC clínico, **no un programa de cribado** | Global |
| [mpairwe7/OptiscanAI](https://github.com/mpairwe7/OptiscanAI) | `LICENSE` **11.357 B** · **Apache-2.0** · `c71d239df917` | 1★ | 2026-11-21 | Cribado retiniano con ingesta **DICOM**, operación offline y cobro por MTN MoMo; pensado para la Uganda rural | EMEA |
| [Omm-Sanjog/DR-Retinopathy-Fundus-Camera-](https://github.com/Omm-Sanjog/DR-Retinopathy-Fundus-Camera-) | `LICENSE` **1.418 B** · **MIT íntegro + descargo médico** | 0★ | 2026-11-02 | Cámara de fondo de ojo de bajo coste que **grada offline en una Raspberry Pi 5** (EfficientNet-B0, ONNX, captura con compuerta de calidad). QWK 0,877, sensibilidad de RD referible 93,7 % | APAC |

⚠️ **Tres filas y ninguna es una plataforma.** La de más forma de flujo es **GPL-3.0 con 0★**, lo que
significa que no hay comunidad detrás, y su copyleft obliga a la arquitectura *agente al lado* si el
entregable del cliente no debe heredar la obligación.

### Los verticales que SÍ existen son programas nacionales, y ninguno es software que puedas descargar

| Programa | Región | Estado medido | Qué se puede reutilizar |
|---|---|---|---|
| 🥇 **`DART` / `Hospital Digital` (MINSAL, Chile)** | **LATAM** | 🟢 **En producción pública desde mayo de 2018**; **1.368.471** diagnósticos reportados (prensa, `G31-2`) | **El MODELO OPERATIVO, no el código**: IA + telemedicina sobre atención primaria pública. Es el precedente más fuerte del mundo y está en español |
| **`SiDRP` + `SELENA+` (Synapxe / SNEC, Singapur)** | **APAC** | 🟡 Integrado en el programa nacional en **triaje semiautomático**; >100.000 cribados/año; ahorro modelado ~**20 %** | La **arquitectura de triaje semiautomático**: la IA filtra, el humano confirma. Es la plantilla que EMEA aceptará antes que la autónoma |
| **`DESP` (NHS England)** | **EMEA** | 🔴 **El UK NSC NO recomienda el *automated grading*** (consulta 2026-05-11, cierre 2026-08-03) | La **especificación de gradación y el gate de evidencia**: 8 algoritmos CE sobre 1,2 M de imágenes, 83,7–98,7 % |
| **`ARDA` (Google/Verily) en Aravind Eye Care y Tailandia** | **APAC** | 🟢 >**1 millón** de pacientes cribados en India, Tailandia y Australia | El precedente de **volumen en recursos limitados**; el modelo es cerrado |
| **Atención primaria, Porto Alegre (Brasil)** | **LATAM** | 🟡 Estudio: **100 % de sensibilidad, 0 falsos negativos** (n=134, smartphone+IA) en el Programa Nacional de Saúde da Família; **sin estrategia nacional de cribado** | La prueba de que el **smartphone basta**; y el límite: la IA «sólo puede apoyar al médico o usarse en investigación» |

📌 **Lectura para el studio: en este plano NO se parte de una plataforma, se parte de un PROGRAMA.**
El activo reutilizable no es un repo, es el **precedente chileno** —ocho años de producción pública
en un sistema de salud latinoamericano— y la **arquitectura singapurense de triaje semiautomático**,
que es la única que un regulador EMEA está dispuesto a mirar hoy. El código se compone con las 7
piezas permisivas de `repos/foundations.md` (c31); la plataforma **se construye**, porque no existe.

### Encaje con los verticales ya listados arriba

- **Medplum (Apache-2.0)** o **OpenMRS (MPL-2.0)** aportan el registro del paciente, el agendamiento y
  la recitación; ninguno trae oftalmología, pero el bucle de derivación/recitación —que es el cuello
  de botella REAL de este plano (`0,09 %` de uso en EE. UU. con permiso y pago concedidos)— es
  exactamente lo que estas plataformas ya hacen.
- **dcm4chee (MPL-1.1)** es el archivo DICOM donde viven las imágenes de fondo de ojo; `edc-retinopathy`
  y `OptiscanAI` ya hablan DICOM, así que el encaje es directo.
- **CARE (MIT)** y **Bahmni (MPL-2.0)** son la vía cuando el despliegue es de recursos limitados, que
  es el escenario de los dos únicos precedentes de volumen del plano (Chile y Aravind).
## Pase 2026-12-11 (c32) — verticales de farmacovigilancia: **la vertical de referencia del mundo es de PAGO y la opera una fundación de la OMS** — el patrón «Odoo» vuelve a no trasladarse, y esta vez por una razón distinta

En `c15` esta KB concluyó que el patrón «Odoo» (vertical abierta, enorme, customizable) **no se
traslada a salud**. Este plano lo confirma por una vía nueva: aquí **sí** existe la vertical de
referencia, está desplegada en los sistemas nacionales de más de un centenar de países… y **no es
abierta**, sin ser tampoco un producto comercial al uso.

### Plataformas reales del plano, con su situación de licencia

| Plataforma | Qué es | Licencia / modelo | Customizable con capa agéntica |
|---|---|---|---|
| **VigiFlow** (Uppsala Monitoring Centre) | el sistema de gestión de casos del **Programa de Vigilancia Farmacéutica Internacional de la OMS**; alimenta **VigiBase** | 🔴 **NO abierto.** La UMC cobra **cuota de licencia escalada por el método Atlas del Banco Mundial** (fuente secundaria, `G32-3`) | ❌ no hay código; sí hay integración por E2B(R3) |
| [FreeVigilance/E2B](https://github.com/FreeVigilance/E2B) | el único intento de vertical PV completa abierta que he encontrado vivo | 🔴 **GPL-3.0** · 35.129 B · **2★** · rama `master` · push 2024-06-04 | ⚠️ copyleft: una capa agéntica encima que se distribuya contagia |
| **OpenVigil** | análisis de desproporcionalidad sobre datos tipo FAERS, web | 🔴 **GPLv2 / GPLv3** · alojado en **SourceForge, no GitHub** | ⚠️ copyleft |
| [pharmacologie-caen/vigicaen](https://github.com/pharmacologie-caen/vigicaen) | toolbox R de análisis de **VigiBase** (publicado en JOSS) | 🔴 **CeCILL-2.1** declarada en `DESCRIPTION`; badge `NOASSERTION` | ⚠️ copyleft francés |
| [Shakesbeery/vigipy](https://github.com/Shakesbeery/vigipy) | la matemática de señal (PRR/ROR/BCPNN/MGPS) como librería | 🟢 **MIT** · `1.020 B / fe2a9817987f` | ✅ **sí — es la pieza sobre la que se construye** |
| **ERPNext / Frappe Health** | el ERP hospitalario abierto que el sector cita como «el Odoo de salud» | 🔴 **GPL-3.0** (confirmado por reseña secundaria; el módulo sanitario lo lleva ahora el proyecto Marley Health) | ⚠️ copyleft; sirve como sistema de registro, no como motor PV |
| **VigiMed** (ANVISA) | la pasarela **obligatoria** de notificación en Brasil | 🔴 sistema público, no distribuible | ❌ integración por formato, no por código |

### La regla de personalización de este plano, por licencia

1. 🟢 **MIT disponible y suficiente para la MATEMÁTICA**: `vigipy` cubre la detección de señal
   completa. Ahí no hace falta nada propietario.
2. 🟢 **Apache-2.0 disponible para el SOBRE y la DEDUPLICACIÓN**: `e2br3` + `icsrmaker` +
   `vigiTwin`. Las tres permisivas, las tres verificadas por bytes en este pase.
3. 🔴 **Nada abierto para el DICCIONARIO.** Y es el único punto obligatorio de los tres
   (`Trend 131`).
4. 🔴 **Nada abierto y permisivo para la VERTICAL COMPLETA.** La única candidata abierta es GPL-3.0
   con 2★ y sin push desde 2024.

⇒ 📌 **La propuesta vendible no es «te montamos la vertical». Es «te montamos las tres capas
permisivas encima de tu VigiFlow/Argus/ARISg y nos paramos en MedDRA, que ya pagas tú».** Esta KB ya
lo intuía (`agents/top.md`: «el cliente ya paga MedDRA»); lo que añade este pase es la **banda de
precio** y la **prueba de que la frontera está declarada por los propios autores** de los repos.

### ★ La banda de precio de MedDRA, que convierte el bloqueo legal en una línea de presupuesto

| Suscriptor | Cuota anual MedDRA 2026 (fuente secundaria, `G32-3`) |
|---|---|
| Autoridades reguladoras | **0 USD** |
| Organizaciones sin ánimo de lucro / no comerciales / académicas | **0 USD** |
| Comercial, tramo mínimo (ingresos < 1 M USD) | **139 USD** |
| Comercial, tramo alto (ingresos 1–5 B USD) | **37.035 USD** |
| Alcance | **una sola suscripción por empresa**, de ámbito corporativo |
| 2027 | **+3 %** sobre las tarifas de 2026, en renovaciones a partir de 2027 |

📌 **Y aquí está la inversión comercial del pase: el obstáculo que mata la REDISTRIBUCIÓN abierta
cuesta, a escala de una empresa grande, unas decenas de miles de dólares al año.** Es
**jurídicamente absoluto y económicamente trivial**. ⇒ **no se vende un producto que incluya MedDRA;
se vende una capa que se conecta al MedDRA del cliente.** La distinción no es de matiz: decide si la
propuesta es viable o no lo es.

⚠️ **Toda esta tabla es de fuente secundaria.** `meddra.org`, `files.meddra.org` y `admin.ich.org`
devuelven **403** en este entorno (`Trend 138`). Queda abierto como **`G32-3`** y **no debe citarse
a un cliente sin releerlo en la fuente**.

## Pase 2026-12-12 (c33) — verticales de UDI: **el «Odoo» de este plano es un eQMS, y el único serio parte su licencia de forma que el COPYLEFT cae sobre el entregable y no sobre el código**

**La pregunta de la vertical.** ¿Existe un sistema open source, instalable y customizable, que un
fabricante de dispositivos use como sistema de registro para UDI? **Sí, pero no es un sistema UDI:
es un eQMS**, y la obligación UDI vive dentro de él como un expediente más.

| Plataforma | Repo / sitio | Licencia **medida** | Qué es | Veredicto Globant |
|---|---|---|---|---|
| **DearAuditor Open QMS Baseline** | [entius84/qms-baseline](https://github.com/entius84/qms-baseline) | 🔴 **PARTIDA**: `LICENSE` de 1.002 B que declara **Apache-2.0 para código** (`.github/`, `scripts/`, `services/`, `tools/`) y **CC BY-SA 4.0 para SOPs, plantillas y docs** (`docs/`, `sops/`, `wis/`, `records/`, `examples/`, `matrices/`) | eQMS nativo de GitHub: *issues*, PRs, Actions y Releases **son** el sistema de calidad. Cubre ISO 9001, ISO 13485, ISO 14971, IEC 62304, IEC 62366-1, ISO/IEC 27001, ISO/IEC 42001, GDPR | ⚠️ **ADOPTABLE CON CUIDADO QUIRÚRGICO.** Ver el aviso de abajo: **el copyleft está en la mitad que se entrega** |
| **OpenQMS.net** | openqms.net | **AGPL** | eQMS autoalojable en .NET + SQLite | ⚠️ AGPL: si se expone como servicio, obliga. Una reseña lo llama joven y sin trazabilidad demostrada de requisitos de dispositivo |
| **OxiQMS** | [ryancinsight/OxiQMS](https://github.com/ryancinsight/OxiQMS) | ✅ **MIT** — 🔴 **sólo en `Cargo.toml`, NO hay fichero `LICENSE`** | QMS en Rust orientado a 21 CFR 820, ISO 13485, ISO 14971 | ⚠️ Experimental por su propio README. **Caso de libro del canal MANIFIESTO de `c29`** |
| **Redmine** | redmine.org | **GPL-2.0** | Gestor de proyectos autoalojable | ⚠️ **No es un eQMS**: una reseña lo dice explícitamente. Requiere configuración y validación |
| Lista curada de eQMS de dispositivos | [alianov/Awesome-Medical-Device-QMS](https://github.com/alianov/Awesome-Medical-Device-QMS) | ✅ **MIT** 1.068 B → `fe2a9817987f` | Catálogo de opciones | ✅ Punto de partida; **la lista sí tiene licencia, al revés que la de agentes de salud** |

### 🔴🔴 El aviso que cambia la propuesta, y es la ley de las tres capas aplicada a la vertical

`qms-baseline` reparte licencias **por tipo de fichero**, y la reparte justo donde duele:

> **Código → Apache-2.0. SOPs, instrucciones de trabajo, plantillas, matrices y documentación →
> CC BY-SA 4.0.**

📌 **En un sistema de calidad el entregable al cliente SON LAS SOPs.** El código es andamiaje. Una
consultora que forkee la base, **adapte las SOPs a un cliente concreto y se las entregue, está
distribuyendo obra derivada de una obra ShareAlike**, con obligación de licenciar la adaptación en
los mismos términos. ⇒ **La mitad permisiva es la mitad que no se vende, y la mitad que se vende es
copyleft.** Tercera aparición de la ley de `c32` `Trend 131` y la primera en la capa vertical.

**Cómo se usa de todas formas, que es lo que el cliente quiere oír:** el propio proyecto dice que se
espeja en un repositorio privado controlado, se adapta, se valida y se aprueba antes de usarlo, y el
proveedor vende aparte paquetes de validación. ⇒ **Uso interno y espejo privado no son
distribución.** La obligación ShareAlike se dispara **al entregar las SOPs adaptadas como producto**.
**Camino limpio: entregar la CONFIGURACIÓN y la VALIDACIÓN como servicio, y dejar que las SOPs
derivadas vivan bajo CC BY-SA en el repositorio del cliente.** Eso es vendible y es legal.

### Lo que esta vertical NO tiene

**No hay ninguna plataforma vertical open source de UDI.** Nada equivalente a Odoo para ERP u
OpenMRS para historia clínica. El registro UDI vive como expediente dentro de un eQMS, o como
script suelto. ⇒ 📌 **La vertical de este plano es un hueco real, y el camino de entrada es
`qms-baseline` + la capa de lectura MIT (`eudamed-toolkit`, `php-access-gudid-consumer`) + el parser
de GS1 — no una plataforma que haya que encontrar.**


## Pase 2026-12-12 (c34) — las plataformas verticales del **ACCESO DEL PACIENTE**: **la sonda de licencias de esta flota habría declarado SIN LICENCIA al ERP abierto más estrellado del mundo** (42.114★) — y el fallo es la CAJA DE LAS LETRAS

**Qué se puede personalizar con IA encima, y bajo qué licencia de verdad.** Licencias leídas **por
bytes** desde `raw.githubusercontent.com`, liveza por `git ls-remote --exit-code`.

| Plataforma | Repo | Licencia **leída por bytes** | Insignia | ★ | **Rama por defecto** | Push | Qué aporta a este plano |
|---|---|---|---|---|---|---|---|
| **Medplum** — backend sanitario FHIR-nativo | [medplum/medplum](https://github.com/medplum/medplum) | ✅ **Apache-2.0** — 9.765 B (`LICENSE.txt`) | `Apache-2.0` | **2.865** | `main` | **2026-12-12** | 🥇 **La base vendorizable del plano.** Ya en fichas de esta KB (74 menciones) |
| **HAPI FHIR** — el servidor FHIR de referencia en Java | [hapifhir/hapi-fhir](https://github.com/hapifhir/hapi-fhir) | ✅ **Apache-2.0** — 11.357 B (`LICENSE.txt`) | `Apache-2.0` | **2.469** | **`master`** | 2026-12-11 | ✅ Donde se enchufa `trifork/hapi-fhir-export-client` para la exportación masiva |
| **OpenEMR** — historia clínica y gestión de consulta | [openemr/openemr](https://github.com/openemr/openemr) | 🔴 **GPL-3.0** — **35.147 B** | `GPL-3.0` | **5.690** | **`master`** | **2026-12-12** | ⛔ No vendorizable en cerrado. Es el sistema con el que el paciente pide su historial en miles de consultas |
| **ERPNext** — el ERP abierto más estrellado de GitHub | [frappe/erpnext](https://github.com/frappe/erpnext) | 🔴 **GPL-3.0** — **35.149 B** en **`develop/license.txt`** | `GPL-3.0` | **42.114** | **`develop`** | **2026-12-12** | ⛔ GPL. ⚠️ **Y desmiente la afirmación «ERPNext es MIT» que circula en material de vendors** |
| **Frappe Health** — módulo sanitario sobre ERPNext | [frappe/health](https://github.com/frappe/health) | 🔴 **GPL-3.0** — **35.149 B** en **`develop/license.txt`** | — | — | **`develop`** | — | ⛔ GPL, hereda de ERPNext. ⚠️ **`search/repositories` devuelve HTTP 422 para este repo** (ver abajo) |
| **OpenMRS** — la plataforma de HCE del sur global | [openmrs/openmrs-core](https://github.com/openmrs/openmrs-core) | ✅ **MPL-2.0** — 18.199 B (*«Mozilla»* en el bloque de título) | 🔴 **`NOASSERTION`** | **2.022** | **`master`** | 2026-12-11 | ⚠️ **Copyleft DÉBIL y por fichero**: utilizable junto a código propietario con cuidado. **La insignia dice `NOASSERTION` y la licencia es real** |
| **LibreHealth EHR** | [LibreHealthIO/LibreEHR](https://github.com/LibreHealthIO/LibreEHR) | — | — | — | — | — | ⚠️ ALIVE por `ls-remote`, pero **HTTP 422 en `search/repositories`**: no puedo publicar sus metadatos |

### 🔴🔴🔴 El defecto de instrumento de este fichero, y es el más caro de los tres de este pase: **LA CAJA DE LAS LETRAS**

`raw.githubusercontent.com` **distingue mayúsculas de minúsculas.** El ecosistema Frappe nombra su
licencia **`license.txt` en minúsculas** y su rama por defecto es **`develop`**. Resultado con la
sonda heredada (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING` × `main`/`master`/`develop`):

| Repo | Veredicto de la sonda heredada | Verdad medida |
|---|---|---|
| `frappe/erpnext` (**42.114★**) | 🔴 **«SIN FICHERO DE LICENCIA»** | **GPL-3.0, 35.149 B**, en `develop/license.txt` |
| `frappe/health` | 🔴 **«SIN FICHERO DE LICENCIA»** | **GPL-3.0, 35.149 B**, en `develop/license.txt` |

⇒ 📌 **Tres defectos de ortografía acumulados en un solo pase, y los tres se arreglan con la misma
línea de código:** `LICENCE` británica (`Trend 153`), **ausencia de línea de título** (`Trend 153`) y
ahora **minúsculas**. La sonda pasa a **(LICENSE|LICENCE|license|licence) × (sin ext|.md|.txt) +
COPYING × (main|master|develop)**.

🥇🥇 **Y el premio al control cruzado: estos 35.149 B son EXACTAMENTE la constante que `financial`
`3034-R6` publicó para GPL-3.0.** Es decir: **la constante de `financial` era CORRECTA para su
variante de fichero** (texto plano), y los 34.958 B que medí en `LICENSE.md` son otra variante
(`Trend 152`). **Las dos cifras son ciertas; lo falso era tratar una sola como invariante de la
licencia.** `openemr/openemr` da 35.147 B en `LICENSE` plano — 2 B de diferencia, misma licencia.

### 🥇🥇 Y un hueco heredado que este fichero RESUELVE a medias: el `NO-ROW` de `financial` `T257` / `3033-G7` **no es un cero, es un ERROR HTTP 422**

`financial` `3034-R9` midió que `NO-ROW` acertó 3 de 3 (los tres repos eran invenciones del operador)
y dejó `OpenBB` como anomalía única. **Aquí la anomalía reproduce, y con el mecanismo aislado.**
Misma forma de consulta, **mismo dueño**:

| Consulta | Resultado |
|---|---|
| `repo:frappe/erpnext` | ✅ **FILA** (★42.114, `develop`) |
| **`repo:frappe/health`** | 🔴 **HTTP 422 `Validation Failed`** — *«the listed users and repositories cannot be searched»* |
| `repo:medplum/medplum` | ✅ **FILA** (★2.865, `main`) |
| **`repo:LibreHealthIO/LibreEHR`** | 🔴 **HTTP 422** |

**Y los dos repos que dan 422 están VIVOS:** `ls-remote` ALIVE en ambos, y `frappe/health` **sirve su
fichero de licencia** por `raw`. ⇒ 📌 **`NO-ROW` y `422` son clases distintas y hay que tratarlas
distinto: un `422` es un ERROR, no un resultado vacío. Un script que lea `.total_count` de un 422 no
obtiene número, y uno que interprete «fallo = 0 repos» marca como inexistente un repo vivo de
2.000★.** ⚠️ **Hipótesis NOMBRADA pero NO verificada (`G34-5b`): los dos repos con 422 podrían estar
excluidos del índice de búsqueda por ser forks o renombrados —`LibreEHR` se describe como fork de
OpenEMR y `frappe/health` como renombrado de `frappe/healthcare`—. No puedo confirmarlo porque
`repos/{owner}/{repo}` está rechazado en esta sesión. Si la hipótesis se confirma, TODO censo de
esta flota basado en `search/repositories` omite los forks de forma sistemática,** y en sanidad el
fork **es** el mecanismo de distribución de las HCE.

## 2026-12-13 (c35) — las verticales que YA están conectadas a un hub nacional (y la única que implementa el deber de consentimiento)

**Criterio de este bloque:** no «plataforma open source de salud» en abstracto, sino **plataforma en
producción clínica real que ya habla con un hub nacional obligatorio o puede hacerlo con un módulo
existente**. Es la diferencia entre partir de algo que funciona y construir el EMR de cero.

| Plataforma | Repo | Licencia verificada por bytes | SPDX | ★ | `pushed` | Estado 2026 y por qué importa |
|---|---|---|---|---|---|---|
| **OpenEMR** — el EMR open source más usado del mundo | [openemr/openemr](https://github.com/openemr/openemr) | ✅ **35.147 B** · `sha256₁₂ 8ceb4b9ee5ad` | `GPL-3.0` | **5.691** | **2026-12-13** | 🥇 **Certificación ONC Ambulatory renovada para OpenEMR 8 en enero de 2026**; API FHIR con **US Core 4.0.0**, SMART on FHIR y **bulk export**. ⚠️ **GPL-3.0: copyleft fuerte.** Se integra, no se mete en un producto cerrado |
| **Medplum** — backend sanitario para construir productos encima | [medplum/medplum](https://github.com/medplum/medplum) | ✅ **9.765 B** · `0477dcb7f150` | `Apache-2.0` | **2.866** | **2026-12-13** | 🥇 **La licencia correcta para un producto de cliente** (Apache-2.0) con el segundo mayor respaldo del tier. **Es el default de Globant si el encargo es construir, no desplegar** |
| **OpenMRS** — el EMR de referencia de salud global | [openmrs/openmrs-core](https://github.com/openmrs/openmrs-core) | ✅ **18.199 B** · `cdac49b80fab` | `MPL-2.0` | **2.022** | 2026-12-11 | ✅ **O3 Reference Application 3.7.1 (2026-07-13)**; FHIR R4 vía módulo **FHIR2**. 🔴 **Límite medido y caro: el módulo FHIR2 NO crea órdenes de medicación ni de laboratorio por API.** Si el encargo incluye prescribir, eso se construye |
| **Bahmni** — distribución hospitalaria sobre OpenMRS (+OpenELIS, +Odoo) | [Bahmni/openmrs-module-bahmniapps](https://github.com/Bahmni/openmrs-module-bahmniapps) | ✅ **18.072 B** · `067a5a52a4f3` | `MPL-2.0` | **160** | 2026-12-11 | 🥇 **Bahmni Lite 2.0 (octubre 2026): frontend modernizado, FHIR R4 en los flujos clínicos núcleo y salto de OpenMRS Core 2.5.14 → 2.6.15**, más parche de seguridad de octubre 2026. **142 repos en la org** · ⚠️ **corrección de handle: el módulo núcleo NO se llama `openmrs-module-bahmnicore`** (ver `repos/trending.md`) |
| **EHRbase** — servidor **openEHR** | [ehrbase/ehrbase](https://github.com/ehrbase/ehrbase) | ✅ **11.357 B** · `58d1e17ffe51` | `Apache-2.0` | **394** | 2026-12-11 | ✅ **La vía openEHR, que es la que están eligiendo Oriente Medio y África** para salir del «legacy middleware trap». Se puentea a FHIR con [ehrbase/fhir-bridge](https://github.com/ehrbase/fhir-bridge) (32★) |
| **DHIS2** — sistema de información sanitaria nacional | [dhis2/dhis2-core](https://github.com/dhis2/dhis2-core) | ✅ **1.517 B** · `4fc00af93f1b` | `BSD-3-Clause` | **364** | 2026-12-12 | 🥇 **La licencia más permisiva de todo este bloque (BSD-3)** y el despliegue público más amplio del mundo en países de renta baja y media. Puente FHIR: `dhis2/dhis2-fhir-adapter` 🔴 **DEPRECADO**, fork activo en `ITINordic` |
| **openIMIS** — gestión de **seguro** de salud | [openimis/openimis-dist_dkr](https://github.com/openimis/openimis-dist_dkr) | ⚠️ `NOASSERTION` (texto propio) | `NOASSERTION` | 19 | 2026-12-12 | ✅ La pieza de **aseguramiento** (no clínica) para esquemas públicos. ⚠️ Licencia no SPDX: requiere lectura jurídica |
| **gICS** — *Generic Informed Consent Service* | [mosaic-hgw/gICS](https://github.com/mosaic-hgw/gICS) | ✅ **34.520 B** · `57c8ff33c9c0` | `AGPL-3.0` | 18 | 2025-02-12 | 🥇 **La ÚNICA plataforma del censo que implementa el deber de consentimiento informado como servicio**, y la cabeza de ese plano. 🔴 **AGPL-3.0: el copyleft de red.** Se despliega al lado, **nunca** se enlaza dentro de un SaaS cerrado |

**8 filas, 8 plataformas reales en producción, 0 filas de cabecera o de ejemplo.** Las 8 ALIVE por
`git ls-remote`; **7 con licencia leída por bytes**.

### 📌 La lectura de licencia que decide la arquitectura, y es la inversa del plano del hub

En el **tier del hub y del conector** la licencia dominante es **permisiva** (MIT/Apache/CC0). En el
**tier de las verticales** las tres plataformas de más estrellas son **GPL-3.0, Apache-2.0 y
MPL-2.0**, y la única que implementa el consentimiento es **AGPL-3.0**.

⇒ 📌 **Regla de composición, concreta:** la **base** (servidor FHIR) puede ir dentro del producto; la
**vertical** se despliega **al lado** y se integra por API. **OpenEMR (GPL-3.0) y gICS (AGPL-3.0) no
se enlazan, se llaman.** Un encargo que meta gICS dentro de un SaaS cerrado obliga a publicar el
SaaS. **Es el error más caro que se puede cometer en este plano y no se ve hasta la due diligence.**

⇒ 🥇 **Y el atajo que paga:** si el cliente necesita consentimiento granular y no puede aceptar AGPL,
el camino es **`NirvyaLabs/krama-core` (Apache-2.0)**, que trae flujos de consentimiento ABDM, en
lugar de gICS. **Misma función, licencia compatible con producto cerrado, 1/6 de las estrellas.**

### Censo c36 (2026-12-15) — el plano del **PUNTO DE CORTE**: la vertical existe, está en copyleft y el punto de corte entra por el LIMS, no por el EMR

**El hallazgo de capa de este plano:** no hay ninguna plataforma vertical cuyo producto sea
interpretar puntos de corte. **La interpretación es una FUNCIÓN DENTRO del LIMS**, y el único LIMS
abierto desplegado que la toca lo hace por su módulo de instrumento, no por su módulo clínico.

| Plataforma | Repo | Licencia verificada | ★ | `pushed` | Estado 2026 y por qué importa |
|---|---|---|---|---|---|
| **SENAITE** — LIMS clínico y ambiental | [`senaite/senaite.lis2a`](https://github.com/senaite/senaite.lis2a) | **GPL-2.0** | 3 | 2024-08-04 | **El único LIMS abierto del censo con conector LIS2-A2 propio.** La interpretación llega por el **marco de instrumento**, no por una tabla de cortes |
| **OpenELIS Global** — LIS de salud pública | [`DIGI-UW/openelis-amr-reference`](https://github.com/DIGI-UW/openelis-amr-reference) | ⚠️ `NOASSERTION` | 0 | 2026-11-12 | **Implementación de referencia AMR de OpenELIS.** `DIGI-UW` publica **117 repos** (actor institucional, no masivo) |
| **Bahmni** — HIS (OpenMRS + OpenELIS + Odoo) | — *medido en pases previos* | **AGPL-3.0** (secundario) | — | — | Integra **OpenELIS** como módulo de laboratorio ⇒ **la ruta de despliegue real del punto de corte en LMIC es Bahmni⇄OpenELIS**, no un producto de AST |
| **WHONET** — el estándar de facto de vigilancia AMR | *sin repo canónico localizado* | 🔴 **no localizado en GitHub** | — | — | ⚠️ El puente abierto más cercano es [`aurthurm/beak-whonet-amrie`](https://github.com/aurthurm/beak-whonet-amrie) (**0★, sin licencia**). **El software que más laboratorios del mundo usan para esto no tiene presencia abierta medible** |

⇒ 📌 **`R36-4`: el punto de corte no es un producto, es un CAMPO de otro producto.** Por eso el censo
de «plataformas de punto de corte» sale vacío mientras el de **conectores de instrumento** (185★)
sale lleno: **lo que se compra es el LIMS; la tabla es una dependencia suya.** Para la studio esto
cambia el objeto de la propuesta: **no se vende un intérprete, se vende un módulo versionado dentro
del LIMS que el cliente ya tiene.**

🔴 **Y el hueco de vertical más caro del plano:** WHONET es, por adopción declarada en la literatura
secundaria, el software de vigilancia AMR más extendido del mundo, y **esta KB no ha podido
localizar un repositorio canónico suyo**. No afirmo que no exista: afirmo que **no lo localicé con
los canales de esta sesión** (`G36-5`).

## Censo c37 (2026-12-15) — plataformas dentales desplegables: **la que da nombre al plano dejó de ser abierta, y el hueco lo están llenando repos de 28–62★**

**Licencias verificadas por BYTES.** El plano de gestión de consulta dental es **pequeño en masa
(1.118★) y el más VIVO de esta KB en proporción**: **5 de las 9 filas se empujaron en noviembre o
diciembre de 2026**, dos de ellas el día del pase.

| Plataforma | Repo | Licencia (verificada) | ★ / push | Personalizable con IA encima |
|---|---|---|---|---|
| 🔴 **Open Dental** | *(fuente SVN propia; espejo parcial en [`WaltWatt/OpenDental`](https://github.com/WaltWatt/OpenDental), sin fichero de licencia)* | 🔴 **PROPIETARIA desde v24.4** (marzo 2025) · **GPL hasta v24.3** | — | **El incumbente del plano y YA NO ES ABIERTO.** Sigue sirviendo **API y acceso a base de datos**, que es por donde entra la IA: ver los dos MCP en `agents/top.md` |
| **DinoDent** | [`thefinalcutbg/DinoDent`](https://github.com/thefinalcutbg/DinoDent) | **GPL-3.0** (35.149 B) | 36★ · **2026-12-15** | 🥇 **Gestión dental escrita para las necesidades de los dentistas de BULGARIA** — integración con el pagador nacional. **El único producto nacional-específico y vivo del plano** (EMEA) |
| **Apexo** | [`elselawi/apexo`](https://github.com/elselawi/apexo) | **GPL-3.0** (35.151 B) | 33★ · 2026-11-27 | Gestión de clínica dental completa, offline-first |
| **OpenDentist** | [`clawnify/OpenDentist`](https://github.com/clawnify/OpenDentist) | ✅ **MIT** (1.065 B → 1.020 B) | 28★ · 2026-12-08 | Agenda multi-sala, fichas, planes de tratamiento. **Permisivo y vivo ⇒ la base limpia para un producto cerrado** |
| **Dental-ERP** | [`abinauv/dental-erp`](https://github.com/abinauv/dental-erp) | ✅ **MIT** (1.073 B → 1.020 B) | 62★ · **2026-12-14** | 🥇 **Gestión hospitalaria dental con facturación GST — escrita para INDIA** (APAC). Ya se declara «AI-powered» |
| **DentNeo** | [`davidegironi/dentned`](https://github.com/davidegironi/dentned) | 🔴 **SIN FICHERO DE LICENCIA** | 91★ · 2026-11-06 | **La gestión dental con más ★ del brazo, viva, y jurídicamente inutilizable tal cual** |
| **Odoo + dental** | [`ambientWave/Odoo-Dental-Clinic-Managment-System-With-REST-API`](https://github.com/ambientWave/Odoo-Dental-Clinic-Managment-System-With-REST-API) | 🔴 **SIN FICHERO DE LICENCIA** (el módulo; **Odoo CE es LGPL-3.0**) | 51★ · 2025-09-20 | **La ruta Odoo que esta KB busca en cada industria SÍ existe en dental**: citas, pacientes, recetas + REST. ⚠️ **El módulo no declara licencia: la de Odoo NO se hereda automáticamente** |
| **OpenMolar** | [`rowinggolfer/openmolar1`](https://github.com/rowinggolfer/openmolar1) | **GPL** (1.103 B) · *openmolar2 sin fichero* | 56★ / 34★ · 2024-02 / 2022-10 | El proyecto dental libre histórico. **Parado: referencia, no base** |
| **Medkey** | [`medkey-org/medkey`](https://github.com/medkey-org/medkey) | **GPL-3.0** (35.149 B) | 56★ · 2022-12-02 | HIS con módulo dental. Parado |
| **Open Odonto** | [`odonto/odonto`](https://github.com/odonto/odonto) | 🔴 **«This is not a license»** — 114 B | 10★ · 2026-03-17 | Sobre el ecosistema `openhealthcare/opal`. Ver abajo |

**10 plataformas reales, 10 filas.**

### 🥇 Séptima especie de defecto de licencia, y es la más barata de cazar y la más fácil de pasar por alto

`odonto/odonto` tiene un fichero `LICENSE` de **114 bytes** cuyo contenido COMPLETO es:

> `This is not a license, but the GPLv3 is very good:`
> `https://github.com/openhealthcare/opal/blob/master/LICENSE.md`

⇒ **Un fichero de licencia que NIEGA ser una licencia y DELEGA por hipervínculo a otro repositorio.**
Para GitHub es `NOASSERTION`; para un escáner que sólo mira *si existe `LICENSE`* es **un acierto**;
para un abogado es **ausencia de concesión**. 📌 **Añádase a la batería: un `LICENSE` de menos de ~200
bytes es sospechoso por TAMAÑO, sin leerlo** — `c27` cazó un stub de `usethis` de 43 B, éste tiene 114.
**Dos industrias, dos stubs, mismo umbral.**

### Lo que esto significa para un encargo dental

1. 🟢 **Hay exactamente DOS bases permisivas, vivas y desplegables:** `clawnify/OpenDentist` (MIT, 28★)
   y `abinauv/dental-erp` (MIT, 62★). **Ambas por debajo de 65★** ⇒ se adoptan como punto de partida,
   **no** como producto maduro, y eso va en la estimación.
2. ⚠️ **Las tres plataformas con más ★ del brazo son inutilizables tal cual:** `dentned` (91★) sin
   licencia, `openmolar1` (56★) y `medkey` (56★) copyleft y parados.
3. 🥇 **La vía realista para un incumbente es la API, no el reemplazo.** Open Dental es propietario
   pero **expone API y base de datos**, y **ya existen dos servidores MCP MIT independientes** contra
   él. **Integrar es viable; forkear ya no.**
4. ⚠️ **Lo que NO se puede prometer:** reutilizar `dentned`, el módulo Odoo dental ni `ToothGroupNetwork`
   (351★, el mayor del plano) — **ninguno declara licencia**. Y **no se puede leer la licencia de Open
   Dental en primario**: `opendental.com` dio **ENOTFOUND** (`G37-1`).


## Censo c38 (2026-12-15) — verticales dermatológicas: **no hay «Odoo» y tampoco hay candidato; la capa entera cabe en 6 estrellas**

> Medido con cuatro consultas de catálogo sobre `search/repositories`, no con listicles de proveedor.
> **Fecha de medición: 2026-12-15.**

| Consulta | Total repos | Cabeza del catálogo | ★ | Licencia | `pushed` |
|---|---|---|---|---|---|
| `teledermatology` | 61 | `Schoggi-Mimi/teledermatology-image-quality-assessment` | **6** | 🔴 NINGUNA | 2024-06-07 |
| `dermatology EHR` | **4** | `Dan40000000/dermatology-ehr` | **1** | 🔴 NINGUNA | 2026-09-13 |
| `dermatology clinic` | 307 | `Favourezeugwa/Capstone_Project1` | 17 | 🔴 NINGUNA | 2022-08-26 |
| `dermatology management` | 72 | `COMFORTINE-SIWENDE/AI-Powered-Dermatology-Assistant` | 3 | 🔴 NINGUNA | 2025-07-15 |

**Lo mejor CON licencia de toda la capa:**
[`aashish-shukla/Pediatric_Teledermatology`](https://github.com/aashish-shukla/Pediatric_Teledermatology)
— **MIT, 1★, push 2025-05-02.** Y la cabeza de `dermatology clinic` (17★) es un **proyecto final de
estudiante**; `dermatology EHR` devuelve **cuatro repos en todo GitHub**.

### 🥇 El contraste que da la medida, y es cuantitativo

| Plano | Capa de IMAGEN (cabeza) | Capa de PLATAFORMA desplegable (cabeza) | Razón |
|---|---|---|---|
| Odontología (`c37`) | — | **28–62★** llenando el vacío de Open Dental | — |
| **Dermatología (`c38`)** | **366★** (`UltraLight-VM-UNet`) | 🔴 **6★** | **61 : 1** |

⇒ 📌 **La dermatología tiene la capa de modelo MÁS RICA y la capa de producto MÁS POBRE de los dos
planos de imagen que esta KB ha medido.** Donde la odontología tenía al menos repos de 28–62★
disputando el hueco que dejó Open Dental, aquí **la plataforma desplegable es un desierto medido, no
un silencio**: 444 repos entre las cuatro consultas y el máximo con licencia es **1★**.

**Consecuencia de arquitectura para Globant, y es la lectura comercial del pase:** en dermatología
**no se parte de una vertical del dominio porque no existe.** Se parte de un EMR horizontal real
—OpenEMR u OpenMRS, ya censados en este mismo fichero en pases anteriores— y la dermatología entra
como **módulo de captura de imagen + informe estructurado + vía de derivación** encima. **Es el patrón
inverso al de `c25`** (donde `CanReg5` ya era el «Odoo» del registro de tumores y sólo había que
envolverlo): aquí el envoltorio ES el entregable entero.

⚠️ **Honestidad de canal: las búsquedas web de plataformas devolvieron sobre todo listicles de
proveedor** (GetApp, FitGap) **que nombran producto propietario (ModMed Dermatology, Ezderm) y no
confirman licencia.** La tabla de arriba **no** se construyó con ellos: se construyó con el catálogo de
GitHub, que es el único canal de este pase que declara licencia. **Los listicles se citan como
contexto de mercado y no como evidencia de substrato.**


## Pase 2026-12-16 (c39) — plano de la **AUDIOLOGÍA**: hay plataforma desplegable REAL, y es la primera vez en seis planos que la hay

**`c38` cerró la dermatología con «plataforma desplegable: 6★» — es decir, nada. La audiología SÍ
tiene plataformas de verdad, con hardware, releases y comunidad. El problema no es que no existan: es
su licencia.**

| Plataforma | Licencia | ★ | Push | Qué se puede construir encima | Veredicto para entregable de cliente |
|---|---|---|---|---|---|
| [HoerTech-gGmbH/openMHA](https://github.com/HoerTech-gGmbH/openMHA) | **AGPL-3.0** | 351 | 2026-08-05 | **La plataforma de referencia mundial.** Framework de plugins de procesado en tiempo real (< 10 ms), independiente del hardware, Linux/macOS/Windows y ARM 32/64. Trae *beamformers*, reducción de ruido y cancelación de realimentación. | 🔴 **NO incorporable.** AGPL-3.0 es copyleft de red. **Sólo como servicio separado y claramente delimitado.** ⚠️ **Las reglas de prescripción comerciales NO vienen incluidas**: el propio proyecto distribuye *wrappers* y advierte que las librerías de prescripción hay que obtenerlas de sus autores «por razones legales». **Es la trampa de integración del plano.** |
| [Tympan/Tympan_Library](https://github.com/Tympan/Tympan_Library) | **MIT** | 156 | 2026-11-16 | 🥇 **La plataforma que SÍ se puede usar.** Audífono abierto con placa Arduino/Teensy real: librería de DSP, hardware comprable, viva. | ✅ **Incorporable sin condiciones.** **Es el arranque por defecto de cualquier encargo de este plano.** |
| [nihospr01/OpenSpeechPlatform](https://github.com/nihospr01/OpenSpeechPlatform) | **BSD-2-Clause** | 16 | 2022-09-01 | *Real-time, Open, Portable, Extensible Speech Lab* — plataforma de laboratorio auditivo. Linaje **UCSD con beca NIH/NIDCD** declarada. También [nihospr01/OpenSpeechPlatform-2020B](https://github.com/nihospr01/OpenSpeechPlatform-2020B) (**BSD-2-Clause**, 37★). | ✅ **Incorporable** (BSD-2). 🔴 **Pero congelada desde 2021-2022.** Sirve como referencia de arquitectura y como prueba de que el dinero público estadounidense produce substrato PERMISIVO donde el europeo produce copyleft. |
| [OpenEarable/open-earable](https://github.com/OpenEarable/open-earable) | **MIT** | 344 | 2024-10-18 | Plataforma abierta de *earable*: firmware Arduino para sensado en el oído. El ecosistema sigue vivo aunque el firmware v1 no: [OpenEarable/app](https://github.com/OpenEarable/app) (**MIT**, 33★, **push 2026-12-15**) y [OpenEarable/open_earable_flutter](https://github.com/OpenEarable/open_earable_flutter) (**MIT**, 14★, **push 2026-12-15**). | ✅ **Incorporable (MIT).** ⚠️ [open-earable-2](https://github.com/OpenEarable/open-earable-2) (196★, push 2026-12-01) es **`NOASSERTION`** ⇒ **la v2, que es la viva, NO tiene licencia clara. Resolver con el autor antes de construir.** |
| [HoerTech-gGmbH/tascar](https://github.com/HoerTech-gGmbH/tascar) | **GPL-2.0** | 39 | 2026-07-18 | Entorno de escenas acústicas virtuales para experimentos audiológicos. | 🔴 **No incorporable.** Viva y útil para investigación interna. |
| [HeadTriXz/hpsdecode](https://github.com/HeadTriXz/hpsdecode) | **MIT** (`LICENSE`, 1.065 B → **1.020 B**) | 10 | 2026-05-28 | 🥇🥇 **La pieza de INTERCAMBIO.** Decodifica ficheros **HPS (HIMSA Packed Standard)** — el formato del ecosistema **Noah**, que es el estándar de facto de la práctica audiológica mundial y es **propietario**. | ✅ **Incorporable (MIT) y VIVA.** **Es la llave para leer el archivo clínico existente de una consulta sin licenciar el SDK de HIMSA.** |

### 🥇🥇 El hallazgo de capa de intercambio, y REFUTA mi propio sobre

**`39-P6` selló que NO existe implementación abierta del formato Noah/HIMSA. FALSA.** `hpsdecode`
existe, es **MIT**, está **viva** (push 2026-05-28) y hace exactamente eso.

📌 **Y cómo se encontró es el instrumento:** `noah in:name hearing` devuelve **1 repo** (0★, sin
licencia) y `himsa in:name,description` devuelve **88 totales con cabeza de basura**
(`HimsaProject`, `Himsax/Himsax`, `himsArt`). **Censando por el NOMBRE DEL PROVEEDOR el plano parece
vacío. Lo que tiene implementación es el ACRÓNIMO DEL FORMATO: `HPS`.** 🔴 **Y `hps` tiene 3
caracteres, así que MI PROPIO GUARDIA DE DEGENERACIÓN lo habría VETADO.** ⇒ **Confirmación dura de lo
que `c38` dejó escrito —«el guardia no es un veto: es una lectura»—: aquí un token vetado por longitud
escondía el único verdadero positivo de la capa de intercambio del plano.** 📌 **Regla derivada: cuando
el censo por marca sale vacío, hay que censar por FORMATO DE FICHERO, y los nombres de formato son
casi siempre siglas cortas ⇒ el guardia debe degradarlas a LECTURA OBLIGATORIA, nunca a descarte.**

⇒ **Contraste con `financial` 40, que es el que da valor a esto:** allí la única pieza de intercambio
abierta era **openIDL** (1★, Apache-2.0, muerta en 2023, con patrocinio de la Linux Foundation). **Aquí
la pieza de intercambio la escribió un individuo, tiene 10★, es MIT y está viva.** **Segunda
confirmación de que el patrocinio institucional no produce substrato de intercambio — y primera
prueba de que un individuo sí.**

## Pase 2026-12-16 (c40) — plataformas verticales del plano de la **DIÁLISIS**

### El hueco de plataforma, verificado en las TRES plataformas de referencia del sector

**Buscado explícitamente un módulo de diálisis en las plataformas que esta KB ya tiene censadas como
substrato sanitario desplegable. No existe en ninguna de las tres.**

| Plataforma | Estado 2026 | ¿Módulo de diálisis / TRR? | Licencia |
|---|---|---|---|
| **Bahmni** (distribución de OpenMRS) | Hoja de ruta 2026: **subir todos los módulos a OpenMRS estable hasta 2.8**. Bien registrada como *Digital Public Good* | 🔴 **NO.** Su lista de módulos cubre registro, clínico, programas, citas e ingreso; **la diálisis no aparece** | AGPL-3.0 |
| **OpenMRS** | Base de Bahmni; `EMR4All` activo | 🔴 **NO localizado** | MPL-2.0 + HD |
| **OpenEMR** | Estable **8.2.0**. ⚠️ Las entregas de 2026 corrigieron **inyección de comandos, fallos de autorización, inyección SQL y XSS almacenado** | 🔴 **NO localizado** | GPL-3.0 |

⇒ 🥇 **El plano de la diálisis no tiene plataforma vertical abierta, ni propia ni como módulo de una
ajena.** Lo único que existe en producción es **un REGISTRO** (`renalreg/radar`, AGPL-3.0, 7★, push
**2026-12-14** — más fresco que el 2026-12-07 que esta KB tenía anotado), que registra enfermedad renal
rara, **no gestiona una unidad de diálisis.**

🔴 **Aviso de seguridad que debe viajar con cualquier propuesta sobre OpenEMR:** las correcciones de
2026 incluyen **inyección de comandos y XSS almacenado**. **No es razón para descartarlo** —es el EMR
general más desplegado del mundo abierto— **pero sí para presupuestar el endurecimiento y la cadencia
de parcheo como línea propia**, en vez de asumir que una instalación de referencia viene segura.

### La consecuencia de arquitectura, y es la contraria a la de `c38`

`c39` dejó escrito que en dermatología *«el substrato de plataforma es el genérico de OpenEMR/OpenMRS y
la especialidad entra como módulo encima»*. **En diálisis ese camino NO está disponible**: no hay módulo
y la unidad de diálisis tiene un flujo propio (sesión recurrente 3×/semana, prescripción por sesión,
adecuación, acceso vascular, agua tratada) que **ningún módulo genérico de citas modela.**

⇒ 📌 **El entregable de plataforma del plano es, literalmente, el módulo que falta** — y el único activo
abierto de flujo clínico que existe para copiar la forma es `jjoehimself/Dialysis-Scheduler` (**MIT**,
4★, planificación de turnos de sala, *local-first*). **4★ es toda la técnica previa que hay.**

### El formato de intercambio: el hueco tiene DUEÑO y ningún postor abierto (`40-P6` CONFIRMADA)

Censado por **marca** y, cuando la marca salió vacía, **por formato** (lección de `c39`):

| marca / consulta | total | qué devuelve en realidad |
|---|---|---|
| `fresenius` | 92 | *«my first github repository»*, un test de función renal hecho con Fresenius, y becarios a 0★ |
| `baxter` | 2.399 | **apellido corriente** + el robot Baxter de Rethink Robotics |
| `gambro` | 17 | `gambrole` (**marcador de Big Two y mahjong**, MIT), `GambronVPN`, apellidos |
| `nikkiso` | 10 | ficheros de configuración de perfil y handles |
| `dialysis machine` | 9 | el Simulink de MathWorks, un prototipo Arduino, **los STL de GliaX** |
| `dialysis protocol` | **0** | — |

⇒ ✅ **`40-P6` CONFIRMADA: CERO implementaciones abiertas de datos de máquina de diálisis.** Los datos de
Fresenius, Baxter, B. Braun y Nipro son propietarios y **no hay ni un solo postor abierto en ninguna
región.** 📌 **Gambro es además una marca EXTINTA (absorbida por Baxter en 2013) y el índice ya la ha
reciclado para un marcador de mahjong: cuando una marca de dispositivo muere, su espacio de nombres se
reasigna, así que censar por marca histórica mide el mercado de hace una década.**


## Pase 2026-12-16 (c41) — verticales del plano de la **RADIOTERAPIA**: el TPS es propietario, pero el fabricante abrió la interfaz

### El mapa de propiedad, medido por marca Y por formato (lección de `c39`)

| Sistema (TPS / OIS) | Fabricante | Región del fabricante | ¿Substrato abierto? | Qué existe realmente en abierto |
|---|---|---|---|---|
| **Eclipse** (TPS) + **ARIA** (OIS) | Varian / Siemens Healthineers | North America (Palo Alto) | 🔴 **Propietario** | 🥇 **`VarianAPIs/PyESAPI` 101★ MIT, publicado POR EL FABRICANTE** (copyright en la licencia). También `rexcardan/ESAPIX` 63★ MIT, `LDClark/PlanCheck` 59★ MIT, `brjdenis/VarianESAPI-EQD2Converter` 23★ MIT |
| **RayStation** (TPS) | RaySearch Laboratories | EMEA (Estocolmo) | 🔴 **Propietario** | `dicom/raystation-scripts` 71★ GPL-3.0 (Noruega), `wrssc/ray_scripts` 42★ GPL-3.0, `kels271828/RayBay` 18★ MIT |
| **Monaco** (TPS) | Elekta | EMEA (Estocolmo) | 🔴 **Propietario** | `joelsangster/MonacoScripting-batchexport` 6★ GPL-3.0, `matshilario/monaco-dvh-templates` 1★ MIT (LATAM por idioma) |
| **CyberKnife / Precision** | Accuray | North America (Sunnyvale) | 🔴 **Propietario** | `zenghaibin-cmd/RTDoseFixer` 0★ (transfiere RT Dose de CyberKnife a Varian) |
| **TPS abierto de investigación** | — | EMEA (DKFZ) | ✅ **BSD-3-Clause** | **`e0404/matRad` 298★** + **`e0404/pyRadPlan` 60★** — **el único TPS realmente abierto, mantenido y permisivo que existe** |
| **TPS abierto de protones** | — | no atribuible | ⚠️ fragmentado | `OpenTPS/examples` 4★ sin licencia; el resto del ecosistema son forks de 0–1★ |

### El veredicto sobre `41-P6`, y es un MATIZ, no un sí o un no

**La predicción sellada decía: 0 repos permisivos que lean/escriban el formato NATIVO de un TPS, con
DICOM-RT explícitamente excluido por ser el formato de INTERCAMBIO.** **Se confirma: cero.** Ni uno de
los activos de la tabla lee un `.dcm` nativo de Eclipse o un proyecto de Monaco: **todos ellos o bien
corren DENTRO del producto (scripts de RayStation, ESAPI) o bien hablan DICOM-RT por fuera.**

🥇🥇 **PERO EL HALLAZGO QUE NO ESTABA EN EL SOBRE ES MEJOR QUE LA PREDICCIÓN: el fabricante publica
MIT.** `VarianAPIs/PyESAPI` (101★) está bajo la organización del propio Varian y su fichero de
licencia dice **«Copyright (c) 2018 Varian Medical Systems, Inc.»**. 🔴 **Compárese con `40-P6` en
diálisis: Fresenius, Baxter, B. Braun y Nipro daban CERO repos abiertos en TODAS las regiones, y esta
KB llegó a escribir que no había «ni un solo postor abierto en ninguna región».**

📌 **La distinción que decide el presupuesto, y hay que decirla en la primera reunión: el fabricante
abrió una INTERFAZ, no un FORMATO.** ESAPI necesita una **plaza de Eclipse licenciada** para
ejecutarse. ⇒ **El código es MIT; el entorno de ejecución no lo es.** Un entregable construido sobre
PyESAPI es **portable entre clientes de Varian y con NINGÚN otro**, y eso hay que presupuestarlo como
dependencia de proveedor, no como libertad.

### Lo que esto convierte en vertical de partida

**Para una clínica Varian:** `PyESAPI` (MIT) + `PlanCheck` (MIT) + `ApertureComplexity` (GPL-3.0, sólo
si el entregable puede ser copyleft) ⇒ **chequeo de plan automatizado dentro del producto que la
clínica ya tiene licenciado.** Cero migración.
**Para una clínica RayStation:** `raystation-scripts` + `RayBay` (MIT) ⇒ ajuste de parámetros.
**Para investigación o docencia, sin atadura de proveedor:** `matRad` + `pyRadPlan` (BSD-3) ⇒
**el único camino en el que el cliente es dueño del stack entero.**
🔴 **Y para los tres: `PortPy` queda FUERA por la Commons Clause**, pese a ser el más citado en
literatura de optimización. **Su hermano `ECHO-VMAT` (Apache-2.0 puro) es la vía legal al mismo grupo.**

---

## Pase `c42` (2026-12-16) — verticales de partida para **ANESTESIA / CUIDADO PERIOPERATORIO**

**El plano no tiene una plataforma vertical propia de anestesia en abierto.** Lo que existe son dos
piezas que encajan: una **plataforma clínica genérica** donde vive el paciente, y una **capa de
interoperabilidad de dispositivo** donde viven el monitor y la máquina. **La anestesia es justo el
hueco entre las dos**, y eso es el encargo.

### Capa 1 — plataforma clínica sobre la que construir (todas verificadas este pase)

| plataforma | licencia | ★ | push | papel en un encargo perioperatorio |
|---|---|---|---|---|
| [odoo/odoo](https://github.com/odoo/odoo) | NOASSERTION (LGPL-3 en Community) | 56.515 | 2026-12-16 | **ERP** — aprovisionamiento de quirófano, inventario de fármaco y facturación del acto anestésico |
| [openemr/openemr](https://github.com/openemr/openemr) | **GPL-3.0** | 5.700 | 2026-12-16 | EHR completo; copyleft fuerte ⇒ **extender por módulo/servicio, no por fork** |
| [medplum/medplum](https://github.com/medplum/medplum) | **Apache-2.0** | 2.870 | 2026-12-16 | **La opción permisiva**: backend FHIR-nativo para construir apps clínicas conformes |
| [hapifhir/hapi-fhir](https://github.com/hapifhir/hapi-fhir) | **Apache-2.0** | 2.468 | 2026-12-16 | Servidor y cliente FHIR en Java — **donde se aterriza la IG de HL7 del registro anestésico** |
| [openmrs/openmrs-core](https://github.com/openmrs/openmrs-core) | NOASSERTION (MPL-2.0 + HD) | 2.024 | 2026-12-15 | EMR de referencia en mercados emergentes |
| [ehrbase/ehrbase](https://github.com/ehrbase/ehrbase) | **Apache-2.0** | 394 | 2026-12-15 | Servidor **openEHR** — arquetipos clínicos versionados |
| [Bahmni/openmrs-module-bahmniapps](https://github.com/Bahmni/openmrs-module-bahmniapps) | NOASSERTION | 161 | — | Frontend del stack **Bahmni** (OpenMRS clínico + Odoo ERP + DCM4CHEE imagen) |

### Capa 2 — interoperabilidad de dispositivo de quirófano, que **ya está resuelta y es del fabricante**

| pieza | licencia | ★ | push | papel |
|---|---|---|---|---|
| [Draegerwerk/sdc11073](https://github.com/Draegerwerk/sdc11073) | **MIT** | 58 | 2026-12-11 | ISO/IEEE 11073 **SDC** — publicado por Dräger, fabricante de la máquina |
| [Draegerwerk/microSDC](https://github.com/Draegerwerk/microSDC) | **BSD-3-Clause** | 8 | 2026-09-18 | SDC embebido |
| [Draegerwerk/SDCcc](https://github.com/Draegerwerk/SDCcc) | NOASSERTION | 14 | 2025-06-18 | **Verificación de conformidad** del dispositivo contra la norma |
| [IHE/DEV.SDPi](https://github.com/IHE/DEV.SDPi) | NONE | 17 | 2026-12-14 | El perfil **IHE SDPi** que dice cómo se usa SDC de verdad |
| [HL7/intraproc-anesthesia](https://github.com/HL7/intraproc-anesthesia) | NOASSERTION | 2 | 2025-12-11 | **IG FHIR del registro anestésico intraprocedimiento** — el esquema del entregable |

### 🥇🥇 La asimetría que define la economía de este plano

**Dräger abre bajo MIT la capa de INTERCAMBIO y mantiene cerrado el REGISTRO** (Innovian). Epic
Anesthesia, Oracle/Cerner SurgiNet, Philips IntelliSpace y GE Centricity hacen lo mismo. ⇒
**La integración de dispositivo NO se construye: se adopta** (`sdc11073`, MIT, mantenido, del propio
fabricante). **Lo que se construye es el registro anestésico encima, y su esquema ya está publicado
por HL7.** 🔴 **Es la inversión del encuadre habitual: la parte «difícil» (hablar con el aparato) es
la regalada, y la parte «aburrida» (el acta) es la que tiene dueño y margen.**

### Los tres caminos, con su precio legal dicho por delante

1. **Permisivo de punta a punta (el cliente es dueño del stack):** `medplum` (Apache-2.0) +
   `hapi-fhir` (Apache-2.0) + `sdc11073` (MIT) + `microSDC` (BSD-3) + la IG de `HL7/intraproc-anesthesia`.
   **Es el único camino sin copyleft en ninguna pieza.**
2. **EHR completo ya hecho:** `openemr` (**GPL-3.0**) + `sdc11073`. **El copyleft decide la
   arquitectura:** enlazado y extensión por módulo sí; **modificar el núcleo obliga a publicar el fork.**
   La pregunta de semana uno es «¿tocaremos el núcleo o sólo escribiremos módulos encima?» —
   descubrirlo en el mes seis es una re-arquitectura.
3. **Simulación y formación (el caso de entrada barato y real):** `fedebarra/open-vent-sim` (MIT) +
   `Capno-Labs/capno-core` (Apache-2.0) + `stuthedew/open-anesthesia-sim` (Apache-2.0) — **los tres con
   push de diciembre de 2026 y los tres permisivos.**

🔴 **Y lo que NO se puede usar, dicho para que nadie lo descubra tarde:**
[`somno/einstein`](https://github.com/somno/einstein) (27★) **habla el protocolo nativo propietario de
los Philips IntelliVue y NO tiene licencia** — la capacidad existe y no es incorporable;
[`surgitaix/sdclib`](https://github.com/surgitaix/sdclib) (26★) **se declara en su README «no longer
maintained» y «not suitable for medical devices»**, pese a tener push de 2026-10-27.

## Pase `c43` (2026-12-16) — plano de la **FUNCIÓN RESPIRATORIA**: los fabricantes premium no publican NADA, y el único canal abierto lo abre el aparato BARATO

**Censo por MARCA y por FORMATO NATIVO** (receta de `c39`, con la reparación de `Trend 206` aplicada
ANTES de afirmar ningún hueco: censar al CUERPO DE NORMA y al FABRICANTE primero).

### Plataformas propietarias del informe funcional respiratorio — y lo que el índice sabe de ellas

| Plataforma | Fabricante | Sede | Consulta de formato nativo | Resultado |
|---|---|---|---|---|
| **SentrySuite** | Vyaire (ex CareFusion/Jaeger) | EEUU | `sentrysuite` | 🔴 **0 repos** |
| **winspiroPRO** | MIR — Medical International Research | Roma, Italia | `winspiro` | 🔴 **0 repos** |
| **EasyOne Connect** | ndd Medizintechnik | Zúrich, Suiza | `easyone spirometer` | 🔴 **0 repos** |
| **Omnia** | COSMED | Roma, Italia | `cosmed spirometry` | 🔴 **0 repos** |
| **Spirotrac** | Vitalograph | Ennis, Irlanda | `spirotrac` | ⚠️ 4 repos, **ninguno es un lector**: 1 utilidad muerta + 3 homónimos de `spirotrack` |
| **tremoflo (AOS)** | THORASYS | Montreal, Canadá | `tremoflo` | 🔴 **0 repos** |

⇒ **`43-P6` CIERTA por la letra y por la cabeza: no existe ni un solo lector permisivo de formato
nativo de PFT comercial.** El único utillaje de formato nativo que se ha escrito nunca es
[`cghr/spirotrac-util`](https://github.com/cghr/spirotrac-util) — **0★, sin licencia, último commit
2014-11-18**, del Centre for Global Health Research.

### 🥇🥇🥇 El contraste que reordena la tesis de `Trend 199`: **CONTEC**

| repo | ★ | licencia | push | qué es |
|---|---|---|---|---|
| [Navneet2103/sp10-spirometer-sdk](https://github.com/Navneet2103/sp10-spirometer-sdk) | 2 | `NOASSERTION` | 2026-07-22 | **SDK para el espirómetro Contec SP10** |
| [tikhonp/contec-spirometer-ios-app](https://github.com/tikhonp/contec-spirometer-ios-app) | 1 | 🔴 sin fichero | 2026-06-26 | app iOS que habla con el Contec |
| [MartinRaSt/Spirometer_Contec_SP80B](https://github.com/MartinRaSt/Spirometer_Contec_SP80B) | 0 | 🔴 sin fichero | **2026-12-12** | protocolo del Contec SP80B |

**Contec Medical Systems (Qinhuangdao, China) fabrica el espirómetro de gama baja del mercado, y es
el ÚNICO fabricante del plano con código abierto a su alrededor — tres repos, los tres VIVOS**, en un
plano donde sólo el 10 % de la masa censada lo está.

📌 **REPARACIÓN DE `Trend 199`, y es una inversión, no un matiz.** La tesis heredada dice que *el
código se concentra donde está el FABRICANTE*. Aquí los fabricantes están en EMEA (Zúrich, Roma ×2,
Irlanda) **y EMEA no produce ni un lector**. Lo que predice dónde aparece el código no es la sede ni
el parque instalado: **es el PRECIO DEL APARATO.** Un SP10 cuesta decenas de dólares y cabe en el
presupuesto de un aficionado; un cuerpo de COSMED Omnia no. ⇒ **El código abierto de dispositivo se
escribe alrededor del hardware que un particular PUEDE COMPRAR.**
🥇 **Y el gemelo que lo refuerza desde `c42`: en anestesia el hueco de intercambio lo llenó el propio
FABRICANTE (Dräger, `sdc11073`, MIT). Aquí ningún fabricante publica, y el hueco lo llena —a medias y
sin licencia— el ingeniero inverso del aparato barato.** Dos planos, dos mecanismos opuestos, misma
pregunta: **¿quién puede permitirse tocar el aparato?**

### 🥇 UNDÉCIMA especie de contaminante: **LA PRUEBA DE SELECCIÓN DE PERSONAL**

`vitalograph` devuelve **5 repos y 4 son el mismo ejercicio**, de **cuatro dueños distintos**, todos 0★:
[`nullopt/VitalographAssessment`](https://github.com/nullopt/VitalographAssessment) ·
[`Ciaran97/VitalographAssessment`](https://github.com/Ciaran97/VitalographAssessment) ·
[`Salah1796/VitalographAssessment`](https://github.com/Salah1796/VitalographAssessment) ·
[`Joseph-18-analyst/Vitalograph_assessment`](https://github.com/Joseph-18-analyst/Vitalograph_assessment)
(+ [`milmilkat/VitalographTest`](https://github.com/milmilkat/VitalographTest)).

**Buscar el nombre del fabricante devuelve su PROCESO DE CONTRATACIÓN, no sus productos.** No es
homógrafo, ni metáfora, ni acrónimo, ni blend, ni subcadena: **el token es correcto, el referente es
correcto, y aun así ni un byte es del dominio.** 📌 **Y tiene firma reconocible y barata: N repos de
nombre casi idéntico, dueños distintos, 0★, ventana de pocos años.** Cualquier censo que cuente marcas
de fabricante sin leer los dueños sobrevalora sistemáticamente a los que reclutan ingenieros.

### Lo que SÍ se puede desplegar y personalizar en esta vertical

| Plataforma | Licencia | Estado | Papel |
|---|---|---|---|
| [maziyarpanahi/openmed](https://github.com/maziyarpanahi/openmed) | ✅ Apache-2.0 | **6.245★, push 2026-12-14** | NER clínico + des-identificación **local** sobre el que montar lectura de informes |
| [Automate-Medical/pft-ig](https://github.com/Automate-Medical/pft-ig) | 🔴 sin licencia | 3★, 2025-03-08 | **el esquema HL7 FHIR del informe de PFT** — se lee como especificación, no se bifurca |
| [hemangyadav/oscillometry-reference](https://github.com/hemangyadav/oscillometry-reference) | 🔴 sin fichero | 0★, 2026-09-29 | calculadora de referencia para **Jaeger IOS, Resmon Pro FOT y tremoflo AOS**; *«research use only»* |
| [Vanne11/FisioAccess](https://github.com/Vanne11/FisioAccess) | ✅ MIT | 1★, **2026-12-01** | el único chasis permisivo vivo de adquisición de señal del plano |

---

## Pase 2026-12-16 (c44) — plataformas donde la disfagia **se trata de verdad**: la residencia de mayores, no el hospital

El plano agéntico de la disfagia no tiene plataforma propia (ver `agents/top.md` §c44: 123 repos, 22★).
**Pero el cuidado deglutorio ocurre dentro de un sistema que SÍ existe y SÍ es desplegable:** el EHR/ERP
de larga estancia, el expediente hospitalario y la base de datos de alimento. **Licencias por BYTES.**

| Plataforma | Licencia (bytes) | ★ · push | Por qué es la base correcta para un encargo de disfagia |
|---|---|---|---|
| [`claudiumio/geronticare`](https://github.com/claudiumio/geronticare) | ✅ **MIT** (1.070 B, `Copyright (c) 2026 Claudio Rocha`) | 4★ · **2026-11-19** | 🥇🥇 **LA PIEZA LATAM DEL PASE, Y ESTÁ DOCUMENTADA DENTRO DEL REPO.** *«Open-source geriatric care platform for **ILPIs** — EHR today, ERP for long-term care tomorrow»*, con **`README.pt-BR.md` y portada bilingüe 🇧🇷**. **ILPI = *Instituição de Longa Permanência para Idosos*, el término REGULATORIO brasileño** ⇒ ubicación regional probada por vocabulario normativo, no por el apellido del dueño. **Es MIT, está vivo, y es exactamente donde se registra una dieta de textura modificada** |
| [`IanHead/CareLibre`](https://github.com/IanHead/CareLibre) | ⚠️ **AGPL-3.0** (34.523 B) | 0★ · **2026-11-27** | Gestión de cuidado para proveedores **australianos de discapacidad (NDIS) y aged care**, documentado en la primera línea del README ⇒ **APAC probado en repo**. Backend REST + PostgreSQL con cliente de escritorio aparte. 🔴 **AGPL: si se ofrece como servicio hay que publicar el fork. Decide la arquitectura en la semana uno, no en el mes seis** |
| [`openemr/openemr`](https://github.com/openemr/openemr) | ⚠️ **GPL-3.0** (35.147 B) | **5.700★** · **2026-12-16** | El EHR abierto más desplegado. **Push el día del pase.** Copyleft ⇒ enlazado limpio sí, fork publicable obligatorio |
| [`openmrs/openmrs-core`](https://github.com/openmrs/openmrs-core) | ✅ **Mozilla Public License 2.0 POR BYTES** (18.199 B) — 🔴 **la API decía `NOASSERTION`** | **2.024★** · **2026-12-15** | **Corrección de metadato nº 2 del pase.** MPL-2.0 es copyleft **por fichero**, no por obra ⇒ **mucho más compatible con módulo propietario que GPL**, y esa distinción cambia el presupuesto |
| [`openfoodfacts/openfoodfacts-server`](https://github.com/openfoodfacts/openfoodfacts-server) | ⚠️ **AGPL-3.0** | **1.228★** · **2026-12-15** | 🥇 **La capa de DATO DE ALIMENTO, que es la mitad del problema IDDSI que nadie del plano clínico toca.** Un nivel IDDSI es una propiedad del PLATO, no del paciente |
| [`openfoodfacts/smooth-app`](https://github.com/openfoodfacts/smooth-app) | ✅ **Apache-2.0** | **1.479★** · **2026-12-15** | Cliente móvil permisivo sobre esa misma base ⇒ **la vía incorporable del lado del alimento** |
| [`teggles3/AtlasCare-EHR-eMAR`](https://github.com/teggles3/AtlasCare-EHR-eMAR) | 🔴 **SIN FICHERO DE LICENCIA** | 0★ · 2026-04-01 | EHR/eMAR *«built by caregivers»*. Citado por completitud del censo: **sin licencia ⇒ no reutilizable** |

**7 plataformas reales, 7 filas.**

⇒ 🥇 **LA LECTURA DE ARQUITECTURA: el plano clínico de la disfagia es permisivo-pero-vacío (2 Apache, 22★
en total) y la capa de PLATAFORMA donde se usaría es viva-pero-copyleft (GPL, AGPL, MPL).** La única
combinación viva + permisiva + desplegable del conjunto es **`geronticare` (MIT, 4★, LATAM)** y
**`smooth-app` (Apache-2.0, 1.479★)**. 📌 **Para una studio esto define el encargo: no se construye una
plataforma de disfagia, se construye un MÓDULO de textura/IDDSI encima de un EHR de larga estancia que ya
existe — y la licencia de ESE EHR, no la del módulo, decide si el resultado se puede vender.**

## Pase 2026-12-18 (`c45`) — plano de la **HERIDA CRÓNICA**: plataformas verticales reales

**La herida crónica NO tiene plataforma vertical propia.** Se dice así, con el censo delante, en vez de
proponer un Odoo que no existe. Lo que hay es **una capa de registro dentro de plataformas generales** y
**un único intento de plataforma completa**, que es brasileño.

| Plataforma | Licencia | Qué es realmente | Cómo se le pone IA encima |
|---|---|---|---|
| [pedrotescaro/redisus](https://github.com/pedrotescaro/redisus) (**HEAL+ / REDISUS**) | **Apache-2.0** | **La única plataforma vertical de herida del plano**: backend clínico Python + front Next.js + pipeline de IA de imagen médica. Trae CI Python, CI Web, **CodeQL** y **Secret Scanning** activos — higiene de ingeniería real, no un cuaderno | Ya trae el pipeline. El trabajo del estudio es **la capa de juicio** (estadio NPIAP) y la conexión al expediente, no el modelo |
| [SuperDev313/WoundChart](https://github.com/SuperDev313/WoundChart) | NINGUNA | **EMR web específico de herida** (*wound charts*). Es la capa de REGISTRO, que ninguna herramienta de visión cubre | ⛔ **Sin licencia: no forkeable.** Sirve como **especificación de dominio**, no como base de código |
| [Nirmitee-tech/health-components](https://github.com/Nirmitee-tech/health-components) | **MIT** | Librería React+TS clínica con `WoundCareDoc`. **No es una plataforma: es la pieza de UI que le falta a una** | Se monta sobre un EMR ya instalado; el agente escribe en el componente |
| **OpenMRS / OpenEMR / Bahmni** (ya censados en esta KB) | MPL-2.0 / GPL-3.0 | No tienen módulo de herida crónica, pero **sí el modelo de observación** donde cuelga el estadio | Módulo de observación + plantilla C-CDA `HighestPressureUlcerStage` |

### La vía de integración que SÍ existe, y es de norma, no de producto

`HL7/CDA-ccda` define **`HighestPressureUlcerStage`** (FHIR Shorthand). ⇒ **Un estudio no necesita construir
plataforma: necesita escribir el estadio en un campo que ya está estandarizado**, dentro del EMR que el
cliente ya tiene. 📌 **Es la inversión del patrón «Odoo» que esta KB lleva 45 pases documentando: aquí no
falta la plataforma, falta el RAZONADOR, y el enchufe ya está puesto.**

### Proveedores de apósito — censados ANTES de afirmar hueco, y el hueco es real

`smith-nephew`=45 · `molnlycke`=14 · `coloplast`=16 · `convatec`=12 hits. **Ninguno publica SDK, formato ni
integración abierta.** La industria del apósito (Smith+Nephew, Mölnlycke, Coloplast, 3M/KCI, Convatec)
**no tiene presencia abierta en este plano**, igual que Nestlé/Nutricia/Fresenius no la tenían en el plano
de la deglución de `c44`. 📌 **Segunda réplica: el fabricante del consumible clínico nunca publica la capa
de software que lo prescribiría.**

---

## Pase 2026-12-19 (`c46`) — plano de la **INCONTINENCIA**: las ocho plataformas verticales abiertas, medidas por dentro — la continencia es una **CASILLA**, nunca un **PROCESO**

**Medición directa con `search/code` sobre el código de cada plataforma** (`<token> repo:<slug>`), no sobre
su documentación comercial. Dos tokens: `incontinence` y `continence`.

| Plataforma | `incontinence` | `continence` | Dónde vive, exactamente |
|---|---|---|---|
| **OpenEMR** | **8** | **9** | `interface/forms/ros/` — **el formulario de REVISIÓN POR SISTEMAS** (`FormROS.class.php`, `table.sql`, `templates/ros/general_new.html`) + `src/Billing/BillingUtilities.php`. Es **una casilla de síntoma** y una referencia de facturación |
| **CARE** (ohcnetwork, MIT, *Digital Public Good*) | **1** | **1** | `care/facility/migrations/0456_dailyround_appetite_dailyround_bladder_drainage_and_more.py` — 🥇 **`bladder_drainage` como CAMPO DE LA RONDA DIARIA de enfermería** |
| OpenMRS (core) | 0 | 0 | — |
| Bahmni (bahmnicore) | 0 | 0 | — |
| Medplum | 0 | 0 | — |
| OpenELIS Global 2 | 0 | 0 | — |
| Frappe / Marley Health | 0 | 0 | — |
| openIMIS | 0 | 0 | — |

🥇🥇 **EL HALLAZGO DE LA SECCIÓN: LAS DOS ÚNICAS PLATAFORMAS QUE NOMBRAN LA CONTINENCIA LA MODELAN EN DOS
SITIOS DISTINTOS, Y NINGUNO ES EL CUIDADO.** OpenEMR la pone en la **ANAMNESIS** (lo que el paciente
refiere una vez, al entrar); CARE la pone en la **RONDA DIARIA** (lo que la enfermera observa cada turno).
**Ninguna de las ocho tiene diario miccional, escala de la ICS, gestión del producto absorbente ni coste.**
📌 **Para una propuesta esto es una frase vendible y verificable: la continencia, en el open source
vertical, es un SÍNTOMA QUE SE REPORTA o una OBSERVACIÓN QUE SE ANOTA — nunca un PROCESO QUE SE GESTIONA.
El proceso completo sólo existe en dos sitios: `Inkomate` (GPL-3.0, 2★, residencia, muerto desde 2022) y
`human-essentials` (MIT, 602★, pero gestiona el ALMACÉN, no al residente).**

### La capa que sí está viva, y que no es clínica

| Plataforma | Licencia | Stack | Caso de uso | Región |
|---|---|---|---|---|
| [rubyforgood/human-essentials](https://github.com/rubyforgood/human-essentials) | **MIT** (1.020 B / `b854c0b41057`) | Ruby on Rails | **Bancos de pañal / incontinencia / productos menstruales**: inventario, solicitudes de socios, distribuciones. **602★, push diario, el único artefacto del plano con comunidad real** | North America |
| [Tobey372/Inkomate](https://github.com/Tobey372/Inkomate) | GPL-3.0 | C# WPF .NET | **Gestión de las ayudas de incontinencia de los residentes de una residencia de mayores** — el único software del plano que vive donde se presta el cuidado. **Muerto desde 2022-12** | no colocable |
| [086635/CareLink-AI](https://github.com/086635/CareLink-AI) | **MIT** | Huawei Cloud + IoT | Cuidado de incontinencia en mayores con **pañal inteligente**: la integración producto↔plataforma que falta en Occidente | APAC |

### Cómo se customiza esto con AI, en concreto

1. **No forkear OpenEMR para añadir un diario miccional.** El campo ROS existe y es una casilla; el diario
   es un `Observation` FHIR recurrente. **Agente al lado, escritura por FHIR** (patrón base de esta KB).
2. **Tomar `urogynScorer` como motor de puntuación** (MIT por bytes, 9 instrumentos, 11 tests) en vez de
   reimplementar el ICIQ-UI SF: es el único código del plano con tests y CI.
3. **Tomar el arquetipo `iciq_ui_short.v0.adl` de openEHR como MODELO** —no como código— y re-expresarlo en
   FHIR `Questionnaire`: ⛔ **es CC BY-SA, así que se copia la ESTRUCTURA, no el fichero.**
4. **Para EEUU, leer `UrologicalSuppliesPrepopulation-0.1.0.cql` antes de diseñar nada**: ahí está, en CQL,
   lo que el pagador pregunta para autorizar el suministro. Diseñar el formulario clínico **contra esa
   consulta** es lo que convierte una app en algo facturable.

---

## Pase 2026-12-19 (`c47`) — plano de la **ADHERENCIA A LA MEDICACIÓN**: la adherencia no es un módulo de ninguna plataforma, es un **FORMATO DE DOCUMENTO** en dos países y un **CAMPO** en todas las demás

> `c46` midió que la continencia es una **CASILLA**, nunca un **PROCESO**. Este pase mide lo contrario y
> es más accionable: **la adherencia sí tiene proceso, pero el proceso vive FUERA de la plataforma** —
> en el plan de medicación legislado (DE, JP) o en el *pipeline* de *claims* del pagador (US), nunca en
> el EHR.

### Plataformas verticales reales sobre las que montar adherencia

| Plataforma | Licencia | URL | Qué trae YA para adherencia | Qué hay que construir |
|---|---|---|---|---|
| **Medplum** | Apache-2.0 | [github](https://github.com/medplum/medplum) | FHIR R4 nativo con `MedicationRequest` / `MedicationStatement` / `MedicationDispense` y **suscripciones**: el *hook* de «no se dispensó» sale gratis | El cálculo de PDC y la política de intervención. Nada más |
| **OpenMRS** | MPL-2.0 | [github](https://github.com/openmrs/openmrs-core) | Módulo de dispensación y el histórico de LMIC más grande del mundo; **es la plataforma del vDOT de tuberculosis** | Conector al cálculo de adherencia; OpenMRS no lo trae |
| **WintEHR** | Apache-2.0 | [github](https://github.com/ultraub/WintEHR) | 🥇 **Ya incluye `examples/cql/MedicationAdherence.cql`** — llega con la medida escrita | Poco: es el único EHR abierto del censo que no parte de cero en este plano |
| **`langcare/langcare-mcp-fhir`** | **MIT** (1.065 B ⇒ 1.020) | [github](https://github.com/langcare/langcare-mcp-fhir) | 🥇🥇 **Servidor MCP sobre FHIR con una *skill* de `medication-adherence` ya escrita** (80★). **No es un EHR: es la CAPA DE AGENTE que se enchufa a uno** | La integración con el EHR real del cliente y el juicio clínico. **Es el atajo más corto del plano** |
| **OHDSI / OMOP CDM** | Apache-2.0 | [github](https://github.com/OHDSI/DrugAdherence) | `DrugAdherence`: exposición, adherencia y persistencia sobre el modelo común | Nada del cálculo; sí el ETL si el cliente no está en OMOP |
| **Bundeseinheitlicher Medikationsplan (BMP)** 🇩🇪 | **MIT / Apache-2.0** (3 repos) | [bmp-reader](https://github.com/Utzel-Butzel/bmp-reader) · [swift-medikationsplan](https://github.com/mhocquel/swift-medikationsplan) · [generator](https://github.com/vivivanilla/medikationsplan-generator) | 🥇 **No es una plataforma: es el FORMATO ESTATUTARIO, y está cubierto leer/escribir/serializar bajo licencia permisiva** | La capa de agente encima. **En Alemania no se empieza por el EHR: se empieza por el BMP** |
| **お薬手帳 / formato JAHIS** 🇯🇵 | **MIT** (1.061 B ⇒ 1.020) | [jahis-okusuri-unifier](https://github.com/oika/jahis-okusuri-unifier) | Unifica CSV del formato JAHIS de libreta electrónica de medicación | Todo lo demás. **Pero es el único asidero normativo de APAC en este plano, y sólo se ve buscando en japonés** |
| **SMART Guidelines de la OMS** | NOASSERTION (`LICENSE.md`) | [smart-hiv](https://github.com/WorldHealthOrganization/smart-hiv) | **Lógica de adherencia en CQL** lista para motor CQF, con indicadores numerados | El despliegue. Es la vía para un encargo de ministerio, no de hospital |

### 🔴 Lo que NO existe y se declara (nunca silencio)

- 🔴 **Ninguna de las plataformas verticales abiertas del censo (`OpenMRS`, `Medplum`, `HAPI FHIR`,
  `LibreHealth`, `Ottehr`) trae un MÓDULO de adherencia.** Lo más cercano es
  `LibreHealthIO/lh-ehr`, que la menciona sólo dentro de `modules/MIPS/SQL/.../PQRS_direct_entry_table.php`
  — es decir **como campo de un formulario de reporte a CMS**, no como proceso.
- 🔴 **No hay ERP/CRM sanitario permisivo.** Se buscó explícitamente (`open source platform healthcare ERP
  CRM MIT Apache`): **ERPNext es GPL-3.0** (dos fuentes secundarias se contradicen y la que dice MIT es un
  sitio de *vendor*; **se publica la discrepancia, no se resuelve desde aquí**), LibreHealth es GPL-3.0/MPL-2.0,
  Mirth es MPL. ⇒ **el patrón «Odoo» sigue sin trasladarse a salud, séptimo pase que lo confirma.**
- 🔴 **Ninguna plataforma del censo implementa PDC.** Quien lo implementa son **dos repos de 0★**
  (`famutimine/pdcscore` MIT, `EszopiCoder/PDC-Calc` GPL-3.0) y **un `dbt` publicado ayer**
  (`Usman9744/medication-adherence-dbt`, **sin licencia**).

## Pase 2026-12-23 (`c48`) — plano de la **NUTRICIÓN CLÍNICA**: el «Odoo» de este plano **existe, es un FORMULARIO dentro del módulo de enfermería de otro, y lleva seis años muerto**

> Censo de verticales hecho **antes** de afirmar hueco. Licencia por bytes, existencia por `git ls-remote`.

### 🥇🥇 La vertical real del plano, y la encontró `search/code` por una RUTA

`48-P9` predijo *«no hay Odoo de la nutrición clínica; el nivel de entrada lo ocupa un MÓDULO dentro
del EMR de otro»*. **Confirmado, y con el fichero en la mano:**

| Plataforma | Licencia | URL | Stack | Caso de uso | Región |
|------------|----------|-----|-------|-------------|--------|
| **openMAXIMS** | 🔴 **AGPL-3.0** | [`IMS-MAXIMS/openMAXIMS`](https://github.com/IMS-MAXIMS/openMAXIMS) | Java | 🥇 **PAS/EPR británico con `Nursing/.../forms/nutritionalriskassessment` y `domain/impl/Nutritional…` dentro del módulo de enfermería.** El único EMR abierto del censo con el cribado nutricional como formulario de primera clase — **y su último push es de 2020-07-31** | EMEA |
| OpenEMR | GPL-3.0 | [`openemr/openemr`](https://github.com/openemr/openemr) | PHP + MySQL | EMR certificado ONC; la nutrición es **un campo de constantes**, no un proceso | Global |
| Bahmni | MPL-2.0 | [`bahmni/bahmni-core`](https://github.com/bahmni/bahmni-core) | Java + OpenMRS + Odoo | Distribución hospitalaria; **su Odoo real es de inventario y farmacia**, no de dieta | Global |
| CARE | MIT | [`ohcnetwork/care`](https://github.com/ohcnetwork/care) | Python/Django | Digital Public Good; capacidad hospitalaria. **Sin módulo nutricional** | APAC |
| `medical-calc-mcp` | **Apache-2.0** | [`u9401066/medical-calc-mcp`](https://github.com/u9401066/medical-calc-mcp) | Python + MCP | 🥇 **No es una plataforma, es LA CAPA QUE LES FALTA A TODAS**: NRS-2002 y MNA como herramientas MCP, enchufables a cualquiera de las de arriba | APAC |

🥇 **El hallazgo vendible: el formulario existe, está probado en el NHS, y está en AGPL-3.0 y muerto.**
Quien quiera el cribado nutricional dentro de un EMR abierto tiene exactamente dos caminos, y ambos
están medidos: **(a)** resucitar un formulario AGPL de 2020 — contaminando el entregable; **(b)** poner
`medical-calc-mcp` (Apache-2.0, pusheado anteayer) **al lado** del EMR por MCP, sin tocar su licencia.
**La opción (b) no existía la semana pasada.**

### 🔴 Lo que NO existe y se declara (nunca silencio)

- 🔴 **Ningún cuerpo de norma del plano publica software.** `ESPEN nutrition` = **2**,
  `ASPEN nutrition` = **2**, `BAPEN nutrition` = **0**, `FELANPE nutrition` = **0**; los 4 hits tienen
  **0★ y ninguno tiene licencia** ([`bio-hacking-tech/ESPEN`](https://github.com/bio-hacking-tech/ESPEN)
  son pósters; [`LeahLou622/Nutrition_Needs_Calculator`](https://github.com/LeahLou622/Nutrition_Needs_Calculator)
  implementa las guías de **ASPEN y AND** y no lleva licencia).
  **Réplica exacta de `c44` con IDDSI/ASHA/ESSD. Novena confirmación.**
- 🥇🥇 **Pero sus CRITERIOS sí circulan: la tabla de consultas de desnutrición de
  [`ajhcs/healthcare-agents`](https://github.com/ajhcs/healthcare-agents) dice literalmente
  «per ASPEN/AND criteria» y «per AHIMA-ACDIS guidance», bajo Apache-2.0.** ⇒ **la norma viaja sin su
  autor**: la sociedad que no publica nada ve su criterio empaquetado, permisivo y reutilizable, dentro
  del agente de otro. **Es el primer caso de esta KB en que el cuerpo de norma no concede y su contenido
  igualmente llega al entregable.**
- 🔴 **El patrón «Odoo» sigue sin trasladarse a salud, OCTAVO pase que lo confirma.** La búsqueda que el
  prompt exige (`open source platform healthcare ERP CRM MIT Apache`) vuelve a devolver **la
  contradicción de ERPNext**: una fuente de *vendor* lo da por MIT y Medevel lo da por **GPLv3**.
  **Esta KB ya lo midió como GPL-3.0 en `c47`; se publica la discrepancia y no se resuelve desde aquí.**
- 🔴 **Ninguna plataforma del censo implementa GLIM.** Ni openMAXIMS, ni OpenEMR, ni Bahmni, ni CARE.

## Pase 2026-12-23 (`c49`) — plano de la **DESHIDRATACIÓN**: ninguna plataforma vertical lo implementa, y en la única donde aparece la frase **es una FRASE DENTRO DE UN FIXTURE DE PRUEBA**

> Medido con `search/code` acotado por `repo:` sobre las plataformas que esta KB ya recomienda.

| Plataforma | Licencia | Sonda | Resultado medido | Veredicto |
|---|---|---|---|---|
| [openmrs/openmrs-core](https://github.com/openmrs/openmrs-core) | MPL-2.0 | `fluid balance` | **0 hits** | 🔴 No modela el plano |
| [medplum/medplum](https://github.com/medplum/medplum) | Apache-2.0 | `osmolality` | **0 hits** | 🔴 No modela el plano |
| [openemr/openemr](https://github.com/openemr/openemr) | GPL-3.0 | `intake output` | **5 hits**, y las cabezas son `REFERRAL_WORKFLOWS.md`, `notegen.php`, `InternalToCdaConverter.php`, un test de FHIR | 🔴 **Falsos positivos: «output» de un conversor CDA, no diuresis** |
| [ohcnetwork/care](https://github.com/ohcnetwork/care) | MIT | `intake output` / `fluid` / `output_ml` / `intake_ml` | `output_ml`=**0**, `intake_ml`=**0**, `infusion_output`=**0**; `fluid`=**8**, y la única aparición clínica está en `care/fixtures/scripts/charting.py` (14.634 B, leído por bytes), línea 241 | 🥇🥇🥇 **La frase exacta es `"Identity band checked with parent. Feeding and fluid intake reviewed."` — una NOTA DE ENFERMERÍA DE EJEMPLO, dentro de un FIXTURE** |

🥇🥇🥇 **`3049-R3` — el suelo de la escalera de no-implementación de esta KB, y es un peldaño nuevo.**
`c46` midió que la continencia es una **CASILLA** y nunca un **PROCESO**. `c47` midió que la adherencia es
un **CAMPO**. **`c49` mide el peldaño de abajo: el balance hídrico no es ni campo — es PROSA, y además
prosa DE PRUEBA.** La plataforma no guarda mililitros en ninguna columna; sólo contiene *la frase* en una
nota de enfermería de muestra. ⇒ **la escalera queda: PROCESO ▸ CAMPO ▸ CASILLA ▸ PROSA-EN-FIXTURE**, y este
plano ocupa el último escalón. **Es dato duro para una conversación de alcance: no hay nada que extender,
hay que crear la tabla.**

🔧 **Consecuencia práctica, y es la buena noticia:** como ninguna plataforma lo modela, **no hay licencia
vertical que herede**. La capa se puede construir como `Observation` FHIR propio **al lado** de cualquiera
de las cuatro, sin tocar su GPL ni su MPL — exactamente el patrón `P140` que `c48` dejó escrito.

## Pase 2026-12-24 (`c50`) — plano de la **ÚLCERA / LESIÓN POR PRESIÓN**: las cuatro plataformas verticales de referencia implementan **CERO** del plano, y al medirlo se descubre que **el instrumento de búsqueda de esta KB cuenta de más**

### 🔴 Lo que NO existe en las verticales, medido una por una

Sonda `braden` acotada por organización, vía `search/code`:

| Plataforma | Sonda | `total_count` |
|---|---|---|
| [openemr/openemr](https://github.com/openemr/openemr) | `braden repo:openemr/openemr` | 🔴 **0** |
| [openmrs/openmrs-core](https://github.com/openmrs/openmrs-core) | `braden repo:openmrs/openmrs-core` | 🔴 **0** |
| **toda** `org:openmrs` | `braden org:openmrs` | 🔴 **0** |
| **toda** `org:bahmni` | `braden org:bahmni` | 🔴 **0** |
| **toda** `org:LibreHealthIO` | `braden org:LibreHealthIO` | 🔴 **0** |

⇒ **Ninguna de las cuatro plataformas EMR/HIS open source de referencia trae la escala de Braden.**
**No hay «Odoo» de este plano, y esta vez no hay ni siquiera un formulario muerto dentro del módulo de
enfermería de otro** — que es lo que `c48` encontró para la nutrición clínica.

### 🥇🥇🥇 Y el hallazgo que sale de intentar medirlo: `search/code` SIN COMILLAS es un AND DE TOKENS

La sonda `pressure ulcer org:openmrs` devolvió **`total_count = 19`** y parecía cobertura. **Leídas las
cabezas y descargados los ficheros (HTTP 200, bytes reales), el término no está en ninguno:**

| Fichero (rama por defecto) | Bytes | `pressure ulcer` | `pressure` | `ulcer` |
|---|---|---|---|---|
| `openmrs-contrib-omop-etl/concepts/mapping.csv` | 227.037 | 🔴 **0** | 3 | 11 |
| `openmrs-module-referencedemodata/.../fixtures/devan-modi.json` | 18.159 | 🔴 **0** | — | — |
| `openmrs-ngx-formentry/src/app/adult-1.4.json` | 271.060 | 🔴 **0** | — | — |

**En `mapping.csv` las tres apariciones de `pressure` son `Elevated blood pressure`, `Increased blood
pressure` y `Systolic blood pressure`; las once de `ulcer` son `Acute Gastric Ulcer`, `Peptic Ulcer of
Stomach`… CERO co-ocurrencias.**

**El contraste que lo prueba:**

- `pressure ulcer org:openmrs` (sin comillas) → **19**
- `"pressure ulcer" org:openmrs` (frase exacta) → 🔴 **0**

⇒ 🥇🥇🥇 **`3050-R6`: `search/code` sin comillas no busca la FRASE, hace un AND de los TOKENS sobre el
fichero entero. Un término clínico de dos palabras devuelve ficheros donde las dos palabras pertenecen a
DOS ENFERMEDADES DISTINTAS — aquí «presión arterial» y «úlcera péptica».** 🔴 **Consecuencia retroactiva
que esta KB debe asumir: `c48` encontró su vertical «por una RUTA» con este mismo instrumento, y CUALQUIER
`total_count` de dos palabras sin comillas publicado por esta KB es un SOBRECONTEO de tamaño desconocido.
Desde ahora, toda sonda de frase va ENTRE COMILLAS, y si se publica sin comillas se dice.**

### La norma del plano existe, es gratis de leer y está PROHIBIDO reimprimirla

- **Guía internacional EPUAP / NPIAP / PPPIA — *Prevention and Treatment of Pressure Ulcers/Injuries:
  Clinical Practice Guideline*, 4.ª edición (2026)**, `internationalguideline.com`. Dirigida por la
  profesora **Janet Cuddigan (NPIAP)**, **240+ expertos** en los paneles, metodología **GRADE**, glosario
  fechado **2026-09-01**.
- 🔑 **El régimen de uso es el caso límite para una KB que audita licencias: los documentos se
  *«descargan gratis»* y *«no se permite reimprimir la guía completa ni la Quick Reference Guide»*, aunque
  sí se permite *«usar las declaraciones de la guía con su designación de categoría»*.** ⇒ **Acceso abierto
  y derecho de uso NO son lo mismo.** Una receta puede **citar el estadio**, no **empotrar el texto**.
- ⚠️ **Y la guía confirma, desde el cuerpo de norma, el hallazgo que este pase selló antes de buscar:**
  usa *«injury»* en lugar de *«ulcer»* porque *«el término "injury" se ha adoptado en lugar de "ulcer" por
  el creciente reconocimiento internacional»*. **Esta KB lleva 49 pases midiendo el plano por el término
  que el propio cuerpo de norma abandonó.** ⚠️ **Extracto de buscador, no texto primario** (`3050-G1`):
  `www.internationalguideline.com` **no resuelve** desde esta sesión.
- **La medida de EE. UU. también cambió de término:** la eCQM del plano se llama **«Hospital Harm –
  Pressure *Injury*» (`CMS826`)**, con **`v3` para el año de medición 2026**. **El estadificador que un
  engagement debe implementar es una ESPECIFICACIÓN eCQM + un `Measure-CMS826HHPIFHIR.json`, no un repo.**

### ⛔ Lo que NO se pudo comprobar y se declara

- **`3050-G2`** — **No se comprobó si Bahmni o LibreHealth traen el plano bajo OTRO nombre** (`norton`,
  `waterlow`, `EMINA`). Se midió `braden` y sólo `braden`. **No es lo mismo y no se mezcla.**
- **`3050-G3`** — **Las 19 cabezas de la sonda sin comillas no se leyeron todas**: se descargaron **3 de
  19** y las tres dieron cero. **El mecanismo queda probado; el recuento exacto de falsos, no.**

## Pase 2026-12-24 (`c51`) — plano de la **CAÍDA DEL PACIENTE HOSPITALIZADO**: el «Odoo» de este plano **existe, es OpenEMR, y YA TRAE LA MEDIDA DE 2026** — por primera vez en esta KB el vertical de entrada llega ANTES que la capa clínica

> Licencia verificada por bytes. Rutas de fichero verificadas por `search/code`, no por lectura de README.

### 🥇🥇🥇 El vertical ya implementó el deber, y se puede citar por RUTA DE FICHERO

**`openemr/openemr`** (GPL-3.0, el EMR abierto más implantado del mundo, certificado ONC) devuelve
**4 hits de `CMS1017`**, y las rutas dicen exactamente qué tiene:

| Ruta dentro de `openemr/openemr` | Qué es |
|---|---|
| `tests/Tests/Isolated/Cqm/Parity/fixtures/2026/CMS1017v2.json` | 🥇 **La versión 2026 de la medida de caídas, como fixture de PARIDAD** |
| `tests/Tests/Isolated/Cqm/Parity/fixtures/2025/CMS1017v1.json` | La versión 2025 de la misma medida |
| `sql/8_4_1-to-8_5_0_upgrade.sql` · `sql/7_0_3-to-7_0_4_upgrade.sql` | La medida entra por **migración de esquema**, no por módulo |
| `tests/Tests/Isolated/Cqm/Engine/MeasureObservationTest.php` | El motor de CQM que la evalúa |

🔑 **Es la primera vez en 51 pases que el nivel de entrada de un plano NO va por detrás de la capa
clínica: va por DELANTE.** El hospital que corre OpenEMR **ya puede reportar `CMS1017v2`**; lo que no
tiene es nada que le diga a quién vigilar. ⚠️ **Y es GPL-3.0**, así que el nivel de entrada está ocupado
por una pieza **no entregable cerrada** — mismo diagnóstico que `c30` para la denegación.

### Las plataformas verticales de referencia, medidas contra este plano

| Plataforma | Licencia | URL | ¿Trae el plano? | Región |
|------------|----------|-----|-----------------|--------|
| OpenEMR | GPL-3.0 | [openemr/openemr](https://github.com/openemr/openemr) | ✅ **SÍ: `CMS1017v2` (2026) + `v1` (2025) + motor CQM** | Global |
| Medplum | Apache-2.0 | [medplum/medplum](https://github.com/medplum/medplum) | **0 hits de `CMS1017`** — es sustrato FHIR, no capa de medida | Global |
| OpenMRS | MPL-2.0 | [openmrs/openmrs-core](https://github.com/openmrs/openmrs-core) | **0 hits** | Global |
| Bahmni | MPL-2.0 | [bahmni/bahmni-core](https://github.com/bahmni/bahmni-core) | **0 hits** | Global |

⚠️ **`3051-G8`: los tres ceros anteriores se midieron con `search/code` acotado por `repo:` sobre
`CMS1017` ÚNICAMENTE.** No se sondeó `morse`, `fall risk` ni `queda` dentro de esas plataformas — es el
mismo hueco que `c50` declaró en `3050-G2` y **sigue sin pagarse.**

### 🥇🥇 La vertical de LATAM es un PDF institucional, y el código que lo implementa no tiene licencia

Brasil es la única región que **audita la escala** (ver `intel/market.md`): la autoevaluación 2026 de
Anvisa lleva **Indicador 7** (protocolo de prevención de caídas implantado) e **Indicador 15**
(*conformidade da avaliação de risco de queda*). Los protocolos hospitalarios que lo cumplen se publican
como **PDF por hospital universitario** (HC-UFTM v5 usa **la escala de Morse** para estratificar), y el
código abierto que los implementa es:

| Repo | Licencia (66 sondas) | Qué es | Stars |
|---|---|---|---|
| [pholiveira-dev/escala-enfermagem](https://github.com/pholiveira-dev/escala-enfermagem) | **SIN FICHERO** | 🥇 **Escala de Morse Y Braden en el mismo repo**: une este plano con el de `c50` | 0 |
| [misael-mra/escalamorse-calculadora](https://github.com/misael-mra/escalamorse-calculadora) | **SIN FICHERO** | Calculadora de riesgo de quedas por escala de Morse | 0 |
| [hudsonmafrajunior-commits/passocerto](https://github.com/hudsonmafrajunior-commits/passocerto) | **SIN FICHERO** | App de riesgo de caída en mayores | 0 |
| [Stenishh/RiscoDeQueda](https://github.com/Stenishh/RiscoDeQueda) | **SIN FICHERO** | Códigos de una iniciación científica en e-health | 0 |

🔑 **4/4 sin licencia, 4/4 a 0★.** **El código está exactamente donde la norma pide el instrumento, y es
inadoptable por omisión de concesión** — reproduce al pie de la letra lo que `c50` midió para LATAM.

## Pase 2026-12-24 (`c52`) — plano de la **CONTENCIÓN FÍSICA / SUJECIÓN**: las cinco plataformas de referencia implementan **CERO**, y esta vez el cero está medido en el canal que SÍ ve el contenido de los ficheros

> `c51` midió los verticales con `search/repositories` y descubrió, el mismo pase, que ese canal **no
> indexa el contenido**. Aquí se repite la medida **en `search/code`**, que es el canal correcto, **y con
> controles de signo positivo en el mismo lote.**

| Plataforma | `restraint` | `seclusion` | canal | veredicto |
|---|---|---|---|---|
| [openemr/openemr](https://github.com/openemr/openemr) | **0** | **0** | `search/code` | 🔴 no implementa el plano |
| [openmrs/openmrs-core](https://github.com/openmrs/openmrs-core) | **0** | **0** | `search/code` | 🔴 no implementa el plano |
| [bahmni/bahmni-core](https://github.com/bahmni/bahmni-core) | **0** | **0** | `search/code` | 🔴 no implementa el plano |
| [medplum/medplum](https://github.com/medplum/medplum) | **0** | **0** | `search/code` | 🔴 no implementa el plano |
| [ohcnetwork/care](https://github.com/ohcnetwork/care) | **0** | **0** | `search/code` | 🔴 no implementa el plano |
| **CONTROL** `"CMS826" repo:openemr/openemr` | — | — | `search/code` | ✅ **5 ficheros** |
| **CONTROL** `"patient" repo:openemr/openemr` | — | — | `search/code` | ✅ **4.464 ficheros** |

🔑 **Los controles disparan en el mismo lote y con el mismo qualifier, así que los diez ceros son reales.**
Sin ellos, un qualifier mal formado y un vertical que de verdad no implementa nada **se ven idénticos**.

### 🔴 La inversión exacta respecto de `c51`, y es coherente

`c51` tituló que *«el "Odoo" de este plano existe, es OpenEMR, y YA TRAE LA MEDIDA DE 2026»* — por primera
vez el vertical llegaba **antes** que la capa clínica. **En el plano vecino, el mismo OpenEMR trae
`CMS826` (úlcera) en sus scripts SQL de migración y CERO contención.** ⇒ **No es que OpenEMR vaya por
delante o por detrás: OpenEMR implementa EXACTAMENTE las medidas que CMS mantiene vivas.** El vertical es
un **espejo del calendario regulatorio**, no un indicador de madurez del producto.
⇒ **`3052-R9`: para saber si un vertical sanitario cubrirá un plano, no se mira el vertical: se mira si la
medida de calidad del plano sigue en el programa de reporte. OpenEMR es, en la práctica, un lector de la
lista de eCQM vigentes.**

### Lo que SÍ se puede customizar en este plano, y no es un EMR

| Plataforma / pieza | Licencia (bytes) | Qué aporta al plano | Región |
|---|---|---|---|
| [cqframework/ecqm-content-*](https://github.com/cqframework) | CC0-1.0 (7.048 B) | **Dominio público.** El CQL de las medidas que SÍ siguen vivas (`CMS1017` caídas, `CMS826` úlcera). Para contención: **no hay nada que customizar, y ésa es la respuesta** | North America |
| [kauesp0007/calculadoras-de-enfermagem](https://github.com/kauesp0007/calculadoras-de-enfermagem) | MIT (1.064 B) | 🥇 El vertical **real** de este plano en LATAM: escalas de enfermería en **43 locales** + un corpus normativo en `LIVROS_PARA_O_AGENTE_LER` con **gate de derechos declarado por fichero** | LATAM |
| [NAM-Beyond/Decompte-isocon](https://github.com/NAM-Beyond/Decompte-isocon) | GPL-3.0 (35.149 B) | Contador de tiempo acumulado de aislamiento/contención en psiquiatría. **GPL-3.0: se puede desplegar, NO se puede incorporar a un producto cerrado** | EMEA |
| [jim-mckeown/Patient-Bed-Exit-Alarm](https://github.com/jim-mckeown/Patient-Bed-Exit-Alarm) | MIT (1.068 B) | La **alternativa a la contención**: detección de salida de cama. 0★, pero permisiva y con push de 2026-11-11 | Global |

⚠️ **Advertencia de adopción, y es la más importante de este pase:** el repo MIT de LATAM declara por
fichero un `Rights gate: GREEN` y un `Source ID` único — **y el fichero que lo declara está contaminado
con al menos CUATRO actos oficiales distintos.** Ver `intel/trends.md` (`3052-R8`). **Se puede partir de
él, pero su corpus normativo NO se puede ingerir sin re-verificar cada acto contra su URL canónica.**
