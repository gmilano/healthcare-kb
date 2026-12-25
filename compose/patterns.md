---
industry: healthcare
region: Global
updated: 2026-12-24
---

# 🧩 Patrones de composición — Healthcare

> Recetas concretas: repos nombrados, licencia verificada, y cómo se cablean.
> Cada patrón dice además **qué evidencia produce**, porque en tres regiones la evidencia
> es lo que habilita la venta (ver `intel/market.md`).

## Patrón base

```
[Plataforma vertical open source: OpenEMR / OpenMRS / Medplum]
          ↓  FHIR R4 (nunca SQL directo)
[Servidor MCP sobre FHIR: wso2/fhir-mcp-server | the-momentum/fhir-mcp-server]
          ↓  herramientas tipadas
[De-identificación local: maziyarpanahi/openmed]
          ↓
[Agente(s): Biomni | MedRAX | Hospilot | orquestador propio]
          ↓
[Event log por decisión  →  evidencia de auditoría]
          ↓
[UI conversacional / API para el cliente]
```

La regla que no se negocia: **agente al lado, no fork del EMR.** Con GPL/AGPL además evita que el
entregable herede obligaciones.

---

## P1 — Agente clínico sobre FHIR sin tocar un solo dato de paciente

**El problema que resuelve:** no se puede construir ni demostrar sobre PHI real, y conseguir un
acuerdo de datos tarda semanas. Esto arranca el día uno.

- **Datos**: [synthetichealth/synthea](https://github.com/synthetichealth/synthea) (Apache-2.0) genera
  pacientes sintéticos con historia longitudinal y los exporta a FHIR.
- **Servidor**: cargar ese bundle en [hapifhir/hapi-fhir](https://github.com/hapifhir/hapi-fhir)
  (Apache-2.0) o [medplum/medplum](https://github.com/medplum/medplum) (Apache-2.0).
- **Acceso del agente**: [wso2/fhir-mcp-server](https://github.com/wso2/fhir-mcp-server) (Apache-2.0)
  expone los recursos FHIR como herramientas tipadas. Es lo que evita que el agente invente campos.
- **Evaluación**: [stanfordmlgroup/MedAgentBench](https://github.com/stanfordmlgroup/MedAgentBench)
  (MIT) puntúa el agente contra tareas FHIR reales.
- **Cableado**: synthea → `POST /fhir/Bundle` → MCP server apuntando a ese endpoint → agente con el
  MCP registrado → correr MedAgentBench contra el mismo endpoint.

**Evidencia que produce:** una cifra de evaluación reproducible. En una conversación clínica eso
pesa más que una demo, y es citable ante un comité.
**Tiempo estimado:** 1–2 semanas hasta demo evaluada.

---

## P2 — Capa agéntica sobre un EMR ya instalado (sin forkearlo)

**El problema:** el cliente ya tiene OpenEMR u OpenMRS en producción y no va a migrar.

- **Base**: [openemr/openemr](https://github.com/openemr/openemr) (GPL-3.0) — **no se forkea**, se
  consume su API FHIR. Así la GPL no alcanza al entregable.
- **Referencia de arquitectura**: [Carer-Healthcare-AI/Hospilot](https://github.com/Carer-Healthcare-AI/Hospilot)
  (MIT) ya hace exactamente esto: orquestación multi-agente sobre el FHIR de OpenEMR con LangGraph +
  Temporal, y **humano aprobando cada paso consecuente**. Leer su diseño antes de escribir el propio.
- **Durabilidad**: Temporal (o equivalente) da reintentos y estado durable; un workflow clínico que
  se cae a mitad sin traza es un incidente, no un bug.
- **Integración con el resto del hospital**: [nextgenhealthcare/connect](https://github.com/nextgenhealthcare/connect)
  (MPL-2.0) para HL7v2 donde todavía no hay FHIR.

**Evidencia que produce:** cola de aprobación humana con quién aprobó qué y cuándo — el artefacto
que piden Singapur (responsabilidad institucional) y CFM 2.454/2026 (uso de IA en el expediente).
**Tiempo estimado:** 3–5 semanas.

---

## P3 — EMEA: anclar el agente en la especificación oficial de gematik

**Por qué este patrón existe:** la objeción de interoperabilidad en Alemania se gana con
procedencia, no con argumentos.

- **Spec**: [gematik/api-erp](https://github.com/gematik/api-erp) (Apache-2.0, e-receta) y
  [gematik/api-ePA](https://github.com/gematik/api-ePA) (Apache-2.0, historia clínica). Son de la
  **agencia nacional alemana de salud digital**, no de un tercero.
- **Cableado**: generar el cliente **desde la spec en tiempo de build** (paso de CI que descarga la
  versión fijada y corre el generador OpenAPI). **No vendorizar el archivo**: se cita la fuente, no
  se copia, y así la actualización es un bump de versión y no una migración.
- **Datos para desarrollo**: synthea + perfiles alemanes; EHDS como vía de acceso a datos reales de
  uso secundario cuando llegue el momento de validar.
- **Discurso**: *"el cliente está generado desde la spec de gematik, no desde nuestra
  interpretación"* — y el cliente lo verifica en dos minutos.

**Segunda pierna obligatoria:** no construir la urgencia sobre el AI Act. El Anexo I se movió a
**2-ago-2028** y hay una propuesta viva para sacar los dispositivos del AI Act por completo. La
pierna firme es **MDR/IVDR, que no se movió**, más el **Art. 50 vigente desde ago-2026**.

---

## P4 — LATAM: agente RNDS que produce la evidencia de CFM 2.454/2026 por construcción

**El patrón de mayor valor comercial de la KB**, porque la norma **ya está en vigor** (10-ago-2026)
y funciona como filtro de venta en Brasil.

- **Acceso y validación**: [Voa-Health/rnds](https://github.com/Voa-Health/rnds) (Apache-2.0) da
  identificadores, códigos y validación FHIR de la RNDS **y ya expone un servidor MCP**, así que el
  agente obtiene herramientas tipadas sin trabajo de integración.
- **Desarrollo sin acreditación**: el sandbox local de
  [Precisa-Saude/fhir-brasil](https://github.com/Precisa-Saude/fhir-brasil) (Apache-2.0) permite
  construir y demostrar **antes** de tener certificado ICP-Brasil y acreditación DATASUS.
- **Backend Java**: [IgMiras/rnds-br-connect](https://github.com/IgMiras/rnds-br-connect) (Apache-2.0)
  construye y valida los documentos FHIR con mapeo de terminología enchufable.
- **La parte que vende**: event log por decisión, con cada afirmación del agente anclada a un
  `Resource.id` FHIR concreto. Eso satisface los tres requisitos de CFM 2.454/2026 —clasificación
  de riesgo por sistema, auditoría continua y uso de IA documentado en el expediente— **como
  subproducto de la arquitectura**, no como un módulo de cumplimiento aparte.
- **Honestidad obligatoria con el cliente**: los cuatro repos RNDS son **comunitarios y declaran no
  estar afiliados al Ministério da Saúde ni al DATASUS**. La RNDS no publica paquete FHIR versionado,
  así que los perfiles se capturan de Simplifier. Decirlo de entrada evita el problema en auditoría.

**Tiempo estimado:** 2–4 semanas a piloto en sandbox.

---

## P5 — APAC: terminología correcta como columna vertebral

**El problema:** un agente que codifica mal no es un agente útil, y la explicabilidad es el cuello
de botella declarado de la región (solo ~30% de los pilotos llega a clínica).

- **Espina dorsal**: [healthymind-tech/Taiwan-Health-MCP](https://github.com/healthymind-tech/Taiwan-Health-MCP)
  (MIT) trae **73 herramientas** sobre ICD-10-CM/PCS, SNOMED CT, LOINC, fármacos y nutrición TFDA, y
  validación de FHIR R4 IG, construido con el SDK TypeScript oficial de MCP para SaaS de alto volumen.
- **Acceso al EHR**: [wso2/fhir-mcp-server](https://github.com/wso2/fhir-mcp-server) (Apache-2.0),
  que ya trae el flujo OAuth 2.0 completo contra Epic.
- **Plataforma donde no hay EHR comercial**: [ohcnetwork/care](https://github.com/ohcnetwork/care)
  (MIT), Digital Public Good nacido en India.
- **Cableado**: el agente registra los dos servidores MCP; toda salida codificada pasa por la
  herramienta de validación de terminología **antes** de escribirse. La validación no es opcional:
  es el paso que convierte el output en auditable.

**Entregable que mueve presupuesto:** el protocolo de validación local, no un modelo más.

---

## P6 — Agente de imagen médica

- **Framework**: [Project-MONAI/MONAI](https://github.com/Project-MONAI/MONAI) (Apache-2.0).
- **Preprocesado**: [TorchIO-project/torchio](https://github.com/TorchIO-project/torchio) (Apache-2.0)
  para volumétrico; [pydicom/pydicom](https://github.com/pydicom/pydicom) (MIT con excepciones) para I/O DICOM.
- **Agente de razonamiento**: [bowang-lab/MedRAX](https://github.com/bowang-lab/MedRAX) (Apache-2.0,
  ICML 2025) razona sobre radiografía de tórax sin entrenamiento adicional.
- **Archivo/PACS**: [dcm4che/dcm4chee-arc-light](https://github.com/dcm4che/dcm4chee-arc-light)
  (MPL-1.1, declarada en README) como fuente de estudios.
- ⛔ **No usar `Stanford-AIMI/CheXagent`**: es **CC-BY-NC-ND 4.0** (NonCommercial + NoDerivatives),
  verificado por bytes. Tres ciclos de esta KB lo recomendaron como Apache-2.0. Inutilizable en
  trabajo de cliente.

---

## P7 — Investigación biomédica y razonamiento terapéutico

- **Agente generalista**: [snap-stanford/Biomni](https://github.com/snap-stanford/Biomni)
  (Apache-2.0, 4099★) — el agente biomédico open source con más tracción real.
- **Herramientas**: [mims-harvard/ToolUniverse](https://github.com/mims-harvard/ToolUniverse)
  (Apache-2.0) como capa de herramientas; [mims-harvard/TxAgent](https://github.com/mims-harvard/TxAgent)
  (MIT) para razonamiento terapéutico sobre ella.
- **Corpus auditado por clínicos**: [EPFLiGHT/FullyOpenMeditron](https://github.com/EPFLiGHT/FullyOpenMeditron)
  (Apache-2.0) para evaluación abierta de respuesta clínica.
- ⛔ `EPFLiGHT/Meditron` **no tiene archivo de licencia**, y el slug histórico `epfl-llm/meditron`
  **no existe**. Usar FullyOpenMeditron, que sí está verificado.

---

## P8 — Puerta de CI de higiene de licencias (y entregable de cliente)

Este patrón existe porque esta KB ya cometió el error: recomendó durante tres ciclos un repo sin
licencia como MIT, y uno NonCommercial como Apache-2.0. El gate hace que no vuelva a pasar, y
**el informe que produce es exactamente el artefacto de procedencia que un hospital brasileño
necesita para su registro de riesgo bajo CFM 2.454/2026**: se cobra dos veces el mismo trabajo.

```bash
#!/usr/bin/env bash
# licence-gate.sh — verifica procedencia de licencia por BYTES, no por metadato.
# Reglas aprendidas: (1) las rutas raw son CASE-SENSITIVE; (2) la ausencia solo está
# "medida" si un archivo de control responde 200; (3) github.com/<slug>/blob/... es
# ciego detras de un proxy (403/404 siempre) — usar SIEMPRE raw.githubusercontent.com;
# (4) la existencia se decide con git ls-remote, nunca con search/repositories.
set -uo pipefail
for slug in "$@"; do
  refs=$(git ls-remote --heads "https://github.com/$slug" 2>/dev/null | wc -l)
  if [ "$refs" -eq 0 ]; then echo "DEAD      $slug"; continue; fi
  found=""
  for br in HEAD main master; do
    for n in LICENSE LICENSE.md LICENSE.txt license licence COPYING; do
      read -r code bytes < <(curl -s -o /dev/null \
        -w '%{http_code} %{size_download}' "https://raw.githubusercontent.com/$slug/$br/$n")
      [ "$code" = "200" ] && { found="$br/$n:$bytes"; break 2; }
    done
  done
  if [ -n "$found" ]; then
    echo "OK        $slug  $found"
  else
    ctrl=$(curl -s -o /dev/null -w '%{http_code}' \
      "https://raw.githubusercontent.com/$slug/HEAD/README.md")
    [ "$ctrl" = "200" ] && echo "NO-LICENCE $slug (control README=200)" \
                        || echo "UNMEASURED $slug (sin control: no concluir nada)"
  fi
done
```

**Bandas de bytes para interpretar el resultado** (ligeramente por encima = preámbulo de copyright,
benigno; muy por encima = licencia compuesta, leerla; muy por debajo = **puntero** a una licencia,
no la licencia):

| Licencia | Bytes canónicos | Visto en este pase |
|----------|-----------------|---------------------|
| MIT | ~1050–1100 | 1063 PyHealth · 1065 medspacy · 1073 HealthAgentBench · 1162 fhir-server (preámbulo MS) |
| Apache-2.0 | ~11347 | 11357 MONAI/synthea/openmed · 11342 gematik · **9765 medplum y 10714 ajhcs = apéndice recortado, leídos y benignos** |
| BSD-3-Clause | ~1500 | 1485 edsnlp |
| MPL-2.0 | ~16725 | 16727 OpenELIS (exacto) · 16967 Mirth (+preámbulo vendor) · 18199 OpenMRS (+disclaimer sanitario) |
| GPL-3.0 | ~35000 | 35147 OpenEMR |
| AGPL-3.0 | ~34500 | 34523 open-health-sync |
| EUPL-1.2 | ~13700 | 13733 gematik/E-Rezept-App-Android |

**Tres categorías de fila que hay que distinguir** (esta KB confundió las tres):

1. **Licencia verificada** — archivo presente, bytes en banda. Vendorizable.
2. **Declarada pero no archivada** — el README o un badge dicen la licencia y **no hay archivo**
   (aquí: `dcm4che/dcm4chee-arc-light` MPL-1.1, `frappe/health` GPL-3.0). Ni segura ni inutilizable:
   leer y prototipar sí, vendorizar al entregable no, y pedir el fix de una línea upstream.
3. **Sin licencia** — ni archivo ni declaración (aquí: `mitmedialab/MDAgents`,
   `EPFLiGHT/Meditron`, `gersteinlab/MedAgents`, `OHDSI/CommonDataModel`). El default legal es
   *todos los derechos reservados*. **Nunca al entregable.**

---

## P9 — El patrón de la segunda pierna regulatoria

No es un patrón técnico, es una regla de propuesta, y está aquí porque esta familia de KBs ya
perdió una recomendación por ignorarla.

**Regla:** si la urgencia de una propuesta descansa en una fecha regulatoria, necesita una segunda
pierna que no dependa de esa fecha. Las fechas se mueven: el AI Act desplazó el Anexo III a
2-dic-2027 y el Anexo I a 2-ago-2028, y hay una propuesta viva para sacar los dispositivos médicos
del AI Act por completo.

| Región | Pierna frágil (se mueve) | Pierna firme (no se movió) |
|--------|--------------------------|-----------------------------|
| EMEA | Anexo I del AI Act, 2-ago-2028 | **MDR/IVDR** + **Art. 50 vigente desde ago-2026** |
| North America | Lo que la FDA publique tras el discussion paper | **HIPAA** + certificación **ONC** + deberes profesionales |
| APAC | Proyecto de ley de IA en India; plazos de implementación | **DPDP Act** (vigente), **alto riesgo en Vietnam** (vigente) |
| LATAM | **PL 2338/2023** (en trámite, estado contradictorio) | **CFM 2.454/2026, en vigor desde 10-ago-2026** |

En LATAM la pierna firme es además la más fuerte de las cuatro regiones: es la única norma ya
exigible que pide artefactos concretos. Ahí la propuesta no necesita apoyarse en un calendario.

---

## P10 — Agente de autorización previa sobre la especificación Da Vinci

**Cuándo.** Cliente pagador (o proveedor que negocia con pagadores) en EE. UU. con la fecha de
CMS-0057-F encima: **API de autorización previa operativa el 1 de enero de 2027**.

**La disciplina de la segunda pierna, aplicada antes de perderla (ver P9).** La API es
**obligatoria**; la guía Da Vinci PAS es **recomendada** (CMS lista STU 2.0.1 y 2.1.0). Nunca
decirle al cliente «la ley exige Da Vinci»: lo verifica y se cae la credibilidad del resto de
la propuesta. Lo correcto, y además más fuerte: *«la ley exige exponer una API en una fecha; la
única implementación de referencia permisiva que existe es Apache-2.0 y es la que el mercado va
a interoperar»*.

**Piezas, todas Apache-2.0 verificadas por bytes:**

| Pieza | Repo | Papel |
|-------|------|-------|
| Descubrimiento | [HL7-DaVinci/CRD](https://github.com/HL7-DaVinci/CRD) | Decide, en el momento de la orden, si el servicio requiere autorización |
| Documentación | [HL7-DaVinci/dtr](https://github.com/HL7-DaVinci/dtr) | Rellena desde el EHR la documentación que el pagador exige |
| Envío | [HL7-DaVinci/prior-auth](https://github.com/HL7-DaVinci/prior-auth) | Implementación de referencia de PAS |
| Reglas | [cqframework/clinical-reasoning](https://github.com/cqframework/clinical-reasoning) | Motor CQL: **aquí vive el juicio y aquí está el margen** |
| Enganche | [cds-hooks/docs](https://github.com/cds-hooks/docs) | Punto de inserción del agente en el flujo clínico |
| Banco de pruebas | [HL7-DaVinci/test-ehr](https://github.com/HL7-DaVinci/test-ehr) | EHR de pruebas para el ciclo completo |
| Datos | [synthetichealth/synthea](https://github.com/synthetichealth/synthea) | Historiales sintéticos: cero PHI en desarrollo y demo |

**Montaje.**

1. `synthea` genera la cohorte → se carga en `medplum` o HAPI con
   [microsoft/fhir-loader](https://github.com/microsoft/fhir-loader) (MIT).
2. `test-ehr` + `CRD` responden al *hook* `order-sign`: ¿requiere autorización?
3. `dtr` resuelve el cuestionario; **las reglas se escriben en CQL**, no en el prompt.
4. El agente redacta y arma el paquete; `prior-auth` lo envía como PAS.
5. **Una persona aprueba todo lo que tenga consecuencia económica.** No es prudencia
   decorativa: es lo que los análisis de 2026 describen como la única configuración en
   producción, y lo que la obligación de motivar la denegación exige poder justificar.

**El entregable con margen es la biblioteca CQL.** El parser X12 es gratis y el conjunto CPT no
es de nadie que participe en el proyecto; la **regla** sí es del cliente, y es versionable,
auditable y reutilizable entre líneas de negocio. Facturar ahí.

**Lo que este patrón NO debe prometer:** una plataforma de ciclo de ingresos «todo open
source». Su salida se expresa en CPT, propietario de la AMA. Ver P11.

---

## P11 — Puerta de conjuntos de códigos: la licencia del código no es la del contenido

**Extiende P8 con una cuarta categoría.** P8 clasificaba repos en verificada /
declarada-pero-no-depositada / sin licencia. Falta la categoría que más caro sale:
**código permisivo con contenido encumbrado**.

El caso que lo motiva: `IHTSDO/snowstorm` es Apache-2.0 (9939 B verificados) y sirve SNOMED CT,
que exige **Licencia de Afiliado una por país**, gratis en los 54 Miembros y **con cuotas por
banda de renta del Banco Mundial fuera**. La puerta P8 lo aprobaría sin pestañear y el problema
aparecería en la auditoría del cliente.

**Matriz que debe acompañar a todo entregable sanitario:**

| Artefacto | Licencia del CÓDIGO | Licencia del CONTENIDO | Acción en el proyecto |
|-----------|--------------------|------------------------|----------------------|
| ICD-10-CM (`icd10-cm`, `simple_icd_10_CM`) | MIT | **Dominio público** | Libre. Poner aquí los componentes abiertos. |
| CPT | — | **AMA, cuota por usuario** | Registrar el identificador de licencia del cliente. Nunca redistribuir el conjunto. |
| SNOMED CT (`snowstorm`, `snow-owl`) | Apache-2.0 | **Afiliado, por país** | Una licencia por territorio del despliegue. Es partida de coste. |
| LOINC | — | Gratis con registro | Registrar y seguir. |
| X12 (`pyx12`, `stupidedi`, `EDI.Net`) | BSD-3 / MIT | Estructura libre | Adoptar, no reescribir. |

**Regla de CI, añadida a `licence-gate.sh`:** si una ruta de código puede **emitir un código
CPT** y no existe un identificador de licencia AMA registrado en el manifiesto del proyecto,
**el build falla**. Es la única comprobación de esta KB que protege al cliente de una
reclamación de copyright en lugar de protegerlo de un problema de licencia de software.

Y la verificación que este pase añade al método, barata y ya validada 8 de 8:
**`NOASSERTION` en GitHub no significa nada.** Abrir el fichero. `pyx12`, `imsweb/x12-parser`,
`bryand1/icd10-cm` y `crs4/hl7apy` son todas permisivas genuinas y GitHub no lo dice.

---

## P12 — Vigilar la frontera de la especificación (cómo ver venir el próximo hueco)

**El patrón que generaliza el hallazgo del pase.** El open source permisivo no aparece donde
hay demanda; aparece donde hay una **especificación compartida**. Y la frontera entre «juicio»
y «formato» **se mueve por acción regulatoria**, con un adelanto observable.

**Secuencia observada en la autorización previa:**

1. Un regulador declara una obligación (CMS-0057-F, enero de 2024).
2. Un organismo de estándares publica la guía de implementación (Da Vinci CRD/DTR/PAS).
3. **Aparecen implementaciones de referencia permisivas** — y aquí está la señal temprana:
   suben los **forks** antes que las estrellas. `test-ehr` tiene 8★ y 11 forks; `CRD` 45★ y 24.
4. El mandato entra en vigor (2027-01-01) y la capa ya es *commodity*.
5. El margen se desplaza a la capa de juicio inmediatamente superior.

**Qué vigilar, en orden de valor informativo:**

- Calendario de *ballots* de guías de implementación de HL7 y reglas propuestas de CMS. Dan
  entre uno y dos ciclos de ventaja sobre GitHub.
- **La razón estrellas/forks** de los repos del organismo de estándares. Una razón que baja
  hacia 1 indica adopción real en curso.
- Qué tareas de juicio están recibiendo una representación computable. **CQL es el vehículo**:
  cuando una regla de necesidad médica se puede escribir en CQL, deja de ser defendible como
  propiedad intelectual y pasa a ser infraestructura.

**Dos pruebas baratas de autenticidad, ambas gratis en una llamada a `search/repositories`:**

| Firma | Qué indica |
|-------|-----------|
| Una métrica sube mientras `pushed_at` no se mueve | Número inventado (regla del ciclo 5; así se detectó que MDAgents «crecía» de 2,1k a 2,5k★ sin push desde 2024) |
| Razón estrellas/forks por encima de ~50 | Atención sin uso. 149★/1f en una plantilla de 16 días es el caso límite, y es **el único repo** que pasa el filtro de agentes nuevos del sector |

**Predicción falsable para los próximos pases de esta KB**, en el espíritu de la que dejó el
pase financiero: *si* durante 2027 aparece una implementación de referencia permisiva para
**codificación clínica automatizada**, aparecerá **después** de que un regulador o un organismo
de estándares publique una representación computable del criterio de codificación —y **no**
antes, por mucha demanda de mercado que haya. Si aparece antes, esta tesis está mal y hay que
revisarla aquí.

---

## Pase 2026-11-25 — patrones P13 a P16

### P13 · Triaje y segmentación en imagen con la frontera de licencia en el límite HTTP

**Para qué:** un servicio radiológico que quiere pre-segmentación o priorización de estudios
sobre su PACS. Es el hueco mejor colocado del sector: substrato permisivo enorme, 1 230
precedentes 510(k) en radiología y sólo 7-9 repos agénticos encima.

**Receta, con la decisión de licencia incorporada:**

1. **Archivo DICOM — proceso separado, siempre.** [Orthanc](https://github.com/jodogne/OrthancMirror)
   (**GPL-3.0**, 35148 B) como contenedor propio, o el PACS que el cliente ya tenga. Se alcanza
   **exclusivamente por DICOMweb (QIDO-RS / WADO-RS / STOW-RS)**. Nada del producto se enlaza
   contra él, nada lo importa: es un servicio remoto que habla HTTP. Así el GPL-3 **no alcanza**
   al código entregable.
2. **Ingesta y normalización.** [pydicom](https://github.com/pydicom/pydicom) (MIT salvo
   porciones) para leer, y [dcmqi](https://github.com/QIICR/dcmqi) (BSD-3) para convertir la
   salida del modelo en objetos DICOM SEG válidos. Este segundo paso es el que hace que el
   resultado **vuelva al PACS y lo vea el radiólogo en su visor de siempre**, en lugar de morir
   en un panel aparte. Es la diferencia entre un piloto y un servicio.
3. **Inferencia.** [TotalSegmentator](https://github.com/wasserth/TotalSegmentator) (Apache-2.0)
   si las ~120 estructuras cubren el caso —cubren la mayoría de los casos de volumetría—, y
   [nnU-Net](https://github.com/MIC-DKFZ/nnUNet) (Apache-2.0) cuando hay que entrenar sobre
   datos del cliente. Empaquetado con
   [monai-deploy-app-sdk](https://github.com/Project-MONAI/monai-deploy-app-sdk) (Apache-2.0).
4. **Revisión humana.** [OHIF/Viewers](https://github.com/OHIF/Viewers) (MIT) empotrado, con
   [MONAILabel](https://github.com/Project-MONAI/MONAILabel) para que el radiólogo **corrija** la
   segmentación y la corrección vuelva como dato de entrenamiento.
5. **La capa agéntica, que es lo que no existe y por tanto lo vendible:** orquestar
   priorización de la lista de trabajo, comparación con estudios previos del mismo paciente y
   redacción del borrador estructurado. Sobre MCP, en la línea de
   [ChristianHinge/dicom-mcp](https://github.com/ChristianHinge/dicom-mcp) (MIT).

**Reglas de CI que hacen el patrón auditable:**
- Si el manifiesto de dependencias **enlaza** Orthanc o cualquier artefacto GPL-3, **el build
  falla**. Orthanc sólo puede aparecer como imagen de contenedor separada.
- Si un fichero de `dcm4che` aparece **modificado** en el árbol, el build falla (MPL obliga a
  publicar el fichero modificado).
- `fo-dicom` **no entra** mientras no haya fichero de licencia localizable.
- Toda salida de modelo debe pasar por `dcmqi` y validar como DICOM SEG antes de escribirse.

**Lo que no hay que prometer:** que el resultado es un dispositivo aprobado. MONAI, nnU-Net y
TotalSegmentator son **grado investigación y sin autorización regulatoria**. El entregable
honesto es *software de apoyo con validación local documentada*, y si el cliente quiere
indicación clínica, la conversación es 510(k) —donde, eso sí, hay 1 212 precedentes.

### P14 · Scribe ambiental autoalojado con coste conocido

**Para qué:** documentación clínica sin enviar la conversación del paciente a un tercero —el
requisito que aparece en cuanto hay comité de privacidad.

**Receta:** [Berta](https://github.com/phairlab/berta-ai-scribe) (**Apache-2.0**) como esqueleto,
porque ya abstrae el backend de voz (WhisperX, Whisper, Parakeet-MLX, Amazon Transcribe) y el
motor de LLM (Ollama, vLLM, LM Studio). Transcripción local, generación local, y la plantilla de
nota como artefacto versionado del cliente. [OpenScribe](https://github.com/Pl4tt/OpenScribe)
(MIT) como segunda referencia de implementación.

**La abstracción de backend es el entregable con margen**, no el prompt: permite empezar con
Whisper local y cambiar a un servicio gestionado (o al revés) sin tocar el flujo clínico, que es
justo el requisito de arquitectura que Singapur impone por la vía de la responsabilidad
institucional y Corea del Sur por la de la supervisión humana.

**Referencia de coste para el caso de negocio:** los autores de Berta publican **< 30 USD por
médico y mes** de coste operativo, sesión media de 7,6 minutos y 42 % de usuarios
personalizando plantilla. ⚠️ Cifras de los autores (artículo aceptado en JMIR Med Inform): sirven
para encuadrar un build-vs-buy, no para garantizar un número en contrato.

**Exclusión explícita:** [FreeScribe](https://github.com/ClinicianFOCUS/FreeScribe) es
**AGPL-3.0** (confirmado: el fichero dice *GNU AFFERO*, 34522 B). En un SaaS multi-inquilino el
AGPL obliga a ofrecer el fuente a los usuarios del servicio. **No entra en un entregable cerrado**,
y conviene decirlo antes de que alguien lo añada por parecerse a los demás.

### P15 · Vigilancia y analítica de salud pública sobre DHIS2

**Para qué:** ministerios de salud y programas regionales en LATAM y APAC — el comprador
institucional que el patrón «Odoo + IA» prometía y no podía cumplir.

**Receta:** [dhis2/dhis2-core](https://github.com/dhis2/dhis2-core) (**BSD-3-Clause**) como
sistema de registro, que el cliente muy probablemente **ya tiene** (más de 80 ministerios de
salud). Se extiende por su API de aplicaciones **sin bifurcar el núcleo**;
[dhis2-android-capture-app](https://github.com/dhis2/dhis2-android-capture-app) para captura sin
conexión en campo. Encima, la capa agéntica: detección de anomalías en series de notificación,
conciliación de datos de calidad dudosa y resumen narrativo por distrito.

**Por qué el encaje de licencia es el mejor de la sanidad abierta:** BSD-3 **no obliga a liberar**
el módulo que se construye encima. Plataforma permisiva + comprador institucional + capa de IA
sin cubrir, las tres cosas a la vez. Y la razón ★/forks de 0,88 confirma que se despliega.

**Para historia clínica individual, no usar DHIS2:** es agregación y seguimiento de programas.
Lo clínico es [Bahmni](https://github.com/Bahmni/openmrs-module-bahmniapps) (MPL-2.0, razón
0,48) o [medplum](https://github.com/medplum/medplum) (Apache-2.0, 1 034 forks).

### P16 · Puerta de licencia extendida: la quinta categoría

El ciclo 6 dejó la puerta P8/P11 con cuatro categorías (permisiva genuina · `NOASSERTION` que
hay que abrir · copyleft · código permisivo con contenido encumbrado). Este pase añade la que
faltaba y que se cobró cuatro clasificaciones erróneas de cuatro intentos:

| Categoría | Prueba | Veredicto |
|---|---|---|
| Permisiva genuina | Fichero abierto: MIT/Apache/BSD íntegro | Entra |
| `NOASSERTION` en metadato | **Abrir el fichero**; 4 de 4 eran algo distinto de lo que el metadato sugería | Depende del fichero |
| Copyleft fuerte (GPL/AGPL) | Texto del fichero | Sólo como proceso separado; **AGPL ni eso en SaaS** |
| Permisiva con contenido encumbrado | ¿La salida emite CPT, SNOMED CT fuera de país Miembro? | El cliente licencia el contenido |
| **NUEVA · licencia propia «estilo X»** | ¿El fichero es el texto estándar o un acuerdo redactado ad hoc? | **Revisión legal antes de incorporar.** Caso medido: `Slicer/Slicer`, «BSD style» pero es el *Contribution and Software License Agreement v1.0* del Brigham and Women's Hospital, 10514 B de condiciones propias |

Y la sexta situación, que no es categoría sino ausencia: **ningún fichero de licencia encontrado**
tras probar 9 variantes de nombre (`fo-dicom`, y el `NHSDigital/...-FHIR-SCR-IPS` del ciclo 6).
No es permisivo por defecto: es «todos los derechos reservados». No entra.

### Predicción falsable del ciclo 6 — estado al 2026-11-25: **sin refutar y a 37 días de la prueba**

El ciclo 6 registró en P12 que una tarea de juicio recibe oferta open source permisiva **después**
de que un regulador publique su representación computable, y nunca antes. El caso de prueba era
CMS-0057-F. Hoy queda **menos de mes y medio** para su fecha de cumplimiento (1-ene-2027) y el
estado es: los repos de `org:HL7-DaVinci` siguen vivos y **exactamente igual de medidos**
(`prior-auth` 38★/24f, idéntico al 22-nov), `cqframework/clinical-reasoning` idéntico (52★/46f),
y **ningún tracker público de preparación de pagadores** ha aparecido. La predicción no se ha
refutado. Dos precisiones nuevas que cambian el alcance de cualquier propuesta:

- **La API de autorización previa excluye los medicamentos.** Cubre artículos y servicios
  médicos. Un agente que prometa «autorización previa» incluyendo farmacia **está fuera del
  alcance de la norma** y hay que decirlo en la primera reunión.
- La API debe comunicar **aprobación, denegación con motivo específico, o petición de más
  información**: tres salidas, no dos. El «motivo específico» es la que obliga a trazabilidad y
  por tanto la que justifica la biblioteca CQL como entregable.

---

## Pase 2026-11-25 (c8) — patrones P17 a P20

### P17 · Nodo de uso secundario «a prueba de acto de ejecución» (la apuesta de modelo, cubierta)

**Para qué:** un hospital, una red o un ministerio europeo que tiene que estar listo para el
EHDS sin saber todavía qué modelo de datos exigirá su Estado miembro (**2027-03-26** designación
de autoridad de acceso, **2029-03-26** uso secundario). También sirve tal cual para un pagador o
una farmacéutica que quiera evidencia de mundo real.

**La idea que lo hace vendible:** no se promete acertar el modelo. Se promete una arquitectura
donde **cambiar de modelo cuesta una capa, no el sistema**.

**Receta concreta:**

1. **Levantar el nodo.** [OHDSI/Broadsea](https://github.com/OHDSI/Broadsea) (Apache-2.0) —
   `docker compose` con Atlas + WebAPI + HADES + base de datos con el CDM. No montar las piezas
   a mano: Broadsea es el artefacto que la comunidad mantiene y forkea (94★/81f).
2. **Construir contra la pierna firme, sin datos reales.**
   [synthea](https://github.com/synthetichealth/synthea) → [OHDSI/ETL-Synthea](https://github.com/OHDSI/ETL-Synthea)
   (Apache-2.0). Todo el desarrollo y la demo salen de aquí; el dato real entra al final y una vez.
3. **Diseñar el ETL como entregable, no como script.**
   [OHDSI/WhiteRabbit](https://github.com/OHDSI/WhiteRabbit) (Apache-2.0, 11346 B) escanea el
   origen y su módulo **Rabbit-in-a-Hat** produce el **documento de diseño** de ETL. Ese documento
   es lo que el cliente audita, y es lo que sobrevive a un cambio de modelo.
4. **El mapeo terminológico, aislado y versionado.**
   [OHDSI/Usagi](https://github.com/OHDSI/Usagi) para mapear códigos locales a conceptos estándar.
   **Esta capa va en su propio repositorio del cliente, con revisión en PR** — es el activo (P19).
5. **La puerta de calidad es el entregable facturable.**
   [OHDSI/DataQualityDashboard](https://github.com/OHDSI/DataQualityDashboard) (Apache-2.0, en
   `DESCRIPTION`) + [OHDSI/Achilles](https://github.com/OHDSI/Achilles). **Regla de CI: un nodo no
   se declara entregado sin informe DQD verde y caracterización Achilles adjunta.** Esto convierte
   «hemos convertido la base» en un hecho verificable, que es lo que una autoridad de acceso pedirá.
6. **Cohortes como código, no como clics.** [OHDSI/Capr](https://github.com/OHDSI/Capr)
   (Apache-2.0) define cohortes en R versionable; [OHDSI/CirceR](https://github.com/OHDSI/CirceR)
   las traduce. Un agente **genera un borrador de Capr y abre un PR** — nunca ejecuta la cohorte
   contra producción por su cuenta.
7. **Estudios en red:** [OHDSI/Strategus](https://github.com/OHDSI/Strategus) (razón 0,81) como
   orquestador. El agente **invoca** Strategus; no reimplementa la ejecución de estudios.
8. **La capa agéntica, donde está el hueco.**
   [OHNLP/omop_mcp](https://github.com/OHNLP/omop_mcp) (Apache-2.0) para dar acceso tipado al CDM
   por MCP, y [OHDSI/Criteria2Query](https://github.com/OHDSI/Criteria2Query) (Apache-2.0) como
   precedente oficial de «texto libre → cohorte». `omop agent stars:>=5` devuelve **2**: aquí se
   construye, no se compra.
9. **El borde se queda en FHIR.** El dato de origen llega por FHIR (medplum/HAPI, ver P10); OMOP
   es el modelo de **análisis**. La traducción FHIR→OMOP es la capa que se sustituye si el acto de
   ejecución nombra otro modelo. **Es el patrón «MT564 en el borde, seev.031 en el dominio» del
   pase financiero.**

**Qué NO prometer:** que el nodo «cumple el EHDS». A noviembre de 2026 el reglamento no nombra
modelo de datos y los actos de ejecución vencen el 2027-03-26. Se promete **estar listo para
cumplir con coste de cambio acotado**, y eso sí se demuestra con la arquitectura.

### P18 · Puerta de licencia consciente del lenguaje (regla de CI, reutilizable en las 12 industrias)

**El problema, medido:** GitHub reporta **`NONE`** para `OHDSI/CommonDataModel` (1 103★),
`PatientLevelPrediction`, `DataQualityDashboard`, `Achilles`, `CohortMethod`, `DatabaseConnector`,
`FeatureExtraction`, `ETL-Synthea`, `Strategus` y `CirceR`. **Los diez son Apache License 2.0**,
declarada en el `DESCRIPTION` de R. Una puerta que sólo mire `LICENSE` **descarta el substrato de
dato sanitario con más despliegue medido del mundo** por «sin licencia».

**La puerta, en orden:**

| Paso | Dónde mirar | Señal |
|---|---|---|
| 1 | `git ls-remote` | **Existe o no existe.** Árbitro único, en ambas direcciones |
| 2 | `LICENSE`, `LICENSE.md`, `.txt`, `LICENCE`, `COPYING`, `LICENSE-MIT`, `License`, `license.md`, `LICENSE.rst` (rutas **sensibles a mayúsculas**) | Licencia por fichero |
| 3 | **`DESCRIPTION`** (R) → `pyproject.toml`/`setup.py`/`setup.cfg` (Python) → `pom.xml` (Java/Maven) → `package.json` (Node) → `Cargo.toml` (Rust) | **El paso que faltaba.** Campo `License:` |
| 4 | `README` | Declaración débil: utilizable con criterio, **no** equivalente a fichero (caso `OHDSI/Usagi`) |
| 5 | Nada de lo anterior | **No entra.** Caso `OHDSI/Athena`: ni `LICENSE`, ni `DESCRIPTION`, ni bloque `<licenses>` en `pom.xml` |

**Reglas de CI derivadas:**
- Si una dependencia no supera los pasos 2-3, **el build falla**; el paso 4 requiere aprobación
  humana registrada.
- **`NOASSERTION` nunca es motivo de rechazo automático**: obliga a abrir el fichero. Racha
  histórica de esta KB: **10 de 10** resolvieron a permisiva genuina — **6 abiertos en este pase**
  (`gatk` Apache-2.0, `samtools` y `htslib` MIT/Expat, `galaxy` MIT, `hap.py` BSD+MIT, `omop_mcp`
  Apache-2.0) sobre los 4 que acumulaban los ciclos anteriores (`pydicom` entre ellos).
- **Bandas de bytes útiles** (acumuladas): Apache-2.0 íntegra **11325-11358 B**; Apache-2.0 sin
  apéndice **9765-10966 B**; MIT **1069-1078 B**; Unlicense **1210 B**; BSD-3 **1491 B**;
  MIT de Galaxy 1590 B; MPL-2.0 16725-16727 B (18072-18199 con descargo de OpenMRS);
  AGPL-3.0 **34522 B**. Una banda **orienta**; el texto decide.

### P19 · El mapeo terminológico como producto (LATAM, y es el margen del plano)

**El hecho, medido por dos vías independientes:** OHDSI Brasil (CIDACS) nombra la **«escasez de
vocabularios adecuados para el contexto brasileño»** como su principal dificultad; y el ciclo 7
de esta KB midió que **Brasil, México y Colombia no aparecen como Miembros de SNOMED CT**
(Argentina, Chile y Uruguay sí). Mismo problema, dos fuentes, dos ciclos.

**Por qué es oportunidad y no obstáculo:** la **herramienta es Apache-2.0 y gratis**
([Usagi](https://github.com/OHDSI/Usagi), [WhiteRabbit](https://github.com/OHDSI/WhiteRabbit),
[Perseus](https://github.com/OHDSI/Perseus)); **el contenido mapeado no existe**. Y el contenido
mapeado es, por naturaleza, **específico del país y del sistema de origen** — no lo puede
publicar un vendedor global, y no caduca cuando cambia el modelo de datos.

**Receta:**
1. Determinar **primero** la situación de licencia de contenido del país: ¿Miembro de SNOMED CT?
   ¿usa CID-10 (pt-BR) o ICD-10? ¿tablas propias del sistema público (SUS, SIGSS…)?
   **Esto es una partida de coste del proyecto y va en la propuesta, no en el descubrimiento.**
2. Mapear con Usagi contra los vocabularios que el cliente **sí** puede usar; ICD-10-CM y LOINC
   abaratan el camino (dominio público y gratis con registro, respectivamente).
3. Entregar el mapeo como **repositorio del cliente**: versionado, con revisión en PR y conjunto
   de pruebas. **Lo posee, lo audita y lo mantiene él.**
4. Una regla de CI: si el mapeo emite un concepto de un vocabulario cuya licencia no consta en el
   manifiesto del proyecto, **el build falla** (extensión de P11 al plano de investigación).

**Estructuralmente idéntico a la biblioteca CQL del ciclo 6:** el software es abierto y
reemplazable; **el artefacto de conocimiento específico del cliente es el que tiene margen**. Y
cierra el hueco (c) por el lado útil: el NLP clínico en español y el vocabulario OMOP en español
son el mismo trabajo con dos nombres.

### P20 · Genómica clínica con oráculo y cinco años de plazo

**Para qué:** laboratorios, hospitales con oncología de precisión y biobancos. **El plazo:** el
EHDS aplaza dato genético y de ensayos a **2031-03-26** — **1 582 días**. Es el plano con más
margen del sector y el substrato ya está construido.

**Receta:**
1. **Motor:** [nextflow-io/nextflow](https://github.com/nextflow-io/nextflow) (Apache-2.0,
   3 535★). No escribir orquestación propia.
2. **Pipeline:** [nf-core/sarek](https://github.com/nf-core/sarek) (MIT, razón **1,11**) para
   variantes germinales y somáticas. Debajo: [gatk](https://github.com/broadinstitute/gatk)
   (Apache-2.0), [samtools](https://github.com/samtools/samtools) y
   [htslib](https://github.com/samtools/htslib) (MIT/Expat — ⚠️ excepción acotada en `cram/`).
3. **EL ORÁCULO, Y ES EL CORAZÓN DEL PATRÓN:** [Illumina/hap.py](https://github.com/Illumina/hap.py)
   (BSD+MIT) contra *truth sets* públicos de Genome in a Bottle. Da **precisión y sensibilidad
   numéricas** por clase de variante. **El entregable no es «montamos el pipeline»: es el
   benchmark diferencial frente al proceso actual del cliente, con números.** Misma estructura
   que QuantLib/ORE en el pase financiero.
4. **Interpretación clínica:** [sigven/pcgr](https://github.com/sigven/pcgr) (MIT) genera informe
   accionable en cáncer. **Aquí termina lo automático**: el informe lo firma una persona.
5. **Interoperabilidad y federación:** [ga4gh/vrs](https://github.com/ga4gh/vrs) (Apache-2.0) para
   representar variantes de forma estable y
   [ga4gh-beacon/beacon-v2](https://github.com/ga4gh-beacon/beacon-v2) (CC0-1.0) para
   descubrimiento federado **sin mover el dato** — que es exactamente la forma que el EHDS
   favorece. Construir el borde en Beacon desde el principio es la apuesta de menor riesgo.
6. **Escala poblacional:** [hail-is/hail](https://github.com/hail-is/hail) (MIT) si hay cohortes
   grandes. **Interfaz para no programadores:** [galaxy](https://github.com/galaxyproject/galaxy)
   (MIT, razón 1,59).

**Dónde va el agente:** en la interpretación y el informe —resumir evidencia, redactar borrador,
señalar discrepancias con la guía— **nunca en la llamada de variantes**, que es determinista,
está benchmarkeada y no mejora con un LLM. Confundir las dos capas es el error que el oráculo
sirve para hacer evidente.

---

## Pase 2026-11-25 (c9) — patrones P21 a P24

### P21 · Automatización de sumisión regulatoria con el juez ya escrito

**El hueco:** 176 repos permisivos de substrato (pharmaverse 86 + atorus-research 48 +
cdisc-org 42) y **2 repos** en `ADaM automation LLM`. El juez existe y es MIT; la capa que
produce y corrige el entregable, no.

**Las piezas, todas verificadas por bytes:**

| Rol | Repo | Licencia |
|---|---|---|
| Juez / oráculo | [cdisc-org/cdisc-rules-engine](https://github.com/cdisc-org/cdisc-rules-engine) `v1.0.0` | MIT |
| Clave de respuestas | [cdisc-org/cdisc-open-rules](https://github.com/cdisc-org/cdisc-open-rules) | MIT |
| ODM → SDTM | [pharmaverse/sdtm.oak](https://github.com/pharmaverse/sdtm.oak) | Apache-2.0 |
| SDTM → ADaM | [pharmaverse/admiral](https://github.com/pharmaverse/admiral) | Apache-2.0 |
| Especificación legible por máquina | [atorus-research/metacore](https://github.com/atorus-research/metacore) | MIT (`DESCRIPTION`) |
| Escritura conforme XPT / Dataset-JSON | [atorus-research/xportr](https://github.com/atorus-research/xportr) · [atorus-research/datasetjson](https://github.com/atorus-research/datasetjson) | MIT · Apache-2.0 |
| Tablas de seguridad FDA | [pharmaverse/cardinal](https://github.com/pharmaverse/cardinal) | Apache-2.0 |
| Traza de ejecución | [pharmaverse/logrx](https://github.com/pharmaverse/logrx) | MIT (`DESCRIPTION`) |
| Datos de prueba sin PHI | [pharmaverse/pharmaversesdtm](https://github.com/pharmaverse/pharmaversesdtm) · [pharmaverse/pharmaverseadam](https://github.com/pharmaverse/pharmaverseadam) | Apache-2.0 |

**El cableado, y el orden importa:**

1. `metacore` carga la especificación del estudio como metadatos, no como Word.
2. `sdtm.oak` mapea el extracto ODM del EDC del cliente a SDTM. **No se forkea el EDC** (ver P23).
3. `admiral` deriva ADaM.
4. **El agente entra aquí y sólo aquí:** propone los mapeos y las derivaciones que faltan.
5. `cdisc-rules-engine` ejecuta las reglas de `cdisc-open-rules` sobre la salida. **El agente no
   se autoevalúa: lo evalúa el motor del regulador.** Cada hallazgo vuelve al paso 4 como tarea.
6. `xportr` / `datasetjson` escriben el entregable; `logrx` deja la traza.
7. Criterio de parada: **cero hallazgos del motor**, no «el LLM dice que está bien».

**Por qué este patrón se vende:** el cliente no tiene que creerse al agente. El criterio de
aceptación es un ejecutable MIT que publica el propio custodio del estándar, y corre sobre
`pharmaversesdtm` (datos de prueba sin PHI) antes de tocar un dato real.

### P22 · Cuando no hay fixture, el fixture ES el entregable (farmacovigilancia)

Caso inverso de P21, y la aplicación directa de la ley refinada en este pase. En
farmacovigilancia hay fórmula (PRR/ROR/BCPNN), hay formato (ICH E2B(R3)), hay mandato — y la
oferta permisiva máxima es **1★**:

| Repo | Licencia | ★ | Estado |
|---|---|---|---|
| [PrashantRGore/icsr-multi-agent-pipeline](https://github.com/PrashantRGore/icsr-multi-agent-pipeline) | MIT | 1★ | LangGraph + Ollama, export E2B(R3), humano en el bucle |
| [WeDoCareGlobal-CC/pharma-intelligence-os](https://github.com/WeDoCareGlobal-CC/pharma-intelligence-os) | Apache-2.0 | 0★ | Revisión ICSR, PRR/ROR, borradores PSUR/PBRER |
| [InfOmics/TEDAR](https://github.com/InfOmics/TEDAR) | MIT | 0★ | Método de detección de señal; parado desde 2021 |
| [FreeVigilance/E2B](https://github.com/FreeVigilance/E2B) | GPL-3.0 | 1★ | Copyleft; parado desde 2024 |

**La receta:** no empezar por el agente, empezar por **construir y publicar el corpus de
aceptación** — casos ICSR sintéticos con la clasificación correcta acordada, y las señales
esperadas calculadas sobre un extracto de [`FDA/openfda`](https://github.com/FDA/openfda)
(CC0-1.0: redistribuible sin fricción, a diferencia de VigiBase, que es de acceso restringido).
Con ese fixture publicado, PRR/ROR pasa de fórmula a oráculo y el agente se puede medir. **Sin
él, cualquier agente de farmacovigilancia es una demo**, y por eso el plano entero tiene 1★.
Quien publique el fixture define el plano: es P29 del pase financiero, aplicado a salud.

### P23 · Integrar la captura, construir en la sumisión (la línea de licencia)

**La regla:** la frontera de licencia cae entre capturar y someter.

- **No partir de** [OpenClinica/OpenClinica](https://github.com/OpenClinica/OpenClinica): 519★ y
  317 forks, pero **ningún fichero de licencia en el repo** (los seis candidatos dan 404 con
  `README.md` a 200 → ausencia **medida**) y sin push desde 2025-10-28. El README enlaza a una
  página del *vendor*: eso no es procedencia.
- **No forkear** [senaite/senaite.core](https://github.com/senaite/senaite.core) (GPL-2.0, 412★,
  muy activo) ni [ddRPB/LibreClinica](https://github.com/ddRPB/LibreClinica) (GPL): integrarlos
  por interfaz. Un derivado arrastra copyleft a la entrega.
- **Sí partir de** [LabKey/platform](https://github.com/LabKey/platform) (Apache-2.0, push
  2026-11-25) y [krishagni/openspecimen](https://github.com/krishagni/openspecimen) (BSD-3-Clause).
- **No llamar open source a REDCap** en ningún documento: se licencia a instituciones
  consorciadas, no tiene repositorio público.

**La bisagra que lo hace ejecutable:** `pharmaverse/sdtm.oak` es Apache-2.0 y **agnóstico de EDC**.
El contrato de integración es el extracto ODM, no el código del EDC. Así la entrega vive entera
en el lado permisivo aunque el cliente tenga el EDC que tenga.

### P24 · Puerta de licencia, sexta y séptima categoría (regla de CI reutilizable en las 12 industrias)

Extiende P8/P16/P18 con lo aprendido en este pase. Las dos reglas nuevas son de implementación,
no de criterio:

```bash
#!/usr/bin/env bash
# licence-gate v4 — añade: (6) stub de R, (7) clona antes de declarar ausencia,
# y bloqueo explícito de CC-NC-ND presentada como open source.
slug="$1"
raw="https://raw.githubusercontent.com/$slug/HEAD"

# (7) El repo tiene que existir en canal primario. search/repositories da falsos
#     negativos (9 acumulados en esta KB): krishagni/openspecimen, ddRPB/LibreClinica...
git ls-remote -h "https://github.com/$slug" >/dev/null 2>&1 || { echo "NO EXISTE: $slug"; exit 2; }

lic=""
for f in LICENSE LICENSE.md LICENSE.txt COPYING COPYING.txt; do
  body=$(curl -sf "$raw/$f") || continue
  # (6) Stub de R: "YEAR:" + "COPYRIGHT HOLDER:" y NADA de texto legal.
  #     Diez falsos negativos en un solo pase si se omite esta rama.
  if printf '%s' "$body" | grep -q '^COPYRIGHT HOLDER:'; then
    lic=$(curl -sf "$raw/DESCRIPTION" | sed -n 's/^[Ll]icense: *//p' | head -1)
    echo "R-STUB -> DESCRIPTION dice: ${lic:-NADA}"; break
  fi
  lic="$f"; break
done

# (7b) Ningún LICENSE* respondió: NO concluir "sin licencia". FDA/openfda esconde
#      CC0-1.0 en COPYING.txt y sólo aparece al clonar.
if [ -z "$lic" ]; then
  if curl -sf -o /dev/null "$raw/README.md"; then
    tmp=$(mktemp -d); git clone --quiet --depth 1 "https://github.com/$slug" "$tmp/r" 2>/dev/null
    find "$tmp/r" -maxdepth 2 -iname '*licen*' -o -maxdepth 2 -iname '*copying*' | head
    echo "AUSENCIA MEDIDA tras clonar (README=200)"; rm -rf "$tmp"
  else
    echo "INDETERMINADO: ningún fichero de control respondió 200"; exit 3
  fi
fi

# Bloqueos duros. NC y ND no son 'open source' aunque el README lo diga.
for f in LICENSE LICENSE.md COPYING.txt; do
  b=$(curl -sf "$raw/$f") || continue
  printf '%s' "$b" | grep -qi 'NonCommercial'   && { echo "BLOQUEO: NonCommercial"; exit 1; }
  printf '%s' "$b" | grep -qi 'NoDerivatives'   && { echo "BLOQUEO: NoDerivatives"; exit 1; }
  printf '%s' "$b" | grep -qi 'AFFERO'          && { echo "AVISO: AGPL, copyleft de red"; }
done
```

**La prueba de que esta puerta hace falta:** `dfci/matchminer-ai-inference` pasa cualquier
revisión humana que lea el README (*«MatchMiner-AI is open source»*) y el título del paper
(*«An Open-Source Solution»*), y falla en la línea 1 de su `LICENSE`
(`Attribution-NonCommercial-NoDerivatives 4.0 International`). La puerta la habría parado;
la lectura, no.

---

## Pase 2026-11-25 (c10) — patrones P25 a P28

### P25 · Monitorización remota sobre el algoritmo permisivo, nunca sobre la plataforma copyleft

**El problema que resuelve.** Toda propuesta de monitorización remota tropieza con Nightscout:
funciona, lleva una década en producción y tiene **73.399 forks**. Y es **AGPL-3.0**, cuyo alcance
llega al **uso por red**: ofrecerlo modificado como servicio obliga a publicar la fuente de la
modificación a los usuarios del servicio. Forkear y cerrar no es una opción.

**El cableado.** La frontera de licencia de este plano es arquitectónica, así que se construye en
el lado permisivo y se deja el copyleft detrás de una frontera de proceso:

1. **Ingesta de señal** — [`MIT-LCP/wfdb-python`](https://github.com/MIT-LCP/wfdb-python) (MIT) para
   forma de onda y [`neuropsychology/NeuroKit`](https://github.com/neuropsychology/NeuroKit) (MIT)
   para ECG/PPG/EDA. Normalización al esquema de
   [`openmhealth/schemas`](https://github.com/openmhealth/schemas) (Apache-2.0).
2. **Juicio clínico** — [`openaps/oref0`](https://github.com/openaps/oref0) (MIT) o
   [`LoopKit/LoopKit`](https://github.com/LoopKit/LoopKit) (MIT) **como referencia de algoritmo**:
   es la única capa de decisión clínica que esta KB ha encontrado disponible en licencia permisiva
   en diez pases. Las reglas del cliente van en una **biblioteca versionada que el cliente posee**,
   no en el *prompt* (misma regla que la biblioteca CQL de P10).
3. **Persistencia clínica** — `medplum` (Apache-2.0, ya en esta KB) o
   [`tidepool-org/platform`](https://github.com/tidepool-org/platform) (BSD-2-Clause) si el dominio
   es diabetes: Tidepool ya resuelve ingesta desde bombas y medidores con
   [`uploader`](https://github.com/tidepool-org/uploader) (BSD-2).
4. **Integración multi-dispositivo a cabecera** — [`mdpnp/mdpnp`](https://github.com/mdpnp/mdpnp)
   (BSD-2, OpenICE): la única base permisiva **viva** de interoperabilidad de dispositivo.
   **No** `signove/antidote` (LGPL, sin push desde 2021-05-14).
5. **App de paciente** — [`StanfordSpezi/Spezi`](https://github.com/StanfordSpezi/Spezi) +
   [`SpeziLLM`](https://github.com/StanfordSpezi/SpeziLLM) (MIT ambos, push esta semana).
6. **Nightscout, si se usa, como fuente de interoperabilidad detrás de un límite de proceso** —
   se consume su API, no se incorpora su código al artefacto distribuido.
7. **Persona aprueba toda consecuencia terapéutica.** Es dosificación: el humano firma.

**Lo que nunca hay que hacer:** forkear `nightscout/cgm-remote-monitor` o `AndroidAPS` dentro del
producto, ni partir de [`LoopKit/LoopWorkspace`](https://github.com/LoopKit/LoopWorkspace) — que
con 8.859 forks **no tiene fichero de licencia propio** (verificado por clon; la licencia vive un
nivel más abajo, en cada submódulo). Y cuidado con
[`LoopKit/Loop`](https://github.com/LoopKit/Loop): es **MIT con excepciones explícitas para
frameworks y gráficos**, así que los activos visuales no se redistribuyen sin leer la reserva.

**Qué evidencia produce.** Un manifiesto de licencias del artefacto distribuido que demuestra
**cero componentes AGPL/GPL**, generado por la puerta de P28 en cada build. Es también la respuesta
a la pregunta que un cliente con asesoría jurídica hará en la primera reunión.

### P26 · La puerta de SBOM de la §524B como entregable de cliente (no como plataforma)

**El problema que resuelve.** La FDA exige, en la sumisión de todo *cyber device* (510(k), PMA,
De Novo, PDP, HDE), un **SBOM legible por máquina** que cubra componentes comerciales, **open
source** y *off-the-shelf*; si no se aporta, hay que justificar la omisión. Las herramientas que lo
producen son maduras, permisivas y **no son sanitarias**: ahí está el vínculo que falta.

**El cableado**, cinco piezas Apache-2.0, ninguna que haya que escribir:

1. [`CycloneDX/cdxgen`](https://github.com/CycloneDX/cdxgen) o
   [`anchore/syft`](https://github.com/anchore/syft) generan el SBOM en cada build, por lenguaje y
   por imagen.
2. [`CycloneDX/cyclonedx-cli`](https://github.com/CycloneDX/cyclonedx-cli) normaliza, mezcla los
   SBOM de los subsistemas del dispositivo y **valida** el documento.
3. [`DependencyTrack/dependency-track`](https://github.com/DependencyTrack/dependency-track) los
   recibe y mantiene el **inventario continuo** — que es lo que convierte un SBOM de sumisión en
   vigilancia postmercado, la mitad que casi nadie entrega.
4. [`aquasecurity/trivy`](https://github.com/aquasecurity/trivy) aporta el contraste de
   vulnerabilidad sobre el mismo inventario.
5. **VEX** sobre lo anterior: la explotabilidad real en el contexto del dispositivo es lo que
   evita que una CVE irrelevante bloquee una sumisión.

**El vínculo sanitario, que es el margen:** el mapeo del inventario a los apartados de la sumisión
y a la documentación de ciclo de vida. Nadie lo ha publicado —`medical device SBOM` = **12 repos**,
`medical device cybersecurity` = **58**— y no requiere construir herramienta.

**Advertencia de encuadre, regla P9 aplicada:** la obligación de SBOM es **ley** (§524B). El
borrador de la FDA de enero de 2025 sobre *AI-enabled device software functions* **seguía sin
finalizar** en 2026. Se vende el artefacto obligatorio, **no** un formato de IA que aún no existe.
Y no se afirma que la FDA rechace automáticamente por SBOM ausente: eso lo dicen blogs de
proveedores y no está verificado (ver `intel/market.md`, no citable n.º 1).

### P27 · Cruzar la puerta regulatoria con código abierto: la maniobra Tidepool

**Para qué sirve.** Es el único camino **medido** por el que open source sanitario ha obtenido una
autorización regulatoria, y responde a la pregunta que hunde propuestas: *«¿se puede certificar algo
open source?»*. Sí, y el mecanismo tiene cuatro pasos y un dueño.

| Paso | Lo que ocurrió en el caso de referencia |
|---|---|
| 1. Congelar una versión | La autorización cubre **una versión**, no «el proyecto». El enfoque open source en general no queda avalado |
| 2. Una entidad firma y asume el ciclo de vida | **Tidepool**, sin ánimo de lucro, añadió los controles regulatorios sobre código de la comunidad |
| 3. Esperar el ciclo | Sumisión a finales de **2020** → autorización FDA el **2023-01-23**. ~2 años |
| 4. Distribuir con socio comercial | Sequel Med Tech, como *twiist Loop* |

**Estado observable ahora mismo:** Loop 2.0 **sometido en julio de 2026 y en revisión**; Loop 3.0
en desarrollo, no sometido. El ciclo se está repitiendo y se puede seguir.

**Lo que esto prohíbe prometer:** *«lo liberamos y lo certificamos»* como un solo movimiento. Son
dos movimientos, el segundo dura del orden de dos años y **exige un titular que firme**. En una
propuesta, el entregable honesto es el **expediente y el rol de titular**, no la autorización.

**Complementa a P12, no lo sustituye.** P12 dice *dónde* aparecerá oferta permisiva (donde el
regulador convierte un juicio en artefacto computable). P27 dice *cómo se cruza la puerta*: con un
artefacto congelado y un dueño.

### P28 · Puerta de licencia v6 — tres categorías nuevas y un falso positivo propio corregido

Las versiones anteriores (P8, P16, P24) siguen vigentes. Esto añade lo que este pase midió, y la
primera regla corrige un defecto de la propia puerta que esta KB venía recomendando.

```bash
# licence-gate v6 — añade: (8) "noncommercial" aparece UNA VEZ en el texto GPL/AGPL;
# (9) el artefacto que la gente forkea puede ser un manifiesto de submódulos SIN licencia;
# (10) NOASSERTION puede ser NO COMERCIAL (PolyForm) — la racha "10 de 10" quedó rota.

# (8) FALSO POSITIVO MEDIDO Y CORREGIDO. El texto de GPL-3.0 y AGPL-3.0 contiene la palabra
#     "noncommercial" exactamente UNA vez. Un `grep -i noncommercial` para bloquear CC-NC
#     bloquea TODO repo GPL/AGPL. En este pase: 5 falsos positivos (cgm-remote-monitor,
#     AndroidAPS, xDrip, get-based, codeforjapan x2) frente a 2 positivos genuinos.
#     DISCRIMINANTE: anclar en el TITULO (3 primeras lineas) y exigir >=2 apariciones.
nc_count=$(grep -oic 'noncommercial' "$LIC")
title=$(head -3 "$LIC")
if echo "$title" | grep -qiE 'creative commons.*noncommercial|polyform noncommercial' \
   || { [ "$nc_count" -ge 2 ] && echo "$title" | grep -qi 'noncommercial'; }; then
  echo "BLOQUEO: licencia NO COMERCIAL genuina"; exit 1
fi
# 1 aparicion y sin titulo NC => texto GPL incidental. NO bloquear por ese motivo
# (bloquear por copyleft, si aplica, es otra regla).

# (9) MANIFIESTO DE SUBMODULOS SIN LICENCIA. LoopKit/LoopWorkspace: 8859 forks, CERO ficheros
#     de licencia (confirmado por CLON, nunca por 404 de raw: regla 7 de v4). La licencia vive
#     un nivel mas abajo, en cada submodulo. Si existe .gitmodules y no hay LICENSE en la raiz,
#     NO concluir "sin licencia": resolver submodulo por submodulo.
if [ -f .gitmodules ] && [ -z "$LIC" ]; then
  echo "AVISO: manifiesto de submodulos — auditar cada submodulo, no la raiz"
  grep -E '^\s*url' .gitmodules   # y pasar cada uno por esta misma puerta
fi

# (10) NOASSERTION NO IMPLICA PERMISIVA. Contraejemplo medido: thinkwee/HiMe = NOASSERTION en
#      el metadato, PolyForm Noncommercial 1.0.0 en los bytes (linea 3). De NOASSERTION se
#      sigue "SIN MEDIR", no "permisiva". Abrir siempre el fichero.

# (11) PERMISIVA CON RESERVA DE ACTIVOS. LoopKit/Loop: LICENSE.md de 15.235 B que empieza
#      "released under the MIT license (MIT) — With exceptions for frameworks and graphics".
#      Un gate que pregunte solo "es MIT?" contesta SI y se salta la reserva sobre los
#      graficos, que es justo lo que redistribuye un derivado comercial.
#      REGLA: si el LICENSE pesa >3 KB y declara MIT/BSD, buscar "exception|portions|except".
if [ "$(wc -c <"$LIC")" -gt 3072 ] && grep -qi 'mit license\|bsd' "$LIC"; then
  grep -niE 'exception|portions|except for|noted below' "$LIC" | head
fi
```

**Taxonomía de licencia de esta KB, ahora nueve categorías:** permisiva · copyleft · contenido no
libre · ausencia medible · dominio público · CC-NC-ND presentada como open source · manifiesto de
submódulos sin licencia · permisiva con reserva de activos · `NOASSERTION` no comercial.

### Estado de la predicción falsable del ciclo 6 — **a 37 días de la prueba, sin refutar**

CMS-0057-F exige API de autorización previa el **2027-01-01**: faltan **37 días** desde hoy
(2026-11-25). La predicción del ciclo 6 (P12) sigue **sin refutar**. Se comprueba en el pase de
healthcare más cercano a esa fecha.

### Predicción falsable de este pase (c10)

Dos, ambas con fecha y canal de comprobación:

1. **La autorización de Loop 2.0 (sometido en julio de 2026) no exigirá cerrar el repositorio.**
   Si la FDA autoriza Loop 2.0 y `LoopKit/Loop` sigue público y con licencia MIT, P27 queda
   reforzado. Si se autoriza con el código cerrado, **P27 hay que reescribirlo**. Canal:
   comunicados de Tidepool y `ls-remote` + puerta de licencia sobre `LoopKit/Loop`.
2. **La capa agéntica de este plano seguirá por debajo de 50 estrellas en el próximo pase de
   healthcare.** Hoy el techo real es 44★ (`meddev-agent-skills`). Canal: repetir
   `vital signs agent`, `ECG agent` y `medical device agent` ordenados por estrellas.

---

## Pase 2026-11-25 (c11) — patrones P29 a P32

### P29 · Triaje de ICSR sobre contenido que el cliente ya licencia

**Cuándo.** Un titular de autorización de comercialización, un CRO o un hospital con obligación de
notificar. **La condición de entrada no es técnica: es que el cliente ya tenga suscripción MedDRA**
(si notifica, la tiene; si no la tiene, no es el cliente de este patrón).

**La línea que no se cruza.** No se promete una pila «toda open source». MedDRA es de pago
(139–37.035 USD/año por tramo de ingresos, +3 % en 2027) y WHODrug es por suscripción de la UMC.
El código es abierto; **el vocabulario con el que codifica, no.**

**Montaje concreto.**

1. **Fixture y oráculo, antes de escribir el agente.**
   [`KarelDO/BioDEX`](https://github.com/KarelDO/BioDEX) (MIT, 1.075 B) da extracción de ICSR contra
   informes **reales** de la FDA — es decir, **hay clave de respuestas**. Parado desde 2024-01, lo
   que para un banco de pruebas importa poco (P22). Dato de volumen por
   [`FDA/openfda`](https://github.com/FDA/openfda) (**CC0-1.0**, `COPYING.txt`, 7.047 B) y
   [`neksa/openfda-faers`](https://github.com/neksa/openfda-faers) (MIT).
2. **Normalización de medicamento.** [`coderxio/sagerx`](https://github.com/coderxio/sagerx)
   (Apache-2.0) resuelve RxNorm + NDC + DailyMed en una base consultable. **Sin esta capa el agente
   confunde principio activo con marca**, que es el error que invalida un caso.
3. **Acceso tipado para el agente.** [`JamesANZ/medical-mcp`](https://github.com/JamesANZ/medical-mcp)
   (MIT, 122★/39f) y [`cyanheads/openfda-mcp-server`](https://github.com/cyanheads/openfda-mcp-server)
   (Apache-2.0). Para etiquetado,
   [`alvinhenrick/medirag`](https://github.com/alvinhenrick/medirag) (MIT).
4. **Cribado bibliográfico**, que es obligación legal y no opcional:
   [`pryndor/Lixplore_cli`](https://github.com/pryndor/Lixplore_cli) (MIT, 36★/7f).
5. **Señal.** [`Shakesbeery/vigipy`](https://github.com/Shakesbeery/vigipy) (MIT) para PRR, ROR,
   BCPNN y GPS. Es **el único motor de desproporcionalidad permisivo y mantenido** del plano; los
   alternativos (`pvm` GPL-3.0, `vigicaen` CeCILL 2.1) son copyleft y van **al lado**, no dentro.
6. **El sobre.** La generación de E2B(R3) se lee en
   [`WeDoCareGlobal/Pharma-Intelligence-Os-Production`](https://github.com/WeDoCareGlobal/Pharma-Intelligence-Os-Production)
   (Apache-2.0, **0★, cuatro días de vida — lectura de diseño, no dependencia**) y en
   [`FreeVigilance/E2B`](https://github.com/FreeVigilance/E2B) (**GPL-3.0: desplegar al lado**).
7. **Persona aprueba todo caso antes de la sumisión.** Sin excepción: una notificación es un acto
   regulatorio con consecuencia legal para el titular.

**El entregable con margen es la biblioteca de reglas de triaje y deduplicación más el banco de
pruebas derivado de BioDEX**, que el cliente posee, versiona y audita. La plataforma no.

**Lo que este patrón NO cubre, y hay que decirlo en la propuesta:** la pasarela a EudraVigilance.
Exige registro y **no existe implementación abierta** (hueco (i)); el propio README de
`Pharma-Intelligence-Os` la declara fuera de alcance.

---

### P30 · Farmacogenómica: el único juicio clínico entregable 100 % abierto

**Por qué es distinto de todo lo demás en esta KB.** El cuerpo de conocimiento —las guías del CPIC—
está en **CC0 1.0**, verificado en los bytes de `cpicpgx/cpic-data` (`LICENSE.md`, 3.234 B). No hay
contenido gravado en ninguna capa.

```
VCF del paciente
  └─ sbslee/pypgx (MIT) ────────────► llamada de genotipos / diplotipos
  └─ PharmGKB/vcf-parser (MPL-2.0) ─► entrada normalizada
        └─ PharmGKB/PharmCAT (MPL-2.0, 203★/68f) ──► recomendación CPIC
              └─ cpicpgx/cpic-data (CC0 1.0) ──────► EL CONTENIDO, dominio público
                    └─ hpi-dhc/PharMe (MIT, HPI) ──► entrega a clínico y paciente
```

**Nota de licencia que evita un «no» innecesario.** MPL-2.0 es **copyleft débil por fichero**:
PharmCAT se invoca y se distribuye junto a código propietario sin contaminarlo; lo único prohibido es
modificar sus ficheros y cerrarlos. «Copyleft» en una lista de materiales suele leerse como bloqueo y
aquí **no lo es**.

**Qué vender.** Dosificación asistida en oncología, psiquiatría o cardiología con **trazabilidad por
decisión y cita a la guía CPIC versionada**. Encaja con la hoja de ruta de CMS (evidencia +
monitorización continua) y con los diez principios EMA/FDA del 2026-01-14 sin tocar contenido pagado.
Capa de interacción fármaco-gen: [`dgidb/dgidb`](https://github.com/dgidb/dgidb) (MIT, 97★/32f).

**La trampa del plano, medida.** [`PacificBiosciences/pb-StarPhase`](https://github.com/PacificBiosciences/pb-StarPhase)
aparece como `NOASSERTION` con 27★ y es un **EULA propietario** (8.568 B). Si entra en la pila, el
«100 % abierto» de este patrón deja de ser cierto.

---

### P31 · La regla de decisión del plano: antes de prometer «abierto», mirar la licencia del CONTENIDO

**Esto sustituye al reflejo de mirar sólo el calendario regulatorio** y es reutilizable en las doce
industrias. Tres preguntas, en este orden:

1. **¿La tarea es de formato o de juicio?** Formato → **hay** tooling permisivo, casi siempre
   (X12, HL7v2, E2B, CDISC: medido en tres pases). Juicio → seguir a la 2.
2. **¿El cuerpo de conocimiento con el que se juzga es de licencia libre?**
   - **Sí** (CPIC CC0, ICD-10-CM dominio público, CDS Hooks) → **se puede prometer una pila abierta.**
   - **No** (MedDRA, WHODrug, CPT, FDB/Multum, DrugBank CC-NC) → **no se puede**, y el proyecto lleva
     una partida de licencia de contenido. Reubicar: el cliente licencia, Globant construye el juicio.
3. **¿Existe cifra de daño evitado en fuente primaria?** Si no (el caso del DDI clínico, hueco (h)),
   **no hay caso de negocio todavía**, aunque el hueco técnico sea enorme. Un hueco sin daño
   cuantificado no es una oportunidad: es un hueco.

**Predicción falsable registrada.** Si el contenido de MedDRA pasara a una licencia libre, aparecería
tooling permisivo de ICSR **en menos de dos ciclos de estandarización** y el conteo de
`pharmacovigilance stars:>=10` superaría los 12 actuales. Si el contenido no se mueve, el conteo
seguirá plano **aunque aumenten los mandatos de notificación**. Línea base de hoy, para contrastar en
un pase futuro: `pharmacovigilance stars:>=10` = **12**; `medication agent stars:>=10` = **1**;
`clinical decision support drug` top-10 ≈ **42★**.

---

### P32 · Puerta de licencia v7 — y corrige un defecto que esta KB recomendaba

Las versiones anteriores (P8, P16, P24, P28) siguen vigentes. Esto añade lo medido en este pase, y
**la primera regla arregla un falso negativo de la propia puerta.**

```bash
# licence-gate v7 — anade: (12) la lista de nombres estaba CORTA; (13) CC-BY-NC-SA sobre SOFTWARE;
# (14) contenido envuelto: la licencia del wrapper no es la del dato que sirve.

# (12) FALSO NEGATIVO PROPIO, MEDIDO Y CORREGIDO. El ciclo 9 concluyo que el CC0 de FDA/openfda
#      "solo aparecio al clonar". NO: el fichero se llama COPYING.txt y raw lo sirve
#      (HTTP 200, 7.047 B). El canal estaba bien; faltaban nombres en la lista.
NAMES="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md COPYING COPYING.txt COPYING.md \
       LICENSE-MIT LICENSE-APACHE License license license.md LICENSE.rst UNLICENSE"
# Probar main Y master. Rutas CASE-SENSITIVE. Solo tras agotar los 15 x 2 cabe hablar de ausencia,
# y aun entonces aplica la regla 7 de v4 (confirmar por clon) y la regla 9 de v6 (.gitmodules).

# (13) NO COMERCIAL SOBRE SOFTWARE, no sobre datos. Caso medido:
#      DavidOsherdiagnostica/israel-drugs-mcp-server = NOASSERTION en el metadato y
#      "Creative Commons Attribution-NonCommercial-ShareAlike 4.0" en la LINEA 1 de los bytes.
#      Un servidor MCP con licencia de CONTENIDO es raro y es bloqueo total en trabajo de cliente.
#      La regla (8) de v6 ya lo captura (titulo CC + NonCommercial); se registra el caso porque el
#      sesgo humano es asumir que un repo de codigo lleva licencia de codigo.

# (14) CONTENIDO ENVUELTO. La licencia del wrapper NO ES la licencia del dato que sirve.
#      Caso medido: openpharma-org/drugbank-mcp-server = sin licencia propia Y sirve DrugBank,
#      que es CC BY-NC 4.0 con comercial de pago. Doble bloqueo.
#      REGLA: si el repo es un cliente/MCP/wrapper de una fuente externa, auditar DOS licencias:
#      la del codigo y la de la FUENTE. Lista de fuentes gravadas de esta KB:
#      CPT (AMA) · MedDRA (MSSO) · WHODrug y VigiBase (UMC) · SNOMED CT (afiliado) ·
#      DrugBank (CC BY-NC) · First Databank / Multum (propietario).
#      Y la lista de fuentes LIBRES, que es la que permite prometer una pila abierta:
#      CPIC (CC0) · openFDA (CC0) · ICD-10-CM (dominio publico) · LOINC (gratis con registro) ·
#      RxNorm / NDC / DailyMed (gratis, UMLS por registro) · CDS Hooks (Apache-2.0).

# (15) RECORDATORIO de P18, undecima instancia medida este pase (WangLabCSU/faers):
#      en R, un LICENSE de ~43 B es un STUB. El campo autoritativo es DESCRIPTION: -> License:.
```

**Taxonomía de licencia de esta KB, ahora once categorías:** permisiva · copyleft débil (MPL) ·
copyleft fuerte (GPL/AGPL/CeCILL) · contenido no libre · ausencia medible · dominio público ·
CC-NC-ND presentada como open source · manifiesto de submódulos sin licencia · permisiva con reserva
de activos · `NOASSERTION` no comercial o propietaria · **contenido envuelto por un wrapper permisivo**.

**Nota de canal para el próximo pase:** `E2B` es un término de búsqueda **inservible** (2.460 repos;
`e2b.dev` es una empresa de *sandboxes* de IA). Usar `ICSR` (468) o `adverse event reporting` (415).
Simétrico del hallazgo del ciclo 6: si una consulta plausible da **0**, acortarla; si da un número
**implausiblemente alto**, el término está capturado por otro sector.

---

## Pase 2026-11-28 (c12) — patrones P25 a P28

### P25 · Agente de patología entregable: arnés permisivo con el modelo como dependencia inyectada

**El problema que resuelve:** en este plano no existe ningún modelo fundacional desplegable
comercialmente (6 de 6 cabezas con restricción). Si el modelo entra en el repositorio del
entregable, el proyecto es indefendible. La solución es arquitectónica, no comercial: **el modelo
nunca cruza la frontera del entregable.**

**Cableado concreto, todas las piezas verificadas por bytes el 2026-11-28:**

```
┌─ ENTREGABLE (permisivo, se entrega entero) ──────────────────────────┐
│                                                                      │
│  Lectura         openslide/openslide        LGPL-2.1  ← enlace       │
│                  openslide/openslide-python LGPL-2.1    DINÁMICO     │
│                  rapidsai/cucim             Apache-2.0  (GPU)        │
│                                                                      │
│  Preproceso      histolab/histolab          Apache-2.0  teselado     │
│                  EIDOSLAB/torchstain        MIT         tinción      │
│                  PABannier/WSIStreamer      MIT         streaming    │
│                                                                      │
│  Analítica       okunator/cellseg_models    MIT         núcleos      │
│                  computational-cell-...     MIT         micro-sam    │
│                  KatherLab/STAMP            MIT         MIL + val.   │
│                                                                      │
│  Orquestación    G14nTDo4/PathAgent         Apache-2.0  agente       │
│                  eliem08/wsi-mcp            Apache-2.0  MCP          │
│                                                                      │
│  Informe         marrlab/HistoGPT           Apache-2.0               │
│                  dddavid4real/HistGen       Apache-2.0               │
│                                                                      │
│  Visor           camicroscope/caMicroscope  BSD-3  (razón ★/f 0,96)  │
└──────────────────────────────┬───────────────────────────────────────┘
                               │  interfaz estable: embeddings o
                               │  logits por tesela. NUNCA pesos.
┌──────────────────────────────▼───────────────────────────────────────┐
│  MODELO — fuera del entregable, tres opciones y se eligen con el     │
│  cliente ANTES de firmar el alcance:                                 │
│   (a) pesos propios del cliente                                      │
│   (b) licencia comercial directa (Mahmood Lab / MGB Innovation       │
│       Office para UNI·CONCH·TITAN; Stanford para MUSK)               │
│   (c) proveedor con autorización regulatoria vía API                 │
│       (Paige, PathAI, Ibex — próstata/mama, autorizados en EE. UU.)  │
└──────────────────────────────────────────────────────────────────────┘
```

**Las dos reglas que hacen que el patrón se sostenga:**

1. **OpenSlide es LGPL-2.1, no GPL.** Es la única puerta del plano que permite enlazado dinámico
   desde código cerrado, y todo lector de laminillas depende de ella. Se enlaza, **no se vendoriza
   ni se modifica**: modificar OpenSlide activa el copyleft sobre el fichero modificado.
2. **No entran en el entregable:** `qupath/qupath` (GPL-3.0), `mahmoodlab/CLAM` (GPL-3.0),
   `Dana-Farber-AIOS/pathml` (GPL-2.0), `ome/bioformats` (GPL-2.0), `pharmai/plip` (GPL-2.0).
   Sirven en el laboratorio del equipo; no en el repositorio del cliente.

**Y una advertencia que ya rompió propuestas en otros planos:** QuPath publica sus extensiones
oficiales con Apache-2.0 (`qupath-extension-stardist`, `-instanseg`, `-wsinfer`, `qubalab`). Eso
hace cómodo **escribir** una extensión, pero distribuirla enlazada al núcleo GPL-3.0 la convierte
en obra derivada. Si el cliente quiere QuPath, el agente vive **fuera**, sobre la salida de su modo
script/headless — nunca dentro del proceso.

### P26 · Puerta de licencia v7 — tres categorías nuevas, y una de ellas invalida la puerta anterior

Las versiones anteriores (P8, P16, P24) leían el **fichero** de licencia. Este pase demuestra que
no basta. Añadidos:

```bash
# licence-gate v7 — añade: (8) COPYING.LESSER/COPYING.LIB (convención LGPL);
# (9) licencia declarada SOLO en README, que puede restringir O liberar;
# (10) licencia permisiva CON cláusula de uso fuera de la licencia.
#
# (8) RUTAS. OpenSlide y openslide-python dan "sin licencia" si la lista de rutas
#     no incluye COPYING.LESSER (26419 B en el caso de Python). Lista mínima:
#     LICENSE LICENSE.md LICENSE.txt LICENCE COPYING COPYING.LESSER COPYING.LIB
#     LICENSE-MODEL.md MODEL_LICENSE
#
# (9) SIN FICHERO ⇒ LEER EL README, y el README puede decir lo contrario de lo
#     que uno espera. Medido hoy, mismo plano, mismo pase:
#       mahmoodlab/TITAN      sin fichero → README §154: CC-BY-NC-ND + prohibe
#                                           entrenar sobre sus salidas
#       lilab-stanford/MUSK   sin fichero → README §232: MISMO texto
#       XinhengLyu/WSI-Agents sin fichero → README + badge: "MIT"  (no otorgado)
#     Regla: el README informa de la posición juridica, nunca la mejora.
#
# (10) PERMISIVA CON VETO DE USO. prov-gigapath/prov-gigapath tiene LICENSE
#      Apache-2.0 de 11356 B (pasa cualquier puerta) y README §238:
#      "Any deployed use case of the model --- commercial or otherwise --- is
#       out of scope [...] intended for research use only".
#      ⇒ Hay que grepear el README ADEMAS de leer la licencia.

grep -nEi 'deployed use|research use only|out of scope|non-?commercial|\bND\b|no-derivatives' README.md
# y comprobar si el peso exige aceptar terminos (verja de Hugging Face):
#   huggingface.co/<modelo>  →  "You need to agree to share your contact
#   information to access this model"  ⇒ NO es distribuible con el entregable.

# (11) CUALIFICADORES CON ESPACIO, NUNCA CON '+'. Medido este pase:
#   gh api -X GET search/repositories -f q='topic:pathology+topic:mcp'   → 0  (FALSO)
#   gh api -X GET search/repositories -f q='topic:pathology topic:mcp'   → 4  (REAL)
#   gh api -X GET search/repositories -f q='topic:lims+topic:laboratory' → 0  (FALSO)
#   gh api -X GET search/repositories -f q='topic:lims topic:laboratory' → 235 (REAL)
# El '+' viaja literal en el cuerpo de -f y GitHub lo busca como texto.
# Un 0 no es un hueco hasta reproducirlo con espacio.
```

**Entregable de cliente:** esta puerta, como script de CI, es facturable por sí misma. Un cliente de
patología que haya metido UNI o CONCH en un piloto tiene un problema de licencia **que no sabe que
tiene**, y la cláusula anti-destilación de TITAN/MUSK significa que tampoco puede salir del paso
afinando un modelo propio con sus salidas.

### P27 · Red de ingesta multi-escáner con auditoría — el patrón NPIC, sobre base permisiva

**Para qué:** el programa con más despliegue real del plano (NPIC, 15 sedes del NHS en vivo a julio
de 2026) no resolvió el modelo: resolvió **la red**. Ese es el alcance que se puede vender hoy en
EMEA y en LATAM sin tocar la capa bloqueada.

**Cableado:**

1. **Ingesta** — `openslide` (LGPL-2.1) como lector universal de formatos de escáner (SVS, MRXS,
   NDPI, SCN) + `cgohlke/tifffile` (BSD-3) para OME-TIFF piramidal. La heterogeneidad de escáner es
   el problema real: cada marca escribe su propio formato propietario.
2. **Normalización** — `EIDOSLAB/torchstain` (MIT) con Macenko o Vahadane, **y el perfil de
   normalización se versiona como artefacto del proyecto**. Sin esto el modelo aprende el escáner
   en lugar de la biología, y el fallo aparece al añadir la segunda sede, no en el piloto.
3. **Plataforma y cola de revisión** — `camicroscope/caMicroscope` (BSD-3, razón ★/forks **0,96**:
   es sistema desplegado, no librería). Se extiende sin contaminar el entregable.
4. **LIS / resultado** — `DIGI-UW/OpenELIS-Global-2` (MPL-2.0, razón **0,43**, el LIS más
   desplegado del open source sanitario). MPL-2.0 es copyleft **por fichero**: **añadir** ficheros
   nuevos es seguro, **modificar** los existentes obliga a publicar esos ficheros.
5. **Auditoría por decisión** — traza de qué tesela, a qué magnificación y con qué versión de modelo
   produjo cada salida. `G14nTDo4/PathAgent` (Apache-2.0) da esto por construcción: su Executor
   registra el razonamiento multi-paso y la magnificación elegida. Es el único agente del plano que
   produce la traza como subproducto en vez de requerir instrumentación añadida.

**Por qué no choca con el regulador:** mientras el diagnóstico lo firme el patólogo, el sistema es
soporte y no dispositivo autónomo — Clase II en NMPA, y fuera del Anexo III más duro en EMEA, donde
la pierna firme sigue siendo MDR/IVDR más el Art. 50 ya aplicable desde agosto de 2026.

### P28 · Cuando no hay nada que forkear, el presupuesto lo dice antes del proyecto

**El caso medido:** un laboratorio clínico con decenas de analizadores y un LIS propietario. La
tentación es prometer «integración con la plataforma abierta de laboratorio». **No existe.**

| Lo que se busca | Lo que hay, medido el 2026-11-28 |
|---|---|
| Plataforma de laboratorio clínico | `topic:clinical-laboratory` = **34 repos**; fuera de OpenELIS ninguno pasa de 2★ |
| LIMS genérico | `topic:lims` = 235, `topic:lims license:mit` = 62; casi todo de investigación, no clínico |
| Interfaz de analizador (ASTM E1394 / LIS2-A2) | **un** repo permisivo mantenido: [pafirmin/go-astm](https://github.com/pafirmin/go-astm) (MIT, 1055 B, 2★, push 2026-10-18) |
| Citología | `topic:cytology` = **19** |

**El patrón:** declarar el hueco en la propuesta y presupuestar el *middleware* de instrumento como
**desarrollo a medida**, con `go-astm` como punto de partida de la trama y no como dependencia de
producción (2★ no sostiene un sistema clínico). Es el mismo movimiento que P22 («cuando no hay
*fixture*, el *fixture* es el entregable»), aplicado una capa más abajo: **cuando no hay plataforma,
el conector es el entregable**, y vale más dicho al principio que descubierto en la integración.

**Piezas vivas y permisivas con las que sí se puede empezar:**
[sanger/sequencescape](https://github.com/sanger/sequencescape) (MIT, 111★, push **2026-11-28**,
LIMS en producción del Wellcome Sanger Institute) y
[DIGI-UW/OpenELIS-Global-2](https://github.com/DIGI-UW/OpenELIS-Global-2) (MPL-2.0, 691 forks).

## Pase 2026-11-29 (c13) — patrones del plano de la población

> Cuatro patrones nuevos (P33–P36). Todos nombran repos con licencia **verificada por bytes** y
> existencia por `ls-remote`. **Ninguno de los cuatro requiere que exista un agente LLM del
> plano**, porque medimos que no existe: esa es la restricción de diseño, no un olvido.

### P33 — La regla del pagador: tres preguntas antes de cualquier propuesta de vigilancia

P31 (c11) preguntaba por **formato o juicio** y por **contenido libre o gravado**. Este plano
cumple ambas y sale vacío, así que hace falta una tercera pregunta, y va **primero**:

1. **¿Quién soporta la obligación, y tiene presupuesto propio?**
   - Ministerio financiado por donantes ⇒ **no es un comprador**. Es un implantador.
   - Departamento de salud estatal/municipal (EE. UU.) ⇒ **sí** (evidencia: `corge`, Michigan;
     el modelo de inspección de Chicago).
   - Hospital con obligación de infección asociada a cuidados ⇒ **sí**, y es el puente hacia
     los planos c5–c12, que sí tienen pagador.
2. **¿La obligación es vinculante HOY?** El Acuerdo sobre Pandemias **no está en vigor** (falta
   anexo PABS + 60 ratificaciones). Las **enmiendas al RSI (2024) sí** (en vigor desde
   septiembre de 2025). El **Plan Global de RAM 2026–2036 está adoptado** (2026-05-23) y nombra
   IA y WGS. ⇒ **vender RAM, no preparación pandémica.**
3. **¿Existe cifra de daño evitado en fuente primaria?** Para vigilancia poblacional **no se
   localizó**. ⇒ por la regla 3 de P31, **es un hueco, no una oportunidad**, y se propone como
   trabajo financiado por un donante o como extensión de un encargo hospitalario.

**Uso:** si la respuesta 1 es «ministerio con donante» y la 2 es «no vinculante», el encargo se
reencuadra hacia el hospital (infección asociada a cuidados, P35) o hacia el estado/municipio.

### P34 — Tubería AMR mínima: dos piezas copyleft, ninguna contaminante por invocación

**El caso con instrumento regulatorio adoptado y fechado** (Plan Global de RAM 2026–2036, meta
GLASS de reporte universal para 2030; 178 países con plan nacional; Vietnam 2026–2030).

```
secuencias / aislados del laboratorio del cliente
   └─> tseemann/abricate        GPL-2.0  525★  (cribado AMR/virulencia; se INVOCA como proceso)
   └─> CDCgov/phoenix           Apache-2.0 113★ (pipeline HAI+AMR, permisivo, push 2026-11-24)
        └─> pha4ge/hAMRonization LGPL-3.0 183★ (NORMALIZA las salidas de los predictores)
             └─> msberends/AMR    GPL-2.0  118★ (interpretación clínica estandarizada en R)
                  └─> capa propietaria de narrativa + informe GLASS
```

**Por qué funciona legalmente:** `abricate` y `AMR` son **GPL-2.0 invocadas como herramienta
externa** (proceso separado, no enlazado) y `hAMRonization` es **LGPL-3.0** (copyleft débil:
se enlaza y se distribuye junto a código propietario sin contaminarlo). **La capa de narrativa
puede ser cerrada.** La única pieza que obligaría es una *derivada distribuida* de abricate, y
el patrón no la crea.

**Oráculo (antes de escribir la capa propia):** `pha4ge/pipeline-resources` (Apache-2.0, 68★) da
las buenas prácticas de pipeline de salud pública, y `GenEpiO/genepio` (**CC BY 3.0**, 26★) da
la ontología para no inventar vocabulario. **Riesgo a declarar:** `abricate` y `nullarbor` son
del **mismo mantenedor individual** — concentración real en la cabeza del sub-plano.

### P35 — El puente SORMAS↔DHIS2: el entregable más definido de los trece ciclos

```
SORMAS-Foundation/SORMAS-Project   GPL-3.0  333★  push 2026-11-27   (brote: caso, contacto, tarea)
        ⇅  SORMAS-Foundation/SORMAS-DHIS  GPL-3.0  3★  PARADO 2023-04   <-- el hueco
dhis2/dhis2-core                   BSD-3    362★  push 2026-11-28   (rutina: el HIS nacional)
        └─> capa de reconciliación + narrativa (propietaria, sobre API REST de DHIS2)
```

**La situación real:** los países que usan SORMAS para brote usan DHIS2 para rutina. El puente
oficial existe, tiene 3 estrellas y tres años de abandono, **y hoy la reconciliación se hace a
mano**. Es el único hueco del plano con artefacto identificado, licencia conocida, dos
plataformas vivas a ambos lados y obligado con nombre.

**Nota de licencia que decide la arquitectura:** DHIS2 es **BSD-3**, así que la integración se
puede empaquetar y revender; SORMAS es **GPL-3**, así que **la integración se escribe contra la
API de SORMAS, nunca como fork de SORMAS**. Operar y desplegar SORMAS para un cliente es
legítimo; distribuir una derivada obliga a liberar.

### P36 — Detección de anomalía con oráculo público, sin inventar el modelo

```
CDCgov/Rnssp (Apache-2.0, 48★) | CDCgov/pynssp (Apache-2.0, 11★)   <- detección NSSP mantenida por la agencia
   └─> serie temporal del cliente (urgencias, farmacia, laboratorio)
        └─> starsimhub/starsim  MIT 45★   (contrafactual: qué habría pasado sin intervención)
             └─> capa de narrativa + priorización (propietaria)
   oráculo de regresión: CDCgov/prime-reportstream (CC0-1.0) como fuente de formato de notificación
```

**Lo que hace adoptable este patrón:** la detección **ya está escrita, mantenida por la CDC y es
Apache-2.0 en R y en Python a la vez** (push 2026-11-03 y 11-04). No se construye el detector:
se construye la **narrativa y la priorización**, que es donde el cliente no tiene nada.

**Y la trampa del visor, que es cara:** si el entregable incluye visualización filogenética,
`nextstrain/auspice` es **AGPL-3.0 y es una app web** ⇒ alojarla para el cliente activa la
cesión de fuente. Usar `nextstrain/nextclade` (**MIT**, 266★) para el procesamiento y construir
el visor propio, o aceptar la AGPL conscientemente. `nextstrain/ncov` (**MIT**) sí se empaqueta.

**Contra-ejemplo que no se debe componer:** `cbg-ethz/cowwid` (ETH Zúrich, aguas residuales) es
**CC BY-NC-SA 4.0** ⇒ NonCommercial sobre *el procedimiento*: inservible en un encargo.
Y `PHES-ODM` es **CC BY-SA 4.0** ⇒ si el entregable es un esquema derivado, **hereda ShareAlike**.

## Pase 2026-11-29 (c14) — patrones del plano de la salud conductual (P37–P40)

> Cuatro patrones nuevos. Todos nombran repos con licencia **verificada por bytes** y existencia
> por `git ls-remote` (38/38 vivas en este pase). **Ninguno de los cuatro pone un LLM a hacer
> terapia**, y no es prudencia editorial: en Illinois y Nevada **es ilegal**, y lo medimos antes
> de diseñar. Esa es la restricción de diseño del plano entero.

### P37 — La regla del acto prohibido: cuatro preguntas antes de proponer cualquier cosa conductual

P31 (c11) preguntaba por formato-o-juicio y por contenido-libre-o-gravado. P33 (c13) añadió
quién-soporta-la-obligación-y-puede-pagar. La salud conductual **cumple las tres** y la capa
sigue vacía, porque falta una cuarta pregunta que va **antes que todas**:

1. **¿La ley permite que una máquina ejecute este acto?**
   - *Terapia, decisión terapéutica, diagnóstico psiquiátrico* ⇒ **NO** en Illinois (WOPR Act,
     vigente desde agosto de 2025, hasta 10.000 USD por infracción) y **NO** en Nevada (AB 406,
     hasta 15.000 USD, donde **afirmar la capacidad ya es la infracción**).
   - *Medición, puntuación, triaje, enrutado, documentación, agenda* ⇒ **SÍ**; Illinois exime
     los usos administrativos de forma explícita.
2. **¿El producto se *presenta* como atención profesional?** En Nevada la representación basta
   para infringir. ⇒ revisar copy de marketing, no sólo arquitectura. **Modelo Utah (HB 452)**
   como plantilla de lo máximo permitido: declarar que es software, publicidad restringida,
   límites de datos, y a cambio **puerto seguro**.
3. **¿Existe un producto autorizado equivalente?** Para IA generativa en salud mental: **ninguno**.
   La FDA ha autorizado 1.200+ dispositivos con IA y **cero** de esta clase (Digital Health
   Advisory Committee, 2025-11-06, sin guía publicada). ⇒ no hay vía de precedente: el camino
   corto es **no ser dispositivo**.
4. **¿La licencia del modelo acompaña a su validación?** EmoLLM (MIT) y SoulChat (Apache-2.0)
   permiten uso comercial, pero **están entrenados en chino y sobre práctica clínica china**.
   La licencia viaja; la validación no. ⇒ el entregable es la revalidación, no el modelo.

**Uso.** Si la respuesta 1 es «NO», **no se reencuadra el agente: se cambia de acto**. El
ejercicio no es buscar una redacción que sortee la ley, es mover el producto a la capa de
medición y enrutado, que es donde además está el substrato permisivo maduro y el capital
(research2guidance 2026: *"clinical infrastructure wins the funding race"*).

### P38 — Medición basada en evidencia (MBC) conductual sobre FHIR, sin tocar la terapia

**Cuándo.** Cliente proveedor o pagador que quiere instrumentar depresión y ansiedad con
escalas puntuadas longitudinales. Es la venta de entrada del plano: legal en las tres
jurisdicciones que legislaron, y con todas las piezas permisivas.

**Piezas, licencia verificada por bytes:**

| Pieza | Repo | Licencia | Papel |
|-------|------|----------|-------|
| Backend FHIR | [medplum/medplum](https://github.com/medplum/medplum) | Apache-2.0 | Persiste `Questionnaire` + `QuestionnaireResponse` + `Observation` de la puntuación |
| Validación | [hapifhir/hapi-fhir](https://github.com/hapifhir/hapi-fhir) | Apache-2.0 | Valida el recurso antes de escribir; evita la escala "casi PHQ-9" |
| Autoría del formulario | [StanfordBDHG/phoenix](https://github.com/StanfordBDHG/phoenix) | MIT | Construye el `Questionnaire` del PHQ-9 / GAD-7 en web |
| Render | [dermatologist/fhirformjs](https://github.com/dermatologist/fhirformjs) | MIT | `Questionnaire` → JSON Schema para pintarlo |
| App de paciente | [StanfordSpezi/SpeziTemplateApplication](https://github.com/StanfordSpezi/SpeziTemplateApplication) | MIT | Onboarding, consentimiento y cuestionarios programados |
| Android | [StanfordSpezi/SpeziKt](https://github.com/StanfordSpezi/SpeziKt) | MIT | Misma app donde Android domina (LATAM, APAC) |

**Cableado.** `phoenix` produce el `Questionnaire` → se publica en `medplum` → la app Spezi lo
baja y lo programa → la respuesta vuelve como `QuestionnaireResponse` → un *bot* de Medplum
calcula el total y escribe un `Observation` con la puntuación → `hapi-fhir` valida en la puerta.
El LLM, si entra, **sólo resume tendencia para el clínico**; no interpreta ni indica conducta.

**Evidencia que produce.** Serie temporal puntuada por paciente, trazable a un instrumento
estándar: es lo que un pagador reconoce y lo que un regulador puede auditar.

**Qué NO hacer.** No sustituir el ítem 9 del PHQ-9 (ideación suicida) por un juicio automático:
ese es exactamente el acto reservado. El diseño correcto es **escalar a humano por regla fija**,
no por clasificador.

### P39 — Fenotipado digital pasivo, y la frase que lo mantiene fuera de "dispositivo"

**Cuándo.** Investigación clínica, programas de seguimiento o cohortes donde la señal
autoinformada no basta. Es la capa **sana** del plano: instituciones, BSD-3 y push de noviembre.

| Pieza | Repo | Licencia | Papel |
|-------|------|----------|-------|
| Captura | [onnela-lab/beiwe-backend](https://github.com/onnela-lab/beiwe-backend) | BSD-3-Clause | Backend de recogida de sensores y uso de móvil (Harvard, Onnela Lab) |
| Análisis | [onnela-lab/forest](https://github.com/onnela-lab/forest) | BSD-3-Clause | Movilidad, sociabilidad y sueño a partir de lo anterior |
| Señal de salud | [StanfordSpezi/SpeziHealthKit](https://github.com/StanfordSpezi/SpeziHealthKit) | MIT | Sueño, actividad y variabilidad cardiaca desde HealthKit |
| Multimodal en cabina | [neurobooth/neurobooth-os](https://github.com/neurobooth/neurobooth-os) | BSD-3-Clause | Voz, ojo y motor sincronizados, cuando el protocolo lo permite |
| Análisis de sesión | [som-shahlab/psych-audio](https://github.com/som-shahlab/psych-audio) | MIT | Métricas sobre el lenguaje de la psicoterapia real (sin push desde 2020) |

**La disciplina.** Lo que se entrega es **una medida de comportamiento** (movilidad, regularidad
del sueño, variación de la sociabilidad), **no un estado mental inferido**. En cuanto el
entregable dice "riesgo de depresión", el producto pretende diagnosticar y entra en la casilla
que la FDA aún no ha autorizado para nadie y que Illinois reserva al clínico.

**Aviso EMEA, que es de arquitectura y no de redacción.** Si la señal es **biométrica** (voz,
cara, fisiología), el sistema entra en la casilla de reconocimiento de emociones de **alto
riesgo** del AI Act (art. 6(2) + Anexo III 1(c)). Si se construye sobre señales **no
biométricas** —movilidad, uso de móvil, escalas de texto— se queda en el hueco que ni está
prohibido ni es alto riesgo. **Elegir la modalidad es elegir la carga regulatoria.**
⚠️ Verificar en EUR-Lex antes de fijar la clasificación en una propuesta.

### P40 — LATAM: salud mental comunitaria sin psiquiatra en el bucle

**Cuándo.** Programa público o de ONG en la región, donde el cuello de botella no es el software
sino que **no hay especialista**: las fuentes coinciden en que la escasez de profesionales
cualificados es lo que frena el escalado de la IA en salud en Latinoamérica.

| Pieza | Repo | Licencia (bytes) | Papel |
|-------|------|------------------|-------|
| Agente comunitario | [dimagi/commcare-hq](https://github.com/dimagi/commcare-hq) | BSD-3-Clause (1.553 B) | Formularios offline en Android para el promotor de salud; seguimiento longitudinal |
| Reporte nacional | [dhis2/dhis2-core](https://github.com/dhis2/dhis2-core) | BSD-3-Clause (1.516 B) | HMIS donde el programa ya reporta indicadores agregados (~80 países) |
| App de paciente | [StanfordSpezi/SpeziKt](https://github.com/StanfordSpezi/SpeziKt) | MIT | Android primero, que es la realidad de dispositivo de la región |
| Base de idioma | [PlanTL-GOB-ES/lm-biomedical-clinical-es](https://github.com/PlanTL-GOB-ES/lm-biomedical-clinical-es) | Apache-2.0 | **Único** ancla permisiva de NLP clínico en español; congelada desde 2022-11 |

**Cableado.** El promotor levanta la escala en CommCare sin conexión → sincroniza → el total se
agrega a DHIS2 para el indicador del programa → los casos que cruzan umbral se enrutan a la
lista del único clínico disponible. El agente **ordena la cola**; no trata.

**El trabajo real, y es el hueco más limpio de catorce pases.** Para **portugués no existe base
clínica permisiva** (`portuguese clinical NLP health` = **0** repos) y para español existe
**una**, europea y congelada desde noviembre de 2022. Medido hoy: `salud mental` = 1.572 repos
con la cabeza en **6★**; `saude mental` = 1.257 con la cabeza en una lista de enlaces sin
licencia. **Construir ese activo —NLP clínico conductual en español y portugués, Apache-2.0— es
la propuesta, no un prerrequisito de la propuesta.**

### Puerta de licencias de este plano (extensión de P8)

Añadir al CI del entregable, porque son trampas ya verificadas y no hipótesis:

| Repo | Veredicto | Motivo (verificado por bytes) |
|------|-----------|-------------------------------|
| `BIDMCDigitalPsychiatry/LAMP-dashboard` | 🔴 **bloquear** | AGPL-3.0 (35.438 B): copyleft de red; un SaaS obliga a entregar fuente |
| `BIDMCDigitalPsychiatry/LAMP-server` | 🔴 **bloquear** | **sin fichero de licencia** en `main`/`master` ⇒ todos los derechos reservados |
| `helsenorge/structor` | 🔴 **bloquear** | `license` nulo y sin fichero; usar `StanfordBDHG/phoenix` (MIT) |
| `X-D-Lab/MindChat` | 🟠 **revisar** | GPL-3.0: contamina el derivado |
| `CAS-SIAT-XinHai/CPsyCoun` | 🟠 **revisar** | CC-BY-4.0: licencia de obra, no de software; sin concesión de patentes |
| `LHNCBC/lforms` | 🟠 **revisar** | términos de uso propios del NLM (4.042 B), **no OSI** |
| `Emo-gml/PsyLLM` | 🔴 **bloquear** | sin licencia, aunque sea el trabajo más reciente del plano |

## Pase 2026-11-30 (c15) — patrones del plano de la plantilla (P41–P45)

### P41 — Cuadrante clínico: el LLM traduce el convenio, el solver asigna el turno

**El patrón central del plano, y la frontera es una regla, no una preferencia.** El LLM **nunca**
asigna un turno. Asignar es una decisión con oráculo publicable y hay un motor Apache-2.0 de
14.474★ que la hace de forma óptima y reproducible; un LLM la hace plausible y no verificable.

**Piezas, todas verificadas en este pase:**

| Rol | Repo | Licencia |
|-----|------|----------|
| Motor de restricciones | [TimefoldAI/timefold-solver](https://github.com/TimefoldAI/timefold-solver) (1.887★) o [google/or-tools](https://github.com/google/or-tools) (14.474★) | Apache-2.0 |
| Arranque ejecutable | [TimefoldAI/timefold-quickstarts](https://github.com/TimefoldAI/timefold-quickstarts) — quickstart *employee scheduling* | Apache-2.0 |
| Modelo de dominio sanitario | [galojix/roster-wizard](https://github.com/galojix/roster-wizard) — *skill mix*, peticiones de personal, reglas de turno | MIT |
| Algoritmo de competición de contraste | [lab-core/NurseScheduler](https://github.com/lab-core/NurseScheduler) — *branch and price* sobre INRC-II | MIT |
| Fixture de regresión | Instancias **INRC 2010 / INRC-II** (el ejemplo de nurse rostering de Timefold está definido sobre la INRC 2010) | Dataset público |

**Cableado:**

1. **El LLM lee el convenio colectivo del cliente** (y la norma de dotación aplicable) y produce
   un **borrador de restricciones** en el DSL del solver: duras (descanso mínimo entre turnos,
   titulación requerida por puesto, máximo de noches consecutivas) y blandas (preferencias,
   equidad de fines de semana, continuidad de equipo).
2. **Una persona revisa y firma ese borrador.** Es el único artefacto que el LLM produce y es
   texto auditable, no una asignación.
3. **El solver asigna.** Salida reproducible, con el *score* desglosado por restricción.
4. **La puerta de regresión corre contra la instancia INRC pública** en cada cambio: si el *score*
   empeora en el fixture público, el cambio no entra.

**Por qué esto gana la venta:** el cliente puede verificar la implementación **contra una
instancia pública antes de entregar sus datos de plantilla**. Se dice literalmente: *«nuestro
solver reproduce el mejor resultado conocido de la instancia INRC; ahora pongamos tu convenio
encima»*. Ningún producto cerrado de cuadrantes puede ofrecer esa prueba.

⚠️ **Aviso de edición:** Timefold distribuye una *Enterprise Edition* **que no es open source**.
Fijar la *Community Edition* (Apache-2.0) en el entregable y decirlo en la propuesta, o el cliente
descubre el límite al escalar.

### P42 — Los dos productos del déficit: optimizar no es cubrir

**El error de encuadre más probable de este plano.** HRSA proyecta para 2028 un **24 %** de
déficit de enfermería en áreas no metropolitanas frente a un **5 %** en metropolitanas, y la OPS
describe para LATAM la misma forma (Perú: **85 %** del personal en zonas urbanas). El déficit
está mayoritariamente **fuera** de la ciudad.

| | Producto A — optimizar | Producto B — cubrir |
|---|---|---|
| Cliente | Hospital urbano, cientos de camas | Red de centros pequeños, plantillas de una cifra |
| Problema | Muchas soluciones válidas; elegir la mejor | **Puede no existir solución válida** |
| Objetivo | Minimizar coste e inequidad | Garantizar cobertura de guardia; minimizar huecos |
| Restricciones dominantes | Convenio, equidad, preferencias | Desplazamiento entre sedes, guardia localizada, **pluriempleo** |
| Salida útil | El cuadrante óptimo | **El hueco mínimo y qué haría falta para cerrarlo** |

En el producto B el entregable más valioso no es el cuadrante: es la **frase de infactibilidad**
—*«con esta plantilla no hay cuadrante legal; faltan 1,4 FTE de enfermería con esta titulación en
estos tres fines de semana»*—. Eso es el documento con el que un gerente pide presupuesto, y los
dos solucionadores lo producen de forma nativa (análisis de infactibilidad / restricciones
insatisfechas).

**Reutilización entre regiones, única de este pase:** el producto B sirve igual para
**North America rural** y para **LATAM**. Es el único artefacto del pase que cruza dos regiones
sin rehacerse — pero el modelo de **pluriempleo** (el mismo profesional en varios empleadores, que
la OPS nombra explícitamente) es obligatorio en LATAM y opcional en EEUU. Un cuadrante que no lo
modela produce turnos imposibles.

### P43 — Registro de plantilla sin forkear iHRIS (y el puente que falta a DHIS2)

**El hueco (h) de este pase, convertido en recipe.** `org:dhis2 human resource` = **0**: el
substrato nacional de ~80 países no cubre la plantilla. La cubre
[iHRIS/iHRIS](https://github.com/iHRIS/iHRIS) (**LGPL-3.0**, 41★, **60 forks** = sistema
desplegado, push 2026-11-16).

**La licencia manda la arquitectura, y aquí es favorable:** LGPL-3.0 permite **enlazar sin
contagiar**. Por tanto:

1. **No forkear el núcleo de iHRIS.** Cada fork es una instancia ministerial divergente — eso es
   exactamente lo que explican sus 60 forks, y sumar el 61.º es heredar el mantenimiento.
2. **Servicio al lado**, que lee la API de iHRIS y responde preguntas de planificación:
   *«¿qué centros caen por debajo del umbral de densidad si se jubila todo el mayor de 60?»*.
   Al no distribuir código derivado, la LGPL no obliga a publicar el servicio.
3. **El puente a DHIS2 que nadie ha construido.** DHIS2 es **BSD-3** e iHRIS **LGPL-3.0**: las dos
   conviven sin problema en un despliegue. Mapear plantilla (iHRIS) contra actividad y cobertura
   (DHIS2) da la pregunta que un ministerio no puede responder hoy: *¿la escasez de este distrito
   es de personal o de productividad?*
4. **Anclar la necesidad en el método de la OMS, no en una heurística propia:** **WISN**
   (*Workload Indicators of Staffing Need*) es el método oficial para derivar plantilla necesaria
   a partir de carga de trabajo, y es exactamente lo que el puente iHRIS↔DHIS2 alimenta. Nota
   honesta de este pase: la herramienta WISN de la OMS **no es open source** (requiere registro) y
   una recomendación publicada de sus usuarios pedía justamente abrirla e importar de otros
   sistemas. El método es citable; el software, no adoptable.

### P44 — Directorio de profesionales: tres anclas oficiales, una por región

La función (*¿quién es este profesional y qué puede hacer?*) tiene artefacto **MIT publicado por
el Estado o el organismo nacional de estándares** en tres regiones, y `FHIR Practitioner
PractitionerRole` = **2 repos en el mundo**. No hay convergencia: son tres perfiles distintos, así
que **no construir un modelo único y portarlo** — anclar por región.

| Región | Ancla | Licencia | Argumento al cliente |
|--------|-------|----------|----------------------|
| EMEA (Francia) | [ansforge/IG-fhir-repertoire-offre-ressources-sante](https://github.com/ansforge/IG-fhir-repertoire-offre-ressources-sante) — guía FHIR del ROR, de la Agence du Numérique en Santé | MIT (1.105 B) | *«Anclado en la spec del Estado, no en nuestra interpretación»* (mismo patrón que P3 con gematik) |
| APAC (Australia) | [hl7au/au-fhir-pd](https://github.com/hl7au/au-fhir-pd) — HL7 Australia, **push 2026-11-30** | MIT (1.062 B) | Perfil nacional vigente y activo |
| North America | [andrewallenbruce/provider](https://github.com/andrewallenbruce/provider) (NPPES/CMS) + [cyanheads/npi-providers-mcp-server](https://github.com/cyanheads/npi-providers-mcp-server) (**ya es servidor MCP**) + [klaritylabs-us/klarity-exhibit-18-plan-net-directory](https://github.com/klaritylabs-us/klarity-exhibit-18-plan-net-directory) (valida `PractitionerRole` de Da Vinci Plan-Net) | MIT / Apache-2.0 / MIT | NPI y especialidades NUCC ya resueltos; coste de arranque mínimo |

⚠️ **No prometer credencialización sobre esto.** Un directorio dice *quién está registrado*; la
credencialización **verifica en fuente primaria** contra registros cerrados. Son dos cosas y el
cliente las confunde — separarlas explícitamente en la propuesta es lo que evita un compromiso
imposible de cumplir.

### P45 — Puerta de licencia, 9ª regla: el manifiesto del lenguaje es BIDIRECCIONAL

Extensión del script `licence-gate.sh` de P8 y del P18 (*puerta consciente del lenguaje*). El pase
financiero registró el manifiesto de R ocultando un **GPL-3** como falso «sin licencia». Este pase
lo encuentra ocultando un **MIT usable**, y por tanto la regla cambia de forma:

```bash
# Regla 9 — el manifiesto del lenguaje. El TAMAÑO DEL FICHERO YA NO IDENTIFICA: ORDENA LEER.
# Caso canónico medido en c15: andrewallenbruce/provider
#   API de GitHub ....... NOASSERTION        (falso)
#   LICENSE ............. 53 B, "YEAR:" + "COPYRIGHT HOLDER:"   (no es una licencia)
#   DESCRIPTION ......... "License: MIT + file LICENSE"         <-- la verdad
#   LICENSE.md .......... texto MIT completo, 1 KB              <-- y su texto
check_manifest_licence() {
  slug="$1"; branch="${2:-main}"
  lic=$(curl -sf "https://raw.githubusercontent.com/$slug/$branch/LICENSE") || lic=""
  sz=${#lic}
  # Un LICENSE corto con relleno de plantilla NO es una licencia: es una orden de leer.
  if [ "$sz" -le 200 ] && printf '%s' "$lic" | grep -qE '^(YEAR|COPYRIGHT HOLDER):'; then
    echo "[regla 9] $slug: LICENSE de ${sz}B es relleno de plantilla -> leer manifiesto"
    curl -sf "https://raw.githubusercontent.com/$slug/$branch/DESCRIPTION" | grep -i '^License:'
    curl -sf "https://raw.githubusercontent.com/$slug/$branch/LICENSE.md" | head -3
    return 0
  fi
  return 1
}
# Manifiestos por lenguaje donde la licencia puede vivir fuera de LICENSE:
#   R -> DESCRIPTION | Python -> pyproject.toml/setup.cfg | Node -> package.json
#   Rust -> Cargo.toml | Java -> pom.xml | .NET -> *.csproj
```

**Lo que cambia en el método, y es lo más reutilizable del pase:** las ocho reglas anteriores de la
puerta existían para **no asumir un riesgo** (no incorporar copyleft sin saberlo). Ésta es la
primera que existe para **no perder un activo**. Un falso «sin licencia» tira a la basura, en este
caso, un wrapper **MIT de 32★ con push de hace nueve días** sobre el registro nacional de
profesionales de EEUU. Coste del defecto: oportunidad, no riesgo — y por eso ninguna sonda
orientada a riesgo lo habría detectado nunca.

## Pase 2026-12-01 (c16) — patrones del plano de la cadena de suministro (P37–P39)

### P37 — La puerta de elegibilidad territorial: se evalúa ANTES de la arquitectura

**El problema.** `msupply-foundation/open-msupply` es el LMIS abierto más serio del plano (45★,
35 forks, push 2026-11-30) y su licencia **no es una licencia de software al uso**: la
`MSUPPLY OPEN SOURCE LICENSE / LOW INCOME AND MIDDLE INCOME ECONOMIES` v1 (6.274 B, febrero de
2023) concede derechos **solo** cuando el propósito y el uso es atender a personas que viven en
territorios que el **Banco Mundial** clasifica como de **ingreso bajo o medio**.

**Por qué es un patrón y no una nota.** Es la primera licencia de esta KB cuya validez **no
depende del código ni del cliente, sino del país del paciente**, y se evalúa contra una lista que
el Banco Mundial **reemite cada 1 de julio**. Dos encargos idénticos, con el mismo código y el
mismo comprador, caen a lados distintos de la frontera según dónde viva el beneficiario.

**El procedimiento, en este orden:**

1. **Determinar el territorio del BENEFICIARIO del servicio de salud**, no el domicilio del
   cliente ni el del equipo de entrega. La licencia habla de «personas que viven en» el territorio.
2. **Consultar la lista vigente del Banco Mundial** (ciclo FY27, en vigor del 2026-07-01 al
   2027-06-30; umbral de ingreso alto: **> 14.375 USD** de RNB per cápita por método Atlas).
3. **Si el territorio es de ingreso alto, NO HAY CONCESIÓN.** No es «copyleft con condiciones»,
   no es «hay que publicar las modificaciones»: es **ausencia total de permiso**. No se clona
   para ese encargo.
4. **Si es de ingreso bajo o medio**, la obligación de publicación es **más estricta que la AGPL**:
   la obra entera que contenga una modificación debe quedar **descargable por Internet para todas
   las personas**, no solo disponible para los usuarios del servicio.
5. **Comprobar la definición de «You»:** incluye **toda entidad bajo control común**. Para un grupo
   con filiales, el cumplimiento es de grupo, no de la sociedad que firma.
6. **Patentes y marcas quedan fuera** de la concesión: no se usa el nombre mSupply en el entregable.

**El corte concreto en LATAM, que es donde más importa** (lista del Banco Mundial de julio de 2026):

| Dentro de la concesión (ingreso medio) | Fuera de la concesión (ingreso alto) |
|---|---|
| Argentina, Brasil, México, Colombia, Perú, Ecuador, Bolivia, Paraguay | **Chile, Uruguay, Panamá** |

⇒ **La licencia parte la región en dos.** Un encargo de LMIS para un ministerio uruguayo o chileno
**no puede** apoyarse en open-mSupply; el mismo encargo en Argentina o Brasil sí. Es el caso más
claro que esta KB ha medido de por qué «la postura regional no se hereda»: aquí **no se hereda ni
dentro de una misma región**.

**Alternativa cuando la puerta cierra:** ERP generalista (Odoo / ERPNext) para ubicaciones, lotes y
caducidades + `gs1/gs1-syntax-engine` (Apache-2.0) + `openepcis/epcis-repository-ce` (Apache-2.0)
para el libro mayor regulatorio. Ver `verticals/solutions.md` (c16).

---

### P38 — La espina dorsal de trazabilidad 100 % permisiva, y el agente se escribe porque no existe

**Para qué.** Cumplir DSCSA (EE.UU.), FMD/EUDAMED (UE), NMPA/NHSA (China) o ANMAT (Argentina) con
una tubería que **no tiene una sola pieza copyleft** y que por tanto se puede entregar a un
cliente que rechaza AGPL.

**Las piezas, todas verificadas por bytes en este pase:**

| Función | Repo | Licencia | Por qué esta y no otra |
|---------|------|----------|------------------------|
| Leer/validar el código del envase | [gs1/gs1-syntax-engine](https://github.com/gs1/gs1-syntax-engine) | Apache-2.0 54★ | Es del **propio GS1**: la validación es la de la norma, no una reimplementación |
| Emitir simbología | [gs1/gs1-barcode-engine](https://github.com/gs1/gs1-barcode-engine) | Apache-2.0 41★ | La mitad emisora, mismo autor, misma licencia |
| Parsear AIs en servicios Go | [galenzo17/gs1-go](https://github.com/galenzo17/gs1-go) | MIT 2★ (push 2026-11-13) | **Sin dependencias**: entra en un sidecar sin arrastrar árbol |
| EPC URN ⇄ Digital Link | [openepcis/openepcis-epc-digitallink-translator](https://github.com/openepcis/openepcis-epc-digitallink-translator) | Apache-2.0 7★ | Java + Quarkus; el puente entre el identificador viejo y la URL nueva |
| Libro mayor de eventos | [openepcis/epcis-repository-ce](https://github.com/openepcis/epcis-repository-ce) | Apache-2.0 18★ (push 2026-11-28) | EPCIS **2.0**, el nivel que piden los reguladores actuales |
| …o en casa Microsoft | [louisaxel-ambroise/epcis](https://github.com/louisaxel-ambroise/epcis) | **Apache-2.0 en aviso corto de 560 B** 36★ (push 2026-11-23) | .NET 11, v1.x **y** 2.0. **Verificar la licencia por bytes: la API dice `NOASSERTION` y es falso** |
| Integridad sin blockchain | [openepcis/openepcis-event-hash-generator](https://github.com/openepcis/openepcis-event-hash-generator) | Apache-2.0 13★ | Hash canónico de evento: da no repudio sin los 81 prototipos de cadena de bloques |
| Resolver código → ficha | [gs1/GS1_DigitalLink_Resolver_CE](https://github.com/gs1/GS1_DigitalLink_Resolver_CE) | Apache-2.0 66★ | Comunidad oficial; sirve prospecto y lote al paciente y al inspector |
| Datos de prueba | [openepcis/epcis-testdata-generator](https://github.com/openepcis/epcis-testdata-generator) | Apache-2.0 8★ | Permite demostrar el piloto sin datos reales de paciente |

**El cableado:** lector/móvil → `gs1-syntax-engine` valida el *element string* → traductor a
Digital Link → **evento EPCIS** (`commissioning`, `shipping`, `receiving`, `dispensing`) escrito en
`epcis-repository-ce` → `event-hash-generator` sella cada evento → el Resolver CE publica la cara
consultable.

**La capa agéntica se escribe de cero, y eso es una decisión medida, no una carencia:**
`pharmaceutical supply chain agent LLM` = 0 y `medical supply chain MCP` = 0, así que **no hay nada
que adoptar ni con lo que competir**. Los tres trabajos del agente, en orden de valor demostrable:

1. **Conciliación de excepciones.** El evento que no cuadra (recepción sin envío previo, lote
   duplicado, salto de custodia) es hoy trabajo manual de un técnico. Entrada: consulta EPCIS 2.0.
   Salida: expediente con la cita del evento. **Es el único de los tres que se puede facturar por
   caso evitado.**
2. **Verificación de sospecha de falsificación.** La ley obliga a responder a una solicitud de
   verificación; el agente redacta la respuesta citando los eventos, y **no decide** — el
   dictamen queda en el farmacéutico responsable.
3. **Previsión de rotura de stock.** `stockout forecasting health` = 18 repos **todos a 0★ y sin
   licencia**: hay que construirlo, y el histórico de eventos EPCIS ya es la serie temporal.

**Lo que NO se compone, declarado:** `OpenLMIS` (AGPL-3.0 **y app web**: alojarla cede fuente ante
los usuarios), `openboxes/openboxes-mobile` (**sin fichero de licencia**: sin concesión no hay
derecho de redistribución), `msupply-cold-chain` (GPL-3.0 y **parado desde 2025-08**),
`mick-schroeder/RxShortages` (GPL-3.0 y **parado desde 2012**).

---

### P39 — La frontera EPL-1.0: el único copyleft del plano que sí se puede industrializar

**Por qué merece patrón.** `openboxes/openboxes` es el incumbente abierto del plano (938★, 521
forks, push 2026-11-30) y **EPL-1.0 es banda de licencia nueva en esta KB**. Confundirla con la
AGPL cuesta un proyecto; confundirla con MIT cuesta un incumplimiento.

**Lo que EPL-1.0 permite y lo que exige:**

- Es copyleft **débil y por FICHERO**, no por obra: módulos propios en una obra mayor **pueden**
  permanecer cerrados.
- Trae **concesión expresa de patente**, que ni MIT ni BSD dan.
- Lo que se **modifique** de un fichero EPL hay que ofrecerlo bajo EPL.

**El procedimiento:**

1. **No se bifurca el núcleo.** Toda extensión entra por los puntos de integración de OpenBoxes y
   por módulos nuevos en ficheros nuevos.
2. **El agente vive fuera del proceso**, contra la API: así su código no es obra derivada por
   ningún criterio, y la frontera es la misma que P13 usa para AGPL.
3. **Inventario de ficheros tocados** desde el primer día: la obligación EPL se evalúa fichero a
   fichero, así que la lista *es* el expediente de cumplimiento.
4. **El cliente móvil queda fuera del alcance.** `openboxes-mobile` tiene push del mismo día que el
   núcleo y **ningún fichero de licencia** en 4 ramas × 7 nombres: se puede usar tal cual, **no**
   derivar ni redistribuir.

**Combinación recomendada:** OpenBoxes (EPL-1.0) como WMS + la espina P38 (Apache-2.0/MIT) como
capa regulatoria **al lado**, nunca dentro. Resultado: el cumplimiento normativo queda en código
permisivo y reutilizable entre clientes, y el copyleft se queda confinado al almacén.

## Pase 2026-12-01 (c17) — recetas del plano del registro civil (P46-P49)

### ⚠️ Nota de numeración — leer antes de añadir un patrón a este fichero

Este fichero usa **dos niveles de encabezado para la misma serie**: `## P1`-`## P12` y
`### P13`-`### P45`. Un censo anclado en `^## P` responde **«máximo P12»** cuando el máximo real es
**P45**; y `tail` sobre los encabezados devuelve **orden de fichero, no numérico**. La regla
correcta es:

```
grep -oE '^#{2,4} P[0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1
```

**Este pase numera P46-P49 desde el máximo verdadero (45).** Haberse fiado de `^## P` habría
creado cuatro colisiones nuevas.

**Defecto preexistente, documentado y NO arreglado a ciegas:** hay **siete IDs duplicados** —
**P25, P26, P27, P28, P37, P38 y P39 aparecen dos veces cada uno** — porque un pase anterior
reinició la secuencia en vez de continuarla. **No se renumeran** porque las referencias existentes
en esta KB (p. ej. «la espina P38» citada en `intel/market.md`) **resuelven a uno de los dos
ocupantes**, y hay que leer cada referencia para saber a cuál. Renumerar sin leerlas rompería las
que hoy funcionan. *(Nota: la serie `P31`/`P33`/`P37`/`P39` del lado `intel/` es una serie
DISTINTA de reglas de negocio y no colisiona con ésta salvo en el nombre.)*

### P46 — El libro mayor de evidencia de mortalidad VRDR (North America)

**Problema:** una jurisdicción tiene que pasar de *pre-certificación* a *producción en vivo* contra
el NCHS, y lo que se discute en una auditoría no es si el software funciona, sino **qué se envió,
cuándo, y si validaba en ese momento**.

**Piezas, todas verificadas por bytes:**
- [nightingaleproject/vrdr-dotnet](https://github.com/nightingaleproject/vrdr-dotnet) **Apache-2.0**
  (11.351 B `9f2822819277`) — produce/consume VRDR y **convierte a/desde IJE**. Push 2026-11-30.
- [nightingaleproject/canary](https://github.com/nightingaleproject/canary) **Apache-2.0** — **la
  puerta dura**: verificador de sintaxis, generador de registros y conversor IJE.
- [nightingaleproject/Reference-NCHS-API](https://github.com/nightingaleproject/Reference-NCHS-API)
  **Apache-2.0** — contra qué se integra.
- [nightingaleproject/VRDR_javalib](https://github.com/nightingaleproject/VRDR_javalib) **Apache-2.0**
  si el EDRS de la jurisdicción es Java.

**Cómo se cablea:** EDRS → adaptador propio → `vrdr-dotnet` (o `VRDR_javalib`) → **`canary` como
puerta de CI que bloquea el envío si no valida** → `Reference-NCHS-API` en pruebas → API real del
NCHS con reintentos idempotentes y acuses. Cada envío deja una **instantánea inmutable y fechada**
del *bundle*, su veredicto de `canary` y el acuse recibido.

**La regla dura, y es la misma que P58 de automotive para el `.DDD`:** un registro **que no valida
no es un registro débil, no es un registro**. No se envía y no se cuenta como enviado.

**Lo que NO se usa:** `nightingaleproject/nightingale` (el prototipo de EDRS del propio regulador)
**no tiene fichero de licencia** — probado sobre 2 ramas × 11 nombres y sobre el árbol completo.
Sirve como lectura de diseño, **no** como código a incorporar.

**Decir por escrito en el SOW:** el entregable **no es un EDRS certificado**; es el puente y la
evidencia. La certificación la obtiene la jurisdicción.

### P47 — El workflow de escrutinio del *medical examiner* (EMEA, Inglaterra y Gales)

**Problema:** desde el **9-sep-2024** ninguna muerte no derivada al *coroner* puede registrarse sin
**revisión independiente**, y **no existe ningún repositorio abierto de esa capa**. Es el único
hueco del plano donde hay deber estatutario, cero incumbente abierto y **precedente de licencia del
propio Estado** (ONS y HMPO publican en **MIT**).

**Piezas:**
- [ONSdigital/crvs.pkg](https://github.com/ONSdigital/crvs.pkg) **MIT** (1.068 B `8e8264456814`) —
  producción de estadística vital, para el extremo de salida.
- [HMPO/death-registration](https://github.com/HMPO/death-registration) **MIT** (1.105 B
  `6dc768320ae8`, *Crown Copyright*) — **referencia de forma y de licencia**, no base: son 14
  ficheros y **no es un EDRS**.
- El *workflow* propio: cola de casos, registro de la revisión y de quién la hizo, derivación al
  *coroner*, emisión del MCCD nuevo y **traspaso al registrador con sello de tiempo**.

**El requisito que decide la arquitectura:** el plazo de cinco días del informante corre **desde
que el registrador recibe el MCCD del *medical examiner***, no desde la muerte. ⇒ **el evento que
hay que instrumentar es la RECEPCIÓN por el registrador**, y es el único reloj que importa.

**Y la trampa de alcance:** Gales opera un **servicio centralizado** y Inglaterra **oficinas
locales múltiples**. Un diseño con un solo punto de integración **vale para Gales y no para
Inglaterra**. Presupuestar **dos topologías desde el día uno**.

**Licencia del entregable:** MIT, por precedente del propio cliente estatal.

### P48 — El conciliador hospital ⇄ portal CRS, con evidencia de lo no transmitido (APAC, India)

**Problema:** el registro en el **portal CRS** es obligatorio desde el **1-oct-2023** y el
certificado digital es la prueba única, pero el portal **se congela y demora** (reportes en Bihar,
Nagaland y Uttar Pradesh; 23 estados y 6 UT migrados). El hospital queda con un deber que depende
de un sistema que no controla.

**Lo que NO se construye:** una reimplementación del CRS. Es el error que **P39** predice para un
regulador que publica **un portal** en vez de un formato: no hay esquema contra el que programar y
una implementación correcta **sigue siendo no conforme**.

**Lo que sí se construye:** la capa del lado del hospital —
1. generación del **certificado de causa de muerte** que la norma exige entregar al registrador
   (con copia al familiar), usando `cyanheads/medical-codes-mcp-server` (**Apache-2.0**) o
   `stabgan/mcp-icd10` (**MIT**, y **funciona offline**, que es lo que importa en distrito rural)
   **sólo para sugerir y validar códigos**;
2. **cola de transmisión idempotente** con reintentos y conciliación contra el acuse del CRS;
3. **reporte de excepciones** —no un cuadro de mando— que diga **qué quedó sin transmitir, desde
   cuándo y con qué error**, con instantáneas fechadas, porque el hecho que se discute después es
   *«esto se intentó enviar en esta fecha y el portal no respondió»*.

**Medición previa que ya existe y conviene reutilizar:**
[hssling/india-crs-registration-timeliness](https://github.com/hssling/india-crs-registration-timeliness)
(**MIT**, 0★) mide **completitud y oportunidad** del registro: sirve de línea base del encargo.

**Alcance:** **por estado, nunca por país.** Misma lección que el plano de VAHAN en automotive.

### P49 — La tubería de autopsia verbal para registro sin certificación médica (LATAM / APAC / global)

**Problema:** donde no hay médico que certifique, la causa de muerte se obtiene por **autopsia
verbal**: una entrevista estructurada que un algoritmo convierte en causa probable. Es el único
camino del plano para la mayoría de muertes del mundo, y su pila tiene **un riesgo de licencia
real en la cabeza**.

**Piezas, con la ubicación de cada concesión:**
- **Instrumento:** [SwissTPH/WHO-VA](https://github.com/SwissTPH/WHO-VA) — Instrumento OMS 2022 como
  **XLSForm de ODK**. **SIN LICENCIA** (7 ficheros, 23 forks). ⇒ **obtener permiso expreso de la
  OMS/SwissTPH antes de redistribuirlo en un entregable.** No es un detalle: es el cuestionario.
- **Recogida:** [getodk/collect](https://github.com/getodk/collect) + [getodk/central](https://github.com/getodk/central),
  ambos **Apache-2.0** (10.493 B `c93c2d53df30`, **bytes idénticos**). Sin restricción en el
  entregable; `collect` es Android y **offline**.
- **Algoritmo — usar los puertos PYTHON, no la pila R:**
  [verbal-autopsy-software/interva](https://github.com/verbal-autopsy-software/interva) y
  `pyinsilicova` / `pyCrossVA`, **GPL-3.0 de forma uniforme**.
- **Orquestación:** [verbal-autopsy-software/openva_pipeline](https://github.com/verbal-autopsy-software/openva_pipeline)
  **GPL-3.0** (ODK → algoritmo → DHIS2) y
  [verbal-autopsy-software/DHIS2_VA_program](https://github.com/verbal-autopsy-software/DHIS2_VA_program)
  **GPL-3.0** (metadatos del programa DHIS2; la licencia está en **`LICENCE.txt`**).

**La razón EXPLÍCITA de preferir Python sobre R, y es el aporte de este pase:** la cabeza de la pila
R, **`openVA`, declara `License: GPL-2` en su `DESCRIPTION`** (no tiene fichero de licencia), igual
que `InSilicoVA` y `Tariff`; pero **`InterVA4` e `InterVA5` son GPL-3**. **GPL-2-sólo y GPL-3 son
mutuamente incompatibles**, así que la pila R **mezcla las dos versiones dentro de su propio grafo
de dependencias** y nadie lo ha resuelto en el repositorio. Además **`nbc4va`, dependencia declarada
de `openVA`, es un slug MUERTO** en GitHub. Los puertos Python son **GPL-3 uniforme** ⇒ **menos
superficie legal y menos arqueología**.

**Arquitectura obligada por el copyleft:** todo el algoritmo es **GPL-3**, luego **servicio
separado consumido por API**, nunca vendorizado en un entregable propietario. Es el patrón P2 de
esta KB y aquí no hay excepción posible.

**Salida:** la causa probable que produce la autopsia verbal es **estadística, no un certificado**.
Alimenta `opencrvs-core` (**MPL-2.0**) como notificación y alimenta la estadística vital; **no
emite el acto jurídico**. La frontera de todo este plano, repetida porque es legal y no
prudencial: **el agente calcula, ordena y propone; el certificador humano y el registrador
emiten.**

## Pase 2026-12-02 (c18) — recetas del plano de la ambulancia (P50-P53)

### ⚠️ Nota de numeración — sigue vigente la del pase c17
El máximo real se recalculó con el ancla correcta (`grep -E '^#{2,4} ' | grep -oE '\bP[0-9]+'`, que
sí ve los encabezados con el marcador 🆕 delante del id) y es **P49**, sobre **67 encabezados con
49 ids distintos**: hay **21 ids duplicados** (`P8, P13, P16, P17, P20, P21, P24, P25, P26, P27,
P28, P29, P32, P37, P38, P39, P40, P41, P45, P46, P49`). **No se renumeran a ciegas** porque las
referencias cruzadas de otros ficheros resuelven a los ocupantes anteriores. Este pase numera
**P50-P53 desde el máximo real**.

### P50 — El pre-vuelo de conformidad Schematron, vendido como servicio y NO como ePCR (North America)
**El error de alcance que evita:** vender «un ePCR» en EE. UU. En ese tramo sólo transmite software
que haya pasado la prueba del **NEMSIS TAC**, esté listado como *Compliant Software for EMS
Agencies* y **vuelva a certificarse en cada versión mayor**; encima hay puerta estatal propia
(New Hampshire exige compatibilidad propia; **Alabama ≥90 % de paso sobre 50 ePCR de prueba**;
Georgia obliga a cumplir el Schematron nacional **y** el de Georgia a la vez).
**Cómo se cablea:**
1. **Modelo de datos y vocabulario:** tomar el modelo de
   [cmertz11/OpenTraumaRegistry](https://github.com/cmertz11/OpenTraumaRegistry) (MIT 1.068 B
   `accd2c10286b`) **como referencia de dominio, no como base de código** (abandonado desde 2022-12-08).
2. **Lectura del dato real:** [Jython1415/zolltools](https://github.com/Jython1415/zolltools)
   (MIT 1.065 B `678e47b21a1f`) para parsear el *Public-Release Research Dataset*. **Planificar el
   calendario contando la solicitud**: no se descarga, se pide por formulario y la primera petición
   es de **un solo año**.
3. **El entregable:** el banco de 50 ePCR sintéticos, el informe de tasa de paso contra el Schematron
   nacional **y** el estatal, y **el dictamen legible de por qué fallaría cada registro**. Es
   literalmente el artefacto que Alabama exige y que ningún repo abierto produce.
4. **Transporte y despacho, si el cliente lo pide en el mismo encargo:**
   [Resgrid/Core](https://github.com/Resgrid/Core) (Apache-2.0: enlazable en producto propietario,
   **con concesión de patentes**).
**Cláusula obligatoria en el SOW:** «el entregable no es software de recogida certificado y **no
transmite** al repositorio estatal ni nacional». Quien transmite es el proveedor certificado.
**Riesgo a declarar:** las reglas y umbrales citados son **fuente secundaria** (`nemsis.org` no
resuelve desde la sesión); se reverifican contra el regulador y el boletín del estado antes de firmar.

### P51 — El conciliador de *handover* que reparte la causa del retraso (EMEA, Reino Unido + Alemania)
**El hueco exacto:** NHS England publica la serie de **retrasos de entrega en la puerta del
hospital**; esa serie **mide la consecuencia y no reparte la causa**. Todo lo abierto que la toca son
análisis **sin licencia** ([etidojoseph/nhs-ambulance-handover-analysis](https://github.com/etidojoseph/nhs-ambulance-handover-analysis),
[bairdj/ambstat](https://github.com/bairdj/ambstat)).
**Cómo se cablea:**
1. **Anclar en la especificación, no en el espejo:** modelar el intercambio con
   [IHE/EMS](https://github.com/IHE/EMS) (CC-BY-4.0 18.656 B `9e5f1b3c610b`), que es la vía
   documentada ambulancia→hospital. **No depender de**
   [uk-gov-mirror/nhsdigital.FHIR-R4-AMBULANCE-DATA-SET](https://github.com/uk-gov-mirror/nhsdigital.FHIR-R4-AMBULANCE-DATA-SET):
   es **espejo de un tercero, sin licencia** ⇒ riesgo de procedencia. Pedir la fuente al NHS.
2. **Los dos sellos de tiempo que son el producto:** llegada del vehículo y **traspaso de
   responsabilidad clínica**, cada uno con su origen y su firma, para poder demostrar qué tramo es de
   la ambulancia y qué tramo del hospital.
3. **Si el cliente es alemán y no hay interfaz:** `BOSWatch`
   ([Schrolli91/BOSWatch](https://github.com/Schrolli91/BOSWatch), GPL-2.0) **documenta** cómo se
   obtiene el despacho por SDR. **Se usa como prueba de que la interfaz falta —argumento de
   negociación con la Leitstelle— no como componente del entregable** (GPL-2.0 + captación de radio).
4. **Presentación operativa:** `SituationBoard` (AGPL-3.0 34.523 B `0d96a4ff68ad`) **como servicio
   separado**, nunca enlazado.
**Frontera:** el sistema cronometra, concilia y evidencia; **el traspaso de responsabilidad clínica
lo hace y lo firma el clínico.**

### P52 — El triage auditable con monitor de deriva como entregable de primera clase (APAC, Corea + Nueva Zelanda)
**Por qué este patrón existe:** el substrato metodológico **ya está publicado y es permisivo**, e
incluye lo que casi ningún proyecto de triage entrega: **la medición de su propia degradación**.
**Cómo se cablea:**
1. **Modelo base:** [ohnaeun111/Pre_hospital_mortality](https://github.com/ohnaeun111/Pre_hospital_mortality)
   (MIT 1.067 B `00349037bb05`) — mortalidad con **sólo datos prehospitalarios**, que es la
   restricción real de la ambulancia.
2. **El entregable que lo hace defendible:**
   [yunjngchoi/concept-drift-pre-hospital-mortality](https://github.com/yunjngchoi/concept-drift-pre-hospital-mortality)
   (MIT) como **monitor de deriva temporal de concepto en producción**, con umbral y procedimiento de
   reentrenamiento escritos en el contrato.
3. **Adquisición de datos como decisión:**
   [ohnaeun111/Patient-Adaptive-…-RL](https://github.com/ohnaeun111/Patient-Adaptive-Information-Acquisition-for-Prehospital-Mortality-Prediction-Reinforcement-Learning)
   (MIT 1.067 B `831dccd84052`) para ordenar **qué dato pedir a continuación** — en una ambulancia el
   tiempo del paramédico es el recurso escaso.
4. **Dimensionado de flota:** [uoa-ems-research/JEMSS.jl](https://github.com/uoa-ems-research/JEMSS.jl)
   (Apache-2.0 11.357 B `c71d239df917`). Congelado desde 2024-06-28: **se fija la versión y se asume
   el mantenimiento**, no se supone upstream vivo.
5. **Estructuración de la llamada:** [alluriv2/911CallSight](https://github.com/alluriv2/911CallSight)
   (MIT 1.070 B `df951a93c8f5`). Para el relleno de campos, **reimplementar** el enfoque de
   `Prehospital_EMS_Slotfilling` (**sin licencia**, no forkear).
**⚠️ Lo que NO se puede decir en la propuesta:** que este cluster prueba adopción. Son **★≈forks
(18/17, 13/12, 13/12, 12/12)** ⇒ **una cohorte académica**. Se cita como **método publicado**, y el
cliente debe saber que la validación local es parte del encargo, no un supuesto heredado.

### P53 — El registro prehospitalario mismo, porque en LATAM no hay puerta que respetar (LATAM, Brasil)
**La inversión exacta de P50:** aquí **no existe régimen de proveedor certificado**, así que lo
vendible es precisamente lo que en EE. UU. está cerrado: **el registro de atención prehospitalaria**.
**Contra qué se compite de verdad:** no contra un proveedor acreditado, sino contra **la hoja de
papel y el cuadro de mando de consultoría** — y el cuadro de mando ya está hecho **cuatro veces**
([dashboard-atendimento](https://github.com/CarlosAlvesSantosJr/dashboard-atendimento),
[dashboard-samu-192](https://github.com/xleosamu-app/dashboard-samu-192),
[PORTAL-SAMU-192](https://github.com/lucivaldobarroso/PORTAL-SAMU-192),
[Ficha-de-Atendimento](https://github.com/demehtrio/Ficha-de-Atendimento---SAMU-192)), **ninguno con
licencia y ninguno por encima de 2★**. **No se entrega un quinto cuadro de mando.**
**Cómo se cablea:**
1. **Base de despacho:** `Resgrid/Core` (Apache-2.0) — la única que permite producto propietario.
2. **La capa de asignación de móviles:** el concepto de
   [valepsernadev/asignacion-moviles-mvp](https://github.com/valepsernadev/asignacion-moviles-mvp)
   (push 2026-11-28) es el más pertinente de la región, y **está SIN FICHERO DE LICENCIA** ⇒
   **se reescribe, no se forkea.** Dejarlo por escrito en el acta de arquitectura.
3. **Registro clínico de la intervención:** modelo de dominio de `OpenTraumaRegistry` (MIT) +
   narrativa asistida; para la narrativa, resolver antes la concesión de
   [paramedic-narrative-skill](https://github.com/The-Paramedic-Foundation/paramedic-narrative-skill)
   **por correo con The Paramedic Foundation** (su `LICENSE.md` de 2.521 B es un **resumen escrito a
   mano** de CC BY 4.0, no el texto operativo de ~18.650 B).
4. **Lo que NO se mete en el alcance:** el triage hospitalario por Protocolo de Manchester. Hay cinco
   repos brasileños, **todos docentes, 1-2★ y sin licencia**, y además **es dentro del hospital**: es
   otro plano.
**Frontera y alcance:** el agente transcribe, estructura, sugiere protocolo y ordena prioridad; **el
paramédico decide y firma.** Y el alcance se contrata **por municipio o consorcio**, no «por el
SAMU»: el SAMU 192 es una red de centrales regionales, el mismo error de escala que el PJe en legal
y el MNI por tribunal.

## Pase 2026-12-02 (c19) — recetas del plano del órgano (P54-P57)

Numeración verificada ANTES de escribir con la regla de c17 (anclada a todos los niveles de
encabezado, no sólo `^## P`): `grep -oE '^#{2,4} ?P[0-9]+' | grep -oE '[0-9]+' | sort -n | tail -1`
⇒ **máximo real P53**. Este pase usa **P54-P57**.
**Defecto preexistente NO TOCADO a propósito:** los números **25, 26, 27, 28, 37, 38 y 39 están
DUPLICADOS** (c12 reusó P25-P28 y c16 reusó P37-P39). Se honra la orden de arreglarlo en un pase
dedicado, porque renumerar patrones de otro pase rompe las referencias cruzadas. **SIGUE PENDIENTE.**

### P54 — El simulador de contrafactual de asignación (el entregable central de este plano)
**Problema que compra el cliente:** un organismo de asignación o un ministerio quiere cambiar una
regla (umbral de edad, peso del tiempo de espera, radio geográfico) y **no puede experimentar con
pacientes reales**.

**Por qué este patrón y no un «agente»:** la lista única es custodia legal y no se toca. El
contrafactual sí, y ya existen tres implementaciones de referencia en tres jurisdicciones.

**Receta concreta:**
1. **Base:** [jojal5/KidneyAllocation.jl](https://github.com/jojal5/KidneyAllocation.jl) (**MIT**
   1.133 B `fac42fd27809`) — es el único de los tres simuladores con **licencia permisiva**, trae el
   score combinado real de **Transplant Québec**, tipaje HLA en enteros compactos y chequeo ABO.
   Julia, así que el barrido de parámetros es rápido sin reescribir el núcleo.
2. **Referencia de reglas para EMEA:**
   [hansdeferrante/Eurotransplant_ETKidney_simulator](https://github.com/hansdeferrante/Eurotransplant_ETKidney_simulator)
   implementa ETKAS **y** ESP desde 2021 y está **validado contra resultados reales 2021-2024**.
   **⛔ NO TIENE LICENCIA: leedlo como ESPECIFICACIÓN del comportamiento esperado, no lo copiéis.**
   **Acción de coste casi nulo y retorno máximo: pedid al autor que añada un `LICENSE`.** Hasta
   entonces, reimplementad las reglas (que son públicas) sobre la base MIT del punto 1.
3. **Normalización HLA de entrada:**
   [nmdp-bioinformatics/py-ard](https://github.com/nmdp-bioinformatics/py-ard) (**LGPL-3.0**, 20★/17f,
   push 2026-11-21). Reducción ARD antes de comparar tipajes. **LGPL ⇒ enlazable** desde servicio
   propietario sin contaminar, que es exactamente por qué este repo es la mejor noticia del plano.
4. **Scoring de donante auditable:** [cran/kidney.epi](https://github.com/cran/kidney.epi)
   `ktx.kdpi.optn()` para KDRI/KDPI **con el algoritmo OPTN y tablas 2014-2024**, y
   [johnasher/transplantr](https://github.com/johnasher/transplantr) para los índices **del RU**
   (UK-KDRI 2012 y 2019, UK-KRRI). ⚠️ `transplantr` está **sin push desde 2022-06-01**: fijad el
   commit y copiad los tests.
5. **Entregable:** no el simulador — **el informe de cambio de política**: para cada regla candidata,
   el delta en tiempo de espera por cohorte, en descarte de órgano y en equidad, **con el arnés de
   validación contra los años reales ya pasados** (es lo que hace citable al de Eurotransplant).

**Puerta de licencia:** MIT (base) + LGPL (enlace) = **integrable en producto cerrado**. Si tocáis
`ELAS`, `swt` o `kidney_solver` entráis en **GPL**; si tocáis `EXAM`, en **AGPL** y el servicio
arrastra el código. Ver P57.

### P55 — Optimizador de intercambio cruzado (KPD) con la frontera de licencia respetada
**Problema:** maximizar trasplantes en un programa de donación cruzada (ciclos cerrados + cadenas de
donante altruista) es un ILP, no un modelo de lenguaje.

**Receta:**
1. **Núcleo permisivo:** [sukolsak/kpd_opt](https://github.com/sukolsak/kpd_opt) (**MIT** 1.077 B
   `e7bb9ebb6ac0`), que implementa cadenas largas de Anderson et al. (2015).
2. **Para LATAM, arrancad ya calibrado:**
   [armandocantovar-a11y/kpd-mexico-optimizer](https://github.com/armandocantovar-a11y/kpd-mexico-optimizer)
   (**MIT** 1.077 B `ec02bacec9bc`, push **2026-11-25**) — ILP con **HiGHS de scipy** y
   **distribuciones epidemiológicas mexicanas**. Es prototipo con datos sintéticos: **reemplazad la
   distribución, conservad el modelo.**
3. **Referencia de algoritmos (NO de código):**
   [JohnDickerson/KidneyExchange](https://github.com/JohnDickerson/KidneyExchange) (**GPL-2.0**
   18.376 B `07cb855f792a`) aporta solvers *failure-aware* y *fairness-aware* y simulador dinámico, y
   [jamestrimble/kidney_solver](https://github.com/jamestrimble/kidney_solver) (**GPL-2.0** 18.049 B
   `f148a40cd03c`, 9★/**12f** — más forks que estrellas) es el matching que otros declaran reutilizar.
   **GPL-2 ⇒ servicio aislado detrás de una API, nunca librería enlazada en el producto.**
4. **Honestidad que hay que trasladar al cliente:** el README de `KidneyExchange` dice que **NO es el
   código del UNOS KPD Pilot Program**. Nadie debe prometer paridad con producción.
5. **Entregable:** el optimizador + **el informe de sensibilidad** (cuántos trasplantes más por
   longitud de cadena permitida y por tasa de fallo de emparejamiento asumida).

### P56 — El auditor de decisión de oferta de órgano (y por qué NO es un decisor)
**Problema:** un centro quiere apoyo para aceptar o rechazar una oferta. La tentación es un
clasificador. **La evidencia de 2026 dice que no vale todavía:** los mejores modelos de aceptación
«no aportarían beneficios claros ni equitativos sobre la política vigente» (Martinez et al.,
*Journal of Transplantation* 2026), y la pregunta viva es **cuándo decidir, diferir o desviarse**
(arXiv 2610.39045).

**Receta —vendedle el auditor, no el oráculo (misma forma que P9 y el «rastro de prueba» de la KB):**
1. **Entrada normalizada:** `py-ard` (HLA) + `kidney.epi` (KDPI/KDRI OPTN).
2. **Contrafactual:** P54 para responder «¿qué habría pasado con la regla vigente?».
3. **Capa de decisión:** un modelo **con abstención explícita** — tres salidas (*decidir / diferir /
   desviarse*) y no dos. Registrad **siempre** la recomendación, la confianza, las características
   que la mueven y **la acción humana final**.
4. **Lo que se entrega:** el **expediente auditable** por oferta — práctica actual vs previsión
   asistida, con la divergencia explicada. Es literalmente lo que la revisión de hepático de 2026
   define como objetivo correcto.
5. **Trampa documentada:** el `TOPHAT` de corazón (20 características, >78.000 donantes potenciales)
   es **herramienta web cerrada**. Sirve de referencia de alcance, **no** de dependencia.
6. **Nunca:** automatizar el rechazo. En este plano la salida del modelo no es el acto; **el acto es
   del clínico y el entregable es la prueba de que se razonó.**

### P57 — Puerta de licencia que lee BYTES (ampliación obligatoria de P8/P11 con dos defectos nuevos)
Este plano rompió la puerta de licencias de la KB **en los dos sentidos opuestos**, así que P8 queda
ampliado con dos comprobaciones nuevas. **Las dos son reproducibles aquí.**

1. **⛔ `NOASSERTION` NO SIGNIFICA «SIN LICENCIA». Leed el fichero antes de descartar.**
   [enriqew/transplant-atlas](https://github.com/enriqew/transplant-atlas) **tiene MIT verbatim**
   (1.214 B `b325763ef50d`) y la API dice `NOASSERTION`, **porque añadió al final**: *«This license
   covers the source code only. The upstream data sources retain their own licenses»*. El mantenedor
   hizo **lo correcto** —separar licencia de código de licencia de datos— y el detector lo penalizó.
   ⇒ **Un gate que lea el campo de la API SUSPENDE AL CORRECTO.**
2. **⛔ UNA INSIGNIA NO ES UNA LICENCIA.** Cuatro agentes de este plano exhiben
   `[![License: MIT](https://img.shields.io/...)]` y **no tienen fichero**; dos enlazan la insignia a
   **`](LICENSE)`, que no existe en el repo**. Una fuente secundaria ya publicó «MIT-licensed» leyendo
   la insignia. ⇒ **Un gate que lea el README APRUEBA AL VACÍO.**

**Implementación del gate (y los tres anclajes que hay que copiar literalmente):**
```bash
# 1) escalera anclada a segmento de ruta y fin de nombre. NUNCA incluyáis 'notice':
#    casa ficheros FUENTE (src/.../notice.ts) y da falsos 'TIENE LICENCIA'.
find . -path ./.git -prune -o -type f -print | sed 's|^\./||' \
  | grep -iE '(^|/)(licen[cs]e|copying|unlicense)([.-][a-z0-9]+)?$'

# 2) identidad por HASH, no por tamaño: (etiqueta, tamaño) NO identifica un fichero.
sha256sum LICENSE | cut -c1-12

# 3) 'MIT' anclado. Sin anclar casa liMITations / perMITted / comMITted / transMITs
grep -nE '(^|[^a-zA-Z])MIT([^a-zA-Z]|$)' README.md
```
**Reglas de veredicto:**
- Cero coincidencias de la escalera **en todo el árbol** + sin campo `license` en manifiesto ⇒
  **NO ADOPTABLE**, aunque el README grite MIT.
- **Mirad el manifiesto antes de declarar un hueco** — y en las **tres** direcciones que la flota ya
  documentó: puede **conceder** (`cran/kidney.epi`: `License: LGPL (>= 2)` sin fichero), puede
  **negar** (plano financiero: `"private": true` sin campo `license`) y puede **redirigir**
  (`Swisstransplant/swt`: `License: file LICENSE`).
- **`LICENSE`(LGPL) + `COPYING`(GPL) es UNA licencia LGPL-3**, no un dual: no escaléis la alarma.
- **Si el README y los bytes se contradicen, manda el fichero** (`py-gfe` dice LGPL y es GPL-3).
- **Prueba por bytes del linaje:** ficheros de licencia byte a byte idénticos entre dos repos
  (`KidneyExchange`/`OpenKPD`, GPL-2 18.376 B `07cb855f792a`) **confirman la relación de fork**.

## Pase 2026-12-04 (c20) — recetas del plano de la sangre (P58-P61)

Serie anclada con `grep -rnoE '(^|[^A-Za-z0-9])P[0-9]+'` sobre todo el repo: **máximo real P57**
(el único `P58` que aparecía era una referencia cruzada a **automotive**, no un id de healthcare).
⇒ este pase usa **P58-P61**.

### P58 — El envoltorio de interfaz entre dos BECS ya despejados (la ÚNICA superficie permisiva de Norteamérica)

**Por qué existe, y es un hecho regulatorio, no una opinión:** la FDA despeja interfaces *entre*
sistemas despejados como categoría propia. El 510(k) **BK241061** (`bexWISE API`) se describe
literalmente como algo que **«facilitates communication between 510(k) cleared Blood Establishment
Computer Systems (BECS)»**. ⇒ **existe un hueco legal para construir el cable sin construir el
dispositivo.**

**Cómo se cablea:**
1. **No toques el acto regulado.** Nada de compatibilidad, liberación de unidades ni liberación
   serológica: eso es el BECS Clase II (código de producto **MMH**).
2. **Capa clínica:** `hapifhir/hapi-fhir` (Apache-2.0, `c71d239df917`) para la petición y la
   administración junto a la cama.
3. **Capa de transporte/traducción:** tu conector, con la **frontera de dispositivo declarada en el
   propio README y en el código** (un módulo `boundary/` que no contiene ni una regla clínica).
4. **Capa de evidencia:** registro inmutable de cada mensaje traducido, porque es lo que se mira en
   una pre-submission.

**El entregable NO es el build, es el expediente**: el paquete de pre-submission que argumenta por qué
el conector no es un BECS, con `bexWISE` (BK241061) y el módulo de administración **BK241081** como
predicados de referencia. Eso es un encargo de semanas y cierra; el build solo, no.

**Aviso de alcance que hay que decir al cliente:** este patrón vale en EE. UU. **y la cuenta de
despejados no cuadra entre fuentes** — el aviso de propuesta de regla habla de **220 BECS y accesorios
despejados entre 1996 y diciembre de 2015** y un resumen ejecutivo de la FDA da **204 desde 1996**.
**Citad el rango con la fuente, no promediéis.** Primer 510(k) de BECS: **26 de agosto de 1996**.

### P59 — Banco de sangre regional fuera de EE. UU. sobre RedLink, con el identificador propio ASUMIDO

**La decisión de diseño que define la receta: NO afirmes ISBT 128.** El estándar es de pago y con
secreto comercial; afirmar conformidad sin ser licenciatario es exactamente el defecto de
`ag0738164-creator/life-saver-` (badge sin algoritmo).

**Cómo se cablea:**
1. **Columna:** `phanindra267/Hemovigilance` (**RedLink**, MIT, 1.078 B, 298 ficheros, 15 apps Django).
   Trae ya lo caro: trazabilidad vena-a-vena, bloqueo `select_for_update()` contra doble reserva en
   urgencias simultáneas, y la **compuerta de liberación del facultativo** (ninguna unidad entra en
   inventario disponible hasta que los 5 ensayos TTI —VIH, VHB, VHC, sífilis, malaria— están
   verificados como no reactivos).
2. **Identificador:** se conserva su esquema (`DNR-`, `BB-`, `CMPNT-`, `REQ-`) **y se encapsula detrás
   de una interfaz `UnitIdentifier`** de una sola implementación. Ese encapsulado es el trabajo que
   permite cambiar a ISBT 128 el día que el cliente pague la licencia, sin tocar el dominio.
3. **Cribado:** SENAITE u OpenELIS **sólo en implantación de país** (GPL-2.0 / MPL-2.0: no empotrables
   en producto propietario).
4. **Notificación al ministerio:** DHIS2 (**BSD-3-Clause**, la licencia más permisiva del substrato).
5. **Pronóstico:** se **REIMPLEMENTAN** las ideas útiles del enjambre, no se vendorizan —
   **9 de los 10 repos de esa capa no tienen fichero de licencia**, así que no hay derecho de
   redistribución. Las dos ideas que merecen reimplementarse: el **horizonte triple 24h/7d/30d por
   grupo sanguíneo** y el cruce de **demanda estacional con vida útil/caducidad**.

**Dónde aplica:** India (sobre o junto a eRaktKosh), Brasil, LATAM, EMEA fuera del circuito de
etiquetado. **Dónde NO: EE. UU.**, por P58.

### P60 — Puerta de CI de licencias, cuarta generación (amplía P8/P11/P57 con tres defectos nuevos)

Las tres generaciones anteriores miraban etiqueta, luego bytes, luego `NOTICE`. **Esta añade los tres
defectos medidos en este pase y uno es un fallo del propio matcher de la flota.**

```
# 1. Matcher corregido: captura también los ficheros NOMBRADOS COMO LA LICENCIA.
#    Sin esto, hispindia/his-bloodbank (gpl-3.0.txt) se declara "sin licencia" SIENDO GPL-3.0.
LICENSE_RE='^((licen[cs]e|copying|unlicense|notice)[^/]*|(a?gpl|lgpl|apache|mit|bsd|mpl|epl|cc0|cc-by|isc)[-_.0-9]*(\.(txt|md|rst))?)$'

# 2. Variante con cláusula AÑADIDA: la etiqueta dice MPL-2.0 y el fichero incorpora más.
#    openmrs/openmrs-core = 18.199 B frente a 15.977 B de otra MPL-2.0: +2.222 B = "Healthcare Disclaimer".
#    Se casa contra TEXTO AÑADIDO, nunca contra frases del corpus canónico (el error de enterprise 36:
#    3 falsos positivos de 4 por la línea 192 canónica de Apache y la 262 de GPL).
grep -n 'hereby incorporated into the terms' "$LIC"

# 3. Licencia de una DEPENDENCIA VENDORIZADA en la raíz (defecto Nº 15).
#    Ummar2005 trae la LICENSE y el README de PHPMailer: la etiqueta decía MIT, el fichero es LGPL-2.1.
#    La sonda que lo caza NO es el campo `name` (es PHP): son las URLs de TERCEROS dentro de la licencia/README.
grep -oE 'github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' "$LIC" README* | grep -v "$THIS_REPO"

# 4. Predicción de bytes de MIT como detector de manipulación (6/6 en este pase, residuo 0).
expected = 1057 + len(copyright_holder)
```

**Y la comprobación de conformidad declarada, que es nueva y no es de licencia pero va en la misma
puerta:** si el repo nombra un estándar **de pago** (ISBT 128, y por extensión cualquiera con cuota),
**exige la presencia del ALGORITMO, no del nombre** — para ISBT 128: dígito de control ISO 7064
MOD 37-2, tablas de estructura de datos, DataMatrix. Nombre sin algoritmo ⇒ **la fila se marca
«conformidad no sustentada»** y no entra en la KB como activo.

### P61 — El puente de notificación cruzada SoHO ↔ órganos (el único punto donde c19 y c20 se tocan POR LEY)

**El hecho, y es contraintuitivo:** el Reglamento SoHO **(UE) 2024/1938 EXCLUYE los órganos** de su
ámbito (art. 2, remitiendo a los puntos (h) y (q) del art. 3 de la **Directiva 2010/53/UE**;
considerando 26: por la **isquemia**). **Pero la frontera no es un muro:** las autoridades competentes
SoHO deben **enlazar su notificación de SAR/SAE con el sistema del artículo 11 de esa Directiva cuando
un donante de SoHO haya donado TAMBIÉN órganos.**

⇒ **Un sistema de este plano tiene que tratar un caso que su propio reglamento excluye.** Es el único
puente legal entre el plano del órgano (c19) y el de la sangre (c20), y **no lo cubre ningún producto
de los medidos en los dos pases.**

**Cómo se cablea:**
1. Un **evento de donante** con dos adscripciones posibles (SoHO / órgano) y la regla de que la
   coincidencia de donante **dispara notificación en los DOS regímenes**.
2. Interfaz explícita y **auditada** hacia el circuito del art. 11, con su propio registro: es un punto
   donde se cruzan dos autoridades y dos bases legales, así que la traza es el producto.
3. El código de trazabilidad del lado SoHO debe ser **«unique within the Union and machine-readable
   where feasible»** — obligación que el Reglamento impone **SIN NOMBRAR ISBT 128**. Ahí está la cuña
   comercial del plano: **la UE crea el deber y el único estándar maduro que lo satisface es de pago.**
4. Plazo real: el Reglamento **se aplica desde el 7 de agosto de 2027**, con **sanciones desde el
   7 de agosto de 2028** y un plazo de cumplimiento de **8 de noviembre de 2027** para ciertas
   entidades en el texto consolidado.

⚠️ **AVISO DE FUENTE, OBLIGATORIO ANTES DE COTIZAR:** ni el Reglamento 2024/1938 ni el de Ejecución
2025/1467 se pudieron leer en forma primaria en este pase (ver la nota de instrumento en
`intel/market.md`). Las citas vienen de la capa de búsqueda. **Verificad el articulado en el Diario
Oficial antes de fijar alcance contractual.** La afirmación de **retención de 30 años** que circula
viene de **una página de proveedor** y **NO está verificada: no la uséis.**

## Pase 2026-12-04 (c21) — recetas del plano del cribado neonatal (P62-P65)

Las cuatro usan **sólo repos verificados en este pase**: existencia por `git ls-remote`, licencia por
bytes vía `raw.githubusercontent.com`. Ninguna receta inventa un componente.

### P62 — Conciliador espécimen ↔ registro civil (el hueco limpio del plano)

**El problema, declarado por el propio regulador:** los datos demográficos que llegan con la tarjeta
de sangre seca están *«missing or inaccurate»* ([CDCgov/artemis](https://github.com/CDCgov/artemis),
README). Sin identidad correcta no se puede devolver el resultado a tiempo — y el plazo es de horas.

**Cómo se cablea:**
1. **Punto de partida, no de cero:** [CDCgov/artemis](https://github.com/CDCgov/artemis)
   (**Apache-2.0, 10.416 B verificados**) ya hace la comparación NBS ↔ registro civil sobre FHIR.
   Rails 5.1.4 + Docker + servidor FHIR. **Es Apache: se puede forkear y entregar.**
2. **Ingesta del mensaje:** [crs4/hl7apy](https://github.com/crs4/hl7apy) (**MIT**, 284★) parsea el
   HL7 v2 en que viaja el resultado de cribado.
3. **Terminología:** [DinhLucent/clinical-code-mapper](https://github.com/DinhLucent/clinical-code-mapper)
   (**MIT**) para el mapeo LOINC/SNOMED del analito.
4. **Persistencia de laboratorio:** [DIGI-UW/OpenELIS-Global-2](https://github.com/DIGI-UW/OpenELIS-Global-2)
   (**MPL-2.0**, 302★, pusheado hoy) como LIS. **Nunca el fork Bahmni (AGPL-3.0).**
5. **Capa agéntica:** un agente de **reconciliación de identidad** que proponga el emparejamiento y
   **escale a humano por debajo de un umbral de confianza**, dejando traza de cada decisión.

**Qué evidencia produce:** un registro por espécimen con *match / no-match / escalado*, su puntuación
y el tiempo hasta la resolución. **Esa traza es el entregable vendible**, porque es lo que convierte
«llegó mal» en una métrica de programa.

**Por qué es el hueco limpio:** `newborn screening LIMS` = **0 repos**, `newborn screening HL7` = **0**,
`LOINC newborn screening` = **0**. El único activo del mundo es el de Utah, es Apache-2.0, y **la API
de GitHub lo etiqueta `NOASSERTION`**, así que casi nadie lo encuentra.

### P63 — Puerta de licencia v9 del plano: el defecto que RECHAZA el mejor activo

**El defecto nuevo, y es de signo INVERSO a los 13 anteriores de esta KB.** Hasta ahora el patrón era:
un repo **presume** de una licencia permisiva que no tiene. Aquí ocurre lo contrario:

- [CDCgov/artemis](https://github.com/CDCgov/artemis): la API dice **`NOASSERTION`**. El fichero real
  es **Apache-2.0 completo y limpio** (10.416 B: cabecera Apache de 15 líneas + el texto canónico
  íntegro dentro de un bloque de código markdown). **Lo que rompe al detector es el envoltorio
  markdown y la línea de copyright de `Georgia Institute of Technology`** — un repo de la organización
  **CDC** cuyo titular es **Georgia Tech**, de origen contratado/académico.
- [Bahmni/OpenElis](https://github.com/Bahmni/OpenElis): la API también dice `NOASSERTION`. El fichero
  es un aviso **AGPL-3.0** de 853 B (forma de cabecera, no texto completo) **con un segundo titular**:
  *«The Original Code is OpenELIS Global code. Copyright (C) The Minnesota Department of Health»*.

⇒ **UNA PUERTA DE CI QUE FILTRE POR `spdx_id` HACE LAS DOS COSAS MAL A LA VEZ: RECHAZA EL ÚNICO
ACTIVO APACHE-2.0 DEL PLANO Y DEJA PASAR UN AGPL-3.0 COMO «SIN DETERMINAR».** Las dos son
NOASSERTION y son lo más permisivo y lo más restrictivo del plano.

**La puerta correcta, en orden:** (1) traer `LICENSE LICENSE.md LICENSE.txt COPYING NOTICE` por
`raw.githubusercontent.com`; (2) **hash del cuerpo contra el corpus canónico** (GPL-3.0 canónico =
35.149 B / md5 `1ebbd3e34237`; GPL-2.0 = 18.092 B / `b234ee4d69f5`; Apache-2.0 = 11.357 B /
`86d3f3a95c32`); (3) **marcar la desviación, no el tamaño** — `jirispilka/CTGViewer` trae GPL-3.0 de
**35.141 B**, 8 bytes menos que el canónico; (4) **leer el `NOTICE` siempre**: en este plano es lo
único que revela la derivación de código y el segundo titular; (5) **no fiarse del titular**:
`Rissy2021/gNBS_explore` es MIT **a nombre de `omicscodeathon`**, no del dueño del repo.

### P64 — Capa de señal intraparto, y la trampa de licencia está en el DATASET, no en el código

`cardiotocography` tiene **275 repos** porque existe un dataset público. Esa es la oportunidad **y la
trampa**.

**Cómo se cablea:** [maternity-outcomes/ctg_exploratory](https://github.com/maternity-outcomes/ctg_exploratory)
(**MIT**, 10★, 2026-04-22) como línea base de análisis +
[anantgupta129/CTU-CHB-Intrapartum-Cardiotocography-Caesarean-Section-Prediction](https://github.com/anantgupta129/CTU-CHB-Intrapartum-Cardiotocography-Caesarean-Section-Prediction)
(**Apache-2.0**, 11.357 B byte-idéntico al canónico) como modelo de referencia +
[jirispilka/CTGViewer](https://github.com/jirispilka/CTGViewer) (GPL-3.0 **no canónico**) **sólo como
visor de inspección, nunca empotrado** +
[ppegiosk/SA-SonoNet-sPTB](https://github.com/ppegiosk/SA-SonoNet-sPTB) (**MIT**, 2026) para el eje de
prematuridad.

**⚠️ EL BLOQUEO REAL, Y HAY QUE RESOLVERLO ANTES DE COTIZAR: la licencia del dataset CTU-UHB está en
disputa entre fuentes.** El registro de datos abiertos de AWS lo da como **Open Data Commons
Attribution License v1.0** (comercialmente usable con atribución), mientras **la propia página de los
autores declara uso libre sólo para fines NO COMERCIALES**, con cita obligatoria. **La lectura más
restrictiva es la de los autores.**

⇒ **UN MODELO ENTRENADO SOBRE CTU-UHB PUEDE NO SER ENTREGABLE A UN CLIENTE, Y ESO NO SE VE EN LA
LICENCIA DE NINGUNO DE LOS 275 REPOS — TODOS MIT/APACHE SOBRE DATOS POSIBLEMENTE NO COMERCIALES.**
**Es un tipo de defecto que esta KB no tenía registrado: la licencia del CÓDIGO es permisiva y la del
DATO no, y el dato es el que generó toda la oferta.** Acción obligatoria: resolver los términos en la
página oficial del dataset en PhysioNet antes de usarlo en entregable
(**no verificable en esta sesión: `physionet.org` no resuelve desde esta red**), y si no se resuelve,
**reentrenar sobre datos del cliente y usar estos repos sólo como arquitectura.**

### P65 — Programa nacional de cribado sobre DHIS2 (la vía de entrada en LATAM, EMEA y APAC)

**Por qué DHIS2 y no un desarrollo propio:** es el HMIS que los ministerios **ya tienen**, es
**BSD-3-Clause verificada por bytes** (1.517 B, © University of Oslo) — la licencia más permisiva de
todo el plano — tiene **362★** y se pusheó **hoy**.

**Cómo se cablea:**
1. **Precedente real que copiar:** [mljadama/maternal-health-risk-alert](https://github.com/mljadama/maternal-health-risk-alert)
   (**BSD-3-Clause**, 1.507 B, 2026-11-20) es una app web DHIS2 de detección automática de embarazo de
   alto riesgo en atención prenatal. **Demuestra el patrón: app DHIS2 + regla clínica + alerta.**
2. **Modelo de datos por condición, no cableado:** el panel es **incremental por diseño** (la OMS
   recomienda empezar por una condición prioritaria y ampliar según capacidad), y los paneles
   **difieren por jurisdicción** — en EE.UU. cada estado decide. ⇒ **la lista de condiciones es
   configuración, nunca código.**
3. **Reloj de plazo como entidad de primera clase:** con los valores de la Resolución 117 de 2026 de
   Colombia como caso de prueba (muestra 48-72 h, techo 120 h, confirmación en 24 h tras positivo).
4. **Laboratorio:** `DIGI-UW/OpenELIS-Global-2` (MPL-2.0) para el resultado analítico; la calidad del
   propio spot con [nf260/dbsvision](https://github.com/nf260/dbsvision) / [nf260/nbscv](https://github.com/nf260/nbscv)
   (**GPL-3.0**: se despliegan como servicio aparte, **no se empotran**).
5. **Insumos:** `OpenLMIS/openlmis-ref-distro` (AGPL-3.0) para tarjetas y cadena de frío.

**Qué evidencia produce:** cobertura por condición y por territorio, **distribución del tiempo
muestra→resultado→confirmación contra el plazo legal**, y tasa de repetición por spot de mala calidad
— la cifra que `nf260/preanalyticalfactorsinNBS` demuestra que **mueve la clasificación respecto al
punto de corte**, no sólo la estética de la tarjeta.

## Pase 2026-12-05 (c22) — recetas del plano del final de la vida y la larga duración (P66-P69)

Las cuatro usan **sólo repos verificados en este pase**: existencia y rama por
`git ls-remote --symref`, licencia por bytes vía `raw.githubusercontent.com/<slug>/HEAD/<fichero>`.
Ninguna receta inventa un componente, y **ninguna propone construir la tubería de presentación a
iQIES**: el Trend 42 explica por qué ese canal no es vuestro.

### P66 — Conformidad ejecutable de Directivas Anticipadas (la receta que el oligopolio no puede vender)

**El problema, y es un hueco de producto, no de tecnología:** la IG FHIR de Interoperabilidad de
Directivas Anticipadas ([HL7/fhir-pacio-adi](https://github.com/HL7/fhir-pacio-adi), **sin licencia**,
pusheada el 2026-12-04) define cómo debe viajar la voluntad anticipada del paciente entre hospital,
residencia y hospice. Los cuatro EMR del oligopolio dicen cumplirla. **Nadie lo demuestra con un
informe reproducible**, porque el test kit existe y nadie lo ha envuelto en un entregable.

**Cómo se cablea:**
1. **Conformidad, no desarrollo:** [paciowg/pacio-test-kit](https://github.com/paciowg/pacio-test-kit)
   (**Apache-2.0, 11.357 B verificados**, 169 ficheros / 133 de código) es un test kit de **Inferno**.
   Se ejecuta contra la API FHIR del EMR del cliente y produce un informe de conformidad por cada
   requisito de la IG. **Apache: el informe y el envoltorio se pueden entregar y facturar.**
2. **Banco de pruebas sin PHI:** [paciowg/pseudo-ehr](https://github.com/paciowg/pseudo-ehr)
   (**Apache-2.0, 11.357 B**, 380 ficheros / 163 de código) simula el EHR del centro. **Permite
   demostrar la receta antes de tocar un sistema de producción ni un dato de paciente.**
3. **Diccionario de ítems:** [paciowg/del](https://github.com/paciowg/del) (**Apache-2.0**) mapea los
   elementos de las valoraciones obligatorias a FHIR — es el puente entre el ítem administrativo y el
   recurso clínico.
4. **Transporte heterogéneo:** [BioDream-LLC/perfuse](https://github.com/BioDream-LLC/perfuse)
   (**Apache-2.0, 11.358 B**) donde el cliente siga en HL7 v2 o CDA, que en post-agudo es la norma.
5. **Capa agéntica:** un agente que **lea el informe de Inferno y redacte el plan de remediación
   priorizado** por requisito incumplido, con el fragmento de la IG citado al lado de cada fallo.
6. ⚠️ **PUERTA DE LICENCIA:** la IG de HL7 **no tiene fichero de licencia**. Se la trata como
   **especificación de lectura** (se implementa contra ella, se la cita), **nunca se vendorizan sus
   ficheros** en el entregable. Todo el código entregado sale de `paciowg` (Apache-2.0).

**Qué evidencia produce:** un informe de conformidad por requisito, fechado y re-ejecutable, más el
delta entre dos ejecuciones. **Ese delta es el entregable vendible**: convierte una afirmación
comercial del proveedor del EMR en una medición del cliente.

### P67 — Conciliación de reembolso de hospice (la única capa del plano con comunes permisivos)

**Por qué esta receta sí se puede construir entera:** CMS **publica la lógica de sus groupers y
pricers**, y por eso —y sólo por eso— esta capa tiene oferta abierta mantenida, al contrario que la
de presentación (Trend 43).

**Cómo se cablea:**
1. **Núcleo de cálculo:** [Bedrock-Billing/Myelin](https://github.com/Bedrock-Billing/Myelin)
   (**MIT, 1.065 B verificados**, 9★, pusheado 2026-11-20) da acceso unificado en Python a los
   groupers y pricers de CMS, **incluido el de hospice**.
2. **Referencia histórica y control:** [rcaran/hospice-cms-pricer-java](https://github.com/rcaran/hospice-cms-pricer-java)
   (**SIN LICENCIA**, 3★, 2026-06-05) es una conversión del pricer de hospice de COBOL a Java.
   ⚠️ **Sin licencia ⇒ úsese como SEGUNDA OPINIÓN para cuadrar cifras, NUNCA como código entregado.**
   Es exactamente la puerta de licencia que esta KB aplica desde c19.
3. **Facturación real:** [BioDream-LLC/perfuse](https://github.com/BioDream-LLC/perfuse)
   (**Apache-2.0**) para el **X12** en que viaja la reclamación.
4. **Contexto de agencia:** [DevSanjayShah05/home-health-market-intelligence](https://github.com/DevSanjayShah05/home-health-market-intelligence)
   (**MIT, 1.065 B**) como almacén SQL sobre los 9 ficheros públicos de CMS, para comparar la agencia
   con sus 12.408 pares.
5. **Capa agéntica:** un agente de **conciliación** que recalcule el pago esperado por episodio,
   lo compare con el remitido y **escale sólo las desviaciones por encima de un umbral**, con la
   regla del pricer citada.

**Qué evidencia produce:** desviación por episodio entre pago esperado y pago recibido, con la regla
aplicada y su versión. **Es dinero, está auditado y no depende del canal del proveedor del EMR.**

### P68 — Indicadores de calidad de residencia sobre dato público (Australia primero, y es replicable)

**Por qué Australia y no EEUU:** la obligación australiana produce **dato público trimestral con
notas técnicas publicadas** (AIHW GEN, cobertura del 99,8% de 2.569 residencias en abr-jun 2026), y
la capa de análisis está poblada **pero sin licencia y universitaria** ⇒ hueco de producto limpio.

**Cómo se cablea:**
1. **Patrón de tubería, ya resuelto y permisivo:** [COVID19Tracking/ltc-data-processing](https://github.com/COVID19Tracking/ltc-data-processing)
   (**Apache-2.0, 11.357 B canónicos**) es el mejor ejemplo medido de ingesta + normalización +
   API sobre datos públicos de centros de larga duración. **Se forkea como esqueleto.**
2. **Vocabulario de valoración:** [kmcconeghy/mdsR](https://github.com/kmcconeghy/mdsR)
   (**GPL-3.0, 34.904 B**) para los ítems MDS. ⚠️ **GPL-3.0 ⇒ el análisis corre como servicio
   separado; no se empotra en un entregable cerrado.**
3. **Puente entre instrumentos, con su puerta:** [jokkehasathl/icare4old_crosswalks](https://github.com/jokkehasathl/icare4old_crosswalks)
   (**SIN LICENCIA**) es el crosswalk **MDS ↔ interRAI** del proyecto europeo I-CARE4OLD — la pieza
   que haría comparables EEUU y Europa. ⚠️ **Se lee para entender el mapeo; se reimplementa. No se
   redistribuye.**
4. **Vertical pública donde haga falta desplegar:** [RegioneUmbria-RCB/SISO](https://github.com/RegioneUmbria-RCB/SISO)
   (**EUPL-1.2, 13.865 B**) como precedente europeo de sistema de servicios sociales.
5. **Capa agéntica:** un agente que **explique el desvío de un indicador** (minutos de cuidado,
   cobertura de enfermera 24/7) contra el objetivo legal y contra la cohorte de pares, y que
   **proponga la acción con el ítem de la valoración que la soporta**.

**Qué evidencia produce:** serie trimestral por centro frente al objetivo legal y frente a la
mediana de pares, con trazabilidad al ítem. **En Australia eso es exactamente lo que el System
Governor ya recibe: el producto es el ANTES, no el envío.**

### P69 — Programa nacional de paliativos sobre substrato de salud pública (la vía de Uruguay, y vence en octubre de 2027)

**Por qué esta receta tiene fecha:** el decreto reglamentario uruguayo de la **Ley 20.179**
(8-oct-2025) dio **dos años** a las instituciones públicas y privadas para adecuar servicios,
conformar equipos especializados y garantizar cobertura universal. **Vence en octubre de 2027.** Y en
LATAM **no hay oligopolio de EMR post-agudo**, así que aquí sí se puede montar la vertical.

**Cómo se cablea:**
1. **Punto de partida, no de cero:** [Coronasafe/arike](https://github.com/Coronasafe/arike)
   (**MIT, 1.075 B verificados**, 456 ficheros / 218 de código) es **el único sistema de programa de
   paliativos abierto del mundo**: visitas domiciliarias, equipos, seguimiento. Construido para el
   programa de Kerala, que es el referente mundial de paliativos comunitarios. ⚠️ **Parado desde
   2023-01-07: se adopta como base de fork con presupuesto de mantenimiento, no como producto.**
2. **Registro de programa y cobertura territorial:** **DHIS2** (BSD-3, medido en c15/c21) como capa
   de agregación por territorio — es la lógica de P65 trasladada del cribado al paliativo.
3. **Historia clínica donde no haya EMR:** **OpenMRS** (MPL-2.0) o
   [claudiumio/geronticare](https://github.com/claudiumio/geronticare) (**MIT, 1.070 B**) para el
   nivel geriátrico.
4. **Pronóstico, que es el acto clínico que decide elegibilidad:** [caxambas/multiprog](https://github.com/caxambas/multiprog)
   (**MIT, 1.078 B**) compara varios modelos pronósticos. Parado desde 2017 pero **es el único
   componente abierto que hace exactamente ese acto**; se reimplementa su lógica con modelos actuales.
5. **Extracción desde texto clínico:** [kmacman/Palliative-Consult-NLP](https://github.com/kmacman/Palliative-Consult-NLP)
   (**MIT, 1.067 B**, MedSpaCy + FastAPI dockerizada) para sacar diagnóstico y motivo de consulta
   paliativa de notas en texto libre. ⚠️ **MedSpaCy es anglófono: el modelo hay que sustituirlo por
   uno castellano, y eso es trabajo de proyecto, no de integración.**
6. **Antecedente regional con licencia limpia:** [thoughtworks/lcm-sayu](https://github.com/thoughtworks/lcm-sayu)
   (**Apache-2.0, 10.759 B — apéndice eliminado**) es el único activo hispanohablante permisivo del
   plano; se lee antes de diseñar.
7. **Capa agéntica:** un agente de **cobertura de programa** que cruce población con equipo
   disponible y señale **qué territorios no alcanzan la cobertura universal que la ley exige**, con
   el plazo de octubre de 2027 como línea de base.

**Qué evidencia produce:** cobertura por territorio y por institución contra la exigencia legal,
composición del equipo especializado frente a lo que pide el decreto, y **tiempo desde derivación
hasta primera visita** — que es la cifra que un ministerio puede defender en público y la que el
plazo de 2027 obliga a demostrar.

## Pase 2026-12-05 (c23) — recetas del plano de la sepsis (P70-P73)

Las cuatro salen de lo medido en este pase y **ninguna promete automatizar el envío de SEP-1**, porque
ese envío no existe (ver `intel/trends.md`, Trend 46). Licencias verificadas por bytes.

## P70 — Apoyo al abstractor de SEP-1 y defensa de validación (North America)

**El encargo correcto en la región donde la obligación tiene dinero detrás.** SEP-1 es la **única
medida de abstracción humana** que queda en el Hospital IQR, está en **HVBP desde el FY 2026** (dominio
de Seguridad), y se valida con **hasta 8 casos por trimestre** y **umbral del 75%**. No hay artefacto
que producir, así que el producto es **el expediente del caso, no la tubería**.

**Cableado:**
1. **Criterio adulto:** reimplementad Sepsis-3 leyendo
   [`alistairewj/sepsis3-mimic`](https://github.com/alistairewj/sepsis3-mimic) (**MIT**, 203★) como
   especificación de referencia — **no como dependencia: está parado desde 2022-06**. La cohorte se
   construye con [`microsoft/mimic_sepsis`](https://github.com/microsoft/mimic_sepsis) (**MIT**).
2. **Lectura del dato:** [`sunlabuiuc/PyHealth`](https://github.com/sunlabuiuc/PyHealth) (**MIT**, ya
   en esta KB) sobre MIMIC/eICU/OMOP para el banco de pruebas, y
   [`ajk77/SepsisOnFHIR`](https://github.com/ajk77/SepsisOnFHIR) (**MIT**) para el acceso FHIR en vivo.
3. **Extracción de la prosa**, que es el paso que de verdad decide: NLP clínico con
   [`medspacy/medspacy`](https://github.com/medspacy/medspacy) (**MIT**) o
   [`apache/ctakes`](https://github.com/apache/ctakes) (**Apache-2.0**) para localizar en la historia
   la hora de lactato, hemocultivo, antibiótico y fluidos, **con la lógica de P71**.
4. **Desidentificación** antes de cualquier evaluación fuera del perímetro:
   [`maziyarpanahi/openmed`](https://github.com/maziyarpanahi/openmed) (**Apache-2.0**).

**Qué evidencia produce, y es lo que se cobra:** por cada caso, **un expediente con la cita textual de
la historia que sostiene cada elemento del *bundle* y su hora**, más el cálculo de cumplimiento
todo-o-nada. ⇒ **Eso es exactamente lo que un abstractor necesita y lo que defiende el 75% en una
validación dirigida.** 🔴 **Frontera que hay que escribir en el contrato: el sistema PREPARA y
JUSTIFICA; el abstractor humano DECIDE. No se vende sustitución de la abstracción.**

## P71 — Extractor de horas del *bundle* desde nota de enfermería (el activo diferencial, portado del caso tailandés)

**La receta más defendible del pase: hoy la competencia abierta es CERO**
(`sepsis core measure abstraction` **0**). El diseño no hay que inventarlo — **hay que portarlo**:
[`nopneo/sepsis-bundle-hosxp`](https://github.com/nopneo/sepsis-bundle-hosxp) (**MIT**, 1.172 B →
1.020 B / fe2a9817987f) ya lo resolvió sobre HOSxP y en tailandés.

**Cableado, siguiendo sus cuatro decisiones de diseño (todas leídas en su README):**
1. **Definición de caso por código**, sabiendo cómo lo guarda vuestro EMR (en HOSxP, ICD-10 sin punto:
   `A419`, `R572`).
2. **Hora cero con cadena de reserva Y CORRECCIÓN.** Nunca la hora de registro a secas: comparadla con
   **la primera hora en que las constantes cruzan un umbral de deterioro** (él usa SOS Score; en EMEA
   usad **NEWS2 vía [`Eddiegah/harbinger`](https://github.com/Eddiegah/harbinger), MIT**) y quedaos
   con la más temprana. **Sin esto aparecen «tiempos negativos»** porque enfermería registra la
   llegada después de actuar.
3. **Cada elemento desde donde REALMENTE está**, no desde donde debería: lactato del laboratorio,
   **hemocultivo posiblemente desde un código de cargo si no pasa por el LIS**, antibiótico del
   catálogo de fármacos, y fluidos **excluyendo los volúmenes de dilución** (NSS 100 ml no cuenta;
   NSS 1.000 ml y LRS sí).
4. **Parseo de la nota libre para la hora de administración REAL**, contando sólo con marcador
   explícito de hora, y **mostrando siempre el texto de origen para revisión humana**.

**Qué evidencia produce:** la hora de administración **con su cita y su procedencia** (orden, nota de
ER, nota de planta), que es la diferencia entre un número y un número defendible.
🔴 **El límite que el autor documentó y que hay que heredar literalmente: la tabla de órdenes NO es el
registro de administración.** Si sólo tenéis la orden, decid que es la orden.

## P72 — Vertical pediátrica permisiva, de criterio a cribado (global, con ancla LATAM)

**La única parte del plano donde existe implementación de referencia permisiva y mantenida.**

**Cableado:**
1. **Criterio:** [`CU-DBMI-Peds/phoenix`](https://github.com/CU-DBMI-Peds/phoenix) — **MIT** (la
   concesión está en `DESCRIPTION`: `License: MIT + file LICENSE`; la API dice `NOASSERTION` **y se
   equivoca**). Criterios **Phoenix y Phoenix-8** del consenso internacional (JAMA 2024), **en R,
   Python y SQL**, en CRAN, v1.1.3.9000. **Llamadlo, no lo reimplementéis.**
2. **Cribado previo:** `qPS4`. Las dos implementaciones existentes —
   [`jselandari/qps4`](https://github.com/jselandari/qps4) (**en español**) y
   [`mantour/pssc-qps4-demo`](https://github.com/mantour/pssc-qps4-demo) (chino tradicional) —
   **NO TIENEN LICENCIA**: ⇒ **pedidla antes de empezar, o reimplementad desde la publicación.**
3. **Despliegue:** sobre OpenMRS/Bahmni (ver `verticals/solutions.md`), que trae **OpenELIS** y por
   tanto el laboratorio donde viven lactato y hemocultivo.
4. **Para Brasil:** colgadlo de la **P4** de este fichero (RNDS + evidencia CFM 2.454/2026). **No
   empecéis de cero.**

**Qué evidencia produce:** clasificación con el **criterio de consenso internacional citable**, con
versión de la librería y trazabilidad al DOI de la publicación. ⇒ **En una conversación clínica eso
vale más que un AUROC propio.**

## P73 — Banco de evaluación honesto antes de prometer un modelo (global)

**Receta defensiva, y este plano la necesita más que ninguno:** `sepsis prediction` da **1.211** repos,
y los tres más estrellados están **parados desde 2017-2023** (uno **sin licencia**). **Nada de eso es
cimiento.** Antes de comprometer una métrica, montad el banco:

1. **Entorno estándar:** [`icu-sepsis/icu-sepsis`](https://github.com/icu-sepsis/icu-sepsis)
   (**MIT**, 49★) — el único entorno de referencia del plano.
2. **Líneas base académicas reales:** [`BorgwardtLab/mgp-tcn`](https://github.com/BorgwardtLab/mgp-tcn)
   (**BSD-3**) y [`mmr12/MGP-AttTCN`](https://github.com/mmr12/MGP-AttTCN) (**MIT**, interpretable).
3. **Elección de score explícita:** [`wzwxh2023/SaAki_Sofa_benchmark`](https://github.com/wzwxh2023/SaAki_Sofa_benchmark)
   (**MIT**) compara **SOFA-2 frente a SOFA-1** — **decidid con datos cuál usáis, no por costumbre.**
4. **Control anti-fuga obligatorio:** [`evanc-hane/sepsis-early-warning`](https://github.com/evanc-hane/sepsis-early-warning)
   (**MIT**) es explícitamente *leakage-safe*. **En este plano la fuga temporal es el modo de fallo
   dominante: el lactato que «predice» la sepsis se pidió PORQUE alguien ya sospechaba sepsis.**
5. **Contraste con clínico, si hay que justificar despliegue:**
   [`BenchCouncil/AI.vs.Clinician`](https://github.com/BenchCouncil/AI.vs.Clinician) (**Apache-2.0
   byte-idéntica al canónico**) es el único ensayo aleatorizado del plano.

**Qué evidencia produce:** una métrica con **split temporal declarado, fuga controlada y línea base
publicada**. ⚠️ **Y lo que NO hay que usar: [`4f4d/Project-Chronos`](https://github.com/4f4d/Project-Chronos)
es AGPL-3.0 (copyleft de red) y `FreedomIntelligence/SepsisAgent` NO TIENE LICENCIA pese a sus 36★ —
es el más estrellado del plano y no es adoptable.**

## Pase 2026-12-06 (c24) — recetas del plano de la IAAS (P74-P78)

Las cinco salen de lo medido en este pase. **Ninguna promete automatizar el envío al NHSN**, porque
no existe código abierto que lo haga y el canal está organizado alrededor de proveedores acreditados
(ver `intel/trends.md`, Trend 52). Licencias verificadas por bytes. ⚠️ **Y todas comparten una
restricción que hay que decir en la primera reunión: en IAAS NO HAY CORPUS PÚBLICO. Se trabaja
contra el dato vivo del cliente o contra datos sintéticos declarados como tales.**

## P74 — Cola de revisión ordenada por incertidumbre para un servicio de PCI de 0,5 a 2,0 FTE (global, ancla North America)

**El encargo correcto, y lo es porque las tres fuentes independientes de este pase dicen lo mismo:**
la literatura (revisión 2026 del *Journal of Hospital Infection*: muy pocos modelos implantados,
prioridad en gobernanza y propiedad del flujo; IA generativa **mejor aumentando que sustituyendo**),
el único código de cumplimiento real del mundo (`nexorin9/ssi-surveillance-review`, que **ordena lo
más dudoso primero**) y la mejor arquitectura abierta (`sechan9999/infection-prevention-ai`, cuya
premisa declarada es que **el PCI de un hospital comunitario corre con 0,5–2,0 FTE y revisión manual
de historias**). ⇒ **El producto NO es el clasificador. Es la cola.**

**Cableado:**
1. **Motor de cálculo:** [`chasebuilds/hai-rates`](https://github.com/chasebuilds/hai-rates)
   (**MIT**, 1.020 B / `fe2a9817987f`) como **núcleo embebido**. Da SIR observado/predicho con
   intervalo, tasas por 1.000 días-dispositivo, razones de utilización y gráficos **u y g** con
   reglas de causa especial. **Sólo biblioteca estándar: entra en cualquier servicio sin arrastrar
   numpy ni pandas**, lo que importa en un hospital donde el despliegue lo aprueba Informática.
2. **Reglas de calidad como ciudadanos de primera:** sus doce reglas `HR001`–`HR012` ya están
   etiquetadas para poder **citar, filtrar y seguir** un aviso. Enganchad la cola a ellas en vez de
   inventar un *scoring* propio: 244 eventos leídos → 200 contados → 19 presentes al ingreso → 25
   excluidos, con 45 avisos, es la traza que un auditor pide.
3. **Arquitectura de agentes:** tomad el DISEÑO de
   [`sechan9999/infection-prevention-ai`](https://github.com/sechan9999/infection-prevention-ai)
   (⛔ **SIN LICENCIA — pedidla; hoy no se puede ni citar**): separación `skills/` (principios,
   definiciones de vigilancia, **reglas de seguridad que anulan todo lo demás**, plantillas de
   salida con esquema de registro de auditoría) y `agents/` (vigilancia, brote con **investigación
   de 12 pasos**, *stewardship* con **14 tipos de aviso**).
4. **NLP clínico** para el primer barrido sobre notas: [`medspacy/medspacy`](https://github.com/medspacy/medspacy)
   (**MIT**) o [`apache/ctakes`](https://github.com/apache/ctakes) (**Apache-2.0**), ya en esta KB.
5. **Desidentificación** antes de cualquier evaluación fuera del perímetro:
   [`maziyarpanahi/openmed`](https://github.com/maziyarpanahi/openmed) (**Apache-2.0**).

**Métrica de éxito que se firma, y NO es la precisión:** **horas de enfermera de control de
infecciones ahorradas por cada 100 casos revisados**, con la precisión como restricción mínima, no
como objetivo. 🔴 **Y la frontera en el contrato: cada salida es un HALLAZGO CANDIDATO enrutado a un
humano NOMBRADO, con su evidencia y su registro de auditoría. El sistema prepara; el profesional de
PCI decide.**

## P75 — Juicio trazable por cláusula, portado del caso chino a la norma del cliente (LATAM primero, luego EMEA)

**La receta más diferencial de este pase, y existe porque alguien ya la escribió.**
[`nexorin9/ssi-surveillance-review`](https://github.com/nexorin9/ssi-surveillance-review) (**MIT**,
1.020 B / `fe2a9817987f`) implementa el juicio de infección de sitio quirúrgico contra **tres
instrumentos nacionales chinos nombrados** —《医院感染诊断标准（试行）》**卫医发〔2001〕9号**,
《医院感染监测标准》**WS/T 312—2023 附录B** y 《医疗机构感染监测基本数据集》**WS 670—2021**— y lo
hace con una propiedad que no tiene nada que ver con China: **tabla de correspondencia cláusula →
lugar del código → test, para re-verificar cláusula a cláusula cuando la norma cambie.**

**Cableado, y el trabajo real es el paso 2:**
1. **Adoptad el armazón**, no el criterio: cuatro bloques —ingesta por endpoint, motor de reglas con
   puntuación e incertidumbre, cola ordenada, escritura con compuerta— más los cinco invariantes que
   lo hacen auditable: **(a)** la evidencia que falta es **columna propia y NO cuenta como
   negativo**; **(b)** la escritura al registro oficial requiere acto explícito y es idempotente;
   **(c)** el error genera **registro de corrección sin borrar el original**, y el caso realimenta;
   **(d)** si el modelo cae, **degrada a reglas y LO DECLARA**, dejando el caso pendiente en vez de
   pasarlo en silencio; **(e)** cada juicio **cita cláusula, código y test**.
2. **Sustituid el criterio por el del cliente.** En LATAM: los criterios diagnósticos brasileños de
   la **NT 03/2026** de ANVISA y la notificación de la **NT 02/2026** con **estratificación
   obligatoria de UCI**; en EMEA: los protocolos **HAI-Net** del ECDC. **Eso es el entregable, y es
   ingeniería acotada: la tabla de correspondencia convierte «traducir la norma» en una lista de
   cláusulas con test.**
3. **Cálculo:** `chasebuilds/hai-rates` (**MIT**) para tasas, SIR y SPC; **no reimplementéis los
   intervalos de Poisson.**
4. **Dato microbiológico:** **WHONET** (gratuito, de escritorio) como fuente de laboratorio, y si el
   cliente corre **Bahmni**, **OpenELIS** ya está dentro. ⛔ **Los dos puentes WHONET→DHIS2 que
   existen NO tienen licencia** (`Julhas08/whonet-dhis2-importer-app`, `hispindia/whonet-importer`):
   ese tramo se escribe.
5. **Endpoints que hay que cablear**, tomados tal cual del caso real: **HIS** (intervenciones,
   medicación, antimicrobianos), **EMR** (episodios, signos, traslados, seguimiento tras el alta),
   **LIS** (analítica, cultivo, sensibilidad), **PACS** (informes de imagen) y **el sistema de
   vigilancia** para la escritura. **Credenciales sólo por variable de entorno.**

**Qué se cobra:** la tabla cláusula → código → test de la norma del cliente, y el expediente por
caso. 🔴 **Lo que NO se promete: reutilizar el criterio chino. Se reutiliza el ARMAZÓN; el criterio
se reescribe y ése es el proyecto.**

## P76 — De campaña de prevalencia puntual a vigilancia continua, con el mismo personal (EMEA)

**El encargo que la región pidió por escrito.** El ECDC publicó el **2026-05-05** una propuesta de
guía de la UE para programas de PCI que, según el resumen localizado, **coloca la vigilancia de IAAS
en el centro y reclama más digitalización, automatización y acceso oportuno a datos de calidad**
(⚠️ **leído en fuente de tercero, no en el ECDC**). Y la región mide por **encuestas de prevalencia
puntual**: la última PPS de agudos localizada cubre **2022-2023**. ⇒ **Campañas manuales periódicas.
El producto es convertirlas en continuo sin añadir plantilla.**

**Cableado:**
1. **El denominador es el problema, no el numerador.** Una PPS da prevalencia en un día; la
   vigilancia continua necesita **días-dispositivo y días-paciente**. `chasebuilds/hai-rates`
   (**MIT**) ya pide y modela exactamente eso por unidad y mes, con **razones de utilización de
   dispositivo** como subproducto — que es la métrica de gestión que un jefe de servicio europeo
   puede usar sin discutir de IA.
2. **SPC antes que predicción**, y hay precedente abierto de los dos lados:
   `nexorin9/infection-spc-monitor` (⛔ sin licencia, **léase como diseño**) hace series por
   servicio de UTI/CLABSI/VAP con aviso de deriva, y `hai-rates` trae gráficos **u y g** con reglas
   de causa especial **ya con licencia MIT**. ⇒ **Usad `hai-rates`; el chino sirve de confirmación
   de que el enfoque es el del dominio.**
3. **Higiene de manos sin sensores, que es la pieza barata que nadie propone:**
   `nexorin9/hand-sanitizer-spc-monitor` (⛔ sin licencia, **diseño**) mide adherencia por
   **consumo de solución hidroalcohólica** con **reglas Western Electric** y lo cruza con el
   cuadrante de turnos para localizar el turno responsable. **El ECDC publica `hyFive` para
   monitorización de higiene de manos**: el encaje con la herramienta oficial es el argumento de
   venta.
4. **Precedente de agencia pública que se puede citar:**
   [`UKHSA-Internal/coronavirus-hospital-onset-dashboard`](https://github.com/UKHSA-Internal/coronavirus-hospital-onset-dashboard)
   (**MIT**, rama `master`) hizo recuentos de inicio hospitalario **a nivel de *Trust***. ⚠️ **Está
   parado desde 2020: es precedente de método y de licencia, no base de código.**

🔴 **Lo que NO se vende aquí: exposición financiera. En EMEA no hay penalización de pago localizada
en este plano. Se cita la petición del ECDC de mayo de 2026 y el coste de las campañas de PPS, nunca
una multa que no existe.** ⚠️ **Y NO se data el AI Act: sigue siendo un conflicto de fuentes sin
resolver desde c23.**

## P77 — Generador de informe en formato del regulador, con el diseño japonés y sin su plataforma (APAC, reutilizable en LATAM)

**Existe una referencia abierta y hay que usarla sabiendo lo que es.**
[`genkidesu7/agentic-star-hospital-infection-control-outbreak-investigation-report-agent`](https://github.com/genkidesu7/agentic-star-hospital-infection-control-outbreak-investigation-report-agent)
tiene **MIT canónica verificada por bytes** y produce informes de investigación de brote en
**formato MHLW**. ⛔ **Y NO ARRANCA sin la plataforma comercial AGENTIC STAR de SoftBank: levanta
`PlatformRequired` en el *preflight*** (ver Trend 54). ⇒ **Se porta el GRAFO, no el código.**

**Cableado — los seis nodos, en orden, tal como el original los encadena:**
1. **Ingesta estructurada y SIN PII** de los datos del brote: recuentos de casos, planta, patógeno,
   fechas de inicio. **La ausencia de PII es precondición de entrada, no un filtro posterior.**
2. **Resumen epidemiológico calculado, no redactado**: tasa de ataque, cronología, análisis de
   exposición. **Esto no lo hace el LLM.**
3. **Clasificación del patógeno contra una taxonomía OFICIAL** (en Japón, 感染症法/JANIS; en Brasil,
   los criterios de la **NT 03/2026**; en China, **WS 670—2021**).
4. **Recuperación de medidas de control desde una base de conocimiento alineada con el organismo
   normativo** (NIID/JANIS en el original) — RAG sobre la guía oficial, no sobre la web.
5. **Redacción con LLM del informe estructurado**, y **sólo aquí** entra el modelo.
6. **Nodo OBLIGATORIO y explícito de purga de identificadores**, y después **paso de salida con
   compuerta** que añade el descargo.

**Sustitución de plataforma:** el original depende de `agenticstar-agentcore`. Reimplementad el grafo
sobre cualquier orquestador que el cliente ya tenga; lo que se reutiliza es **el orden de los nodos
y las dos compuertas**, que es donde está el valor de auditoría.

**Para LATAM, el mismo grafo con otra salida:** el destino no es un informe MHLW sino el
**formulario electrónico de ANVISA** de las **NT 01–05/2026**. ⚠️ **Y hay que verificar antes si ese
formulario tiene esquema publicado: si lo tiene, esto deja de ser generación de texto y pasa a ser
emisión de artefacto, que es un proyecto distinto y mejor.**

## P78 — Banco de evaluación de inferencia causal antes de prometer que un programa funciona (global)

**La receta que impide la peor factura del plano: afirmar un ahorro que no se puede sostener.**
Juzgar si un programa de PCI o de *stewardship* funciona es un problema **causal**, no predictivo —
cada hospital elige si lo adopta y cuándo, y los primeros en adoptar son distintos del resto, así
que un antes-y-después da la respuesta equivocada.

**Cableado:**
1. **Banco:** [`anandapurva55/antimicrobial-stewardship-causal-inference-llm-agent-benchmark`](https://github.com/anandapurva55/antimicrobial-stewardship-causal-inference-llm-agent-benchmark)
   (**MIT**, 1.020 B / `fe2a9817987f`, **23★** — **el más estrellado permisivo del plano**). Trae
   **11.830 ingresos sintéticos de 15 hospitales (2017-2022)** y una **solución de referencia que
   pasa 14/14 tests** y estima **2,96 días** de antibiótico ahorrados contra **3,18 reales**.
2. **Los cuatro métodos que hay que ejecutar, y están ya emparejados a su pregunta:** ¿mejoran antes
   los pacientes? → **supervivencia (Kaplan-Meier, Cox)**. ¿Cuántos días de antibiótico ahorra? →
   **diferencias en diferencias (Callaway–Sant'Anna)**, que es la que resuelve la adopción
   escalonada. ¿Quién se beneficia más? → **T-learner y X-learner**. ¿Cuánto difieren los
   hospitales? → **modelo mixto**.
3. **Agente de ejecución:** el banco mide agentes que **escriben su propio código, lo corren y
   corrigen sus propios errores**. Usadlo como criba antes de dejar a un agente tocar el análisis
   del cliente.
4. **Operación clínica adyacente**, si el encargo incluye *stewardship*:
   [`yuriak/AMSAgent`](https://github.com/yuriak/AMSAgent) (**Apache-2.0**, push **2026-12-05**)
   para revisión de hemocultivo, y
   [`abusuraihsakhri/antimicrobial-steward-agent`](https://github.com/abusuraihsakhri/antimicrobial-steward-agent)
   (**MIT**, rama `master`) para revisión de terapia contra espectro y criterios.

⚠️ **DOS LÍMITES DEL BANCO QUE HAY QUE REPETIR AL CLIENTE, y el primero lo declara el propio repo:
«los tests son demasiado fáciles para separar los cuatro mejores modelos» — cuatro de seis modelos
Gemini pasan 14/14. Y SÓLO SE PROBARON MODELOS GEMINI: no hay resultado para ningún otro
proveedor.** ⇒ **Pasar este banco demuestra competencia mínima, NO superioridad. Y el dato es
sintético, con efecto verdadero conocido: un buen resultado aquí no transfiere a los datos del
cliente sin re-validación.**

## P79 — Abstracción NAACCR asistida con el registrador como FIRMANTE, sobre cinco piezas permisivas que ya existen (North America, reutilizable en LATAM)

**Por qué esta forma y no otra.** El cuerpo que define el formato (NAACCR) publicó su postura: la IA
**apoya** al registrador, **no lo sustituye**; el proveedor **no asume** los deberes legales del
registro; y los registradores deben estar **en la compra**. ⇒ **«Abstracción autónoma» está
descalificada por el comprador antes de la demo. Lo que se vende es un copiloto con firma humana.**

**Las piezas, todas verificadas por bytes en el pase c25, ninguna copyleft:**

| Capa | Pieza | Licencia | Papel exacto |
|---|---|---|---|
| Extracción | [`DeepPhe/DeepPhe-Release`](https://github.com/DeepPhe/DeepPhe-Release) | Apache-2.0 (11.357 B / `c71d239df917`) | Fenotipo de cáncer desde patología y notas; la variante **DeepPhe-CR** está hecha para registradores |
| Estadificación | [`imsweb/staging-client-java`](https://github.com/imsweb/staging-client-java) | **BSD-3-Clause** (1.577 B) | TNM / EOD / CS como librería: el criterio **codificado**, no inferido por el modelo |
| Formato | [`imsweb/naaccr-xml`](https://github.com/imsweb/naaccr-xml) | **BSD-3-Clause** (1.699 B) | Escribe el **NAACCR XML** que el registro debe entregar |
| Prueba sin PHI | [`imsweb/data-generator`](https://github.com/imsweb/data-generator) | **BSD-3-Clause** (1.577 B) | Ficheros NAACCR **sintéticos**: todo el canal se desarrolla sin BAA |
| Compuerta | [`CDCgov/cancer-report-validator`](https://github.com/CDCgov/cancer-report-validator) | Apache-2.0 (11.325 B) | Valida el informe **antes** de que lo vea una persona |
| Diseño del diff | [`nexorin9/tumor-registry-sync`](https://github.com/nexorin9/tumor-registry-sync) | **MIT** (1.020 B / 162 palabras) | De aquí se **porta la forma**: diff campo a campo + escritura idempotente del delta tras confirmación |

**El cableado, en orden, y el orden es la propuesta de valor:**

1. **Hallazgo de caso** sobre el flujo de patología. Sale una lista ordenada por **probabilidad de ser
   notificable**, nunca un sí/no.
2. **`DeepPhe` extrae** y cada valor propuesto arrastra **la cita al fragmento del informe** que lo
   sostiene. **Un valor sin cita no se propone: se marca como ausente.**
3. **`staging-client-java` calcula la estadificación por reglas.** ⛔ **El modelo NO estadifica.** Si
   la librería y el modelo discrepan, **gana la librería y la discrepancia se muestra.**
4. **El registrador ve un DIFF**, no un formulario: valor actual, valor propuesto, cita, y confianza.
   **Confirma campo a campo** (la forma de `nexorin9`).
5. **`naaccr-xml` escribe** sólo lo confirmado. **`cancer-report-validator` valida.** Si no valida,
   **no se envía y vuelve al paso 4.**
6. **Traza**: por cada campo, quién lo confirmó, contra qué cita, con qué versión de modelo y de
   librería. **Es el entregable que el registro necesita para retener su responsabilidad con pruebas.**

**Prueba de aceptación, ejecutable y sin PHI:** generar **N** ficheros con `data-generator`,
degradarlos (quitar campos, meter sinónimos de morfología), pasarlos por el canal y exigir: **(i)** el
XML reconstruido valida con el validador del CDC; **(ii)** ningún campo llega al XML sin confirmación
registrada; **(iii)** la estadificación coincide al 100% con la de la librería; **(iv)** todo valor
propuesto sin cita aparece como ausente, no como negativo.

⚠️ **Desajuste de versión que es una oportunidad y hay que comprobar antes de prometer:** un proveedor
comercial del plano declara cobertura de diseños **NAACCR v22–v25** y los estándares de consenso de
**2026** ya están vigentes. **Verificar qué versión exige el registro del cliente ANTES de la
propuesta.**

## P80 — Puerta de licencia v9: las tres formas nuevas de c25, y por qué NO se recorta la lista de sondas (global)

**c25 halló tres defectos distintos en un solo plano y las dos sondas de contenido heredadas
dispararon, cada una sobre una forma distinta. Esta es la puerta actualizada.**

| Forma | Caso medido | Qué la delata | Qué NO la delata |
|---|---|---|---|
| **1. Hueco rellenado → `NOASSERTION`** (permisiva, ADOPTABLE) | `imsweb/naaccr-xml` 1.699 B, `staging-client-java` + `data-generator` 1.577 B | **Leer el fichero**: las 3 cláusulas BSD y el descargo están verbatim | El campo `license` de la API. **Un filtro automático descarta substrato adoptable** |
| **2. Otorgamiento TRUNCADO** (NO adoptable) | `syslab-cl/CIE-O-3.1` **132 B, 14 palabras** vs 162 | **`without restriction`** ausente; y el **recuento de palabras** | «¿Dice `MIT License`?» ✅ pasa. «¿Empieza `Permission is hereby granted`?» ✅ pasa |
| **3. Condiciones EDITADAS** (NO adoptable tal cual) | `Shashank-Sund/databricks-cancer-registrar-app` **10.012 B**, 4(d) recortada | **`APPENDIX` = 0** (canónico = 1) | El **rango de tamaño**: 10.012 B es el 88% del canónico y una comprobación «¿10–11 KB?» lo aprueba |

**El procedimiento, en este orden:**

1. `curl -s URL -o f; wc -c < f; sha256sum f` — **nunca** a una variable de shell (la sustitución de
   comandos se come el newline final y cuesta un byte).
2. **Dos normalizaciones, no una.** MIT: desde `^Permission` hasta EOF. Apache: fichero completo
   menos el placeholder. ⚠️ **Aplicar la de MIT a un Apache devuelve la cadena vacía, cuyo sha empieza
   por `e3b0c44298fc`: ESO ES «el test no aplica», NO un hallazgo.**
3. **Comparar SECUENCIA DE PALABRAS tras colapsar espacios, no longitud** (`financial` T156). Los
   cuatro MIT canónicos de c25 dan **1.020 B / 162 palabras / `fe2a9817987f`**; los Apache canónicos
   **11.357 B / `c71d239df917`**.
4. **Reportar el RECUENTO DE PALABRAS, nunca un booleano** — es lo único que detecta un truncado que
   caiga después de la sonda de contenido.
5. **Sondas de contenido obligatorias:** `without restriction` + `sublicense` + `WARRANTY` (MIT),
   `APPENDIX` (Apache), `CC0 1.0 Universal` (CC0). **Las dos primeras familias cazaron una forma cada
   una en c25: no se recorta la lista.**
6. **Ausencia probada con 11 variantes sobre `HEAD`** incluidas `LICENCE*` británicas, **más
   `README.md` = 200 como control positivo.** Sin el control, un 404 de red se lee como ausencia.

## P81 — El patrón «propone diff, confirma persona, escribe sólo el delta» como reconciliación de registro genérica (APAC de origen, global de aplicación)

**Portado de [`nexorin9/tumor-registry-sync`](https://github.com/nexorin9/tumor-registry-sync) (MIT
canónico, 2026-11-17). Se porta el DISEÑO, y además el código es redistribuible.**

**La forma, abstraída del cáncer:** cuando existe un **registro especializado** que debe concordar con
un **sistema autoritativo** (el EHR), no se sincroniza — **se reconcilia**:

1. **Índice maestro** como clave de emparejamiento, no heurística de nombre.
2. **Consulta por lotes** al autoritativo (aquí, FHIR) por ese índice.
3. **Diff campo a campo con valor sugerido**, no un volcado.
4. **Confirmación humana** por campo.
5. **Escritura idempotente SÓLO de los campos cambiados.** Reejecutar no debe producir efecto.

**Por qué importa más allá del plano:** es la arquitectura que satisface simultáneamente la postura de
NAACCR (humano en el bucle) y la preferencia de la **PMDA** japonesa por **algoritmos bloqueados** —
porque lo que decide no es un modelo que reaprende, es **una persona sobre un diff**. ⇒ **Un mismo
diseño vendible en los dos regímenes más exigentes del plano.**

⚠️ **Y el detalle de implantación que explica su adopción: la interfaz es una macro de Excel/WPS.** El
competidor real de este plano, como en c24, **es una hoja de cálculo**; esta pieza no la combate, **la
habita.** ⇒ **No se propone sustituir la hoja: se propone ponerle un motor debajo.**

## P82 — LATAM: construir contra un hueco que certifica el órgano de control del Estado (Chile primero, con verificación previa obligatoria)

**La cadena normativa, citable:** **Ley 21.258** (2020-09-02) hace del cáncer **enfermedad de
notificación obligatoria** y manda a la **Subsecretaría de Redes Asistenciales** desarrollar el
**Registro Nacional de Cáncer**; **Decreto 42 (2021)** lo reglamenta; el registro **opera una vez que
MINSAL publique la norma técnica** que lo regula. **Y la Contraloría constató la plataforma FUERA DE
USO por defectos de construcción, con base incompleta y desactualizada.**

⛔⛔ **PASO 0, NO NEGOCIABLE: VERIFICAR EL ESTADO A 2026.** Las fuentes localizadas son de **2020–2023**
y **no se estableció** si la norma técnica se publicó, si la plataforma se repuso ni si corre hoy.
**Esta receta NO se presenta a un cliente sin cerrar eso primero.** Es la acción nº1 del registro de
huecos de c25.

**Si el hueco sigue abierto, el encargo tiene una forma poco habitual y ventajosa:** no hay que
convencer al comprador de que existe un problema — **lo dice su propio auditor.** La propuesta se
estructura como **reposición**, no como innovación:

1. **El canal de notificación obligatoria primero** (es la obligación legal vigente), no el panel.
2. **`CanReg5` (GPL-3.0) como sistema de registro poblacional**, corriendo al lado — es lo que la red
   **GICR** de la IARC ya apoya en **19 países** de la región, así que no es una apuesta local.
3. **Catálogos CIE-O**: existe [`syslab-cl/CIE-O-3.1`](https://github.com/syslab-cl/CIE-O-3.1) con los
   catálogos oficiales de topografía y morfología. ⛔ **Su `LICENSE` son 132 B truncados (P80, forma 2)
   y la CIE-O es obra de la OMS/IARC: SE PIDE ACLARACIÓN DE LICENCIA AL AUTOR Y SE RESUELVE EL DERECHO
   DEL CONTENIDO CON LA IARC ANTES DE REDISTRIBUIR NADA.** Entretanto se usa como referencia de
   lectura.
4. **La pieza de metodología LATAM con licencia limpia es
   [`VigilanciaOIIS/regina`](https://github.com/VigilanciaOIIS/regina)** (MIT canónico) — se cita como
   método, no como sistema.
5. **Brasil como segundo mercado por volumen**, con las piezas reales del RHC del **INCA** ya
   publicadas aunque **sin licencia**:
   [`natpaiva/qualidadedados_rhc`](https://github.com/natpaiva/qualidadedados_rhc) (completitud e
   inconsistencias del RHC) y
   [`dnksaraiva/painel-cancer-ovario`](https://github.com/dnksaraiva/painel-cancer-ovario) (RHC
   2008–2022, pusheado **2026-11-30**). ⇒ **El análisis de CALIDAD del dato del RHC ya lo hace la
   comunidad: el hueco es el canal, no el panel.**

## P83 — Conformidad mCODE sin redistribuir la norma (EMEA y Global)

**El problema de licencia, medido:** [`HL7/fhir-mCODE-ig`](https://github.com/HL7/fhir-mCODE-ig) **no
tiene fichero de licencia en 11 variantes sobre `HEAD`** (`README.md` = 200 como control; el README
tampoco la declara) y está **parado desde 2025-08-20**. Las herramientas de su órbita sí son
**Apache-2.0 canónico exacto**.

**La regla operativa, en una línea: la IG se LEE como especificación; no se redistribuye, no se
vendoriza, no se copia a un repo de cliente.** Lo que se entrega:

1. **Perfiles propios del cliente**, generados desde la lectura de la especificación, con autoría del
   cliente — la misma maniobra que esta KB ya usa con `gematik` en Alemania, pero **al revés**: allí la
   spec es Apache y se puede anclar; **aquí no lo es y hay que producir artefacto propio.**
2. **[`mcode/mcode-coverage-checker`](https://github.com/mcode/mcode-coverage-checker)** (Apache-2.0)
   como **puerta de conformidad en CI**: cada *bundle* FHIR del cliente se mide contra cobertura mCODE
   en cada *build*.
3. **[`mcode/mcode-omop`](https://github.com/mcode/mcode-omop)** (Apache-2.0) cuando el destino es
   investigación secundaria: lleva el modelo clínico al **OMOP Oncology CDM** sin pasar por el registro.
4. **El contexto regulatorio EMEA que da urgencia, con sus fechas en conflicto DECLARADAS, no
   promediadas:** el **EHDS** entró en vigor el **26 de marzo de 2025**; una fuente dice que empezó a
   aplicarse en **marzo de 2026** con calendario escalonado, y otra que la obligación de compartir
   para **uso secundario** llega **desde 2029**. ⇒ **Se diseña para uso secundario desde el principio y
   no se promete una fecha.** Y el **«Digital Omnibus on AI»** (en vigor **julio de 2026**) **aplazó**
   los requisitos de alto riesgo: sistemas autónomos a **diciembre de 2027**, IA en productos
   regulados como los dispositivos médicos a **agosto de 2028**.

⇒ **Argumento de venta EMEA: el aplazamiento da una ventana de ingeniería, no una excusa. Quien llegue
a diciembre de 2027 con la traza ya construida no hace nada; quien llegue sin ella rehace el producto.**

## P84 — Analítica de registro poblacional donde el GPL-3.0 de `CanReg5` es un ACTIVO y no un problema (Global, LATAM y APAC primero)

**La trampa que hay que no pisar:** `CanReg5` es **GPL-3.0** y es, a la vez, el sistema más adoptado
del plano (**38★ / 19 forks**, push **2026-12-01**) y el de un organismo de la **OMS**. La reacción
refleja — «copyleft, descartar» — pierde el único sistema con adopción real.

**La arquitectura que lo convierte en activo:**

1. **`CanReg5` es el sistema de registro.** No se forkea ni se enlaza. **Se corre.**
2. **El agente vive en otro proceso** y habla por **exportaciones** — el modo nativo de un registro
   poblacional.
3. **Su control de calidad se usa como ORÁCULO.** Si el borrador del agente no pasa el QC de CanReg5,
   no llega a la persona. ⇒ **Se obtiene gratis un verificador que el cliente ya acepta como
   autoridad, y ni una línea de GPL entra en el entregable.**
4. **Lo propietario es el orquestador**, sobre **BSD-3-Clause de IMS** y **Apache-2.0 del CDC**.

**Por qué es la receta con mejor relación esfuerzo/credibilidad del pase:** el argumento ante un
ministerio no es «nuestro modelo es bueno», es **«su propio sistema de registro valida nuestra
salida»**. ⚠️ **Y el límite de alcance, repetido porque es donde se pierde el encargo: CanReg5 es
POBLACIONAL y recibe casos YA ABSTRAÍDOS. No abstrae historias clínicas. No se propone como respuesta
a un encargo de auto-abstracción (eso es P79).**

## P85 — Codificador ORPHAcode asistido con el clínico como FIRMANTE, sobre cinco piezas permisivas que ya existen (EMEA primero)

**El hueco al que responde:** `orphacode` devuelve **9 repos en todo el mundo**, techo **3★**, y
**ninguno conecta con un HIS**. La infraestructura europea existe (ORPHAcodes en los elementos comunes de
todos los registros ERN, catálogo My Health@EU, proyecto OD4RD) y **el conector al punto de atención no**.

**Las piezas, todas con licencia leída por bytes el 2026-12-07:**

1. **Vocabulario y nomenclatura** — [`berntpopp/orphanet-link`](https://github.com/berntpopp/orphanet-link)
   (**MIT**, 1.067 B / `70de6154da63`) como servidor MCP de Orphanet, y
   [`berntpopp/hpo-link`](https://github.com/berntpopp/hpo-link) (**MIT**, el mismo fichero) para HPO.
2. **Extracción de fenotipo desde la nota** — [`phentrieve/phentrieve`](https://github.com/phentrieve/phentrieve)
   (**MIT**, 1.067 B / `45795f67a024`), que mapea texto clínico libre a términos HPO.
3. **Identidad de enfermedad** — [`andrawaag/rare-disease-reconciliator`](https://github.com/andrawaag/rare-disease-reconciliator)
   (**MIT**, 1.090 B / `7724fe860772`) para reconciliar Orphanet ↔ OMIM ↔ MONDO, **que es el problema
   real**: el mismo trastorno tiene tres identificadores y el registro quiere uno concreto.
4. **Los ficheros de codificación** — [`orphanet-rare-diseases-issues/RD-CODE`](https://github.com/orphanet-rare-diseases-issues/RD-CODE)
   (**CC BY 4.0**, 376 B / `f0d3734b6fa3`), **que es redistribuible, al contrario que casi todo lo demás**.
5. **Modelo de datos de destino** — [`BIH-CEI/rd-cdm`](https://github.com/BIH-CEI/rd-cdm) (**MIT**,
   1.121 B / `c9359cbff49a`). ⛔ **NO uses `BIH-CEI/rarelink` del mismo grupo: su `LICENSE` NO es
   Apache-2.0 (4(d) reescrita, subcláusula (e) inventada — Trend 72).**

**Cómo se cablea:** nota clínica → `phentrieve` propone términos HPO → `hpo-link` y `orphanet-link`
resuelven y jerarquizan → el reconciliador propone **un** ORPHAcode con sus equivalentes → **se presenta
al clínico como BORRADOR CITADO, con el término HPO que lo sostiene y el fragmento de la nota que lo
originó** → **el clínico firma** → se escribe en el `rd-cdm`.

**Qué evidencia produce:** por cada código asignado, la cadena término HPO → fragmento de origen →
identificador reconciliado → firmante y sello de tiempo. **Es la guía de uso homogéneo que el propio
proyecto RD-CODE declara que falta** (Trend 79).

⚠️ **EL LÍMITE DE ALCANCE QUE DECIDE EL ENCARGO: el ORPHAcode NO ESTÁ EN EL TEXTO LEGAL DEL EHDS y muchos
Estados no tienen mandato exigible. NO se vende esto como cumplimiento del EHDS. Se vende como
PREPARACIÓN, y el argumento honesto es que el coste de codificar retrospectivamente una cohorte entera
cuando llegue el mandato es mayor que el de codificar en el flujo desde ahora.**

**TEST DE ACEPTACIÓN (ejecutable, sin contraparte ni credencial):** tomar N casos de
[`monarch-initiative/phenopacket-store`](https://github.com/monarch-initiative/phenopacket-store)
(**BSD-3-Clause**, 1.505 B / `fbf52d70fd8b`), que traen fenotipo y diagnóstico ya curados; **ocultar el
diagnóstico**; pasar la narrativa por la cadena; y medir **en qué proporción el ORPHAcode propuesto en
las k primeras posiciones coincide con el curado**. ⚠️ **ESTE TEST NO REQUIERE PHI, NI BAA, NI PERMISO DE
NADIE: el corpus es público y permisivo. NO HAY EXCUSA PARA NO EJECUTARLO.**

## P86 — Reanálisis anual de la cohorte no diagnosticada con el ÚNICO motor permisivo del plano (Global, North America primero)

**Por qué es la receta con mejor relación valor/riesgo del pase:** el paciente de enfermedad rara sin
diagnóstico no es un caso cerrado, es una **cohorte que se reanaliza** — las ontologías y las bases de
variantes cambian cada año, así que el mismo exoma rinde distinto en 2027 que en 2026. **Y es un trabajo
recurrente, que es la forma de ingreso que un studio quiere.**

**La pieza central y la razón de elegirla:** [`populationgenomics/talos`](https://github.com/populationgenomics/talos)
(**MIT**, 1.087 B / `d0808921e11a`, **91★**, push 2026-12-06) hace exactamente reanálisis **y es el ÚNICO
motor permisivo de volumen del plano**. ⚠️ **Los alternativos son todos copyleft y eso NO los descarta,
los COLOCA: `Exomiser` (AGPL-3.0, 34.519 B), `seqr` (AGPL-3.0, 34.520 B, 222★).**

**Cómo se cablea sin contaminar el entregable:** `talos` (MIT) corre como el motor del studio;
**`seqr`/`Exomiser` se corren AL LADO como SEGUNDA OPINIÓN, hablando por sus interfaces, nunca
forkeados**; el intercambio entre todo es **Phenopacket** (`ga4gh/phenopacket-schema`, **BSD-3-Clause**,
1.544 B / `e719a5083705`). ⛔ **NO metas [`phenopackets/phenopacket-tools`](https://github.com/phenopackets/phenopacket-tools)
en un entregable cerrado: es GPL-3.0 (35.244 B) aunque el esquema sea BSD-3. Usa
[`P2GX/ga4ghphetools`](https://github.com/P2GX/ga4ghphetools) (BSD-3-Clause, 1.501 B / `11c271891b32`)
para el utillaje.**

**Qué evidencia produce:** la **línea base**. Rendimiento de la cohorte antes y después, por año de
reanálisis, con la versión de cada ontología y base de variantes fijada en el informe.
⚠️⚠️ **Y ESTE ES EL PUNTO DE TODO EL PASE: el comprador de este plano NO es cumplimiento, es desarrollo
clínico o un programa de genómica (Trend 78), Y ESE COMPRADOR EXIGE UNA LÍNEA BASE, algo que el comprador
de cumplimiento nunca pide. Un studio que llega sin plan de medición de línea base pierde este encargo
aunque su pipeline sea mejor.**

**TEST DE ACEPTACIÓN:** congelar dos cortes de ontología separados por ≥12 meses, correr la misma cohorte
de `phenopacket-store` contra los dos y **demostrar que el delta de rendimiento es atribuible al cambio
de ontología y no al código**. Si no se puede atribuir, el informe anual no vale nada.

## P87 — Compuerta de licencia v10: las CUATRO formas nuevas de c26, y por qué la lectura en modo texto hay que prohibirla (global)

**`c25` dejó la compuerta en v9. Este pase añade cuatro formas, una de ellas en el PROPIO INSTRUMENTO.**

1. **PUNTERO DE LICENCIA.** Un `LICENSE` que no concede nada y remite a una web.
   **Sonda:** si el fichero existe y mide **< 400 B** y contiene `http`, **NO ES UNA CONCESIÓN**.
   Caso: `obophenotype/human-phenotype-ontology`, **90 B / `534f0ba30b74`**. **Clasificar como
   `CONCESIÓN FUERA DEL REPOSITORIO`, nunca como «licenciado» ni como «sin licencia».**
2. **OTORGAMIENTO MODIFICADO QUE SE PRESENTA COMO Apache-2.0.** **Sonda:** comparar token a token contra
   el cuerpo canónico (**1.413 tokens hasta `APPENDIX`**) y **mirar expresamente la 4(d)**; exigir que
   exista la frase `The contents of the NOTICE file are for informational purposes only` y que **no haya
   subcláusula `(e)`**. Casos: `BIH-CEI/rarelink` (6 desvíos, 3 sustantivos) y
   `Wilhelm-Foundation/rare-archive` (3 desvíos).
3. **`NOASSERTION` VERDADERO SOBRE UN FICHERO QUE DICE «Apache».** **Regla:** un `NOASSERTION` sobre un
   fichero cuyo encabezado nombra una licencia conocida es **una señal de LEER, no de descartar**.
4. 🔴 **LECTURA EN MODO TEXTO QUE FALSEA LOS BYTES.** **Sonda:** `open(p,'rb')` **siempre**; y si
   `len(bytes) != len(texto.encode())`, **el fichero tiene CRLF y cualquier hash calculado en modo texto
   es una huella del DECODIFICADOR**. Caso: `OpenRare2026/OpenRare`, **1.090 B / `35f14f1cb3bd`** reales
   contra **1.069 B / `7d8e374e80c6`** en modo texto; **21 `CR`; 1.090 − 21 = 1.069, aritmética exacta.**
   **1 de 15 ficheros de este pase.**

**Y las dos sondas de canal, corregidas:**
- ⛔ **`gh api repos/<slug>/contents` da 403 para todo repo no adjuntado, y pasar ese 403 por `grep`
  produce SILENCIO indistinguible de «no hay fichero».** Sólo `search/*` y `raw.githubusercontent.com`
  alcanzan repos ajenos. **NUNCA filtres salida de `gh api` sin comprobar el código.**
- ⛔ **Un control de canal de un solo `README.md` es él mismo un falso negativo:** `muccg/rdrf` da
  `README.md` = 404 y está VIVO (su fichero es `README.rst`). **Usa varios nombres; basta UNO en 200.**

🟢 **Y la sonda de vida, RESUELTA DEFINITIVAMENTE, que llevaba dos pases en conflicto entre KBs:**
`financial` 26 midió que `git ls-remote --exit-code -h <url> HEAD` da **DEAD para todo repo vivo**, pero
`c25` de esta KB reportó **33/33 vivos** con una línea que menciona `-h`. **Reproducido aquí: con `-h` y
`HEAD` → 5/5 DEAD; sin `-h` y con `HEAD` → 5/5 LIVE; CON `-h` Y SIN `HEAD` → LIVE.** ==> ***!!! **LA
COMBINACIÓN ROTA ES `-h` JUNTO AL REFSPEC `HEAD`, PORQUE `-h` LIMITA EL LISTADO A *HEADS* Y ENTONCES SE
PIDE UNA RAMA LLAMADA «HEAD», QUE NO EXISTE NUNCA. `-h` SOLO FUNCIONA. LA DISCREPANCIA ENTRE LAS DOS KBs
QUEDA CERRADA: NINGUNA MINTIÓ, CORRIERON FORMAS DISTINTAS. FORMA PRESCRITA, UNA SOLA:
`git ls-remote --exit-code <url> HEAD`, Y SIEMPRE CON CONTROL NEGATIVO.** !!!***

## P88 — El Phenopacket como FRONTERA DE LICENCIA entre el sistema del cliente y el entregable del studio (global)

**El hallazgo de arquitectura que esta receta explota:** las **7** plataformas del plano son copyleft en
**6** (AGPL ×2, GPL, LGPL, EUPL) y la única permisiva es un registro de *investigadores*, no de
pacientes. **No existe ninguna plataforma de registro de pacientes de enfermedad rara con licencia
permisiva en el mundo.**

**La receta, y es de una línea:** poner la frontera de licencia **en el esquema de intercambio**, no en
el motor. A un lado, el sistema del cliente (`seqr` AGPL-3.0, `radar` AGPL-3.0, `rosalution` GPL-3.0,
`katsu` LGPL-3.0) **corriendo tal cual, sin fork**. Al otro, el pegamento del studio en **MIT**. En
medio, **`ga4gh/phenopacket-schema` (BSD-3-Clause, 1.544 B / `e719a5083705`)**, que **ninguno de los dos
lados contamina** — y que es **exactamente el contrato que `katsu` ya habla de forma nativa**.

**Por qué funciona y no es un truco:** un estándar que nadie puede redistribuir no se adopta, así que
**el esquema de intercambio es estructuralmente el punto más permisivo de cualquier pila** (Trend 74).
⇒ **Generalización para cualquier industria: cuando los motores de un plano son copyleft, busca el
formato de cable; si el formato es permisivo, la frontera del entregable va ahí, y la discusión de
licencia se termina antes de empezar.**

**Qué evidencia produce:** un diagrama de dependencias en el que **ninguna unidad de compilación del
studio enlaza con código copyleft**, demostrable con el manifiesto de dependencias y no con una promesa.

## P89 — Preparación de borrador del 臨床調査個人票 del lado LIMPIO de la frontera LGWAN (APAC, Japón)

**La restricción que define la receta, y no es legal sino topológica:** el canal del
**指定難病患者データベース** exige **`LGWAN`**, la red administrativa cerrada japonesa. **NINGÚN AGENTE EN
NUBE LA ALCANZA.** Y el censo en japonés da **0 real sobre 12** (Trend 76): el país con el único mandato
nominal del mundo no tiene código abierto encima.

**La arquitectura obligada:** el agente **nunca** toca el canal. Prepara el **borrador** del
臨床調査個人票 y del 医療意見書 del lado abierto, con sus citas a la historia clínica; **el 指定医 revisa,
corrige y es quien cruza la frontera y registra**. ⇒ **El entregable es la PREPARACIÓN y la TRAZA, no el
envío. Quien prometa envío automático no ha leído el requisito de red.**

**Qué evidencia produce:** por cada campo del borrador, el fragmento de origen y la versión del formulario
usada. **Y el registro explícito del consentimiento explicado al paciente, que la propia guía del MHLW
exige.**

⚠️ **DOS ITEMS DECLARADOS ABIERTOS SOBRE ESTA RECETA, porque construir sin cerrarlos es caro:**
**(a) CONFLICTO DE FECHAS SIN RESOLVER** — el MHLW sitúa el arranque del registro en línea en
**令和5年10月 (oct-2023)** y la prefectura de Kagawa fecha la función de 難病 en **令和6年4月 (abr-2024)**.
**(b) Los manuales medidos son el 2.50 de administraciones (sep-2026) y el 2.40 de centros (ago-2025):
NO SE LEYERON, sólo se localizaron.** **El cliente japonés tiene los dos y la primera reunión debe pedirlos.**

## P90 — La tabla de equivalencia regional como entregable, porque en LATAM no hay nada que bifurcar (LATAM)

**La medida que lo justifica:** `enfermedades raras` → **23** repos, todos **0–2★ y sin licencia**, casi
todos trabajos de fin de grado; `doenças raras` → **18**, con exactamente **DOS** piezas con licencia
legible ([`josircg/saudesraras`](https://github.com/josircg/saudesraras), **EUPL-1.2**, 13.865 B /
`6e5399ad2f45`; y [`albertolopes/apemigos`](https://github.com/albertolopes/apemigos), **MIT**).
**Contra 1.640 en inglés.** ⇒ **No hay base regional que forkear. Por eso el artefacto facturable es la
TABLA, no el código.**

**Qué contiene la tabla, y es trabajo de analista, no de programador:** para cada país, el instrumento
vigente y su JERARQUÍA NORMATIVA, la definición de prevalencia que usa, el vocabulario que exige, y el
canal al que hay que entregar. **Brasil es el caso que enseña por qué la jerarquía es una columna y no
una nota al pie: su política vive en la Portaria GM/MS nº 199/2014, define enfermedad rara como hasta
65 por 100.000 (art. 3), y hay un `PL 4.997/2024` en trámite —audiencia pública 18-03-2026— cuya autora
argumenta que la portaria es FRÁGIL Y REVOCABLE** (Trend 77).

**La regla de construcción que se deriva de eso:** **el entregable se ancla en la DEFINICIÓN
EPIDEMIOLÓGICA (65/100.000), que es estable sea cual sea el vehículo legal, y NO en la portaria, cuya
jerarquía está en disputa abierta en el Congreso.**

⚠️ **HUECOS DECLARADOS DE ESTA RECETA: Chile (Ley Ricarte Soto), Argentina (Ley 26.689), México y
Colombia NO SE PUDIERON VERIFICAR en este pase — la búsqueda devolvió sólo material brasileño y lo digo
en vez de rellenarlo. La tabla sale con Brasil instrumentado y los otros cuatro como CASILLA ABIERTA,
que es más honesto y más útil que cuatro filas inventadas.**

## Pase 2026-12-08 (c27) — recetas del plano de la rehabilitación y la CIF (P91-P96)

> **Las seis recetas de este pase comparten una premisa que el pase MIDIÓ: en este plano el vocabulario
> agéntico YA ESTÁ RESUELTO y es permisivo, y lo que no existe es el GENERADOR DEL INSTRUMENTO DEL
> PAGADOR.** Por eso ninguna receta propone entrenar un modelo: todas proponen cablear piezas que ya
> existen alrededor de una cuenta auditable y de una firma humana.

## P91 — Generador asistido de Sección GG para IRF-PAI, con el clínico como FIRMANTE (North America, y es el hueco más monetizado de esta KB)

**El hueco:** el **IRF-PAI v4.4** (vigente 2026-10-01) exige Sección GG —**GG0130** autocuidado y
**GG0170** movilidad— en escala de 6 puntos al ingreso y al alta, **15 ítems, puntuación 15–90**, y el
IRF-QRP calcula las medidas de alta a partir de ellos. **`IRF-PAI` devuelve 0 repositorios en el mundo y
`section GG CMS` devuelve 0.**

**Piezas, todas con licencia verificada por bytes en este pase:**

| Papel en la receta | Pieza concreta | Licencia verificada por bytes |
|---|---|---|
| Vocabulario funcional | [eigenbau/mcp-icf-browser](https://github.com/eigenbau/mcp-icf-browser) | Apache-2.0 **modificado** (10.759 B) ⚠️ auditar §4(d) |
| Lectura de nota clínica → nivel de funcionamiento | [cltl/aproof-icf17-classifier](https://github.com/cltl/aproof-icf17-classifier) | MIT (1.103 B) |
| Escalado de categorías de la anterior | [cltl-students/Susana_Chen…ICF_Classification](https://github.com/cltl-students/Susana_Chen_From_9_to_17_Categories_Weakly_Supervised_Sentence-Level-ICF_Classification) | MIT (1.103 B) |
| Sesión / participante / dispositivo | [introlab/opentera](https://github.com/introlab/opentera) | Apache-2.0 canónico |
| Señal objetiva de movilidad | [mad-lab-fau/gaitmap-datasets](https://github.com/mad-lab-fau/gaitmap-datasets) | MIT (1.072 B) |

**Cableado:**
1. OpenTera aporta el modelo de sesión y el expediente del episodio de rehabilitación.
2. El clasificador CLTL lee las notas de terapia del episodio y propone **nivel de funcionamiento** por dominio; el MCP de la CIF resuelve y **valida el código con su calificador** (`d450.2.3`).
3. Una capa de **mapeo CIF → Sección GG** traduce al vocabulario del formulario. ⚠️ **ESTE MAPEO ES EL ENTREGABLE Y NO EXISTE EN ABIERTO: es la propiedad intelectual del encargo.**
4. El sistema **propone** los 15 ítems con su evidencia (la frase de la nota que sostiene cada uno) y **el clínico firma**. Nunca escribe el instrumento sin firma.
5. Se calcula la puntuación 15–90 **con la aritmética del manual de CMS** y se compara con la del sistema propietario del cliente: **esa diferencia es la prueba de aceptación.**

**Evidencia que produce:** por cada ítem, el texto fuente, el código CIF intermedio, la versión del
mapeo y el firmante. **Es lo que un auditor de CMS pide y es lo que ningún scribe ambiental entrega.**

⚠️ **PRECONDICIÓN QUE NO CUMPLÍ: NO LEÍ EL IRF-PAI v4.4.** Localicé
`irf-pai-version-4-4-effective-10-01-2026.pdf` y no lo abrí. **No arranquéis esta receta sin leer la
especificación de los ítems: el mapeo del paso 3 depende enteramente de ella.**

## P92 — Calculadora auditable del **実績指数** japonés, con los TRES términos separados (APAC, Japón)

**El hueco:** el índice que fija el precio de la cama en el 回復期リハビリテーション病棟 es un **cociente**,
y **cero repositorios en el mundo lo implementan**. Un solo repo MIT de 0★ toca su numerador.

**La receta, y su punto entero es la SEPARACIÓN DE TÉRMINOS** (lección de `energy` 37: un deber con forma
de cociente se censa término a término):

```
  [numerador  CLÍNICO] Σ ganancia de ítems MOTORES del FIM      ← bodyworkself/-ADL- (MIT) predice esto
  [denominador ADMIN ] Σ (días de estancia ÷ días tope de sala)  ← dato del HIS, no del terapeuta
  [TERCER TÉRMINO    ] regla de exclusión, TOPE 20 % (era 30 %)  ← mueve el resultado más que los otros dos
```

**Piezas:** [bodyworkself/-ADL-](https://github.com/bodyworkself/-ADL-) (MIT, 1.069 B, 0★, TypeScript,
pronóstico FIM en ictus) + [introlab/opentera](https://github.com/introlab/opentera) (Apache-2.0) para
el episodio + una capa de reglas explícita para la exclusión.

**Cableado:**
1. Cada término se calcula en un módulo propio y **emite su propio registro**, porque cada uno tiene un dueño distinto en el hospital (terapia / admisión / dirección).
2. La **regla de exclusión se implementa como política declarativa**, no como `if` enterrado: el tope del **20 %** y el umbral cognitivo de **14 puntos** son parámetros con fecha de vigencia.
3. El sistema reporta el índice **y la sensibilidad del índice a la exclusión**: «con estos pacientes excluidos, 43,1; con el tope agotado, 46,8».
4. ⚠️ **Guardarraíl obligatorio, y es la razón de ser de la receta:** el objetivo es **auditar y explicar** el índice, **no maximizarlo**. Un sistema que recomiende a QUIÉN excluir para subir el índice es manipulación de un indicador de pago. **La receta se entrega con esa capacidad explícitamente ausente y eso se escribe en el contrato.**

⚠️ **GRADO DE FUENTE: los umbrales (42/32/37/32, 48 para el加算, tope 20 %, cognitivo 14) son COMENTARIO
DE PRACTICANTES, no 告示 ni 通知 del 厚生労働省, y medí un cartel hospitalario que seguía mostrando 40.
PARAMETRIZADLOS Y VERIFICADLOS CONTRA FUENTE PRIMARIA ANTES DE FACTURAR CON ELLOS.**

## P93 — Prueba de aceptación ANTES del producto, sobre dato abierto y sin paciente (Global) — **y esta receta SÍ se puede ejecutar hoy**

**El problema que esta flota arrastra: siete pases consecutivos sin ejecutar nada.** Esta receta existe
para que el próximo pase no tenga excusa.

**Piezas:** [mad-lab-fau/gaitmap-datasets](https://github.com/mad-lab-fau/gaitmap-datasets) (MIT, 12★,
acceso normalizado a datasets **abiertos** de marcha) + [Kaminyou/PathoOpenGait](https://github.com/Kaminyou/PathoOpenGait)
(MIT, IEEE JBHI 2024) + el MCP de la CIF.

**El experimento, que no necesita contraparte ni credencial ni dato clínico:**
1. Tomar una cohorte de marcha **abierta** vía `gaitmap-datasets`.
2. Hacer que la cadena agéntica emita el **dominio CIF de movilidad con calificador** para cada caso.
3. Medir **concordancia entre dos pasadas** (estabilidad) y **concordancia contra la etiqueta del dataset** (acierto), por dominio.
4. **Publicar la matriz de confusión por dominio CIF antes de prometer nada a un cliente.**

**Por qué es la receta más ejecutable que ha producido esta KB, junto con la P85 de c26:** **sin PHI, sin
BAA, sin contraparte, sin credencial — un dataset MIT y un portátil.** ⚠️ **Y NO LA EJECUTÉ.** Lo digo
en vez de presentarla como hecha. **Es la acción nº2 que dejo abierta.**

## P94 — Despliegue del paquete DHIS2 de rehabilitación de la OMS, con la ventana de reporte global abierta (Global; LATAM y África primero)

**La oportunidad, y tiene FECHA:** la OMS publica el *RHIS – rehabilitation toolkit* con **paquete DHIS2
preconfigurado** (formularios + cuadros de mando) y **15 indicadores: 8 nucleares para toda instalación,
1 de primaria, 6 para instalaciones con sala de rehabilitación dedicada**. Según documento ministerial
secundario, la **recogida de datos por país corre de noviembre de 2026 a enero de 2027**.

**Precedente real y replicable:** **Uganda priorizó 6 indicadores nucleares y los lanzó en DHIS2 en 25
instalaciones de referencia.** ⇒ **No es una hipótesis: es un caso publicado con número de
instalaciones.**

**Cableado:**
1. Importar el paquete de metadatos de la OMS en el DHIS2 **que el ministerio ya opera** (esta KB tiene DHIS2 mapeado desde c15).
2. **Priorizar un subconjunto de los 8 nucleares** — la lección de Uganda es que se empieza por 6, no por 15.
3. Capa agéntica **encima del cuadro de mando, no dentro del formulario**: detección de instalaciones que dejan de reportar, de valores imposibles y de huecos de cobertura.
4. El entregable vendible es el **informe país** de la ventana de reporte, no el software.

⚠️ **NO DESCARGUÉ EL PAQUETE.** Su **licencia, su formato de metadato y su importabilidad quedan
DECLARADOS NO VERIFICADOS**, y es la acción nº1 que dejo abierta. **Toda esta receta descansa en fuente
secundaria. No la vendáis sin abrir el paquete primero.**

## P95 — Compuerta de licencia v11: las TRES formas nuevas de c27, y por qué la §4(d) deja de ser sospecha y pasa a sonda obligatoria (global)

**Se añaden a la compuerta heredada (v10 de c26) estas sondas, todas derivadas de defectos MEDIDOS en
este pase:**

1. 🔴 **SONDA §4(d) OBLIGATORIA EN TODO APACHE-2.0.** `diff` contra el canónico (**11.358 B, md5 `3b83ef96387f`, empieza por `\n`**). **Tres pases consecutivos, tres autores, tres planos, el mismo §.** c26 predijo que la 4(d) era el sitio; c27 lo confirma en `eigenbau/mcp-icf-browser` («excluding **those**» → «excluding **any**»). **Un recorte de bytes en Apache es NORMAL (el apéndice); una edición dentro de los términos NO.**
2. 🔴 **SONDA DE STUB SIN CONCESIÓN.** Ante un `LICENSE` de **menos de 200 B**, buscar **texto de concesión**, no longitud. Si no hay ninguno y el lenguaje del repo es **R**, leer `DESCRIPTION`: la convención `usethis` pone `License: MIT + file LICENSE` allí y deja 43 B de metadato en `LICENSE`. ⇒ **Recuperable preguntando, inusable tal cual.**
3. 🔴 **SONDA DE EXISTENCIA POR CÓDIGO HTTP, NUNCA POR CUERPO.** `raw.githubusercontent.com` responde **`404: Not Found` como CUERPO** (14 B, 3 palabras). Una prueba de vacuidad convierte una **ausencia** en un **defecto falso de 14 bytes**. Usad `-w '%{http_code}'`.
4. 🔴 **SONDA DE LICENCIA DE CONTENIDO, SEPARADA DE LA DEL CÓDIGO.** Si el repo empaqueta datos de un organismo normalizador (`data/*.json` con clave `source`), **la insignia del README NO los cubre.** Caso: Core Sets de la CIF, 30.476 B, «ICF Research Branch in cooperation with WHO», **sin concesión**.
5. 🟡 **SONDA `archived` SEPARADA DE `pushed_at`.** Son **dos campos**. `CC-RMD-EpiBio/automated-ICF-coding` tiene `pushed_at` de hace 6 meses **y `archived=true`**, y un roundup me lo recomendó como «el punto de partida más completo».
6. 🟡 **PROHIBIDO CITAR UN md5 DE UNA PASADA ANTERIOR SIN RE-MEDIRLO.** c27 refutó los dos anclajes md5 de c26 sobre el mismo fichero (**`cfc7749b96f6` y `c71d239df917` son erróneos; los reales son `3b83ef96387f` y `86d3f3a95c32`**) y confirmó que **el recuento de bytes de c26 era correcto.** **Los bytes se heredan; los hashes se re-miden.**
7. 🔴 **CANAL PROHIBIDO, heredado y reconfirmado:** `curl -sI https://github.com/<slug>` devuelve **403 tanto para repo vivo como inexistente** ⇒ **cero información**. Usad `git ls-remote -h` (vivo 1–24 refs; control inexistente **0 refs**) y `raw.githubusercontent.com` por **código**.

## P96 — La tabla de equivalencia del instrumento como entregable, porque los dos pagadores duros piden cuentas INCOMPATIBLES (North America + APAC, con casilla abierta en EMEA y LATAM)

**El hallazgo que la sostiene: los dos deberes duros del plano no son variantes del mismo formulario, son
aritméticas distintas.** North America pide un **vector de 15 ítems en escala de 6** puntuado 15–90;
Japón pide un **cociente** de ganancia FIM sobre estancia corregida, con **tope de exclusión del 20 %**.
**No hay traducción directa: el americano mide ESTADO en dos momentos, el japonés mide EFICIENCIA de la
ganancia.**

| Región | Instrumento | Naturaleza | Código abierto que lo implementa | Estado de verificación |
|---|---|---|---|---|
| **North America** | IRF-PAI v4.4 / Sección GG (IRF-QRP) | vector de estado, 15 ítems, 15–90 | **CERO en el mundo** | especificación localizada, **PDF no leído** |
| **APAC (Japón)** | 実績指数 del 回復期リハビリテーション病棟 | **cociente** con tope de exclusión | **CERO** (1 repo MIT de 0★ toca el numerador) | umbrales por **comentario**, **no 告示** |
| **EMEA (Alemania)** | § 37 SGB IX + QS-Reha | **deber de SISTEMA certificado**, no de fichero | n/a — no hay formato | CIF **nombrada**; **no hallé regla de reporte estructurado** |
| **LATAM (Brasil)** | Portaria Conjunta MDS/INSS 2/2015 (**BPC**) | evaluación basada en componentes de la CIF | **CERO** | vigente y **estrecha**; RCPD sólo «toma en cuenta»; PL **en comisión**, ~900 días |

⇒ **El entregable es la tabla, no el software**, y es exactamente la forma que c26 adoptó para LATAM
(`P90`) por la razón opuesta: **allí no había nada que bifurcar; aquí hay DOS cosas que no se pueden
unificar.**

🔵 **La casilla EMEA es la oportunidad más limpia del pase y nadie la ha nombrado:** Alemania obliga a
**certificar** un sistema de calidad orientado a la CIF **sin prescribir un fichero**. ⇒ **Donde el deber
no tiene formato, el formato es el producto** — y el § 37 Abs. 1 pide además **análisis comparativos de
calidad**, que es un cliente que necesita, por definición, datos comparables que hoy no lo son.

⚠️ **HUECOS DECLARADOS DE ESTA RECETA: Canadá tiene el mejor licenciante del plano (`introlab/opentera`,
Sherbrooke) y NO BUSQUÉ SU INSTRUMENTO** — ni el NRS canadiense ni el equivalente provincial. **Reino
Unido, Nórdicos, Italia, Francia, China, Corea, India, México, Argentina, Chile y Colombia NO SE
TOCARON en este plano**, y lo digo en vez de rellenar cuatro filas inventadas.

## P97 — Migración OpenREM → `dozimetrix`: la bisagra copyleft→MIT del plano de la dosis (Global) — **y su supuesto central está SIN EJECUTAR, así que la receta empieza por probarlo**

**El problema:** OpenREM es lo único en producción del plano, es **GPL-3.0-or-later con permiso adicional
§7** (Royal Marsden) y arrastra **`django>=3.2.25,<4`**, es decir un Django **EOL desde abril de 2024** con
el `<4` prohibiendo subir. Un producto propietario no puede nacer de un fork suyo sin contagio.

**La bisagra medida:** `cstroie/dozimetrix` (**MIT canónico**, `LICENSE` 1.070 B / 169 w / 21 l,
md5raw `42ef469e802b`, sha256ns `5cc8037accaa`) declara en su README que **importa una base de datos
OpenREM existente.** Si eso es cierto, **el histórico de dosis cruza de copyleft a permisivo sin
reinterpretar un solo RDSR.**

**Cableado:**
1. **PRIMERO, LA PRUEBA DEL SUPUESTO — y es el paso 1 a propósito.** Levantar OpenREM
   (`bitbucket.org/openrem/openrem`) con su base de ejemplo, ejecutar el importador de `dozimetrix`
   (Python 3.12 + FastAPI + SQLAlchemy 2 + Alembic, MariaDB o SQLite) y **comparar recuentos por
   modalidad y medianas de CTDIvol/DLP por protocolo entre origen y destino.** ⚠️ **Si no cuadra, esta
   receta se cae entera: dilo y para.** `G28-5` lo marca como no verificado.
2. **Ingesta.** `dozimetrix` acepta **DICOM store, query/retrieve, RDSR y cabeceras de imagen** con
   adaptadores por fabricante. Donde no se quiera tocar el PACS, poner delante
   [giacbli/DcmStoreService](https://github.com/giacbli/DcmStoreService) (MIT+terceros, 3.315 B) como
   receptor de RDSR a disco.
3. **Parseo y modelo.** `pydicom` (2.243★, dependencia declarada de los dos sistemas). Para **EMITIR** el
   SR del informe —no sólo leerlo— [ImagingDataCommons/highdicom](https://github.com/ImagingDataCommons/highdicom)
   (MIT, 246★, pusheado 2026-12-09).
4. **Arquitectura de referencia para el trozo de ingeniería.** [juhansa/rdsr_solution](https://github.com/juhansa/rdsr_solution)
   separa dominio / parser / PACS / servicios / almacenamiento. 🔴 **NO SE PUEDE COPIAR: SIN LICENCIA
   (8 rutas probadas a 404). Se lee como diseño, no se incorpora.**
5. **Gráficas sin deuda de licencia.** `dozimetrix` usa **ECharts (Apache-2.0)**; OpenREM ya usa
   **`plotly==5.24.1` (MIT)** desde 1.0.0b3 (2025-12-02). **Ninguno de los dos necesita Highcharts, y la
   ficha pública que dice lo contrario está desfasada (Trend 94).**

**Qué evidencia produce:** el histórico de dosis en un almacén **MIT**, con trazabilidad de qué RDSR
sostiene cada evento de irradiación. 🟢 **Y la frase comercial que ningún competidor tiene hoy: «la
objeción Highcharts está muerta desde diciembre de 2025, lo verifiqué en el fichero de dependencias».**

## P98 — El informe anual de dosis como ENTREGABLE, porque es lo que el pliego compra (EMEA, Reino Unido primero)

**El hecho de compra (Trend 99):** un anuncio del NHS de 2025 contrata a un proveedor de física médica
para un **«annual dose survey — data extraction, analysis and report»** y para **asistir a las visitas de
la CQC**, del **2026-01-01 al 2028-12-31**. La obligación de fondo es **IR(ME)R 2017, anexo 2(e)**:
procedimiento de evaluación de dosis al paciente. **El comprador no quiere un monitor: quiere el informe.**

**Cableado:**
1. Extracción: `dozimetrix` o la exportación de OpenREM (ambas dan hoja de cálculo).
2. Análisis: [AKaturu/dicom-dose-audit](https://github.com/AKaturu/dicom-dose-audit) (**MIT canónico**,
   1.070 B, md5raw `26c2bbbb880d`) hace **exactamente** lo que el informe necesita: dosis de TC desde
   DICOM y SR, **marcado de outliers** y comparación de tendencias **entre protocolos y escáneres**.
3. Presentación: [nabihah-rahman/rdsr-project](https://github.com/nabihah-rahman/rdsr-project) (MIT,
   1.071 B) es la capa de visualización/filtrado/graficado de RDSR ya escrita.
4. Comparación contra NRD: los NRD **nacionales** del país del cliente (en UK, NRD nacionales; ver P100
   para el caso en que el regulador publica tablas).

**Qué evidencia produce:** el informe anual firmado, reproducible año a año desde la misma tubería, con
el dato crudo recuperable. ⇒ **Servicio recurrente con margen, no venta de licencia.**
⚠️ **El importe del contrato NO lo tengo (`G28-4`); el objeto y las fechas sí.**

## P99 — Auditoría pediátrica de TC contra las tablas chinas, que es la única obligación del plano que PIDE SOFTWARE por escrito (APAC, China)

**Por qué China y no EMEA:** **WS/T 851—2025** (NRD de TC pediátrica, recién nacido a **<15 años**,
cabeza/tórax/abdomen; emitida febrero 2025, **en vigor julio 2025**) **obliga al hospital a CONSERVAR los
informes de dosis del paciente y a hacer una REVISIÓN RETROSPECTIVA ANUAL.** Eso es retención +
agregación + revisión periódica: **un requisito de sistema, escrito en la norma.** La Comisión Europea,
en cambio, publicó en 2026 una **recomendación sin fecha** (Trend 96).

**Cableado:** `dozimetrix` es la pieza correcta y lo es por una razón literal: su README se describe como
**«paediatric-first DRLs»** y construye estadística por protocolo/procedimiento/equipo (mediana, boxplot,
histograma, tendencia) **para sostener NRD**. Encima:
1. Estratificación por banda de edad conforme a WS/T 851—2025 (**la norma la define por edad**).
2. `CTDIvol` y `DLP` desde el RDSR con `pydicom`.
3. Retención: el almacén normalizado de `dozimetrix` (MariaDB) cubre «conservar los informes».
4. La revisión anual: el mismo trabajo de P98, disparado una vez al año.
5. Complemento del lado adulto: **WS/T 908—2026** y **WS/T 637—2018** traen tablas de radiografía y TC de
   adulto.

**Qué evidencia produce:** el expediente de revisión anual, por banda de edad, con el percentil del centro
frente a la tabla nacional. ⚠️ **Las tres normas WS/T están citadas por fuente secundaria: `nhc.gov.cn`
NO RESUELVE desde este entorno (Trend 95). Antes de vender, que el cliente aporte el texto.**

## P100 — Compuerta de licencia v12: las TRES formas de este plano, y la primera regla de la flota que FALSIFICA una licencia con un umbral de bytes (global)

Añade a la compuerta de c27 (v11) tres sondas nuevas, todas medidas en este pase:

1. 🔴 **UMBRAL DE BYTES SOBRE MIT — nueva y la más barata de la flota.** Un fichero titulado
   **«MIT License»** que pese **menos de ~1.000 B está MUTILADO.** Caso medido:
   `NBrain-Studio/nbrain-dicom-dose-sr-radiation-audit`, **746 B**, cuya cláusula de garantía termina en
   `EXPRESS OR IMPLIED.` y **suprime entera** `IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE
   LIABLE…`. Control en el mismo pase: cuatro MIT canónicos a **1.070 / 1.070 / 1.071 / 1.080 B**.
   ⇒ **Un umbral de longitud NO verifica una licencia, pero la FALSIFICA** — que es la implicación de
   `financial` T216 que estaba sin medir.
2. ⚠️ **AVISO BESPOKE DE COPYLEFT ⇒ `NOASSERTION` SIN QUE HAYA RIESGO NUEVO.** OpenREM:
   **1.065 B** de aviso propio (GPL-3.0-or-later + **permiso adicional §7**: prohibido usar el nombre del
   Royal Marsden en prensa o anuncio público sin consentimiento escrito). **Hay que leer el §7 porque es
   una obligación de MARKETING, no de código** — y afecta a cómo se anuncia el proyecto al cliente.
3. 🔵 **FORJA ANTES DE CERO (Trend 92).** Antes de declarar que un plano no tiene incumbente abierto:
   `git ls-remote https://github.com/<slug>` **con control negativo**, y si da 0 refs, **buscar en
   Bitbucket y GitLab.** `openrem/openrem` no existe en GitHub y es el producto del plano.

**Y el procedimiento, con el algoritmo NOMBRADO, que es la petición de `financial` c28 a la flota:**
`curl` con **`%{http_code}` como guardia** (el cuerpo 404 de `raw.githubusercontent.com` **no está
vacío**, Trend 89 de c27), **8 rutas** antes de declarar ausencia, y los dos digests siempre juntos:
**`md5raw` = `md5sum` de bytes crudos** (columna de esta KB) y
**`sha256ns` = `tr -d '[:space:]' | sha256sum | cut -c1-12`** (columna de `legal`/`financial`).
📌 **Anclaje de conversión Apache-2.0, medido hoy sobre `pymedphys/pymedphys`: 11.357 B / 1.581 w / 201 l
⇒ `md5raw 86d3f3a95c32` ⇔ `sha256ns ddacef491153`.**

## P101 — El servicio separado como cobertura frente al copyleft del incumbente (Global)

**El problema:** el 42% adoptable del plano implica que, para un cliente que YA tiene OpenREM desplegado,
la opción realista no es migrar sino **construir al lado**. Un fork de OpenREM contagia GPL-3.0.

**Cableado:** no tocar OpenREM. Leer su **exportación** (hoja de cálculo) o su **base de datos** desde un
servicio propio, separado por proceso y por red:
1. `pydicom` + `highdicom` (MIT) para el lado DICOM del servicio nuevo.
2. `AKaturu/dicom-dose-audit` (MIT) como motor de outliers.
3. El análisis y el informe del servicio **no derivan** de código GPL ⇒ se licencian como se quiera.
4. Si hace falta cálculo de dosis: **`medicalphysics/OpenXRayMC`** (GPL-3.0, 31★, Monte Carlo para rayos X
   **diagnósticos**) y **`hdclark/DICOMautomaton`** (GPL-3.0, 91★) sirven de **referencia de validación en
   proceso aparte**, no de librería enlazada.

**Qué evidencia produce:** la misma que P98, sin heredar copyleft. ⚠️ **No soy asesor legal y esto no es un
dictamen: el límite «proceso separado» es una decisión que el cliente debe confirmar con su abogado. Lo que
aporto es la medición de qué fichero dice qué.**

## P102 — La tabla de equivalencia de NRD como entregable, porque las cuatro regiones piden magnitudes INCOMPATIBLES (North America + EMEA + APAC + LATAM)

**El hecho:** el mismo examen se audita contra magnitudes y autoridades distintas según región —
**Joint Commission** (índice de dosis por estudio + fuera de rango + benchmarking externo) y **ACR DIR**
**voluntario** en EE. UU., con **California** exigiendo por ley desde 2012 la dosis en la historia;
**NRD nacionales** bajo arts. 7/56 de **2013/59/Euratom** en la UE y **IR(ME)R 2017** en UK; tablas
**WS/T** por edad en China; **Japan DRLs 2025** en Japón (`CTDIvol`, `DLP`, dosis glandular media,
`Ka,r`, `PKA`); **NRD de ANVISA en documentos complementarios** a la **RDC 611/2022** en Brasil; y
**SFDA / FANR / GAHAR** en Oriente Medio, que es lo que el SDK de `NBrain-Studio` codifica.

**Cableado:** una capa de **mapeo magnitud→autoridad→umbral** por encima del almacén de dosis, con el
cálculo de **percentil del centro** y el veredicto por región. `NBrain-Studio/nbrain-dicom-dose-sr-radiation-audit`
demuestra que es factible (ICRP 103, `CTDIvol`/`DLP`/`ESAK` contra tres reguladores del Golfo) 🔴 **pero su
licencia está mutilada (P100.1): úsese como PRUEBA DE QUE EL ENTREGABLE EXISTE, no como código.**

**Qué evidencia produce:** un informe por región desde un solo almacén — el entregable que un grupo
hospitalario multinacional no puede comprar hoy a ningún fabricante, porque cada suite trae los umbrales
de su mercado. ⚠️ **HUECOS DECLARADOS: no verifiqué ninguno de los tres instrumentos del Golfo
(`G28-8`); Corea, India, Australia y Taiwán no están (`G28-6`); México, Colombia, Chile y Perú tampoco
(`G28-7`); y de Argentina lo medido es la AUSENCIA de norma ARN de NRD localizable.**

## Pase 2026-12-10 (c29) — recetas del plano de la lista de espera y del tiempo máximo garantizado (P103-P109)

> **Precondición común a las siete, y hay que decirla antes:** lo regulado en este plano **no es la
> espera, es el reloj** (`Trend 102`). Por eso ninguna receta de aquí sustituye el sistema de admisiones
> del cliente: **todas se entregan AL LADO del PAS/EPR que ya existe**, y lo que aportan es la regla, la
> alarma o el expediente. ⚠️ **`G29-8`: NO EJECUTÉ NINGUNA.** Las piezas están verificadas por bytes y por
> `git ls-remote`; **su interoperación está sin probar.**

## P103 — La tabla de parámetros por jurisdicción como ENTREGABLE, porque las once jurisdicciones regulan **términos distintos de la misma fórmula** (Global) — **y es la cuarta industria de la flota que converge en esta primitiva**

**El problema que resuelve:** un cliente multi-país pide «un sistema de listas de espera» y no existe tal
cosa. `incumplimiento = (parada − arranque) > umbral(prioridad)`, y **cada jurisdicción escribe en norma
un término diferente y deja los otros abiertos.**

**Las piezas, nombradas:**
- [nhs-r-community/NHSRwaitinglist](https://github.com/nhs-r-community/NHSRwaitinglist) — **MIT verbatim**
  (`LICENSE.md` 1.082 B, inv `244c9ed9d8b2`), 23★ — motor de teoría de colas: **convierte un umbral en una
  cifra de capacidad.**
- [insightful-algorithms/nhs-rtt-cwt-elt-pipeline](https://github.com/insightful-algorithms/nhs-rtt-cwt-elt-pipeline)
  — **MIT verbatim** (inv `244c9ed9d8b2`) — ingesta Airflow + dbt de RTT y Cancer Waiting Times.
- El cuerpo de reglas RTT de NHS England v5.0 (feb. 2025) como **especificación de arranque y parada**:
  es la única publicada por un regulador en el mundo medido, y es gratis.

**El cableado:** la tabla es un YAML por jurisdicción, con **una columna `source_quality` para que las
casillas no localizadas SIGAN VISIBLES** (es la disciplina que `financial` `Pattern 115` fijó y que esta
receta hereda):

| Jurisdicción | `arranque` | `parada` | `umbral` | `prioridad` | Consecuencia del incumplimiento | `source_quality` |
|---|---|---|---|---|---|---|
| Inglaterra | derivación a servicio dirigido por consultant o *interface service* | primer tratamiento definitivo · alta a lista de trasplante · *active monitoring* · rechazo · retorno a primaria · **anulación por DNA** | **18 semanas**, 92 % (2029); escalón 65 % marzo 2026 | no estratificada en el umbral | objetivo de gestión y publicación | **secundaria: la guía v5.0 NO fue abierta (`G29-1`)** |
| España (**proyecto**) | **indicación médica**, alta en registro ≤ **5 días naturales** | no especificada en lo localizado | **el proyecto NO crea plazos nuevos** | no localizada | **prohibición de registros paralelos**; publicación trimestral; 25 procedimientos vigilados | **secundaria y NO VIGENTE (`G29-4`)** |
| Portugal | «pedido» | «realização» | **120 días** 1.ª consulta; **30 días** cateterismo / marcapasos / medicina nuclear / angiografía; oncología **7 / 30** | «normal» · «prioritária» · «muito prioritária» | supervisión de la **ERS** | **secundaria, y los 7/30 son de la portaria de 2015 (`G29-3`)** |
| Colombia | solicitud de cita | cita realizada | **5** pediatría · **8** obstetricia · **10** ginecología · **10** psiquiatría · **15** medicina interna | por especialidad | Fase I (meses 0-6) del MGTE | **secundaria (`G29-1`)** |
| Australia | inscripción en lista | admisión | **30 / 90 / 365 días** | **Cat. 1 / 2 / 3, asignada por el clínico tratante** | objetivo recomendado | **secundaria; criterio de asignación SIN ESTANDARIZAR (`Trend 112`)** |
| Nueva Zelanda | derivación | tratamiento | **4 meses**; 95 % en 2030, escalones 63 / 67 / 71 % | no localizada | objetivo de gobierno | **secundaria; los indicadores de flujo fueron RETIRADOS (`Trend 109`)** |
| Chile (GES) | confirmación diagnóstica del problema GES | prestación otorgada | **por problema de salud**, 90 problemas en 2026 | por problema, no por paciente | 🔴 **derecho exigible: el asegurador debe designar otro prestador; reclamo escalable a la Superintendencia** | **secundaria (`G29-1`)** |
| Dinamarca | remisión | diagnóstico / tratamiento | **1 mes + 1 mes** | no localizada | 🔴 **SANCIONES: según la OCDE, el único país que las incorpora**; derecho a tratarse en otro sitio a cargo de la región | **secundaria, y la OCDE es antigua (`G29-5`)** |
| Suecia | contacto | visita / tratamiento | **3 días** valoración · **90** visita especialista · **90** tratamiento · **30** salud mental infantil | no localizada | *vårdgaranti* en la ley sanitaria | **secundaria (`G29-5`)** |
| Noruega | remisión | tratamiento | 🔴 **NO HAY CONSTANTE: máximo INDIVIDUAL por condición, necesidad y gravedad** | la prioridad **ES** el umbral | — | **secundaria (`G29-5`)** |
| Canadá | decisión de tratar | procedimiento | **sólo 5 áreas prioritarias** | por área | referencia de CIHI | **secundaria; sin medida de hombro, LCA, columna, hernia, vesícula, túnel carpiano, mano, pie y tobillo, ORL ni ginecología** |
| EE. UU. (VA) | solicitud de cita | cita | **20 días** primaria/salud mental · **28 días** especializada · **30 / 60 min** de desplazamiento | por tipo de servicio | 🔴 **habilita atención pagada fuera del VA** | **secundaria; reglamento, no ley (`G29-2`)** |

**Qué evidencia produce:** un documento de 12 filas que **demuestra al cliente que su proveedor actual
está midiendo el término equivocado** en al menos una de sus geografías. 🔵 **Es la cuarta industria de la
flota que converge en esta primitiva** (`gaming` c44 y c45, `legal` 32, `financial` 29) **y la primera que
enumera y atribuye los cuatro términos.**

## P104 — El disparador de elegibilidad del VA, porque es el único umbral de espera de EE. UU. que **MUEVE DINERO** (North America)

**La asimetría:** EE. UU. no regula la espera en el sistema civil. Para veteranos sí, y el incumplimiento
**no genera una sanción: genera un DERECHO A ATENCIÓN PAGADA FUERA** (20 / 28 días, 30 / 60 minutos).
⇒ **El cálculo del umbral es un cálculo de facturación**, y ésa es la única configuración del plano en la
que equivocarse tiene precio inmediato y bilateral.

**Las piezas:** [reory/nhs-performance-dashboard](https://github.com/reory/nhs-performance-dashboard)
(**MIT verbatim**, DuckDB, **el único predictor de incumplimiento del plano**) como motor, reparametrizado
de 18 semanas a 20/28 días y **extendido con el término de desplazamiento**, que ninguna jurisdicción
europea tiene. El término geográfico es lo que hay que construir: **un umbral de 30/60 minutos es un
problema de isócronas, no de fechas.**

**El cableado:** ingesta de solicitudes → reloj de 20/28 días por tipo de servicio → cálculo de isócrona
por domicilio → **señal de elegibilidad ANTES del vencimiento**, no después. **El valor está en el «antes»:
avisar el día 15 permite programar dentro; avisar el día 21 solo documenta el gasto.**

⚠️ **`G29-2`: el estatus normativo es de fuente secundaria y comercial. Que estén en reglamento
(38 CFR § 17.4040) y no en ley, y que la *Veterans' ACCESS Act* se atascara en julio de 2026, viene de UNA
fuente. Comprobar antes de poner cifras en una propuesta.**

## P105 — El expediente de la garantía GES incumplida, porque en Chile el incumplimiento es **un derecho del paciente con ruta de reclamo** (LATAM, Chile primero)

**La obligación, y es la más exigible del plano:** la garantía de oportunidad del GES fija un máximo por
problema de salud (**90 problemas en 2026**). Si el primer prestador no atiende a tiempo, **el asegurador
debe designar otro**, y el afiliado puede reclamar por **incumplimiento de garantía de oportunidad** y
**escalar a la Superintendencia de Salud**. **Cifra oficial: 68.878 garantías retrasadas a 2026-06-30**, en
29 Servicios de Salud más Hospital Digital.

**Las piezas:** [nhs-r-community/NHSRwaitinglist](https://github.com/nhs-r-community/NHSRwaitinglist)
(**MIT**) para dimensionar cuánta capacidad falta por problema de salud, y
[dhis2/dhis2-core](https://github.com/dhis2/dhis2-core) (**BSD-3-Clause**, titular University of Oslo,
empujado el día de este pase) como capa de agregación territorial — **DHIS2 ya es el canal de reporte en
la región, así que no hay que introducir una herramienta nueva.**

**El cableado:** por cada garantía próxima a vencer, el sistema compone **el expediente que la ruta de
reclamo necesita**: problema GES, fecha de confirmación diagnóstica, umbral aplicable, prestador asignado,
designación alternativa si la hubo, y el reloj. ⇒ **El entregable no es un cuadro de mando: es el
EXPEDIENTE, porque es lo que la norma chilena convierte en consecuencia.**

🔵 **Y aquí LATAM NO llega última, lo que corrige el prior de la flota por tercera vez en tres pases:**
Chile tiene **la consecuencia jurídica más fuerte de las once jurisdicciones medidas** y Colombia fijó
umbrales por especialidad en 2025. **Lo que falta en LATAM no es la norma: es el software.**

## P106 — Auditor de consistencia de CATEGORÍA, porque Australia regula el umbral con precisión y deja la puerta de entrada al umbral a discreción (APAC, Australia)

**El hueco, medido:** Cat. 1 / 2 / 3 = **30 / 90 / 365 días**, exacto. **La asignación la hace el clínico
tratante y los criterios siguen mal estandarizados.** ⇒ **El 30/90/365 se puede cumplir moviendo la
categoría, sin tocar capacidad ni espera.** Y `"waiting list" prioritisation health` devuelve **0
repositorios en el mundo**: nadie ha escrito esto en abierto.

**El cableado:** no es un reloj, es un **detector de deriva**. Se agrupan los episodios por procedimiento,
servicio y clínico, y se mide **la distribución de categorías asignadas** contra la distribución de los
pares; las anomalías se presentan **como pregunta clínica, no como acusación** —
[reory/nhs-performance-dashboard](https://github.com/reory/nhs-performance-dashboard) (**MIT**) sirve de
armazón analítico y DuckDB aguanta el volumen.

⚠️ **El cuadro de mando de cirugía electiva del AIHW llevaba unos 380 días sin actualizarse**, así que la
referencia nacional está vieja: **la línea base hay que construirla con el dato del propio cliente.**
🔴 **Y el límite ético va dicho en el entregable: un auditor de categoría mide VARIACIÓN, no intención.**

## P107 — Reconstruir los indicadores de flujo que Nueva Zelanda retiró, porque el objetivo de resultado se quedó y la especificación desapareció (APAC, Nueva Zelanda)

**La situación, que esta KB no había visto nunca:** los **ESPI** fueron retirados —la página que los
explicaba ya no está y los resultados no aparecen en el informe trimestral que sustituyó al anterior— **y
el objetivo de resultado sigue en pie: cuatro meses, 95 % en 2030, con escalón de 67 % para 2025/26 que a
marzo de 2026 iba en 64,9 %.**

⇒ **Quien quiera gestionar el flujo necesita indicadores de proceso y ya no hay definición oficial que
seguir, así que LA DEFINICIÓN ES EL ENTREGABLE.** Es lo contrario del `Trend 99` de c28, donde el pliego
especificaba el informe: aquí **el regulador destruyó la especificación y conservó la deuda.**

**El cableado:** `NHSRwaitinglist` (**MIT**) da el marco de colas; la definición se escribe **anclada al
cuerpo de reglas de NHS England**, que es la única especificación pública comparable, y se declara
explícitamente como **derivada y no oficial**. ⚠️ **La dispersión regional es el argumento de venta:
Wairarapa y MidCentral en 95 %, Northland y Southern con más del 40 % por encima del umbral** — el
agregado nacional esconde un sistema de dos velocidades.

## P108 — Validación de reloj y dimensionado de capacidad en Inglaterra, que es **la única receta de este pase que se puede ejecutar hoy y sin paciente** (EMEA, Inglaterra)

**Por qué se puede ejecutar ya:** las tres piezas son públicas, permisivas y verificadas, y **el dato es
estadística agregada publicada, no dato de paciente.**

**El cableado, en tres pasos nombrados:**
1. [insightful-algorithms/nhs-rtt-cwt-elt-pipeline](https://github.com/insightful-algorithms/nhs-rtt-cwt-elt-pipeline)
   (**MIT verbatim**) ingiere RTT y Cancer Waiting Times.
2. [nhs-r-community/NHSRwaitinglist](https://github.com/nhs-r-community/NHSRwaitinglist) (**MIT verbatim**)
   convierte el umbral de 18 semanas en **capacidad requerida por especialidad y *trust***.
3. [reory/nhs-performance-dashboard](https://github.com/reory/nhs-performance-dashboard) (**MIT verbatim**)
   predice qué cohortes incumplen y cuándo.

**Qué evidencia produce:** la distancia entre el **65,0 %** de abril de 2026 y el **92 % de 2029**,
**traducida a plazas de quirófano y consultas por especialidad** — que es la única forma en que un objetivo
de porcentaje se convierte en un plan de contratación. Con el escalón intermedio como control: **el 65 %
de marzo se cumplió (65,3 %) y se perdió en abril, y más de 4 de cada 10 *trusts* no lograron la mejora
exigida.**

🔴 **OBLIGACIÓN DE ATRIBUCIÓN QUE VA EN EL ENTREGABLE Y QUE 39 DE LOS 40 REPOS DEL PLANO OMITEN
(`Trend 110`): la estadística RTT se publica bajo Open Government Licence v3.0 y EXIGE ATRIBUCIÓN. La
licencia que manda aquí es la del DATO, no la del código.** El único repo del plano que lo declara es
[aleanamathew-prog/Waitwise](https://github.com/aleanamathew-prog/Waitwise), y es el que pierde el badge.

⚠️ **`G29-8`: no lo he corrido. Es la acción n.º 1 que dejo abierta y no necesita paciente, ni dato real,
ni permiso.**

## P109 — Compuerta de licencia v13: las **dos formas nuevas** de este plano, y la primera regla de la flota que corrige una sonda por **parar demasiado pronto** (global)

**v12 (c28) cerró tres formas del plano de la dosis. v13 añade dos, y las dos son de SONDA, no de
fichero:**

1. 🔴 **La sonda no puede parar en el primer `200`.** `NHSRwaitinglist` sirve `LICENSE` con 200 y 53
   bytes de parámetros, y `LICENSE.md` con el MIT verbatim. **Recoge TODAS las rutas que devuelvan 200 y
   reconcílialas.** **Inversa exacta de `T224`:** aquélla produce falsas ausencias, ésta **falsas
   presencias de defecto.**
2. 🔴 **La sonda tiene que leer el MANIFIESTO.** `DESCRIPTION` (R), `package.json`, `pyproject.toml`,
   `setup.py`, `Cargo.toml`, `pom.xml`, `composer.json`. **En R la concesión vive ahí por diseño**, y la
   analítica sanitaria se escribe en R. ⚠️ **Y el manifiesto no es infalible: `waitlist-api` tiene
   `pom.xml` sin campo (no rescata) y `openemr` lleva dos grafías en dos manifiestos.**

**Y el invariante MIT, con el modo 5 corregido** (`Trend 104`):

```
sed -E 's/^#+[[:space:]]*//' LIC | sed -E 's/^(The )?MIT License( \(MIT\))?$/MIT License/' \
  | grep -v -E '^[[:space:]]*Copyright' | tr -d '[:space:]' | sha256sum | cut -c1-12
# MIT verbatim => 244c9ed9d8b2  (869 caracteres)
# Apache-2.0   => usar sha256ns, NO este invariante (Trend 106)
```

**Orden de aplicación de la compuerta, que es lo que la hace usable:** (a) todas las rutas, no la primera;
(b) manifiesto; (c) invariante con `sed` de Markdown; (d) `sha256ns` para lo que no sea MIT; (e) **publica
la definición de la sonda junto al número**, porque `legal` `+423` y `financial` `+425` sobre el mismo BSD
eran una diferencia de sonda y no de fichero — **y mi propia sonda BSD da `resto 1.487` sobre
`devon_rtt_model` con la definición que dejo escrita en `agents/top.md`.**

## Pase 2026-12-10 (c30) — recetas del plano de la denegación y la apelación (P110-P116)

> **Precondición común a las siete, y hay que decirla antes:** en este plano **la ley de 2026 separa el
> acto de DECIDIR del acto de LEER, REDACTAR y PROBAR** (`Trend 113`). Arizona HB 2175, Indiana HB 1271,
> Iowa HF 2635, Georgia SB 444 y Washington SB 5395 reservan la **firma** de una denegación a un
> profesional con licencia. ⇒ **Ninguna receta de aquí deniega nada.** Las del lado pagador producen
> cribado, documentación y **prueba de revisión humana**; las del lado prestador **ejercen un derecho
> propio**, que no está regulado. ⚠️ **`G30-4`: NO EJECUTÉ NINGUNA.** Las piezas están verificadas por
> bytes y por existencia en dos canales; **su interoperación está sin probar.** 🟢 **Salvo `P110`, que es
> la única que se puede correr hoy con un portátil y sin PHI, y por eso va primera.**

## P110 — El puente 835 → FHIR, que es **la única receta de este pase ejecutable HOY, sin paciente, sin PHI y sin credencial** (North America)

**El problema que resuelve:** el veredicto económico viaja en **X12 835**; la frontera que CMS-0057-F
exige a **22 días** (2027-01-01) habla **FHIR R4 / US Core / SMART**. **Son dos vocabularios y nadie
publica el puente.** `FHIR` da 18.412 repos; `"X12 835"` da **24**.

**Las piezas, nombradas, las tres permisivas y las tres verificadas por bytes:**
- [jf-tech/omniparser](https://github.com/jf-tech/omniparser) — **MIT verbatim** (`LICENSE` 1.070 B,
  inv `244c9ed9d8b2`), **1.084★**, empujado 2026-11-27 — **parser declarativo: el 835 se describe en un
  esquema, no se programa.**
- [focuscarellc/visera-synthetic-835-examples](https://github.com/focuscarellc/visera-synthetic-835-examples)
  — **MIT verbatim** (`LICENSE` 1.071 B, inv `244c9ed9d8b2`), 0★ — 🟢 **los ficheros 835 de ENTRADA, ya
  sintéticos: aquí está la razón por la que esta receta no necesita PHI.**
- [hapifhir/hapi-fhir](https://github.com/hapifhir/hapi-fhir) — **Apache-2.0**, *grant*
  `c3716932c584` / 7.717 car., **2.466★**, empujado **2026-12-10** — el destino `ClaimResponse`.
- [dustinevan/x12-835-parity-validator](https://github.com/dustinevan/x12-835-parity-validator) —
  **CC0-1.0** (6.505 B), dominio público — **comprueba que lo que entró y lo que salió cuadran.**

**El cableado:** `visera` da el 835 sintético → `omniparser` lo convierte a JSON con un esquema
declarativo → un mapeador propio emite `ClaimResponse` con cada `adjudication.reason` llevando su
**CARC** y cada `processNote` su **RARC** → `hapi-fhir` lo valida contra US Core → el validador CC0
reconcilia importes. **Cuatro repos, tres licencias permisivas, cero datos reales.**

**Qué evidencia produce:** un `ClaimResponse` válido **derivado de un 835 real en forma** y un informe
de paridad de importes. ⇒ **Es la demostración que un pagador necesita 22 días antes de su fecha
CMS-0057-F, y se construye sin tocar un solo dato de paciente.** 🥇 **`G30-4` dice que no la corrí;
esta es la que hay que correr primero, y la lista de la compra está completa arriba.**

## P111 — El asistente de apelación del lado PRESTADOR, porque es **el único lado de este plano sin prohibición legal** (North America)

**El problema que resuelve:** las siete leyes de 2026 prohíben que una máquina **deniegue**. Ninguna
dice nada de que una máquina **apele**. **Apelar es ejercer un derecho propio del prestador o del
paciente, y automatizar el ejercicio de un derecho propio no está regulado en ninguna de ellas.**

**El hueco, medido:** `"appeal letter"` da **45** repos entrecomillado; `"denial appeal"` **74**; y las
dos mejores piezas del lado son **un repo de 21★ SIN LICENCIA**
([bharathpenakaa/claim-denial-reason-classifier](https://github.com/bharathpenakaa/claim-denial-reason-classifier))
y **uno PROPIETARIO DECLARADO en su manifiesto**
([Cobez02/denial-recovery-agent](https://github.com/Cobez02/denial-recovery-agent), `Trend 119`).
⇒ **La arquitectura correcta está publicada y NO es adoptable. Hay que reescribirla permisiva.**

**Las piezas adoptables, nombradas:**
- [jamesrosing/your-procedure-is-denied](https://github.com/jamesrosing/your-procedure-is-denied) —
  **Apache-2.0**, concesión íntegra (cuerpo canónico de 7.717 car. **prefijo exacto**), 3★ — el único
  del lado paciente con licencia limpia.
- [Kilo-Projects-AtlasRearden8/insurance-appeal-letter-cli](https://github.com/Kilo-Projects-AtlasRearden8/insurance-appeal-letter-cli)
  — **MIT verbatim**, licencia concordante en `LICENSE` y `pyproject.toml`, 0★ — la redacción.
- [jinger89/era](https://github.com/jinger89/era) (**MIT verbatim**, 7★) o
  [diasks2/era_835_parser](https://github.com/diasks2/era_835_parser) (**MIT verbatim**, inv
  `dfc9fee713cb`, 3★) — lectura del 835 específica, más corta que un parser universal.

**El cableado, y la disciplina que lo hace vendible:** 835 → clasificación por **CARC/RARC** → una
**vía de reglas CITADA** (qué criterio de la política se invoca) separada de la **vía del modelo**
(que sólo redacta) → **cola de revisión humana** → log **append-only encadenado por hash**.
⚠️ **La redacción de PHI ocurre ANTES de cualquier llamada al modelo**, que es la única parte de la
arquitectura de `Cobez02` que se puede copiar sin copiar su código: **es un requisito, no un diseño.**

**Qué evidencia produce:** por cada apelación, **el código que la motivó, el criterio citado, el
borrador y quién lo aprobó.** ⇒ **Eso es lo que un director financiero de hospital compra**, y es lo
que diferencia esto de las suites de *denials intelligence* (Waystar, R1 RCM, Experian, Epic), que
dan el *dashboard* y no el expediente.

## P112 — El expediente de REVISIÓN HUMANA, porque las leyes de 2026 no cierran el plano: **crean un entregable de cumplimiento** (North America)

**El problema que resuelve:** **Arizona HB 2175 exige que el *medical director* revise
INDIVIDUALMENTE cada denegación por necesidad médica** y no se base sólo en otra fuente. **Iowa HF
2635 permite que la IA CRIBE y exige que un humano DENIEGUE**, con explicación escrita que nombre el
criterio aplicado. **Indiana HB 1271 prohíbe la IA como base única del *downcoding*.** ⇒ **Alguien
tiene que PROBAR que la persona revisó. Hoy eso no es un producto.**

**Las piezas:** no hace falta ninguna pieza nueva de dominio. **La receta es `P111` con el flujo
invertido** (pagador en vez de prestador) más tres propiedades que son requisitos legales, no
funcionalidades:
1. **Separación demostrable de cribado y decisión:** el modelo escribe en un campo que **no puede**
   contener el veredicto. **La prohibición se implementa en el esquema, no en la política de uso.**
2. **Identidad y licencia del firmante** registradas con la decisión, porque Arizona pide un *medical
   director* y Iowa un *clinical peer*: **el expediente tiene que decir QUIÉN y con qué credencial.**
3. **Log append-only encadenado por hash** del orden de los hechos: **qué vio el modelo, qué dijo,
   cuándo lo vio la persona y qué firmó.** Sin el orden, el expediente no prueba nada.

**Qué evidencia produce:** 🥇 **el artefacto exacto que un regulador estatal pedirá en una
inspección, y que ninguna suite de RCM entrega hoy porque la obligación es de 2026.** 🔵 **Es la
segunda vez que esta KB encuentra esta forma: c28 la vio en el plano de la dosis («el que paga compra
un INFORME ANUAL, no un producto»). Aquí el que paga compra UN EXPEDIENTE POR DECISIÓN.**

⚠️ **`G30-2` y `G30-3`: las redacciones y el recuento de leyes son de fuentes secundarias. Esta
receta se diseña contra el estatuto leído, no contra este párrafo.**

## P113 — El motor de **recurso de glosa** sobre la Tabela 38 del TISS, escrito en MIT — **el hueco más limpio de este pase** (LATAM, Brasil primero)

**El problema que resuelve:** Brasil tiene lo que EE. UU. no tiene: **el regulador publica él mismo
el vocabulario del veredicto.** La **ANS** publica el **padrão TISS (julho/2026)** y la **Tabela 38**
de códigos de glosa (`3018` = *evento glosado por auditoria (especificar)*; `1427` = *necessidade de
auditoria médica*, vigente en la competência `202609`), y **RN 503/2022 obliga a que el contrato fije
las hipótesis de glosa y los plazos de contestación y de respuesta.**

**Y la oferta abierta es cero:** `"tabela 38"` → **0 repos.** `"codigo de glosa"` → **0.**
`"glosa TISS"` → 2. `"recurso de glosa"` → 6. **El techo de toda la capa es
[marcosgugs/tiss-ruby](https://github.com/marcosgugs/tiss-ruby): 3★, MIT verbatim (inv
`dfc9fee713cb`), y PARADO desde 2022-05-04.** ⚠️ **Y `glosa` como token único NO sirve para
buscarlo: devuelve 1.832 repos de GLOSARIOS** (`Trend 121`).

**Las piezas, nombradas:**
- [marcosgugs/tiss-ruby](https://github.com/marcosgugs/tiss-ruby) — **MIT verbatim** (`LICENSE.txt`
  1.080 B, inv `dfc9fee713cb` / 877 car.) — **el único punto de partida que existe**, y hay que
  revivirlo: tres años y medio sin empujes.
- [jf-tech/omniparser](https://github.com/jf-tech/omniparser) — **MIT verbatim**, 1.084★ — **el TISS
  es XML; omniparser lee XML con esquema declarativo igual que lee X12.** 🟢 **Es la misma pieza que
  `P110`, y ésa es la economía de este pase: un parser permisivo sirve a las dos geografías.**
- La **Tabela 38** y el padrão TISS publicados por la ANS como **especificación gratuita**.

**El cableado:** fichero TISS del hospital → `omniparser` a JSON → tabla de códigos de glosa con
**plazo contractual por operadora** (el manual de credenciado de Amil de enero de 2026 fija **90 días
desde el pago de la conta de origem**; ⚠️ **es la regla de UNA operadora, el contrato manda**) →
generación del **recurso** con el código y la justificación → reloj de vencimiento por lote.

**Qué evidencia produce:** 🥇 **la tasa de glosa recuperada y los recursos vencidos sin presentar.**
Con la referencia Anahp de **1,96 % de glosa media hospitalaria en 2024** (⚠️ `G30-5`: cifra de 2024
citada a través de un tercero), **un hospital mediano puede dimensionar el retorno antes de firmar.**
🔵 **Y es el CUARTO pase consecutivo en que LATAM no llega última: aquí el regulador brasileño ha
hecho lo que CMS no hizo** (`Trend 120`).

## P114 — Compuerta de licencia v14: **el discriminante BSD, el DIFF en vez del booleano, y el corte en el apéndice** (global)

**Las tres formas NUEVAS que este plano aportó, y las tres invalidan fichas ya publicadas en esta
flota:**

1. 🥇 **El texto BSD no dice «BSD» ni una vez.** En 3 de 3 ficheros BSD de este pase la cadena `BSD`
   aparece **0 veces** (`Trend 115`). ⇒ **Discriminad por `Redistribution and use in source and
   binary forms` para la familia, y por la presencia de la tercera cláusula `Neither the name of`
   para separar 3-Clause de 2-Clause.** **Corregí dos falsos defectos de 191★ y 99★ que el badge de
   GitHub da por `NOASSERTION`** ([azoner/pyx12](https://github.com/azoner/pyx12),
   [imsweb/x12-parser](https://github.com/imsweb/x12-parser)).
2. 🥇 **El invariante debe publicar el DIFF, no un booleano.** Las tres desviaciones de este pase son
   legalmente nulas y las tres rompen la igualdad: **un PUNTO FINAL que falta** (Microsoft,
   inv `5b90c08c5109`, 868 car.), **un TÍTULO antiguo** (`The MIT License (MIT)` = **+8 car.
   exactos**, inv `dfc9fee713cb`, 877 car., **el segundo invariante MIT de esta flota**) y **un
   CORCHETE** (ver 3).
3. 🥇 **Para Apache, cortad en `APPENDIX` y hashead el CUERPO.** El *grant* canónico es
   **`c3716932c584` / 7.717 caracteres sin blanco, reproducido en 6 publicadores independientes.**
   [xlate/staedi](https://github.com/xlate/staedi) tiene el fichero entero distinto del ancla —misma
   longitud, otro hash— **sólo por `[]`→`{}` al 91 % y al 94 %, dentro del apéndice** (`Trend 117`).
   **Por hash de fichero entero lo habría publicado como ALTERADO, y es lawful.** ⇒ **Valida el
   `T231` de `financial` por medida directa.**

**Y la cuarta, que es de signo contrario y vino de c29:** 🥇 **el canal del MANIFIESTO corta en los
dos sentidos.** c29 (`Trend 105`) lo abrió para **rescatar** repos que el badge daba por no
licenciados. **Aquí destapa que [Cobez02/denial-recovery-agent](https://github.com/Cobez02/denial-recovery-agent)
—la pieza funcionalmente más completa del plano— declara `license = { text = "Proprietary" }` sin
fichero LICENSE** (`Trend 119`). ⇒ **Antes de archivar un repo como «sin licencia, preguntar al
autor», leed el manifiesto: puede ser un NO explícito.**

**Qué evidencia produce:** una ficha de licencia que un abogado puede auditar: **bytes, invariante con
su receta publicada, `sha256ns`, *grant* para Apache, y el diff cuando no cuadra.**

## P115 — El puerto de este plano a los pagadores MÚLTIPLES de EMEA, declarado como **hipótesis NO MEDIDA** (EMEA)

**Por qué esta receta se escribe sin piezas:** busqué denegación y apelación en EMEA y **el plano no
existe en pagador único.** Sin adjudicación comercial reclamación a reclamación **no hay equivalente
del 835 ni de CARC**: lo que EMEA regula es el **dato** (EHDS) y el **riesgo** (AI Act), no el
veredicto. **Es una ausencia CON SENTIDO, y la declaro como tal en vez de callarla.**

**Pero la ausencia no es total y señalo exactamente dónde mirar:** **Alemania** (sistema DRG con
revisión del **MDK/MD**), **Países Bajos** y **Suiza** tienen **pagador múltiple con adjudicación y
disputa**. ⚠️ **No los consulté (`G30-8`).** ⇒ **La hipótesis falsable que dejo:** *si la ley de la
regulación del `Trend 113` es correcta, Alemania debe mostrar parsers permisivos de su formato de
facturación (§ 301 SGB V) y ninguna capa agéntica sobre la decisión del MD.* **Un pase futuro la
corre con dos consultas entrecomilladas: `"§ 301"` y `"MDK Pruefung"`.**

**Qué evidencia produce hoy:** **el informe de que el producto norteamericano NO se traslada**, que
es exactamente lo que evita un encargo mal vendido en EMEA. 🔵 **Una ausencia informada es
información; el silencio se lee como cobertura.**

## P116 — El censo de DOS CANALES antes de escribir una fila, porque **la búsqueda web me devolvió un repositorio que no existe** (global)

**El problema que resuelve:** la búsqueda del plano devolvió `shubhampawar16/claims_denial_poc` con
título, descripción técnica detallada y URL, **como el mejor candidato funcional del plano.** No
existe: **`search/repositories` → 422, el mismo código que el control negativo
`THIS-REPO-DOES-NOT-EXIST-negctl/nope`; `git ls-remote` → ABSENT**, con control positivo LIVE en la
misma corrida (`Trend 118`).

**El cableado, y son cuatro líneas:**
1. **Descubrir** por búsqueda web o por `search/repositories` — **esto NO verifica nada.**
2. **Existir** por `git ls-remote` **y** por `search/repositories -f q=repo:<slug>`, **con un control
   negativo y un control positivo en la MISMA corrida.**
3. **Licenciar** por bytes desde `raw.githubusercontent.com`, **recogiendo TODAS las rutas que
   devuelvan 200** (c29 `Trend 105`) **y leyendo el manifiesto** (`P114`).
4. ⚠️ **NO usar `curl -sI` sobre `github.com`**: el `T239` de `financial` midió que devuelve 403 para
   vivos y para inexistentes por igual. **El canal que miente aquí es distinto: es el de
   DESCUBRIMIENTO, no el de verificación.**

**Qué evidencia produce:** la garantía de que ninguna fila de una tabla de esta flota es un 404.
📌 **Es la regla más barata de todo el pase y la que más vergüenza ahorra: un 404 publicado como
hallazgo sobrevive en la KB hasta que alguien hace clic.**

---

## P117 — Compuerta de licencia v15: **las TRES CAPAS (código / pesos / datos)**, y la regla de que `NOASSERTION` NO TIENE DIRECCIÓN (global)

**El problema que resuelve:** un repo con `LICENSE` MIT que descarga pesos **CC BY-NC** produce un
entregable **no comercial**, y su `LICENSE` dice MIT con total honestidad. Las catorce versiones
anteriores de esta compuerta preguntaban por **un** fichero. En cuanto hay pesos, ésa es la pregunta
equivocada.

**Las tres pasadas, en orden, y ninguna predice a la otra:**

```bash
# ---- PASADA 1: el CÓDIGO ----
for f in LICENSE LICENSE.md LICENSE.txt COPYING LICENSE-APACHE LICENSE-MIT; do
  curl -sS -w '%{http_code}' -o L.tmp "https://raw.githubusercontent.com/$SLUG/HEAD/$f"
done                                  # 5+ rutas antes de decir "sin licencia"
wc -c L.tmp; sha256sum L.tmp          # publicar SIEMPRE tamaño y digest

# familia por TEXTO, nunca por tamaño (Trend 129)
grep -c "END OF TERMS AND CONDITIONS" L.tmp   # >=1  +  head -3 "Apache License"  => Apache-2.0
grep -c "Permission is hereby granted, free of charge" L.tmp   # => MIT
grep -c "Redistribution and use in source and binary forms" L.tmp # => BSD (contar cláusulas)
grep -oE "Creative Commons Attribution-[A-Za-z-]+ 4\.0 International" L.tmp  # => variante CC EXACTA
grep -c "PolyForm Noncommercial" L.tmp        # => PolyForm NC
# >>> NINGUNA COINCIDE  =>  PARAR Y LEERLA A MANO. Es el caso RETFound_Green.

# ---- PASADA 2: los PESOS ----  (README, model card, HuggingFace, script de descarga)
grep -riE "non-?commercial|CC[ -]BY[ -]NC|research use only|not for clinical" README* docs/ 2>/dev/null

# ---- PASADA 3: los DATOS ----  (la página del dataset, NO el repo)
#   PhysioNet credentialed / CC BY-SA vírica / reglas de competición Kaggle
```

**Las dos reglas nuevas, ambas medidas en `c31`:**

1. 🔴 **`NOASSERTION` no tiene dirección.** `c30` lo vio esconder **BSD genuino**; `c31` lo vio
   esconder **CC BY-NC y PolyForm NC**. **No se puede inferir «probablemente permisiva» ni
   «probablemente restrictiva». Sólo los bytes resuelven.**
2. 🥇 **En salud hay una causa extra y sesga al revés de lo que uno supondría: añadir un
   `MEDICAL DISCLAIMER` al texto MIT rompe la detección de GitHub.** Para distinguir un descargo
   (inocuo) de una restricción (fatal), **el instrumento es `diff` contra un canónico**, no un `grep`:

```bash
diff canonical_mit.txt L.tmp     # delta sólo ADITIVO tras la cláusula de garantía => sigue siendo MIT
```

**Qué evidencia produce:** un dictamen de licencia por capa, con tamaño y `sha256` de cada fichero
leído, que sobrevive a una auditoría de *due diligence*. 📌 **Y evita el error caro de este plano:
entregar `RETFound` a un cliente.**

---

## P118 — El expediente del **precedente chileno**, porque es el único despliegue nacional en producción del mundo y está en español (LATAM primero, reutilizable en las cuatro regiones)

**El problema que resuelve:** la objeción que mata un proyecto de cribado con IA no es técnica, es
*«¿quién lo ha hecho de verdad, en un sistema público, a escala?»*. La respuesta por defecto del
mercado es la aprobación de la FDA de 2018, que **no es un despliegue** — y el `0,09 %` de uso lo
demuestra.

- **El precedente:** `DART` dentro de **`Hospital Digital`** del **MINSAL de Chile**, en producción
  pública **desde mayo de 2018**, con **1.368.471** diagnósticos reportados (⚠️ cifra de prensa,
  `G31-2`: citarla como «reportada», nunca como auditada).
- **El contraste que lo hace vendible:** North America autoriza el diagnóstico autónomo sin médico
  desde 2018 y lo usa en el **0,09 %** de los pacientes con diabetes; EMEA tiene **8 algoritmos CE
  validados sobre 1,2 M de imágenes** y su comité nacional **sigue sin recomendarlo**.
- **El entregable:** un expediente de 6-8 páginas que ponga en una tabla, por región, **permiso
  regulatorio** vs **despliegue real**, y que concluya lo que concluye el `Trend 125`: **el permiso no
  es el cuello de botella**. Para un cliente LATAM es además un argumento de soberanía: el precedente
  es regional.

**Cómo se cablea la demo que lo acompaña:** `P120`.

**Qué evidencia produce:** desplaza la conversación de «¿es legal?» a «¿por qué el que puede no lo
hace?», que es la pregunta cuya respuesta vende servicios (`P119`).

---

## P119 — El **cerrador del bucle de derivación y recitación**, porque el `0,09 %` NO es un problema de IA (North America primero)

**El problema que resuelve, y es el hallazgo del pase convertido en oferta:** en EE. UU. la IA
autónoma está **autorizada** (`DEN180001`), **pagada** (`CPT 92229`) y **disponible en cuatro
productos cleared**, y se usa en el **0,09 %** de los pacientes con diabetes. Vender otro
clasificador a ese mercado es resolver el problema que ya está resuelto.

**Lo que falta es el bucle, y es software de gestión, no de visión:**

1. **Identificar la cohorte** — consulta FHIR `Condition` (diabetes) cruzada con `Observation`
   (último cribado ocular > 12 meses) sobre **Medplum (Apache-2.0)** u **OpenMRS (MPL-2.0)**; en el
   EHR del incumbente, asumir **sólo lectura** (regla ya establecida en esta KB).
2. **Convocar** — campaña de recitación con el agendamiento de la propia plataforma.
3. **Capturar** — la cámara habla **DICOM**; el archivo es **dcm4chee (MPL-1.1)**. Si el escenario es
   de recursos limitados, [Omm-Sanjog/DR-Retinopathy-Fundus-Camera-](https://github.com/Omm-Sanjog/DR-Retinopathy-Fundus-Camera-)
   (**MIT**, 1.418 B) grada **offline en una Raspberry Pi 5**, y
   [mpairwe7/OptiscanAI](https://github.com/mpairwe7/OptiscanAI) (**Apache-2.0**) ya ingiere DICOM.
4. **Gradar** — aquí va el dispositivo **cleared** del cliente (no un modelo abierto: en EE. UU. el
   acto diagnóstico está regulado y hay cuatro productos autorizados). El valor del studio **no está
   en este paso**.
5. 🥇 **Cerrar** — `ServiceRequest` de derivación a oftalmología **con acuse**, y recitación a 12
   meses si es negativo. **Éste es el paso que nadie entrega y el que explica el 0,09 %.**
6. **Registrar** — *event log* por decisión: quién gradó (máquina o persona), con qué versión, qué se
   derivó y qué pasó después.

**Qué evidencia produce:** la métrica que el comprador ya tiene que reportar —**cobertura de cribado
ocular de la población diabética**— y no un AUC. 📌 **Es el patrón de este pase con comprador más
claro, porque el cuello de botella medido es operativo y el presupuesto operativo ya existe.**

---

## P120 — La **pila de cribado retiniano comercialmente limpia**, construida para EVITAR la pieza estrella (global)

**El problema que resuelve:** la pila por defecto de cualquier ingeniero del plano empieza por
`RETFound` y termina siendo **inentregable**.

```
[Datos]   nkicsl/DDR-dataset (MIT, 1.063 B) — 13.673 imágenes, el dataset limpio del plano
              +  mBRSET / BRSET  →  SÓLO con DUA de PhysioNet firmada (NO redistribuir)
              ✖  DeepDRiD (CC BY-SA 4.0) si el derivado debe ser cerrado: ShareAlike es vírica
              ↓
[Calidad + morfología]  rmaphoh/AutoMorph (Apache-2.0, 11.357 B, c71d239df917)
              ↓   control de calidad de imagen y métricas vasculares de extremo a extremo
[Vasos A/V]   j-morano/rrwnet (MIT, 1.069 B)
              ↓
[Backbone]    yukkai/UrFound (MIT, 1.063 B)  ← el ÚNICO fundacional retiniano permisivo y vivo (27★)
              ✖✖  RETFound / RETFound_Green / MIRAGE / retinalysis-vascx / RET-CLIP  → NO COMERCIAL o SIN LICENCIA
              ↓
[Conversacional]  HUANGLIZI/VisionUnite (MIT, 1.065 B)
              ↓
[Flujo]       Medplum (Apache-2.0) + dcm4chee (MPL-1.1)   ·   bucle de P119
              ↓
[Ensayo clínico, si aplica]  pharmaverse/admiralophtha (Apache-2.0, 10.467 B)
```

⚠️ **La sustitución clave y su coste honesto:** `UrFound` (27★) en lugar de `RETFound` (126★ en su
fork). **Se renuncia a la pieza con mejor pedigrí (Nature 2023) para conservar el derecho a vender.**
Si el cliente exige `RETFound`, el único camino legal es **negociar licencia con UCL/Moorfields**, y
eso es una conversación de contrato, no de arquitectura. **Decirlo antes de escribir código es el
valor.**

**Qué evidencia produce:** un árbol de dependencias en el que **cada nodo tiene licencia leída por
bytes con tamaño y `sha256`**, listo para adjuntar al contrato.

---

## P121 — El **dossier de licencias de DATASET** como entregable propio, porque el `LICENSE` del repo responde a otra pregunta (global)

**El problema que resuelve:** `luisnakayama/mBRSET` tiene un `LICENSE` **MIT** de 1.070 B. Es MIT de
verdad. **Y las imágenes no son MIT**: están bajo **PhysioNet Credentialed Health Data License
1.5.0**, que exige registro, formación en investigación con sujetos humanos y **DUA firmada**, y
prohíbe compartirlas con no acreditados. Un `grep` del repo da una respuesta correcta a la pregunta
equivocada.

**El entregable, una fila por dataset:** nombre · dónde viven los datos (**no** el repo) · licencia de
los **datos** · qué exige (acreditación / DUA / atribución / ShareAlike) · **¿puede el modelo
entrenado entregarse a un cliente?** · conflictos detectados.

**Las filas ya medidas, para arrancar:**

| Dataset | Datos | Licencia de los DATOS | ¿Modelo entregable? |
|---|---|---|---|
| DDR | GitHub | **MIT** | 🟢 Sí |
| mBRSET | PhysioNet | **Credentialed 1.5.0** | 🟡 Sí, con DUA; imágenes no redistribuibles |
| BRSET | PhysioNet | **Credentialed 1.5.0** ⚠️ (el *paper* dice CC BY 4.0 — **manda PhysioNet**) | 🟡 Igual |
| DeepDRiD | GitHub | **CC BY-SA 4.0** | 🔴 ShareAlike: puede arrastrar al derivado |
| Kaggle DR / EyePACS | Kaggle | **Reglas de competición** (leer una por una) | 🔴 Verificar antes de cualquier uso |

**Qué evidencia produce:** el documento que un comité de ética o un *due diligence* pide y que casi
nadie tiene. 📌 **Y es el entregable más barato de todo este pase: son cinco páginas web leídas.**

---

## P122 — El piloto EMEA de **«reemplazo del primer lector»**, recortado a la medida del gate que el UK NSC YA declaró (EMEA)

**El problema que resuelve:** en EMEA no se puede vender cribado autónomo —el **UK NSC no lo
recomienda**— y vender el *deck* norteamericano allí **nombra una autorización que no existe en esa
jurisdicción**. Pero el propio comité dejó la puerta abierta en su redacción: su revisión concede que
algunos sistemas **igualan a un primer lector humano** y **podrían probarse en servicios reales**.

**El alcance, recortado a esa frase y a nada más:**

- La IA ocupa **la plaza del PRIMER lector**, nunca la del árbitro. El segundo lector humano y el
  arbitraje **se quedan intactos**. No es cribado autónomo y no hay que presentarlo como tal.
- **La métrica del piloto es la concordancia con el primer lector humano**, no la sensibilidad
  absoluta — porque es el umbral que el comité nombró.
- La plantilla operativa **ya existe y está desplegada**: el modelo **semiautomático de Singapur**
  (`SELENA+` / `SiDRP`), con **94,7 % / 82,2 %** frente a **98,9 % / 97,2 %** humanos y **~20 %** de
  ahorro modelado. **Esa brecha de especificidad es precisamente el argumento de por qué la IA va
  primera y no última.**
- **El entregable es el expediente de evidencia**, no el modelo: protocolo, cohorte, concordancia por
  subgrupo (el estudio de 1,2 M de imágenes del noreste de Londres existe **y la equidad por subgrupo
  es tema abierto publicado**), y el *event log* por imagen.

⚠️ **Declarado como hipótesis NO MEDIDA:** `G31-1` dice que la redacción del UK NSC la tengo por vía
secundaria. **Antes de ofertar esto hay que leer la recomendación en gov.uk**, porque todo el recorte
del alcance depende de esa frase.

**Qué evidencia produce:** el único expediente que un programa de cribado EMEA puede evaluar hoy sin
cambiar su política — y si la consulta cerrada el **2026-08-03** acaba moviendo la recomendación,
es el expediente que ya estará escrito.
### P123 · El triaje de ICSR que se detiene en la frontera de MedDRA

**El patrón vendible del plano de farmacovigilancia.** Todo lo que está antes del diccionario es
permisivo y verificado; el diccionario es del cliente; lo que sale es un sobre E2B(R3) válido.

**Repos, con licencia leída por bytes en `c32`:**

| Etapa | Pieza | Licencia verificada |
|---|---|---|
| 1. Ingesta y parseo de ICSR entrante | [UtkaarshS/e2br3](https://github.com/UtkaarshS/e2br3) | **Apache-2.0** · 9.984 B / `2fe6060f4405` |
| 2. Deduplicación / adjudicación de duplicados | [Uppsala-Monitoring-Centre/vigiTwin](https://github.com/Uppsala-Monitoring-Centre/vigiTwin) | **Apache-2.0** · 9.984 B / `2fe6060f4405` |
| 3. Señal (PRR, ROR, BCPNN, MGPS) | [Shakesbeery/vigipy](https://github.com/Shakesbeery/vigipy) | **MIT** · 1.020 B / `fe2a9817987f` |
| 4. Consulta de casos públicos / contexto | [drvvek/faers_mcp](https://github.com/drvvek/faers_mcp) (MCP) | **MIT** · 1.020 B / `fe2a9817987f` |
| 5. 🔴 **Codificación MedDRA** | **NINGUNA — es del cliente** | 🔴 suscripción IFPMA/MSSO |
| 6. Generación del sobre E2B(R3) | [devopam/icsrmaker](https://github.com/devopam/icsrmaker) | **Apache-2.0** · 9.984 B / `2fe6060f4405` |
| 7. Normalización a modelo común (opcional) | [Uppsala-Monitoring-Centre/sweep-omop-etl](https://github.com/Uppsala-Monitoring-Centre/sweep-omop-etl) | **Apache-2.0** · 9.963 B / `44959c7aa814`, colapsado `efc42672d5e2` |

**El cableado:**

```
ICSR entrante (XML/correo/portal)
      │
      ▼
[e2br3]  parse + validación XSD ──► modelos tipados (JSON)
      │                              ⚠️ e2br3 0.1 NO escribe R3: sólo lee
      ▼
[vigiTwin]  adjudicación de duplicados  ──► case_id canónico
      │
      ├──► [vigipy]  PRR/ROR/BCPNN/MGPS  ──► señales priorizadas
      │
      ▼
╔═══════════ FRONTERA DE LICENCIA ═══════════╗
║  Codificación MedDRA: la hace el CLIENTE   ║
║  con SU suscripción. El agente propone     ║
║  término candidato; NO lo redistribuye.    ║
╚════════════════════════════════════════════╝
      │
      ▼
[icsrmaker]  sobre E2B(R3) ──► pasarela (ESG NextGen / EudraVigilance / VigiMed)
```

**La regla arquitectónica, y es la que hace legal al producto:** el agente puede **proponer** un
término MedDRA y **nunca almacenar ni servir el diccionario**. La propuesta cruza el límite HTTP
como un **código** que el sistema del cliente resuelve contra su propia copia licenciada. Es el
mismo patrón de frontera que `P13` aplicó a los pesos de modelo en imagen, trasladado de los pesos
al vocabulario.

**Por qué este patrón es defendible y no una opinión:** los propios autores del plano lo escribieron
en sus ficheros de licencia. `PrashantRGore/icsr-multi-agent-pipeline`: *«E2B(R3) XML exports require
manual MedDRA coding before submission»*. `neksa/openfda-faers`: *«A licence granted here cannot and
does not extend to them»*. **El punto de parada no lo elegimos nosotros; está declarado por el
substrato.**

⚠️ **Lo que falta y hay que cotizar como desarrollo, no como integración:** la escritura de R3 en
`e2br3` (0.1 sólo lee) y la validación contra un conjunto de ICSR etiquetado — el pipeline
multiagente del plano declara explícitamente **no estar validado** contra ninguno.

### P124 · El probador de licencias corregido — lee el MANIFIESTO y resuelve la RAMA primero

**Tres defectos reales de la sonda heredada, los tres medidos en `c32`, los tres corregidos aquí.**

```bash
#!/usr/bin/env bash
# licence-gate.sh v3 — c32. Corrige tres defectos medidos:
#  (1) Trend 137: resolver la RAMA antes de las rutas. "404 en todas las rutas"
#      sólo prueba ausencia EN ESA RAMA. Me produjo un falso negativo en
#      FreeVigilance/E2B (main: 7x404 | master: 200, 35.129 B).
#  (2) Trend 133: DESCRIPTION / pyproject.toml / Cargo.toml / package.json son
#      CANALES DE CONCESION. 4 de 7 repos R del plano declaran licencia ahi y la
#      sonda de 7 rutas no la ve. 2 de esos 4 eran MIT adoptable.
#  (3) Trend 132: el hash del fichero completo y la LONGITUD fallan en ambas
#      direcciones. Solo el hash COLAPSADO de la concesion acierta 4/4.
set -uo pipefail
H="$1"   # owner/repo

# --- (1) la rama, desde metadatos; nunca asumida ---
BR=$(gh api -X GET search/repositories -f q="repo:$H" \
     | python3 -I -c 'import sys,json;i=json.load(sys.stdin)["items"];print(i[0]["default_branch"] if i else "")')
[ -z "$BR" ] && echo "$H: sin metadatos (search NO_RESULT no prueba inexistencia: usa ls-remote)" && exit 2

# --- (2) rutas de licencia Y DE MANIFIESTO ---
for P in LICENSE LICENSE.md LICENSE.txt license COPYING LICENCE LICENSE-MIT \
         DESCRIPTION pyproject.toml Cargo.toml package.json; do
  B=$(curl -sf --max-time 25 "https://raw.githubusercontent.com/$H/$BR/$P") || continue
  N=$(printf '%s' "$B" | wc -c)
  # un LICENSE de <200 B es un STUB: la concesion esta en el manifiesto
  if [ "$N" -lt 200 ] && [ "$P" = "LICENSE" ]; then
    echo "$H: LICENSE es un stub de ${N}B -> sigo al manifiesto"; continue
  fi
  echo "$H @ $BR :: $P (${N}B)"
  printf '%s' "$B" | grep -iE '^(License|license)\s*[:=]' | head -2   # manifiesto
  # --- (3) invariantes. Clasificar por la PRIMERA FRASE DECLARATIVA (T244) ---
  printf '%s' "$B" | python3 -I -c '
import sys,hashlib,re
t=sys.stdin.read()
first=" ".join(t.split())[:120]
print("  1a frase:",first)
# AVISO Trend 136: "AFFERO" aparece en GPL-3.0 §13. No clasificar por token.
if re.match(r"\s*GNU GENERAL PUBLIC LICENSE", t): print("  => GPL-3.0 (no AGPL, aunque cite Affero)")
i,j=t.find("TERMS AND CONDITIONS"),t.find("END OF TERMS AND CONDITIONS")
if i>=0 and j>i:
    c=t.replace("\r","")[i:j]; coll=" ".join(c.split())
    print("  apache canon   :",len(c.encode()),hashlib.sha256(c.encode()).hexdigest()[:12])
    print("  apache COLAPSADO:",len(coll.encode()),hashlib.sha256(coll.encode()).hexdigest()[:12],
          "<= 9028/efc42672d5e2 == concesion verbatim")
ls=[l for l in t.split("\n")]
if ls and re.match(r"\s*MIT License\s*$",ls[0],re.I): ls=ls[1:]
ls=[l for l in ls if not re.match(r"\s*copyright",l,re.I)]
m=" ".join(" ".join(ls).split())
print("  mit normalizado :",len(m.encode()),hashlib.sha256(m.encode()).hexdigest()[:12],
      "<= 1020/fe2a9817987f == MIT canonico")'
  exit 0
done
echo "$H @ $BR :: sin concesion en 11 rutas -> NOASSERTION real"
```

**Las constantes que esta sonda compara (todas re-verificadas en `c32`):**

| Invariante | Valor | Confirmaciones |
|---|---|---|
| MIT normalizado | **1.020 B / `fe2a9817987f`** | **7 repos** este pase, con 7 tamaños raw distintos (1.060–1.079 B) |
| Apache canónico | **9.984 B / `2fe6060f4405`** | `apache.org` + 3 repos |
| **Apache colapsado (la concesión)** | **9.028 B / `efc42672d5e2`** | 🟢 **4 de 4, el único instrumento sano** |
| Variantes de envoltura conocidas | `c703fc2d634a` (9.984 B, corte de línea — **visto en 2 industrias**), `44959c7aa814` (9.963 B, re-indentado) | |
| GPL-3.0 vs AGPL-3.0 | ~**35,1 kB** vs ~**34,5 kB** | desempate de longitud para `Trend 136` |

### P125 · El test de partición — distinguir un recuento real de un tope del instrumento

**Dos consultas. Úsalo SIEMPRE que un total caiga sobre un número redondo o sobre un límite conocido
de la API (1.000 es el máximo paginable de `search/repositories`).**

```bash
part(){  # part "<consulta>"  -> comprueba que las mitades disjuntas SUMAN
  T=$(gh api -X GET search/repositories -f q="$1"             -f per_page=1 | python3 -I -c 'import sys,json;print(json.load(sys.stdin)["total_count"])')
  A=$(gh api -X GET search/repositories -f q="$1 stars:0"     -f per_page=1 | python3 -I -c 'import sys,json;print(json.load(sys.stdin)["total_count"])')
  B=$(gh api -X GET search/repositories -f q="$1 stars:>=1"   -f per_page=1 | python3 -I -c 'import sys,json;print(json.load(sys.stdin)["total_count"])')
  echo "$1: total=$T  0★=$A  >=1★=$B  suma=$((A+B))  $([ $((A+B)) -eq "$T" ] && echo 'REAL ✅' || echo 'ARTEFACTO 🔴')"
}
part 'FAERS'     # total=1000 0★=817 >=1★=183 suma=1000 REAL ✅  <- cae sobre el limite y es verdadero
part 'openfda'   # total=1360 0★=1127 >=1★=233 suma=1360 REAL ✅ <- control
```

📌 **Por qué importa: el modo de fallo que esto evita no es aceptar un dato falso, es RECHAZAR UN
DATO VERDADERO por prudencia.** `FAERS` = 1.000 exactamente, tres lecturas, `incomplete_results:
false`, y es real. Sin este test, la lectura disciplinada («mil es justo el tope, no me lo creo») es
la lectura equivocada.

## P126 — Compuerta de licencia v16: **resolver la RAMA antes de la RUTA, y clasificar DESPUÉS de quitar el `Copyright`** (global)

**Las dos correcciones que este pase pagó en carne propia.** `c32` publicó la trampa de rama y yo la
reproduje igualmente (`Trend 143`); y la regla «clasifica por la primera frase declarativa» no ve la
MIT de `crewAI` (`Trend 144`). Esta versión arregla las dos **en el orden correcto**.

```bash
# uso: licgate <owner/repo>
licgate(){
  H="$1"
  # ETAPA 0 — LA RAMA SALE DE LOS METADATOS, NO DE UNA SUPOSICION. Es el unico canal que queda.
  BR=$(gh api -X GET search/repositories -f q="repo:$H" -f per_page=1 2>/dev/null \
       | python3 -I -c 'import sys,json
d=json.load(sys.stdin)
print(d["items"][0]["default_branch"] if d.get("items") else "")' )
  # 422 en repo: es REAL y frecuente (financial T257): cae a ls-remote --symref, no a "main"
  [ -z "$BR" ] && BR=$(git ls-remote --symref "https://github.com/$H" HEAD 2>/dev/null \
                        | sed -n 's#^ref: refs/heads/\([^[:space:]]*\).*#\1#p')
  [ -z "$BR" ] && { echo "$H :: RAMA NO RESUELTA -> NO CONCLUIR NADA"; return 1; }
  for P in LICENSE LICENSE.txt LICENSE.md LICENCE LICENSE-MIT COPYING COPYING.txt license; do
    T=$(curl -sfL --max-time 20 "https://raw.githubusercontent.com/$H/$BR/$P") || continue
    [ ${#T} -lt 40 ] && continue
    printf '%s' "$T" | python3 -I -c '
import sys,re,hashlib
t=sys.stdin.read().replace("\r","")
# ETAPA 1 — QUITAR LAS LINEAS Copyright ANTES DE CLASIFICAR. Este es el arreglo de Trend 144.
body=[l for l in t.split("\n") if not re.match(r"\s*copyright",l,re.I)]
first=" ".join(" ".join(body).split())[:400]
fl=first.lower()
if   "apache license" in fl:                              k="Apache-2.0"
elif re.match(r"(mit license|permission is hereby granted)",fl): k="MIT"
elif "polyform noncommercial" in fl:                      k="PolyForm-NC"   # NUEVO, c33
elif "gnu affero" in fl:                                  k="AGPL-3.0"
elif "gnu general public" in fl:                          k="GPL"           # OJO: GPL-3.0 §13 NOMBRA a la AGPL
else:                                                     k="DESCONOCIDA"
print("  clase:",k,"| raw:",len(t.encode()),"B")
# ETAPA 2 — EL HASH. Su AUSENCIA es la senal de que el fichero NO es la licencia.
if k=="Apache-2.0":
    i,j=t.find("TERMS AND CONDITIONS"),t.find("END OF TERMS AND CONDITIONS")
    if i>=0 and j>i:
        c=t[i:j]; coll=" ".join(c.split())
        print("  canonico :",len(c.encode()),hashlib.sha256(c.encode()).hexdigest()[:12],"<= 9984/2fe6060f4405")
        print("  COLAPSADO:",len(coll.encode()),hashlib.sha256(coll.encode()).hexdigest()[:12],"<= 9028/efc42672d5e2  (8/8, el sano)")
    else:
        print("  🔴 dice Apache y NO TRAE TERMS AND CONDITIONS -> NO ES LA LICENCIA.")
        print("     Es un AVISO o una DECLARACION PARTIDA (ej. qms-baseline, 1.002 B: Apache code + CC BY-SA docs)")
elif k=="MIT":
    ls=[l for l in t.split("\n")]
    if ls and re.match(r"\s*MIT License\s*$",ls[0],re.I): ls=ls[1:]
    ls=[l for l in ls if not re.match(r"\s*copyright",l,re.I)]
    m=" ".join(" ".join(ls).split())
    print("  normalizado:",len(m.encode()),hashlib.sha256(m.encode()).hexdigest()[:12],"<= 1020/fe2a9817987f  (9/9)")
elif k=="PolyForm-NC":
    ls=[re.sub(r"^#+\s*","",l) for l in t.split("\n")]
    ls=[l for l in ls if not re.match(r"\s*Required Notice",l,re.I)]
    n=" ".join(" ".join(ls).split())
    print("  normalizado:",len(n.encode()),hashlib.sha256(n.encode()).hexdigest()[:12],"<= 4218/f9182283a36f")
    print("  ⛔ PROHIBE EL USO COMERCIAL. GitHub la etiqueta NOASSERTION. NO ADOPTABLE.")
'
    return 0
  done
  # ETAPA 3 — el canal MANIFIESTO, que c29 ordeno anadir y c32 encontro sin anadir
  for P in Cargo.toml package.json pyproject.toml setup.py composer.json pom.xml DESCRIPTION; do
    T=$(curl -sfL --max-time 20 "https://raw.githubusercontent.com/$H/$BR/$P") || continue
    echo "$T" | grep -iE '^\s*(license|License:)' | head -2 | sed "s/^/  $H @ $BR :: MANIFIESTO -> /"
  done
  echo "  $H @ $BR :: sin concesion en 8 rutas ni 7 manifiestos -> NOASSERTION real"
}
```

**Constantes que compara, todas re-verificadas en `c33`:**

| Invariante | Valor | Confirmaciones |
|---|---|---|
| MIT normalizado | **1.020 B / `fe2a9817987f`** | **9 repos**, 8 longitudes crudas distintas (1.055–1.090 B) |
| Apache canónico | **9.984 B / `2fe6060f4405`** | 4/4 este pase, **sobre raw de 10.173 y 11.357 B** |
| **Apache colapsado (la concesión)** | **9.028 B / `efc42672d5e2`** | 🟢 **8/8 acumulado con `c32`** — el único instrumento sano |
| 🆕 **PolyForm Noncommercial 1.0.0** | **4.218 B / `f9182283a36f`** | 2 repos, crudos 4.456 / 4.454 B (difieren en un `#`) |
| GPL-3.0 vs AGPL-3.0 vs GPL-2.0 | ~35,1 kB · ~34,5 kB · **18,0 kB** | GPL-2.0 medido nuevo en `c33` |

## P127 — El **MCP de EUDAMED comercialmente limpio**, construido para EVITAR el que ya existe (EMEA)

**El problema.** La pieza que una propuesta querría enseñar —un servidor MCP ya desplegado sobre
EUDAMED— es [tkausch/eudamed-mcp](https://github.com/tkausch/eudamed-mcp), y es **PolyForm
Noncommercial 1.0.0**: prohíbe el uso comercial, y GitHub dice `NOASSERTION` (`Trend 141`).
**Adoptarlo por la insignia es el error más caro disponible en este plano.**

**La receta, pieza por pieza:**

| Paso | Pieza | Licencia verificada | Por qué ésta |
|---|---|---|---|
| 1. Cliente de lectura | [Widaeus/eudamed-toolkit](https://github.com/Widaeus/eudamed-toolkit) | **MIT** 1.020 B / `fe2a9817987f` | Hace el trabajo de cliente y extracción **sin la prohibición** |
| 2. Operadores económicos | [dandr94/eudamed-economic-operators-scraper](https://github.com/dandr94/eudamed-economic-operators-scraper) | **MIT** idem | Importadores y fabricantes |
| 3. PRRC | [lixeon2046/eudamed-prrc-crawler](https://github.com/lixeon2046/eudamed-prrc-crawler) | **MIT** idem | Persona responsable; push 2026-12-04 |
| 4. Validación del carrier | [gs1/gs1-syntax-engine](https://github.com/gs1/gs1-syntax-engine) | **Apache-2.0** → `efc42672d5e2` | Del propio GS1 |
| 5. Capa MCP | **escrita por nosotros** | la que elija el cliente | 6 herramientas, calcadas en FORMA a las de `eudamed-mcp`: `search_actors`, `get_actor`, `search_udi_devices`, `get_udi_device`, `search_reference_data`, `get_reference_value` |

⚖️ **La frontera legal, dicha con precisión:** se puede **leer el README de `eudamed-mcp` y copiar la
LISTA DE HERRAMIENTAS** —qué operaciones expone un MCP sobre un registro público es un hecho
funcional, no código— y **no se puede copiar, derivar ni enlazar su implementación.** El cliente de
lectura sale de `eudamed-toolkit`, que es MIT. **Esa distinción es exactamente el entregable que una
consultora aporta y que un escáner automático no sabe hacer.**

🎯 **Dónde se vende:** barrido de dispositivos legados tras el plazo del **2026-11-28** (verificar
`G33-6` primero). La API pública es **de sólo lectura y sin autenticación**, así que el piloto no
necesita credenciales de nadie: se puede demostrar el mismo día.

## P128 — La **abstracción de agencia emisora**, porque el tercer nivel no es «GS1» sino «el emisor acreditado en esa jurisdicción» (APAC primero, global después)

**El supuesto que rompe un proyecto multirregión.** Una implementación que codifique GTIN/GS1 como
única fuente del identificador **no entra en China**: las agencias emisoras acreditadas allí
incluyen **CIIA y ZIIA** además de GS1; en EEUU y la UE conviven **GS1, HIBCC e ICCBBA**
(`Trend 142`, `G33-3` para las fechas chinas).

**El diseño, en tres piezas y una tabla de configuración:**

1. **Puerto `IssuingAgency`** con tres operaciones: `emitir(catalogo) -> UDI-DI`,
   `validar(UDI-DI) -> bool`, `parsear(carrier) -> {DI, PI}`.
2. **Adaptador GS1** = [gs1/gs1-syntax-engine](https://github.com/gs1/gs1-syntax-engine)
   (Apache-2.0, 54★) para parseo y validación, y
   [galenzo17/gs1-go](https://github.com/galenzo17/gs1-go) (MIT, **sin dependencias**) cuando tiene
   que vivir en un *sidecar*.
3. **Adaptadores HIBCC / ICCBBA / CIIA / ZIIA** = **no hay código open source medido.** Se declaran
   como puerto sin implementación y **se dice al cliente que son desarrollo**, en vez de descubrirlo
   a mitad del proyecto.

| Destino | Registro | Emisor(es) | Deber vivo en 2026-12 |
|---|---|---|---|
| EEUU | GUDID | GS1, HIBCC, ICCBBA | cerrado desde 2022-12-08 |
| UE | EUDAMED | GS1, HIBCC, ICCBBA, IFA | **obligatorio desde 2026-05-28** |
| Suiza | **Swissdamed** | idem | destino aparte: [zdavatz/eudamed2swissdamed](https://github.com/zdavatz/eudamed2swissdamed) (GPL-3.0) lo demuestra |
| China | NMPA | **GS1, CIIA, ZIIA** | por fases; **fecha contradicha, `G33-3`** |
| Japón | J-Med Net | GS1 | desde 2022-12-01 |
| Brasil | **SIUD** | GS1 | **marcado** clase III desde 2026-01-10; **transmisión ~2029** |

📌 **Lo que se vende es la tabla, no el código.** El parser es un *commodity* Apache-2.0; **el
entregable es haber establecido que el identificador tiene un dueño distinto por jurisdicción y
haber puesto esa variabilidad en un puerto antes de escribir la primera línea.**


## P129 — Compuerta de licencia **v17**: resolver **ORTOGRAFÍA, CAJA y RAMA** antes de la ruta, y clasificar por **TEXTO DE CONCESIÓN** cuando no hay título (global)

**Por qué existe.** La v16 (`P126`, `c33`) resolvía rama antes de ruta y quitaba el `Copyright` antes
de clasificar. **Este pase le encontró tres agujeros nuevos, cada uno con una víctima real y
nombrada.**

| Agujero | Víctima medida | Consecuencia si no se tapa |
|---|---|---|
| **Ortografía británica `LICENCE`** | `dwp/right-of-access-request` (Ministerio británico) | Todo el sector público del Reino Unido sale «sin licencia» |
| **Minúsculas `license.txt`** | `frappe/erpnext` (**42.114★**) y `frappe/health` | **El ERP abierto más estrellado del mundo sale «sin licencia»** |
| **Fichero SIN línea de título** | `cfu288/mere-medical` (329★, MIT) | El repo MIT más valioso del plano queda **sin clasificar, en silencio** |

**La receta, concreta:**

```bash
# 1) RAMA primero: la por defecto NO es 'main'. Medidas en este pase:
#    main · master (hapi-fhir, openemr, openmrs, LibreEHR, fhir-ipa) · develop (frappe/*)
BRANCHES="main master develop"
# 2) Producto cartesiano de ortografía x caja x extensión  => 13 nombres, no 4
NAMES="LICENSE LICENCE license licence LICENSE.md LICENCE.md license.md \
       LICENSE.txt LICENCE.txt license.txt licence.txt COPYING COPYING.txt"
# 3) Bytes con UNA funcion declarada. 'curl | wc -c' CONSERVA el salto final;
#    '$(curl ...)' lo COME => 1 B de diferencia sobre el MISMO fichero (Trend 152).
bytes() { curl -s --max-time 20 "$1" | wc -c; }
# 4) Clasificar: bloque de titulo (12 primeras lineas) ...
# 5) ... y si sale VACIO, RESPALDO POR TEXTO DE CONCESION:
#    "Permission is hereby granted, free of charge"  => MIT/BSD
#    "Licensed under the Apache License"             => Apache-2.0
#    §13 "Use with the GNU Affero" aparece DENTRO de GPL-3.0 => nunca clasificar AGPL por subcadena
```

**Constantes de bytes, corregidas a (licencia × variante de fichero)** — no una por licencia:

| Licencia | Variante | Bytes medidos |
|---|---|---|
| GPL-3.0 | texto plano (`LICENSE`, `license.txt`) | **35.147 – 35.149** ✅ *confirma `financial` `3034-R6`* |
| GPL-3.0 | **`LICENSE.md`** | **34.958** (3/3 repos sin relación) |
| AGPL-3.0 | `LICENSE` | 34.522 |
| AGPL-3.0 | **`LICENSE.md`** | **31.678** |
| Apache-2.0 | `LICENSE`/`.txt` | **9.155 · 9.765 · 11.340 · 11.349 · 11.356 · 11.357** |
| MIT | cualquiera | **1.061 – 1.105** |
| MPL-2.0 | `LICENSE` | 18.199 |

⇒ **Puerta de salida:** un veredicto de licencia sólo se publica con **(nombre de fichero + rama +
bytes + función de medida)** adjuntos. Sin los cuatro, no es un veredicto.

## P130 — El expediente de **CMS-0057-F a 19 días**: la única ventana de este plano con plazo, oferta abierta y licencia limpia a la vez (North America)

**La situación, medida.** CMS-0057-F obliga a los pagadores de Medicare Advantage, Medicaid/CHIP
(gestionado y FFS) y los QHP de los FFE a tener **Patient Access API** y **Prior Authorization API**
con cumplimiento general **2027-01-01** — **19 días después de este pase**. Las reglas operativas de
plazos y **motivos de denegación** rigen ya **desde 2026-01-01**. ⚠️ Fechas secundarias (`G34-3`).

**El montaje, pieza por pieza, todo Apache-2.0 o MIT:**

```
   ┌─ wso2/reference-implementation-cms0057f  (Apache-2.0, 11.356 B, 20★, 37.107 LOC)
   │     ├─ fhir-service            -> la Patient Access API (lado ARTEFACTO)
   │     ├─ bulk-export-client      -> entrega masiva; enchufa aehrc/fhir-bulk-java
   │     ├─ cds-service + rule-engine -> la Prior Auth API (lado JUICIO)
   │     └─ fhir-questionnaire-generation-pipeline -> DTR
   │
   ├─ koolestasian/medverify-fhir   (Apache-2.0, 11.357 B) VERIFICADOR DETERMINISTA
   │     -> Rust + PyO3 sobre Da Vinci PAS. Va ANTES del LLM, no despues.
   │
   ├─ BioDream-LLC/perfuse          (Apache-2.0, 11.357 B) la capa X12
   │     -> 270/271 de elegibilidad; es lo que NINGUN repo FHIR-puro trae
   │
   └─ agdanish/authrex              (MIT, 1.094 B) los 7 agentes LangGraph
         -> solo la CAPA DE REDACCION, nunca la de decision
```

**La regla de arquitectura que sale de la medición, y es la parte vendible:** la Prior Auth API debe
comunicar *aprobado / **denegado con motivo específico** / falta información*. **El motivo específico
es una obligación de JUICIO y `c30` de esta KB ya midió que siete estados prohibieron en 2026 que la
denegación la firme una máquina.** ⇒ 📌 **El LLM redacta el expediente y la justificación; la
DECISIÓN la emite `medverify-fhir` de forma determinista y auditable, y la firma una persona.** Ese
reparto es simultáneamente el que cumple y el que se puede defender ante un regulador.

⚠️ **Lo que NO se puede prometer:** `build.fhir.org` está bloqueado en esta sesión (`G34-2`), así que
**no he podido verificar qué versión de la IG de Da Vinci PAS implementa ninguna de estas piezas.**
Verificarlo es el primer día del proyecto, no un detalle.

## P131 — El **agregador personal vendorizable**, construido para evitar el de 2.795★ (global, con EMEA como comprador natural)

**Por qué existe.** El techo del plano, `fastenhealth/fasten-onprem` (2.795★), es **GPL-3.0 y lleva
diez meses sin un commit**. Cuatro de los cinco agregadores personales son GPL (`Trend 150`). **Hay
exactamente una pieza MIT con tracción real.**

```
   cfu288/mere-medical  (MIT, 1.061 B, 329★, push 2026-12-12)
     -> agrega portales de pacientes por FHIR; es el NUCLEO vendorizable
          +
   trifork/hapi-fhir-export-client (MIT, 1.063 B) sobre hapifhir/hapi-fhir (Apache-2.0)
     -> la exportacion masiva, para el lado institucional
          +
   alvinhenrick/ccda2fhir (MIT, 1.069 B, Rust, USCDI v1/v3)
     -> lo que llega del portal es C-CDA, no FHIR limpio. ESTA es la pieza que falta siempre.
          +
   TerminologyHub/open-termhub (Apache-2.0) -> el tercer nivel de c32: la TERMINOLOGIA
          +
   medplum/medplum (Apache-2.0, 2.865★) -> si hace falta backend multi-tenant
```

⚠️ **Y la trampa de licencia que hay que mirar DOS veces: el `LICENSE` de `mere-medical` no contiene
la cadena «MIT License» en ninguna parte** — empieza en `Copyright 2024 Christopher Fu`. Es MIT (lo
dice el texto de concesión y la insignia), pero **ningún clasificador de título lo ve** (`P129`).
**Si tu auditoría de licencias lo marca como “desconocido”, el defecto es de la auditoría.**

**Por qué EMEA es el comprador natural:** el derecho de acceso del EHDS **no llega hasta 2029-03-26**
(sumario, ePrescription, eDispensation) y **2031-03-26** (imagen, laboratorio, alta). Hasta entonces
el único instrumento operativo es el **art. 15 del GDPR**, que es genérico y **no trae esquema**. ⇒
📌 **Vender aquí no es vender cumplimiento (no hay plazo), es vender el PUENTE: una exportación
conforme al art. 15 que ya salga en el esquema que el EHDS exigirá en 2029.** Es el único encargo del
plano que se puede proponer en EMEA hoy sin inventar una urgencia.

## P132 — La **compuerta de concentración de actor**: una llamada que impide publicar un censo falso (global)

**Por qué existe.** `c33` `Trend 140` midió que «dueños distintos» cuenta cuentas, no actores. **Este
pase midió el caso inverso y cuatro órdenes de magnitud peor:** `api-evangelist` tiene **52.901
repos** y aportó **hasta 7 filas** aparentemente independientes a mis listados on-plano.

```bash
# UNA llamada por dueño, antes de publicar cualquier censo:
gh api -X GET search/repositories -f q="user:$OWNER" -f per_page=1 --jq '.total_count'
```

| Umbral medido | Lectura | Caso real de este pase |
|---|---|---|
| **> 1.000 repos** | ⛔ **granja**: colapsa a UNA fila, o se excluye | `api-evangelist` = **52.901** |
| 20 – 1.000 | ⚠️ revisar nomenclatura generada | `klaritylabs-us` = 27 (`exhibit-13`, `exhibit-23`) |
| **≥3 repos del mismo dueño empujados el MISMO día** | ⚠️ cartera, no actores | `igorevan` = 5 IGs de RNDS, **todos `2026-12-11`** |
| < 20 y fechas dispersas | ✅ actor normal | `fastenhealth` = 34 |

⚠️ **Y la puerta tiene un agujero conocido que hay que declarar al usarla: `search/repositories`
devuelve HTTP 422 para algunos repos VIVOS** (`frappe/health`, `LibreHealthIO/LibreEHR`), así que
**esta compuerta no puede auditar a los dueños de esos repos.** Un `422` es un error, no un cero
(`verticals/solutions.md`, `G34-5b`).

## 2026-12-13 (c35) — recetas del plano del **HUB NACIONAL OBLIGATORIO** (`P35-1` … `P35-5`)

> **Regla de arquitectura que sale de `R35-1` y gobierna las cinco recetas:** la **base** se elige por
> el **ESTÁNDAR** (FHIR), nunca por el mandato; el **mandato** se atiende con un **conector** que se
> escribe o se adapta. Elegir la base por el mandato compra código dormido de 165★ en lugar de código
> vivo de 2.469★. Todas las licencias de abajo están **verificadas por bytes** y todos los repos
> **ALIVE** por `git ls-remote`.

### `P35-1` — 🥇 Conector de hub nacional con capa agéntica (la receta genérica del plano)

**Encargo típico:** *«conecta nuestra IA al hub nacional y que no se nos escape un dato».*

```
   [EMR del cliente]
          │ HL7 v2 / CDA / FHIR
          ▼
   (1) hapifhir/hapi-fhir ......... Apache-2.0 · 2.469★ · 11.357 B / c71d239df917
          │                         ← LA BASE. El estándar, no el mandato.
          ▼
   (2) <conector del hub> ......... se ESCRIBE, partiendo de la tabla de abajo
          │                         ← LA PIEZA DEL MANDATO.
          ▼
   (3) aks129/HealthClawGuardrails  MIT · 36★ · 1.100 B / 3746e880ca50
          │                         ← redacción de PHI + auditoría inmutable + step-up auth
          ▼
   (4) wso2/fhir-mcp-server ....... Apache-2.0 · 139★ · 11.357 B / c71d239df917
          │                         ← expone el FHIR como MCP
          ▼
      [agente]
```

**Punto de partida del paso (2), por región — y es lo único que cambia entre encargos:**

| Región | Hub | Partir de | Licencia | ★ |
|---|---|---|---|---|
| **APAC** | SATUSEHAT (Indonesia) | [ahmadfauzirahman99/simrs-api](https://github.com/ahmadfauzirahman99/simrs-api) + [ivanwilliammd/satusehat-integration](https://github.com/ivanwilliammd/satusehat-integration) | `MIT` + `MIT` | 150 + 88 |
| **APAC** | ABDM (India) | [NirvyaLabs/krama-core](https://github.com/NirvyaLabs/krama-core) | `Apache-2.0` | 3 |
| **EMEA** | MyHealth@EU | [Sundhedsdatastyrelsen/ehdsi](https://github.com/Sundhedsdatastyrelsen/ehdsi) | `MIT` | 7 |
| **EMEA** | ISiK (Alemania) | [gematik/spec-ISiK-Connect](https://github.com/gematik/spec-ISiK-Connect) | `Apache-2.0` | 4 |
| **North America** | TEFCA / QHIN | [CDCgov/dibbs-query-connector](https://github.com/CDCgov/dibbs-query-connector) | `CC0-1.0` | 19 |
| **LATAM** | RNDS (Brasil) | [kyriosdata/rnds](https://github.com/kyriosdata/rnds) | `Apache-2.0` | 51 |

⚠️ **Lo que NO se puede prometer:** 🔴 **no existe conector de hub mantenido por el operador del hub
en ninguna región.** El de Inglaterra (`nhsconnect/integration-adaptors`) está **ARCHIVADO** desde
2024-08. **El paso (2) es trabajo de la studio, siempre, y va en la estimación.**

### `P35-2` — 🥇 El «MCP nacional»: clonar la plantilla de Taiwán a otra jurisdicción

**La reutilización más barata del pase.** `healthymind-tech/Taiwan-Health-MCP` (**MIT**, **175★**,
1.069 B / `6e3e91ad6352`) es el techo del tier agéntico y es **estructuralmente una plantilla**: 63
herramientas MCP = terminología local + validación de perfil nacional + calculadoras clínicas.

**Receta de port, 3 piezas que se sustituyen y nada más:**

| Pieza | Taiwán (original) | Sustituir por (India) | Sustituir por (Alemania) | Sustituir por (Brasil) |
|---|---|---|---|---|
| Perfil FHIR nacional | TW Core | **NRCES R4** (vía [VenuAjitesh/FHIR-Mapper](https://github.com/VenuAjitesh/FHIR-Mapper), `Apache-2.0`, 6★) | **ISiK** (`gematik/spec-ISiK-Connect`) | **RNDS** (`kyriosdata/rnds`) |
| Terminología | ICD-10 · SNOMED CT · LOINC | las mismas + ABDM | las mismas | las mismas |
| Vademécum | fármacos **TFDA** | fármacos CDSCO | fármacos BfArM | fármacos **ANVISA** |

⇒ 📌 **Las dos capas caras (el servidor MCP y las calculadoras clínicas) NO se tocan.** Es un port de
configuración y terminología, no de arquitectura.
⚠️ **Y el aviso de licencia:** MIT permite el port cerrado. Si en el camino se mete `mosaic-hgw/gICS`
(**AGPL-3.0**), **el port entero queda contaminado**: gICS se llama por API, nunca se enlaza
(ver `verticals/solutions.md`).

### `P35-3` — Consentimiento granular sin tocar AGPL

**Encargo típico:** *«necesitamos consentimiento por finalidad, auditable, y el producto es cerrado».*

La cabeza del plano del consentimiento es [mosaic-hgw/gICS](https://github.com/mosaic-hgw/gICS)
(18★), **AGPL-3.0** (34.520 B / `57c8ff33c9c0`) ⇒ **copyleft de red: inutilizable dentro de un SaaS
cerrado.** Dos salidas, y la segunda es la que se vende:

1. **Despliegue adyacente:** gICS como servicio propio, llamado por HTTP. Cumple AGPL porque no se
   enlaza. ✅ Máxima funcionalidad, ⚠️ una pieza más que operar.
2. 🥇 **Sustitución permisiva:** [NirvyaLabs/krama-core](https://github.com/NirvyaLabs/krama-core)
   (`Apache-2.0`, 11.357 B / `c71d239df917`) trae **flujos de consentimiento de ABDM + cifrado +
   ABHA**. **Misma función nuclear, licencia compatible con producto cerrado, 1/6 de las estrellas.**

⚠️ **Lo que NO se puede prometer:** los generadores permisivos que aparecieron en el censo
(`interactionlab/informed-consent-generator` MIT, `valentin-schwind/informed-consent-generator` MIT,
`josecols/icf-mt` Apache-2.0) son de **consentimiento de INVESTIGACIÓN** (IRB/HREC), **no clínico**
(`intel/trends.md` `R35-4`). **Sirven para un estudio, no para el flujo asistencial.**

### `P35-4` — Demostrar antes de tener datos del cliente (la receta que desbloquea la venta)

**El problema real de todo encargo de este plano:** no hay datos para la demo y conseguir un extracto
clínico real tarda meses.

```
(1) synthetichealth/synthea ...... Apache-2.0 · 3.518★ · 11.357 B / b40930bbcf80
         │  genera poblaciones sintéticas completas con historia longitudinal
         ▼  (FHIR R4 nativo)
(2) samply/blaze ................. Apache-2.0 · 235★ · 11.358 B / 568680731e1c
         │  servidor FHIR con CQL INTERNO → cohortes y medidas de calidad sin capa extra
         ▼
(3) ohs-foundation/fhir-data-pipes  Apache-2.0 · 229★
         │  ETL a analítica (⚠️ handle nuevo: era google/fhir-data-pipes)
         ▼
(4) livekit-examples/fhir-gateway   MIT · 1.070 B / 9c5cc6e1269f
         │  SMART on FHIR para que el agente lea la historia por MCP
         ▼
     [demo con voz, sin un solo dato real]
```

⇒ 📌 **Las cuatro piezas son Apache-2.0 o MIT y ninguna obliga a publicar nada.** Es la cadena
**entera** sin un dato de paciente, y por eso se puede montar antes de firmar el acuerdo de
tratamiento de datos. **`synthea` es el repo de más estrellas de todo el censo (3.518★): usarlo no es
una concesión, es la mejor pieza disponible.**

### `P35-5` — ⛔ Antirreceta: las cuatro piezas que NO hay que meter sin avisar al cliente

| Pieza | ★ | Por qué parece la elección obvia | Qué pasa si se mete |
|---|---|---|---|
| [OHDSI/CommonDataModel](https://github.com/OHDSI/CommonDataModel) | **1.105** | Es **el** modelo de datos de investigación clínica del mundo | 🔴 **Sin licencia en 7 rutas.** Sin licencia = todos los derechos reservados. **Se descubre en la due diligence, no antes** |
| [openemr/openemr](https://github.com/openemr/openemr) | **5.691** | El EMR open source más usado, y con certificación ONC renovada en enero de 2026 | ⚠️ **GPL-3.0.** Se integra por API; **enlazarlo obliga a publicar el derivado** |
| [mosaic-hgw/gICS](https://github.com/mosaic-hgw/gICS) | 18 | La única implementación real del deber de consentimiento | 🔴 **AGPL-3.0: copyleft de RED.** Enlazado dentro de un SaaS **obliga a publicar el SaaS** |
| [b2ihealthcare/snow-owl](https://github.com/b2ihealthcare/snow-owl) | **292** | El servidor de terminología de referencia, Apache-2.0 | 🔴 **ARCHIVADO.** Funciona hoy; **no se puede prometer soporte**. Alternativa viva: [wardle/hades](https://github.com/wardle/hades) (`EPL-2.0`, 73★) |

⇒ 📌 **Las cuatro pasan `git ls-remote`, tres de las cuatro pasan la insignia de licencia de GitHub, y
las cuatro son trampas de distinto tipo: ausencia de licencia, copyleft fuerte, copyleft de red y
abandono.** **Ninguna se detecta mirando el número de estrellas**, que es exactamente por lo que se
eligen.

### P36 · El **intérprete de punto de corte con VERSIÓN FIJADA**, y la puerta de licencia que decide la arquitectura en la semana uno

**El encargo real, medido en este pase y no supuesto.** Un resultado de sensibilidad (S/I/R) **no
significa nada sin decir contra qué tabla y qué edición se calculó**: en 2026 conviven **EUCAST
v16.1** (vigente desde **2026-06-24**) y **CLSI M100 ED36:2026**, y discrepan tanto que un trabajo
de 2026 reporta levofloxacino al **62,6 % sensible por CLSI y 0,4 % por EUCAST** en *Staphylococcus*
(⚠️ **preprint, fuente secundaria, `G36-8`**). **El mismo aislado cambia de categoría según la tabla.**

Y el plano entero tiene **33 repos on-plano y 213★ sumando los tres brazos**: no hay producto que
comprar. Pero **el substrato existe y es bueno**, así que la receta es de ensamblaje, no de
construcción.

**Los ingredientes, todos verificados vivos por `ls-remote` en este pase:**

1. **Motor de interpretación** — [`msberends/AMR`](https://github.com/msberends/AMR)
   (**GPL-2.0** por bytes · **118★** · push **2026-12-15**). Cubre **CLSI 2011-2026 y EUCAST
   2011-2026 + ECOFFs**; `as.sir()` interpreta CMI y halo. **Es la única pieza del plano que
   implementa LOS DOS estándares**, y por eso es el motor y no un brazo.
2. **Genotipo⇄fenotipo** — [`AMRverse/AMRgen`](https://github.com/AMRverse/AMRgen)
   (**GPL-3.0** · 23★ · push 2026-12-10), para cruzar determinantes genéticos con la categoría
   fenotípica.
3. **Separación de deriva** — [`FerrumSL/breakpoint-drift`](https://github.com/FerrumSL/breakpoint-drift)
   (**GPL-2.0** · 0★ · push 2026-11-24): separa **cambio real de resistencia** de **artefacto de
   revisión de tabla**, con modelo censurado por intervalos. **Es exactamente el entregable que un
   cliente con serie histórica necesita y nadie le vende.**
4. **Tablas históricas** — [`FerrumSL/open-breakpoints`](https://github.com/FerrumSL/open-breakpoints)
   (⛔ **SIN LICENCIA** · push 2026-12-14): tablas que **faltan en el `Breakpoints.txt` de WHONET**,
   reconstruidas de documentos EUCAST originales. ⚠️ **Úsese como referencia, NO se redistribuya:
   sin licencia no hay permiso.**
5. **Extracción desde la fuente** — [`IKIM-Essen/EUCAST_MIC_Extractor`](https://github.com/IKIM-Essen/EUCAST_MIC_Extractor)
   (**MIT** · 2★ · push 2026-01-30): saca las CMI de los **xlsx de EUCAST**. **Es MIT y es el único
   paso de la cadena que lo es.**
6. **Entrada de instrumento** — [`senaite/senaite.lis2a`](https://github.com/senaite/senaite.lis2a)
   (GPL-2.0) dentro de SENAITE, o [`Chistousov/ASTM1394`](https://github.com/Chistousov/ASTM1394)
   (**MIT**, 25★) / [`panates/node-astm-e1394`](https://github.com/panates/node-astm-e1394) (**MIT**)
   sueltos, para ingerir tramas **LIS2-A2 / ASTM E1394** del analizador.

**El cableado, en el orden en que se despliega:**

```
analizador  --LIS2-A2/ASTM E1394-->  Chistousov/ASTM1394 | senaite.lis2a
                                            |
                                            v   (CMI + halo crudos, SIN interpretar)
                                   msberends/AMR  ::  as.sir(guideline = "EUCAST 2026" | "CLSI 2026")
                                            |
                        +-------------------+-------------------+
                        v                                       v
              AMRverse/AMRgen                         FerrumSL/breakpoint-drift
         (genotipo vs fenotipo)                  (deriva de tabla vs resistencia real)
                        |                                       |
                        +-------------------+-------------------+
                                            v
                      REGISTRO DE AUDITORÍA: {aislado, fármaco, CMI, tabla, EDICIÓN, S/I/R, fecha}
```

🔴 **La puerta de licencia, y es la decisión de la semana uno, no del mes seis.** **Cinco de los seis
ingredientes son copyleft (GPL-2.0 / GPL-3.0) y el motor es GPL-2.0.** Consecuencia arquitectónica
concreta, no teórica:

- ✅ **Permitido y es el diseño por defecto:** correr `msberends/AMR` **como proceso separado** —
  servicio R (`plumber`/Rserve) con API HTTP — y que el LIS propietario lo consuma por red.
- 🔴 **Prohibido sin publicar el fork:** empotrar el motor **en el mismo binario** que el producto
  del cliente, o modificarlo para añadir una tabla local y no publicar el cambio.
- ⚠️ **El único MIT de la cadena es el extractor de xlsx**, así que **la libertad de licencia está en
  el borde de entrada, no en el núcleo**. Quien quiera núcleo permisivo tiene que escribirlo.

**Lo que esta receta NO afirma** (regla P9 aplicada): **no afirmo que ninguna tabla de puntos de
corte sea redistribuible.** EUCAST publica sus tablas gratis y el M100 del CLSI es de pago, pero
**«gratis» no es «abierto»**, y **no pude leer ni una ni otra en primario** (`eucast.org` y
`clsi.org` rechazados, `G36-1`). ⇒ **Antes de empaquetar cortes dentro de un producto hay que leer
las condiciones de uso de la tabla, y eso es trabajo de abogado, no de ingeniero.**

**El entregable que no existe y es la propuesta:** un **re-cálculo versionado** — tomar la serie
histórica del cliente y re-interpretarla bajo cada edición de tabla, con el registro de auditoría de
qué edición produjo cada categoría. `breakpoint-drift` hace el núcleo estadístico con **0★ y
GPL-2.0**; **lo que falta es el envoltorio de servicio y la trazabilidad**, igual que en `c28` y
`c30` el hueco estaba en la capa que ACTÚA, no en la que calcula.

---

## c37 · Recetas del plano de la **ODONTOLOGÍA**

### 🧾 Boletín de notas del sobre `c37` — sellado `116bbd331f4e` (8.721 B), 2026-12-15T22:34:39Z, antes de la primera `WebSearch`

| id | Veredicto | Medición |
|---|---|---|
| `37-P1` | ✅ **ACIERTA, y dos veces** | Open Dental **GPL ⇒ propietaria en v24.4** (mar-2025); `dentalpin` se anuncia «open source» con **BUSL-1.1** que dice *«is not an Open Source license»* |
| `37-P2` | ✅ **ACIERTA POR SU FALSADOR SELLADO** ⚠️ *con reserva publicada* | Ningún repo **permisivo** vendoriza descriptores (el MIT lleva 1 código y 0 descriptores). 🔴 **Pero la prosa sin acotar es FALSA: los descriptores SÍ aparecen, en los 2 repos SIN licencia.** n = 3 |
| `37-P3` | ❌ **FALLA** *(par excluyente, resuelto como estaba declarado)* | **5 repos vivos** ≥ 4 |
| `37-P4` | ✅ **ACIERTA, y no trivialmente** | Imagen = **76,3 %** (> 60 %, y < 90 %, que era mi propio umbral de trivialidad) |
| `37-P5` | ⚠️ **AMBIGUO POR MI PROPIO SELLADO** | **10/10** frontera laxa · **5/10** estricta. **Tercer pase en que la DEFINICIÓN decide el veredicto** ⇒ arreglo en `Trend 176` |
| `37-P6` | ❌ **FALLA, y en dirección CONTRARIA** | Imagen mantiene **39,2 %** contra **29,1 %** de gestión: mejor, no peor. **Sustituto medido en `Trend 173`** |
| `37-P7` | ✅ **ACIERTA — especie y conjunto de comparación** | `cdt` = 6.349, cabeza = toolbar macOS, **subcadena de handle**, **Delaunay**, toolchain, toolkit EOSIO; `caries` limpio. 🔴 **La enumeración de dominios falló en parte** |
| `37-P8` | ❌ **FALLA — y la refutación vale más que el acierto** | `Hezarani/toothnotation`: **MIT, vivo, DOI, PyPI, 293 tests, 0★** |
| `37-P9` | ✅ **ACIERTA** | Exclusión documentada en **2 regiones** (ONC/ADA y RDC 15/2012 de ANVISA) |
| `37-P10` | ◐ **MITAD** | 4/4 regiones colocadas ✅ · **ninguna región resultó desierta** ❌ (sí **China y Japón** dentro de APAC, `G37-4`) |
| `37-P11` | ✅ **ACIERTA** | `odontología` = **0** · `odontologia` = **2.497** |
| `37-P12` | ✅ **ACIERTA (9º pase)** | `ada.org` y `opendental.com` → **ENOTFOUND** |
| `37-P13` | 📐 *instrumento, NO insight* | `curl -sI` = **403 en 5/5**, incluido un handle inventado; `ls-remote` acierta 5/5 |
| `37-P14` | ❌ **FALLA** | **0 esponjas en 268 repos** |

**6 aciertos · 4 fallos · 1 ambiguo por sellado propio · 1 mitad · 2 instrumentos.** 🥇 **Los dos
hallazgos mayores del pase (`Trend 173` y `Trend 175`) salieron de predicciones FALLIDAS, no de las
acertadas.**

### `P37-1` — 🥇 Lector de panorámica/CBCT desplegable: **extensión de plataforma, nunca repo de paper**

**Por qué esta forma:** medido en este pase, los plugins de plataforma mantienen el **92,8 %** de sus
estrellas y los repos de paper el **29,2 %** (controlado por edad y por corte de ★).

1. **Base 3D/CBCT:** [`gaudot/SlicerDentalSegmentator`](https://github.com/gaudot/SlicerDentalSegmentator)
   — **Apache-2.0 verificado por bytes (10.762 B)**, 212★, push 2026-12-14. Segmentación automática de
   CT/CBCT **como extensión de 3D Slicer**, que es software clínico ya desplegado en hospitales.
2. **Base de escaneo intraoral:** [`Tai-Hsien/MeshSegNet`](https://github.com/Tai-Hsien/MeshSegNet) —
   **MIT verificado (1.219 B)**, 335★, push 2026-12-07. **El mayor activo permisivo y vivo del plano.**
3. **Numeración de dientes:** [`Hezarani/toothnotation`](https://github.com/Hezarani/toothnotation) —
   **MIT**, FDI como clave canónica, **293 tests**. **No la reescribáis: `pip install toothnotation`.**
4. **Pegamento agéntico:** [`isbrycee/OralAgent`](https://github.com/isbrycee/OralAgent) (Apache-2.0)
   para la capa de razonamiento multimodal.
5. ⛔ **NO partir de** `ToothGroupNetwork` (351★, **sin licencia**), `ErdanC/...CBCT` (288★, **sin
   licencia**) ni `DENTEX` (126★, **sin licencia**) — se citan como referencia y punto de comparación,
   **jamás se empaquetan**.

⚠️ **Puerta de licencia de la semana uno:** `SlicerAutomatedDentalTools` es **3D Slicer CSLA v1.0**
(«BSD style **with extensions**», Brigham 2005), **no BSD liso**. Si se empaqueta, se lee antes.

### `P37-2` — 🥇 La API FHIR del pagador dental (North America) — **el encargo con plazo ya vencido**

**El hueco, en una frase:** `CMS-0057-F` obliga a los **Dental MCP** a exponer API FHIR (Medi-Cal:
**2026-01-01, fecha pasada**), pero los sistemas dentales **crecieron fuera del ONC Health IT
Certification Program** por declaración de la propia ADA ⇒ **no hay EHR dental certificado debajo que
sirva de sustrato.**

1. **Capa de lectura:** mapear el esquema del sistema de gestión dental a los recursos FHIR del
   requisito. **Open Dental es propietario pero expone API y base de datos** ⇒ la integración es la vía.
2. **Punto de partida gratis y ya escrito:** los **dos** servidores MCP MIT independientes contra Open
   Dental ([`sanjibani`](https://github.com/sanjibani/open-dental-mcp),
   [`AojdevStudio`](https://github.com/AojdevStudio/open-dental-mcp)). **Que existan dos prueba que la
   demanda de integración es real.**
3. 🔴 **Codificación: usar NÚMEROS de CDT, nunca la tabla.** Ver `P37-3`.
4. **Entregable facturable:** el **pipeline de evidencia por decisión** (versión de modelo, entradas,
   resultado de guardarraíl, anulación humana) que `financial` 40 identificó como hueco en seguros —
   **aquí el obligado ya está en incumplimiento de plazo, que es mejor argumento de venta que una norma
   futura.**

### `P37-3` — ⛔ **Antirreceta de codificación dental: cómo NO heredar un problema de copyright**

**Medido en este pase (`Trend 174`), sobre 3 repos clonados y leídos:**

| | Licencia | Códigos | Descriptores ADA |
|---|---|---|---|
| `shoopeur-eng/realdentalcosts-rs` | **MIT** | 1 | 🟢 ninguno |
| `git-bonda108/dentascribe` | 🔴 ninguna | 58 | 🔴 literales |
| `Larmstrong1127/DentaVision` | 🔴 ninguna | 36 | 🔴 literales |

**La regla, y es de abogado antes que de ingeniero:** la **CDT es obligatoria por ley (conjunto de
códigos HIPAA), de pago y sin sustituto libre**. El **identificador** (`D1110`) es un hecho corto; **el
descriptor** («prophylaxis - adult») es el texto que la ADA licencia.
⇒ ✅ **Almacenad y transmitid el código. Obtened el descriptor de la licencia CDT del CLIENTE, en
tiempo de ejecución, desde una tabla que el cliente posee.** ⛔ **Nunca vendoricéis la tabla en el
repositorio, ni la pidáis a un LLM: un modelo recita los descriptores de memoria y el resultado es el
mismo texto sin licencia, con una capa más de deniability.**
⚠️ **No pude cotejar la CDT contra el original (`ada.org` ENOTFOUND, `G37-1`): la ausencia de
descriptores se midió por FORMA (número sin texto adyacente), no por cotejo.**

### `P37-4` — El odontograma permisivo en el idioma del cliente (LATAM)

1. **UI de ficha clínica:** [`bardurt/odontograma`](https://github.com/bardurt/odontograma) (**MIT
   verificado 1.072 B, 76★**) o [`Joabsonlg/odontograma`](https://github.com/Joabsonlg/odontograma)
   (**MIT 1.070 B**, README en portugués).
2. **Captura en backend Django:** [`Xpertik/xpertik-odontograma`](https://github.com/Xpertik/xpertik-odontograma)
   (**MIT**), campo y widget que ya hablan **FDI/ISO 3950**.
3. **Conversión de notación:** `toothnotation` (MIT) entre FDI, Universal y Palmer — **necesaria en
   cuanto el cliente tenga un pagador o un equipo en EEUU, que numera 1–32.**
4. **Base de gestión:** [`clawnify/OpenDentist`](https://github.com/clawnify/OpenDentist) (MIT, vivo).
5. **Encuadre regulatorio:** vender a la **clínica** bajo **RDC 1.002/2025**, con la trazabilidad de
   `CFM 2.454/2026` por delante — **no al pagador.**

⇒ **Las cinco piezas son MIT y cuatro de las cinco hablan español o portugués nativamente.** Es la
combinación permisiva más limpia que esta KB ha publicado para LATAM en 37 pases.

### `P37-5` — 📐 Receta de INSTRUMENTO: censar por **identificador de norma**, no sólo por palabra de tema

**Nace de un fallo mío (`37-P8`) y es la más barata de aplicar de todo el pase.**

```
# MAL: cinco consultas temáticas sobre un plano donde el activo EXISTE
tooth numbering conversion   -> 0
dental notation converter    -> 0
quadrant tooth number library-> 0

# BIEN: una consulta por el NÚMERO DE LA NORMA
ISO 3950                     -> 4 resultados, 3 on-plane, 1 MIT con DOI y 293 tests
```

**Procedimiento para cualquier plano de cualquier industria:**
1. Listad las **normas** del plano por su identificador (`ISO 3950`, `ICD-10`, `IRF-PAI`, `CDT`…).
2. Lanzad **una consulta por identificador**, además de las temáticas.
3. 🔴 **No ordenéis sólo por ★:** un activo correcto puede tener **0★** y queda empatado con el ruido.
4. Cruzad con el **par de grafías latinas** (acentuada / sin acentuar) — `odontología` = 0 contra
   `odontologia` = 2.497 **en este mismo pase**.


## Pase c38 (2026-12-15) — recetas de **DERMATOLOGÍA**, y el marcador del sobre sellado

### 🔒 Marcador contra `compose/predictions_c38.md` (sellado 23:35:46Z, md5 `2b085c83d812`, ANTES de la primera `WebSearch`)

| id | Veredicto | Medida |
|---|---|---|
| `38-P1` | 🟢 **ACIERTA** | **9/10** README casan el regex de dataset público (bar: ≥ 6). Gradiente entre industrias: `financial` 3/10 → dental 5/10 → **dermatología 9/10** |
| `38-P2` | ◐ **AMBIGUA POR MI REGEX, resuelta por el guardia** | **crudo 51,7 % (FALSA) → corregido 91,1 % (VERDADERA)**. `extension` casaba «Future Extension». **Publico los dos.** Bajo el 95 % ⇒ **no es cumplimiento trivial** |
| `38-P3` | 🔴 **FALLA** | **0 plugins reales** de 10 (los 3 aparentes eran falsos positivos). Par excluyente resuelto: exactamente una de P2/P3 cae, como se declaró |
| `38-P4` | 🔴 **FALLA — y es el mejor resultado del pase** | Sellé «es la PLATAFORMA». Medido con plataforma constante: **individual 30,0 % vs institucional 64,7 %** (≥25★: 34,6 % vs 70,5 %). **El plugin individual (30,0 %) ≈ el artefacto de paper de `c37` (29,2 %)** ⇒ **`Trend 173` se reescribe** |
| `38-P5` | ◐ **ESPECIE sí, MECANISMO no** | `isic` contaminado y cabeza no dermatológica ✅, `dermoscopy` limpia ✅, **pero el mecanismo que nombré (ISIC rev.4 de la ONU) NO aparece**: la cabeza es `ldct/isicp` (1.161★, **i+SICP**, el libro) y `pnnl/isicle` (química). 🔴 **Y mi falsador llevaba `sic` ⊂ `isic`: vacío** |
| `38-P6` | 🟢 **ACIERTA, más extremo de lo sellado** | **0** citan dataset de piel oscura (sellé ≤ 2), **9** citan ISIC/HAM (sellé ≥ 6). Los 5 aparentes eran `ddi` ⊂ «adding». 🟢 **Sellé SUELOS y no cociente, así que `R36-2` se respetó y el denominador cero no rompió nada** |
| `38-P7` | 🟢 **ACIERTA, con aviso material** | `fitzpatrick`+`phototype`: **0** con OSI ∧ push ≤ 12 m ∧ ≥ 5★. 🔴 **Pero fuera de los términos sellados existe `ChenglongMa/SkinToneClassifier` (188★, GPL-3.0, push 2026-11-04)** |
| `38-P8` | ◐ **MITAD** | **4/4 regiones con instrumento** (bar: ≥ 2) ✅ · **ninguna región desierta** ❌ — **segundo pase consecutivo en que esta predicción cae** |
| `38-P9` | 🟢 **ACIERTA** | 4/4 bloques regionales en `intel/market.md`, con hueco escrito en cada uno |
| `38-P10` | 🟢 **ACIERTA (4ª corrida)** | `dermatología` = **0** · `dermatologia` = **123** |
| `38-P11` | 🟢 **ACIERTA, y además CORRIGE el diagnóstico** | Décimo pase sin primario. **Causa real: `connect_rejected` HTTP 403 por política de red, NO «ENOTFOUND» del host como publicó `c37`** (`G38-6`) |
| `38-P12` | 📐 **instrumento — ACIERTA** | `curl -sI`: **403 en 4/4, incluidos dos handles inventados**. Décimo pase sin distinguir |
| `38-P13` | 📐 **instrumento — ACIERTA sobrepasando** | **15/15 a 1.020 B** (sellé ≥ 8/10), md5 `b854c0b41057` = el de `c37` |
| `38-P14` | 🔴 **FALLA** | **0 esponjas de 200.** Con `c37` (0/268): **468 repos, dos industrias, cero** |

**Resumen honesto: 7 aciertos · 3 fallos · 3 ambiguas/mitad · 1 especie-sin-mecanismo.**
**Los dos fallos que más valen son `38-P4` y `38-P3`, porque son los que cambian una ley de la flota.**
📌 **`38-P4` lo sellé «en la dirección que me obliga a más, no en la que me protege», y por eso el pase
produjo un resultado en vez de una confirmación.**

---

### Receta 1 — Cribado dermatológico con EXPEDIENTE, que es lo que las cuatro regiones compran

**Problema que resuelve:** las cuatro regiones piden el mismo artefacto y ninguna lo tiene en abierto
(NA: expediente + estudio post-market; EMEA: certificación MDR/AI Act; APAC: registro NMPA; LATAM:
«interfaces para profesionales»). **El modelo está resuelto y regalado; el expediente no existe.**

**Cableado, con licencia verificada por bytes el 2026-12-15:**

1. **Datos** — [`GalAvineri/ISIC-Archive-Downloader`](https://github.com/GalAvineri/ISIC-Archive-Downloader)
   (**Apache-2.0**, 11.356 B, 203★) descarga el archivo ISIC. **Pieza de infraestructura: sin ella el
   resto no tiene datos.**
2. **Segmentación** — [`wurenkai/UltraLight-VM-UNet`](https://github.com/wurenkai/UltraLight-VM-UNet)
   (**MIT**, 366★) por coste de inferencia, o
   [`JCruan519/EGE-UNet`](https://github.com/JCruan519/EGE-UNet) (**Apache-2.0**, 341★) si se quiere
   Apache en todo el stack.
3. **Clasificación** — [`YtongXie/MB-DCNN`](https://github.com/YtongXie/MB-DCNN) (**MIT**) acopla
   segmentación y clasificación; [`zylbuaa/ECL`](https://github.com/zylbuaa/ECL) (**MIT**) si el
   desbalance de clase es el problema dominante (lo es: el plano está muy desbalanceado).
4. **Robustez a etiqueta ruidosa** — [`Digital-Dermatology/t-loss`](https://github.com/Digital-Dermatology/t-loss)
   (**Apache-2.0**, 61★).
5. **Incertidumbre y verdad-terreno discutible** —
   [`google-deepmind/uncertain_ground_truth`](https://github.com/google-deepmind/uncertain_ground_truth)
   (**Apache-2.0**, 682★). **Es el activo permisivo más grande del plano y el único que ataca de frente
   que dos dermatólogos no coinciden**, que es exactamente lo que un examinador pregunta.
6. 🔴 **Cobertura de fototipo — EL PASO QUE NO SE PUEDE SALTAR.**
   [`google-research-datasets/scin`](https://github.com/google-research-datasets/scin) (10.000+ imágenes
   aportadas por pacientes, **`NOASSERTION` — resolver términos con el autor ANTES de usarlo**) y
   [`ChenglongMa/SkinToneClassifier`](https://github.com/ChenglongMa/SkinToneClassifier)
   (**GPL-3.0**, 188★) **como servicio separado, nunca enlazado**, por el copyleft.

**Qué evidencia produce, que es lo facturable:** distribución de fototipo del conjunto de entrenamiento
y del de validación; métricas desagregadas por fototipo; versión de modelo; entradas; resultado de
guardarraíl; anulación humana. ⚠️ **Sin el paso 6 esto hereda un fallo clínico documentado**:
**Quantus Skin falló 1 de cada 3 en el País Vasco y peor en piel oscura** (ver `intel/market.md` EMEA).

### Receta 2 — El envoltorio de teledermatología, que es el entregable que NO existe en abierto

**Medido:** la capa de plataforma desplegable del plano tiene su cabeza en **6★ sin licencia**, y lo
mejor con licencia es **1★**. **No hay «Odoo» dermatológico y tampoco candidato.**

**Por tanto, el patrón es horizontal + módulo, no vertical:**

1. **Base** — **OpenEMR** u **OpenMRS** (ya censados en `verticals/solutions.md` en pases anteriores),
   que aportan paciente, encuentro, autenticación y auditoría.
2. **Captura** — módulo de imagen dermatoscópica. **Referencia de calidad de imagen:**
   `Schoggi-Mimi/teledermatology-image-quality-assessment` (6★, **sin licencia: leer, no incorporar**).
3. **Inferencia** — la Receta 1 como servicio, detrás de FHIR.
4. **Informe + derivación** — `DiagnosticReport` + `ServiceRequest` FHIR. 🔴 **Esta es la pieza que hay
   que ESCRIBIR: no existe en abierto en ninguna región.**
5. **Agente** — [`YizeezLiu/DermAgent`](https://github.com/YizeezLiu/DermAgent) (**Apache-2.0**, 12★,
   push 2026-07-12) es el único agente declarado del plano, con decisión trazable y razonamiento
   multi-herramienta. **12★ significa que se adopta como referencia de diseño, no como dependencia.**

📌 **Por qué esta receta y no una vertical:** es el **patrón inverso a `c25`**, donde `CanReg5` ya era el
«Odoo» del registro de tumores y sólo hacía falta envolverlo. **Aquí el envoltorio es el entregable
entero, y la asimetría está medida: 366★ de modelo contra 6★ de producto, razón 61 : 1.**

### Receta 3 — El componente de fototipo, el entregable más barato del pase

**Hueco medido (`38-P7`):** con `fitzpatrick in:name` (381) y `phototype in:name` (51) **no hay ni un
repo con licencia OSI, push ≤ 12 m y ≥ 5★.** **Y el canal que encuentra el activo no es el epónimo ni el
término clínico, sino la lengua corriente (`skin-tone`).**

**Entregable:** librería permisiva (MIT) que (a) clasifique fototipo Fitzpatrick I–VI desde imagen,
(b) exponga la incertidumbre de esa clasificación, (c) **emita el desglose de cobertura como artefacto
auditable** para el expediente de la Receta 1. **Arranque: leer `SkinToneClassifier` (GPL-3.0) como
referencia funcional sin copiar código, y `wooorm/strip-skin-tone` (MIT) para la correspondencia con
los modificadores Fitzpatrick que Unicode ya estandarizó para emoji.**

⚠️ **Y la trampa de censo que esta receta debe esquivar, ya pagada por este pase:** `fitzpatrick`
devuelve mayoritariamente **el APELLIDO** (el dermatólogo que da nombre a la escala), y `skin` devuelve
**temas de interfaz**. **Entrecomillad la frase y validad por la CABEZA, no por el `total_count`.**


## Pase 2026-12-16 (c39) — recetas del plano de la **AUDIOLOGÍA**

> **Regla de licencia que gobierna las cuatro recetas:** el mejor motor del plano (`openMHA`) es
> **AGPL-3.0**. Las recetas marcadas ✅ no lo tocan. La marcada 🔴 lo usa y por eso lleva frontera de
> proceso explícita. **Ninguna receta mezcla código AGPL con el entregable del cliente.**

### Receta 1 ✅ — **El multiplicador de audiólogo pediátrico** (el encargo que las 4 regiones piden)

**Problema medido:** GAO-25-106978 nombra la escasez de audiólogos pediátricos como el cuello de
botella del programa EHDI de EEUU; Brasil prueba en serie que la cobertura sigue al profesional
(`intel/market.md` §`c39`). **El cuello está en el tramo 3-6 del *benchmark* 1-3-6, no en el cribado.**

**Cableado concreto:**

1. **Ingesta del archivo existente** — [HeadTriXz/hpsdecode](https://github.com/HeadTriXz/hpsdecode)
   (**MIT**) para leer los ficheros **HPS/Noah** que ya tiene la consulta, **sin licenciar el SDK de
   HIMSA**, + [GreenCUBIC/AudiogramDigitization](https://github.com/GreenCUBIC/AudiogramDigitization)
   (**MIT**, ⚠️ verificar fichero de licencia con el autor) para los audiogramas **en papel**.
2. **Normalización clínica** — umbrales por frecuencia a FHIR `Observation`. **Reutilizar el
   conversor de `Questionnaire` ya censado por esta KB**
   ([dermatologist/fhirformjs](https://github.com/dermatologist/fhirformjs), que `c38` descubrió que
   **no tiene nada dermatológico pese a su handle**).
3. **Triaje de reteste y cohorte** — agente que prioriza el *backlog* 1-3-6 contra los objetivos de
   desempeño que HRSA ahora exige. **Escribir: no hay nada que componer** (la capa agéntica del plano
   pesa 3,7 % y 4 de sus 9 activos no tienen licencia).
4. **Informe clínico** — patrón de
   [kasrabghr/clinical-audiology-dashboard](https://github.com/kasrabghr/clinical-audiology-dashboard)
   como **referencia de forma, NO como dependencia** (`NONE`: sin licencia).

**Entregable vendible:** el expediente de desempeño que HRSA exige desde el año fiscal 2024, incluida
la medición de **adquisición del lenguaje**. 📌 **Es software de PROCESO, y por eso no compite con el
66,6 % del substrato abierto, que es SEÑAL.**

### Receta 2 ✅ — **El audífono auto-ajustable con expediente 510(k), íntegramente permisivo**

**Por qué ahora:** la FDA abrió la categoría por `de novo` (Apple HAF, sept. 2024) **y dejó
`special controls`**, así que **el siguiente entra por 510(k)** acreditando validación clínica del
auto-ajuste y operabilidad por el usuario previsto. **El listón está escrito; esto es presupuestable.**

**Pila 100 % incorporable (sin una línea de AGPL):**

| capa | pieza | licencia |
|---|---|---|
| hardware + DSP embebido | [Tympan/Tympan_Library](https://github.com/Tympan/Tympan_Library) | **MIT** |
| modelo de periferia auditiva | [google/carfac](https://github.com/google/carfac) (push 2026-12-16) | **Apache-2.0** |
| referencia de arquitectura de laboratorio | [nihospr01/OpenSpeechPlatform](https://github.com/nihospr01/OpenSpeechPlatform) | **BSD-2-Clause** |
| simulación de pérdida para banco de pruebas | [samuelgarcia/HearingLossSimulator](https://github.com/samuelgarcia/HearingLossSimulator) | **MIT** |
| captura/telemetría en el oído | [OpenEarable/app](https://github.com/OpenEarable/app) + [open_earable_flutter](https://github.com/OpenEarable/open_earable_flutter) (ambos push 2026-12-15) | **MIT** |

⚠️ **Dos trampas, las dos medidas en este pase:** (a) **`open-earable-2` (196★, la versión viva) es
`NOASSERTION`** ⇒ usar v1/app/flutter, que sí son MIT, o resolver con el autor; (b) **las reglas de
prescripción comerciales no están en ningún repo abierto** — `openMHA` lo dice explícitamente y
distribuye sólo *wrappers* «por razones legales». **Presupuestar la licencia de prescripción como
partida aparte desde el día uno, no descubrirla en el mes seis.**

### Receta 3 🔴 — **Banco de evaluación con `openMHA`, con frontera de proceso**

`openMHA` (AGPL-3.0) + [tascar](https://github.com/HoerTech-gGmbH/tascar) (GPL-2.0) +
[SRMRToolbox](https://github.com/MuSAELab/SRMRToolbox) (`NOASSERTION`) +
[torch_msbg_mbstoi](https://github.com/BUTSpeechFIT/torch_msbg_mbstoi) (`NONE`) forman **el mejor banco
de evaluación audiológica del mundo abierto.**

🔴 **Frontera obligatoria:** se usa **INTERNAMENTE, como instrumento de medida, y su salida (números,
informes) es lo único que cruza al cliente.** **Nada de este bloque se enlaza, se incrusta ni se
despliega en el producto.** ⚠️ **`SRMRToolbox` y `torch_msbg_mbstoi` no tienen licencia usable: ni
siquiera uso interno está autorizado sin hablar con el autor.** 📌 **Esta receta es la razón por la que
la pregunta de licencia va en la semana uno: el banco de pruebas y el producto de este plano NO pueden
compartir repositorio.**

### Receta 4 ✅ — **Cribado neonatal para un sistema público (perfil Brasil / EHDI)**

**Comprador identificado y mandato en movimiento:** Guía Nacional de TAN (Ministério da Saúde,
nov. 2025) y **PL 3189/24** en trámite; en EEUU, el *benchmark* 1-3-6 y los objetivos HRSA.

1. **Captura en el punto de parto** — `Tympan_Library` (**MIT**) sobre hardware propio, o integración
   con el equipo de OEA/PEATC ya instalado.
2. **Cuadro de mando de cohorte** — forma de referencia:
   [divyabharathimanikonda/ehdi-hearing-screening-dashboard](https://github.com/divyabharathimanikonda/ehdi-hearing-screening-dashboard)
   (**MIT**, 0★, push 2026-12-14) y
   [Rumeshandcoke/sohum-dashboard-v1](https://github.com/Rumeshandcoke/sohum-dashboard-v1). **Los dos
   son señal de demanda, no activos maduros: 0★ los dos.**
3. **Clasificación pediátrica** —
   [cal-poly-dxhub/audiology-classification](https://github.com/cal-poly-dxhub/audiology-classification)
   (**MIT**), **el único activo del plano sobre la cohorte pediátrica**.
4. **Localización, y es donde se gana el encargo** — **en LATAM el término es FONOAUDIOLOGÍA, no
   audiología** (`fonoaudiolog` = 161 repos frente a `audiologia` = 35), y **la grafía de censo y de
   interfaz debe ir SIN acento en los identificadores** (`audiología` = 0 resultados frente a
   `audiologia` = 23; `audífono` = 0 frente a `audifono` = 370).

🔴 **Lo que esta receta NO puede prometer: reembolso.** No se localizó instrumento de cobertura de
audífono en **ninguna** de las cuatro regiones (`G39-2`, `G39-3`). **El cribado se puede presupuestar;
la provisión del dispositivo, no — y conviene decirlo antes de que lo pregunte el cliente.**

## Pase 2026-12-16 (c40) — recetas del plano de la **DIÁLISIS** (P126-P129)

**Contexto que condiciona las cuatro recetas:** el plano tiene **150★ totales, 22★ legalmente
incorporables y CERO plataforma vertical**. No hay un «OpenMRS de la diálisis» que extender. Las recetas
parten de eso, no lo disimulan.

### P126 — El **módulo de unidad de diálisis** que no existe, montado sobre el EMR que sí existe (todas las regiones)

**El hueco, verificado en este pase:** ni Bahmni, ni OpenMRS, ni OpenEMR tienen módulo de diálisis.

**Cableado concreto:**
1. **Base:** **OpenEMR 8.2.0** (GPL-3.0) o **Bahmni** sobre OpenMRS ≤ 2.8 (AGPL-3.0). ⚠️ **Las dos son
   copyleft: el módulo se publica, y eso se decide en la semana uno, no en el mes seis.**
2. **Forma del flujo, copiada del único precedente abierto:**
   [`jjoehimself/Dialysis-Scheduler`](https://github.com/jjoehimself/Dialysis-Scheduler) (**MIT**, 4★,
   *local-first*) para el turnado de sala — sesión recurrente 3×/semana, puesto, turno, máquina.
3. **Prescripción por sesión + adecuación:** no hay librería permisiva viva (`40-P5`); el cálculo de
   **Kt/V (Daugirdas)** y **URR** se escribe de cero. Es **media jornada de trabajo** y es el núcleo
   clínico del módulo.
4. **Estadificación:** [`Elucenia/tool-estadiamento-kdigo`](https://github.com/Elucenia/tool-estadiamento-kdigo)
   (Apache-2.0) y [`abusuraihsakhri/kdigo-ckd-heatmap-classifier`](https://github.com/abusuraihsakhri/kdigo-ckd-heatmap-classifier)
   (MIT) como referencia de la rejilla CGA de KDIGO.
5. **Anclar a la VERSIÓN de la guía** (`Trend 189`), no a la del framework.

🔴 **Lo que NO se promete:** integración con la máquina. **`40-P6` confirma cero implementaciones
abiertas** de datos de Fresenius/Baxter/B. Braun/Nipro. La entrada es **manual o por fichero exportado**,
y se dice en la propuesta.

### P127 — El **expediente de adecuación auditable**, que es el entregable que la regulación sí paga (North America)

**Por qué aquí:** la prestación de Medicare por ERC es el programa público más explícito de la medicina,
el **ESRD PPS** fija tarifa por sesión (**base CY2027 297,52 USD** frente a **281,71 USD en CY2026**) y
**MedPAC proyecta ~4 % de margen Medicare FFS para 2026** — margen fino, así que la documentación de
calidad es dinero, no papeleo.

**Cableado:** `jjoehimself/Dialysis-Scheduler` (MIT) como armazón de sesión → cálculo propio de Kt/V/URR
→ serie por paciente → **expediente firmado por sesión** (versión de la fórmula, entradas, resultado,
anulación humana). Contra el **USRDS ADR 2026** (capítulos completos publicados **2026-12-11**) y el
**ESRD Quarterly Update**, que se **descarga en CSV/Excel** y sirve de denominador externo.

🥇 **El encargo real es el PIPELINE DE EVIDENCIA, no el clasificador** — misma forma que `financial` 40
encontró en seguros. ⚠️ **Y la capa de IA entra con freno: en 2026, 43 estados introdujeron más de 240
proyectos de ley y la **Washington SB 5395** prohíbe denegar o retrasar prestaciones **basándose sólo en
IA**. El expediente debe demostrar la ANULACIÓN HUMANA, no sólo la predicción.

### P128 — El **turnado de sala con restricción de capacidad**, calibrado al cuello de botella real (LATAM + APAC)

**Por qué:** en Brasil el **censo SBN 2025 (datos 2024)** da **87,3 % hemodiálisis, 5,6 % diálisis
peritoneal, 7,1 % hemodiafiltración**, y la **DP domiciliaria está infrautilizada** por pago inadecuado
a las clínicas del SUS y falta de especialistas; en diciembre de 2026 las clínicas de **Bahía** avisan
de riesgo de falta de plazas. **El cuello es la PLAZA y el PROFESIONAL, no el diagnóstico.**

**Cableado:** `jjoehimself/Dialysis-Scheduler` (MIT) → añadir restricción dura de puestos/turnos/personal
→ resolver con **HiGHS** o **OR-Tools** (ambos permisivos) → publicar **lista de espera y tiempo hasta
plaza** como salida de primera clase. **Precedente de ILP en la propia KB:** `kpd-mexico-optimizer` del
plano `c19` ya calibró un ILP con HiGHS a distribuciones epidemiológicas mexicanas.

📌 **El entregable que mueve la aguja es el que convierte «no hay plaza» en «hay plaza el jueves a las
14:00 en el centro B», y eso es optimización, no aprendizaje automático.**

### P129 — 🔧 **La receta de instrumento: el normalizador de la constante de licencia, en CÓDIGO** (todas las regiones)

**Por qué entra como receta:** `40-P11` demostró que **la constante publicada en prosa no es
reproducible**. El byte (**1.020 B**) sale 12/12 en tres industrias; **el hash heredado `fe2a9817987f`
no se reproduce desde la descripción** (esta reimplementación independiente da `b854c0b41057`).
**Un invariante sin su normalizador no es un invariante.**

```python
# normalizador canonico de fichero de licencia  (receta c37+c38, formalizada en c40)
# uso: python3 -I norm.py <directorio_con_ficheros_LICENSE>
import sys, os, re, unicodedata, hashlib
d = sys.argv[1]; res = {}
for fn in sorted(os.listdir(d)):
    t = open(os.path.join(d, fn), encoding='utf-8', errors='replace').read()
    t = unicodedata.normalize('NFKC', t)
    for a, b in [('‘', "'"), ('’', "'"), ('“', '"'), ('”', '"')]:
        t = t.replace(a, b)
    t = re.sub(r'(?im)^\s*(the\s+)?mit\s+license(\s*\(mit\))?\s*$', '', t)  # titulo, ambas grafias
    t = re.sub(r'(?im)^\s*copyright\b.*$', '', t)                           # linea de copyright
    norm = ' '.join(t.split())                                              # corte de PALABRAS
    b = norm.encode('utf-8')
    res.setdefault((len(b), hashlib.md5(b).hexdigest()[:12]), []).append(fn)
for k, v in sorted(res.items(), key=lambda x: -len(x[1])):
    print(f"{k[0]} B / {k[1]} -> {len(v)} fichero(s)")
```

**Resultado medido en este plano:** `1020 B / b854c0b41057` en **12 de 12**, desde un rango bruto de
**1.068–1.085 B**. 📌 **Lo que esta receta compra en una propuesta: decidir en minutos si 40 repos
declaran la MISMA licencia o cuarenta variantes con el mismo nombre** — y la diferencia decide si el
equipo legal revisa un fichero o cuarenta. 🔴 **Quien la ejecute debe publicar SU hash junto a SU
código: el byte es la constante transportable; el hash sólo vale con el normalizador al lado.**


## Pase 2026-12-16 (c41) — recetas del plano de la **RADIOTERAPIA**

> Todas las licencias de esta sección están **verificadas por bytes**, no por la etiqueta de la API.
> Este pase demostró que esa etiqueta falla en las dos direcciones (`intel/trends.md`, Trend 195).

### Receta 1 — **Chequeo automático de plan dentro del TPS que el cliente ya tiene licenciado**

**El encargo**: una clínica Varian quiere reducir el tiempo de revisión física de cada plan sin
cambiar de TPS y sin un expediente regulatorio nuevo.

**Cableado concreto:**
1. **`VarianAPIs/PyESAPI`** (101★, **MIT**, `LICENSE` 1.085 B) — lee el plan desde Eclipse por la API
   del fabricante. ⚠️ **Exige plaza de Eclipse licenciada: el código es MIT, el entorno no.**
2. **`LDClark/PlanCheck`** (59★, **MIT**, 1.069 B) — plantilla de reglas de chequeo (métricas DVH,
   errores potenciales). Es el punto de partida, no el producto.
3. **`victorgabr/ApertureComplexity`** (29★, **GPL-3.0**) — métricas de complejidad de apertura del
   MLC. 🔴 **Copyleft fuerte: inclúyase SÓLO si el entregable puede publicarse, o aíslese como proceso
   separado invocado por CLI.** La decisión se toma en la semana uno, no en el mes seis.
4. **`pymedphys`** (374★, **Apache-2.0**) — análisis **gamma** para contrastar dosis planificada contra
   medida. Sustituye al componente que yo había presupuestado escribir (`41-P5` falló: ya existe).

**Qué evidencia produce**: un registro por plan con versión de regla, métricas evaluadas, umbral
aplicado y anulación humana. 📌 **En North America eso encaja directamente con la lógica del PCCP del
510(k) de GE (2026-06-04): el PCCP pre-aprueba el PROCEDIMIENTO de actualización del modelo, así que
el artefacto que vale es el registro de cambios, no el modelo.**
🔴 **Lo que NO se promete:** facturación separada. **A 2026 no existe código CPT ni HCPCS para
auto-contorneo con IA** ⇒ el caso de negocio es **hora de físico liberada**, no ingreso nuevo.

### Receta 2 — **Stack 100 % del cliente, sin atadura de proveedor** (investigación, docencia, país sin parque Varian)

**`e0404/matRad`** (298★, **BSD-3**, push 2026-12-16) como motor de dosis multimodalidad
→ **`e0404/pyRadPlan`** (60★, **BSD-3**, DKFZ) para orquestar en Python
→ **`dicompyler/dicompyler-core`** (162★, **BSD**, 1.506 B) para DVH/RTSTRUCT/RTDOSE
→ **`dobrienphd/ParticleZoo`** (6★, **MIT**) si hace falta espacio de fases Monte Carlo.

🥇 **Los cuatro son permisivos y tres de los cuatro tuvieron push en las dos últimas semanas.** Es el
único camino del plano en el que **el cliente es dueño del stack entero**.
🔴 **NO uses `PortPy`** (205★) por mucho que lo cite la literatura de optimización: **Apache-2.0 +
Commons Clause**, que retira el derecho a vender **incluyendo servicios de consultoría**. ✅ **Usa su
hermano `PortPy-Project/ECHO-VMAT`** (26★, **Apache-2.0 puro**, 11.357 B) para planificación VMAT
automatizada: mismo grupo, misma línea de investigación, licencia incorporable.

### Receta 3 — **Recuperar horas de acelerador en un parque con déficit** (encuadre LATAM / APAC)

**El encargo real de las regiones con déficit no es un modelo mejor: es capacidad por turno.** Brasil
tiene ~250 aceleradores con un déficit del 20–30 %; México 1,19 equipos/millón frente a 3,5 (OCDE).
**Cada hora de linac recuperada vale más que una máquina que no está presupuestada.**

1. **`cutright/IMRT-QA-Data-Miner`** (13★, **MIT**) — extrae resultados de QA de IMRT de un directorio.
2. **`cutright/DVH-Analytics`** (85★, **BSD**) — agrega DVH de toda la clínica en una base de datos.
3. **`alanphys/LinaQA`** (45★) y **`jfcabana/omg_dosimetry`** (10★, **MIT**) — QA de máquina y
   dosimetría de película. 🔴 **`LinaQA` NO tiene fichero de licencia: cítese como prueba de demanda,
   NO se incorpore.**
4. **`mghro/rad-collision`** (38★, GPL-3.0) — detección de colisiones antes de llevar al paciente a la
   sala: cada colisión detectada en planificación es una sesión que no se pierde.

📌 **Lo que esta receta compra en una propuesta LATAM: el argumento no es cumplimiento —`G41-4` dice
que no hay norma de IA que cumplir en la región— es throughput medible sobre el parque instalado.**

### Receta 4 — **El normalizador de licencia, PUBLICADO COMO CÓDIGO** (cierra `G40-8`)

`c40` declaró el hash `fe2a9817987f` irreproducible desde su descripción en prosa. **Lo es desde la
prosa; no lo es desde el código.** Aquí está el código, y recupera el hash heredado en **11 de 12**
ficheros MIT de este plano, colapsando un rango bruto de **1.065–1.085 B** a **1.020 B exactos**:

```python
import unicodedata, hashlib, re

def mit_constant(raw: bytes):
    """Devuelve (bytes_normalizados, sha256[:12]) de un fichero de licencia MIT."""
    t = raw.decode('utf-8', 'replace')
    t = unicodedata.normalize('NFKC', t)
    for a, b in (('‘', "'"), ('’', "'"),
                 ('“', '"'), ('”', '"'), ('﻿', '')):
        t = t.replace(a, b)
    out = []
    for ln in t.splitlines():
        s = ln.strip()
        if re.fullmatch(r'(?i)(the\s+)?mit\s+license(\s*\(mit\))?\.?', s):
            continue                       # título, AMBAS grafías
        if re.match(r'(?i)^copyright\s*(\(c\)|©)', s):
            continue                       # línea de copyright
        out.append(s)
    words = ' '.join(' '.join(out).split())   # corte por PALABRAS, no por líneas
    b = words.encode('utf-8')
    return len(b), hashlib.sha256(b).hexdigest()[:12]
```

**Resultado sobre este plano:** `SlicerRT`, `PyESAPI`, `ESAPIX`, `PlanCheck`, `ParticleZoo`,
`DICOM_TPS_Harmonizer`, `IMRT-QA-Data-Miner`, `RayBay`, `omg_dosimetry`, `VarianESAPI-EQD2Converter`
y `3Dpix2pix-for-prostate-brachytherapy` → **1.020 B / `fe2a9817987f`, los once.**
🥇 **La única divergencia tiene nombre y es de UN byte: `microsoft/InnerEye-DICOM-RT` → 1.019 B /
`380f9badaaa5`, y el diff es `SOFTWARE.` → `SOFTWARE`. Microsoft quita el punto final.**

🔴 **Quien ejecute esto debe publicar SU hash junto a SU código**: el BYTE (1.020) es la constante
transportable; **el hash sólo vale con el normalizador al lado** — que es exactamente la lección que
`G40-8` intentó enseñar y que sólo se puede cumplir publicando el código.

### Receta 5 — **La puerta de existencia que NO fabrica negativos falsos** (arreglo de `G41-9`)

🔴 **`curl -s URL -o fichero` escribe el cuerpo `404: Not Found` (14 bytes) en el fichero** y un `grep`
sobre él devuelve el mismo cero que un documento que dice que no. **Me fabricó dos negativos falsos en
este pase.** La forma correcta, con la regla 5 del guardia incorporada:

```bash
# existencia del repo: git ls-remote, NUNCA curl -sI (prohibido como puerta en esta flota)
git ls-remote --exit-code "https://github.com/$SLUG" HEAD >/dev/null 2>&1 || echo "NO EXISTE"

# README: probar TODAS las grafías; -f hace que 404 sea un FALLO, no un fichero de 14 B
for f in README.md README.MD README.rst README.txt README.markdown Readme.md readme.md; do
  curl -fsS -o /tmp/readme "https://raw.githubusercontent.com/$SLUG/HEAD/$f" 2>/dev/null && break
done
```

📌 **`pymedphys` es el caso que lo prueba: `README.md` → 404, `README.rst` → 13.821 B con `gamma`
nueve veces.** Sin estas dos líneas, `41-P5` se habría publicado CIERTA sobre un stub inexistente, y
la KB habría prometido construir algo que ya existe con 374★ y licencia Apache-2.0.

---

## Pase `c42` (2026-12-16) — recetas del plano **ANESTESIA / CUIDADO PERIOPERATORIO**

### P130 — 🥇🥇🥇 **El acta anestésica abierta: adoptar el dispositivo, construir el registro** (todas las regiones)

**Por qué entra como receta:** es el único punto del plano donde el sustrato permisivo, mantenido y
grande existe **y** el hueco de arriba está desocupado. `42-P5` falló porque Dräger ya publicó la capa
de dispositivo; `42-P6` aguantó porque nadie publicó el acta.

**Piezas, todas verificadas en este pase:**

| capa | pieza | licencia | ★ | push |
|---|---|---|---|---|
| dispositivo (hablar con la máquina) | [`Draegerwerk/sdc11073`](https://github.com/Draegerwerk/sdc11073) | **MIT** | 58 | 2026-12-11 |
| dispositivo embebido | [`Draegerwerk/microSDC`](https://github.com/Draegerwerk/microSDC) | **BSD-3-Clause** | 8 | 2026-09-18 |
| conformidad del dispositivo | [`Draegerwerk/SDCcc`](https://github.com/Draegerwerk/SDCcc) | NOASSERTION | 14 | 2025-06-18 |
| perfil de uso real | [`IHE/DEV.SDPi`](https://github.com/IHE/DEV.SDPi) | NONE | 17 | 2026-12-14 |
| **esquema del acta** | [`HL7/intraproc-anesthesia`](https://github.com/HL7/intraproc-anesthesia) | NOASSERTION | 2 | 2025-12-11 |
| persistencia FHIR | [`medplum/medplum`](https://github.com/medplum/medplum) | **Apache-2.0** | 2.870 | 2026-12-16 |
| servidor/cliente FHIR | [`hapifhir/hapi-fhir`](https://github.com/hapifhir/hapi-fhir) | **Apache-2.0** | 2.468 | 2026-12-16 |

**Cableado:**

1. `sdc11073` como **consumidor SDC** se suscribe a las métricas del monitor y de la máquina
   (etCO₂, gases, presiones, alarmas). **No se escribe driver: la norma la implementa el fabricante.**
2. `SDCcc` se usa **una sola vez, al principio**, para certificar que el dispositivo del cliente
   responde como dice la norma. **Es el paso que evita el mes seis de depuración**, y es el que casi
   nadie ejecuta.
3. El perfil [`IHE/DEV.SDPi`](https://github.com/IHE/DEV.SDPi) decide **qué subconjunto** de SDC se usa
   de verdad; la norma sola es demasiado grande para un encargo.
4. La IG `HL7/intraproc-anesthesia` da el **esquema del acta intraprocedimiento**. Se materializa como
   perfiles FHIR en `medplum` (Apache-2.0) o `hapi-fhir` (Apache-2.0).
5. El entregable es el **acta firmada y auditable**, no el flujo de datos.

🔴 **Las dos advertencias que van en la primera página, no en el anexo:**
(a) **`sdc11073` es «for testing purposes and demonstration» según su propia descripción** — es sustrato
legítimo y mantenido, **pero no es un producto certificado**: el QMS de dispositivo médico lo pone el
cliente, no el repo. (b) **El `pushed_at` no basta**: `surgitaix/sdclib` marca push 2026-10-27 y su
README dice «no longer maintained» y «not suitable for medical devices» (`Trend 205`).
**Toda pieza de esta receta se re-verifica leyendo el README, no la fecha.**

### P131 — 🥇🥇 **El simulador perioperatorio como caso de entrada: tres piezas permisivas, todas con push de diciembre de 2026**

**Por qué entra como receta:** `42-P2` midió que el brazo MODELO/SIMULADOR es el 27,6 % de la masa del
plano, **y es donde está casi todo lo permisivo y vivo que no es de Dräger.** Es un encargo de
formación —sin paciente, sin dispositivo clase II, sin QMS— que entrega valor en semanas.

**Piezas:**

| pieza | licencia | ★ | push | qué aporta |
|---|---|---|---|---|
| [`fedebarra/open-vent-sim`](https://github.com/fedebarra/open-vent-sim) | **MIT** (1.119 B → 1.020 B) | 10 | 2026-12-11 | Simulador de **ventilación mecánica y máquina de anestesia** en TypeScript, corre en navegador |
| [`Capno-Labs/capno-core`](https://github.com/Capno-Labs/capno-core) | **Apache-2.0** | 3 | 2026-12-14 | **Monitor de paciente controlado por el docente** + motor de escenarios |
| [`stuthedew/open-anesthesia-sim`](https://github.com/stuthedew/open-anesthesia-sim) | **Apache-2.0** | 3 | 2026-12-15 | Captación y distribución de **anestésico inhalado**, determinista |
| [`vitaldb/tivatci`](https://github.com/vitaldb/tivatci) | **MIT** (1.071 B → 1.020 B) | 2 | 2025-04-24 | **PK/PD y TCI** — modelo de Schnider para propofol, `pip install tivatci` |

**Cableado:**

1. `tivatci` calcula la **farmacocinética** (Schnider para propofol, masa magra corporal) y produce la
   curva de concentración objetivo.
2. `stuthedew/open-anesthesia-sim` cubre el **inhalado**, que `tivatci` no cubre — los dos juntos dan
   el eje intravenoso y el inhalatorio, que es lo que un caso real mezcla.
3. `capno-core` pinta el **monitor** y deja al docente inyectar el escenario (desaturación, fuga de
   circuito, despertar intraoperatorio).
4. `open-vent-sim` aporta la **máquina** y corre en navegador ⇒ **cero instalación en el aula**, que es
   lo que decide si una escuela lo adopta.

🔴 **Lo que esta receta NO es: no es un dispositivo, no toca paciente y no necesita marcado CE ni
510(k).** Decirlo por delante es lo que la hace vendible en EMEA, donde el cuello de botella son los
organismos notificados (33.175 solicitudes contra 17.549 certificados, 18.ª Encuesta de la Comisión,
marzo de 2026).

### P132 — 🔧 **Receta de instrumento: el normalizador de licencia, CORREGIDO** (todas las regiones)

**Por qué entra:** `P129` publicó el normalizador como código, y este pase encontró que **tiene un
fallo dependiente del AJUSTE DE LÍNEA** — justo lo que el normalizador existe para neutralizar.

```python
# normalizador canonico de fichero de licencia  (receta c37+c38+c40, CORREGIDA en c42)
# uso: python3 -I norm.py <directorio_con_ficheros_LICENSE>
import sys, os, re, unicodedata, hashlib
d = sys.argv[1]; res = {}
for fn in sorted(os.listdir(d)):
    t = open(os.path.join(d, fn), encoding='utf-8', errors='replace').read()
    t = unicodedata.normalize('NFKC', t)
    for a, b in [('‘', "'"), ('’', "'"), ('“', '"'), ('”', '"')]:
        t = t.replace(a, b)
    t = re.sub(r'(?im)^\s*(the\s+)?mit\s+license(\s*\(mit\))?\s*$', '', t)   # titulo, ambas grafias
    # CORRECCION c42: anclar a una NOTA de copyright real (con año), no a cualquier linea
    # que empiece por "copyright". El regex viejo  ^\s*copyright\b.*$  BORRA la linea
    # "COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES..." cuando el ajuste de texto
    # la deja al principio de linea  =>  941 B en vez de 1020 B, un falso negativo.
    t = re.sub(r'(?im)^\s*copyright\s*(\(c\)|©)?\s*\d{4}.*$', '', t)
    norm = ' '.join(t.split())                                               # corte de PALABRAS
    b = norm.encode('utf-8')
    res.setdefault((len(b), hashlib.md5(b).hexdigest()[:12]), []).append(fn)
for k, v in sorted(res.items(), key=lambda x: -len(x[1])):
    print(f"{k[0]} B / {k[1]} -> {len(v)} fichero(s)")
```

**Resultado medido en este plano:** con el regex viejo **1.020 B / `b854c0b41057` en 12 de 13**
(`timd/Propofol` → 941 B). **Con la corrección: 13 de 13**, desde un rango bruto de **1.064–1.119 B**.

📌 **Lo que compra en una propuesta:** decidir en minutos si N repos declaran la MISMA licencia o N
variantes con el mismo nombre. 🔴 **Y lo que este pase añade: una discrepancia del normalizador NO es
una anomalía del repo hasta que se diagnostica.** El caso `timd/Propofol` iba camino de publicarse como
«fichero MIT con la cláusula de responsabilidad truncada» —un hallazgo legal grave y FALSO— y lo salvó
imprimir **qué líneas borraba el regex** en vez de confiar en el total.
🔴 **Quien la ejecute debe publicar SU hash junto a SU código: el byte es la constante transportable
(1.020 B en cuatro industrias); el hash sólo vale con el normalizador al lado.**

### P133 — 🔧 **Receta de censo: la familia ARTEFACTO/FORMATO no es opcional**

**Por qué entra:** en este pase, **diez consultas clínicas encontraron 1 de los 11 repos de
infraestructura del plano** (`Trend 204`). Los otros diez —**215★, el 35,7 % de la masa**— eran
invisibles.

**Receta, cuatro familias por plano, siempre las cuatro:**

1. **ESPECIALIDAD** — `anesthesiology`, `radiotherapy`, `nephrology`…
2. **ÓRGANO / ESTRUCTURA** — `airway`, `kidney`…
3. **PROCEDIMIENTO** — `intubation`, `brachytherapy`, `dialysis`…
4. **ARTEFACTO / FORMATO / NORMA** — `11073`, `SDC`, `DICOM-RT`, `HL7`, `FHIR`, `etCO2`, `DVH`.
   **Aquí vive la infraestructura, y no casa NINGUNA de las tres primeras.**

**Más dos controles que esta KB ya pagó por aprender:**

- **Pareja latina acentuada/lisa** (`42-P9`, 8/8): `cirugía`=0 / `cirugia`=250, `oxígeno`=0 /
  `oxigeno`=132. **Sin la grafía lisa se fabrica una región vacía.**
- **Corpus e índice en pareja** (`c41` aviso (d)): la virginidad en el corpus y la limpieza en el índice
  son medidas independientes. En este plano **convergieron las dos por primera vez**, y por eso se pudo
  censar sin desambiguador.

🔴 **Y la regla 8, que nace aquí: antes de declarar un plano virgen, `grep -n` y clasificar cada hit por
ROL.** En este pase **las 22 apariciones de los tokens de anestesia eran metatexto de la propia KB**
(`Trend 202`) — el plano estaba virgen y el recuento decía que no.

## Pase `c43` (2026-12-16) — recetas del plano de la **FUNCIÓN RESPIRATORIA**

### `P43-1` — 🥇 **Lector de informe de función pulmonar: `openmed` + esquema `pft-ig` + ecuaciones GLI**

**Por qué entra:** el censo demostró que **no hay agente de espirometría reutilizable** (4 activos
on-plane, 1 incorporable) **pero sí hay una capa de NLP clínico permisiva, viva y grande.** La
arquitectura no bifurca un agente de dominio: lo construye sobre sustrato genérico.

```
[PDF/imagen del informe de PFT del laboratorio]
   └─> OCR + extracción
        · drci-foch/OCR_EFR            MIT  (1.020 B verificados)  — OCR de informes de EFR, probado en francés
   └─> des-identificación + NER clínico
        · maziyarpanahi/openmed        Apache-2.0  6.245*  push 2026-12-14  — corre en hardware propio
   └─> normalización a esquema
        · Automate-Medical/pft-ig      SIN LICENCIA — se LEE como especificacion HL7 FHIR, NO se bifurca
   └─> z-score / LLN / % predicho
        · reimplementar GLI-2012 + GLI Global  (ver P43-2: NO se enlaza rspiro)
   └─> interpretacion ATS/ERS
        · tjp7rr/dPFT                  Apache-2.0  — patron de arbol de decision, sin push en 34 meses
```

🔴 **Las dos trampas de licencia de esta receta, medidas y no supuestas:**
1. **`rspiro` es GPL (>= 2)**, no `NONE` como dice la API ⇒ **no se enlaza en un entregable cerrado.**
2. **`SpiroLLM` es CC BY-NC-SA 4.0** ⇒ **no entra en un encargo comercial, por buena que sea su
   validación clínica.** Es el único LLM de espirograma que existe y hay que escribir el sustituto.

### `P43-2` — 🥇🥇 **El entregable barato, y es el único hueco de norma que esta KB ha confirmado a la tercera**

**Qué falta en el mundo:** una librería **permisiva, viva y mantenida** de **ecuaciones de referencia
espirométricas (GLI-2012 / GLI Global / NHANES III)**.

**Prueba de que el hueco existe** (`43-P5`, con la reparación de `Trend 206` aplicada ANTES):

| actor con incentivo a publicar | qué publica |
|---|---|
| **ATS / ERS / GLI** (cuerpo de norma) | 🔴 **nada**: `global lung function initiative` = 2 repos, ambos de una empresa privada |
| **Vyaire · ndd · COSMED · MIR · Vitalograph · THORASYS** | 🔴 **nada**: 0 repos en los 6 canales de marca |
| único permisivo existente | `Automate-Medical/gli2012` + `gli2017`, **MIT, abandonados en noviembre de 2020** |
| único GPL vivo | `thlytras/rspiro` — **copyleft, no enlazable en cerrado** |
| `spiroxml` / `iso 26782` | **0 repos** / **1 repo de 0★ sin licencia** |

**Alcance de semana uno:** portar GLI-2012 + GLI Global (los coeficientes están publicados en la
literatura ATS/ERS) a un paquete Apache-2.0 con tests contra `rspiro` **como ORÁCULO EXTERNO, sin
enlazarlo ni copiar su código** (es GPL: se compara la salida, no se reutiliza la fuente).
🥇 **El argumento clínico que lo vende, y es de 2026:** el paso a ecuaciones **neutras en raza**
reclasifica hasta un **19 %** de fumadores negros a clases GOLD peores (COPDGene) e identifica de **2 a
4 veces** más niños negros con función pulmonar reducida. **Cada laboratorio que migra necesita
RECALCULAR su histórico, y no hay librería permisiva con la que hacerlo.**

### `P43-3` — 🔧 **Receta de censo: ordenar por `pushed_at`, no sólo por ★**

**Por qué entra:** en este plano **3 de 32 repos ≥ 2★ están vivos (10,0 % de la masa) y los 6 activos
permisivos vivos tienen entre 0★ y 1★** ⇒ el suelo de estrellas, heredado como puerta de calidad,
seleccionó lo muerto (`Trend 210`).

```bash
# Censo por FLUJO, no por STOCK. Dos pasadas, no una.
gh api -X GET search/repositories -f q="<token> in:name" -f sort=stars  -f order=desc -f per_page=20
gh api -X GET search/repositories -f q="<token> in:name" -f sort=updated -f order=desc -f per_page=20
# La segunda pasada es la que encuentra el sustrato PERMISIVO y VIVO en planos con cabeza < 100*.
```

🔴 **Control obligatorio antes de aceptar un negativo de regex: el TAMAÑO del README.**

```bash
# Un README de 39 B da el mismo cero que uno que dice que no. NO-MEDIDO != NEGATIVO.
b=$(curl -fsS "https://raw.githubusercontent.com/$repo/$br/README.md" | wc -c)
[ "$b" -lt 200 ] && echo "NO-MEDIDO ($b B): clasificar por NOMBRE y declararlo"
```

### `P43-4` — 🔧 **Guardia de degeneración, regla 10: la familia latina se prueba contra RAÍCES INFORMÁTICAS**

**Por qué entra:** `asma` y `epoc` **pasan la puerta de los diacríticos** (`43-P9`, 9/9) **y son
inutilizables igualmente** (`Trend 211`): `asma ⊂ asmack`/`AsmArm64` (**assembly**) y `epoc ⊂ epoch`
(**la palabra más común del código de ML**) + la diadema EEG **Emotiv EPOC**.

```bash
# Controles PAREADOS para cualquier token clinico latino de 4-6 caracteres.
for t in asma epoc; do
  for stem in "" asm epoch dev src lib; do :; done   # 1) acentuada vs lisa  (instrumento c42)
done
# 2) NUEVO: es el token subcadena de una raiz de programacion?
#    asma -> asm | epoc -> epoch | dato -> data | red -> redis/reduce | cura -> curl/cura(slicer)
# Si lo es, el canal NO se usa sin segundo termino de modalidad, por limpia que sea la grafia.
```

📌 **Y la regla 9 (`c42`: el nombre de fármaco/órgano/enfermedad no es grafía segura) se CONFIRMA en un
segundo plano por dos vías**: el blend `Asthmaphobia` (18★ MIT, cheat de *Phasmophobia*) y el término
técnico interdisciplinar `peak flow` (cabeza = **hidrología**). **Ambos se eliminan con un segundo
término de modalidad** (`asthma spirometry`, `peak expiratory flow`), que es el arreglo barato.

### `P43-5` — 🔧 **Censo de fabricante: leer los DUEÑOS antes de contar la marca**

**Por qué entra:** `vitalograph` devuelve 5 repos y **4 son el mismo ejercicio de selección de personal,
de 4 dueños distintos, todos 0★** (undécima especie de contaminante).

**Firma de la especie, barata de comprobar:** *N repos de nombre casi idéntico · dueños distintos ·
0★ · ventana de pocos años.* ⇒ **Un censo que cuenta marcas sin mirar los dueños sobrevalora
sistemáticamente al fabricante que RECLUTA INGENIEROS.**

🥇 **Y el corolario que sí es de mercado: el código de dispositivo aparece alrededor del aparato que un
particular PUEDE COMPRAR.** Contec (Qinhuangdao, gama baja) tiene **3 repos vivos** —`sp10-spirometer-sdk`,
`contec-spirometer-ios-app`, `Spirometer_Contec_SP80B` (push 2026-12-12)— y los seis fabricantes premium
tienen **cero**. **Para un piloto de captura de señal, el banco de pruebas es un Contec, no un COSMED.**

---

## Pase 2026-12-16 (c44) — recetas del plano de la **DEGLUCIÓN**, y el marcador del sobre `c44`

### `P44-1` — 🥇🥇 El módulo IDDSI sobre un EHR de larga estancia (LATAM primero, y por una razón, no por cuota)

**Por qué entra:** es la única combinación **viva + permisiva + desplegable** que el censo encontró, y la
pieza base está **documentada como brasileña dentro del repo**, no inferida.

**Piezas, todas verificadas por bytes en este pase:**
1. **Base:** [`claudiumio/geronticare`](https://github.com/claudiumio/geronticare) — **MIT** (1.070 B), 4★,
   push 2026-11-19. EHR geriátrico para **ILPIs**, con `README.pt-BR.md`.
2. **Vocabulario de textura:** los **niveles 0–7 de IDDSI** como tabla de referencia propia (la norma es
   del *IDDSI framework*; **no se vendoriza texto normativo** — ver `P44-3`).
3. **Dato de alimento:** [`openfoodfacts/smooth-app`](https://github.com/openfoodfacts/smooth-app)
   (**Apache-2.0**, 1.479★) como cliente, o la API de
   [`openfoodfacts-server`](https://github.com/openfoodfacts/openfoodfacts-server) (**AGPL-3.0**) **consumida
   por red, nunca enlazada**, para resolver el producto del plato.
4. **Cribado a pie de cama:** cuestionario **EAT-10** como formulario, con la puntuación guardada como
   observación — es el etiquetado que ya usa [`JNRLEE/MicForDysphagia`](https://github.com/JNRLEE/MicForDysphagia).
5. **Explicación al paciente/cuidador:**
   [`JNRLEE/swallowing-anatomy-viewer`](https://github.com/JNRLEE/swallowing-anatomy-viewer) (Three.js)
   — 🔴 **sin licencia: se usa como REFERENCIA DE DISEÑO, no se copia código.**

**Cableado:** `geronticare` guarda el nivel IDDSI prescrito como atributo del plan de cuidado del
residente → el pedido de cocina se valida contra ese nivel → el producto se resuelve por API de Open Food
Facts → el EAT-10 periódico dispara reevaluación. **La IA entra sólo en la reevaluación, nunca en la
prescripción del nivel** (motivo en `P44-2`).

🔴 **Comprobación jurídica de la semana uno, no del mes seis:** `geronticare` MIT y `smooth-app` Apache se
incorporan; **`openfoodfacts-server` es AGPL y `CareLibre` también** ⇒ si el despliegue es SaaS, esos dos
se consumen por red o se publica el fork. **`openemr` es GPL-3.0 y `openmrs-core` es MPL-2.0 por bytes**
(la API decía `NOASSERTION`), **y MPL es copyleft POR FICHERO** ⇒ si el cliente ya tiene OpenMRS, el
módulo propietario es viable; si tiene OpenEMR, no de la misma manera.

### `P44-2` — 🥇🥇🥇 Vender el HALLAZGO NEGATIVO: la abstención calibrada como producto

**Por qué entra:** todo cliente de este plano pide lo mismo —*«sácame el nivel IDDSI de una foto del
plato»*— y **existe la medición publicada de que hoy no se puede**, con n y κ.

**Pieza:** [`rayc0/iddsi-open`](https://github.com/rayc0/iddsi-open) — **Apache-2.0** (10.374 B).
**Lo que SÍ se incorpora:** la **abstención calibrada** (devuelve *«unclear — perform physical test»* y
nunca un veredicto) y el **grader de flow-test**.
**Lo que NO existe y no se puede pedir:** los pesos y el dataset, **retenidos a propósito por el autor**.

**Los tres números que se llevan a la reunión:**
- **33 %** de infraclasificación peligrosa (predecir textura MÁS SEGURA que la real) ⇒ el modo de fallo
  es el que mata, literalmente: aspiración.
- **κ = 0,1062** sin ponderar / **0,2766** ponderada cuadrática, acuerdo **31,0 %** sobre **n = 575**
  entre los dos jueces VLM que generaron las etiquetas ⇒ **el patrón de medida es ruido**.
- **2 de 587** eventos del dataset serían redistribuibles limpiamente ⇒ **el cuello de botella es de
  LICENCIA DE IMAGEN, no de modelo.**

**La arquitectura que esto dicta:** el sistema **propone** y **se abstiene**; el nivel IDDSI lo **firma un
profesional**; el *flow test* físico sigue siendo la autoridad. **Eso es vendible hoy. Un clasificador
autónomo no lo es, y ahora hay cifra para decirlo sin discutir.**

### `P44-3` — ⛔ Antirreceta: las dos formas de heredar un problema jurídico en este plano

1. **No empaquetar [`cerr/CT_SwallowingAndChewing_DeepLabV3`](https://github.com/cerr/CT_SwallowingAndChewing_DeepLabV3).**
   Es el modelo clínicamente más serio del censo (maseteros, pterigoideos, laringe, constrictor faríngeo
   en CT) y **no tiene fichero de licencia**; su README declara «GNU-GPL» **más «No Clinical Use», «No
   Commercial Use» y «Dual Licensing»**. **Prohíbe exactamente los dos usos del encargo.** Se cita en la
   bibliografía; no entra en el repositorio.
2. **No vendorizar el texto del marco IDDSI ni los descriptores de nivel.** Es el mismo error que `c37`
   documentó con los descriptores de la ADA en dental (`Trend 174`): **el framework es de su organismo**.
   Se implementa la LÓGICA de niveles y se referencia la norma; **no se copia la tabla**.
3. **No leer «sin fichero de licencia» como «sin condiciones».** Regla nueva de este pase (`Trend 218`).

### `P44-4` — 🔧 Receta de censo, con dos correcciones a instrumentos que esta KB llevaba 27 pases usando

```bash
# 1) in:name NO acota al nombre del repo: acota a owner/repo. Control obligatorio:
gh api -X GET search/repositories -f q="repo:OWNER/REPO TOKEN in:name" --jq '.total_count'
#    si da 1 y el nombre del repo no contiene TOKEN, el match es POR HANDLE.
# 2) Cuantificar el suelo de handle antes de fiarse de cualquier total_count:
#    bajar los 30 primeros y contar los que NO llevan el token en la mitad derecha de full_name.
# 3) Antes de escribir "sin licencia", LEER el README: la licencia puede estar en prosa, con riders.
```

**🔴 TERCERA APARICIÓN DEL MISMO ERROR DENTRO DEL PROPIO INSTRUMENTO, en el auditor de higiene.** El
auditor de tablas de este pase marcó 2 filas vacías y 1 cabecera-como-dato. **Las tres eran FALSOS
POSITIVOS SUYOS:** las «filas vacías» eran las barras verticales de un **diagrama ASCII dentro de un
bloque de código cercado**, y la «cabecera-como-dato» era una **tabla TRANSPUESTA** cuya primera columna
lleva etiquetas de fila (`| Licencia | … |`), que es correcto. **Se corrigió el AUDITOR, no el contenido:**
(a) saltar bloques cercados por ```` ``` ````, (b) marcar cabecera-como-dato **sólo si TODAS las celdas son
etiquetas genéricas**, no sólo la primera. **Resultado limpio sobre la KB entera: 4.246 filas de datos,
712 separadores, 0 filas vacías, 0 cabeceras-como-dato.** 📌 **Junto con `Trend 222` (el regex del
predicado) y `44-P7` (26 pases midiendo acrónimos sobre cadenas), son TRES instrumentos propios que
cometían en 2026-12-16 el mismo error que esta KB lleva 44 pases cazando en el índice de GitHub. El sitio
menos auditado de esta KB no es el dato: es el medidor.**

**Medido hoy:** suelo de handle **40,7 %** de la masa de ★ en `swallow`, **1,6 %** en `aspiration`,
**0,0 %** en `dysphagia`, `hearing`, `audiogram` y `dental`. **Lo que predice el suelo no es la LONGITUD
del token sino si la palabra es adoptable como NOMBRE de persona u organización** — y `Swallowing/AHI`
prueba que hasta un término clínico puede serlo.

### Marcador del sobre `c44` — **se publica entero, aciertos y fallos**

| id | veredicto | medición |
|---|---|---|
| `44-P1` | ✅ **ACIERTA** | **81,3 %** sin fichero de licencia (100/123), **14 de 14 confirmados POR BYTES** en dos ramas y seis nombres; masa ★ permisiva **13,6 % < 25 %**. Umbral sellado: ≥ 60 % y < 25 % |
| `44-P2` | 🔴 **FALLA, y falla DOS VECES** | **(a) Por la letra:** el regex sellado dio 2 aciertos, **los dos falsos positivos de la palabra corriente «Challenge»**. **(b) Por el fondo:** el dataset **NO está cerrado** — 3 repos sobre ficheros públicos **NHIS 2022/2025**, que el regex no vio porque sellé `nhanes` y no `nhis`. ⇒ **El encargo de desconfundido que dejó `c43` queda SIN CUMPLIR, y se dice** (`Trend 220`, `Trend 222`) |
| `44-P3` | ⚠️ **ACIERTA POR LA LETRA, Y LA LETRA ES EL PROBLEMA** | 0 repos cumplen permisivo ∧ push ≤ 12 m ∧ **≥ 2★**. Pero `rayc0/iddsi-open` **cumple los dos primeros y tiene 0★** ⇒ **el suelo de ★ escondió el activo más importante del plano. SEGUNDO pase consecutivo en que el suelo de estrellas es un FILTRO DE MUERTE** (`c43` lo tituló; aquí se replica fuera de muestra) |
| `44-P4` | 🔴 **FALLA** | La especie sellada (sustantivo abstracto de superación) **está presente** —3 de 10: capa moral de ACE, preparación de entrevistas, cartas de presentación— **pero NO domina**: el 91 % de la masa de ★ de la cabeza es **`prom3theu5/aspirational-manifests` (909★), que es .NET *Aspire*, especie MARCA, ya censada.** Y había **1 on-plane** (`cduvallet/aspiration-analysis-public`, microbioma aerodigestivo), así que el conjunto «0 on-plane» falla también. 📌 **Lección que corrige el arreglo de `financial` 40: sellar la especie y dejar el ejemplar en blanco NO resuelve nada, porque el fallo nunca fue nombrar el ejemplar — fue predecir la DOMINANCIA. Hay que sellar la especie como PRESENTE (≥ 1 en los 10 primeros), no como dominante: quién domina un canal contaminado lo decide el mayor producto de software ajeno que comparta la cadena, y eso no es predecible desde el lado clínico.** |
| `44-P5` | ✅ **ACIERTA** (como NO-MEDIDO, que era el sello) | `deglutição` = 0 **y** `degluticao` = 0 ⇒ **sin control positivo**; `disfagia` (9 hits) **no tiene variante acentuada**. **El instrumento de diacríticos no es medible en este plano y se publica así, en vez de cobrarse el 0 como confirmación** |
| `44-P6` | ✅ **ACIERTA fuera de muestra** | `aspiration` **4/30, 1,6 %** de ★ (> 0) · `deglutition` **0/3, 0 %**. ⚠️ **Refinamiento honesto: predice presencia, no magnitud** |
| `44-P7` | 🔴 **FALLA, y es el fallo más instructivo del pase** | Sellé que la racha del acrónimo se rompía porque la cabeza de `iddsi in:name` es **6/6 on-plane por nombre y descripción**. **Leí los README después: la cabeza, `JoTsav/IDDSI` (MIT, 1★), es un «IDDSI **Authentication Microservice**» de Spring Boot — registro de usuario, verificación por email y login.** No implementa IDDSI en absoluto. ⇒ **La racha NO se rompe: el pase 27 cae como los 26 anteriores.** 📌 **Y el instrumento más viejo de esta KB queda corregido: la limpieza de un acrónimo se juzga por el CONTENIDO del README, no por nombre+descripción. 26 pases de «contaminación de acrónimo» se puntuaron sobre cadenas.** |
| `44-P8` | ⚠️ **ACIERTA, DÉBIL, y la debilidad se declara** | 3 de los 6 primeros de `iddsi in:name` comparten cohorte documentado (`Njabulo111/IDDSI` descrito «TeamI», `Njabulo111/IDDSI-APP`, org `TeamI2025/IDDSI-APP`), **todos a 0★**, y el README dice *«IDDSI APP FOR THIRD YEAR 2025 BENG ELECTRICAL AND ELECTRONIC ENGINEERING»* sobre plantilla Flutter por defecto. 🔴 **Pero son sólo DOS dueños distintos, no tres: el predicado contaba repos y debió contar dueños** |
| `44-P9` | ✅ **ACIERTA** | 4 bloques regionales escritos en `intel/market.md`, con hueco DECLARADO donde no hubo hallazgo |
| `44-P10` | ✅ **ACIERTA, 7/7** | Los **7** ficheros MIT recuperados del plano colapsan a **1.020 B / `b854c0b41057`** con el normalizador commiteado, desde un rango bruto de **1.063–1.077 B**. **Denominador declarado: 7 recuperados, no inflado a 10.** Quinta industria en que el byte 1.020 aguanta |
| `44-P11` | ✅ **ACIERTA** | `gh api users/JoTsav` ⇒ **HTTP 403**, *«sessions are bound to their configured repositories»*. **Octavo pase.** Toda ubicación regional de este pase se apoya en afiliación documentada DENTRO del repo |
| `44-P12` | ✅ **ACIERTA** | `ali-fadoo/DysphagiaSense`, push **2026-03-23**: *«screening tool only… it is not a medical device, does not constitute a diagnosis, and has not been clinically validated»*. Tercera réplica de `Trend 205` |
| `44-P13` | ✅ **ACIERTA** | `audiogram in:name` = **303** hoy frente a **304** medido por `c39`. **Los recuentos no son monótonos** (`Trend 221`) |

**Marcador: 8 aciertos (2 con reserva declarada), 3 fallos publicados, 1 no-medido declarado como tal, 1 acierto-por-la-letra que se publica como problema del predicado.**
🔴 **Los tres fallos (`44-P2`, `44-P4`, `44-P7`) valen más que los ocho aciertos, porque los tres corrigen
instrumentos HEREDADOS en vez de añadir datos: el regex propio contaminado, el arreglo de la especie que
arreglaba la mitad equivocada, y 26 pases de limpieza de acrónimos medida sobre cadenas en vez de sobre
contenido.**

### Deuda pre-registrada para `c45`

- 🔴 **El desconfundido sigue pendiente.** Hace falta un plano de **permiso ANCHO + dataset CERRADO + MASA
  GRANDE**. Candidatos del escáner con virginidad comprobada hoy: `wound care`(1 hit), `podiatr`(1),
  `prosthet`(0), `histopath`(1). **`c45` debe GREPEARLO ANTES DE CREÉRSELO** — este pase pagó esa factura
  dos veces (dental y audiología, las dos ya censadas).
- 🔧 **Sellar la especie como PRESENTE, no como DOMINANTE** (`44-P4`).
- 🔧 **Juzgar limpieza de acrónimo por README, no por nombre+descripción** (`44-P7`).
- 🔧 **Aplicar la disciplina ortográfica a los PREDICADOS propios, no sólo a las consultas** (`44-P2`).
- 🔧 **Censar por `sort=updated` además de `sort=stars`** — deuda que `c43` dejó y que este pase cobró a
  medias: el activo del plano tiene **0★** y no habría aparecido nunca por estrellas.

## Pase 2026-12-18 (`c45`) — recetas del plano de la **HERIDA CRÓNICA**

Convención de esta KB: `P<pase>-<n>`. Todas las piezas citadas están **verificadas hoy** (licencia,
`default_branch` y `pushed_at` por `gh api search/repositories`; existencia por `curl` sobre `raw`).

### `P45-1` — **El estadificador que falta, escrito en el campo que ya existe** (el patrón vendible del pase)

**Hueco que cubre:** hay modelos que segmentan y miden, y **ninguno que asigne estadio NPIAP I-IV /
*unstageable* / DTI** — que es el acto que la norma regula y del que depende el reembolso. **Y el campo
normalizado ya está definido.**

**Cableado, pieza por pieza:**
1. **Segmentación** — [`subbareddy248/WSNET`](https://github.com/subbareddy248/WSNET) (**MIT**, push
   2025-11-26) o [`seihyoung/dfuc2024`](https://github.com/seihyoung/dfuc2024) (**Apache-2.0**) si el caso
   es pie diabético. **Las dos permisivas: son las únicas dos opciones adoptables del plano.**
2. **Incertidumbre calibrada** — envolver la salida con
   [`anumfatima427/cp-under-imbalance`](https://github.com/anumfatima427/cp-under-imbalance) (**predicción
   conforme bajo desbalanceo**, sobre DFUC2021). ⚠️ **Sin licencia ⇒ se usa como MÉTODO (el paper), no se
   forkea el código.** Da conjuntos de predicción con cobertura garantizada, que es lo que permite decir
   *«estadio 3 o 4»* en vez de un número falso.
3. **Capa de juicio** — **ESTO HAY QUE ESCRIBIRLO**: reglas NPIAP sobre la máscara + profundidad declarada.
   Es el entregable propietario del estudio y **el único trozo que no existe open source.**
4. **Escritura normalizada** — emitir a **`HighestPressureUlcerStage`** de
   [`HL7/CDA-ccda`](https://github.com/HL7/CDA-ccda) (`fsh-tank/input/fsh/Entry/HighestPressureUlcerStage.fsh`).
   **Sin esto el resultado no entra en el expediente y el proyecto no se cobra.**
5. **UI** — [`Nirmitee-tech/health-components`](https://github.com/Nirmitee-tech/health-components)
   (**MIT**), componente `WoundCareDoc`.

**Por qué funciona:** las cuatro piezas de alrededor son permisivas o son norma abierta; **lo único que el
cliente paga es el paso 3**, y el paso 4 garantiza que el EMR lo acepte sin integración a medida.
⛔ **NO usar `akabircs/WoundTissue` para entrenar: es CC BY-NC-SA (no comercial), aunque el metadato de
GitHub diga `NOASSERTION`.**

### `P45-2` — **Prevención a pie de cama sin cámara: pose + presión**

**Para:** residencia de mayores y planta, donde fotografiar la herida es invasivo y el permiso de cámara es
el obstáculo real.
1. Base: [`JH-Kxx/Ulcer-Prevention-AI-System`](https://github.com/JH-Kxx/Ulcer-Prevention-AI-System)
   (**MIT**, push 2026-06-11) — YOLO para pose + GCN para corregir keypoints + mapa de presión interpolado
   + alineación pose↔presión.
2. Riesgo basal: **escala de Braden** como *prior* (el canal abierto está muerto —
   `victorfgasparin/bradenScale*`, seis repos, 0★, 2013-2014 — así que **la escala se implementa de la
   norma, no se forkea**).
3. Alerta de reposicionamiento por tiempo en postura; **sin imagen de la lesión, luego sin PHI de imagen.**
4. Registro en el EMR por el mismo campo C-CDA de `P45-1`.

**Por qué este patrón y no uno de visión:** es el único que **evita el dataset cerrado por completo** —
mide postura, no tejido — y por tanto el único desplegable donde el comité de ética bloquea la foto.

### `P45-3` — **Plataforma LATAM: no construir, adoptar REDISUS**

**Para:** engagement en Brasil o Hispanoamérica con vínculo al sistema público.
1. Base: [`pedrotescaro/redisus`](https://github.com/pedrotescaro/redisus) (**Apache-2.0**, push
   2026-07-17) — **la única plataforma vertical completa y permisiva del plano**: backend clínico Python,
   front Next.js, pipeline de IA de imagen, **model card de clasificador de estadio**, y CI Python + CI Web
   + CodeQL + Secret Scanning ya montados.
2. Añadir `P45-1` como capa de juicio encima.
3. Para lepra y enfermedad desatendida:
   [`simatec-uis/CO2Wounds-V2`](https://github.com/simatec-uis/CO2Wounds-V2) (Univ. Industrial de Santander,
   ICIP 2024) — **el único dataset del plano de una enfermedad de la pobreza, y es de la región.**
   ⚠️ **Sin fichero de licencia: pedir permiso por escrito antes de usarlo en producto.**

📌 **Lo que `c45` NO puede recetar y se escribe:** no hay receta de **apósito inteligente** ni de
**teleconsulta de herida**, porque el fabricante de consumible (Smith+Nephew, Mölnlycke, Coloplast,
Convatec — los cuatro censados) **no publica SDK, formato ni integración abierta.** Segunda réplica del
patrón de `c44` con las espesantes de la disfagia: **quien vende el consumible nunca publica el software
que lo prescribiría.**

---

## Pase 2026-12-19 (`c46`) — recetas del plano de la **INCONTINENCIA**

> **Advertencia de plano, antes de la primera receta:** aquí **no hay capa agéntica que componer**
> (`incontinence agent`, `continence agent`, `incontinence LLM`, `continence mcp`, `bladder mcp server`
> = **0, 0, 0, 0, 0**, con control positivo y negativo puestos). Las cuatro recetas **construyen** la capa
> que falta sobre substrato verificado; ninguna «integra un agente existente», porque no existe.

### `P46-1` — 🥇 **El agente que rellena la DTR del suministro de continencia** (North America)

**El problema que resuelve:** el suministro absorbente y el dispositivo de continencia se autorizan por
pre-autorización del pagador. Hoy eso lo rellena una persona leyendo un PDF. **Las reglas ya están
publicadas en CQL y nadie las ha cableado a un agente.**

```
[OpenEMR (GPL-3.0, NO forkear) | Medplum (Apache-2.0)]
        ↓ FHIR R4  (Observation + Questionnaire, nunca SQL directo)
[Puntuación del instrumento: mufflyt/urogynScorer  (MIT por bytes, 9 instrumentos, 11 tests, R)]
        ↓ score ICIQ-UI SF / Sandvik como Observation
[Reglas del pagador, LEÍDAS no inventadas:
   HL7-DaVinci/CDS-Library :: CRD-DTR/UrologicalSupplies/R4/files/UrologicalSuppliesPrepopulation-0.1.0.cql
   CMSgov/ECTA             :: Pressure_Reducing_Support/templates/cqls/SupportSurfaceGroup.cql
   mettlesolutions/coverage_determinations (Apache-2.0) :: NCD de nervio sacro y biofeedback]
        ↓ pre-población de la DTR
[Agente: revisa huecos, pide SÓLO lo que falta, deja event log por campo]
        ↓
[Evidencia de auditoría: qué regla, qué versión, qué dato, qué humano aprobó]
```

- **Licencias, por capa:** `urogynScorer` **MIT** (verificado por bytes: 1.020 B / `b854c0b41057`);
  `coverage_determinations` **Apache-2.0**; ⚠️ **`CDS-Library` y `ECTA` NO tienen fichero de licencia** —
  se leen como **especificación** (lo que el pagador pregunta) y se **reimplementa**, no se vendoriza.
- **Lo que produce:** una DTR pre-poblada y trazable. **Eso es lo facturable**; el score clínico, por sí
  solo, no lo es.
- 🔴 **Lo que NO resuelve:** no sustituye la decisión de cobertura. Y `coverage_determinations` **está
  muerto desde 2019**: sus NCD hay que re-verificar contra la fuente vigente antes de usarlas.

### `P46-2` — **El diario miccional que vale como evidencia, sin forkear el EMR**

**El problema:** hay **24 repos** de `bladder diary` y **8** de `voiding diary`; **todos 0-2★, casi todos
sin licencia, ninguno con instrumento normalizado.** Es el artefacto más reinventado del plano.

```
[Captura: PWA offline-first  (patrón de ardea-apps/continence-tracker y amarquet/diario-miccional)]
        ↓
[FHIR Observation recurrente  (frecuencia, volumen, urgencia, escapes, absorbente usado)]
        ↓  agregación por ventana
[Instrumento: ICIQ-UI SF  — ESTRUCTURA del arquetipo openEHR  `openEHR-EHR-OBSERVATION.iciq_ui_short.v0.adl`
                            re-expresada como FHIR Questionnaire   ⛔ CC BY-SA: se copia el MODELO, no el fichero]
        ↓  puntuación
[mufflyt/urogynScorer (MIT)  →  score + severidad de Sandvik]
        ↓
[Agente: detecta patrón nocturno vs. de esfuerzo y redacta el resumen para la consulta]
```

- **Por qué no se forkea OpenEMR:** su única presencia de continencia es **una casilla del formulario de
  revisión por sistemas** (`interface/forms/ros/`). Añadir un diario ahí es modificar el núcleo de un
  **GPL-3.0**. El diario vive fuera y entra por FHIR.
- **Evidencia que produce:** serie temporal + score validado = lo que un ensayo o un pagador aceptan.
  Un diario sin instrumento es un cuaderno.

### `P46-3` — **LATAM: el dinamómetro de bajo coste y la cadena que le falta** (LATAM)

**Lo medido:** LATAM aporta **dos** artefactos reales, los dos de **LAPIS / UniLeão (Ceará, Brasil)** y los
dos a **0★ y sin fichero de licencia**: [`velp`](https://github.com/lapis-unileao/velp) (biofeedback
gamificado de suelo pélvico) y [`dynapelve`](https://github.com/lapis-unileao/dynapelve)
(**dinamómetro perineal de bajo coste, «para democratizar la evaluación de la fuerza»**).

```
[dynapelve  (hardware de bajo coste)]  →  [velp  (biofeedback gamificado)]
        ↓  medida de fuerza perineal, serie por sesión
[FHIR R4 brasileño:  Precisa-Saude/fhir-brasil (Apache-2.0, sandbox local) | Voa-Health/rnds (Apache-2.0, servidor MCP)]
        ↓
[RNDS  (acreditación DATASUS + certificado ICP-Brasil: responsabilidad del integrador)]
        ↓
[Agente de adherencia: el abandono es el modo de fallo del suelo pélvico, no la técnica]
```

- 🔴 **Primer paso real de esta receta, y es administrativo: pedirles que pongan licencia.** Sin fichero de
  licencia, `velp` y `dynapelve` **no son adoptables** por mucho que estén publicados.
  **Acción hacia terceros ⇒ requiere aprobación humana ⇒ declarada y NO tomada en este pase.**
- **Por qué importa igual:** es el **único** punto del plano donde LATAM tiene hardware propio en vez de
  consumir NHANES.

### `P46-4` — **La residencia de mayores: del CAMPO al PROCESO** (APAC / Global)

**Lo medido:** sólo dos plataformas abiertas nombran la continencia, y **ninguna la gestiona**:
`CARE` (MIT) tiene **`bladder_drainage` como campo de la RONDA DIARIA**; OpenEMR tiene la casilla de
anamnesis. El proceso completo sólo existió en `Tobey372/Inkomate` (GPL-3.0, **muerto desde 2022**).

```
[CARE (MIT, Digital Public Good)  →  campo bladder_drainage de la ronda diaria]
        ↓  + lo que falta, añadido COMO MÓDULO (CARE es MIT: se puede)
[Plan de continencia:  horario de micción pautado, producto asignado, talla, coste/día]
        ↓
[Inventario:  rubyforgood/human-essentials (MIT, 602★)  — el almacén YA resuelto]
        ↓
[Agente de turno:  cruza ronda × plan × stock y avisa ANTES del desabastecimiento]
        ↓
[Indicador de calidad:  episodios por residente/semana  →  el dato que ninguna residencia tiene]
```

- **Por qué CARE y no OpenMRS/Bahmni:** son los únicos **0** del censo (`incontinence`/`continence` = 0 en
  OpenMRS core, bahmnicore, Medplum, OpenELIS, Frappe Health, openIMIS). CARE además es **MIT**: el módulo
  no contamina el entregable.
- **Lo que compra:** el **−1 %** del HACRP se juega en `PSI 03` (úlcera por presión estadio III/IV), y la
  incontinencia es su factor de riesgo más directo. **Esta receta es la cara preventiva de `P45-1`.**

### `P46-5` — 🔧 **Receta de instrumento: el normalizador de licencia, TERCERA reparación** (todas las regiones)

**Por qué entra:** `P129` lo publicó como código, `P132` lo corrigió por ajuste de línea, y este pase
encontró **un tercer defecto de formato** — y además **refutó la «reparación» que `c45` publicó para la
flota entera**.

```python
# el defecto, en una linea:
TITLE_C42 = r'(?im)^\s*(the\s+)?mit\s+license(\s*\(mit\))?\s*$'      # no casa "# MIT License"
TITLE_C46 = r'(?im)^\s*#{0,6}\s*(the\s+)?mit\s+license(\s*\(mit\))?\s*$'   # <- reparacion c46
```

**Medido sobre 7 ficheros MIT recuperados por bytes (bruto 1.065-1.105 B):** `c42` ⇒ **6 de 7**;
`c42`+reparación ⇒ **7 de 7 a 1.020 B / `b854c0b41057`**. El único fallo se localizó con `difflib`:
**exactamente `'# MIT License'`, 14 B, porque el fichero era `LICENSE.md`.**
🔴 **Y la refutación que viaja con la receta: `1.032 / 7c9b48b52dec`, publicado por `c45` como constante
nueva de la flota, NO SE REPRODUCE; su «modo sin línea Copyright» es un NO-OP byte a byte frente al `c42`.**

**El código completo, con 13 gates y el modo refutado CONSERVADO al lado para que siga siendo demostrable,
vive en [`compose/code/p46-continence/continence.py`](code/p46-continence/continence.py)**
(`python3 -I continence.py --autotest` ⇒ **13 aserciones, 0 fallos**). Todos los gates están detrás de
`if __name__ == "__main__"` (**`3046-R7`**, de `3043-R6` de `financial`): el módulo se importa sin ejecutar
su autotest, que es la tensión que `financial` 43 dejó sin resolver.

### Marcador del sobre `c46` — resumen (el detalle, en `compose/predictions_c46.md` §5)

**6 ACIERTOS / 1 PARTIDA CON DESEMPATE SELLADO / 4 REFUTADAS.** Las cuatro refutaciones valen más:
`46-P2` (no nace especie ⇒ **nació la nº 12**), `46-P3` (el hueco ⇒ **mi suelo de ★ lo fabricó**),
`46-P5` (el absorbedor no publica ⇒ **publica, en CQL**) y `46-P6` (la constante de `c45` ⇒ **regresión**).

### Deuda pre-registrada para `c47`

1. 🥇 **Grepear la nominación EMPEZANDO POR EL PRIMER CANDIDATO** (quinto pase pagando lo mismo).
   **Candidato PRIMERO: adherencia a la medicación** — sin imagen, prevalencia altísima **y SIN estigma**,
   que es lo que separa «falta la imagen» de «el dato es íntimo» (el confundido que `46-P1` declaró).
   **Candidato segundo: deshidratación en mayores.** **Medido hoy: NADA — se nombran sin medir y se dice.**
2. **Nunca un suelo de ★ sin medir antes la MEDIANA del plano** (`3046-R4`).
3. **Clasificar por ROL antes de citar masa**, y buscar al absorbedor **en `search/code`, en CQL**.
4. **Un arreglo no es un arreglo hasta que un gate FALLA sin él** — y si no se distingue de lo que arregla
   sobre su propio corpus, es una regresión que otra industria heredará (`3046-R5`).
5. **`NOASSERTION`: leer los bytes y ENUMERAR el fichero** — cuatro mecanismos, el cuarto benigno
   (`3046-R6`).

---

## Pase 2026-12-19 (`c47`) — recetas del plano de la **ADHERENCIA A LA MEDICACIÓN**

> Numeración continúa desde `P132` (máximo previo de este fichero). Todo repo citado está
> **verificado vivo** (54/54) y su licencia **leída por bytes**, no por la API.
> ⚠️ Donde una receta usa un activo **no adoptable** se dice en la propia receta.

## P133 — Agente de adherencia sobre un EHR ajeno, sin forkear nada y sin tocar PHI de más

**Problema.** El cliente tiene EHR propio y quiere un agente que detecte abandono de tratamiento.

**Montaje concreto.**
1. **Capa de agente:** [`langcare/langcare-mcp-fhir`](https://github.com/langcare/langcare-mcp-fhir)
   (**MIT**, 80★) — servidor **MCP** que ya trae
   `cma/skills/medication-management/medication-adherence/SKILL.md`.
2. **Sustrato:** el FHIR del cliente, o [`medplum/medplum`](https://github.com/medplum/medplum)
   (Apache-2.0) si hay que levantarlo. Recursos: `MedicationRequest` + `MedicationDispense`.
3. **Disparador:** suscripción FHIR sobre `MedicationDispense` — el evento útil es **la dispensación
   que NO ocurrió**, así que el *hook* va sobre el vencimiento del `MedicationRequest`, no sobre el alta.
4. **Vocabulario del porqué:** [`hl7-be/medication`](https://github.com/hl7-be/medication) (**CC0-1.0**),
   `input/fsh/terminology/AdherenceStatusReason.fsh`. **Sin este paso el agente sabe QUE no se tomó y
   no sabe POR QUÉ, que es lo único accionable.**
5. **Cálculo:** [`famutimine/pdcscore`](https://github.com/famutimine/pdcscore) (**MIT**).

**Por qué funciona.** El MCP evita escribir integración; la *skill* ya existe; el vocabulario belga es
CC0 y por tanto se puede incrustar sin fricción legal.

---

## P134 — 🇩🇪 EMEA: empezar por el **documento legislado**, no por el EHR

**Problema.** Encargo alemán de adherencia. El reflejo es integrarse con el EHR; es el camino largo.

**Montaje concreto.**
1. **Leer** el *Bundeseinheitlicher Medikationsplan* con
   [`Utzel-Butzel/bmp-reader`](https://github.com/Utzel-Butzel/bmp-reader) (**MIT**, 1.056 B ⇒ 1.020).
2. **En iOS**, [`mhocquel/swift-medikationsplan`](https://github.com/mhocquel/swift-medikationsplan)
   (**MIT**) para parsear/serializar/transformar.
3. **Escribir** el plan actualizado con
   [`vivivanilla/medikationsplan-generator`](https://github.com/vivivanilla/medikationsplan-generator)
   (Apache-2.0).
4. **Perfilado FHIR**, si hace falta: [`BIH-CEI/MedikationsPlanOnFHIR`](https://github.com/BIH-CEI/MedikationsPlanOnFHIR)
   y [`hl7germany/medikationsplanplusplus`](https://github.com/hl7germany/medikationsplanplusplus).
   ⛔ **Los dos SIN licencia: léanse como especificación, NO se incorporen.**
5. **Agente** encima: el de `P133`.

**Por qué funciona.** El BMP es **obligatorio y portable entre proveedores**: el agente que lo lee
funciona en cualquier consulta alemana sin negociar un solo contrato de integración. **Es el único
cimiento del plano cubierto leer/escribir/serializar íntegramente bajo licencia permisiva (4 de 4).**

---

## P135 — 🇺🇸 North America: el encargo de pagador es **PDC**, y la métrica vale más que el modelo

**Problema.** Un plan Medicare Advantage quiere subir su *Star Rating*.

**Eslabón de pago, verificado este pase.** `PDC` → *Medication Adherence for Diabetes Medications* /
*for Hypertension (RAS antagonists)* / *for Cholesterol (statins)* → **Star Ratings de Part D** →
**Quality Bonus Payment**. **Según se informa** (AJMC, sept. 2026) las tres son de **peso TRIPLE** en
2026. ⚠️ **Y según se informa (Becker's) pasan a peso SIMPLE con ajuste de riesgo en 2027**, cuyas
*Star Ratings* se publicaron el **2026-10-08**. **No se pudo confirmar en documento primario de CMS
(host bloqueado, 27.º pase). SE PUBLICAN LAS DOS CIFRAS Y NINGUNA SE DA POR CIERTA.**

**Montaje concreto.**
1. **Especificación de la medida:** [`CMSgov/qpp-measures-data`](https://github.com/CMSgov/qpp-measures-data)
   (95★, push de ayer). ⛔ **`manifiesto-sin-grant`: `package.json` dice MIT, el árbol NO otorga nada.
   ÚSESE COMO REFERENCIA, NO SE INCORPORE CÓDIGO.** Contiene literalmente
   `Adherence to Antipsychotic Medications For Individuals with Schizophrenia` (NQF 1879, medida 383) y
   `Sleep Apnea: Assessment of Adherence to Positive Airway Pressure Therapy` (medida 279).
2. **Cálculo:** [`famutimine/pdcscore`](https://github.com/famutimine/pdcscore) (**MIT**, 0★) **o**
   [`Usman9744/medication-adherence-dbt`](https://github.com/Usman9744/medication-adherence-dbt)
   (dbt + DuckDB sobre *claims* de farmacia, push **2026-12-18**) ⛔ **sin licencia**.
3. **Si el cliente está en OMOP:** [`OHDSI/DrugAdherence`](https://github.com/OHDSI/DrugAdherence) (Apache-2.0).
4. ⛔ **NO usar [`ddediu/AdhereR`](https://github.com/ddediu/AdhereR)** pese a ser la referencia académica
   (33★): `AdhereR/DESCRIPTION` dice **`License: GPL (>= 2)`**.

**Por qué funciona.** El cliente no necesita un modelo predictivo: necesita **la métrica exacta con la que
le pagan**, reproducible y auditable. **El activo que la calcula tiene 0★ — véase `3047-R4`.**

---

## P136 — 🇯🇵 APAC: el asidero es la **libreta de medicación**, y sólo se encuentra buscando en japonés

**Montaje concreto.**
1. [`oika/jahis-okusuri-unifier`](https://github.com/oika/jahis-okusuri-unifier) (**MIT**, 1.061 B ⇒ 1.020):
   unifica CSV del **formato JAHIS de お薬手帳 electrónico**.
2. Capa de consumo para validar flujo: [`wanderwildwood/fukuyaku`](https://github.com/wanderwildwood/fukuyaku)
   (GPL-3.0, push **2026-12-18**) — ⚠️ **GPL: referencia de UX, no base de producto.**
3. Agente encima: `P133`.

**Por qué funciona.** Japón ya normalizó el documento; el formato JAHIS es el punto de interoperabilidad
que el inglés no ve. 🥇 **Este patrón NO EXISTIRÍA sin el censo en idioma de mercado (`47-P12`).**

---

## P137 — 🌍 Salud pública: adherencia como **indicador de la OMS**, no como app

**Montaje concreto.**
1. [`WorldHealthOrganization/smart-hiv`](https://github.com/WorldHealthOrganization/smart-hiv):
   `input/cql/HIVD12DTLogic.cql` (árbol de decisión) e `HIVIND29/32/33/34/54/55/57Logic.cql` (indicadores).
   ⚠️ NOASSERTION, con `LICENSE.md` **y** `input/pagecontent/license.md`.
2. Motor CQF + [`HL7/cqf-recommendations`](https://github.com/HL7/cqf-recommendations)
   (`valueset-cpg-adherence-result.fsh`).
3. Adaptación nacional ya hecha, como plantilla: [`IntelliSOFT-Consulting/HIV-FHIR-IG`](https://github.com/IntelliSOFT-Consulting/HIV-FHIR-IG)
   (Kenia) y [`pmanko/et.fhir.hiv`](https://github.com/pmanko/et.fhir.hiv) (Etiopía).

**Por qué funciona.** Un ministerio no compra una app: compra un indicador que puede reportar. La OMS ya
escribió la lógica en CQL; el encargo es desplegarla, no derivarla.

---

## P138 — 🇧🇷 LATAM: **vDOT de tuberculosis**, la única obligación de salud pública automatizable del plano

**Montaje concreto.**
1. [`SergioRMSilva/Automatic-Therapeutic-Adherence-in-Tuberculosis-Through-Video-Directly-Observed-Therapy`](https://github.com/SergioRMSilva/Automatic-Therapeutic-Adherence-in-Tuberculosis-Through-Video-Directly-Observed-Therapy)
   (**Apache-2.0**, push 2026-12-07): confirma la toma por vídeo con reconocimiento facial.
2. Registro: **OpenMRS** (MPL-2.0), que es la plataforma real de los programas de TB en LMIC.
3. Hardware asistivo, si el programa lo requiere: [`M-Luan-B-S/Smart_Pill_Box`](https://github.com/M-Luan-B-S/Smart_Pill_Box)
   (**MIT**, ESP32 + FreeRTOS, Brasil).

**Por qué funciona.** El DOT presencial es caro y el vDOT está aceptado por la OMS. Es el único punto del
plano donde la adherencia **ya es una obligación con presupuesto**, y no hay que convencer a nadie de que
importa. ⚠️ **El activo tiene 0★ y es de un repo personal: auditar antes de desplegar.**

---

## P139 — 🥇 La rebanada fotografiable: identificación de píldora, el ÚNICO punto del plano con benchmark público

**Montaje concreto.**
1. **Benchmark y dato:** **NIH `C3PI` / `RxImage`** de la NLM — citado **por bytes en el README** de
   [`AdejareFasiku/medication-image-recognition`](https://github.com/AdejareFasiku/medication-image-recognition)
   (**MIT**), que resuelve por *embeddings* CLIP + vecino más cercano.
2. **Alternativa de arquitectura:** [`suneettipirneni/pill-identification`](https://github.com/suneettipirneni/pill-identification)
   (*vision transformers*, cita **`ePillID`**) ⛔ sin licencia · y
   [`malekmahmoudd/pharmavision-ai-that-sees-forbidden-drugs`](https://github.com/malekmahmoudd/pharmavision-ai-that-sees-forbidden-drugs)
   (**MIT**, YOLOv11, cita Kaggle).
3. **Enganche al plano:** la foto resuelve *«¿esto es lo que me recetaron?»*, que es un modo de fallo de
   adherencia distinto del olvido — y el único que una cámara puede cerrar.

**🔴 Advertencia que esta receta publica contra sí misma.** Es la celda con **benchmark** y es la celda con
**menos masa**: **6★ de 506 del plano (1,2 %)**. Tener benchmark público **no** predice que haya
comunidad. Véase `47-P1` en `intel/trends.md`.

## Pase 2026-12-23 (`c48`) — recetas del plano de la **NUTRICIÓN CLÍNICA**

> Todas las piezas están verificadas vivas con `git ls-remote --symref --exit-code` y su licencia leída
> por bytes. Donde una pieza es copyleft o no tiene licencia, **se dice en la propia receta**.

## P140 — 🥇 El cribado nutricional como herramienta MCP **al lado** del EMR, sin tocar su licencia

**Problema:** un hospital quiere cribado nutricional al ingreso dentro de su EMR abierto. El único EMR
abierto que lo trae de fábrica es [`IMS-MAXIMS/openMAXIMS`](https://github.com/IMS-MAXIMS/openMAXIMS),
que es **AGPL-3.0 y lleva sin push desde 2020-07-31**: forkearlo contamina el entregable.

**Receta:**
1. **Motor de puntuación:** [`u9401066/medical-calc-mcp`](https://github.com/u9401066/medical-calc-mcp)
   (**Apache-2.0**, push 2026-12-21). Expone `nrs_2002.py` (13.482 B) y `mna.py` (10.619 B) **como
   herramientas MCP**, no como librería que haya que enlazar.
2. **Puente al dato clínico:** [`healthchainai/HealthChain`](https://github.com/healthchainai/HealthChain)
   (Apache-2.0) o [`medplum/medplum`](https://github.com/medplum/medplum) (Apache-2.0) para leer
   `Observation` (peso, talla, pérdida de peso) y `Condition` por FHIR.
3. **Cableado:** el agente llama a `nrs_2002` con los campos de FHIR; el resultado vuelve como
   `Observation` con el código LOINC del cribado. **El EMR no se forkea: se le habla.**
4. **Lo que NO hay y hay que escribir:** **GLIM, MUST, SGA y SNAQ no están entre las 100 calculadoras.**
   Son cuatro ficheros en un patrón que ya existe 100 veces, en un repo Apache-2.0.

**Evidencia que produce:** cada puntuación queda trazada al instrumento publicado y a la versión del
fichero. **Por qué funciona:** la licencia del motor (Apache-2.0) no se pega al EMR porque no se enlaza.
🔴 **Riesgo declarado:** el motor tiene **5★ y un solo mantenedor**. Es la pieza más valiosa del plano y
también la más frágil: **vendorizar el commit, no seguir `HEAD`.**

## P141 — 🇺🇸 North America: el encargo es **la CO-FIRMA**, y tiene ROI en dólares

**Problema:** el dietista documenta desnutrición y **no mueve el DRG** hasta que un médico la confirma.

**Receta:**
1. Partir de [`ajhcs/healthcare-agents`](https://github.com/ajhcs/healthcare-agents) (58★,
   **Apache-2.0**), fichero `agents/clinical-documentation-improvement-specialist.md` (32.506 B), que ya
   trae la tabla de consultas: *«Malnutrition | Documented by dietitian but not confirmed by physician |
   Query attending to confirm/specify severity per ASPEN/AND criteria»*.
2. Alimentarlo con las notas de dietética vía FHIR `DocumentReference`.
3. **Medir el delta de CC/MCC capturados** antes/después. Ésa es la cifra que firma el contrato.

**Evidencia que produce:** una traza por consulta: qué criterio de ASPEN/AND la disparó y qué contestó el
médico. 🥇 **Por qué es el mejor punto de entrada del plano:** es el único con ROI calculable el día uno.
🔴 **Y es invisible al canal normal:** `malnutrition coding CDI DRG` = **0** en `search/repositories`.

## P142 — 🇬🇧 EMEA: tomar **la forma del formulario**, no el código

**Receta:** leer `Nursing/src/ims/nursing/forms/nutritionalriskassessment` de
[`IMS-MAXIMS/openMAXIMS`](https://github.com/IMS-MAXIMS/openMAXIMS) **como documento de dominio**
(qué campos pide el NHS, en qué orden, con qué umbrales) y reimplementarlo sobre el motor de **P140**.
**No se forkea: es AGPL-3.0.** 🔴 **El hueco declarado y sin tocar: el `MUST`, instrumento estándar del
Reino Unido, no está implementado en ningún artefacto abierto que este pase haya encontrado**, pese a que
`Malnutrition Universal Screening Tool` devuelve **2 repositorios** y su acrónimo es inservible como sonda
(**93.273 hits: es un verbo modal inglés**).

## P143 — 🇯🇵 APAC: el único artefacto del plano que **PRESCRIBE**, y sólo se encuentra en japonés

**Receta:** [`komachininnii/TNTCalculatorRazor`](https://github.com/komachininnii/TNTCalculatorRazor)
(2★, **MIT**, 1.073 B, push 2026-04-09) calcula **energía, proteína y agua requeridas**
(必要エネルギー/蛋白/水分). Todo lo demás del plano **criba** o **clasifica**; esto **prescribe**.
Usarlo como referencia de fórmula y portarlo como calculadora MCP junto a las de **P140**, cerrando el
ciclo cribado → diagnóstico → **prescripción**.
🥇 **Lección de canal, reusable por toda la flota:** no sale en ninguna consulta en inglés. **Sólo con
`栄養管理`** (68 hits). Segundo pase consecutivo en que el japonés paga un artefacto que el inglés no ve.

## P144 — 🇧🇷 LATAM: partir del **REGISTRO POBLACIONAL**, no del hospital

**Receta:** [`sustentarea/nutritional-status`](https://github.com/sustentarea/nutritional-status)
(10★, **GPL-3.0**) ya parsea los microdatos del **SISVAN**, la vigilancia alimentaria y nutricional
nacional de Brasil. Encima, un agente que responda preguntas de cobertura y tendencia por municipio.
🔴 **GPL-3.0: el entregable que lo enlace queda copyleft.** Alternativa permisiva para el tramo infantil:
[`malnou-org/malnou`](https://github.com/malnou-org/malnou) (**MIT**, 7★).
🔴 **Hueco TOTAL y declarado: no hay un solo artefacto de desnutrición HOSPITALARIA DE ADULTOS en LATAM.**
Todo el tier de la región es materno-infantil o poblacional. **Eso es la oportunidad, no el defecto.**

## P145 — 🩻 La rebanada que de verdad tiene cámara: **sarcopenia por TC**, no la foto del plato

**Receta:** [`qgking/MM-CL`](https://github.com/qgking/MM-CL) (18★, **Apache-2.0**) para cribado desde
radiografía de cadera, con [`FintelmannLabDevelopmentTeam/MuscleReferenceValuesFHS`](https://github.com/FintelmannLabDevelopmentTeam/MuscleReferenceValuesFHS)
(GPL-3.0, Framingham) como **denominador de referencia**, sobre un archivo DICOM
[`dcm4che/dcm4chee-arc-light`](https://github.com/dcm4che/dcm4chee-arc-light) ya existente.
🥇 **Por qué ésta y no la foto de la comida:** la TC **ya está hecha y ya está pagada** por otra
indicación; la masa muscular se lee de un corte que el hospital ya tiene. **`dietary intake assessment
image` = 0 repositorios**; `sarcopenia` = 324 con techo de 34★.
🔴 **Pero el techo del tier (`fk128/sarcopenia-ai`, 34★) es `NOASSERTION`**: se usa como referencia de
método, **no se incorpora**.

## P146 — ⛔ Anti-patrón: **no construir el reconocedor de comida**

**Lo medido, para que nadie lo repita:** el benchmark del plano es
[`google-research-datasets/Nutrition5k`](https://github.com/google-research-datasets/Nutrition5k)
(**424★ — el 52,4 % de las estrellas del plano entero**), y está **SIN FICHERO DE LICENCIA y sin push
desde 2021-06-23**. Todo lo demás de esa rebanada son proyectos académicos con techo de **9★** y sin
licencia. ⇒ **la pieza más visible del plano no es entregable y el hospital no pide lo que ella hace.**
**Lo que el hospital sí pide —qué porcentaje de la bandeja se comió el paciente— no existe en ninguna
licencia, en ninguna región y con ninguna tracción.** Si hay que construir algo nuevo en este plano,
**es eso**, y conviene saber que se parte de cero a propósito y no por no haber mirado.

## Pase 2026-12-23 (`c49`) — recetas del plano de la **DESHIDRATACIÓN / BALANCE HÍDRICO**

> ⚠️ **Advertencia de alcance que precede a las cinco recetas:** este plano **no tiene obligado en ninguna de
> las cuatro regiones** (medido en `intel/market.md`). Eso significa que **ninguna de estas recetas se vende
> como cumplimiento**; se venden como **coste evitado** o, en APAC, como **seguridad laboral**. Decirlo antes
> de la primera reunión ahorra el *pipeline* entero.

## P147 — 🥇 El cálculo hídrico como herramienta MCP **al lado** del EMR, sin tocar su licencia

**Hueco que cubre:** ninguna plataforma vertical modela el balance hídrico (`openmrs-core` `fluid balance`=0;
`medplum` `osmolality`=0; `care` sólo tiene la frase en un fixture). **No hay nada que extender: hay que
crear la tabla.**

**Cableado concreto:**
1. **Instrumento** — [`u9401066/medical-calc-mcp`](https://github.com/u9401066/medical-calc-mcp)
   (**Apache-2.0, 10.177 B**). Ya trae `serum_osmolality.py` (16.147 B), `free_water_deficit.py` (12.650 B),
   `corrected_sodium.py` (13.125 B) y `osmolar_gap.py` (14.949 B), **los cuatro con test propio**. Se monta
   como servidor MCP; **no se forkea el EMR**.
2. **Substrato** — `Observation` FHIR propio sobre [`medplum/medplum`](https://github.com/medplum/medplum)
   (Apache-2.0) o [`hapifhir/hapi-fhir`](https://github.com/hapifhir/hapi-fhir) (Apache-2.0) para ingesta,
   diuresis y drenajes. **Hay que definirlo: no viene hecho.**
3. **Forma de la hoja** — copiar la estructura de 24 h de
   [`DxMaroAi/fluid-balance-chart`](https://github.com/DxMaroAi/fluid-balance-chart) (**MIT, 1.070 B**): oral,
   IV, orina, drenajes. **Es MIT: se puede incorporar tal cual.**
4. **Privacidad** — [`maziyarpanahi/openmed`](https://github.com/maziyarpanahi/openmed) (**Apache-2.0,
   11.357 B**) para de-identificar PHI **en local** antes de que ninguna nota de enfermería toque un LLM.

**Evidencia que produce:** un *event log* por decisión (entrada, fórmula, versión del cálculo, salida), que es
exactamente lo que el AI Act pide como documentación y lo que North America compra como traza.
**Licencias: Apache-2.0 + MIT. Cero copyleft. Incorporable a producto cerrado.**

## P148 — 🇺🇸 North America: **no vender cumplimiento, porque no lo hay** — vender el reingreso evitado

**Lo medido:** el **MDS 3.0 QM Manual v19.0** (vigente 2027-01-01) **no tiene medida de deshidratación** y de
hecho **retira 14 medidas**. ⇒ 🔴 **cualquier propuesta que prometa «cumplir la medida de deshidratación» es
falsa.** El argumento verdadero es el **coste**: la deshidratación en residencias se manifiesta como
**traslado a urgencias y reingreso**, y el reingreso **sí** está penalizado.
**Cableado:** `P147` + regla de alerta sobre el `Observation` (balance negativo sostenido × días) + el
*event log* como prueba para el inspector. **Comprador: el director de calidad de la cadena de residencias,
no el CMIO.**

## P149 — 🇬🇧 EMEA: enganchar a **NICE CG32**, que es el cribado que SÍ es obligatorio

**Lo medido:** CG32 obliga a cribar **a todo ingresado al ingreso**, **a todo externo en primera consulta** y
**semanalmente en planta**, y a tener **≥1 enfermera especialista en soporte nutricional por trust de agudos**.
🥇 **La hidratación se cayó entre el borrador de 2005 y la publicación** ⇒ **la receta es añadir la columna
hídrica al cribado nutricional que ya se hace por obligación**, no crear un cribado nuevo.
**Cableado:** `nrs_2002.py` y `mna.py` de `medical-calc-mcp` (que `c48` ya documentó) **+** los cuatro cálculos
hídricos del mismo repo, expuestos como **una sola herramienta MCP** al formulario de cribado existente.
**Coste marginal casi nulo: es el mismo servidor, el mismo paciente y el mismo momento clínico.**

## P150 — 🇯🇵 APAC: **el comprador no es el hospital, es prevención de riesgos laborales**

**Lo medido:** la ordenanza japonesa vigente desde **2025-06-01** obliga, **con multa**, a vigilar
**temperatura y WBGT** por encima de **31 °C / WBGT 28**, a tener **canal de notificación de síntomas** y a
**designar un responsable por centro** — pero **no prescribe las medidas concretas**.
**Cableado:** ingesta de WBGT (sensor o feed meteorológico) → umbral por puesto → **registro firmado de aviso y
de descanso concedido** → informe para el inspector. El cálculo clínico (`free_water_deficit`,
`corrected_sodium`) entra **sólo** en el triaje del caso sintomático, no en el flujo normal.
🔑 **Es la ÚNICA receta de este plano con una obligación sancionada detrás, y por eso es la primera que se
debe proponer.** ⚠️ `3049-G4`: **buscar los activos japoneses en japonés antes de dar por vacío el plano**
(`c44` ya se quemó con esto en disfagia).

## P151 — 🇧🇷 LATAM: convertir el **PDF municipal** en cálculo, sabiendo que se parte de cero

**Lo medido:** el instrumento es el protocolo de diarreicas agudas de **Río de Janeiro** (`PTC.DEA.005`,
rev. 05/2025) y el **SRO de osmolaridad reducida de la OMS** (75 mmol/L Na⁺/glucosa, 245 mOsm/kg; **50 mL/kg
en 4 h** leve, **100 mL/kg** moderada, **+10 mL/kg por deposición**); México clasifica por **Dhaka**.
🔴 **`deshidratação` en portugués = 0 repos. La palabra española la tienen la fruta y los terneros.**
**Cableado:** una función de volumen por **peso × grado × deposiciones** sobre `medical-calc-mcp` (añadir el
cálculo, que hoy no está) + PWA offline-first, **tomando como referencia de interfaz —no de código—**
[`fixourmachine/ORS-recipe`](https://github.com/fixourmachine/ORS-recipe) 🔴 **que es AGPL-3.0 (34.523 B) y por
tanto NO se incorpora a producto cerrado: se mira, no se copia.**
**Honestidad de alcance:** aquí no se hereda nada. Es desarrollo a medida **con cero competidores abiertos**,
y conviene decir que se parte de cero **a propósito**.

## P152 — ⛔ Anti-patrón: **no sondear el plano por su nombre, y no creerse una nominación**

Tres errores que este pase midió y que cuestan un pase entero:
1. **Sondear `dehydration`** devuelve **730 repos y ni uno clínico** (es el cliente TLS `dehydrated`).
   **Sondear `hidratacion`** devuelve **Angular**. ⇒ **nombrar RÉGIMEN + OBJETO** (`fluid balance chart
   nursing` → 1 hit, y es el bueno).
2. **Buscar el instrumento por el nombre del plano.** Los instrumentos de `c48` y `c49` estaban **dentro de una
   calculadora general**, y los encontró **`git clone --filter=blob:none --no-checkout` + `ls-tree`**, no una
   sonda. **Dos pases seguidos: ya es canal, no anécdota.**
3. **Creerse la nominación heredada.** `c48` declaró virgen un plano que `c45` había llenado bajo otro nombre.
   ⇒ **grepear TODOS los nombres clínicos del plano antes de gastar una búsqueda**; cuesta un minuto y aquí
   salvó el pase.

## P153 — 🇺🇸 North America: no vendas un estadificador, vende **la capa de evidencia de `CMS826`**

**Por qué.** Medido en `c50`: el deber de EE. UU. es **caro y electrónico** (HAC / `PSI 03` → **1 % de los
ingresos Medicare**, ~25 % de hospitales penalizados; eCQM **`CMS826v3` «Hospital Harm – Pressure
Injury»** para el año de medición 2026). **El hospital lo cumple porque Epic u Oracle calculan la medida
sobre su propio dato** ⇒ **un modelo de estadificación no entra; la defensa de la cifra sí.**

**Receta concreta.**
1. **Ancla la especificación, no la reimplementes.** Parte del `Measure-CMS826HHPIFHIR.json` publicado en
   el registro FHIR de eCQI (`packages2.fhir.org`). **Es el contrato del numerador y del denominador.**
2. **Extrae el dato con lo que ya es permisivo.** `maziyarpanahi/openmed` (Apache-2.0, ~6.300★) hace **NER
   clínico y de-identificación de PHI *local-first***: pásale la **nota de enfermería** y saca la mención
   de estadio y de localización **sin sacar PHI de la red del hospital**.
3. **Reconcilia nota ↔ estadio ↔ numerador.** Por cada caso que `CMS826` cuenta, produce el trío
   *(nota que lo soporta, estadio NPIAP citado con su designación de categoría, instante de la
   observación)*. **Ésta es la pieza que no existe en ningún repo medido.**
4. **Cita la norma, no la empotres.** La guía internacional 4.ª ed. **prohíbe reimprimir** el texto y
   **permite usar las declaraciones con su designación de categoría**: guarda **la designación y la
   referencia**, nunca el párrafo.
5. **Audita la licencia antes de incorporar nada** con `compose/code/c50-el-alcance-del-diff/`.

**Lo que NO hay que hacer:** partir de `SOCR/PressureInjuryPrediction` (**LGPL-3.0**, 7.652 B) creyendo que
es permisivo porque es universitario. **Es copyleft débil: enlazable, no incorporable.**

## P154 — 🇯🇵 APAC: **el comprador ya existe, tiene nombre y está en plantilla desde 2006**

**Por qué.** `c50` midió el deber financiero más antiguo del plano en cualquier industria de esta KB:
**desde octubre de 2002** la tarifa japonesa descuenta **50 ¥ por paciente y día** salvo que exista un
**equipo especialista en úlcera por presión con médicos y enfermeras** (**99 % de hospitales lo
constituyó**), y **desde 2006** un complemento de alto riesgo exige un **gestor de úlceras por presión
dedicado**. ⇒ **No hay que crear el presupuesto ni convencer al clínico: el rol está financiado.**

**Receta concreta.**
1. **Entra por el repo que ya hizo ese trabajo y es invisible:**
   `SuyamaCorporation/braden-pressure-ulcer-risk-assessment`. 🔴 **No tiene fichero de licencia** ⇒
   **el primer entregable del engagement es pedir licencia al titular**, no escribir código.
2. **Busca en japonés o no encuentras nada.** La sonda **`褥瘡`** devuelve 3 repos y fue la única que lo
   sacó; `braden in:name` (**1.397 repos**) **nunca** lo devuelve, en ningún orden.
3. **Compón el instrumento con el único adoptable del plano:** `JH-Kxx/Ulcer-Prevention-AI-System`
   (**MIT, 1.065 B, 2★**) para la predicción de riesgo, y **añádele los tests que no tiene** — es lo que
   `45-P4` lleva seis pases señalando como ausente.
4. **Entrega al rol, no al hospital:** el informe que el *gestor de úlceras por presión* necesita para
   justificar el complemento de tarifa.

## P155 — 🇨🇱🇧🇷 LATAM: **la pauta es de este mes, el código ya está escrito y le falta la licencia**

**Por qué.** Es el único plano-región de `c50` donde **hay deber reciente, hay código local fresco y no hay
nada adoptable** — así que es donde se fija posición más barato.

**Receta concreta.**
1. **Ancla normativo:** Chile, **Minsal `NT234` + Pauta de Chequeo LPP (PDF de diciembre de 2026)**, con
   **pesquisa precoz y notificación oportuna**, y las **LPP declaradas primera causa de eventos adversos
   asociados a los cuidados**. Brasil: **ANVISA `RDC 36/2013`** (los **NSP** notifican al **SNVS**) **+
   `Nota Técnica GVIMS/GGTES nº 05/2023`**, con indicadores de **protocolo implantado** y **conformidad de
   la evaluación de riesgo**. ⚠️ **Los dos PDF están identificados y fechados pero NO LEÍDOS: los hosts los
   rechaza la red de la sesión (`3050-G8`). Léelos antes de construir.**
2. **Base de código:** `yamilemr/Inteligencia-Artificial-para-el-Analisis-de-Imagenes-de-Ulceras-por-Presion`
   (**MIT, 1.074 B, `726b671c89e7`**) — **el único permisivo del plano en español.**
3. **Cosecha lo que se movió esta semana y PÍDELES LICENCIA:** `jmmasen/predi-udd` (2026-12-23),
   `NmFuenzalida/lpp-predict` (2026-11-27), `Lucasmrqpcl/sistema-ia-lesao-por-pressao1` (2026-12-16),
   `mariacguimaraes/pele-em-acao` (2026-12-15). 🔴 **Ninguno tiene fichero de licencia: ahí está el trabajo
   de integración, y es jurídico antes que técnico.**
4. **Salida:** la **pauta de chequeo `NT234` convertida en cálculo**, emitiendo la notificación que la
   norma chilena pide y el indicador que la evaluación brasileña puntúa.

## P156 — ⛔ Anti-patrón: **no confundas «la sonda devuelve cero» con «el artefacto no existe»**

`c50` lo demostró tres veces en un pase y cada una por un mecanismo distinto:

1. **El captor por apellido.** `braden in:name` = **1.397 repos**; **10/10 son el apellido Braden en los dos
   órdenes** (estrellas y fecha). El Braden clínico del plano **está en el índice** —direccionado a pelo,
   `total_count = 1`— **y ningún top-10 lo alcanza jamás.** ⇒ **una sonda cuyo término es un apellido común
   mide el apellido.**
2. **El captor por término obsoleto.** El NPIAP **renombró** la entidad de *ulcer* a *injury* en **2016** y
   la 4.ª edición (2026) lo confirma. `pressure ulcer` y `pressure injury` devuelven **intersección 0/10**.
   ⇒ **sondea SIEMPRE los dos términos, y el oficialmente correcto puede tener PEOR precisión** (3 de sus
   10 cabezas son otras lesiones: renal aguda, craneal, exoesqueleto).
3. **El sobreconteo del AND de tokens.** `pressure ulcer org:openmrs` = **19**;
   `"pressure ulcer" org:openmrs` = **0**. ⇒ **pon COMILLAS o estás contando ficheros donde «presión» es
   arterial y «úlcera» es péptica.**

**Y el corolario de método, que es lo que esta KB debe llevarse:** antes de aplicar el canal `ls-tree` sobre
calculadoras generales, **pregunta si el instrumento del plano se alimenta de una ANALÍTICA o de una
OBSERVACIÓN.** Braden son **seis subescalas observadas a pie de cama**: por eso **1.278 ficheros de siete
calculadoras devolvieron 0 rutas** (`3050-R1`). **El canal que funcionó en `c48` y `c49` no es general.**

## P157 — 🇺🇸 North America: no vendas un predictor de caídas, vende **el reporte de `CMS1017v2`**

**Por qué.** El deber del plano es reportable desde **enero de 2026** y voluntario, camino de obligatorio
bajo la regla FY 2027 (⚠️ fecha de fuente comercial, `3051-G4`). **La escala de riesgo NO es el entregable;
la MEDIDA sí.**

**Cómo se cablea, con licencias verificadas por bytes:**

1. **Contenido normativo** — `cqframework/dqm-content-cms-2025` + `cqframework/ecqm-content-qicore-2025`,
   **CC0-1.0** (7.048 B `a2010f343487`, byte-idénticos). **Dominio público: se puede incorporar sin
   condiciones.** De aquí sale la definición de `CMS1017`.
2. **Motor de evaluación** — dos opciones, y la licencia decide:
   - `fhir4ds/fhir4ds` — **AGPL-3.0** (32.387 B `ce3fb82d9ee8`, 12★, push 2026-12-24). **El copyleft de red
     cae sobre el servicio**: sólo si el entregable es del propio hospital.
   - `FHIR-IQ/openquality` — **MIT** (1.070 B `8d765026b0c8`, 5★, push 2026-12-24). **Es la pieza
     entregable cerrada.** Publica en CQL, SQL o SQL-on-FHIR.
3. **Validación** — `projecttacoma/deqm-test-kit`, **Apache-2.0** (11.357 B `b40930bbcf80`). Batería de
   tests de las operaciones DEQM, para probar el reporte antes de enviarlo.
4. **Sistema de registro** — si el cliente corre `openemr/openemr`, **la medida YA ESTÁ**:
   `tests/Tests/Isolated/Cqm/Parity/fixtures/2026/CMS1017v2.json`. **No se construye, se conecta.**

**Qué evidencia produce.** El numerador y denominador de `CMS1017v2` trazables a datos de origen, que es
exactamente lo que el pagador audita. **No produce una puntuación de riesgo, y eso es una ventaja (P159).**

## P158 — 🇧🇷 LATAM: el **Indicador 15 de Anvisa** es el encargo, y el código que lo cumple existe sin licencia

**Por qué.** La autoevaluación **ANPSP 2026** mide **Indicador 7** (protocolo implantado) e **Indicador 15**
(*conformidade da avaliação de risco de queda*), dentro del Plano Integrado 2026-2030 (**Portaria MS/Anvisa
nº 80 de 28/01/2026**). **Aquí la escala de Morse NO está jubilada: está auditada.**

**Cómo se cablea.**

1. **NO forkear** `pholiveira-dev/escala-enfermagem`, `misael-mra/escalamorse-calculadora`,
   `hudsonmafrajunior-commits/passocerto` ni `Stenishh/RiscoDeQueda`: los cuatro están **SIN FICHERO DE
   LICENCIA** bajo 66 sondas. **Son prueba de demanda, no sustrato.** Léelos como especificación de lo que
   el personal de enfermería brasileño ya intentó automatizar.
2. **Partir de `FHIR-IQ/openquality` (MIT)** y expresar el Indicador 15 como medida propia: la conformidad
   es *«% de ingresados con evaluación de riesgo registrada en plazo»*, que es una medida de PROCESO,
   más simple que `CMS1017`, que es de RESULTADO.
3. **La estratificación de Morse** se toma del protocolo del hospital (HC-UFTM v5 y pares publican el
   corte bajo/moderado/elevado en PDF), **no de un repo**.
4. 🔑 **Y se declara al cliente que el artefacto es regional**: en EMEA esta misma pieza es un pasivo
   (ver P159). **Un producto, dos regiones, no.**

**Qué evidencia produce.** La ficha del Indicador 15 para el Núcleo de Segurança do Paciente.

## P159 — 🇬🇧 EMEA: ⛔ **anti-patrón — no construyas el predictor que `NG249` desaconseja; construye la PRECAUCIÓN UNIVERSAL**

**Por qué.** **NICE `NG249` rec. `1.2.1.1` (2025) recomienda NO USAR herramientas de predicción de riesgo
de caída en pacientes hospitalizados**, con la **Morse Fall Scale** en su base de evidencia, y manda tratar
a **todo** ingresado de ≥65 (y 50–64 con un factor) como en riesgo. **Entregar un predictor aquí es
entregar un pasivo clínico y regulatorio.**

**Qué construir en su lugar, y con qué:**

1. **Cribado de FACTORES MODIFICABLES, no de riesgo global.** La guía pide valoración multifactorial: la
   automatización vendible es **extraer los factores del propio EMR** (fármacos, delirio, continencia,
   visión, marcha) y presentarlos, **sin agregar a un número**.
2. **Detección, que es donde la oferta abierta ya se movió** — `TheodoreIoannidis/FallGuard` **MIT**
   (1.074 B `915b880a5ce2`, vídeo por FastAPI + MediaPipe) y `banzaicolo/Somnia` **MIT**
   (1.076 B `4fe1b81d8bf7`, colchón de presión con salida de cama, **y comparte sustrato con el plano de
   `c50`: un solo sensor sirve a caída Y a úlcera**).
3. **Medición contra el registro nacional** — el **NAIF** del RCP es el único registro continuo del plano
   en el mundo y **amplió alcance en 2026**. El entregable es el *dataset proforma* del NAIF, cumplimentado
   desde el EMR.

**Qué evidencia produce.** Conformidad con `NG249` **por la vía que la guía sí bendice**, y datos de NAIF.

## P160 — ⛔ Anti-patrón de método: **no midas un identificador de norma con `search/repositories`**

**Qué hizo mal esta KB.** `"CMS1017"` ⇒ **0 repos**. `CMS1017` en **`search/code`** ⇒ **545 ficheros**.

**La regla (`3051-R4`).** `search/repositories` indexa **nombre, descripción, README y topics**; **no indexa
el contenido de los ficheros.** Un identificador normativo (`CMS1017`, `CMS826v3`, `RDC 36/2013`) vive
**dentro** de repos cuyo nombre no lo menciona.

**Receta.** Para cualquier token que sea un **identificador** y no un concepto:
`gh api -X GET search/code -f q='<ID>'`, agrupar por `.repository.full_name`, **y sólo entonces** censar
licencias por bytes. Y para cualquier token que sea un **nombre propio** (`morse`, `braden`, `hendrich`),
comprobar primero el captor por `in:name` en **los dos órdenes** antes de creerse un top-N.

## P161 — ⛔ Anti-patrón: **no cuentes nada con `\b` sin fijar el locale**

**Qué pasó.** `c50` recetó `\b` contra la captura de `HAC` por `hacer`. Con `LANG` vacío (locale **C**),
`\bfall\b` da **51** hits y **48 son `falló`/`falla`/`fallo`**: **94,1 % falsos.**

**La regla (`3051-R1`).** La frontera de palabra es propiedad del **LOCALE**. El defecto se dispara cuando
**la sonda ASCII es PREFIJO de una palabra que continúa con un byte no-ASCII**. Corrompe `cost`,
`document`, `confirm`, `public`, `present`, `complet` — **tokens presentes en todos los censos de esta KB.**

**Receta.** `LC_ALL=C.UTF-8` **siempre**, y mejor: `python3 -I compose/code/c51-el-locale-de-la-frontera/frontera.py <ficheros> --terms <sondas>`,
que cuenta en los dos modos, marca `<-- CORRUPTA` y **nombra al captor**. Banco adversarial **8/8**.

## P162 — ⛔ Anti-patrón: **el título de la licencia no concede, y la cláusula famosa tampoco — pregunta por el VERBO**

**Los dos fallos, del mismo censo de 19 repos:**

- `charchitd/Patient-Fall-detection-system-using-RPi`: **1.060 B, SIN título**, y es **MIT de verdad**.
  Una escalera de títulos lo declara *sin licencia*. **Falso negativo.**
- `SagarBiswas-MultiHAT/FedUni-Clinical-EMR-Simulator`: **24★**, badge `NOASSERTION`, reutiliza el sintagma
  *«Permission is hereby granted to any person obtaining a copy … (the "Software")»* y **27 palabras**
  literales de la garantía MIT (**49,1 %** de sus palabras existen en la MIT) — y concede
  *«to inspect, review, evaluate, and test … non-commercial»* bajo **All Rights Reserved**.
  Un comparador de cláusulas lo declara *MIT*. **Falso positivo.**

**Receta (acierta 10/10).** Buscar el **verbo de la concesión**, no el nombre ni el parecido:

```bash
curl -s "https://raw.githubusercontent.com/$SLUG/HEAD/LICENSE" \
  | grep -qF 'to deal in the Software without restriction' && echo PERMISIVA || echo "NO CONCEDE — LEER"
```

Y para Apache, el invariante no son los bytes: son **1.413 palabras de términos operativos** (`3050-R3`),
porque **11.357 B = 11.357 B con hashes distintos y la diferencia son CUATRO caracteres del apéndice**.

## P163 — 🇧🇷 LATAM: el encargo del plano es el **Indicador de Anvisa NT 07/2026**, y el substrato es MIT

**Receta, con repos nombrados.** Base: [`kauesp0007/calculadoras-de-enfermagem`](https://github.com/kauesp0007/calculadoras-de-enfermagem)
(**MIT, 1.064 B verificada por bytes**, 43 locales, push 2026-10-27). Encima:
[`hastimal/open-healthcare-agentic-platform`](https://github.com/hastimal/open-healthcare-agentic-platform)
(**Apache-2.0, 11.357 B**) como orquestador LangGraph + MCP, y
[`medplum/medplum`](https://github.com/medplum/medplum) (Apache-2.0) como backend FHIR.

1. **Forkear sólo el subárbol de escalas** del repo MIT (`morse.html` y hermanos). **NO ingerir
   `LIVROS_PARA_O_AGENTE_LER/` tal cual**: ver `P165`.
2. **Modelar los dos indicadores de la NT 07/2026 como `Measure` + `MeasureReport` de FHIR R4**:
   `taxa de utilização de contenção mecânica` (numerador: episodios de contención; denominador:
   paciente-día) y `percentual de adesão ao protocolo institucional`.
3. **Parametrizar el reloj, nunca fijarlo**: Brasil **8 h por prescripción**, verificación **1 h**
   (Sorocaba) o **2 h** (INC). Un `ValueSet` de política institucional, no una constante en el código.
4. **El agente no decide contener.** Observa el `MeasureReport`, detecta prescripciones vencidas y
   verificaciones no registradas, y **emite la evidencia** para la autoevaluación ANPSP.

**Por qué funciona aquí y no en otra región:** es la única región con **indicador publicado** (2026-10-08).
En North America no hay indicador que calcular (ver `P164`).

## P164 — 🇺🇸 North America: ⛔ **anti-patrón — no construyas el cálculo de una medida que CMS está retirando; construye la EVIDENCIA DEL DERECHO**

**Medido:** el **MDS 3.0 QM Manual v19.0** retira la medida de sujeción física de larga estancia, y la
regla **propuesta** FY 2027 del IPF PPS propone eliminar **`HBIPS-2`/`HBIPS-3`** (endoso CBE retirado el
2026-03-31). **Y `"restraint"` = 0 en toda la organización `cqframework`**, que es donde vive el CQL
autoritativo de los eCQM — con control positivo en el mismo lote (`"CMS826"` = 113 en esa organización).

⛔ **No hay eCQM de contención que implementar, y no lo habrá.** Construir el cálculo es construir un
informe que nadie va a pedir.
✅ **Lo que sí sigue vigente es `42 CFR § 483.10`**: el derecho a no ser sujetado por disciplina o
conveniencia. **Jubilar la medida no jubila el deber.** ⇒ El producto es un **expediente de evidencia**:
orden médica, indicación, alternativas intentadas, intervalo de vigilancia, retirada. Stack:
`cqframework/ecqm-content-qicore-2025` (**CC0-1.0, dominio público**) para las medidas que **sí** siguen
vivas en el mismo paciente (`CMS1017` caídas, `CMS826` úlcera), y la contención como **narrativa
estructurada** colgando del mismo encuentro FHIR.

## P165 — ⛔ Anti-patrón: **un `Rights gate: GREEN` no es una licencia — verifica el ACTO, no la ETIQUETA**

**Medido en este pase.** Un fichero llamado `SRC-COFEN-746-2024.md` declara `Source ID` único,
`Rights class: BRAZIL_OFFICIAL_ACT`, base legal correcta (**Lei 9.610/1998 art. 8º, IV**), `Rights gate:
GREEN` y la URL canónica buena. **Y contiene `Art. 1º` CUATRO veces y 12 hits de materia ajena** (política
de precios de un banco de inmuebles, contratos inteligentes, tokens, un acta de sesión).

⛔ **No ingieras un corpus normativo por su cabecera.** El metadato impecable **suprime la verificación**
que la ausencia de metadato habría provocado — por eso es **más** peligroso que un repo sin licencia.
✅ **Gate mínimo antes de ingerir, y son tres `grep`:** (1) contar `Art. 1º` — **> 1 ⇒ concatenación**;
(2) medir materia ajena con un léxico del plano; (3) **resolver la URL canónica** y comparar. Si el host
oficial responde **403** (aquí `www.cofen.gov.br`), el fichero **no se promueve a primario**: se cita como
espejo y se marca.

## P166 — 🔧 Patrón de método: **normaliza el espacio ANTES de casar el verbo de la concesión**

**Medido:** `grep -ciE "to deal in the Software without restriction"` devuelve **0 sobre 4 de 4 licencias
MIT genuinas y canónicas** (1.060 / 1.064 / 1.068 / 1.074 B), porque la plantilla de GitHub **parte la
frase entre `to deal` y `in the Software`** en la columna 76.

✅ **Receta:** `tr -s '[:space:]' ' ' < LICENSE | grep -ciE "to deal in the Software without restriction"`.
Implementado con banco adversarial **8/8** en
[`compose/code/c52-el-verbo-partido/verbo.py`](compose/code/c52-el-verbo-partido/verbo.py), que clasifica
por **acto jurídico** (MIT / Apache-2.0 / CC0 / GPL / BSD) y **nombra el falso negativo cuando lo detecta**.
⚠️ **Y no uses el recuento de bytes como test de identidad:** `MIT = 1.057 B + len(titular)`, verificado
**6/6 con 3 predicciones**. El rango «1.065–1.079 B» que esta KB publicaba **lo viola su propia fila
`mims-harvard/TxAgent` (1.115 B) por 36 B**.

## P167 — ⛔ Anti-patrón: **no midas un plano con `search/code` sin leer las RUTAS, y excluye tu propio repo**

**Medido:** de 5 identificadores normativos re-medidos, **3 devuelven ruido puro** — `PSI 03` es la entidad
HTML `&psi;` (`pandoc/data/docbook-entities.txt`), `PSI90` es el ángulo de cabeceo **ψ = 90°**
(`petibm-rollingpitching`), `CMS0139` es un registro **KEGG**. El contador decía 100 %; **las rutas dijeron
40 %**.

✅ **Dos reglas operativas:**
1. **Clasifica por RUTA**: `.cql` / `.sql` ⇒ implementación; `.txt` / `.md` bajo `States/`, `code/`,
   `cables/` ⇒ **volcado de ley o corpus NLP**, no implementación.
2. **Excluye tu propio corpus**: `-repo:gmilano/healthcare-kb`. Medido: **9,1 % de contaminación propia en
   `"CMS826v3"`** y ~0 % en una sonda común ⇒ **el sesgo es máximo justo en el identificador raro**, que es
   el que importa.

## P168 — 🌍 Patrón cross-región: **el reloj del MISMO deber diverge 16x — parametrízalo o no lo vendas**

| región | límite | fuente |
|---|---|---|
| EMEA (Irlanda, HSE) | **≤ 30 min** continuos | política nacional |
| LATAM (Brasil, INTS) | **≤ 8 h** por prescripción | protocolo asistencial |
| APAC (Australia) | sin reloj; **24 h** para reportar | Aged Care Act 2024 / ACQSC |
| North America | sin reloj; **medida en retirada** | `42 CFR § 483.10` (derecho residual) |

✅ **Receta:** el umbral de contención es un **parámetro de despliegue por jurisdicción**, resuelto desde un
`ValueSet` versionado, **nunca un valor por defecto en el código**. Un timer con el default irlandés
aplicado en Brasil **genera alertas falsas durante 7,5 horas**; con el default brasileño en Irlanda
**documenta 16 incumplimientos por episodio**. Base recomendada:
[`cqframework/ecqm-content-qicore-2025`](https://github.com/cqframework/ecqm-content-qicore-2025)
(**CC0-1.0**) para la mecánica `Measure`/`MeasureReport`, aunque la medida de contención no esté en él.
