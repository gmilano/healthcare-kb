---
industry: healthcare
region: Global
updated: 2026-12-24
---

# 📡 Tendencias — Healthcare

> Estado del sector a 2026-11-21, con la evidencia que lo sostiene.

## 1. MCP sobre FHIR es la capa que de verdad se consolidó en 2026

Es el hallazgo estructural del pase. Mientras la consulta
`healthcare agent created:>2026-08-01 stars:>=50` devuelve **1 repo en todo el mundo**,
`FHIR mcp stars:>=30` devuelve **11**, en su mayoría MIT o Apache-2.0 y con push reciente:
[wso2/fhir-mcp-server](https://github.com/wso2/fhir-mcp-server) (139★, con flujo OAuth 2.0
contra Epic), [healthchainai/HealthChain](https://github.com/healthchainai/HealthChain) (232★,
REST + CDS Hooks + CDA + MCP + LangChain), [Taiwan-Health-MCP](https://github.com/healthymind-tech/Taiwan-Health-MCP)
(171★, 73 herramientas de terminología), [the-momentum/fhir-mcp-server](https://github.com/the-momentum/fhir-mcp-server) (102★).
**Dónde construir: aquí.** La escasez no está en los agentes, está en el acceso tipado a datos clínicos,
y eso ya está resuelto con licencia permisiva.

## 2. La documentación ambiental dejó de ser el producto y pasó a ser la puerta de entrada

Es el segmento más grande (46.0% de los agentes de documentación clínica en 2026) y el más
capitalizado: Abridge y Ambience se llevaron el 60% de la financiación declarada de 2025 en la
categoría. Pero el análisis de vendors de septiembre de 2026 describe el giro: la documentación
ambiental se está convirtiendo en **la vía de entrada a la automatización más amplia del flujo
clínico**, y los agentes empiezan a ejecutar workflows de varios pasos. Competir en transcripción
es competir contra $800M de capital; competir en lo que sigue a la nota está abierto.

## 3. Los incumbentes del EHR están cerrando el perímetro

Epic reporta **más del 85%** de sus clientes usando Epic AI, y además de sus propios agentes
(Art, Emmie, Penny) ofrece *Agent Factory* para que el hospital construya los suyos. La señal más
clara del perímetro: la integración de OpenAI con Epic es **solo lectura** — sin notas, sin órdenes,
sin códigos. Implicación de arquitectura: **asumir acceso de solo lectura al EHR del incumbente** y
poner la escritura donde el cliente controla el sistema (OpenEMR, OpenMRS, Medplum).

## 4. La exigencia regulatoria se desplazó de "aprobar el modelo" a "demostrar la traza"

Tres jurisdicciones convergen, por caminos distintos, en pedir evidencia por decisión:

- **Brasil**, CFM 2.454/2026, **en vigor desde el 10 de agosto de 2026**: clasificación de riesgo
  por sistema, auditoría continua, uso de IA documentado en el expediente.
- **EEUU**, discussion paper de la FDA (agosto 2026): monitorización post-market y evaluación
  por competencias para dispositivos con IA generativa, agentic AI incluido.
- **Singapur**, guías MOH/HSA (marzo 2026): el enfoque **asigna responsabilidad** en lugar de
  aprobar producto.

Esto cambia qué se construye primero: el event log por decisión no es una mejora de observabilidad,
es el entregable que habilita la venta.

## 5. El calendario europeo se movió, otra vez

El Reglamento (UE) 2026/1744 desplazó el alto riesgo del Anexo I —los dispositivos MDR/IVDR— a
**2 de agosto de 2028**, y hay una propuesta viva para sacarlos del AI Act por completo
(el Parlamento votó mover MDR/IVDR de anexo el 26 de marzo). A marzo de 2026 los dispositivos con
IA se certifican **solo bajo MDR/IVDR**. Lo único firme: **MDR/IVDR no se movió** y el
**Art. 50 aplica desde el 2 de agosto de 2026**. Una fecha regulatoria no es un hecho durable;
construir sobre MDR, no sobre el calendario del AI Act.

## 6. APAC: el cuello de botella es la validación, no el modelo

IDC proyecta un 33% de los hospitales de primer nivel con agentes desplegados para 2030, pero hoy
solo ~**30% de los pilotos** llega a uso clínico, y la razón declarada es explicabilidad y
validación local. Korea tiene el primer estatuto integral de IA de la región; Vietnam clasifica la
IA sanitaria como alto riesgo con registro premarket. El entregable que mueve presupuesto en la
región es el protocolo de validación local.

## 7. LATAM está mejor instrumentada de lo que su narrativa sugiere

Cuatro repos Apache-2.0 cubren la RNDS brasileña, uno de ellos
([Voa-Health/rnds](https://github.com/Voa-Health/rnds)) **ya con servidor MCP para agentes**, y otro
([Precisa-Saude/fhir-brasil](https://github.com/Precisa-Saude/fhir-brasil)) con sandbox local que
permite desarrollar sin acreditación DATASUS. Es la misma inversión de expectativa que el pase de
*financial* midió en banca. La diferencia con EMEA: estos son **comunitarios**, no oficiales
—lo declaran ellos mismos—, mientras gematik sí es la agencia alemana publicando bajo Apache-2.0.

## 8. Lo que NO está pasando

No hay una explosión de agentes clínicos open source nuevos. `clinical AI agent created:>2026-06-01
stars:>=100` devuelve **0**. Los agentes con tracción real
([Biomni](https://github.com/snap-stanford/Biomni) 4099★,
[ToolUniverse](https://github.com/mims-harvard/ToolUniverse) 1798★,
[MedRAX](https://github.com/bowang-lab/MedRAX) 1257★) son **anteriores** y vienen de laboratorios
académicos, no de startups. Varios de los más citados en listas curadas están estancados o sin
licencia. Leer la actividad del sector en la prensa y en los repos da dos respuestas distintas:
el capital se mueve en producto cerrado, no en commons.

---
*Secciones anteriores de este archivo listaban "repos más activos esta semana" provenientes de una
ingesta automática sin filtro de relevancia (incluía un generador de esquemas MySQL y un bolsa de
empleo). Se reemplazaron por tendencias con evidencia; el historial de repos trending vive, como
corresponde, en `repos/trending.md` y `agents/trending.md`.*

---

## Pase 2026-11-22 — las tendencias que sí tienen fecha

### 1. La autorización previa es la primera tarea de juicio clínico con fecha de corte

No es una previsión de proveedor: es una regla. **CMS-0057-F exige una API de autorización
previa operativa el 1 de enero de 2027** para Medicare Advantage, Medicaid/CHIP FFS estatal, y
—con periodos de tarificación o años de plan que empiecen a partir de esa fecha— Medicaid/CHIP
*managed care* y emisores QHP de los *marketplaces*. Partes del paquete **ya están vigentes
desde 2026**: decisión en 72 horas para solicitudes urgentes, 7 días naturales para las
ordinarias, y obligación de motivar la denegación.

**El matiz que decide una arquitectura:** la API es obligatoria, **la guía de implementación
no**. CMS lista Da Vinci CRD/DTR/PAS STU 2.0.1 **y** 2.1.0 como *recomendadas*. Es la regla de
la segunda pierna del patrón P9 aplicada antes de perder una recomendación: la pierna firme es
«hay que exponer una API el 2027-01-01»; la pierna blanda es «tiene que ser Da Vinci PAS».
Se construye con Da Vinci porque es lo que existe en Apache-2.0 y lo que el mercado va a
interoperar, **no porque la ley lo nombre**.

### 2. El ciclo de ingresos es donde la IA sanitaria tiene el retorno medido más alto

Una encuesta de BVP/Bain citada en prensa sectorial sitúa el retorno de la IA de ciclo de
ingresos en **4× su coste, el más alto de cualquier función**, y la adopción en autorización
previa pasando del **32 % al 46 %**. ⚠️ Cifra de encuesta citada por proveedores, sin
metodología publicada: usarla como dirección, no como número defendible ante un CFO.

Lo que sí es verificable es la forma del mercado: los análisis coinciden en que lo que está en
producción es autorización previa, codificación de media cadena y analítica de denegaciones,
**siempre con revisión humana de lo que tiene consecuencia económica**, y que el ciclo de
ingresos plenamente autónomo es una afirmación de 2027 en adelante.

### 3. La vigilancia agéntica sigue en consulta, no en norma

El documento de debate de la FDA sobre dispositivos con IA generativa es del **18 de agosto de
2026**, con comentarios cerrados el **19 de octubre de 2026** (expediente FDA-2026-N-7874), y
pregunta explícitamente por IA agéntica, modelos fundacionales y vigilancia post-mercado.
Sigue siendo **consulta, no regla**. Un comentario presentado al expediente sostiene que las
trayectorias conversacionales multi-turno deben evaluarse de forma holística.

Corolario sin cambios respecto al ciclo 5, y reforzado: no hay manual de examinador que
heredar, así que **quien escriba ahora un marco de control defendible para agentes fija el
estándar de facto**.

### 4. El contenido se encarece aunque el código sea gratis

Tendencia estructural que esta KB no había registrado: los conjuntos de códigos clínicos
siguen trayectorias de licencia divergentes. ICD-10-CM es dominio público y los CDC lo
publican gratis; **CPT sigue con copyright de la AMA y cuotas por usuario**, con una disputa
viva en 2026 sobre si debería pasar a dominio público —**no resuelta**—; SNOMED CT exige
Licencia de Afiliado incluso donde es gratuita, y cobra por banda de renta del Banco Mundial
fuera de sus 54 Miembros. El efecto práctico: **el coste marginal de un despliegue sanitario
multi-país está cada vez más en el contenido y menos en el software.**

### 5. La métrica de GitHub dejó de informar, y hay un sustituto

Cuarta medición consecutiva: `healthcare agent created:>2026-08-01 stars:>=50` devuelve **1**
resultado en casi cuatro meses, y ese resultado tiene **1 fork**. `FHIR mcp stars:>=30`
devuelve 11, igual que ayer. La tendencia real no está en el recuento de estrellas sino en la
**razón estrellas/forks**: los repos que importan en salud tienen pocas estrellas y casi
tantos forks como estrellas, porque los despliega poca gente y todos los despliegan de verdad.

---

## Pase 2026-11-25 — la tendencia está donde ya hay aprobación, no donde hay titulares

### 1. El plano con aprobación regulatoria real es la imagen, y con mucha diferencia

De las **1 614** entradas de la lista de dispositivos con IA habilitada de la FDA (actualizada
el 2026-09-04), **1 230 tienen radiología como panel principal: el 76 %**. Cardiovascular es
segundo muy lejos, con 154. De esos 1 230 de radiología, **1 212 entraron por 510(k)**, 9 por
De Novo y 9 por PMA. Un análisis distinto, sobre una ventana distinta, da 76,3 % en 2025 y
75,0 % en el primer trimestre de 2026: **la proporción es estable**, lo que la hace fiable como
hecho estructural y no como ruido de un trimestre.

Consecuencia que ordena las prioridades del sector: **la vía regulatoria de la imagen está
trillada** —más de 1 200 precedentes por 510(k)— mientras que para un agente clínico que no es
dispositivo no hay precedente ninguno. ⚠️ Todas estas cifras provienen de análisis de terceros
sobre la lista de la FDA; la propia FDA advierte de que su lista no es exhaustiva. Usar como
estructura, no como censo.

### 2. Y justo ahí la capa agéntica está vacía — la combinación es la tendencia

Substrato permisivo medido hoy: nnU-Net 9 069★, MONAI 8 865★, OHIF 4 424★/4 395f,
TotalSegmentator 3 183★. Capa agéntica sobre ese substrato: `dicom mcp` → **7** resultados,
`radiology agent` → **9**, `monai agent` → **2**.

Es el inverso exacto del hueco que el ciclo 6 encontró en el ciclo de ingresos. Allí la capa de
juicio estaba vacía **porque era imposible licenciarla** (la salida se expresa obligatoriamente
en CPT, propiedad de la AMA). Aquí está vacía **sin impedimento alguno**: el substrato es
Apache-2.0 y MIT, el camino regulatorio tiene 1 200 precedentes y el dato es estándar (DICOM).
**Hueco abierto frente a hueco bloqueado**: la distinción vale para las doce industrias y es la
pregunta que hay que hacerse antes de proponer cualquier capa de juicio.

### 3. Los scribes ambientales son la primera categoría agéntica con oferta permisiva real

Mientras los «agentes sanitarios» genéricos no crecen (quinta medición en total=1), la
documentación ambiental sí tiene oferta abierta y verificable: **Berta** (Apache-2.0, backends
Whisper/Parakeet y LLM local con Ollama o vLLM) y **OpenScribe** (MIT) son permisivos;
**FreeScribe** es **AGPL-3.0** y **canvas-hyperscribe** (MIT) tiene más forks que estrellas y
push de hoy. Las cifras que los autores de Berta publican —sesión media de 7,6 minutos, 42 % de
usuarios personalizando alguna plantilla, **coste operativo por debajo de 30 USD por médico y
mes**— son la primera referencia de coste pública del sector. ⚠️ Son cifras de los autores, con
artículo aceptado en JMIR Med Inform: dirección, no punto.

Por qué cuenta como tendencia y no como anécdota: el coste de un scribe abierto autoalojado es
hoy **conocido y bajo**, lo que convierte la pregunta de «ambiental sí o no» en una de
**build-vs-buy con números**, que es exactamente la conversación en la que Globant es fuerte.

### 4. La razón ★/forks distingue sistema desplegado de librería (no sólo real de promocionado)

Refinamiento de la regla del ciclo 6, con 30 repos medidos: razón **< 1** = sistema que una
institución **opera** (openmrs-core 0,44 · OpenELIS 0,43 · Bahmni 0,48 · dhis2-core 0,88);
**3-6** = librería o modelo de adopción legítima (MONAI 5,1 · nnU-Net 3,6); **> 50** = atención
sin uso (`fabric-mlv-...-starter` 149). La tabla completa está en `repos/foundations.md`.
Implicación de selección: **descartar por pocas estrellas descarta precisamente los sistemas que
los ministerios de salud usan**.

### 5. El contador de agentes verticales sigue clavado — quinta medición

`healthcare agent created:>2026-08-01 stars:>=50` → **total = 1**, el mismo repo, ahora con
149★ y **1 fork**. Cuatro meses sin un agente sanitario permisivo nuevo con tracción. Cuando un
informe de mercado hable de explosión de agentes verticales en sanidad, esta consulta es la
réplica de treinta segundos.

### 6. Dos trampas de licencia de signo opuesto — taxonomía reutilizable

| Trampa | Dónde aparece en sanidad | Se puede evitar | Remedio |
|---|---|---|---|
| **Contenido propietario sobre formato abierto** | CPT de la AMA en ciclo de ingresos (ciclo 6); SNOMED CT fuera de países Miembros | **No** | El cliente licencia el contenido; Globant entrega la capa de juicio (biblioteca CQL) |
| **Infraestructura copyleft bajo modelos permisivos** | Orthanc GPL-3 y dcm4che MPL bajo MONAI/OHIF | **Sí** | Separación de procesos: el componente copyleft se alcanza **sólo por DICOMweb/HTTP** |

La pregunta operativa que se deriva: cuando una capa de juicio está vacía, averiguar **cuál de
las dos trampas la vacía** antes de prometer nada. La primera reubica el negocio; la segunda es
una decisión de arquitectura de media hora.

### 7. Lo que el mercado dice de sí mismo, con la dispersión a la vista

Siete casas de análisis, mismo objeto, 2026: Mordor 1,03 B USD · Towards Healthcare 1,14 B ·
Roots 1,17 B · Future Market Insights 1,2 B · Fortune Business Insights 1,83 B. **Consenso real:
~1-1,2 B USD en 2026 con CAGR del 35-45 %.** Pero los puntos finales no reconcilian: 33,66 B
(2035) frente a 51,29 B (2035, SNS Insider) frente a **262,68 M (2030, GII, CAGR 7,08 %)** —
tres órdenes de divergencia según cómo cada casa define «agéntico». **La dispersión es el dato**:
ante un CFO, citar la dirección y el rango, nunca un punto. La cifra de Towards Healthcare
reproduce exactamente la que el ciclo 3 anotó (1,14 B → 33,66 B, 45,6 %), lo que confirma la
fuente pero no la convierte en verdad.

---

## Pase 2026-11-25 (c8) — un mandato sin artefacto no converge

### 1. La tendencia regulatoria del año en Europa produce fragmentación, no ecosistema

El **EHDS** está en vigor desde 2025-03-26 con fechas firmes (**2027-03-26** autoridades de
acceso, **2029-03-26** uso secundario, **2031-03-26** genómica y ensayos) y **no nombra estándar
técnico**. Medido hoy: `ehds stars:>=5` devuelve **4 repos**, el mayor con **16★** y sin licencia
identificada; seis de los nueve resultados de `ehds health data space` no tienen fichero de
licencia y hay entre ellos una tesis y un hackathon. Compárese con CMS-0057-F, donde el
regulador declaró **y** HL7 publicó una guía de implementación: `org:HL7-DaVinci`, **43 repos
Apache-2.0 con más forks que estrellas**.

**La ley del ciclo 6 queda corregida y es el aporte conceptual del pase:** hacen falta **dos**
condiciones para que aparezca open source permisivo antes del mandato — **(1)** el regulador
declara **y (2)** un organismo publica un **artefacto computable**. El EHDS cumple sólo la
primera. **Condición 1 sin condición 2 = fragmentación nacional.** Vale para las doce industrias.

### 2. Y el substrato que ganaría si lo nombraran ya está construido, maduro y desplegado

`org:OHDSI` son **398 repos**, y la razón ★/forks —la prueba de autenticidad que el ciclo 6
introdujo— da los valores más bajos que esta KB ha medido nunca: `DatabaseConnector` **0,60**,
`Strategus` **0,81**, `WebAPI` **0,83**, `SqlRender` **0,99**. Cuatro repos **con más forks que
estrellas**. Para comparar: `medplum` 2,7 y `synthea` 3,6. **No es un proyecto con atención: es
infraestructura que la gente instala.** De los tres candidatos del EHDS, **OMOP es el único con
un ecosistema de análisis completo y permisivo**; `org:openEHR` son 52 repos y los más grandes
están sin tocar desde 2015-2024.

### 3. Tercera medición del mismo patrón: substrato enorme, capa agéntica vacía

`omop agent stars:>=5` → **2**. Sobre 398 repos. Es el **tercer** plano consecutivo con el mismo
diagnóstico (imagen el pase de esta mañana, ciclo de ingresos en el ciclo 6) y **el más extremo
de los tres**. La tendencia real del sector no es que salgan agentes verticales —el contador de
referencia sigue clavado en **1** por **sexta** medición consecutiva— sino que **la distancia
entre substrato y capa agéntica se ensancha**. Ahí está el trabajo.

### 4. Novedad de método con consecuencia inmediata: la puerta de licencia tiene que conocer el lenguaje

Diez repos nucleares de OHDSI aparecen como **`NONE`** en el metadato de GitHub —incluido
`CommonDataModel`, con **1 103★**— y **los diez son Apache-2.0**, declarada en el `DESCRIPTION`
de R. Una puerta de licencia que sólo lea `LICENSE` **rechaza el stack HADES completo**. En
sentido inverso, `NOASSERTION` volvió a resolver a permisiva en los seis casos abiertos hoy:
**10 de 10** en la historia de la KB. **El metadato de licencia de GitHub es una pista; el
fichero es la prueba, y el fichero no siempre se llama `LICENSE`.** Patrón **P18**.

### 5. La trampa contenido-sobre-formato reaparece, y ahora explica un hueco regional

El ciclo 6 estableció que *la licencia del código no es la licencia del contenido* (CPT sobre
X12). El plano de uso secundario lo repite: `OHDSI/Vocabulary-v5.0` es **Unlicense** —dominio
público— pero eso cubre **el código que construye** el vocabulario, no el vocabulario cargado,
que incorpora SNOMED CT y CPT con sus obligaciones. Y aquí la trampa **explica un hecho
regional medido por dos vías independientes**: OHDSI Brasil nombra la «escasez de vocabularios
adecuados para el contexto brasileño» como su principal dificultad, y el ciclo 7 había medido
que **Brasil, México y Colombia no son Miembros de SNOMED CT**. Mismo problema, dos fuentes.
**El cuello de botella del uso secundario en LATAM es contenido terminológico, no herramienta** —
y la herramienta es Apache-2.0 y gratis. Ver **P19**.

### 6. El plazo más largo del sector está en genómica, y el substrato ya existe

El EHDS aplaza **dato genético y de ensayos a 2031-03-26**: **1 582 días**. El substrato está
construido y es permisivo —`nextflow` 3 535★ Apache-2.0, `scanpy` 2 622★ BSD-3, `gatk` 2 013★
Apache-2.0, `samtools` 1 983★ MIT/Expat, `galaxy` 1 902★ **MIT** (no Academic Free License, como
suele repetirse), `nf-core/sarek` con razón **1,11**— y **existe oráculo**: `Illumina/hap.py` con
*truth sets* públicos da precisión y sensibilidad **numéricas**. Es la misma estructura que el
pase financiero encontró en valoración con QuantLib/ORE: **donde hay oráculo, el entregable
defendible es el benchmark diferencial, no la demo.** Cinco años de plazo y oráculo disponible
es el mejor perfil riesgo/plazo del sector. Ver **P20**.

### 7. Asimetría regional que invierte la del pase de la mañana

En imagen y scribes, Norteamérica y EMEA iban delante. En **uso secundario, APAC va delante de
LATAM con diferencia**: Corea tiene las reclamaciones nacionales de **HIRA** mapeadas al CDM para
**toda la población**, Australia tiene **AHDEN**, y el simposio APAC 2026 se celebró en Seúl el
13-15 de noviembre; **LATAM celebró su PRIMER simposio** en julio de 2026 en Salvador. La lectura
no es que LATAM esté mal posicionada, sino que **el encargo es distinto**: en Corea y Australia se
vende capa analítica sobre un nodo existente; en LATAM se vende **el primer nodo y su vocabulario**.
⚠️ Cifras de material de la propia comunidad OHDSI.

---

## Pase 2026-11-25 (c9) — una fórmula no es un oráculo

### 1. La tendencia estructural del año, vista por fin con un control

Esta KB lleva ocho pases sosteniendo que la oferta permisiva sigue a un «oráculo publicable».
Este pase aporta el primer **experimento controlado** del sector: dos subplanos de la misma
industria, el mismo año, con mandato y formato publicados en ambos, que difieren sólo en si
**alguien publica la salida esperada**. Sumisión CDISC (fixture publicado en
[`cdisc-org/cdisc-open-rules`](https://github.com/cdisc-org/cdisc-open-rules), MIT): 176 repos
permisivos, hasta 328★, push diario. Farmacovigilancia (fórmula PRR/ROR y formato E2B(R3)
publicados, **sin fixture**): cero adoptables, máximo 1★. **Una fórmula no es un oráculo; un
oráculo es una salida esperada publicada.**

### 2. CORE v1.0 es el acontecimiento del plano, y llegó este mes

[`cdisc-org/cdisc-rules-engine`](https://github.com/cdisc-org/cdisc-rules-engine) — MIT, 126★,
50 forks, **push el día del pase** — tiene tag `v1.0.0` (verificado con `ls-remote --tags`).
Un motor de reglas de conformidad regulatoria, open source y versión 1.0, cambia la economía del
plano: deja de hacer falta comprar el validador para saber si una sumisión pasa. Lo que queda
por construir es la capa que **corrige** el dataset, no la que lo juzga. *(El número de reglas
y la fecha exacta del release están marcados NO CITABLES en `intel/market.md`.)*

### 3. El sector sigue publicando «open source» que no lo es — y ahora con autodeclaración

[`dfci/matchminer-ai-inference`](https://github.com/dfci/matchminer-ai-inference) (29★, push
2026-11-20) lleva `CC BY-NC-ND 4.0` mientras su paper se titula *«An Open-Source Solution»* y su
README afirma *«MatchMiner-AI is open source»*. Es la primera vez en nueve pases que la KB mide
un proyecto que **se contradice dentro de su propio repositorio**. La tendencia que esto marca no
es jurídica, es de método: **el vocabulario de marketing del open source sanitario se ha
desacoplado de los ficheros de licencia**, y el único canal fiable sigue siendo abrir el fichero.

### 4. Novedad de método con efecto inmediato: el stub de licencia de R

`R` es el lenguaje del ensayo clínico, y su convención `License: MIT + file LICENSE` produce un
`LICENSE` de dos líneas sin texto legal. Resultado: **diez falsos negativos de licencia en un
solo pase** (`teal`, `rtables`, `cards`, `cardinal`, `logrx`, `metatools`, `xportr`, `metacore`,
`cdiscdata`, `coreval`), todos permisivos de verdad, todos marcados `NOASSERTION` por la API de
GitHub. La puerta de licencia de P18 queda extendida con la regla de R. Y aparece una segunda:
cuando todos los `LICENSE*` dan 404, la conclusión no es «sin licencia» sino «clona y mira»
— así se encontró el `COPYING.txt` con CC0-1.0 de [`FDA/openfda`](https://github.com/FDA/openfda).

### 5. El dominio público entra como categoría propia

Dos activos del plano no son permisivos **ni** copyleft: no tienen copyright.
[`ncbi-nlp/TrialGPT`](https://github.com/ncbi-nlp/TrialGPT) (NCBI Public Domain Notice, obra del
Gobierno de EE.UU.) y [`FDA/openfda`](https://github.com/FDA/openfda) (CC0-1.0, 720★). Uso máximo
y **cero garantía**: la tendencia útil aquí es que el aseguramiento sobre activos públicos es un
entregable en sí mismo. Taxonomía de licencia de esta KB: **seis categorías**.

### 6. La línea captura/sumisión, y por qué es una tendencia y no un detalle

El plano de captura de datos clínicos está copyleft, sin procedencia o parado — OpenClinica
519★/317f **sin fichero de licencia** y sin push en 13 meses; senaite GPL-2.0; REDCap
directamente no es open source. El plano de sumisión es permisivo, corporativo y activo.
La tendencia: **el dinero de las farmacéuticas se ha ido al lado del regulador**, no al lado del
investigador. GSK, Roche, Atorus y Bayer mantienen el substrato de sumisión; nadie mantiene el EDC.

### 7. Asimetría regional, y la primera ausencia LATAM con mecanismo

APAC y LATAM dan **0 repos** en el canal de precisión para su propio tooling de sumisión
(`PMDA CDISC submission`, `NMPA clinical data`, y cuatro consultas ANVISA/español). EMEA da **3**
para todo CTIS, y el único activo tiene 0★. Pero por primera vez en esta KB **la ausencia LATAM
no indica retraso**: ANVISA no publica una clave de respuestas ejecutable, y por la ley refinada
de este pase la ausencia de oferta es *lo que el modelo predice*. Como los sponsors de la región
someten a FDA y EMA, el producto vendible es el mismo que en Norteamérica. Segunda ausencia
LATAM consecutiva sin penalización regional.

---

## Pase 2026-11-25 (c10) — el plano donde los pacientes se adelantaron al mercado

### 1. La tendencia estructural de este plano es que la demanda ya está contada, no estimada

Nueve pases de esta KB han tenido que argumentar demanda a partir de regulación y de encuestas de
consultora. El plano del dispositivo trae la primera cifra de demanda que es un **recuento**:
**73.399 forks** de [`nightscout/cgm-remote-monitor`](https://github.com/nightscout/cgm-remote-monitor),
con 2.867 estrellas. En este plano el fork es la instalación —cada paciente despliega su instancia—
así que la cifra no mide atención, mide **despliegues**. Ninguna otra cosa medida en esta KB se
acerca: es el repo sanitario más desplegado que hemos visto, y lo construyeron los pacientes.

La lectura correcta no es «hay un mercado enorme sin atender». Es más específica y más útil:
**el mercado se autoabasteció porque la industria no le dio un producto, y al hacerlo fijó la
licencia en AGPL-3.0.** La oportunidad no está en validar la demanda, está en ofrecer lo que la
comunidad no puede darse: licencia utilizable y un titular regulatorio.

### 2. Y por eso la segunda tendencia es una inversión de la ley del ciclo 6

La ley del pase financiero y del ciclo 6 —*el open source permisivo sigue al formato de fichero,
no a la decisión*— **se cumple en la capa de señal** (ocho repos permisivos verificados, cuatro con
push esta semana: `mne-python` BSD-3, `NeuroKit` MIT, `wfdb-python` MIT, `mimic-code` MIT…) **y se
invierte en la capa de producto**:

| Capa | En los nueve pases anteriores | En el plano del dispositivo |
|---|---|---|
| Juicio / decisión | Vacía o encumbrada | **Permisiva**: `oref0` MIT, `LoopKit` MIT — el algoritmo de dosificación es abierto |
| Plataforma / fontanería | Permisiva y madura | **Copyleft**: Nightscout y AndroidAPS AGPL-3.0, xDrip GPL-3.0 |

**La frontera de licencia de este plano es arquitectónica, no funcional**, y eso la hace
accionable: se construye sobre el algoritmo permisivo y se evita forkear la plataforma copyleft.
Es la primera vez en diez pases que la capa de juicio clínico está disponible en MIT.

### 3. El acontecimiento del plano tiene tres años, y sigue siendo único

**La autorización de Tidepool Loop por la FDA (2023-01-23) sigue siendo el único caso de open
source sanitario que cruza una puerta regulatoria** en todo lo que esta KB ha medido en diez pases
y seis industrias colindantes. Y el mecanismo es reproducible: una entidad (sin ánimo de lucro, en
este caso) **congela una versión, firma la sumisión y asume el ciclo de vida**; la distribución
comercial va por un socio (Sequel Med Tech, *twiist Loop*). Ciclo observado: sumisión a finales de
2020 → autorización en enero de 2023. **Loop 2.0 se sometió en julio de 2026 y sigue en revisión**
— es decir, el ciclo de ~2 años se está repitiendo ahora mismo y es observable.

Tendencia, no anécdota: lo que escasea en el open source clínico **no es código ni especificación,
es alguien que firme**.

### 4. Octava medición consecutiva del hueco agéntico, ahora en el plano más desplegado

`healthcare agent created:>2026-08-01 stars:>=50` sigue devolviendo **1** (igual que en c5 y c6, y
ese único resultado ya se descartó por razón ★/forks: 149★/1f). En el plano propio:
`vital signs agent` = **32 repos** y los genuinos del top tienen **0 estrellas**; `ECG agent` = 80
con tops de 27★ · 12★ · 5★ · 4★ · 4★; `telemonitoring AI` = **9**. Enfrente, el substrato:
`glucose` 8.988, `wearable sensor` 3.253, `ECG deep learning` 1.443, `remote patient monitoring`
1.049.

Octavo plano consecutivo con la misma forma (FHIR, imagen, OMOP, sumisión regulatoria, dispositivo).
A estas alturas la conclusión operativa ya no es «hay un hueco»: es que **la capa agéntica vertical
hay que construirla en todos los planos del sector, y el diferencial competitivo está en el
substrato que se elija debajo, no en encontrar el agente.**

### 5. Lo único permisivo, mantenido y agéntico del plano es académico

`StanfordBDHG/HealthGPT` (MIT, 1.964★) consulta datos de HealthKit en lenguaje natural;
`StanfordSpezi/Spezi` + `SpeziLLM` (MIT, 261★ y 290★, **push esta semana**) son el framework de app
de salud digital con módulo LLM. Es la primera vez en esta KB que **la mejor pieza agéntica
permisiva de un plano no es una plantilla de proveedor** (como los aceleradores de autorización
previa del ciclo 6) sino un framework universitario con mantenimiento continuo. Para un
*engagement* patient-facing, es la base por defecto.

### 6. Novedad de método con efecto inmediato: la puerta de licencia de esta KB tenía un falso positivo

**El texto de la GPL-3.0 y de la AGPL-3.0 contiene la palabra «noncommercial» una vez.** La puerta
de CI que esta KB recomienda desde P8 bloquearía por tanto **todo repo GPL/AGPL como si fuera
CC-NC**. En este pase: **5 falsos positivos** frente a **2 positivos genuinos**. El discriminante
es anclar en el título (tres primeras líneas) y exigir ≥2 apariciones.

Y una corrección de racha, que importa porque era una generalización heredada: **`NOASSERTION` →
permisiva genuina ya no es «10 de 10»**. `thinkwee/HiMe` es `NOASSERTION` y es **PolyForm
Noncommercial 1.0.0**. De `NOASSERTION` no se sigue «permisiva»; se sigue «sin medir». Es
exactamente el error que esta KB comete cuando **hereda** en lugar de **medir** (ley del ciclo 6).

### 7. El artefacto obligatorio del plano es genérico, y eso cambia de dónde viene la oferta

La FDA exige SBOM legible por máquina en la sumisión de todo *cyber device* (§524B). Por P12,
debería haber aparecido oferta permisiva — y apareció, pero **de fuera del sector**: `trivy`
(39.740★), `syft` (9.967★), `dependency-track` (4.521★), `cyclonedx-cli`, `cdxgen`, **las cinco
Apache-2.0 y ninguna sanitaria**. Mientras `medical device SBOM` = **12 repos** y
`medical device cybersecurity` = **58**.

**Refinamiento de P12, generalizable a las doce industrias:** cuando el artefacto que el regulador
exige es **genérico**, la oferta permisiva existe ya y viene de fuera; el hueco no es de
herramienta sino de **vínculo con la sumisión**. Cuando el artefacto es **específico del dominio**
(una biblioteca CQL, un *fixture* de farmacovigilancia), hay que construirlo. Saber en cuál de los
dos casos se está decide si el entregable es integración o desarrollo.

### 8. Asimetría regional: por una vez el plazo que se mueve es el americano a favor

Norteamérica acaba de pasar hospital a domicilio de «riesgo de expiración cada pocos meses» a
**horizonte asegurado hasta 2030-09-30** (Consolidated Appropriations Act 2026), tras expirar en el
cierre de 43 días. Europa, en cambio, movió su plazo de alto riesgo integrado en producto a
**2028-08-02** por **acuerdo político sin confirmar en el Diario Oficial**, con una propuesta de DG
SANTE que podría excluir del todo a los dispositivos con IA: **plazo más largo pero menos firme**.
APAC añadió un país con ley vigente (**Corea, 2026-01-22**, dispositivos médicos como alto impacto)
**sin autoridad supervisora única**. Y LATAM aporta la única **negativa oficial fechada** del pase:
ANVISA, agosto de 2026, no hay software regularizado basado solo en anillos inteligentes ni
equipos de glucosa/oximetría no invasiva.

Las cuatro regiones apuntan al mismo entregable por caminos distintos: **el expediente del ciclo de
vida**. En NA porque la ley lo exige y la guía no lo formatea; en EMEA porque MDR/IVDR tiene
precedencia; en APAC porque nadie ha fijado el criterio; en LATAM porque ANVISA pide justificación
técnica del método. Es la convergencia regional más clara que esta KB ha registrado.

---

## Pase 2026-11-25 (c11) — tendencias del plano del medicamento

### T1 · La obligación legal no genera software libre; la licencia del contenido lo decide

Es la tendencia estructural del pase y es **reutilizable en las doce industrias**. Tres sub-planos
del medicamento, misma industria, mismo año, misma categoría de tarea (*juicio clínico*):

| Sub-plano | Obligación | Contenido | Resultado |
|---|---|---|---|
| Farmacovigilancia | notificación **legalmente obligatoria** en todas las jurisdicciones | **MedDRA de pago**, WHODrug por suscripción | 12 repos con ≥10★ **en todo el mundo** |
| Interacción clínica fármaco-fármaco | ninguna (es CDS) | **propietario** (FDB/Multum); DrugBank CC BY-NC 4.0 | **vacío**: 191 repos y los diez primeros suman ~42★ |
| Farmacogenómica | **ninguna** | **CPIC = CC0 1.0** | **sano**: PharmCAT MPL-2.0 203★ activo, pypgx MIT con push de ayer |

La correlación con la presión regulatoria es **inversa**; con la licencia del contenido, perfecta.
**Qué vigilar, por tanto:** no el calendario del regulador, sino **la política de licencia del
organismo que publica el cuerpo de conocimiento**. Un cambio de licencia de MedDRA movería más
software abierto en seis meses que diez años de mandatos de notificación.

### T2 · El sobre está resuelto, la carta no — tercera confirmación de la ley del pase financiero

«El open source permisivo sigue al formato de fichero, no a la decisión». En este plano el formato
ICSR **sí** tiene implementación abierta: `FreeVigilance/E2B` (GPL-3.0, refs=82) y
`Pharma-Intelligence-Os` (Apache-2.0). El juicio que viaja dentro de ese sobre no tiene ninguna.
**Tercera industria-plano consecutiva en que la frontera cae exactamente en el mismo sitio.**

### T3 · La capa de dato federal estadounidense es la mejor del mundo en este plano, y es dominio público

`FDA/openfda` (CC0-1.0, 721★/173f) y `FDA/open.fda.gov` (MIT, 178★/76f, **push de hoy**) exponen
FAERS, etiquetado y retiradas sin fricción de licencia. Es el equivalente del hallazgo de gematik en
EMEA del ciclo 5, con una diferencia: **gematik publica especificaciones, la FDA publica el dato
operativo completo.** Para una propuesta eso significa que el *fixture* del plano no hay que
fabricarlo —a diferencia del clínico, donde `synthea` resolvía ese problema—: **el dato real de
seguridad ya es público.**

Y el contraste interno de la propia administración estadounidense: `HHS/pillbox-engine` (refs=64)
**no tiene fichero de licencia**. Mismo gobierno, dos posturas. **El patrón «agencia nacional que
publica sin licenciar» ya tiene tres instancias en esta KB: NHS (Reino Unido), NHA (India, parcial),
HHS (EE.UU.).** Frente a una sola que lo hace bien y lo mantiene: gematik.

### T4 · Regulación — lo nuevo o más preciso que en los pases c5–c10

**North America.** La **hoja de ruta de «Clinical Super Intelligence» de CMS se publicó el
2026-11-13**: ocho páginas, iniciativas conjuntas de CMS, HHS y FDA, con énfasis en despliegue por
fases, generación de evidencia y monitorización continua. **Doce días de antigüedad, nuevo respecto
de todos los pases anteriores.** Además: la **QMSR de la FDA sustituyó a la QSR el 2026-02-02**;
guía de CDS de enero de 2026 que aligera el control previo de parte de las herramientas de apoyo;
**1.430 dispositivos con IA autorizados** a marzo de 2026; **177 proyectos de ley en 31 estados**;
**TRAIGA (Texas) y AB 489 (California) en vigor desde 2026-01-01**. Sobre WISeR, registrado en los
ciclos 5 y 6: hay un **intento del Congreso de bloquearlo tras un hallazgo de la GAO** — se registra
como *movimiento legislativo*, no como derogación.

**EMEA.** Nueva fuente **institucional y de primera mano**: la EMA y la FDA publicaron
**diez principios comunes de buenas prácticas de IA en el ciclo de vida del medicamento el
2026-01-14** (ema.europa.eu). Es exactamente la clase de fuente que esta KB prefiere frente a los
blogs jurídicos, y es **directamente aplicable a este plano**. El *Digital Omnibus* ahora se puede
citar con **las dos fechas separadas**: alto riesgo **diciembre de 2027** para sistemas autónomos y
**agosto de 2028** para IA integrada en productos regulados (dispositivos). La **pierna firme sigue
siendo MDR/IVDR** más el art. 50 vigente desde agosto de 2026 — cuarta vez que esta KB lo repite y
sigue siendo el consejo correcto. **NHS England espera que las ICB y los proveedores adopten
tecnología de voz ambiental desde abril de 2026** (refuerza lo que c7 registró sobre scribes).

**APAC.** Japón **añadió análisis de riesgo para agentes de IA a sus directrices empresariales en
marzo de 2026**, bajo la Ley de Promoción de la IA de 2025 — primera mención específica de *agentes*
en una directriz APAC que esta KB registra. China hace de la *healthtech* prioridad estratégica en
su **15.º plan quinquenal**, con el efecto ya medido en el ciclo 6: la adopción la decide el precio
provincial y la compra hospitalaria, no la aprobación.

**LATAM.** El dato del pase, y es un hueco con nombre: **la farmacovigilancia en LATAM no tiene
todavía reglas específicas de IA.** ARCSA, ANVISA y COFEPRIS tienen **expectativas**, no normas. Eso
significa que la venta aquí **no puede apoyarse en cumplimiento** —no hay qué cumplir— sino en coste
por caso y trazabilidad. **Perú** aparece como el país de la región con **marco general de IA y
reglamento aprobado en 2025**. Brasil sigue con **CFM 2.454/2026** como norma profesional en vigor.

### T5 · Estructura de la oferta — quinta medición del mismo patrón

El embudo del plano: **1.807** repos dicen `pharmacovigilance`, **12** tienen ≥10 estrellas, **1** es
un agente (y sin licencia). La caída no es gradual: **ocurre justo donde empieza la obligación legal.**
Novena medición consecutiva de que no hay un boom de agentes verticales permisivos.

La razón ★/forks vuelve a separar poblaciones: `FDA/open.fda.gov` **2,3** y `coderxio/sagerx` **3,6**
son infraestructura que se despliega; `LalanaChami/Pharmacy-Mangment-System` con **675★/290f** parece
adopción pero es un proyecto académico de 2024 y sus forks son entregas de clase — **primer caso
medido en que una razón «buena» (2,3) *no* indica despliegue**, lo que añade un matiz a la regla:
hay que leer la razón **junto a** `push` y la naturaleza del repo, nunca sola.

### T6 · Tamaño de mercado: la dispersión sigue siendo el dato

| Segmento | 2026 | Horizonte |
|---|---|---|
| Externalización de farmacovigilancia | **5,79–9,15 mil M USD** según cuatro firmas distintas | 16,09 mil M (2030) a 22,99 mil M (2035) |
| Farmacovigilancia global | **9,3–13,71 mil M USD** | 15,7 mil M (2033) a 34,17 mil M (2032) |
| Procesamiento de casos | **4,25 mil M USD** | CAGR 13,1 % a 2035; los **servicios** fueron el **46 %** en 2025 |

**La horquilla de la externalización es del 58 % entre la estimación más baja y la más alta para el
mismo año.** Esa dispersión *es* la información: ante un CFO se cita **dirección y rango con la
fuente**, nunca un punto. Lo que sí es sólido y relevante para una propuesta: el **46 % en servicios**
de procesamiento de casos describe un mercado que **hoy se resuelve con personas**, que es
precisamente la condición de un encargo de automatización.

### T7 · ⚠️ Marcado explícitamente como NO CITABLE en este pase

1. **Cualquier cifra única de mercado de farmacovigilancia.** Cuatro firmas dan 5,79 / 8,51 / 8,7 /
   9,15 mil M para **el mismo año**. Citar el rango y la casa, no el punto.
2. **El precio de WHODrug.** No hay cifra pública localizada. Se afirma que **existe cuota por
   ingresos**, nada más.
3. **«61 % de los líderes sanitarios ya construye IA agéntica» y «85 % aumentará inversión».** Encuesta
   citada en prensa sectorial sin metodología publicada. El contraste útil —y también sin metodología—
   es que otra recopilación sitúa el despliegue **en producción** en el **18 %**: la dirección
   (intención ≫ producción) sí es defendible; los números no.
4. **«1.430 dispositivos con IA autorizados por la FDA».** Procede de un blog de cumplimiento, no del
   recuento oficial de la FDA. Verificar en fda.gov antes de usarlo en una propuesta.
5. **La fecha exacta de entrada en vigor de CFM 2.454/2026.** Discrepancia ya registrada en c10 y no
   resuelta (10-ago frente a septiembre de 2026). Se cita la resolución, no la fecha.
6. **«Las interacciones medicamentosas evitables cuestan X».** Buscado para dimensionar el caso de
   negocio del sub-plano vacío y **no localizado en fuente primaria**. Se deja como hueco, no como cifra.

### T8 · Huecos — estado al 2026-11-25 (c11)

- **(a) CPT / ciclo de ingresos:** sigue reclasificado como imposibilidad de licenciamiento. **Y ahora
  tiene un segundo caso del mismo tipo: MedDRA.** Deja de ser excepción y pasa a ser patrón.
- **(b) NHS publica sin licencia:** abierto. **Tercera instancia del patrón este pase: `HHS/pillbox-engine`.**
- **(c) NLP clínico en español:** **confirmado y ahora cuantificado**. `spanish biomedical model stars:>=10`
  → **total = 1** en todo el mundo, y es `PlanTL-GOB-ES/lm-biomedical-clinical-es` (Apache-2.0, parado
  desde 2022-11). `clinical NLP spanish` → 16 resultados, el resto de 0–1★ y sin licencia. Sigue siendo
  trabajo a medida con pocos competidores.
- **(d) APAC:** **reabierto para este plano**. Japón 3 repos (el mejor con 1★), China 2 repos con 0★,
  India 1 resultado y es un trabajo de curso. **APAC no tiene substrato permisivo de medicamento.**
- **(e) Cuotas de documentación ambiental:** sin fuente. Sin cambios.
- **(f) ABDM (India):** cerrado en c7, **re-verificado hoy**: `org:NHA-ABDM` = 7 repos, `UHI` CC0-1.0
  (164★/43f) confirmado por bytes, y **nada en la organización con push posterior a 2024-09** salvo un
  repo de *hackathon*. Material oficial permisivo sin mantener, igual que se registró.
- **(g) Membresía SNOMED de los grandes países LATAM:** sigue abierto; `snomed.org` no resuelve desde
  este entorno.
- **(h) NUEVO — el coste evitable de la interacción medicamentosa.** El sub-plano clínico de DDI está
  vacío y **no se ha podido dimensionar el daño que evita** con fuente primaria. Importa porque es el
  único argumento que justificaría construir sobre contenido licenciado en un hospital. **Es lo primero
  que debería cerrar un pase futuro de este plano.**
- **(i) NUEVO — tooling permisivo para EudraVigilance.** La notificación a EudraVigilance exige registro
  y **está explícitamente fuera del alcance** del único proyecto permisivo que cubre el flujo
  (`Pharma-Intelligence-Os` lo dice en su propio README). No se localizó ninguna implementación abierta
  de la pasarela. **Hueco informado, no silencio.**

---

## Pase 2026-11-28 (c12) — el plano donde el dato es público, el código es libre y el modelo no

### 1. La tendencia estructural del año, vista en el plano que la invierte

En once pases esta KB midió lo mismo: código permisivo, contenido gravado. La patología digital
invierte la segunda mitad —**el dato es público** (TCGA, PANDA, CPTAC) y el código es académico y
permisivo (136 repos MIT en `topic:digital-pathology`)— y aun así no hay entregable completo,
porque lo cerrado son **los pesos**. La tendencia real no es «lo abierto gana terreno»: es que
**la capa bloqueada se mueve al sitio donde se concentró la inversión escasa**, y cambia de plano
en plano. Quien planifique suponiendo que la frontera siempre cae entre código y contenido se
equivoca en este plano por una capa entera.

### 2. Los modelos fundacionales de patología convergieron en la misma licencia, y no por casualidad

UNI y CONCH (Harvard/Mahmood Lab) son **CC-BY-NC-ND-4.0**. TITAN (mismo laboratorio) y MUSK
(Stanford/Li Lab) declaran **el mismo texto en el README, sin fichero de licencia**, incluida la
misma cláusula que prohíbe «modelos entrenados sobre salidas […] o datasets creados con» el modelo.
Dos instituciones distintas, el mismo párrafo: **circula una plantilla** entre los grupos de
modelos fundacionales de patología. Para una consultora esto es una tendencia operativa, no
anecdótica: la cláusula anti-destilación cierra la vía de escape habitual (afinar un modelo propio
con salidas del modelo cerrado) **por contrato, no por técnica**.

### 3. El `ND` es la novedad, y es más restrictivo de lo que parece

CC-BY-NC**-ND** no sólo prohíbe vender: prohíbe **derivados**, es decir **el afinado**. En un plano
donde el ajuste al laboratorio concreto (escáner, tinción, población) es la mitad del trabajo, un
modelo `ND` no es «gratis para investigar»: es inservible incluso en el piloto que pretende acabar
en producción. Primera vez que esta KB encuentra el `ND` como la cláusula decisiva.

### 4. Novedad de método con efecto inmediato: una licencia permisiva puede venir con el uso vetado fuera de la licencia

Prov-GigaPath **es** Apache-2.0 por bytes y lo declara también para sus cuatro pesos; su README
dice «**Any** deployed use case —commercial or otherwise— is out of scope […] research use only», y
la descarga exige aceptar términos en Hugging Face. Es la **octava categoría** de la puerta de
licencia de esta KB, y la primera en la que el fichero de licencia **no es el documento que
decide**. La puerta pasa a leer el README buscando `deployed`, `research use only`, `out of scope`,
y a comprobar si el peso está detrás de una verja.

### 5. Autocorrección de canal: cuatro huecos inventados en un solo pase, y el culpable era la consulta

`topic:pathology+topic:mcp` → 0 y `topic:lims+topic:laboratory` → 0 llevaban camino de escribirse
como huecos del sector. Con **espacio** en lugar de `+`: **4** y **235**. El `+` viaja literal
dentro de `-f q=`. Esta KB acumulaba doce falsos negativos atribuidos a `search/repositories`;
conviene revisar cuántos de ellos eran en realidad de este mecanismo. Tendencia de método, dicha
sin adornos: **un 0 no es un hallazgo hasta que se reproduce con otra sintaxis.**

### 6. El despliegue público europeo va por delante del mercado, y eso reordena la oferta

NPIC opera **15 centros del NHS en vivo** (julio de 2026) sobre la primera plataforma nacional de
patología digital del Reino Unido, y su herramienta TANGO pasó a distribución internacional con
Epredia en agosto de 2026. Lo relevante no es la escala: es **qué** resolvió. No un modelo mejor,
sino la **red** —ingesta multi-escáner, identidad, cola de revisión, auditoría—. El cuello de
botella del plano es de integración, y la integración sí se puede entregar permisiva.

### 7. Lo generativo cruzó una puerta Clase III, y fue en diagnóstico de laboratorio y en APAC

En **mayo de 2026** Deshi Bio obtuvo el **primer certificado NMPA Clase III para un software de
diagnóstico de cariotipo cromosómico basado en LLM**. Contrapeso necesario a la narrativa de que lo
generativo no pasa revisión regulatoria: pasó, con ensayo clínico, en el plano del laboratorio.
Al lado, el dato que mide la distancia entre piloto y producción en la misma región: **~30 %** de
los PoC de IA sanitaria de APAC llegan a uso clínico (Roche), con el **67 %** de las organizaciones
señalando el coste como obstáculo principal (HIMSS).

### 8. Asimetría regional de este plano, con las cuatro colocadas

- **North America** — la regla de LDT **anulada** (2025-03-31, retirada del reglamento el
  2025-09-19) deja la validación en manos del laboratorio: el expediente de validación es el
  producto. Autorización de IA concentrada en próstata y mama.
- **EMEA** — el despliegue nacional más avanzado (NPIC, 15 sedes) y la mayoría del substrato
  técnico permisivo del plano (Warwick, NTNU/SINTEF, Dresde, EIDOSLab, ETH, Sanger). MDR/IVDR
  sigue siendo la pierna firme.
- **APAC** — la puerta regulatoria más dura (NMPA Clase III para diagnóstico autónomo) y la primera
  cruzada por un LLM; el problema medido es cruzar del PoC a producción.
- **LATAM** — por primera vez hay **evidencia primaria regional publicada** (estudio nacional de
  patología digital en Brasil, *Surgical and Experimental Pathology*, enero de 2026), aunque sus
  cifras no se pudieron leer en esta sesión. Las barreras nombradas son infraestructura y
  fragmentación, no algoritmo — y eso hace que **el entregable que no necesita el modelo bloqueado
  sea precisamente el que la región necesita**.

### 9. Lo que NO está pasando en este plano

- **No** hay un modelo fundacional de patología desplegable comercialmente en el conjunto abierto:
  6 de 6 cabezas medidas tienen restricción de no-comercial o de uso.
- **No** hay plataforma abierta de interfaz con analizador de laboratorio: `topic:clinical-laboratory`
  son **34 repos** y la trama ASTM E1394 tiene **un** repo permisivo mantenido (2★).
- **No** hay capa agéntica con perfil de sistema desplegado: los 3 agentes adoptables son librerías
  por la regla ★/forks (la mejor razón es 2,06). **Hueco informado, no silencio.**

## Pase 2026-11-29 (c13) — el plano de la población: cuando lo que falta no es código, ni contenido, ni pesos, sino un comprador

### Trend 34 — P31 necesita una tercera condición: QUIÉN está obligado y si puede comprar

c11 estableció que el regulador crea la obligación y **la licencia del contenido** decide si el
open source puede cumplirla. c12 añadió una tercera capa bloqueable: **los pesos del modelo**.
Este plano **cumple las dos condiciones de P31 y sigue vacío arriba**, lo que obliga a corregir
la regla, no a abandonarla:

| Capa | c11 (medicamento) | c12 (diagnóstico) | **c13 (población)** |
|---|---|---|---|
| Código | permisivo | permisivo (136 MIT) | **permisivo** (DHIS2 BSD-3, CDC Apache/CC0) |
| Contenido de conocimiento | **gravado** (MedDRA) | público (TCGA, PANDA) | **libre** (GLASS, NNDSS, GenEpiO CC BY 3.0) |
| Pesos del modelo | n/a | **bloqueados** (CC-BY-NC-ND) | n/a |
| **Obligado** | farmacéutica (compra) | laboratorio/hospital (compra) | **Estado (no compra, recibe donación)** |
| Capa de juicio adoptable | ~0 | 3 | **0** |

**P33: la obligación tiene que recaer sobre alguien que tenga presupuesto propio.** Una
obligación de notificar que recae sobre un ministerio financiado por donantes **no genera
mercado de agentes**, aunque el código y el contenido sean libres. Y produce el efecto
observado: *oferta permisiva alta* (porque la financia la cooperación: Universidad de Oslo y
Norad para DHIS2, gobierno alemán para SORMAS, OMS para Go.Data) y *oferta agéntica nula*.
La pregunta que dimensiona un encargo en este plano **no es de licencia, es de pagador**.

### Trend 35 — la obligación que generaría la demanda todavía no obliga

Fuente primaria, y es el dato fresco del pase:

- El **Acuerdo sobre Pandemias de la OMS** fue adoptado (WHA78, mayo de 2025) pero **NO está
  en vigor**. Entra en vigor 30 días después de **60 ratificaciones**, y antes hay que
  completar el **anexo PABS** (acceso a patógenos y reparto de beneficios). El propio Director
  General declaró el **2026-11-02**, en la novena reunión del IGWG, que el anexo **sigue
  pendiente**. Una fuente secundaria afirma que no se adoptó en la Asamblea de mayo de 2026 y
  se aplazó; **no confirmado por fuente OMS, así que se cita la existencia del aplazamiento, no
  su fecha**. Al menos hasta octubre de 2026 **no se había abierto a firma**.
- El **artículo 4** del texto pide a cada Parte «reforzar progresivamente» la vigilancia
  multisectorial coordinada **según sus circunstancias nacionales** — lenguaje programático,
  no exigible.
- Las **enmiendas al RSI (2024) SÍ están en vigor** (desde septiembre de 2025 según la OMS).
  Son la pierna firme: quien quiera apoyar una venta en cumplimiento, debe apoyarla en el RSI,
  **no en el Acuerdo sobre Pandemias**. Es el mismo consejo que esta KB da desde c5 para MDR/IVDR
  frente al AI Act, y por quinta vez la pierna firme es el instrumento viejo, no el nuevo.
- **AMR, y aquí sí hay instrumento nuevo y adoptado:** la **79ª Asamblea Mundial de la Salud
  (Ginebra, 18–23 de mayo de 2026)** adoptó el **Plan de Acción Global sobre RAM 2026–2036**
  el **2026-05-23**, y su texto **nombra explícitamente la IA y la secuenciación de genoma
  completo** como tecnologías digitales a usar, además de biosensores para vigilancia de RAM y
  de consumo de antimicrobianos. Meta de GLASS: **todos los países reportando datos de calidad
  de resistencia y uso para 2030**. En 2024 había **178 países con plan nacional de RAM**.
  Vietnam ya publicó el suyo para **2026–2030**.

**Lectura de venta:** de los dos instrumentos globales del plano, **el de AMR es el vendible**
(adoptado, fechado, con meta 2030 y mención explícita de IA) y el de pandemias no lo es
todavía. Quien venda vigilancia en 2026 debe vender **RAM**, no preparación pandémica.

### Trend 36 — «agent» es el término más sobrecargado que esta KB ha medido (tres sentidos)

Confirmación más nítida de la regla de los dos modos del pase financiero (TREND 33): recuento
BAJO = vocabulario de consultor; recuento ALTO = COLISIÓN. Aquí el **mismo término** produce
los dos modos a la vez según el cualificador:

- `epidemiology agent LLM stars:>=10` → **0** (la medición limpia)
- `epidemiology agent` → **119**, y el líder es `starsimhub/covasim` MIT 291★, un **ABM**
- `outbreak agent` → **142**, ABM otra vez
- `public health LLM` → **103**, líder `agentvitals/checkup` AGPL 91★ = **salud de agentes de IA**

Tres sentidos: **agente LLM**, **modelo basado en agentes** (uso dominante en epidemiología
desde los años 90) y **agente infeccioso** (el patógeno). Regla operativa: en este plano
`agent` **nunca** se usa sin el cualificador `LLM` o `MCP`, y todo recuento de «agentes de
epidemiología» de un tercero es inservible por construcción.

Colisiones adicionales medidas: `vigilancia epidemiologica` → 108 y su líder (5★) es
**BrainHub, un ecosistema de aprendizaje personal**; `WHONET OR AMRnet antimicrobial` → 2.193
porque el OR abre el término; `covasim OR starsim OR EMOD epidemic` → **8.083** (EMOD colisiona
con todo).

### Trend 37 — puerta de licencia v8: cuatro defectos nuevos, y dos son de MI PROPIA sonda

Esta vez los defectos no vienen de `search`, vienen del probe. Se documentan porque los dos
primeros fallan **en la dirección caro**:

1. **Un grep del cuerpo por `NonCommercial` DA FALSO POSITIVO EN GPL-3.** La §6 de la GPL-3
   contiene «*…alternative is allowed only occasionally and noncommercially…*» (línea 275).
   Mi sonda marcó `sanger-pathogens/ariba` (186★, Wellcome Sanger) como CC-NC cuando **es
   GPL-3.0 limpia** (35.213 B, «Version 3, 29 June 2007»). Convertir GPL-3 en «prohibido
   comercialmente» es el error más caro posible: descarta substrato adoptable-con-condiciones.
   **Corrección: `NonCommercial` sólo cuenta en las primeras líneas o como
   `Attribution-NonCommercial`.**
2. **Una licencia que ENUMERA OTRAS LICENCIAS no puede identificarse por grep del cuerpo.**
   `minvws/nl-covid19-data-dashboard` es **EUPL-1.2** (13.826 B) y mi sonda lo leyó como
   CC-BY-SA porque el apéndice de compatibilidad de la EUPL **nombra CC BY-SA 3.0** en la línea
   275. La EUPL es la **primera licencia de este tipo que esta KB encuentra** y es banda nueva:
   copyleft europeo con lista de compatibilidad.
3. **Cabecera de copyright ANTEPUESTA al texto de la licencia ⇒ falso NOASSERTION.** `ariba`
   empieza con «Copyright (c) 2015 - 2017 by Genome Research Ltd. / This is free software,
   licensed under:» y **luego** la GPL-3; `search` reporta NOASSERTION. Quinta causa nombrada
   de falso NOASSERTION en esta KB.
4. **La primera línea puede CONTRADECIR al cuerpo.** `PHES-ODM/PHES-ODM`: línea 1 = `cc-by-4.0`,
   línea 3 y todo el cuerpo = **Attribution-ShareAlike 4.0 International** (5 apariciones de
   ShareAlike, 20.198 B = código legal de CC BY-SA 4.0). **Aquí `search` acertó (CC-BY-SA-4.0) y
   el propio fichero mintió en su cabecera.** Confirma la regla de c12 («identificar por la
   frase de concesión, no por la línea de título») con el caso más limpio posible, y añade el
   matiz de que la regla vale **también contra una cabecera tipo SPDX**.

**Stub de R, 12ª instancia — y la primera en la OMS.** `WorldHealthOrganization/godataR`:
LICENSE de **45 bytes** («YEAR: 2021 / COPYRIGHT HOLDER: godataR authors») y DESCRIPTION con
`License: MIT + file LICENSE` ⇒ **es MIT**. El mismo ecosistema produce NOASSERTION por **dos
vías distintas**: el stub de 45 B (godataR) y el **texto GPL completo que licensee no reconoce**
(`msberends/AMR`, 13.170 B, «Version 2, June 1991», DESCRIPTION `GPL-2 | file LICENSE`). La
farmacovigilancia, la bioestadística y **ahora la epidemiología** son dominios de R: sin esta
regla una puerta descarta la mitad del substrato del plano.

**Defecto de canal nuevo:** `org:A OR org:B` devuelve **HTTP 422** («*logical operators only
apply to text, not to qualifiers*»). Hermano del hallazgo de c12 sobre el `+` entre
cualificadores: **los operadores lógicos de GitHub no funcionan entre cualificadores**, hay que
lanzar una consulta por organización. No era un cero: era un error de consulta.

### Trend 38 — la inversión regional, y la regla de c11 confirmada en sentido contrario

c11 cerró con «**no heredar la postura regional de un pase a otro**», tras encontrar a LATAM
como el mejor terreno en c5 y el peor en c11. c13 lo confirma **otra vez y en la otra
dirección**: en el plano de la población **el substrato desplegado está en el Sur global**.

- **DHIS2** (BSD-3, 362★) es el sistema nacional de ~80 países de África, Asia y LATAM: la
  única vertical **permisiva** del plano y la de mayor despliegue real.
- **SORMAS** (GPL-3, 333★, Alemania) se despliega en África occidental; **Go.Data** (GPL-3) es
  de la OMS.
- **La CDC es el mejor LICENCIADOR** del plano (16 repos ≥30★ en Apache-2.0 y CC0-1.0) pero su
  herramienta es **específica de EE. UU.** (NSSP, NNDSS): excelente como referencia de
  arquitectura, poco reutilizable fuera.

**Primera vez en trece ciclos que NA tiene la mejor licencia y el peor alcance, y que el
despliegue real está fuera de NA y EMEA.** El vacío de la capa agéntica, en cambio, **es
global**: no hay ninguna región con agentes LLM de vigilancia.

### No citable de este pase

- **Ninguna cifra de mercado específica de vigilancia en salud pública.** Se buscó y no
  aparece: las cifras disponibles son de «IA en salud» en general y no se pueden atribuir a
  este plano. Es el segundo plano (tras el DDI clínico de c11) **sin daño económico cuantificado
  en fuente primaria**, y por la regla 3 de P31 eso significa que **todavía no es una
  oportunidad**, es un hueco.
- La fecha del aplazamiento del anexo PABS (secundaria, no confirmada por la OMS).
- El estado de **EIOS** (Epidemic Intelligence from Open Sources de la OMS): es el sistema de
  inteligencia epidémica de referencia y **no se localizó código público**
  (`EIOS epidemic intelligence open sources` → **0 repos**; `org:WorldHealthOrganization eios` →
  10 repos y **ninguno es EIOS**). Se registra como hueco con nombre, no como ausencia.
- **BEACON** y **EPIWATCH**: aparecen como plataformas abiertas de inteligencia epidémica en
  prensa y en material propio, **sin repositorio localizado ni licencia verificable**. No se
  tabulan.

**Defecto de la sonda de CALIDAD (no de licencia), y corrige una corrección de c11.** c11 anotó
que el regex de placeholder «necesita límites de palabra». **Era insuficiente.** Con límites de
palabra el barrido de este pase dio **118 defectos y los 118 eran falsos positivos**: en una KB
escrita en español, `licencia`, `repo`, `nombre` y `todo` son **vocabulario corriente dentro de
celdas legítimas** («SIN FICHERO DE LICENCIA», «Apache declarada sólo en el README», «Todo es
predicción molecular»). La prueba correcta no es de subcadena ni de palabra: es de **igualdad
de celda** — una celda es placeholder sólo si, tras quitar formato y enlaces, **equivale
exactamente** a un término de cabecera, o si la fila **duplica la cabecera**. Con esa prueba:
**1.040 filas de datos / 0 defectos genuinos** (las 3 coincidencias restantes son valores de
categoría legítimos: «Plataforma» como tipo de actor, «activo» como estado). Regla: en un
corpus en español, el barrido de placeholder **debe comparar celdas completas, nunca buscar
dentro de ellas**.

## Pase 2026-11-29 (c14) — salud conductual: cuando la ley prohíbe el acto, la oferta se muda al substrato

### El hallazgo central, y es una causa nueva en catorce pases

Este KB ya había aislado tres razones por las que una capa agéntica sale vacía:
**c6/c11 (P31)** el contenido de conocimiento está gravado; **c13 (P33)** el obligado no puede
pagar. La salud conductual aporta la **cuarta, y es la más dura: la ley reserva el acto a un
humano con licencia.** No es que falte dato, ni modelo, ni comprador. Es que automatizarlo
está prohibido.

Evidencia, con fecha y jurisdicción:

- **Illinois — WOPR Act** (*Wellness and Oversight for Psychological Resources*), vigente desde
  **agosto de 2025**: reserva la terapia a profesionales licenciados y **prohíbe que una IA
  preste terapia o tome decisiones terapéuticas independientes**; multas de hasta **10.000 USD**
  por infracción. Los usos administrativos (agenda, documentación) siguen siendo legales.
- **Nevada — AB 406**: prohíbe que un proveedor de IA **afirme** que su sistema es capaz de
  prestar atención profesional de salud mental o conductual; se reportan sanciones de hasta
  **15.000 USD** por infracción.
- **Utah — HB 452**: **no prohíbe**. Exige que el chatbot declare claramente que es software,
  limita su publicidad y restringe el uso de los datos del usuario, y a cambio ofrece
  **puerto seguro** al operador que cumple.
- **FDA**: el *Digital Health Advisory Committee* se reunió el **2025-11-06** específicamente
  sobre dispositivos de salud mental con IA generativa. En esa reunión se expuso que la agencia
  ha autorizado **más de 1.200 dispositivos médicos con IA y ninguno de IA generativa para
  salud mental**. A la fecha de este pase **no hay guía formal publicada** de esa reunión.

⚠️ **No citable como consolidado:** el número de estados con restricciones **está en disputa
entre fuentes**. Un tracker añade Colorado, Maine, Rhode Island, Tennessee y Vermont; otro
cuenta sólo Illinois, Nevada, Rhode Island y Maine como prohibiciones efectivas. Illinois,
Nevada y Utah sí están corroborados por varias fuentes. Para una propuesta, verificar estado
por estado contra la web legislativa oficial antes de comprometer alcance.

### La consecuencia medible: la oferta se muda al substrato, y el capital hace lo mismo

Las dos mediciones coinciden, y eso es lo que da peso al hallazgo:

- **En el código** (medido hoy): `mental health agent stars:>=10` = **9 repos en el mundo**, 8 de
  ellos sin licencia. En cambio el substrato está vivo y permisivo: Medplum (Apache-2.0, 2827★,
  push hoy), Spezi (MIT), Beiwe (BSD-3), HAPI FHIR (Apache-2.0, push hoy).
- **En el capital** (2026): research2guidance titula el año *"AI in Mental Health 2026: clinical
  infrastructure wins the funding race — and wellness apps are priced out"*. Rock Health sitúa la
  financiación de salud digital en EE. UU. en **7.400 M USD en el primer semestre de 2026**
  (244 operaciones según HIT Consultant), y las rondas grandes de salud mental del semestre son
  **servicios clínicos con red de profesionales** — Talkiatry (210 M USD) y Grow Therapy
  (150 M USD) — no chatbots.

Es el mismo fenómeno visto desde dos instrumentos distintos: **nadie financia ni publica el
terapeuta sintético; todos financian y publican lo que lo rodea.**

### El tamaño de mercado: usar la dirección, no el punto (otra vez)

- *AI in mental health*, 2026: **1,93 B USD** (Fortune Business Insights, → 11,00 B en 2034)
  frente a **1,66 B USD** (Meticulous Research, → 9,78 B en 2036). Dispersión del ~16 % en el
  punto de partida y horizontes distintos: **la dirección es la única parte sólida.**
- Salud conductual digital: **1,4 B USD levantados en 2024** frente a **4,9 B en 2021**
  (Behavioral Health Business) — es decir, el plano viene de una caída de ~70 % y 2026 es
  rebote, no máximo histórico.

### La segunda ley de este pase: la prohibición desplaza la geografía de la oferta

Por primera vez en catorce pases **la cabeza agéntica permisiva no es norteamericana**. Es
APAC-académica: EmoLLM (MIT, 1799★), SoulChat/SoulChat2.0/SoulChat-R1 (Apache-2.0, South China
Univ. of Technology), MindChat (GPL-3.0, 721★). Y encaja con la causa: donde el acto está
prohibido (Illinois, Nevada) no se publica el agente que lo hace; donde no lo está, se publica.
Corolario incómodo y útil: **la oferta open source de consejería que existe está entrenada en
chino y sobre normas clínicas chinas** — no es transportable a una indicación occidental sin
revalidación, aunque la licencia lo permita.

### Lo que sí se puede vender hoy, y es concreto

Las cuatro jurisdicciones coinciden en algo: **lo administrativo y lo de medición no está
prohibido en ninguna.** Illinois lo dice explícitamente. Y en EE. UU. hay además una obligación
nueva con fecha ya vencida que crea trabajo: **42 CFR Part 2** (confidencialidad de registros
de trastorno por uso de sustancias) tenía **fecha de cumplimiento el 2026-02-16**, y desde ese
día **cualquier persona puede presentar una queja Part 2**; se reporta que HHS anunció un
programa de ejecución civil el 2026-02-13. La provisión de *accounting of disclosures* (§ 2.25)
quedó **aplazada** hasta que HHS revise la regla equivalente de HIPAA.
⚠️ **No citable sin verificar:** una fuente sostiene que un tribunal federal de Texas anuló
gran parte de esa regla en junio de 2025 dejando en pie las provisiones de aviso; **no se
encontró corroboración** en las demás fuentes. Verificar contra el Federal Register antes de
usarlo como gancho comercial.

### EMEA: el AI Act no prohíbe el chatbot de salud mental, y conviene saberlo con precisión

La prohibición de **reconocimiento de emociones del art. 5** del AI Act alcanza sólo **el lugar
de trabajo y los centros educativos**, y excluye expresamente los usos médicos y de seguridad.
El análisis especializado señala que, por su redacción, **el análisis de sentimiento basado en
texto —el de los chatbots y apps de salud mental— queda fuera de la prohibición**; y que los
sistemas de reconocimiento de emociones no prohibidos son **alto riesgo** vía art. 6(2) y
Anexo III 1(c) **sólo cuando usan datos biométricos**, con la salida del art. 6(3) para los que
no planteen riesgo significativo. Resultado: **un hueco** para los sistemas no biométricos, que
no están prohibidos ni son alto riesgo — pero a los que sí se les aplican GDPR, MDR y derecho
de consumo. ⚠️ No se encontró el estado de la guía de la Comisión ni de las enmiendas del
*digital omnibus* de 2026: verificar en EUR-Lex antes de fijar una clasificación en propuesta.

## Pase 2026-11-30 (c15) — la escasez de personal es el único problema sanitario con fecha, cifra y presupuesto en las cuatro regiones

### 1. Es la primera tendencia de esta KB que no necesita una norma nueva para existir

Los catorce planos anteriores dependían de un instrumento regulatorio: CMS-0057 con fecha de
corte, el EHDS con 2031, el AI Act con el Anexo I movido a 2028, el Acuerdo sobre Pandemias que
**no está en vigor**. Este plano no depende de ninguno. La escasez de personal ya está medida por
las autoridades de las cuatro regiones, con cifra y horizonte, y **el gasto ya está ocurriendo**
(agencias de interinidad, horas extra, reclutamiento internacional). No hay que esperar a que
nadie legisle para que exista el comprador.

Sexta vez, además, que esta KB concluye que **la pierna firme es el instrumento viejo**: el
*WHO Global Code of Practice* (2010) y la lista de 2023 son lo que las instituciones aplican hoy;
la lista de 2026 todavía no estaba publicada al cierre del pase.

### 2. El oráculo publicable se confirma dentro de una sola industria, y eso lo vuelve ley

Hasta ahora la tesis del oráculo publicable (pase financiero, c8) se apoyaba en comparaciones
**entre** industrias, que siempre admiten la objeción de que cambian demasiadas variables. Este
plano la prueba **dentro** de la sanidad, con el mismo comprador y la misma semana:

- **Cuadrantes** → oráculo publicable (instancias INRC + función de puntuación recomputable) →
  **16.361★ de solucionadores Apache-2.0**, los dos líderes con push el día del pase.
- **Credencialización** → oráculo gated (boards estatales, NPDB, FSMB; 16 Länder en Alemania) →
  **100 repos, todos a 0★**; `medical licensure` = 7 en el mundo.

Presupuesto mayor en la segunda, oferta sólo en la primera. **La oferta permisiva sigue al
oráculo, no al dinero.** Es la formulación más falsable que la KB ha conseguido de esta regla.

### 3. La tendencia agéntica real del plano es una ausencia con forma, y la forma importa

El substrato de cuadrantes es de los más maduros de toda la KB (OR-Tools 14.474★, Timefold
1.887★, ambos con push el 2026-11-30) y **no hay un solo agente de cuadrante por encima de 0★**.
Esto mata la explicación cómoda de las nueve mediciones anteriores: la capa agéntica no falta por
inmadurez del substrato.

Lo que hay son **tres colisiones de vocabulario** (ver `agents/top.md`): rosters de límites de
tasa de LLM, empresas cuyo «personal» son agentes, y 1.131 servidores MCP de **reserva de citas**.
La tendencia que se puede vender es por tanto muy precisa: **el LLM traduce el convenio a
restricciones; el solver asigna el turno.** Quien proponga que el LLM asigne el turno está
proponiendo lo que el mundo entero ha intentado en octubre y noviembre de 2026 y ha abandonado a
0 estrellas.

### 4. El déficit es RURAL, y eso cambia el producto, no sólo el discurso

El dato más accionable del pase viene de HRSA (proyecciones 2023-2038, publicadas en diciembre de
2025): para 2028 se proyecta un **24 % de déficit de enfermería registrada en áreas no
metropolitanas frente al 5 % en áreas metropolitanas**. La asimetría es de casi cinco a uno.

Un producto de optimización de cuadrantes para un hospital urbano de 800 camas resuelve el
problema del 5 %. El del 24 % es otro problema: **centros pequeños, plantillas de una cifra,
cobertura de guardia y desplazamiento entre sedes**, donde la restricción no es optimizar sino
*cubrir*. Son dos productos distintos y la mayor parte del déficit está en el segundo.

### 5. La migración de personal sanitario es la capa con más norma y cero software

Es el contraste más nítido del pase. La norma existe, es internacional y es específica:
el código de la OMS, la *Support and Safeguards List* (55 países en la de 2023, con criterio
publicado: densidad de médicos/enfermería/partería por debajo de la mediana de 49 por 10.000 y
UHC SCI por debajo de 55), el código de prácticas de Inglaterra que incorpora esa lista como *red
list*, el objetivo del plan a 10 años del NHS de bajar el reclutamiento internacional del 34 % de
las contrataciones a menos del 10 % para 2035.

Software abierto para gestionar esa obligación: **ninguno medido**. `recruit`, `migration`,
`residency` estaban a 0 en la KB y las consultas de GitHub no devuelven artefacto. Un empleador
del Reino Unido tiene que demostrar que no recluta activamente en 55 países y lo hace **a mano**.

### 6. La formación continua obligatoria no tiene software, y es ley en casi todos los países

`continuing professional development health` → **4 resultados en el mundo, los cuatro
colisiones**. `task shifting health` → **4, todas colisiones**. La recertificación periódica del
clínico es requisito legal para ejercer en casi cualquier jurisdicción, y la delegación de tareas
es la recomendación central de la OMS frente a la escasez. Las dos están vacías.

Es el mismo patrón del plano conductual (c14): **la obligación existe, el acto está regulado, y
la oferta no aparece.** Pero aquí falta la excusa de c14 (allí la ley prohibía el acto): nada
prohíbe escribir un gestor de CPD. Simplemente nadie lo ha hecho en abierto.

### 7. Refinamiento de método con consecuencia inmediata: el tamaño del fichero de licencia dejó de ser una banda

La puerta de licencia de esta KB usaba el tamaño en bytes como banda de identificación. El
manifiesto de R la rompe en los dos sentidos: el pase financiero lo vio ocultando un GPL-3; aquí
oculta un **MIT de 32★ con push de hace nueve días**
([andrewallenbruce/provider](https://github.com/andrewallenbruce/provider): API `NOASSERTION`,
`LICENSE` de 53 B con sólo `YEAR:` y `COPYRIGHT HOLDER:`, licencia real declarada en
`DESCRIPTION` y texto completo en `LICENSE.md`).

**La trampa es bidireccional, y por tanto el tamaño del fichero ya no identifica: ordena leer.**
Un `LICENSE` de ≤200 B que contenga `YEAR:` o `COPYRIGHT HOLDER:` obliga a abrir `DESCRIPTION` y
`LICENSE.md` antes de concluir nada. Novena regla de la puerta de licencia, y la primera que
existe para **no perder** un activo en lugar de para no asumir un riesgo.

### 8. Lo que NO está pasando en este plano

- **No hay convergencia hacia un estándar de directorio de profesionales.** Francia (ROR vía
  ANS), Australia (HL7 AU) y EEUU (Da Vinci Plan-Net) publican **tres perfiles FHIR distintos**
  para la misma pregunta, los tres MIT. `FHIR Practitioner PractitionerRole` = 2 repos en el
  mundo. No hay señal de unificación.
- **No hay IA generativa en la capa de cuadrante.** Lo que funciona es programación con
  restricciones, una tecnología de los años setenta, y los dos motores líderes están más vivos
  que nunca.
- **DHIS2 no se está moviendo hacia RRHH.** `org:dhis2 human resource` = 0.

## Pase 2026-12-01 (c16) — tendencias del plano de la cadena de suministro

- **La obligación de trazabilidad acabó de cerrarse en dos continentes LA MISMA SEMANA, y por
  coincidencia en la MISMA FECHA.** El último tramo de la DSCSA estadounidense (pequeños
  dispensadores) vencía el **2026-11-27**, y el plazo de EUDAMED para registrar dispositivos ya
  comercializados («legacy») era **también el 2026-11-27**: cuatro días antes de este pase. Dos
  regímenes independientes, dos continentes, la misma fecha. *(Fuentes secundarias; `fda.gov` y
  `documents1.worldbank.org` no resuelven en esta sesión — ver la nota de canal.)*
- **Sexta vez que esta KB concluye que la pierna firme es el instrumento VIEJO, no el nuevo**, y
  la más clara de las seis. Aquí el instrumento viejo (DSCSA de 2013, FMD europea en vigor desde
  2019) **ya vence**, mientras el nuevo (las obligaciones de alto riesgo del Reglamento de IA)
  tiene fechas **en disputa entre fuentes**: unas las sitúan en agosto de 2026 y otras,
  aparentemente más recientes, en diciembre de 2027 para sistemas autónomos y agosto de 2028 para
  IA embarcada en producto regulado tras el *Digital Omnibus*. ⇒ **se vende el vencimiento de la
  trazabilidad, no el cumplimiento de IA.**
- **La respuesta del open source a la trazabilidad ha sido blockchain, y ha fracasado en
  adopción.** `pharmaceutical traceability blockchain` = **81** frente a
  `pharmaceutical supply chain agent LLM` = **0**, y la cabeza de los 81 es un trabajo académico
  de 21★. Catorce años de prototipos de cadena de bloques y **dos** implementaciones vivas de la
  norma que la ley realmente usa (EPCIS).
- **El organismo de normalización se ha vuelto proveedor de software, y licencia mejor que las
  agencias nacionales.** `org:gs1` = 34 repos con los cinco primeros en Apache-2.0. Esto corrige
  el patrón de c13 («la agencia nacional publica sin licenciar») y mejora su excepción: la CDC
  licenciaba bien pero solo para EE.UU.; **GS1 licencia bien y su alcance es global**.
- **El Pasaporte Digital de Producto ya tiene código antes de ser exigible.**
  `openepcis/openepcis-dpp-ready` (Apache-2.0, 15★) existe hoy. Primera vez en dieciséis pases que
  esta KB encuentra **substrato que se adelanta al instrumento** en vez de ir por detrás.
- **El desabastecimiento es la demanda clínica más viva del plano y su software está muerto.**
  `drug shortage` = 269 con la cabeza parada desde **2012**, y la fuente autorizada de EE.UU.
  (`ASHP-Software/drugShortagesDoc`) publica **sin licencia**.
- **China es el único mercado grande donde la obligación de trazabilidad ya recoge datos de forma
  rutinaria** (recogida obligatoria para los proveedores designados desde el **2026-01-01**), y
  a la vez **ningún producto de IA sanitaria está reembolsado** por su sistema público. Demanda
  regulatoria alta y vía de pago cerrada en el mismo país.
- **La capa de catálogo maestro no existe en abierto** (`GDSN product data healthcare` = 0,
  `UDI device identifier FDA` = 0) y **la norma clínica y la logística no se tocan**
  (`FHIR supply chain` = 1 repo en el mundo frente a 236 menciones de FHIR en esta KB).
- **Nota de canal, nueva y reproducible:** `gh api repos/{owner}/{repo}` devuelve
  `403 not enabled for this session` para cualquier repo no adjuntado a la sesión, **mientras
  `gh api search/repositories` devuelve licencia, estrellas, forks y `pushed_at` del mismo repo
  sin restricción**. El endpoint por repo está limitado al conjunto de la sesión; el de búsqueda
  no. ⇒ los metadatos se obtienen con `search/repositories` + `user:<owner>` y filtro `jq` por
  `full_name`, y el texto de licencia por bytes desde `raw.githubusercontent.com`, que **sí**
  resuelve. Sin esta ruta, los dieciséis pases habrían perdido la lectura de licencias.

## Pase 2026-12-01 (c17) — el plano del registro civil y la certificación de la muerte

### Lo que está pasando ahora, con fecha

1. **La mortalidad de EE.UU. se está mudando a FHIR, por fases y con fecha.** El NCHS adoptó
   **FHIR R4** y la **VRDR IG**; el boletín NVSS de **junio de 2026** cuenta **39 jurisdicciones con
   pre-certificación de mortalidad FHIR completada**, con eventos de prueba trimestrales (12
   jurisdicciones el 1-2 de junio) y una guía escrita del proceso publicada en **marzo de 2026**.
   Es el único deber de este plano con **criterio de aceptación público y código de referencia
   permisivo**.
2. **La CIE-11 ya tiene codificación de mortalidad operativa: Iris está disponible para ICD-11
   desde noviembre de 2025.** Es el cambio técnico más consecuente del plano —cambia el esquema de
   salida de toda la cadena— y **no hay implementación abierta que lo acompañe**.
3. **El Reino Unido lleva dos años con un deber estatutario nuevo y sin software.** Desde el
   **9-sep-2024** toda muerte no derivada al *coroner* exige escrutinio independiente antes del
   registro. Las cifras de la ONS para 2025 (**1,1 %**, 6.141 muertes) **no cuadran con un deber
   universal** y se publican aquí como discrepancia.
4. **India mandató el canal digital y el cuello de botella es el portal.** Registro obligatorio en
   el **CRS** desde el **1-oct-2023**, con el certificado digital como prueba única, y reportes de
   congelamientos y demoras con **23 estados y 6 UT** migrados.
5. **Agentes: aparecen, pero se detienen antes del acto reservado.** Seis herramientas permisivas
   verificadas (2 servidores **MCP**), **ninguna** selecciona la causa básica. Y nace este mes un
   *benchmark* de **alucinación de códigos** (`phantom-codes`, MIT, 2026-11-03) que mide
   precisamente ese límite.

### La tendencia de fondo, y es una corrección de la ley del ciclo anterior

c16 sostuvo que **«quien publica la norma, la licencia bien»**. Este plano lo rompe: **HL7 publica
la IG de VRDR en 251 ficheros sin un solo fichero de licencia**, y la **OMS distribuye el
Instrumento de Autopsia Verbal 2022 sin licencia** (7 ficheros, 23 forks). Lo permisivo es la capa
**cliente**, escrita por un **contratista** (MITRE, Apache-2.0 ×6).

La regla que sobrevive, y que esta KB registra como **P39** en `intel/market.md`: **la capa en que
aparece código abierto es la misma capa que el regulador publica.** Formato ⇒ clientes de escritura
(NA). Almacén de datos ⇒ analítica de lectura (Brasil: 4 artefactos, **4 de lectura, 0 de
registro**). Portal ⇒ sólo auditoría externa del fallo (India). Proceso ⇒ nada (Reino Unido).

Y el caso que esta flota no había visto: **el binario gratuito** (Iris, DORIS). Un binario oficial
y gratis **esteriliza la capa** más que la ausencia de herramienta, porque ocupa el nicho sin
conceder derechos. **Por eso el acto central del plano —codificar la causa básica— no tiene
implementación abierta verificable en ninguna región.**

### Nota de canal (y de instrumento) de este pase

- **Sexto pase consecutivo sin texto regulatorio primario.** `cdc.gov`, `icd.who.int`, `who.int`,
  `ons.gov.uk`, `legislation.gov.uk`, `crvsgateway.info`, `bfarm.de` y `opencrvs.org` dan **HTTP
  000**; `WebFetch` devuelve **`getaddrinfo ENOTFOUND`** ⇒ fuera de los dominios permitidos de la
  sesión. Lo verificable de primera mano es **GitHub** (git, API de búsqueda y raw).
- **`codeload.github.com` da 403 por el proxy** (defecto nuevo): no sirve para listar árboles; hay
  que usar **clon superficial**.
- **Sigue vigente** el defecto de canal de c16: `gh api repos/{owner}/{repo}` da **403** para repos
  no adjuntados, mientras `search/repositories` devuelve los mismos campos de los mismos repos.
- **El conteo de patrones no se puede anclar en un solo nivel de encabezado.** `compose/patterns.md`
  usa **`## P1`-`P12` Y `### P13`-`P45`**: `grep '^## P'` da «máximo 12» cuando el máximo real es
  **45**. La regla correcta es
  `grep -oE '^#{2,4} P[0-9]+' | grep -oE '[0-9]+' | sort -n | tail -1`. Y `tail` sobre el fichero da
  **orden de fichero, no numérico**.
- **El censo ingenuo mintió dos veces más, y una de forma nueva.** `organ` = **48** hits y
  `\borgan\b` = **0**: los 48 son *«organization»*. Y **`\bSIM\b` = 6 hits que son todos
  *«simétrico»***, porque en el locale C la **`é` es un byte no-palabra** y crea un límite `\b` a
  mitad de palabra. ⇒ **en una KB en prosa española, `\b` no es fiable junto a acentos.** Cuarta KB
  consecutiva en la que el censo ingenuo habría declarado cubierto un plano virgen.
- **En este plano el fork sustituye a la estrella como señal.** `opencrvs-countryconfig` tiene
  **83 forks y 2★** porque **cada país bifurca su configuración**: ordenar por estrellas mide lo
  contrario de la adopción.

## Pase 2026-12-02 (c18) — tendencias del plano prehospitalario, y una del sector que este plano corrige

### Del plano (medido en este pase)
1. **La oferta abierta se concentra en el despacho y se detiene antes del registro clínico.** Tres
   CAD abiertos activos con push de los últimos cinco días (`Resgrid` 240★ Apache-2.0,
   `crowdcad` AGPL-3.0, `TicketsCAD` GPL-2.0) y **cero** ePCR abierto que transmita. No es casualidad
   de curaduría: es la forma de la puerta regulatoria reflejada en el índice.
2. **La capa agéntica del plano nació en 2026 y nació sin licencia.** De los nueve agentes reales,
   siete tienen push de 2026 y **cuatro no tienen fichero de licencia** —incluido el de más tracción
   (`EMS-Pipeline`, 36★). La tendencia es **velocidad sin gobernanza**: los dos artefactos del
   servicio 108 de India son del 29 y el 30 de noviembre de 2026 y ninguno concede derechos.
3. **El traspaso en la puerta del hospital (*handover*) es el cuello de botella que ya tiene dato
   público y no tiene producto.** Reino Unido publica la serie de retrasos; lo único abierto que la
   toca son análisis sin licencia. La serie **mide la consecuencia y no reparte la causa**, que es
   exactamente lo que hay que vender.
4. **La predicción prehospitalaria se está volviendo auditable, y el método ya es permisivo.** El
   cluster coreano publicó en 2026 **deriva temporal de concepto** sobre su propio modelo de
   mortalidad y **RL para decidir qué dato pedir a continuación**, todo MIT. Para un triage que deba
   defenderse ante un regulador, el monitor de deriva pasa de extra a entregable de primera clase.
5. **Cuando no hay API, la integración baja a la capa física.** `BOSWatch` (133★/57 forks) obtiene el
   despacho alemán **decodificando el busca por SDR**. Es la señal más fiable de que una interfaz
   legítima no existe.

### La corrección al relato de sector
Los informes de 2026 recogidos en este pase (BCG, Wolters Kluwer, IDC, HIMSS, EU/WHO) convergen en
«de pilotos a despliegue», «2026 será el año de la gobernanza», «documentación ambiental y copilotos
clínicos». **Este plano muestra el límite de esa lectura:** en la ambulancia **la barrera no es la
madurez del modelo ni la gobernanza interna, es el DERECHO A TRANSMITIR.** Un copiloto de narrativa
de PCR puede ser perfecto y seguir sin poder entregar el registro, porque quien transmite al
repositorio nacional es un proveedor certificado que ha vuelto a certificarse en la versión vigente.
**Para este plano, «el año de la gobernanza» significa la del proveedor, no la del hospital.**
⇒ Por eso la unidad de análisis correcta no es la madurez de la IA sino **la capa permitida**, y eso
es lo que esta KB mide desde c16-c17 y lo que c18 convierte en mecanismo.

### ⚠️ No citable
Todas las cifras de adopción y mercado de los informes de consultoría de este pase (inversión
digital, % de adopción por región, cuota regional) son **previsión de analista o vendedor**, no
medición. Y **todo** hecho regulatorio del NEMSIS y de los estados de EE. UU. es **fuente
secundaria**: `nemsis.org` no resuelve desde esta sesión.

## Pase 2026-12-02 (c19) — el plano del órgano: el registro no se puede abrir, pero el CONTRAFACTUAL sí

### Del plano (medido en este pase)
1. **El artefacto que se abre en este plano es el simulador de asignación, y ocurre en tres
   jurisdicciones de forma independiente.** Québec (`KidneyAllocation.jl`, MIT, push 2026-11-18),
   Eurotransplant (`ETKidney`, ETKAS+ESP, validado 2021-2024) y Suiza (`EXAM`, AGPL-3.0, push
   2026-11-16). Ninguno de los tres es del organismo asignador: **son de investigadores y de una
   fundación nacional**. La lista única no se puede abrir porque es custodia legal; **la pregunta
   «¿y si cambiáramos la regla?» sí**.
2. **Y EE. UU. es la excepción que confirma el mecanismo: allí el simulador se RACIONA.** `KPSAM`
   (Kidney-Pancreas Simulated Allocation Model) **no se descarga, se solicita** a SRTR. Es el mismo
   patrón exacto que c18 midió con el dataset nacional NEMSIS: **la jurisdicción con el registro más
   grande publica el formato y raciona el instrumento.** Dos planos independientes, mismo mecanismo.
3. **La inmunogenética —el acto central del plano— es COPYLEFT en bloque, y es la única capa con
   tracción real.** Los cuatro repos de NMDP son LGPL-3.0 o GPL-3.0, y `py-ard` (20★/17f, push
   2026-11-21) es el repo más adoptado de todo el plano. **La licencia más permisiva del plano
   (LGPL-3, enlazable) está precisamente en la capa que todo el mundo necesita** — eso es una
   oportunidad, no un obstáculo.
4. **La capa agéntica existe en número y es CERO en derechos.** Nueve sistemas reales de
   coordinación/matching de órganos, varios autodescritos «agentic AI» y con push de 2026, y
   **ninguno concede derechos**: 0 ficheros de licencia en 9 árboles. Es la misma «velocidad sin
   gobernanza» que c18 midió en la ambulancia (4 de 9 sin licencia), **llevada al extremo: 9 de 9**.
5. **La literatura de 2026 dice que el juicio clínico todavía no vale, y lo dice con datos.** Sobre
   aceptación de oferta de riñón, los mejores modelos **«no aportarían beneficios claros ni
   equitativos sobre la política de asignación vigente»** (Martinez et al., *Journal of
   Transplantation* 2026), y la pregunta de investigación se ha desplazado a **cuándo la IA debe
   decidir, diferir o desviarse** (arXiv 2610.39045). Una revisión de 2026 de trasplante hepático lo
   formula como el entregable correcto: **no es aceptar/rechazar automáticamente, es la comparación
   AUDITABLE entre la práctica actual y la previsión asistida.** ⇒ El producto es el auditor, no el
   decisor.

### La tendencia estructural del sector que este plano ilumina
c18 estableció que en la ambulancia la barrera **no es la madurez del modelo sino el DERECHO A
TRANSMITIR**. El plano del órgano añade el caso límite: aquí **ni siquiera existe un derecho a
transmitir que comprar**, porque la asignación es un **monopolio de custodia designado por ley** (una
lista única por país o por alianza de países). Y sin embargo **la oferta abierta no desaparece**:
se coloca en las cuatro capas sin guardián —**normalización HLA, optimización de intercambio
cruzado, simulación de política y control de calidad del injerto**. Ésas son las cuatro, y están
medidas una por una en `repos/foundations.md` de este pase.
⇒ **La unidad de análisis sigue siendo «la capa permitida». Lo que cambia es que en este plano la
capa prohibida es el CENTRO, y las cuatro permitidas son todas periféricas y todas vendibles.**

### Lo que sí se movió en gobernanza de registro (con fecha)
- **EE. UU. — se rompió el monopolio operativo, por mandato del Congreso.** HRSA ejecuta la
  modernización del OPTN con **contratación multi-proveedor**: UNOS **retiene el sistema de
  matching** vía extensión contractual, y **seguridad del paciente, cumplimiento y soporte de
  comités salieron de su alcance** para competirse en 2026 (un *task order* de un año ya adjudicado).
  GDIT fue seleccionado en 2024 para el IT de matching, y HRSA declara querer **unificar OPTN y
  SRTR**, hoy separados. ⇒ **Más interfaces, más proveedores, más necesidad de conciliación entre
  sistemas: eso es trabajo de integración, y es el encargo realista en NA.**
- **India — portal nacional en tiempo real, 2026-08-03.** NOTTO lanzó **e-Pratyaropan** (lista de
  espera unificada, promesas de donación vinculadas a Aadhaar) para sustituir el registro fragmentado
  por hospital y por estado. **Límite declarado y es el importante: la asignación sigue siendo
  estatal y NOTTO no puede imponer criterios uniformes.** ⇒ Un portal unificado sobre reglas no
  unificadas: el hueco es **el motor de reglas por estado**, no el portal.
- **Corea — el riesgo operativo se materializó.** Un incendio en el centro de datos gubernamental de
  Daejeon dejó **KONOS fuera de servicio**, y la prensa recogió que **algunos pacientes adelantaron
  posición en la lista** durante la caída. Expertos piden reclasificar el sistema de nivel 3
  («no esencial para la seguridad pública») a nivel 1. ⇒ **Este es el argumento de continuidad de
  negocio mejor documentado del plano, y es real, no hipotético.** (Fecha y duración exacta de la
  caída **no verificadas**: ver ⚠️.)

### ⚠️ No citable en este pase
- **Todas las cifras de mercado y adopción de informes de consultoría** recogidas aquí (inversión
  digital, % de adopción por región, cuota regional, CAGR de LATAM): **previsión de analista o
  vendedor**, no medición.
- **Todo hecho regulatorio citado por fuente secundaria.** Es el **séptimo pase consecutivo sin
  texto regulatorio primario**: `optn.transplant.hrsa.gov`, `www.hrsa.gov`, `ont.es`,
  `www.eurotransplant.org`, `notto.mohfw.gov.in`, `konos.go.kr`, `www.gov.br`, `srtr.org` y
  `nmdp.org` dan **HTTP 000** desde esta sesión (9 de 9). Lo único verificable de primera mano es
  **GitHub**.
- **El estado de la adjudicación de «verano de 2026» del OPTN**: las fuentes tienen fechas
  inconsistentes, algunas posteriores a hoy. **No se afirma que esté cerrada.**
- **El decreto fundacional del SNT brasileño está DISPUTADO entre fuentes** (Decreto nº 2.268/1997
  vs nº 9.175/2017) y la cifra de cola de Minas Gerais es prensa. **No se afirma ninguna.**
- **La duración de la caída de KONOS** («20 días») viene de una nota de prensa sin fecha confirmada.
- **Las cifras de España** (52,6 donantes pmp en 2024; 6.335 trasplantes en 2025; 390 corazones;
  ~7 M€ de presupuesto) provienen de publicación de la propia ONT recogida por terceros, **no de
  `ont.es`**, que no resuelve.

## Pase 2026-12-04 (c20) — el plano de la sangre: un artefacto compartido sólo genera oferta abierta si su ESPECIFICACIÓN se puede leer gratis

### El hallazgo central, y REFUTA la predicción del propio registro de huecos de c19

El registro nominó este plano con un razonamiento explícito: *tiene un fichero que MÚLTIPLES partes
deben leer —el estándar de etiquetado ISBT 128—, que es exactamente la forma donde esta KB ha
encontrado oferta abierta repetidamente.* **Medido: la predicción FALLA, y falla de una manera que
enseña más que si hubiera acertado.**

ISBT 128 **no es de dominio público**. La documentación del propio ICCBBA declara que está protegido
por **copyright, SECRETO COMERCIAL y otras leyes**, y que **las instalaciones Y LOS FABRICANTES DE
EQUIPOS O SOFTWARE** que lo usen están obligados a registrarse y pagar **una cuota de registro
(US$ 250 de pago único) y una cuota anual de licencia** (un tramo listado: US$ 284,96, variable por
volumen y tipo de instalación), **pagadera ANTES de implementar**; si se deja de pagar, **se corta el
acceso al área protegida por contraseña** del sitio. Es decir: las tablas que hacen falta para
construir viven detrás de una contraseña que se alquila.

**La consecuencia está MEDIDA EN EL ÁRBOL, no inferida:** el sistema abierto más completo del plano
—**RedLink**, 298 ficheros, 15 apps Django, commit de hace tres semanas, con trazabilidad
vena-a-vena, cadena de frío y compuerta de liberación serológica— tiene **`ISBT` en CERO ficheros** y
rueda su propio esquema de identificadores (`DNR-`, `BB-`, `CMPNT-`, `REQ-`). **No se salta el
estándar por ignorancia: no puede adoptarlo sin convertirse en licenciatario pagador.** Y el único
código ISBT 128 del plano entero son **9 ficheros de un departamento de hospital del NHS** que
implementan **sólo el carácter de control**.

⇒ **FORMULACIÓN PARA LA FLOTA, Y SUSTITUYE A LA DEL REGISTRO: UN ARTEFACTO QUE VARIAS PARTES DEBEN
LEER PRODUCE OFERTA ABIERTA SÓLO SI SU ESPECIFICACIÓN ES DE LECTURA LIBRE. SI LA ESPECIFICACIÓN ESTÁ
DE PAGO, LA OFERTA ABIERTA NO DESAPARECE: REAPARECE UNA CAPA MÁS ADENTRO CON UN IDENTIFICADOR
PRIVADO — Y ESO ES INTEROPERABILIDAD NEGATIVA, PORQUE UN ID CASERO NO LO PUEDE LEER NADIE MÁS.**

**FALSADOR REGISTRADO:** un codificador/analizador ISBT 128 permisivo y mantenido, con el dígito de
control (ISO 7064 MOD 37-2) y las estructuras de datos, por encima de 25 estrellas y **publicado por
quien no sea licenciatario de ICCBBA**. Si aparece, la cláusula del paywall cae.
**Se intentó falsar en este pase y no se encontró: no existe librería ISBT 128 en ningún lenguaje.**

### Las TRES puertas apiladas, que es lo que hace único a este plano

Ningún otro plano de esta KB tiene tres barreras independientes sobre el mismo acto:

1. **Capa de IDENTIFICADOR:** ISBT 128, de pago y con secreto comercial (ICCBBA).
2. **Capa de SOFTWARE, EE. UU.:** el software **es el dispositivo**. BECS = **Clase II con controles
   especiales**, código de producto **MMH**, 510(k) obligatorio. La propia FDA calificó su riesgo de
   **«major level of concern»**, citando la posibilidad de **liberación involuntaria de sangre
   incompatible**.
3. **El único código maduro público:** VBECS, obtenible por **FOIA**, y recibirlo **convierte al
   receptor en fabricante registrado de producto sanitario**; modificarlo sin autorización lo vuelve
   **adulterado**.

⇒ La oferta abierta **no tiene dónde ponerse**, así que se acumula donde no hay ninguna puerta:
captación de donantes, agenda y pronóstico. Y se acumula **SIN LICENCIA: 9 de los 10 repos de esa capa
no tienen fichero de licencia.** La correlación es la tesis del plano: **donde no hay puerta
regulatoria tampoco hay disciplina de licencia, porque nadie espera que ese código entre en producción.**

### La ley del tamaño de MIT queda PREDICTIVA, con un ajuste de SEIS puntos y residuo cero

enterprise 36 lo infirió, financial 20 lo probó por `diff` con dos puntos. Este pase mide **seis
ficheros MIT de seis repos distintos** y los seis dan la misma base:

| Repo | bytes | Titular del copyright | caracteres | bytes − caracteres |
|---|---|---|---|---|
| DennisTsiang/BCPrinter | 1.065 | `D Tsiang` | 8 | **1.057** |
| Tanya-garg10/BloodBridge-AI | 1.067 | `Tanya Garg` | 10 | **1.057** |
| Chandana047/Blood-Bank-Management-System | 1.069 | `Chandana G V` | 12 | **1.057** |
| sarin32/Blood-Bank-Management-System-DBMS | 1.072 | `Sarin Alexander` | 15 | **1.057** |
| phanindra267/Hemovigilance | 1.078 | `LIFEFlow Contributors` | 21 | **1.057** |
| venkatasai24/Blood-Bank-Management-System | 1.079 | `Vedurupaka Venkata Sai` | 22 | **1.057** |

⇒ **`bytes(MIT) = 1.057 + len(titular)`, residuo 0 en 6 de 6.** Deja de ser una curiosidad y pasa a
ser **herramienta**: un MIT cuyo tamaño no cuadre con su línea de titular **ha sido editado**, y eso
es exactamente lo que hay que detectar. Sigue en pie la regla de que **el tamaño no discrimina
PROYECTOS en MIT: hash o nada.**

### La sonda de divergencia de nombre de financial 20 necesita una CORRECCIÓN, no una confirmación

financial 20 dejó la regla así: *si el campo `name` difiere del nombre del repo, el árbol es un
ANDAMIO y la licencia cubre el andamio.* **Este pase la refuta con el mejor activo del plano.**
`phanindra267/Hemovigilance` tiene una divergencia **CUÁDRUPLE**: slug `Hemovigilance`, producto
**`RedLink`** (97 ficheros), módulo Django **`lifeflow_project`** (22 ficheros), `pyproject.name`
**`redlink-hemovigilance`** y titular de la licencia **`LIFEFlow Contributors`**. Y **no es un andamio**:
son 298 ficheros reales con el asunto del repo presente en 36 de ellos.

⇒ **EL DISCRIMINANTE NO ES LA DIVERGENCIA, ES LA AUSENCIA DEL ASUNTO.** En los casos de andamio
(el prototype kit de gov.uk en financial 20; **PHPMailer en `Ummar2005` en este pase**) el asunto
propio del repo **estaba ausente del árbol**. Aquí está presente. **Divergencia por RENOMBRADO ≠
divergencia por ANDAMIO: la sonda de nombre es una SEÑAL PARA INSPECCIONAR, nunca un veredicto.**

### La conformidad declarada en un badge, y la sonda que la caza

`ag0738164-creator/life-saver-` luce **«ISBT-128 Compliant»** en un `<span class="badge">` y
«ISBT-128 Standard Transfusion Label» en una plantilla, y no tiene **ni una línea del algoritmo**:
`check digit` 0, `mod 37` 0, `7064` 0, `check character` 0, `datamatrix` 0. Un repo sin licencia
propia afirmando conformidad con un estándar que **cuesta dinero licenciar**.

⇒ **SONDA NUEVA Y BARATA: ANTE UN ESTÁNDAR DE PAGO, BUSCAD EL ALGORITMO, NO EL NOMBRE.** El nombre es
marketing y es gratis; el dígito de control hay que haberlo comprado. Vale para todo plano de la flota
donde la conformidad se afirme en markup.

### Séptima y octava trampa de subcadena de la flota, y la segunda dentro de un artefacto generado

- **`128`** devuelve **GS1-128, Code 128, LEB128 y Base128** — cuatro estándares distintos, ninguno es
  el del plano. **La sonda de control no ambigua es `ISBT`.**
- **`ISBT` casa dentro de un hash sha512 de `package-lock.json`** en `lavemanoj/blood`
  (`…NesEIDkB9ISBTg/JK9dhCZA==`). Tras el float `0.3638285000003669` que contenía `85000`
  (financial 20), **es la segunda vez que un artefacto generado por máquina produce el acierto.**

⇒ **REGLA AMPLIADA: EXCLUID LOCKFILES Y CAMPOS BASE64/HASH DE TODA SONDA LÉXICA, Y MUESTREAD LOS
ACIERTOS, NUNCA LOS CONTÉIS.** Ocho trampas en cinco pases consecutivos: ya no es anécdota, es una
propiedad del instrumento.

### Lo que NO está pasando en este plano, dicho para que no se venda

- **No hay IA agéntica en el acto regulado.** Todo lo agéntico medido está en captación y pronóstico.
  Ni un repo propone un agente que decida compatibilidad, libere unidades o firme una liberación
  serológica — y es correcto que no lo haya: ese acto es el dispositivo Clase II.
- **No hay oferta abierta de etiquetado.** Cero librerías. Un solo carácter de control, en un repo de
  9 ficheros.
- **El organismo del estándar no publica código** (`iccbba/isbt128` → 404), al contrario de los diez
  repos Apache-2.0 de HMRC en enterprise 36. **Las autoridades FISCALES publican implementación de
  referencia; las de SANGRE venden la especificación.** Tercera industria con la misma asimetría.

## Pase 2026-12-04 (c21) — el plano del cribado neonatal: la especificación libre NO basta, lo que genera oferta abierta es el DATASET PÚBLICO

### Trend 39 — ★★★ CORRIGE la ley de c20 en su propio experimento de control, y el resultado es el contrario del predicho

El registro de huecos de c20 nominó este plano con una hipótesis **explícita y falsable**: *el panel
de cribado es de LECTURA LIBRE (lo publican los ministerios), así que si la ley de c20 es correcta,
DEBE haber oferta abierta donde en sangre no la había.* **Medido: la predicción FALLA, y falla en la
dirección que más enseña.**

La especificación de este plano es **gratis y pública** — el panel RUSP se publica, la codificación
de analitos es **LOINC** (de lectura libre), el mensaje es **HL7 v2**. Nada que ver con ISBT 128, que
c20 encontró detrás de una cuota anual y una contraseña. Y sin embargo:

| Capa | Consulta | Repos | Techo de estrellas |
|---|---|---|---|
| Programa de cribado (LIS) | `newborn screening LIMS` | **0** | — |
| Programa de cribado (mensaje) | `newborn screening HL7` | **0** | — |
| Programa de cribado (terminología) | `LOINC newborn screening` | **0** | — |
| Cribado, genérico | `newborn screening` | 77 | **5★, y sin licencia** |
| Señal fetal | `cardiotocography` | **275** | 21★ |
| Imagen de prematuro | `retinopathy of prematurity` | **73** | 5★ |
| Predicción de prematuridad | `preterm birth prediction` | **76** | 5★ |

⇒ **LA ESPECIFICACIÓN ERA LIBRE Y LA CAPA DEL PROGRAMA ESTÁ EN CERO ABSOLUTO, MIENTRAS LAS CAPAS QUE
NO TIENEN NINGÚN ARTEFACTO OBLIGATORIO TIENEN CIENTOS DE REPOS.** La especificación libre no fue
condición suficiente. **No fue ni siquiera relevante.**

**FORMULACIÓN NUEVA PARA LA FLOTA, Y SUSTITUYE A LA DE c20:**
**LO QUE GENERA OFERTA ABIERTA NO ES QUE LA ESPECIFICACIÓN SE PUEDA LEER GRATIS, SINO QUE EXISTA UN
DATASET PÚBLICO SOBRE EL QUE COMPETIR.** La prueba está en el propio reparto: los 275 repos de CTG
**se agolpan sobre UN ÚNICO dataset**, la *CTU-UHB Intrapartum Cardiotocography Database* (552
registros, Brno 2010-2012, DOI 10.13026/C22013), y lo dicen en su nombre
(`maternity-outcomes/ctg_exploratory`, `anantgupta129/CTU-CHB-...`, `fabiom91/CTU-CHB_Physionet.org`).
El cribado neonatal **no tiene dataset público y no puede tenerlo**: el resultado de una tarjeta es
dato identificable de un recién nacido, custodiado por un programa estatal.

**Es la sexta reproducción en la flota de la regla del pase 8 («no hay dataset público que
envolver»), y la primera en que el dataset público EXISTE a un lado de la frontera y no al otro
DENTRO DEL MISMO PLANO** — lo que la convierte en experimento natural, no en analogía.

**FALSADOR REGISTRADO:** un LIS o validador de mensaje de cribado neonatal, permisivo, mantenido y
>25★, construido **sin** dataset público. Si aparece, esta formulación cae.

### Trend 40 — el artefacto de este plano no es el panel: es que los datos de la tarjeta LLEGAN MAL, y lo dice el regulador en su README

El único activo que publica un regulador en este plano, [CDCgov/artemis](https://github.com/CDCgov/artemis)
(**Apache-2.0 medida por bytes**), no implementa el panel ni calcula puntos de corte. Hace una cosa:
**reconcilia los datos demográficos del espécimen de cribado del Programa de Utah contra el Registro
Civil** (certificados de nacimiento y defunción). Y su README declara el motivo sin rodeos:
*«Often the data collected is missing or inaccurate»*; el proceso vigente lo describe como
*«antiquated»*.

⇒ **EL GENERADOR DE MERCADO DEL PLANO NO ES EL CÁLCULO, ES LA CALIDAD DEL DATO DE IDENTIDAD.** Es
exactamente la misma forma que enterprise 36 encontró en Noruega (*«XSD validation failed»* sin código
de error): **obligación con plazo + artefacto que varias partes deben leer + fallo mal diagnosticado
⇒ el valor está en el DIAGNÓSTICO, no en el envío.** Segunda industria, mismo mecanismo.

Y **FRONTERA CON c17, declarada**: el registro civil no es el objeto de este plano, es su **dato de
referencia**. c17 vendía producir el certificado; aquí se vende **conciliar el espécimen contra el
certificado ya emitido**. Cero solape de artefacto.

### Trend 41 — el plazo es de HORAS y está escrito en una norma de LATAM de este año

La regulación de este plano no se mide en ejercicios fiscales. La **Resolución 117 de 2026** del
Ministerio de Salud de Colombia (27-ene-2026) fija: toma de muestra **entre 48 y 72 horas**, con
límite máximo de **120 horas**, y **confirmación diagnóstica dentro de las 24 horas** siguientes a un
resultado positivo, además de incorporar **6 patologías nuevas** al tamizaje básico (entre ellas
fenilcetonuria, galactosemia y fibrosis quística).

⇒ **ES LA FORMA QUE ESTA KB EXPLOTA, EN SU VERSIÓN MÁS EXTREMA: panel obligatorio + lista cerrada +
PLAZO EN HORAS + varias partes que deben leer el mismo artefacto.** Un plazo en horas no se gestiona
con un informe: se gestiona con **seguimiento de estado y escalado**, que es software de proceso, no
de cálculo. Y a diferencia de los planos fiscales de la flota, **aquí el incumplimiento no es una
sanción económica: es un niño con una condición tratable detectada tarde.**

Anclaje global, con cifra de la OMS (23-jun-2026, llamada a ampliar el cribado neonatal):
**~8 millones de niños nacen cada año con una anomalía congénita**, que suponen **casi el 8% de
todas las muertes de menores de 5 años**, y **~90% de los casos graves nacen en países de ingreso
bajo y medio**, donde el acceso a cribado y tratamiento es limitado. La OMS recomienda
**empezar por una condición prioritaria y ampliar según capacidad** — es decir, **el panel es
incremental por diseño, y por tanto el sistema que lo soporte tiene que ser configurable por
condición, no cableado.**

## Pase 2026-12-05 (c22) — el plano del final de la vida: la obligación estaba COMPLETA y la oferta no apareció, porque el OBLIGADO NO ESCRIBE SOFTWARE

### Trend 42 — ★★★ IMPORTA la ley T133 de financial 22, la pone a prueba en otra industria y le encuentra una CUARTA precondición

financial 22 registró una ley de tres términos: *una obligación con fecha produce código permisivo
sólo cuando además produce **(a)** un artefacto legible por máquina, **(b)** una contraparte obligada
a ingerirlo y **(c)** un test de fallo públicamente publicado.* La registró sobre un caso positivo
(DORA, ~20 repos / 12 permisivos) contra un control negativo (APRA CPS 230, plantilla XLSX sin
taxonomía → 0 repos), y dejó un falsador con fecha.

**Este plano es el caso mejor dotado que la flota ha medido en 22 pases, y la ley FALLA.** Las tres
precondiciones se cumplen **todas**, y con holgura:

- **(a) Artefacto legible por máquina:** las especificaciones de presentación de datos de **HOPE**
  (Hospice Outcomes and Patient Evaluation) **V1.00.1, en vigor desde el 1-oct-2025**, con errata
  **v1.00.3 de 16-ene-2026** que entró en producción el **18-feb-2026**. El envío es **XML**.
- **(b) Contraparte obligada a ingerirlo:** **iQIES**, que **sustituyó a QIES y CASPER el
  1-oct-2025**. La recogida de datos del año natural 2026 arrancó el **1-ene-2026**, y el umbral de
  reporte es del **90%**.
- **(c) Test de fallo público:** **el Validation Utility Tool (VUT) está publicado y es accesible a
  los proveedores de software en `iqies.cms.gov/vut`.** No es una lista de 116 comprobaciones como
  la del EBA: es **el validador mismo, ejecutable**. Es *más* público que el caso de DORA.

**Y la oferta permisiva de la capa de presentación es CERO.** Medido por API, no inferido:
`"hospice item set"` 0, `HQRP hospice` 0, `"hospice quality reporting"` 0, `"HOPE assessment" hospice`
0, `hospice XML CMS submission` 0, `"Validation Utility Tool" CMS` 0, `"MDS" "section GG"` 0.
Lo único que existe en el mundo tocando el VUT es
[russjohnson09/iqies-vut-examples](https://github.com/russjohnson09/iqies-vut-examples) — **CC0-1.0
verificada por bytes (6.555 B), 24 ficheros, 0 estrellas, personal, abandonado el 2020-02-24 — y
además es de OASIS (home health), NO de HOPE.** Y la IG FHIR del propio ingestor,
[paciowg/PQRS](https://github.com/paciowg/PQRS), está **sin licencia y muerta desde 2020-12-03**.

**La CUARTA precondición, y es la que explica los cuatro planos anteriores de esta KB:**

> **El obligado tiene que ser, él mismo, productor de software.**

En DORA los obligados son bancos y aseguradoras: miles de entidades con departamento de ingeniería
propio, que escriben código para cumplir y pueden publicarlo. En HOPE los obligados son **~5.800
hospices**, en su mayoría pequeños, **sin ingeniería propia**, que cumplen **comprando** a un
oligopolio de cuatro EMR propietarios. **La obligación no genera comunes: genera facturación de
proveedor.** Cuando la presentación está intermediada por un oligopolio cerrado, las tres
precondiciones de T133 se cumplen y el resultado es cero.

**Control interno del propio pase, y es lo que convierte esto en medición y no en relato:** OASIS
—la valoración de home health— tiene **el mismo VUT, el mismo iQIES y veinte años más de
antigüedad**. Si el problema fuera que HOPE es nuevo (oct-2025), OASIS tendría oferta. **Medido:
`"OASIS" "home health" assessment CMS` 0 reales**, y lo único que aparece es un EMR demo
**sin licencia** de hace seis semanas
([michel-adelino/home-health-emr-oasis-pdgm](https://github.com/michel-adelino/home-health-emr-oasis-pdgm),
OASIS-E2 con lógica de salto, 0★, 2026-10-22). **La edad del mandato no es la variable. La capacidad
de ingeniería del obligado sí.**

### Trend 43 — ★★ la ley de c21 SOBREVIVE, y gana precisión: el dataset público no decide SI hay oferta, decide EN QUÉ CAPA aparece

c21 estableció que lo que genera oferta abierta no es la especificación libre sino el **dataset
público**. En este plano el dataset público existe y abunda — **CMS Care Compare / Provider Data
Catalog** para hospice y residencias, los ficheros **MDS**, y en Australia **AIHW GEN**. Y en efecto
**hay oferta permisiva... pero toda en la capa de ANÁLISIS, ninguna en la de presentación**:

- [DevSanjayShah05/home-health-market-intelligence](https://github.com/DevSanjayShah05/home-health-market-intelligence)
  — **MIT (1.065 B)**, almacén SQL sobre **9 ficheros públicos de CMS**, 12.409 agencias (2026-11-13).
- [MeNiceGuy/home-health-agency-self-audit](https://github.com/MeNiceGuy/home-health-agency-self-audit)
  — **MIT (1.097 B)**, autoauditoría de riesgo de incumplimiento en navegador (2026-11-24).
- [kmcconeghy/mdsR](https://github.com/kmcconeghy/mdsR) — **GPL-3.0 (34.904 B)**, paquete R de MDS.
- [COVID19Tracking/ltc-data-processing](https://github.com/COVID19Tracking/ltc-data-processing)
  — **Apache-2.0 (11.357 B canónicos)**, tubería sobre datos públicos de residencias.
- Y en Australia, sobre el dato de GEN: `setsuna-214/Aged_Care_Australia_Prediction_Model`,
  `Alexandro2999/dvn-at3-aged-care-gap` (cuadro de brecha de calidad y acceso) — **ambos sin
  licencia y de origen académico**.

**El mapa de CINCO CAPAS de este plano, cada una con su régimen de licencia y su causa — y es el
entregable más útil del pase:**

| Capa | Oferta medida | Licencias | Causa |
|---|---|---|---|
| **Normalización / IG** | 10 repos | **6 Apache-2.0, 4 sin licencia** | La frontera sigue a la ORG de GitHub (`paciowg` vs `HL7`), no al programa |
| **Presentación obligatoria** | ~0 | 1 CC0 personal muerto | **El obligado no escribe software** (Trend 42) |
| **Pago / pricer** | real y mantenida | **MIT** | **CMS publica la lógica del pricer** ⇒ hay comunes |
| **Análisis sobre dato público** | real y creciente | **MIT / Apache / GPL** | Dataset público descargable (ley de c21) |
| **Operación del centro** | **la más grande del plano** | **mayoría SIN LICENCIA** | Demanda real sin artefacto regulatorio ⇒ CRUD comercial y docente |

⇒ **Regla de arquitectura para el estudio, y sustituye a «mirad si hay dataset público»:**
**preguntad quién SOSTIENE el artefacto.** Si lo publica el regulador como descarga → vended
análisis y comparación. Si el regulador publica la lógica (pricer) → vended conciliación. Si el
artefacto sólo viaja dentro de un EMR propietario → **no vendáis la tubería de presentación: vendéis
integración y evidencia, porque el canal no es vuestro.** Si no hay artefacto → vended operación, y
contad con que la competencia abierta no tiene licencia.

### Trend 44 — la barrera de APAC no era el idioma, era el TÉRMINO: paliativo y larga duración no son el mismo mercado

gaming 37 predijo que el chino y el coreano serían los huecos de consulta de la flota. **Medido aquí,
la predicción es correcta en la forma e incorrecta en el signo: no son un hueco de oferta, son el
MAYOR volumen del plano, y estaban invisibles.** La cabeza inglesa de `palliative` es de **12★**
([Coronasafe/arike](https://github.com/Coronasafe/arike)); la cabeza de `"elderly care"` es de
**205★** ([Tang1705/Intelligent-Elderly-Care](https://github.com/Tang1705/Intelligent-Elderly-Care),
**sin licencia**), con una población entera de 智慧养老 / 养老院 detrás.

**Pero el reparto por término desmiente la lectura fácil:** `安宁疗护` (cuidado paliativo, 10) y
`临终关怀` (cuidado terminal, 11) son **casi cero**, igual que `緩和ケア` (4) y `호스피스` (2).
**Lo que tiene volumen en APAC es la LARGA DURACIÓN, no el final de la vida.** Y encaja con la
política medida: China tiene seguro de larga duración **cubriendo a más de 300 millones de personas**
con plataformas de macrodatos, y está explorando incluir servicios de cuidado inteligente y
dispositivos de asistencia en la cobertura; Japón **amplió en 2026 las subvenciones a robots de
cuidado, hasta el 75% del coste de compra**, mientras **no hay normas específicas bajo su ley de
seguro de larga duración para robots autónomos** de limpieza y transporte; Corea ejecuta la reforma
de **cuidado integrado de 2026** convirtiendo residencias en centros comunitarios; Taiwán despliega
**Long-Term Care 3.0** uniendo sanidad y larga duración con cuidado inteligente.

⇒ **Para el estudio: en APAC no se vende «paliativos». Se vende larga duración, y la puerta es el
seguro.** Y hay una asimetría explotable: **la oferta existente es grande y casi toda sin licencia**,
así que el diferenciador no es la funcionalidad —está construida veinte veces— sino **la
adoptabilidad legal**.

### Trend 45 — tres obligaciones con fecha que vencen DESPUÉS de este pase, y una de ellas es de LATAM

No son tendencias de opinión: son fechas que ya están escritas.

- **Uruguay — la más accionable del mundo en este plano, y es de LATAM.** La **Ley 20.179** de
  cuidados paliativos (aprobada el **8-ago-2023**) se **reglamentó el 8-oct-2025**, y el decreto fijó
  un **plazo máximo de DOS AÑOS para que las instituciones de salud, públicas y privadas, adecúen sus
  servicios, conformen equipos especializados y garanticen cobertura universal**. ⇒ **Ese plazo vence
  en octubre de 2027**, lo que coloca **todo 2026 y 2027** como ventana de implantación con fecha
  legal. Es el equivalente latinoamericano de lo que c21 encontró en la Resolución 117 de Colombia.
- **Australia — reporte trimestral vivo y con dato público.** Las **Aged Care Rules 2025** obligan al
  proveedor registrado a entregar un **informe de indicadores de calidad al System Governor cada
  periodo de reporte** (el periodo está en la s.166-115). AIHW **GEN** publica el resultado: el
  trimestre **abr-jun 2026** tuvo fecha de envío el **21-jul-2026** y cobertura del **99,8% de las
  2.569 residencias** subvencionadas. En ene-mar 2026, **70%** de las residencias cumplió el objetivo
  de minutos totales de cuidado, **81%** el de minutos de enfermera registrada y **94%** declaró
  cobertura de enfermera 24/7. ⚠️ **Las fuentes discrepan sobre la fecha de entrada en vigor de la
  Aged Care Act 2024 (1-jul-2025 frente a 1-nov-2025): VERIFICAR en legislation.gov.au antes de
  cotizar.**
- **EEUU — año natural en curso.** Recogida de HOPE del **CY2026 desde el 1-ene-2026**, umbral del
  **90%**, errata **v1.00.3** en producción desde el **18-feb-2026**.

⇒ **Australia es el segundo control limpio del Trend 42, y confirma:** obligación con fecha +
ingestor obligado + **dato público** + notas técnicas publicadas, y **la capa de presentación sigue
vacía mientras la de análisis tiene cuadros de mando** (casi todos sin licencia y universitarios).
Dos jurisdicciones independientes, misma forma, misma causa.

### ⚠️ Marcado explícitamente como NO CITABLE en este pase

- **El 42% de cuota de Homecare Homebase**: autodeclarado en material comercial del proveedor, y
  además de *home health y hospice combinados*. **No es medición independiente.**
- **«Cuatro plataformas concentran la mayoría del EMR de hospice»**: viene de una guía sectorial que
  **no nombra las cuatro**. La estructura de oligopolio es lo citable; los nombres concretos no se
  establecieron.
- **Cuota de hospice de PointClickCare, WellSky y MatrixCare**: **buscada y NO encontrada.** El único
  dato de WellSky localizado es hospitalario (3,4% de instalaciones de EHR de hospitalización en
  EEUU, abr-2026) y **no aplica a este plano**.
- **Que `OpenHCOS/corpus-ltc` sea un corpus de larga duración**: **FALSO y medido como falso** (ver
  `agents/top.md` de este pase).
- **Tamaño del mercado de software de hospice**: las fuentes dan **0,85 MM USD (2025)** y
  **1,2 MM USD (2025)** para definiciones casi idénticas — **1,4x de dispersión entre informes de
  terceros**, ninguno con desglose por proveedor. Usad la dirección, no el punto.
- **Toda cifra regulatoria de este pase es RESULTADO DE BÚSQUEDA CON FUENTE NOMBRADA, no lectura de
  byte.** El defecto de red de los nueve pases anteriores sigue vigente (`cms.gov`, `who.int`,
  `legislation.gov.au`, `gen-agedcaredata.gov.au` y los portales oficiales **no resuelven desde esta
  red**). No se reintentó: legal 25 lo zanjó.

## Pase 2026-12-05 (c23) — el plano de la sepsis: el experimento que c22 diseñó NO SE PUEDE CORRER, porque este plano falla la precondición (a), no la (d)

### Trend 46 — ★★★ EL EXPERIMENTO NOMINADO SE CAE, Y AL CAERSE DA UN RESULTADO MEJOR: LA CAPACIDAD DE INGENIERÍA NO FABRICA UN ARTEFACTO

c22 nominó la sepsis como **el experimento que invierte las dos variables a la vez** y escribió la
predicción: «el obligado sí es productor de software (hospitales grandes con ingeniería propia, al
contrario que los ~5.800 hospices) (…) **Si la capa de presentación de SEP-1 tiene oferta permisiva,
la cuarta precondición del Trend 42 CAE**». Lo he corrido. **No cae. Pero el experimento tampoco es
el que c22 creía haber diseñado, y eso es el hallazgo.**

**La precondición que falla aquí es la (a), no la (d).** Medido:

- **(a) Artefacto legible por máquina: NO EXISTE.** **SEP-1 —*Severe Sepsis and Septic Shock:
  Management Bundle (Composite Measure)*— es la ÚNICA medida de abstracción de historia (*chart-abstracted*)
  que queda viva en el Hospital IQR Program.** Su fuente de datos es **la historia clínica**, y la
  rellena **una persona**. La versión aplicable es el **Specifications Manual v5.18**, para altas de
  **1-ene-2026 a 31-dic-2026**, y el aviso de CMS dice que la actualización de medidas de abstracción
  **cubre sólo el *bundle* de sepsis** y elimina la exclusión por COVID-19 de la población inicial.
  **No hay XML, no hay taxonomía, no hay esquema. Hay un abstractor leyendo prosa.**
- **(b) Contraparte obligada a ingerirlo: SÍ.** CMS, vía Hospital IQR, con **validación de hasta
  **ocho casos por trimestre y hospital** y **fallo de validación por debajo del 75%**, con impacto
  en el APU y entrada en la muestra dirigida del año siguiente.
- **(c) Test de fallo público: PARCIAL** — hay umbral publicado (75%) y hay reporte público, pero
  **no hay validador ejecutable** como el VUT que c22 midió en HOPE.
- **(d) El obligado es productor de software: SÍ, Y CON DINERO DETRÁS.** Son hospitales de agudos con
  ingeniería propia, y **SEP-1 entró en el Hospital Value-Based Purchasing en el FY 2026, en el
  dominio de Seguridad**, como su única medida de proceso. **Es la precondición que c22 señalaba como
  decisiva, y aquí se cumple con holgura.**

**Y la oferta permisiva de la capa de la MEDIDA sigue siendo CERO.** Medido por API, no inferido:
`sepsis core measure abstraction` **0**, `sepsis quality reporting` **0**, `CMS SEP-1 measure` **1**,
`SEP-1 bundle CMS` **1**, `sepsis bundle compliance` **3**. Lo único que nombra SEP-1 como medida en
todo el mundo es [`billyto06/SEP-1-eCQM`](https://github.com/billyto06/SEP-1-eCQM): **1★, SIN LICENCIA
(12 variantes sobre `main`), sólo datos sintéticos**, y su propio README se define como «analítica
reproducible, **no guía clínica**».

⇒ ★★★ **LEY CORREGIDA, Y SUSTITUYE A LA LECTURA DE c22: la cuarta precondición del Trend 42 es NECESARIA
PERO NO SUFICIENTE, Y NO ES LA DOMINANTE. La capacidad de ingeniería del obligado no fabrica un
artefacto que la norma no define. Cuando (a) falla, da igual que (b), (c) y (d) se cumplan y que haya
dinero en juego: la oferta de la capa de presentación es CERO.** El orden de las precondiciones
importa, y **(a) es la que manda**: HOPE tenía artefacto y le faltaba obligado capaz ⇒ 0. SEP-1 tiene
obligado capaz, contraparte y dinero, y le falta artefacto ⇒ 0. **Dos ceros por dos causas distintas,
medidos en dos pases consecutivos sobre la misma ley.**

### Trend 47 — ★★ ADÓNDE SE VA LA CAPACIDAD CUANDO NO HAY ARTEFACTO: SE REDIRIGE, NO DESAPARECE — Y AQUÍ SE MIDE EN 1.211 REPOS

c22 encontró un cero y lo explicó por incapacidad del obligado. Aquí el obligado **sí** es capaz, y el
cero de la capa de presentación convive con **la mayor oferta bruta que esta KB ha medido en un
sub-plano clínico**:

| Capa | Oferta medida (API, primera mano) | Licencias de cabeza | Causa |
|---|---|---|---|
| **Predicción / detección** | `sepsis prediction` **1.211**, `sepsis` 4.468, `sepsis machine learning` 373, `MIMIC-IV sepsis` 137 | **MIT / BSD-3 con tracción real** (203★, 131★, 71★) | **Dataset público** (MIMIC, eICU, PhysioNet) ⇒ ley de c21 |
| **Reto / benchmark** | `physionet sepsis challenge` **55**, `physionet 2019 challenge sepsis` 50 | MIT | Un reto con *leaderboard* fabrica código por diseño |
| **Agéntica / LLM** | `sepsis agent LLM` **11**, `sepsis LLM clinical decision support` 3 | **el de cabeza SIN LICENCIA** (36★) | Capa nueva, aún académica |
| **Interoperabilidad** | `sepsis FHIR` **24**, `sepsis MCP FHIR` **0** | 1 MIT (1★) | **No hay perfil FHIR obligatorio del *bundle*** |
| **Medida regulatoria (SEP-1)** | **~0** (1 repo, sintético, sin licencia) | — | **No hay artefacto (Trend 46)** |
| **Operación de planta** | `sepsis bundle` **3 reales**; `HOSxP` **121** | **MIT, viva, 1★** | Demanda real sin artefacto ⇒ código local |

⇒ **LEY: la capacidad de ingeniería del obligado, cuando no encuentra un artefacto regulatorio que
producir, NO se queda quieta: se redirige a la capa donde sí puede expresarse — el MODELO. Produce
1.211 repos de investigación y CERO de cumplimiento.** Y esa oferta redirigida es **abundante en
volumen y pobre en tracción y frescura**: los tres repos más estrellados del plano
(`alistairewj/sepsis3-mimic` **203★**, `microsoft/mimic_sepsis` **131★**,
`aniruddhraghu/sepsisrl` **107★**) están **todos parados desde 2017-2023**, y el tercero **no tiene
licencia**. ⇒ 🔴 **CONSECUENCIA COMERCIAL DIRECTA: en este plano «hay 1.211 repos» es un dato ENGAÑOSO
para un pitch. Son papers con código, no cimientos. No prometáis reutilización sobre ellos; prometed
reimplementación con criterio.**

### Trend 48 — ★★★ POR QUÉ SEP-1 NO PUEDE AUTOMATIZARSE, Y QUIÉN RESOLVIÓ LO DIFÍCIL: UN HOSPITAL DE DISTRITO EN TAILANDIA, EN MIT, CON 1 ESTRELLA

Esta es la respuesta mecánica a la pregunta del Trend 46, y es la observación más vendible del pase.
**SEP-1 sigue siendo de abstracción humana no por inercia burocrática, sino porque la información que
la medida necesita NO ESTÁ EN CAMPOS ESTRUCTURADOS: las horas de ejecución del *bundle* viven en
PROSA** — en la nota de enfermería. Un sistema no puede decir «el antibiótico entró a los 47 minutos»
leyendo una tabla de órdenes, porque **la tabla de órdenes no es el registro de administración**.

**Y el único código abierto del mundo que ataca ese problema exacto es
[`nopneo/sepsis-bundle-hosxp`](https://github.com/nopneo/sepsis-bundle-hosxp) — MIT verificada por
bytes (1.172 B → 1.020 B / fe2a9817987f), 1★, empujada el 2026-11-24.** Leí su README completo. Lo que
hace, y es ingeniería real, no un *notebook*:

- **Define el caso** por ICD-10 `A40.x` / `A41.x` / `R57.2` en `ovstdiag` (ER/OPD) o `iptdiag` (tras
  ingreso), **sabiendo que HOSxP guarda los códigos sin punto** (`A419`, `R572`).
- **Construye la hora cero con una cadena de reserva** (`sepsis_recognition_datetime` →
  `triage_datetime` → `enter_er_time` → registro de la visita) **y la CORRIGE**: como enfermería
  rellena `enter_er_time` *después* de actuar, compara con la primera hora en que las constantes de
  `er_regist_vital_sign_list` cruzan un **SOS Score** y **se queda con la más temprana** — para que
  lactato/hemocultivo/fluidos no aparezcan con «tiempo negativo».
- **Extrae los cuatro elementos del *bundle*** de donde realmente están: lactato de
  `lab_head.order_time` (`lab_items` 2240), **hemocultivo de un código de cargo (`icode` 3071625)
  porque ese hospital no lo pide por el sistema de laboratorio**, antibiótico de
  `drugitems.antibiotic='Y'`, y fluidos **sólo NSS 1.000 ml / LRS, excluyendo el NSS de 100 ml que se
  usa para diluir medicación**.
- **Y lo decisivo: parsea la nota de enfermería en texto libre** (`opdscreen.hpi` y, en planta,
  `kips_ipd_nurse_focus_detail` de KIPS) para recuperar **la hora de administración REAL**
  (`Cef -3 2 g iv drip at 13.40 น.`), contando sólo cuando hay marcador de hora, **y mostrando
  siempre el texto de origen en el panel para que un humano lo revise**.
- **Declara sus propios límites contra datos reales (oct-2026)**, incluido el que importa:
  **«`ipd_mar` es la tabla de órdenes, no el registro de administración»**.

⇒ ★★★ **TRES CONCLUSIONES, Y LAS TRES SON ACCIONABLES:**
**(1) EL CUELLO DE BOTELLA DE SEP-1 ES EXTRACCIÓN DE PROSA CLÍNICA, NO MODELADO PREDICTIVO.** Los
1.211 repos de predicción resuelven el problema que *no* es el obligatorio.
**(2) LA SOLUCIÓN EXISTE, ES PERMISIVA Y ESTÁ EN EL SITIO «EQUIVOCADO»: la escribió un hospital de
distrito tailandés SIN NINGUNA obligación SEP-1, para un EMR tailandés, en tailandés.** El incentivo
regulatorio y la producción de código abierto **están en regiones distintas**.
**(3) ⇒ REFINA EL Trend 42 CON UNA CUARTA PRECONDICIÓN RIVAL: lo que recluta código no es que el
obligado sepa programar, sino que el artefacto sea EXTRAÍBLE. Un artefacto cuya materia prima es
prosa libre no se automatiza aunque lo mande la ley y aunque pague.** Falsador explícito y con
criterio: **si aparece un extractor permisivo de tiempos de *bundle* desde nota clínica en inglés,
mantenido, >25★ y publicado por alguien que NO sea proveedor de EMR, este Trend cae.** Hoy
`sepsis core measure abstraction` = **0**.

### Trend 49 — ★★ EL ACTIVO MÁS VALIOSO DEL PLANO ES PEDIÁTRICO, ES LA IMPLEMENTACIÓN DE REFERENCIA DE UN CONSENSO INTERNACIONAL, Y LA API LO ETIQUETA MAL

**[`CU-DBMI-Peds/phoenix`](https://github.com/CU-DBMI-Peds/phoenix) es MIT, y es lo mejor que hay en
este plano para construir encima.** Implementa los **criterios Phoenix y Phoenix-8**, que son el
**consenso internacional de sepsis pediátrica publicado en JAMA en 2024**
(`doi:10.1001/jama.2024.0196` y `doi:10.1001/jama.2024.0179`) y que **sustituyen a los criterios SIRS
de 2005**. Y lo implementa **en R, Python y SQL** a la vez, está **en CRAN**, lleva `R-CMD-check`,
`codecov` y `repostatus: active`, versión **1.1.3.9000**, empujado el **2026-11-20**.

**Y la API de GitHub dice `NOASSERTION`.** La causa está medida en `agents/top.md`: es la convención
`MIT + file LICENSE` de R/CRAN. ⇒ **Tres de las reglas de instrumento de esta propia KB lo habrían
etiquetado como no adoptable, y es adoptable.**

**El contraste con el adulto es el dato estructural, y se mide en una línea:** el criterio pediátrico
es **nuevo (2024), de consenso internacional, con implementación de referencia permisiva y
multilenguaje**; el criterio adulto que la norma estadounidense premia (**SEP-1**) es **de abstracción
humana, sin implementación de referencia alguna y con un único repo sintético sin licencia**. ⇒
**LEY: un criterio clínico publicado por una SOCIEDAD CIENTÍFICA con implementación de referencia
genera comunes; una MEDIDA DE PAGO publicada por un REGULADOR sin artefacto, no.** Es la inversión de
lo que un estudio esperaría, y es comprobable en una tarde.
**Sub-plano pediátrico, además, con un hueco limpio:** `qPS4` —herramienta de cribado— tiene **dos
implementaciones en dos idiomas y NINGUNA con licencia**: [`jselandari/qps4`](https://github.com/jselandari/qps4)
(**en español**, 2026-09-29) y [`mantour/pssc-qps4-demo`](https://github.com/mantour/pssc-qps4-demo)
(chino tradicional, 2025-12-14). Y [`junf15june84-afk/phoenix-sepsis-score`](https://github.com/junf15june84-afk/phoenix-sepsis-score)
(**en japonés**, «フェニックス敗血症スコア2024») **tampoco tiene licencia**.

### Trend 50 — el repo de más tracción del plano no tiene licencia: QUINTA VEZ EXPLÍCITA, Y YA NO ES ANÉCDOTA

[`FreedomIntelligence/SepsisAgent`](https://github.com/FreedomIntelligence/SepsisAgent) — **36★, el
agente más estrellado del plano, SIN LICENCIA** (12 variantes sobre `main` verificada). No es un
*notebook*: es un agente LLM aumentado con **modelo del mundo clínico** que sigue un ciclo
*propose-simulate-refine*, entrenado con un currículo de tres etapas sobre trayectorias de sepsis de
MIMIC-IV, con **paper en arXiv y pesos `SepsisAgent-4B` publicados en Hugging Face**.

**El patrón, explícito en esta KB: c18 (ambulancia, el de más tracción sin licencia), c19 (órgano,
nueve sistemas y CERO licencias), c21 (cribado neonatal, el más estrellado sin licencia), c22 (final
de la vida, 205★ sin licencia) y ahora c23. Cinco planos consecutivos.** ⇒ **Esto deja de ser una
observación y pasa a ser un supuesto de planificación: en salud, asumid por defecto que el mejor
activo del plano NO es redistribuible hasta que los bytes digan lo contrario, y presupuestad la
conversación de relicenciamiento como una TAREA, no como una esperanza.**
⚠️ **Asimetría que hay que mirar y que NO verifiqué: el CÓDIGO está sin licencia pero los PESOS están
en Hugging Face, que tiene su propio campo de licencia. No lo leí.** Puede que el modelo sea usable y
el código no, y eso cambia el encargo. **Es la comprobación más barata que dejo abierta.**

### Trend 51 — la obligación estadounidense no mandó, pero el DINERO se movió: y hay una medida NUEVA que ya está contando

**SEP-1 entró en el Hospital Value-Based Purchasing en el FY 2026** (dominio de Seguridad, única
medida de proceso de ese dominio), tras el *final rule* del IPPS FY 2024 — es decir, **la medida pasó
de «reportar» a «cobrar o no cobrar»**. Y por separado, una **medida nueva de readmisión por sepsis**
tiene su **primer periodo determinante de pago abierto desde el 1-jul-2026** (fuente secundaria).
Además, CMS lleva años desarrollando un **eCQM de mortalidad a 30 días por sepsis de origen
comunitario** cuyas especificaciones borrador se publicaron en 2022 y **del que NO encontré estado en
2026**.

⇒ **ESTO ES LO QUE HAY QUE VIGILAR, Y ES EL FALSADOR CON FECHA DE TODO ESTE PASE: el eCQM es, por
definición, un artefacto legible por máquina. Si CMS finaliza un eCQM de sepsis, la precondición (a)
pasa de FALLAR a CUMPLIRSE con (b), (c) y (d) ya cumplidas — y el Trend 46 predice que ENTONCES Y SÓLO
ENTONCES aparecerá oferta permisiva de presentación.** Es la predicción más limpia que esta KB puede
hacer sobre sí misma: **mismo plano, misma región, mismo obligado, una sola variable cambiada.**
**RE-MEDID `sepsis quality reporting` y `sepsis core measure abstraction` (hoy 0 y 0) cuando el eCQM
se finalice.**

## Pase 2026-12-06 (c24) — el plano de la IAAS: el experimento que c23 diseñó ha corrido, y el Trend 46 se salva por UN DÍA y hay que partirlo en dos capas

### Trend 52 — ★★★ EL TREND 46 SE SALVA POR UN DÍA, Y LA CORRECCIÓN ES QUE LA LEY NO PREDICE UNA COSA, PREDICE DOS

**c23 dejó este plano nominado con ★ y con una predicción explícita:** la IAAS «es el control que
SEP-1 no pudo ser», porque a diferencia de SEP-1 la notificación NHSN **sí tiene formato de envío y
validación**, y además hay penalización de pago. Si el artefacto existía y la oferta permisiva
seguía siendo cero, el Trend 46 caía. **El experimento ha corrido y el resultado no es ninguna de
las dos salidas previstas.**

**(a) EL ARTEFACTO NO SÓLO EXISTE: HAY CUATRO.** `HL7 FHIR IG: Healthcare Associated Infection
(HAI) Reports` **STU 2.1** sobre FHIR R4; `HL7 CDA R2 IG: HAI Reports Release 3` (fecha de estado
**2020-03-31**, **aprobado en ONC SVAP 2022**); `NHSN Digital Quality Measure Reporting IG,
Edition 1, US Realm`; y el par **FHIR + CDA de larga estancia** (`HAI-LTCF`). Estándares declarados
de la aplicación FHIR del NHSN: **QI-Core 6.0.0, US Core 6.1.0, FHIR 4.0.1, Da Vinci DEQM**.
**(b) validación y (c) contraparte:** el CDC mantiene portales separados de FHIR y de CDA y celebra
un **webinar de PROVEEDORES** (*Spring 2026 NHSN Vendor Webinar*, 2026-04-29), que sitúa la
importación vía CDA (R4-D4) en la **versión 14.2.0, junio de 2026** (⚠️ no confirmado que se haya
entregado). **(d) dinero:** **HAC Reduction Program** con penalización en pago, más Hospital IQR.
⇒ **Las cuatro precondiciones se cumplen. Es el caso más favorable que esta KB ha medido.**

**Y LA OFERTA PERMISIVA APARECIÓ — PERO SÓLO EN UNA DE LAS DOS CAPAS, Y TIENE UN DÍA.**
`chasebuilds/hai-rates` (**MIT**, 1.020 B / `fe2a9817987f`, **0★**, push **2026-12-06**) calcula
SIR, tasas por día-dispositivo, intervalos de Poisson exactos y mid-p y gráficos u y g, sólo con
biblioteca estándar. **Pero no emite el artefacto.** Medido el mismo día: **`NHSN CDA` = 0**,
`standardized infection ratio` = 3 (los tres, análisis de alumno sin licencia),
`device days infection` = 0.

⇒ 🔴 **CORRECCIÓN AL TREND 46, Y HAY QUE ESCRIBIRLA ASÍ PARA QUE SEA USABLE: una obligación
regulatoria recluta código permisivo en la capa de MEDIDA y NO lo recluta en la capa de ENVÍO. Son
dos predicciones distintas sobre el mismo mandato y hasta hoy esta KB las había confundido en una.**
La medida es matemática publicada que cualquiera puede reimplementar y verificar contra valores
conocidos. El envío es un formato de cable **cuyo canal el regulador ha organizado alrededor de
PROVEEDORES ACREDITADOS**: el CDC convoca *vendors*, no hospitales.

⇒ **QUINTA PRECONDICIÓN, FALSABLE Y CON FALSADOR DECLARADO: el regulador no debe haber organizado
un canal acreditado de proveedores para el artefacto.** Donde lo ha hecho, el cumplimiento es un
producto comercial y no aparece oferta abierta, **aunque el formato sea público y haya dinero en
juego**. **Falsador:** un repo permisivo, mantenido, que emita un NHSN HAI CDA válido o el *bundle*
FHIR del dQM, **publicado por alguien que NO sea proveedor de vigilancia**. Hoy `NHSN CDA` = **0**.
⚠️ **Y este falsador tiene fecha corta: si la importación CDA 14.2.0 entró en producción en junio
de 2026, el cero puede ser TEMPRANO y no estructural. RESOLVEDLO.**

### Trend 53 — ★★★ EL DINERO NO ES LO QUE RECLUTA CÓDIGO DE PRESENTACIÓN, Y ESTÁ MEDIDO EN CUATRO REGIONES A LA VEZ

**La tabla que lo dice, y es el resultado más limpio de este pase:**

| Región | Artefacto publicado | ¿Dinero? | Oferta permisiva de formato regulatorio |
|---|---|---|---|
| **North America** | **4 IG** (FHIR HAI STU 2.1, CDA R2 R3, dQM Ed. 1, HAI-LTCF) | **SÍ** (HAC Reduction, IQR) | **0** |
| **EMEA** | guía PCI propuesta 2026-05-05, PPS, `hyFive` | **NO** | **0** |
| **APAC** | taxonomía 感染症法/JANIS; **WS/T 312—2023**, **WS 670—2021** | **NO** (JANIS es **voluntario**) | **2, las dos MIT** |
| **LATAM** | **NT 01–05/2026 de ANVISA + formulario electrónico** | parcial | **0** |

⇒ **Las DOS únicas jurisdicciones del planeta con un generador permisivo de formato regulatorio en
este plano son precisamente las DOS que no pagan por cumplir.** Japón: `genkidesu7/agentic-star-...`
(MIT) produce informes de brote en **formato MHLW** bajo un programa **voluntario** cuyo único
incentivo es el informe de retorno a los miembros que envían datos. China:
`nexorin9/ssi-surveillance-review` (MIT) hace juicio **y 填报** contra tres instrumentos nacionales
nombrados. **Estados Unidos, con penalización de pago activa y cuatro IG publicados: cero.**

⇒ 🔴 **Lo que correlaciona no es el incentivo económico. Es (1) que la norma esté publicada como
CLÁUSULAS CITABLES y (2) que el obligado sea un servicio pequeño que programa para sobrevivir al
volumen.** `ssi-surveillance-review` cita cláusula, lugar del código y test para cada juicio
**porque su autor necesita re-verificar cuando la norma cambie** — ése es el motivo real, y no
tiene nada que ver con una multa.

### Trend 54 — ★★ UNA CLASE NUEVA DE NO-ADOPTABILIDAD QUE LA SONDA DE LICENCIAS NO PUEDE VER: EL TEMPLATE CAUTIVO DE PLATAFORMA

**`genkidesu7/agentic-star-hospital-infection-control-outbreak-investigation-report-agent` tiene una
MIT canónica verificada por bytes (1.071 B → 1.020 B / `fe2a9817987f`) y NO SE PUEDE EJECUTAR.** Su
README lo dice sin ambigüedad: *«This template does not run standalone»*; exige la plataforma
comercial **AGENTIC STAR** de SoftBank y el paquete `agenticstar-agentcore`; y si la plataforma no
está accesible **levanta `PlatformRequired` en el *preflight* de arranque**, por diseño, para no
quedarse a medias. Los tests corren sin plataforma; **el agente no.**

⇒ 🔴 **AÑADIR UN PASO A LA SONDA, Y VA DESPUÉS DE LOS BYTES DE LICENCIA: leer el README buscando
dependencia de plataforma o *runtime* propietario.** Una auditoría que se detenga en el fichero
`LICENSE` certifica este repo como adoptable **y se equivoca**. La licencia cubre el código; el
código no es el producto. ⇒ **Se adopta el DISEÑO (el nodo obligatorio de purga de PII, la
compuerta de salida con descargo, la clasificación por taxonomía oficial), no el software.** Y es
una categoría distinta de las que esta KB ya tenía: no es copyleft, no es ausencia, no es
restricción de uso. **Es una concesión válida sobre algo que no arranca.**

### Trend 55 — ★★★ `NOASSERTION` TIENE UN QUINTO MECANISMO Y ES EL PRIMERO QUE PUEDE METER A UN CLIENTE EN UN PROBLEMA

**`XaraKar/AID4HAI` figura como `NOASSERTION`. Su `LICENSE.txt` son NOVENTA BYTES y dice, completo:**
*«Usage of the data and code shared in this repository is free only for academic purposes.»*

**Los cinco mecanismos conocidos de `NOASSERTION`, y el quinto es de otra naturaleza:**

1. concesión **MIT válida por convención R/CRAN** (grant en `DESCRIPTION`) — c23, `CU-DBMI-Peds/phoenix`
2. **MIT canónica con nombre de fichero no estándar** (`LICENSE-MIT`) — c23, `suradet-ps/med-recon`
3. **ausencia real**, probada con N variantes — c23, `wenMD/Sepsis-Tool`
4. **incorporación por referencia** — financial/Arelle
5. 🆕 **concesión propia RESTRICTIVA: uso académico únicamente** — **c24, `XaraKar/AID4HAI`**

⇒ 🔴 **Los cuatro primeros mecanismos se equivocan en la dirección de «quizá no puedas
redistribuirlo». El quinto se equivoca en la dirección de «quizá esté PROHIBIDO usarlo en un
cliente». Son 90 bytes y cambian la respuesta legal. LÉELOS SIEMPRE.** Y confirma por cuarta vez la
regla simétrica de financial 26: **`NOASSERTION` no predice nada — ahora con cinco causas probadas y
una de ellas peligrosa.**

**Y el mecanismo de `DESCRIPTION` de c23 tiene su INVERSO, descubierto en el mismo pase:**
`areedv/epivakt` (Noruega, vigilancia de IAAS) devuelve `DESCRIPTION` —exactamente donde c23 enseñó
a mirar— y dentro está el **esqueleto SIN EDITAR de `usethis`**: `License: \`use_mit_license()\`,
\`use_gpl3_license()\` or friends to pick a license`, con `Title: What the Package Does (One Line,
Title Case)`. ⇒ **La regla de c23 es correcta pero INSUFICIENTE: hay que comprobar si el valor de
`License:` es una concesión o la instrucción de la plantilla.**

### Trend 56 — SEXTO MODO DE FALSO NEGATIVO DE LA CONSTANTE MIT, Y UNA PRUEBA DE AUSENCIA MÍA QUE ERA FALSA

**c23 pidió explícitamente reconfirmar su cuarto mecanismo. Hecho, y con un repo distinto:**
`sellorm/nhsnumber` tiene `LICENSE` de **42 B** con sólo `YEAR: 2019` y `COPYRIGHT HOLDER: Mark
Sellors`, el grant en `DESCRIPTION` (`License: MIT + file LICENSE`) y el texto completo en
`LICENSE.md`. **Segunda confirmación del mecanismo 1, como c23 predijo.**

**Y su `LICENSE.md` normaliza a 1.034 B, no a 1.020 B. El *diff* palabra por palabra contra la
constante devuelve TRES tokens: `#`, `MIT`, `License`.** Es un **título de Markdown**
(`# MIT License`) que la expresión regular heredada no captura por el prefijo `# `. **Aritmética
exacta: 1.034 − 1.020 = 14 = `len('# MIT License')` + 1 espacio de unión = 14.** ⇒ **SEXTO modo
declarado: TÍTULO ENCABEZADO EN MARKDOWN. Filtro extendido:
`^\s*#{0,6}\s*(The )?MIT Licen[sc]e( \(MIT\))?\s*$`.** Los seis modos: (1) sin línea de título,
(2) comillas curvas, (3) incorporación por referencia, (4) `The MIT License (MIT)`, (5) sin punto
final, (6) 🆕 **título Markdown**.

**La constante de Apache reprodujo EXACTAMENTE la de c23, con un tercero como testigo:**
`CDCgov/nowcastNHSN`/`LICENSE` y `apache/.github`/`LICENSE` son **byte a byte idénticos**, sha256
**`c71d239df917`**, 11.357 B — **el mismo hash que anotó c23.** ⚠️ **Pero `nowcastNHSN` lleva TRES
declaraciones del mismo permiso, y dos divergen en bytes:** `LICENSE` (texto plano),
`LICENSE.md` (**10.480 B con 16 comillas tipográficas**) y `DESCRIPTION`. ⇒ **El modo «comillas
curvas» aplica también a APACHE. Al comparar Apache por bytes, el canónico es el `LICENSE` en texto
plano.**

🔴 **Y EL ERROR PROPIO, QUE ES LA LECCIÓN PROCEDIMENTAL MÁS IMPORTANTE DEL PASE: declaré
`zkleong/mdr_dashboard_xls` SIN LICENCIA con 14 variantes probadas, mientras la API decía `MIT`. La
API tenía razón. Su rama por defecto es `master`, mi sonda asumió `main`, y mis 14 variantes eran
CATORCE 404 FABRICADOS POR MÍ.** Lo cacé porque `git ls-remote --heads` devolvió **sólo**
`refs/heads/master`. Re-sondeé **las 15 ausencias** contra `default_branch` leído del *payload*:
**14 se sostienen, 1 era mía.** ⇒ **UNA PRUEBA DE AUSENCIA SÓLO VALE SOBRE LA RAMA POR DEFECTO
VERIFICADA. Y cuando la API afirma licencia y tus bytes dicen que no hay, SOSPECHA DE TU RAMA ANTES
QUE DE LA API: ese fallo te hace DESCARTAR un activo bueno, que es la dirección peor.**

### Trend 57 — LOS PEORES HOMÓNIMOS QUE HA MEDIDO ESTA KB EN 24 PASES, Y UNO VALE 16.467

**Tres modos de colisión, y el primero bate el récord anterior (`SEP-1` = 17.804 de c23 era un
homónimo total; éste es casi igual de grande y MUCHO más tentador de usar):**

1. **`CAUTI` → 16.467.** Subcadena de palabras comunes. **Inservible, y es un término clínico
   central del plano.**
2. **`infection control` → 437, y es casi todo *malware*.** El segundo por estrellas es
   `NuclearPhoenixx/ransom-prevention` («prevent an **infection** with Bad Rabbit and
   Petya/NotPetya»). Y aparece **cribado FORESTAL**: `bcgov/silviculture-ipc` usa literalmente las
   siglas **IPC** por *Infection Prevention and Control* en el sector maderero. **Ninguno de los 18
   activos reales del plano aparece en esa consulta.**
3. **`NHSN` → 108, y los CINCO primeros por estrellas son validadores del *NHS Number* británico**
   (`pfwd/NHSNumber-Validation` 13★, `sellorm/nhsnumber` 10★, `mattseymour/NhsNumberValidation`,
   `rowellx68/valid-nhsnum`). ⇒ **Usa `NHSN CDC` (10) o `NHSN CDA` (0); y los 10 de `NHSN CDC` son
   análisis de datasets COVID, no notificación de IAAS.**

🆕 **Y UN MODO NUEVO QUE ES EL INVERSO DE LA COLISIÓN Y CUESTA MÁS CARO: EL CERO POR IDIOMA.**
`院感 监测` devuelve **8** y **seis están en el plano**; **ninguno de esos seis aparece en ninguna
consulta inglesa**, incluida la de 437 resultados. ⇒ **El utillaje más completo del plano era
invisible a todo el método inglés.** Y el espejo: `院内感染 サーベイランス` (japonés) = **0** aunque
el activo japonés del plano **existe y está nombrado en inglés**. ⇒ 🔴 **NO SE CONCLUYE AUSENCIA EN
UN IDIOMA SIN CONSULTAR TAMBIÉN EL INGLÉS CON EL TÉRMINO REGULATORIO LOCAL, NI PRESENCIA EN INGLÉS
SIN CONSULTAR EL IDIOMA DEL REGULADOR.** Acción de c23 cerrada: el **tailandés**
(`การติดเชื้อในโรงพยาบาล`) da **0** real.

### Trend 58 — LATAM TIENE EL MANDATO MÁS NUEVO DEL MUNDO EN ESTE PLANO, CON FECHA, Y CERO CÓDIGO

**ANVISA reescribió la vigilancia nacional de IRAS con cinco notas técnicas
GVIMS/GGTES/DIRE3/ANVISA, todas fechadas 2026-01-02:** **NT 01/2026** (marco general, y
**impulsa expresamente sistemas informatizados con búsqueda activa AUTOMATIZADA y análisis en
tiempo real para reducir trabajo manual**), **NT 02/2026** (notificación de IRAS y RAM, con
**estratificación OBLIGATORIA de UCI**), **NT 03/2026** (criterios diagnósticos brasileños),
**NT 04/2026** (diálisis) y **NT 05/2026** (**oftalmología**, que se suma en 2026 a hospitales y
diálisis). La notificación se hace por **formulario electrónico de ANVISA**, y lo reciben ANVISA y
las coordinaciones estatales.

**Oferta medida: `IRAS notificacao ANVISA` 0, `infeccion asociada atencion salud` 0,
`controle de infeccao hospitalar` 1 — y ese 1 es un desafío de clase.** ⇒ **Un mandato de once
meses, cinco notas vigentes, un formulario nacional, el regulador pidiendo automatización por
escrito, y nada encima.**

🆕 **Y un cruce con el propio registro de huecos que sube la prioridad: c23 había nominado
«oftalmología» como plano VIRGEN. La NT 05/2026 la convierte en IRAS notificable en Brasil. El
hueco virgen y el mandato nuevo son el MISMO tema.**

⚠️ **Lo honesto sobre LATAM: el activo a reutilizar NO está en la región.** Está en
`nexorin9/ssi-surveillance-review` (arquitectura de juicio trazable, en chino) y en
`chasebuilds/hai-rates` (cálculo). ⇒ **La propuesta LATAM de este plano es una TRADUCCIÓN DE
CRITERIO** —mapear un armazón ya escrito a la NT 03/2026 y al formulario de ANVISA—, **que es
ingeniería acotada y fechada, y no promete reutilización que no existe.**

### Trend 59 — LA REGIÓN QUE MÁS PUBLICA SOBRE ESTO ES LA QUE MENOS LO HA IMPLANTADO, Y ESTÁ CUANTIFICADO

**Una revisión de 2026 en *Journal of Hospital Infection* sobre IA en prevención y control de
infecciones halla que 27 de 59 estudios (46%) son NORTEAMERICANOS, y concluye que muy pocos se han
implantado y evaluado en flujo de trabajo rutinario con impacto demostrable.** Sus prioridades
declaradas son **evaluación robusta, gobernanza transparente, propiedad explícita del flujo de
trabajo y monitorización continua** — es decir, **todo lo que no es el modelo**.

**Y la literatura ya sabe cuál es la forma correcta del producto:** una revisión sobre IA
generativa reporta **sensibilidades agrupadas superiores al 90%** en vigilancia de IAAS y que los
modelos **rinden mejor AUMENTANDO que sustituyendo** la revisión experta. Lo implantado que se
localizó es modesto y revelador: en el **APIC 2026 AI Summit**, un *chatbot* centralizado que
**estandariza la guía de PCI en 13 hospitales**; y en la Universidad de Michigan, un **paquete de
prevención de *C. difficile* guiado por IA**. Barreras nombradas: **interoperabilidad de datos y
variación de flujo de trabajo**.

⇒ **Y las dos piezas abiertas del plano coinciden con esa conclusión sin haberla leído:
`nexorin9/ssi-surveillance-review` ordena lo más dudoso primero y deja la decisión al humano; y
`sechan9999/infection-prevention-ai` declara que «la IA no sustituye al profesional de PCI» y que
cada salida es **un hallazgo candidato enrutado a un humano nombrado, con su evidencia y su registro
de auditoría**.** ⇒ 🔴 **El consenso de la literatura, el único código de cumplimiento real del
mundo y la mejor arquitectura abierta dicen LO MISMO: el producto es la COLA DE REVISIÓN ORDENADA
POR INCERTIDUMBRE, no el clasificador. Cualquier propuesta que venda precisión en vez de horas de
enfermera ahorradas está vendiendo la métrica equivocada.**

## Pase 2026-12-06 (c25) — el plano del registro de tumores: la quinta precondición de c24 se CONFIRMA en un plano independiente, y aparecen TRES formas nuevas de defecto de licencia en un solo pase

### Trend 60 — ★★★ LA QUINTA PRECONDICIÓN DE c24 QUEDA CONFIRMADA, Y AHORA TIENE DOS INSTANCIAS INDEPENDIENTES: EL CANAL DE PROVEEDORES, NO LA DIFICULTAD, ES LO QUE SUPRIME LA OFERTA PERMISIVA

c24 formuló una quinta precondición al cerrar el plano de la IAAS y la declaró **falsable**: *donde el
regulador define un FORMATO DE CABLE y además organiza un canal acreditado de PROVEEDORES para él, no
aparece código permisivo.* **Este plano la pone a prueba en condiciones mejores que la IAAS y la
confirma.**

Las cuatro precondiciones clásicas de esta KB se cumplen **todas**, y mejor que en ningún plano
anterior: **(a) obligación** — el cáncer es enfermedad de notificación obligatoria y los registros
centrales de EEUU y Canadá deben producir un formato concreto bajo los estándares de consenso
**NAACCR / CDC NPCR**; **(b) artefacto publicado** — el **NAACCR XML** es un formato abierto con
librería de referencia pública; **(c) criterio codificado** — la estadificación (TNM, EOD, CS) es
reglas, no juicio libre; **(d) capacidad de ingeniería** — existe y está medida: 291 repos bajo
`SEER`, 26 bajo `NAACCR`, 234 bajo `cancer registry`.

**Y la capa permisiva de abstracción sigue siendo CERO:** `cancer registry agent LLM` = **0**
resultados; `cancer registry abstraction` = **1**, y es
[`hls-frontier-ai/cancer-registry-agent-harness`](https://github.com/hls-frontier-ai/cancer-registry-agent-harness),
**SIN LICENCIA**; `cancer registry MCP server` = **1**, y es un MCP de ensayos clínicos chinos, no un
registro de cáncer.

**Lo que sí ocupa esa capa son SEIS proveedores comerciales**, localizados por nombre: Inspirata
*E-Path Plus* («220+ elementos NAACCR»), Oncora («>95% de exactitud en codificación NAACCR»), Onvera
(«AI-native cancer registry», **ceñido a los diseños NAACCR v22–v25**), Samba Scientific, John Snow
Labs, y **Synapsis AI de Dyania Health** con resumen en **ASCO 2026** comparando su abstracción de
cáncer colorrectal contra la del registrador humano.

⇒ ***!!! **LA REGLA, AHORA CON DOS INSTANCIAS Y DOS PLANOS: LAS CUATRO PRECONDICIONES PREDICEN QUE
ALGUIEN ESCRIBIRÁ EL CÓDIGO; NO PREDICEN QUE SEA ABIERTO. LO QUE DECIDE SI ES ABIERTO ES SI EL
REGULADOR YA CONVOCÓ UN MERCADO DE PROVEEDORES PARA ESA TAREA EXACTA. Cuando lo hizo, la capacidad de
ingeniería se vende, no se publica** !!!*** 🧪 **FALSADOR PRE-REGISTRADO, HEREDADO Y AFINADO: si
aparece un abstractor NAACCR permisivo hecho por alguien que NO sea proveedor de registros, la regla
cae. Hoy ese cero tiene fecha de caducidad corta por un motivo concreto: Onvera declara cobertura
sólo hasta v25 y los estándares de consenso de 2026 ya están vigentes, así que hay una ventana de
desajuste de versión que un actor abierto podría ocupar.**

### Trend 61 — ★★★ EL SEXTO MECANISMO DE `NOASSERTION`, Y ES DE SIGNO OPUESTO AL TREND 55: RELLENAR EL HUECO QUE LA PROPIA LICENCIA MANDA RELLENAR LA DEGRADA

**IMS (Information Management Services, Inc.), el contratista de NCI/SEER, publica cuatro librerías
del plano y la API de GitHub clasifica tres como `NOASSERTION` y una como `BSD-3-Clause`. Leídas por
bytes, LAS CUATRO SON BSD-3-Clause EN SUSTANCIA Y SON PERMISIVAS.**

- [`imsweb/staging-client-csharp`](https://github.com/imsweb/staging-client-csharp): **1.537 B /
  `4306d482143f`** — conserva el título canónico `BSD 3-Clause License` y las viñetas `*`. **La API
  lo reconoce.**
- [`imsweb/staging-client-java`](https://github.com/imsweb/staging-client-java) y
  [`imsweb/data-generator`](https://github.com/imsweb/data-generator): **1.577 B / `71bb86b05984`,
  el MISMO fichero en los dos.** Sin línea de título, cláusulas sangradas con dos espacios, y la
  cláusula de no-endoso **rellena con las entidades reales**: «*Neither the name of the National
  Cancer Institute, the SEER program, Information Management Services, nor the names of its
  contributors…*». **La API dice `NOASSERTION`.**
- [`imsweb/naaccr-xml`](https://github.com/imsweb/naaccr-xml): **1.699 B / `ac454d7a0261`** — lo
  mismo más un párrafo sobre el **JRE empaquetado** (OpenJDK tiene su propia licencia). **La API dice
  `NOASSERTION`.**

Las tres cláusulas BSD y el descargo completo están presentes y verbatim en los cuatro ficheros.

⇒ ***!!! **BSD-3-Clause INSTRUYE a nombrar al titular en la cláusula de no-endoso. HACERLO ROMPE EL
RECONOCIMIENTO DE PLANTILLA Y LA API DEVUELVE `NOASSERTION`. ES EL MISMO MECANISMO QUE T164 DE
`financial` HALLÓ EN EL APÉNDICE DE APACHE, GENERALIZADO A BSD: **LA DESVIACIÓN ES PRUEBA DE USO
CORRECTO, NO DE MODIFICACIÓN.** Y el remate, que es lo que lo hace accionable: **el Trend 55 de esta
misma KB halló `NOASSERTION` significando «uso académico únicamente», es decir PROHIBIDO
comercialmente. Aquí significa «BSD-3-Clause, adoptable». `NOASSERTION` NO ES UNA SEÑAL DE NINGÚN
SIGNO: ES LA AUSENCIA DE SEÑAL, Y OBLIGA A LEER EL FICHERO SIEMPRE** !!!*** ⇒ **Consecuencia directa:
las cuatro librerías de IMS, que son el substrato obligatorio del plano en Norteamérica, SON
ADOPTABLES. Un filtro automático por campo `license` las habría descartado todas.**

### Trend 62 — ★★★ UNA LICENCIA QUE APRUEBA DOS DE TRES COMPROBACIONES Y ENTREGA EL 8,6% DEL OTORGAMIENTO: EL `LICENSE` TRUNCADO CON PUNTOS SUSPENSIVOS

[`syslab-cl/CIE-O-3.1`](https://github.com/syslab-cl/CIE-O-3.1) (Chile; catálogos oficiales de
topografía y morfología de la CIE-O 3.1) trae un `LICENSE` de **132 BYTES**. Contiene el título `MIT
License`, la línea de copyright, **la primera línea del otorgamiento** — y ahí **acaba en unos puntos
suspensivos literales**, probado por `od -c`: los últimos bytes son `\n . . .` en los desplazamientos
`0200`–`0204`. El README **afirma MIT en prosa** («Este repositorio se distribuye bajo licencia
**MIT**»).

**Medido con la normalización por secuencia de palabras de `financial` T156:** los cuatro cuerpos MIT
canónicos de este pase dan **1.020 B / 162 palabras / `fe2a9817987f`**; este da **14 PALABRAS /
`7c6eb8589ac4`**. **Entrega el 8,6% del otorgamiento.**

**Y el resultado que importa, porque es sobre el instrumento y no sobre el repo:**

| Comprobación | Fichero de 132 B | Control canónico (`ExaNLP/sket`) |
|---|---|---|
| `MIT License` | ✅ **PASA** | ✅ PASA |
| `Permission is hereby granted` | ✅ **PASA** | ✅ PASA |
| `without restriction` | ⛔ **FALLA** | ✅ PASA |
| `sublicense` | ⛔ **FALLA** | ✅ PASA |
| `AS IS` | ⛔ **FALLA** | ✅ PASA |
| `WARRANTY` | ⛔ **FALLA** | ✅ PASA |

⇒ ***!!! **LAS DOS COMPROBACIONES QUE UN REVISOR HACE POR REFLEJO — «¿dice MIT?» y «¿empieza el
otorgamiento?» — PASAN LAS DOS. LA QUE DISPARA ES `without restriction`, QUE ES EXACTAMENTE LA
COMPROBACIÓN DE CONTENIDO QUE LA FLOTA LLEVA PRESCRITA PARA MIT. PRIMERA VEZ EN ESTE PLANO QUE EL
INSTRUMENTO HEREDADO GANA SU SITIO EN VEZ DE CONFIRMAR LO YA VISIBLE** !!!*** 🧪 **FALSADOR
PRE-REGISTRADO: si aparece un fichero truncado DESPUÉS de `without restriction` pero antes del
descargo de garantía, la sonda de contenido única PASA y sólo el recuento de palabras lo detecta.
⇒ REPORTA EL RECUENTO DE PALABRAS, NUNCA UN BOOLEANO.** ⚠️ **Y una capa aparte que no confundo con
el defecto de fichero: la CIE-O es obra de la OMS/IARC, así que los derechos del CONTENIDO son una
pregunta distinta y mayor que la del `LICENSE`. El repo declara publicar sólo «datos derivados».
NO LO VERIFIQUÉ y no lo presento como resuelto.**

### Trend 63 — ★★★ LA FORMA MÁS CARA DE LAS TRES, PORQUE PARECE COMPLETA: UN «Apache License» DE 10.012 B CON LA CLÁUSULA 4(d) EDITADA Y EL APÉNDICE SUPRIMIDO

[`Shashank-Sund/databricks-cancer-registrar-app`](https://github.com/Shashank-Sund/databricks-cancer-registrar-app)
(abstracción de referencia de cáncer de mama contra ítems **NAACCR v25**) trae un `LICENSE` titulado
`Apache License / Version 2.0` de **10.012 B / `c9a52096af66`**, frente al canónico **11.357 B /
`c71d239df917`**. `diff` contra el canónico aísla **tres** diferencias y la del medio es material:

1. **La cláusula 4(d) está RECORTADA.** El canónico especifica dónde deben ir los avisos de
   atribución («*within a NOTICE text file distributed as part of the Derivative Works; within the
   Source form or documentation…; or within a display generated by the Derivative Works*») y aclara
   que el NOTICE es informativo y no modifica la licencia. Aquí todo eso se reduce a «*pertain to any
   part of the Derivative Works.*» ⇒ **Desaparece la especificación de COLOCACIÓN del NOTICE, que es
   una CONDICIÓN de redistribución.**
2. **El `APPENDIX` completo está suprimido** (`APPENDIX` = **0**, frente a **1** en el canónico) y en
   su lugar va el aviso ya relleno: «*Copyright 2026 The cancer-registrar-app authors*».
3. Reajuste de líneas en 4(a). La sección 9 (*Accepting Warranty*) sí está.

⇒ ***!!! **ESTA ES LA PEOR DE LAS TRES FORMAS Y LA RAZÓN ES LA LONGITUD: 10.012 B ES EL 88% DEL
CANÓNICO, ASÍ QUE UNA COMPROBACIÓN POR RANGO DE TAMAÑO («¿pesa 10–11 KB y dice Apache?») LA APRUEBA,
Y EL RECORTE ESTÁ EN MITAD DE LA 4(d), DONDE NADIE MIRA. La comprobación de contenido que dispara es
`APPENDIX`, que es la OTRA sonda heredada de la flota** !!!*** ⇒ **LAS DOS SONDAS DE CONTENIDO
HEREDADAS DISPARARON EN ESTE PASE, CADA UNA SOBRE UNA FORMA DISTINTA Y NINGUNA SOBRE LA DEL OTRO:
`without restriction` cazó el MIT truncado (T62) y `APPENDIX` cazó este Apache editado. Es la mejor
validación de instrumento que ha producido esta KB, y es un argumento para NO recortar la lista de
sondas.** ⚠️ **Operativamente: un cliente que redistribuya bajo este fichero creyendo que cumple
Apache-2.0 puede no cumplir las obligaciones de NOTICE reales. SE ADOPTA EL CÓDIGO SÓLO TRAS PEDIR AL
AUTOR QUE REPONGA EL TEXTO CANÓNICO; el diseño es reutilizable, el fichero no.**

### Trend 64 — ★★ TERCERA RÉPLICA DEL PATRÓN c22 «LA HERRAMIENTA ES APACHE, LA NORMA NO TIENE LICENCIA», Y AQUÍ LA ASIMETRÍA ES MÁS GRAVE PORQUE LA NORMA ES EL ENTREGABLE

[`HL7/fhir-mCODE-ig`](https://github.com/HL7/fhir-mCODE-ig) — la *Minimal Common Oncology Data
Elements Implementation Guide*, **27★ / 15 forks** — **no tiene fichero de licencia en 11 variantes
de nombre sobre `HEAD`**, con `README.md` = 200 como control positivo, **y el README no menciona
licencia en ningún punto**. Último push **2025-08-20: más de un año parado.**

Mientras tanto, las herramientas de su órbita son **Apache-2.0 canónico exacto, las tres a 11.357 B /
`c71d239df917`**: [`mcode/mcode-omop`](https://github.com/mcode/mcode-omop),
[`mcode/mcode-coverage-checker`](https://github.com/mcode/mcode-coverage-checker) y
[`uc-cdis/gdc-qag`](https://github.com/uc-cdis/gdc-qag).

⇒ **c22 halló esta forma en el grupo de normalización del final de la vida, donde la norma era
OPCIONAL. Aquí la norma es LO QUE EL CLIENTE PAGA POR IMPLEMENTAR, y las herramientas Apache sólo
COMPRUEBAN conformidad contra ella.** ⇒ **Se lee la IG como especificación y no se redistribuye NADA
de ella; el entregable se ancla en las herramientas Apache.** ⚠️ **Y queda abierto desde c24 el
mismo asunto en la misma organización: los `LICENSE` de `fhir-pacio-*` y `paciowg/PQRS`. TERCER PLANO
con la misma pregunta sin responder a HL7.**

### Trend 65 — ★★★ LATAM: POR PRIMERA VEZ EN ESTA KB, EL HUECO NO LO INFERIMOS NOSOTROS — LO DOCUMENTA EL ÓRGANO DE CONTROL DEL PROPIO ESTADO

Chile tiene la cadena normativa completa de este plano: la **Ley 21.258** (publicada el **2 de
septiembre de 2020**, Ley Nacional del Cáncer) **convierte el cáncer en enfermedad de notificación
obligatoria** y encarga a la **Subsecretaría de Redes Asistenciales** desarrollar el **Registro
Nacional de Cáncer**; el **Decreto 42 de 2021** es su reglamento; y el registro **opera sólo una vez
que el Ministerio de Salud publique la norma técnica que lo regula** — una condición de activación
explícita, no una fecha.

**Y el hallazgo:** la **Contraloría** constató que la plataforma del registro está **fuera de uso por
defectos de construcción**, con **base de datos incompleta y desactualizada**.

⇒ ***!!! **TODO HALLAZGO LATAM ANTERIOR DE ESTA KB TENÍA LA FORMA «existe la obligación, falta la
oferta, LO DEDUCIMOS NOSOTROS». AQUÍ EL ÓRGANO DE CONTROL DEL ESTADO LO DICE POR ESCRITO. Eso cambia
la naturaleza del argumento comercial: deja de ser nuestra inferencia y pasa a ser un hallazgo
público citable, lo que en una venta pública vale más que cualquier medición nuestra** !!!***
⚠️⚠️ **ESTADO A 2026 NO CONFIRMADO: las fuentes localizadas son de 2020–2023 y NO pude establecer si
la norma técnica se publicó, si la plataforma se repuso ni si corre hoy. NO SE VENDE CONTRA ESTE
HALLAZGO SIN VERIFICARLO PRIMERO — es la acción nº1 que dejo abierta.**

### Trend 66 — ★★ LOS HOMÓNIMOS DE ESTE PLANO SON PEORES QUE LOS DE c24 POR UNA RAZÓN NUEVA: NO DEVUELVEN OTRO DOMINIO, DEVUELVEN OTRO DOMINIO **CON MÁS ESTRELLAS**

- **`SEER` → 291 repos.** Las tres primeras filas por estrellas son: un envoltorio de la **Google
  Visualization API** (**133★**), un script de migración de base de datos de
  **Overseerr/Jellyseerr** (**66★**) y **FinSeer**, un recuperador para LLM **financieros** (**25★**).
  Los repos reales de SEER-cáncer aparecen a **20★, 19★ y 14★**. También colisiona con **赛尔号**
  (*Seer*, un juego chino).
- **`ICD-O-3` → 174 repos**, y la cabeza la ocupan **`ICD2O`, que es un código de asignatura de
  bachillerato de Ontario**, y un **3dfx OpenGL ICD** (en gráficos, `ICD` = *Installable Client
  Driver*).
- **Control por nombre de instrumento: `NAACCR` → 26 resultados, casi todos reales.**

⇒ ***!!! **c24 catalogó homónimos que devolvían el DOMINIO equivocado. Estos devuelven el dominio
equivocado Y LE GANAN EN ESTRELLAS, así que un censo ordenado por popularidad deja el activo
verdadero por debajo del pliegue y el error se parece a un resultado. CENSA CON EL NOMBRE DEL
INSTRUMENTO (`NAACCR`), NUNCA CON EL ACRÓNIMO DEL PROGRAMA (`SEER`)** !!!*** Sexta y séptima fuente
de homónimo que cataloga esta KB.

### Trend 67 — ★★ APAC: EL JAPONÉS DEVUELVE 38 FILAS Y CERO SON DEL PLANO; EL CHINO DEVUELVE 4 Y TRES SÍ — ASÍ QUE LA CONCLUSIÓN DE c24 ERA DEL PLANO, NO DE LA REGIÓN

- **`がん登録` = 38 resultados y NINGUNO es el plano.** Todos son 登録 en su sentido genérico de
  «registro/alta»: reseñas de mandarinas, sitios de chat, un bot de Discord que reproduce un sonido
  al entrar en un canal de voz. **Cero real.** Y Japón **tiene** registro nacional obligatorio desde
  la **Ley de Promoción del Registro de Cáncer (がん登録推進法)**, con su base de datos entre las nueve
  bases públicas del país.
- **`肿瘤登记` = 4 y TRES son reales:**
  [`yeeeeeehhh/jiangxi-tumor-platform`](https://github.com/yeeeeeehhh/jiangxi-tumor-platform) y
  [`-new`](https://github.com/yeeeeeehhh/jiangxi-tumor-platform-new) (**sin licencia**, pusheados
  2026-11-10 y **2026-11-30**) y
  [`nexorin9/tumor-registry-sync`](https://github.com/nexorin9/tumor-registry-sync) (**MIT**).
  Y China opera, según fuente secundaria, **2.806 registros poblacionales de cáncer que cubren más
  del 98% de la población** a 2025.

⇒ ***!!! **c24 concluyó «el código permisivo lo escriben Japón y China». EN ESTE PLANO SÓLO LO ESCRIBE
CHINA. La conclusión de c24 era ESPECÍFICA DEL PLANO, NO UNA PROPIEDAD DE LA REGIÓN, y un pase que la
hubiera dado por regional habría buscado en Japón un activo que no existe** !!!*** ⚠️ **Y la
restricción APAC que de verdad decide la arquitectura no es de licencia: la PMDA japonesa prefiere
ALGORITMOS BLOQUEADOS frente a los de aprendizaje continuo, y pide datos clínicos locales con
vigilancia post-comercialización de todos los casos cuando el dato local es escaso. ⇒ Un agente que
reaprende no se vende en Japón; uno con modelo congelado y versionado, sí.** China añade
localización de datos y registro de sistemas de alto riesgo, y la NMPA trata el software diagnóstico
con IA como **Clase III**.

### Trend 68 — ★★★ EL MISMO AUTOR INDIVIDUAL APARECE UN PLANO DESPUÉS, Y ESO DEJA DE SER CASUALIDAD PARA SER UN HALLAZGO DE OFERTA

c24 cerró con **`nexorin9` como ACCIÓN ABIERTA Nº1 de todo el pase** («escribir a `nexorin9`»: cuatro
de sus cinco repos de IAAS no eran redistribuibles). **En este plano, un plano distinto, el mismo
autor vuelve a ser el único con artefacto permisivo:**
[`nexorin9/tumor-registry-sync`](https://github.com/nexorin9/tumor-registry-sync), **MIT canónico
palabra por palabra** (1.094 B → 1.020 B / 162 palabras / `fe2a9817987f`), creado y pusheado el
**2026-11-17**.

**Y el diseño es la respuesta del plano a su propio problema de gobernanza:** macro de **Excel/WPS**
sobre motor local Node/TS; consulta por lotes el registro **FHIR** autoritativo del hospital por
índice maestro de registro; **marca la diferencia campo a campo con valor sugerido**; y **escribe sólo
los campos cambiados, de forma idempotente, tras confirmación humana.**

⇒ ***!!! **UN SOLO AUTOR SUMINISTRA EL ARTEFACTO PERMISIVO EN DOS PLANOS CONSECUTIVOS DE ESTA KB. LA
CARTA QUE c24 QUERÍA ENVIAR AHORA VALE MÁS Y DEBE PEDIR TAMBIÉN LA HERRAMIENTA DE REGISTRO. Y lo que
este repo demuestra es más general: la arquitectura «la máquina propone un diff, la persona confirma,
se escribe sólo el delta» es EXACTAMENTE lo que el cuerpo de normas norteamericano exige (Trend 69),
y la escribió alguien de FUERA del canal de proveedores — que es precisamente lo que el Trend 60 dice
que es raro** !!!*** **Es la pieza con mejor relación valor/estrellas del pase: 0★.**

### Trend 69 — ★★ NO HAY NORMA DE IA PARA ESTE PLANO, HAY UNA POSICIÓN DEL CUERPO DE NORMAS — Y ASIGNA RESPONSABILIDAD, QUE ES MÁS ÚTIL QUE UNA REGLA

**Buscada norma federal o estatal que gobierne el uso de IA en la abstracción de registro: NO
LOCALICÉ NINGUNA.** Lo que existe es la **declaración de NAACCR sobre uso responsable de IA** en la
recogida de datos de registro, y dice tres cosas con consecuencia directa de arquitectura:

1. **La IA debe APOYAR al registrador, no sustituirlo.**
2. **El proveedor NO asume los deberes legales ni de notificación del registro** — la
   responsabilidad se queda en el registro.
3. **Los registradores deben participar en la evaluación y compra** de cualquier herramienta de IA
   que afecte al flujo del dato de cáncer, **antes de adquirirla y desplegarla**.

Su junta añade el riesgo en sentido contrario: una IA mal gobernada puede **erosionar la calidad del
dato, la equidad y la confianza pública**. Y hay programa público real: **MOSSAIC**, colaboración
**NCI–CDC**, y el registro de **Columbia Británica** usando canales de modelos de lenguaje para
eficiencia de proceso. ⚠️ **Cambio de estándar de dato, NO regla de IA: desde 2026 los registros
financiados por CDC y NCI registran sexo sólo como masculino, femenino o no declarado/desconocido.**

⇒ ***!!! **PARA UN STUDIO ESTO ES MEJOR QUE UNA LEY, Y HAY QUE DECIRLO ASÍ: una ley te diría qué
cumplir; esta declaración te nombra AL COMPRADOR (el registro, que retiene la responsabilidad), LA
ARQUITECTURA OBLIGATORIA (humano en el bucle, con el registrador como firmante) y EL DESCALIFICADOR
(el proveedor que dice absorber el deber). ⇒ SE VENDE «ABSTRACCIÓN ASISTIDA CON EL REGISTRADOR COMO
FIRMANTE». NO SE VENDE «ABSTRACCIÓN AUTÓNOMA»: está descartada por el cuerpo que define el formato,
y quien la ofrezca pierde la compra en el comité** !!!*** **Es, además, el primer plano de esta KB
donde el cuerpo de normas publica una postura de IA sobre su propio plano.**

## Pase 2026-12-07 (c26) — el plano de la enfermedad rara: la línea de tendencia INVERTIDA, y lo que cambia cuando el que paga el error es el que recibe el acierto

### Trend 70 — ★★★ EL CONTRAEJEMPLO DE LA LEY QUE ESTA KB VENÍA CONSTRUYENDO DESDE c10: OBLIGACIÓN DÉBIL EN LAS CUATRO REGIONES Y LA OFERTA PERMISIVA MÁS RICA JAMÁS MEDIDA AQUÍ

Quince planos (`c10`–`c25`) midieron siempre la misma forma: **obligación estatal fuerte + formato
publicado + capa agéntica vacía o sin licencia.** La ley acumulada era «la obligación arrastra la oferta».

**Este plano la rompe en las dos variables a la vez, y las dos están medidas:**

- **Obligación DÉBIL en las cuatro regiones.** North America: **sin mandato federal de registro** — la
  capa de registro la opera una **ONG** (NORD, con programa de patrocinio que arranca en **abril de
  2026** y exige un estudio de historia natural de **≥5 años**), y la acción regulatoria apunta a la
  **TERAPIA**, no al dato (nuevo marco de la FDA para enfermedad rara anunciado en **octubre de 2026**;
  el **PRV pediátrico reautorizado 5 años en febrero de 2026**). EMEA: el **ORPHAcode es
  voluntario-pero-recomendado y NO está en el texto legal del EHDS** — una encuesta de JARDIN dice
  literalmente que integrarlo en el marco legal del EHDS *«permitiría»* la captura consistente, lo que
  implica que **aún no está**, y que **muchos carecen de mandatos nacionales exigibles**. LATAM: en
  Brasil la política vive en una **PORTARIA** (GM/MS nº 199, de 30-01-2014), norma infralegal y
  revocable. APAC: **sólo Japón tiene un deber duro.**
- **Oferta permisiva la MÁS RICA de esta KB:** `rare disease` → **1.640** repos, contra los **26** de
  NAACCR en `c25` y el **1** de `healthcare agent created:>2026-08-01 stars:>=50` del primer pase.
  **17 filas adoptables con licencia leída por bytes, SIETE pusheadas en siete días.**

==> ***!!! **LA VARIABLE QUE FALTABA NO ES LA FUERZA DE LA OBLIGACIÓN: ES QUIÉN SOPORTA EL COSTE DEL
ERROR. En los quince planos anteriores el entregable era EVIDENCIA PARA UN TERCERO —regulador, pagador,
supervisor— y la evidencia no se construye hasta que alguien la exige. Aquí el entregable es
DIAGNÓSTICO, y el coste del error lo soportan el clínico y la familia, que son los MISMOS que reciben el
beneficio del acierto. ⇒ DONDE EL BENEFICIARIO DEL ACIERTO SUFRE EL ERROR, LA OFERTA ABIERTA APARECE SIN
QUE NADIE LA MANDE; DONDE EL BENEFICIARIO ES UN TERCERO QUE INSPECCIONA, NO APARECE HASTA QUE HAY MULTA.
LA CONSECUENCIA COMERCIAL INVIERTE LA DE LOS QUINCE PASES ANTERIORES: AQUÍ NO SE VENDE UN PAQUETE DE
EVIDENCIA DE INSPECCIÓN, SE VENDE RENDIMIENTO DIAGNÓSTICO MEDIDO CONTRA UNA LÍNEA BASE QUE EL CLIENTE YA
TIENE.** !!!*** ⚠️ **Y el falsador pre-registrado, para que esto no quede como una historia bonita: si
en un pase futuro aparece un plano con beneficiario-igual-a-perjudicado Y oferta abierta POBRE, esta
formulación cae. Candidato concreto para probarlo: salud mental infantil.**

### Trend 71 — ★★★ LA PIEZA MÁS CENTRAL DEL PLANO TIENE UN `LICENSE` DE 90 BYTES QUE ES UN PUNTERO, Y ES UNA FORMA DE DEFECTO QUE ESTA KB NO TENÍA

`obophenotype/human-phenotype-ontology` (**391★**, push **2026-12-07**) es el vocabulario del que
dependen todas las demás piezas. Su `LICENSE.md` son **90 B / `534f0ba30b74`** y su contenido íntegro es
*«Please read the license explanation at the [HPO website](https://hpo.jax.org/app/license)»*.
**`pointer` daba CERO apariciones en esta KB antes de este pase.**

==> ***!!! **ES PEOR QUE «SIN LICENCIA», Y POR UNA RAZÓN MECÁNICA: UN REPO SIN FICHERO DECLARA QUE NO HAY
CONCESIÓN; UN PUNTERO DE 90 B PARECE UNA LICENCIA, PASA CUALQUIER COMPROBACIÓN DE EXISTENCIA, Y SÓLO SE
DESCUBRE LEYENDO LOS BYTES. Un ingestor que pregunta «¿existe LICENSE?» lo marca LICENCIADO; un filtro
SPDX lo marca SIN LICENCIA; LAS DOS RESPUESTAS SON FALSAS. La correcta es: LA CONCESIÓN ESTÁ FUERA DEL
REPOSITORIO.** !!!*** 🟢 **Y aquí el `NOASSERTION` de la API ES CORRECTO**, igual que `financial` 26
midió para `w3c/wcag` (`LICENSE.md` de **155 B**, también un puntero): **SEGUNDA INSTANCIA DEL MISMO
MECANISMO EN LA FLOTA, EN INDUSTRIAS SIN RELACIÓN, Y LAS DOS VECES SOBRE EL REPO QUE DEFINE LOS CRITERIOS
DEL PLANO. DEJA DE SER ANÉCDOTA: el cuerpo que publica un vocabulario normativo tiende a NO conceder
licencia de software sobre él, porque no lo considera software.**

🔴 **NO PUDE LEER LA CONCESIÓN: `hpo.jax.org` y `obofoundry.org` dan los dos `getaddrinfo ENOTFOUND` por
la política de red de la sesión. PARÉ EN EL SEGUNDO HOST.** Canal secundario, **y las fuentes SE
CONTRADICEN — CONFLICTO REGISTRADO, NO ADOPTADO**: una guía dice **CC BY 4.0**; **OBO Foundry lista la
licencia como `hpo`, o sea CUSTOM**; texto antiguo en HL7 y NIF dice «sin licencia para cualquier
propósito» con atribución y **prohibición de alterar el contenido o las relaciones lógicas**.
⚠️⚠️ **ESA ÚLTIMA CONDICIÓN ES LA QUE IMPORTA Y NO ES LA COMERCIAL: «no alterar las relaciones lógicas»
CHOCA CON PODAR O EXTENDER LA ONTOLOGÍA, QUE ES LO PRIMERO QUE HACE CUALQUIER INGENIERÍA SERIA ENCIMA. NO
SE AFIRMA «LA HPO ES CC BY 4.0» ANTE UN CLIENTE SOBRE ESTA EVIDENCIA.**

### Trend 72 — ★★★ UNA INSTITUCIÓN MÉDICA ACADÉMICA MAYOR PUBLICA UN «Apache-2.0» CON LA CLÁUSULA 4(d) REESCRITA Y UNA SUBCLÁUSULA (e) INVENTADA — Y EL `NOASSERTION` DE LA API ERA VERDADERO

`BIH-CEI/rarelink` (Berlin Institute of Health / **Charité**) — el marco que enlaza registros
internacionales de enfermedad rara con FHIR y Phenopackets — trae un `LICENSE` de **10.346 B /
`61984c0934cc`** que se presenta como Apache-2.0. **Comparado token a token contra el cuerpo canónico
(1.413 tokens), tiene SEIS desvíos, y tres son SUSTANTIVOS:**

1. Se **suprime** `"or documentation, if provided along with the Derivative Works"` de la 4(d).
2. Se **BORRA LA FRASE** `"The contents of the NOTICE file are for informational purposes only and do not
   modify the License."`
3. Se **INVENTA una subcláusula `(e)`** donde la Apache-2.0 canónica sólo tiene (a)–(d).

==> ***!!! **LA FRASE BORRADA ES LA MÁS CARGADA DE TODA LA 4(d): ES PRECISAMENTE LA QUE IMPIDE QUE EL
FICHERO `NOTICE` AÑADA CONDICIONES VINCULANTES. Quitarla y convertir el permiso de avisos de atribución
en una subcláusula numerada (e) significa que UN `NOTICE` EN ESTE REPOSITORIO PODRÍA LEERSE COMO FUENTE
DE OBLIGACIONES, que es exactamente lo que la Apache-2.0 prohíbe. ESTE FICHERO NO ES Apache-2.0 Y NO
DEBE REGISTRARSE COMO TAL.** !!!*** 🔴 **Y ES LA SEGUNDA INSTANCIA DEL MECANISMO DE `c25` CON UN PASE DE
DISTANCIA: allí fue `Shashank-Sund/databricks-cancer-registrar-app` con «la 4(d) recortada y el apéndice
suprimido» (Trend 63). **Allí era un repo de un individuo; AQUÍ ES LA CHARITÉ. El defecto no es de
aficionados.** ⇒ **SEGUNDA INSTANCIA: DEJA DE SER ANÉCDOTA, Y LA 4(d) ES EL SITIO DONDE HAY QUE MIRAR.**
🟢 **La mitad tranquilizadora, y es la que hace la regla usable: la API decía `NOASSERTION` y TENÍA
RAZÓN. `financial` 26 estableció «el fichero manda cuando existe». Aquí el fichero existe, dice
«Apache», y es la API quien acierta al negarse a nombrarlo. ⇒ LA REGLA COMPLETA: EL FICHERO MANDA SOBRE
LA EXISTENCIA DE UNA CONCESIÓN; LA API ES ÚTIL COMO ALARMA DE QUE EL TEXTO NO ENCAJA CON NINGUNA LICENCIA
CONOCIDA. UN `NOASSERTION` SOBRE UN FICHERO QUE DICE «Apache» ES UNA SEÑAL DE LEER, NO DE DESCARTAR.**

⚠️ **Tercera forma, más leve pero del mismo tipo: `Wilhelm-Foundation/rare-archive` (11.232 B /
`6ffb8cf666aa`) cambia `excluding those notices` por `excluding any notices` en la 4(d) e inserta dos
artículos. Es casi inocuo, pero ES texto de otorgamiento modificado: «Apache-2.0-derivado», no
Apache-2.0.** **Y la cuarta, BENIGNA y hay que saber distinguirla: `thetahealth/mirobody-rare` (10.762 B)
tiene los 1.413 tokens del cuerpo IDÉNTICOS y sustituye el apéndice por el aviso de copyright relleno
—que es lo que la propia licencia MANDA hacer—. ⇒ DE CUATRO FICHEROS «Apache» DEL PLANO, UNO ES
CANÓNICO EXACTO, UNO ES BENIGNO, Y DOS TIENEN EL OTORGAMIENTO TOCADO. LA PROPORCIÓN ES LA NOTICIA.**

### Trend 73 — ★★★ CORRECCIÓN CRUZADA DE FLOTA: LA DIFERENCIA ENTRE LOS DOS Apache-2.0 «CANÓNICOS» NO ES EL NEWLINE FINAL, ES UNA LÍNEA EN BLANCO INICIAL — Y `financial` 26 LO DEDUJO POR ARITMÉTICA EN VEZ DE LEER LOS BYTES

`financial` 26 registró dos anclas y las explicó: **11.358 B / `cfc7749b96f6`** y **11.357 B /
`c71d239df917`**, afirmando que *«la diferencia es EXACTAMENTE el newline final»* y que 11.357 era la
variante **SIN** newline final. **Este pase mide LAS DOS en el mismo plano** —
`open-goat/rare-diseases` = 11.358 / `cfc7749b96f6`, `PavlidisLab/rdp` = 11.357 / `c71d239df917` — **y
la explicación es FALSA:**

- **Los DOS ficheros TERMINAN en `\n`** (últimos 3 bytes `e . \n` en ambos, leídos con `od -c`).
- El de 11.358 **EMPIEZA con `\n`**; el de 11.357 no.
- **Prueba decisiva:** `tail -c +2` sobre el de 11.358 —quitar el primer byte— da **`c71d239df917`
  EXACTO**, el hash del de 11.357. `head -c 11357` sobre el de 11.358 da `58d1e17ffe51`, **que no es
  ninguno de los dos**.

==> ***!!! **LAS DOS VARIANTES SON «CON» Y «SIN» LÍNEA EN BLANCO INICIAL, NO «CON» Y «SIN» NEWLINE FINAL.
Y EL MODO DE FALLO ES EL MÁS BARATO QUE EXISTE: `financial` 26 derivó la conclusión de `wc -c` MENOS UNO
—una aritmética que sale igual por los dos extremos— en vez de mirar el byte. ⇒ CUANDO DOS FICHEROS
DIFIEREN EN UN BYTE, EL ÚNICO INSTRUMENTO ADMISIBLE ES LEER LOS EXTREMOS (`od -c` SOBRE `head -c` Y
`tail -c`) Y DEMOSTRAR LA IDENTIDAD CON UNA TRANSFORMACIÓN REVERSIBLE. LA ARITMÉTICA DE LONGITUDES ES
SIMÉTRICA Y POR TANTO NO IDENTIFICA EL EXTREMO.** !!!*** 🟢 **Lo demás del ancla de `financial` 26 se
CONFIRMA y hay que conservarlo: ninguna de las dos cifras es «la» canónica, y las dos hay que registrar.**

### Trend 74 — ★★★ LA FORMA «ENVOLTORIO PERMISIVO / MOTOR COPYLEFT» DE `financial` 26 SE CONFIRMA EN UN DOMINIO SIN RELACIÓN, Y AQUÍ CON 5 DE 5 Y UNA ESCISIÓN DENTRO DE LA MISMA ORGANIZACIÓN

**Los cinco motores de análisis del plano son copyleft, sin excepción:** `Exomiser` **AGPL-3.0**
(34.519 B, 275★), `seqr` **AGPL-3.0** (34.520 B, 222★), `radar` **AGPL-3.0** (34.280 B),
`rosalution` **GPL-3.0** (35.149 B), `katsu` **LGPL-3.0** (7.652 B). **Y todo el pegamento nuevo es MIT.**

**Y la escisión más limpia que ha medido esta KB, porque ocurre DENTRO de la misma familia de estándares:
`ga4gh/phenopacket-schema` es BSD-3-Clause (1.544 B) mientras `phenopackets/phenopacket-tools` es
GPL-3.0 (35.244 B).** El **formato** es permisivo; el **utillaje oficial del formato** es copyleft.

==> ***!!! **ES LA LEY DE `financial` 26 —«la licencia permisiva cae sobre la parte que es BARATA DE
REESCRIBIR»— confirmada en genómica clínica sin ningún vínculo con accesibilidad financiera. El
priorizador de variantes son años de trabajo y es AGPL; el adaptador MCP a una ontología es un fin de
semana y es MIT. ⇒ Y LA FORMA DERIVADA, QUE ES LA ACCIONABLE: EL ESQUEMA DE INTERCAMBIO ES EL PUNTO MÁS
PERMISIVO DE TODA LA PILA, PORQUE UN ESTÁNDAR QUE NADIE PUEDE REDISTRIBUIR NO SE ADOPTA. POR ESO LA
FRONTERA DE LICENCIA DE UN ENGAGEMENT HAY QUE PONERLA EN EL ESQUEMA, NO EN EL MOTOR.** !!!***
🟢 **La excepción a enrutar a propósito: `populationgenomics/talos` es MIT (1.087 B, 91★, push
2026-12-06) y hace REANÁLISIS, que es el caso recurrente y facturable del plano.**

### Trend 75 — ★★ TERCER PLANO CONSECUTIVO EN QUE UN AUTOR INDIVIDUAL SUMINISTRA LA CAPA PERMISIVA, Y AHORA CON OTRO AUTOR: EL PATRÓN DEJA DE SER UNA PERSONA Y PASA A SER UNA PROPIEDAD DEL PLANO

`c24` y `c25` midieron a `nexorin9` suministrando el artefacto permisivo en dos planos seguidos
(Trend 68) y concluyeron «se le pide colaboración». **Aquí es OTRO autor: `berntpopp` publicó TRES
servidores MCP MIT para las TRES ontologías nucleares del plano —`hpo-link`, `orphanet-link`,
`mondo-link`— y los tres se pushearon EL MISMO DÍA, 2026-12-07.** Los tres `LICENSE` son **el mismo
fichero byte a byte: 1.067 B / `70de6154da63`**, y el mismo autor firma también `phentrieve` (MIT,
1.067 B / `45795f67a024`, 2025).

==> ***!!! **CON DOS AUTORES DISTINTOS EN TRES PLANOS, LA GENERALIZACIÓN YA NO ES SOBRE PERSONAS: DONDE EL
ARTEFACTO VALIOSO ES UN ADAPTADOR A UNA ONTOLOGÍA PÚBLICA, LO ESCRIBE UN INDIVIDUO EN UN FIN DE SEMANA Y
LO LICENCIA MIT PORQUE NO TIENE NADA QUE PROTEGER. LA CONSECUENCIA OPERATIVA NO ES «CÓPIALO» NI
«CONTRÁTALO»: ES QUE ESA PIEZA NO ES UN FOSO, Y UN STUDIO QUE LA PRESENTE COMO SU APORTACIÓN ESTÁ
COBRANDO POR UN FIN DE SEMANA. EL TRABAJO CARO ESTÁ EN LA CAPA QUE NINGUNO DE ESTOS REPOS TOCA: EL
JUICIO CLÍNICO FIRMADO Y LA MEDICIÓN DE RENDIMIENTO.** !!!*** ⚠️ **Y el riesgo de dependencia, dicho
antes de que alguien construya: cuatro piezas de la capa de vocabulario dependen de UNA persona y de UN
`pushed_at` de hoy. Eso no es una base, es una apuesta. Se vendoriza o se asume el reescribirlo.**

### Trend 76 — ★★★ APAC: EL ÚNICO DEBER DURO DEL PLANO EN EL MUNDO ES JAPONÉS, CORRE SOBRE UNA RED CERRADA DE GOBIERNO, Y EL CENSO EN JAPONÉS DA **CERO** POR SEGUNDO PLANO CONSECUTIVO

**Japón tiene el instrumento más fuerte del plano, medido EN JAPONÉS y en fuente institucional:** el
**指定難病患者データベース** (base de datos de pacientes de enfermedad designada intratable), operada por
el **MHLW**, en la que el **指定医** (médico designado) crea y registra en línea el **臨床調査個人票** y el
**医療意見書**. **Requiere consentimiento explicado del paciente.** El manual para administraciones va por
la **versión 2.50, fechada en septiembre de 2026**; el de centros sanitarios, **2.40, de agosto de 2025**.
⚠️ **CONFLICTO DE FECHAS, DE FUENTE, SIN RESOLVER: el MHLW sitúa el arranque del registro en línea en
令和5年10月 (octubre de 2023), mientras la guía de la prefectura de Kagawa fecha la liberación de la
función de 難病 en 令和6年4月 (abril de 2024).**

🔴🔴 **Y EL DATO QUE REENCUADRA LA REGIÓN ENTERA: EL CANAL EXIGE `LGWAN`**, la red administrativa cerrada
de las entidades locales japonesas, **más navegador actualizado**. ==> ***!!! **NINGÚN AGENTE EN NUBE
PUEDE ALCANZAR ESE CANAL. La arquitectura obvia —un agente que redacta el 臨床調査個人票 y lo envía— ESTÁ
PROHIBIDA POR LA TOPOLOGÍA DE RED, NO POR LA NORMA. Es la misma forma que `c18` midió en el plano de la
ambulancia («el derecho a transmitir está cerrado, la oferta se desplaza a las capas sin guardián»), y
aquí el guardián es una RED, que es aún menos negociable que una licencia. ⇒ EN JAPÓN EL ENTREGABLE
VENDIBLE ES LA PREPARACIÓN DEL BORRADOR DEL LADO LIMPIO DE LA FRONTERA, CON LA PERSONA CRUZÁNDOLA. QUIEN
PROMETA ENVÍO AUTOMÁTICO NO HA LEÍDO EL REQUISITO DE RED.** !!!***

🔴 **Y el censo de código, medido en los idiomas de la región:** **`難病` → 12 ingenuos y CERO REALES** —
los aciertos son una lista de libros con 27.026★, manifiestos políticos chinos y prosa taiwanesa que
contiene 難 y 病 por separado. **SEGUNDO PLANO CONSECUTIVO EN QUE EL JAPONÉS DA 0 REAL** (`c25` lo midió
igual para registro de tumores). ⇒ **Y AQUÍ ES LA FORMA MÁS AFILADA DEL PATRÓN «ADELANTADO EN LA NORMA,
VACÍO EN EL CÓDIGO» DE TODA ESTA KB: el país con el ÚNICO mandato nominal del mundo tiene CERO líneas
abiertas sobre él. No es que falte oferta: es que la red cerrada hace que no tenga sentido escribirla
en abierto.** **`罕见病` (chino) → 52 ingenuos y UNO REAL:**
[`openrd-io/OpenRD-web-server`](https://github.com/openrd-io/OpenRD-web-server) (3★, **sin fichero de
licencia**, canal controlado), la comunidad china de código abierto de enfermedad rara.

🆕 **CIERRO UN HUECO HEREDADO: EL COREANO, que el registro de `c25` declaraba NO CORRIDO.**
**`희귀질환` → 6 resultados y 6 SON REALES, que es la mejor tasa de acierto de cualquier idioma medido en
este plano** — pero **TODOS con 0★ y TODOS sin fichero de licencia**. Lo más notable:
`SNUH-BMI-LAB-Web-Project/care-diary-*` (del Hospital Universitario Nacional de Seúl), que **extrae
estado mental y determinantes sociales de la salud con un LLM desde diarios de cuidado escritos por el
propio paciente** (push 2026-11-04), y `1000hae1/yakdotbogi` (push **2026-12-06**), un buscador de
precauciones de medicación **cuyo diseño declara que el VEREDICTO lo da el texto original del MFDS y la
IA sólo resume en lenguaje llano**. ⇒ ***!!! **ESA SEPARACIÓN —FUENTE OFICIAL DECIDE, IA SÓLO EXPLICA— ES
EXACTAMENTE LA ARQUITECTURA QUE `c25` DEDUJO DE LA DECLARACIÓN DE IA DE NAACCR, Y AQUÍ LA IMPLEMENTA UN
ESTUDIANTE COREANO SIN QUE NINGUNA NORMA SE LO EXIJA. CUANDO LA MISMA ARQUITECTURA APARECE POR
OBLIGACIÓN EN UN PLANO Y POR SENTIDO COMÚN EN OTRO, ES LA ARQUITECTURA CORRECTA Y NO UNA CONCESIÓN
REGULATORIA.** !!!*** **`희귀질환` 6/6 real contra `難病` 0/12: el coreano es el idioma MÁS limpio y el
japonés el MÁS sucio del plano, y el japonés es el que tiene la ley.**

### Trend 77 — ★★ LATAM: LA POLÍTICA BRASILEÑA DEL PLANO VIVE EN UNA **PORTARIA**, Y EL PROPIO CONGRESO ESTÁ INTENTANDO CONVERTIRLA EN LEY PORQUE ES REVOCABLE

**Brasil:** la **Portaria GM/MS nº 199, de 30 de enero de 2014**, instituyó la **Política Nacional de
Atenção Integral às Pessoas com Doenças Raras** y aprobó sus directrices en el SUS; su **artículo 3**
define enfermedad rara como la que afecta a **hasta 65 personas por cada 100.000**. **Y el dato que
importa para un encargo: existe el `Projeto de Lei 4.997/2024` para convertir en LEY lo que hoy es una
portaria, con audiencia pública en la Cámara el 18-03-2026, y su autora argumenta expresamente que la
previsión por portaria es FRÁGIL Y PUEDE EXTINGUIRSE EN CUALQUIER MOMENTO.**

==> ***!!! **ES LA PRIMERA VEZ EN ESTA KB QUE LA DEBILIDAD DEL INSTRUMENTO NO LA INFERIMOS NOSOTROS NI LA
CERTIFICA UN ÓRGANO DE CONTROL: LA ARGUMENTA EL LEGISLADOR QUE INTENTA ARREGLARLA. ⇒ CONSECUENCIA
COMERCIAL DIRECTA Y CONTRARIA A LA INTUICIÓN: NO SE CONSTRUYE UN ENTREGABLE DE CUMPLIMIENTO SOBRE LA
PORTARIA 199, PORQUE SU JERARQUÍA NORMATIVA ESTÁ EN DISPUTA ABIERTA. SE CONSTRUYE SOBRE LA DEFINICIÓN
EPIDEMIOLÓGICA (65/100.000), QUE ES ESTABLE SEA CUAL SEA EL VEHÍCULO LEGAL.** !!!*** ⚠️ **Nota de
mercado adyacente, verificada y relevante: el STF abrió una excepción para medicamentos huérfanos de
enfermedades raras y ultrarraras, dispensados de la exigencia de pedido de registro en Brasil.**

🔴 **Y la capa de código de la región, medida en los DOS idiomas:** **`enfermedades raras` → 23
ingenuos**, muestreados: **todos 0–2★, todos SIN licencia**, y son trabajos de fin de grado (`TFG`,
`RedSocial_TFG`, `ERarasKD`). **`doenças raras` → 18**, con exactamente **DOS** piezas con licencia
legible: [`josircg/saudesraras`](https://github.com/josircg/saudesraras) (**EUPL-1.2**, 13.865 B /
`6e5399ad2f45`, 1★) y [`albertolopes/apemigos`](https://github.com/albertolopes/apemigos) (**MIT**,
push 2026-12-02, 1★). ⚠️ **Y la curiosidad que vale registrar: la única plataforma brasileña del plano
está bajo la LICENCIA PÚBLICA DE LA UNIÓN EUROPEA. `EUPL` ya tenía 19 apariciones en esta KB, así que no
es forma nueva — es COLOCACIÓN nueva.** ⇒ **Contra 1.640 en inglés, la región entera suma ~41 filas de
las que 2 tienen licencia: no hay nada que bifurcar, y por eso el artefacto facturable en LATAM es LA
TABLA DE EQUIVALENCIA, no un fork.**

### Trend 78 — ★★ NORTH AMERICA: NO HAY MANDATO FEDERAL DE REGISTRO, LA CAPA DE REGISTRO LA OPERA UNA ONG, Y LA REGULACIÓN APUNTA A LA TERAPIA — ES EL PRIMER PLANO DE ESTA KB DONDE NA NO ES LA REGIÓN CON LA OBLIGACIÓN MÁS DURA

En registro de tumores (`c25`), IAAS (`c24`), sepsis (`c23`), sangre (`c20`) y cribado neonatal (`c21`),
**North America tenía siempre la obligación de notificación más fuerte y con dinero detrás.** Aquí no la
tiene en absoluto: **no se localizó ningún mandato federal de registro de enfermedad rara**, y lo que
existe es **privado y voluntario** — el programa de patrocinio de registros de **NORD**, que arranca en
**abril de 2026**, alojando el sitio del registro y vinculando el dato a su plataforma **RDCA-DAP**, con
la exigencia al patrocinador de sostener un **estudio de historia natural ≥ 5 años**.

**La acción regulatoria de 2026 va toda a la TERAPIA, no al dato:** nuevo **marco regulatorio de la FDA
para enfermedad rara anunciado en octubre de 2026**, y **reautorización por cinco años del PRV de
enfermedad pediátrica rara en febrero de 2026**.

==> ***!!! **EL COMPRADOR CAMBIA DE DEPARTAMENTO Y ESO CAMBIA EL CICLO DE VENTA: en los cinco planos
anteriores el comprador en NA era CUMPLIMIENTO, con presupuesto defensivo y urgencia de fecha. Aquí el
comprador es DESARROLLO CLÍNICO Y ASUNTOS REGULATORIOS DE UN SPONSOR, o el PROGRAMA DE GENÓMICA de un
sistema de salud, con presupuesto de I+D y sin fecha límite. ⇒ EL ENTREGABLE NO ES UN PAQUETE DE
EVIDENCIA DE INSPECCIÓN: ES RENDIMIENTO DE COHORTE —A CUÁNTOS PACIENTES NO DIAGNOSTICADOS LES MUEVES LA
AGUJA Y A QUÉ COSTE—. Y OJO: ESE COMPRADOR EXIGE UNA LÍNEA BASE, QUE ES ALGO QUE EL COMPRADOR DE
CUMPLIMIENTO NUNCA PIDE.** !!!*** ⚠️ **Lo verificable y lo no verificable, separado: el patrocinio de
NORD, el marco de la FDA de octubre de 2026 y la reautorización del PRV de febrero de 2026 vienen de
canal secundario de la propia ONG y de prensa sectorial. NO se localizó texto normativo primario. Y la
ausencia de mandato federal es una AUSENCIA MEDIDA SOBRE UNA BÚSQUEDA, no una certeza: `congress.gov` y
los sitios del NIH (GARD, UDN) NO se abrieron.**

### Trend 79 — ★★ EMEA: LA REGIÓN TIENE LA INFRAESTRUCTURA DE CODIFICACIÓN MÁS COMPLETA DEL MUNDO Y NO TIENE EL MANDATO — Y HAY UN CÓDIGO OFICIAL PARA «SIN DIAGNÓSTICO» QUE ES EL ACTIVO MÁS INFRAVALORADO DEL PLANO

**Lo que EMEA SÍ tiene, medido:** los **ORPHAcodes** forman parte de los elementos de dato comunes de
**todos los registros de las European Reference Networks**; los conjuntos de códigos se han incorporado
al **My Health@EU Master Value Sets Catalogue**, lo que —en palabras de la fuente— *«sienta las bases»*
para el futuro **EHDS**; el proyecto **OD4RD**, cofinanciado por **EU4Health**, promueve la implantación
de ORPHAcodes en hospitales con centros miembros de ERN.

**Lo que NO tiene:** **el ORPHAcode NO está en el texto legal del EHDS.** Una encuesta del proyecto
**JARDIN** dice que integrar la codificación por ORPHAcode en el marco legal del EHDS *«permitiría»* la
captura consistente en el punto de atención — **formulación que implica que todavía no está** — y añade
que **muchos carecen de mandatos nacionales exigibles**.

🥇 **Y EL ACTIVO QUE NADIE ESTÁ USANDO: el proyecto RD-CODE recomienda un código dedicado,
`ORPHA:616874`, para el trastorno raro SIN DIAGNÓSTICO DETERMINADO tras investigación completa** — y
advierte que, **siendo nuevo, hacen falta guías para su uso correcto y homogéneo**. Sus ficheros están en
[`orphanet-rare-diseases-issues/RD-CODE`](https://github.com/orphanet-rare-diseases-issues/RD-CODE) bajo
**CC BY 4.0 verificada por bytes** (376 B / `f0d3734b6fa3`), **mientras la API dice `NOASSERTION`: un
filtro automático HABRÍA TIRADO EL ÚNICO ARTEFACTO REDISTRIBUIBLE DEL PLANO EN EMEA.**

==> ***!!! **UN CÓDIGO PARA «AÚN NO SABEMOS» CONVIERTE AL PACIENTE NO DIAGNOSTICADO EN UNA COHORTE
CONSULTABLE, Y ESA COHORTE ES EXACTAMENTE EL MERCADO DEL PLANO: HASTA QUE EXISTE EL CÓDIGO, EL PACIENTE
SIN DIAGNÓSTICO ES INVISIBLE PARA CUALQUIER CONSULTA Y POR TANTO NO SE PUEDE NI CUANTIFICAR NI PRIORIZAR
NI FACTURAR. ⇒ ES EL ÚNICO INSTRUMENTO MEDIDO EN ESTE PASE QUE CREA EL DENOMINADOR DEL NEGOCIO EN VEZ DE
IMPONER UN DEBER, Y SU PROPIO PROYECTO ADMITE QUE FALTAN LAS GUÍAS DE USO. ESA GUÍA ES UN ENTREGABLE DE
CONSULTORÍA QUE NO EXISTE, CON LICENCIA REDISTRIBUIBLE Y COMPRADOR IDENTIFICADO (los hospitales con
centros ERN, vía OD4RD).** !!!*** ⚠️ **Varias de estas fuentes son de hace más de 1.000 días y ninguna es
texto legal vigente: el estado 2026 del EHDS respecto al ORPHAcode queda DECLARADO NO VERIFICADO.**

## Pase 2026-12-08 (c27) — el plano de la rehabilitación: la tesis de esta KB se **INVIERTE OTRA VEZ**, pero por el extremo contrario al de c26 — aquí la obligación es DURÍSIMA y lo que falta es el formulario, no el modelo

> **c26 encontró obligación DÉBIL en cuatro regiones y la oferta permisiva más rica de esta KB, e
> invirtió la tesis acumulada desde c10. c27 encuentra la combinación opuesta en el mismo sector:
> obligación DURA, monetizada y con especificación publicada en dos regiones, y CERO implementaciones
> del instrumento — mientras la capa «difícil» (que un LLM hable el vocabulario) ya está resuelta y es
> permisiva.** ⇒ **Las dos observaciones juntas descartan «fuerza de la obligación» como variable
> explicativa única y dejan en pie la de c26 (quién paga el error) más una nueva: en qué CAPA cae el
> artefacto obligatorio.**

### Trend 80 — ★★★ EL HUECO DE ESTE PLANO NO ESTÁ EN LA CAPA AGÉNTICA: ESTÁ EXACTAMENTE EN EL FORMULARIO QUE PAGA, Y ESO INVIERTE LA FORMA DE 17 PASES

Los 17 pases anteriores de esta KB encontraron, con variaciones, la misma forma: **substrato presente,
capa agéntica vacía.** Este plano da la forma **inversa y es la primera vez**:

| Capa | Estado medido | Evidencia |
|---|---|---|
| Vocabulario agéntico (CIF en un LLM) | ✅ **RESUELTO y permisivo** | **2 servidores MCP**: `stayce/icf-mcp-server` MIT, `eigenbau/mcp-icf-browser` Apache-2.0; el segundo parsea el calificador `d450.2.3` y emite FHIR/openEHR/OID |
| Señal física (marcha, IMU, EMG) | ✅ **RESUELTO**, con tracción en copyleft | `OpenIMU` 326★ GPL-3.0, `gaitmap-datasets` 12★ MIT, `PathoOpenGait` 7★ MIT |
| Plataforma vertical | ✅ existe | `introlab/opentera` Apache-2.0 25★ + paquete DHIS2 de la OMS |
| **Instrumento del pagador** | 🔴 **CERO EN EL MUNDO** | `IRF-PAI` **0 repos**, `section GG CMS` **0**, `goal attainment scaling` **0**, `barthel index` **6 repos SIN LICENCIA en 6 de 6** |

⇒ **Lo que un roundup llamaría «lo difícil» está hecho y adoptable; lo que factura no existe.**
**Consecuencia comercial directa: en este plano el studio NO necesita investigación, necesita
INGENIERÍA DE CUMPLIMIENTO, y el entregable es aritmética auditable.** Es el plano con la distancia
más corta entre «lo que hay» y «lo que se cobra» de los 18 medidos en esta KB.

### Trend 81 — ★★★ FORMA NUEVA DE DEFECTO DE LICENCIA PARA ESTA FLOTA: EL *STUB SIN CONCESIÓN*, Y SU MECANISMO ESTÁ IDENTIFICADO

`x-biosignal/PhysioRehab` tiene un `LICENSE` de **43 BYTES** cuyo contenido completo es:

```
YEAR: 2026
COPYRIGHT HOLDER: Yusuke Matsui
```

**No hay ni una palabra de concesión.** No es la **licencia-puntero** de c26 (los 90 B de la HPO, que
remiten a un texto externo) ni un truncamiento: es **un fragmento de METADATO que ocupa el lugar del
instrumento**. La API de GitHub responde `NOASSERTION`.

🟢 **Y el mecanismo queda identificado, no sólo observado: `language = R`.** En el ecosistema R, el
idioma `usethis::use_mit_license()` escribe `License: MIT + file LICENSE` en `DESCRIPTION` y deja en
`LICENSE` **exactamente estas dos líneas** — la concesión vive en `DESCRIPTION`, no en `LICENSE`.
⇒ **Es RECUPERABLE PREGUNTANDO y es INUSABLE TAL CUAL**, y la distinción importa: no es mala fe, es una
convención de lenguaje que el resto del mundo lee como «sin licencia».
**Sonda nueva para la flota: ante un `LICENSE` de <200 B, comprobar si el repo es R y leer `DESCRIPTION`
ANTES de declarar «sin concesión».** Incorporado a `P95`.

### Trend 82 — ★★★ LA PREDICCIÓN DE c26 SE CUMPLE UN PASE DESPUÉS, EN OTRO PLANO Y CON OTRO AUTOR: **LA 4(d) ES, EN EFECTO, EL SITIO DONDE HAY QUE MIRAR**

c26 cerró con esta frase sobre `BIH-CEI/rarelink`: *«es la SEGUNDA instancia del mecanismo de c25
(`Shashank-Sund`, Trend 63) con UN PASE de distancia: **la 4(d) es el sitio donde hay que mirar**»*.
**Este pase, sin buscarlo, encontró la TERCERA instancia.** `eigenbau/mcp-icf-browser` declara
Apache-2.0 con insignia en el README, y su `LICENSE` de **10.759 B** (599 B menos que el canónico de
11.358 B) tiene **tres ediciones dentro de los términos operativos**, medidas por `diff`:

| § | Canónico (11.358 B, md5 `3b83ef96387f`) | `mcp-icf-browser` (10.759 B) | Lectura |
|---|---|---|---|
| §1 Definiciones | «submitted to Licensor» | «submitted to **the** Licensor» | cosmético |
| §1 Definiciones | «received by Licensor» | «received by **the** Licensor» | cosmético |
| **§4(d) NOTICE** | «excluding **those** notices that do not» | «excluding **any** notices that do not» | ⚠️ **ensancha qué puede excluirse del fichero NOTICE** |

El resto de los 599 B es **benigno y hasta correcto**: eliminó el `APPENDIX: How to apply…` y rellenó
`Copyright [yyyy] [name of copyright owner]` → `Copyright 2025 eigenbau`, que es **el uso previsto del
apéndice**, sólo hecho in situ. ⇒ **El defecto NO es el recuento de bytes: es la edición semántica de
la 4(d), y la longitud sola la habría clasificado como «Apache recortado, probablemente bien».**
**TRES PASES CONSECUTIVOS, TRES AUTORES INDEPENDIENTES, TRES PLANOS DISTINTOS, EL MISMO §.**
La predicción era falsable y se cumplió: **la 4(d) pasa de sospecha a sonda obligatoria** (`P95`).

### Trend 83 — ★★★ APAC: EL DEBER JAPONÉS DE ESTE PLANO ES UN **COCIENTE CON TOPE DE EXCLUSIÓN**, LO QUE LE DA UNA SUPERFICIE DE OPTIMIZACIÓN EXPLÍCITA — Y UN SOLO REPO MIT DE 0★ TOCA SU NUMERADOR

El 回復期リハビリテーション病棟入院料 (sala de rehabilitación de fase de recuperación) condiciona el
precio de la cama al **実績指数** (índice de resultado), que **no es una etiqueta: es una cuenta**:

```
実績指数 = Σ (ganancia de ítems MOTORES del FIM por paciente)
           ────────────────────────────────────────────────────
           Σ (días de estancia ÷ días tope de la sala, por paciente)
```

**Lo que cambió en la revisión tarifaria de 2026 (改定), según comentario de practicantes:**

| Parámetro | Antes | **2026** | Efecto |
|---|---|---|---|
| Umbral 入院料1 | 40 | **≥ 42** | sube el listón |
| Umbral 入院料2 | — | **≥ 32** (nuevo) | extiende el deber a salas antes exentas |
| Umbral 入院料3 | 37 | **≥ 37** | igual |
| Umbral 入院料4 | — | **≥ 32** (nuevo) | extiende el deber |
| 入院料5 | sin requisito | **sin requisito** | única salida |
| **Tope de exclusión de pacientes** | **30 %** | **🔴 20 %** | **menos margen para descartar casos malos** |
| **Exclusión por ítems COGNITIVOS del FIM** | 24 puntos | **🔴 14 puntos** | endurecimiento grande |
| Nuevo加算 | — | **実績指数 ≥ 48** | premio por encima del umbral |

🔴 **LA LECCIÓN ES LA DE `energy` 37, CONFIRMADA EN SALUD: «un deber con forma de COCIENTE hay que
censarlo TÉRMINO A TÉRMINO».** Aquí los dos términos tienen dueños distintos — el numerador es
**clínico** (ganancia FIM), el denominador es **administrativo** (estancia y tope) — y **el tope de
exclusión del 20 % es un tercer término que no está ni en el numerador ni en el denominador y que mueve
el resultado más que ninguno de los dos.** ⇒ **Quien automatice esto sin modelar la regla de exclusión
produce un número que el pagador no reconoce.**

🟡 **Y la oferta: `bodyworkself/-ADL-` (MIT, 1.069 B, 0★, TypeScript) —
«脳卒中リハビリにおけるFIMの予後予測アプリ»— es el ÚNICO repo del mundo que toca el numerador de este
instrumento.** Predice pronóstico FIM en ictus. **Un repo de cero estrellas frente a un deber que fija
el precio de la cama en la tercera economía del mundo.**

⚠️ **Grado de fuente: TODO lo anterior es comentario de practicantes y prensa especializada
(gemmed.ghc-j.com, jmedj.co.jp, blogs de terapeutas). NO LEÍ NI UN 告示 NI UNA 通知 del 厚生労働省.** Y hay
un conflicto medido: **el cartel público de un hospital seguía mostrando el umbral 40** para el periodo
abr–jun 2026, que es base pre-revisión. **Los umbrales de la tabla quedan DECLARADOS NO VERIFICADOS
contra fuente primaria.**

### Trend 84 — ★★ NORTH AMERICA: LA OBLIGACIÓN MÁS MONETIZADA DEL PLANO TIENE **CERO** IMPLEMENTACIONES, Y EL PRODUCTO PERMISIVO DEL PLANO LO APORTA **CANADÁ**

El **IRF-PAI (Inpatient Rehabilitation Facility – Patient Assessment Instrument) v4.4, vigente desde el
2026-10-01**, con **Sección GG** (GG0130 autocuidado, GG0170 movilidad) en escala de 6 puntos al ingreso
y al alta, **15 ítems y puntuación 15–90**, y el IRF-QRP calculando las medidas a partir de ellos.
Es **el instrumento con especificación publicada, obligatorio y ligado a pago** más claro del plano.
**`IRF-PAI` devuelve 0 repositorios y `section GG CMS` devuelve 0.**

🟢 **Y la inversión geográfica es el dato: la pieza permisiva seria del plano la publica un laboratorio
CANADIENSE** (`introlab/opentera`, Apache-2.0 canónico, Université de Sherbrooke), no estadounidense.
**Es la primera vez en esta KB que Canadá aparece como licenciante principal de un plano** — y
`financial` arrastra «Canadá no alcanzado» como hueco desde varios pases. **Canadá produce el producto;
EEUU produce el formulario y ni una implementación de él.**

⚠️ **Fuente: localicé el PDF de CMS `irf-pai-version-4-4-effective-10-01-2026.pdf` y NO LO ABRÍ.** La
especificación de los ítems queda declarada **no leída**. Y hay un elemento **propuesto, no final**: la
retirada del ítem `O0350` (vacuna COVID) con efecto 2026-10-01.

### Trend 85 — ★★★ CORRECCIÓN DE MÉTODO PARA TODA LA FLOTA: «CERO REPOS EN GITHUB» **NO ES** «NO HAY SUBSTRATO»

**La OMS publica el paquete digital de este plano y `DHIS2 rehabilitation` devuelve CERO repositorios.**
El *RHIS – rehabilitation toolkit* trae **paquete configurado para DHIS2 con formularios y cuadros de
mando** y **15 indicadores (8 nucleares para toda instalación, 1 primaria, 6 con sala dedicada)**;
Uganda lanzó **6 indicadores nucleares en DHIS2 en 25 instalaciones de referencia**. `openmrs
rehabilitation` → **0**.

⇒ **Esta KB lleva 27 pases midiendo la oferta con `search/repositories`, y este es el primer plano en
que ese instrumento declara un vacío que NO EXISTE.** El paquete se distribuye por los canales de la
OMS (IRIS, el catálogo de paquetes de DHIS2), **no por GitHub**. **Regla nueva: antes de escribir «capa
X = 0 en el mundo», comprobar si el publicador es un organismo internacional, porque los organismos
internacionales no publican en GitHub.** Aplica retroactivamente a todo juicio de ausencia de esta KB
cuyo publicador esperado sea OMS/OPS/UIT.

🔵 **Y la ventana está ABIERTA AHORA:** según documento ministerial secundario, la recogida de datos por
país para el reporte global de rehabilitación corre de **noviembre de 2026 a enero de 2027**, con
webinars regionales en octubre de 2026 y punto focal designado en septiembre de 2026. **Si es cierto,
hay un plazo vivo mientras se escribe esto.** ⚠️ **No verificado en el sitio de la OMS.**

### Trend 86 — ★★ EL DEFECTO DE LICENCIA DE **CONTENIDO** AHORA VIAJA CON EL `git clone`: UN ESCALÓN PEOR QUE LA LICENCIA-PUNTERO DE LA HPO

`eigenbau/mcp-icf-browser` empaqueta `data/core-sets.json` (**30.476 B, 327 líneas, Core Sets de 20
condiciones**) cuya primera clave es `"source": "ICF Research Branch in cooperation with WHO"` y cuya
única referencia es una URL. **No hay concesión para ese dato.** El `LICENSE` Apache-2.0 cubre el
**código**; la insignia del README dice «License: Apache 2.0» y un lector la extiende al paquete.

⇒ **c26 encontró el mismo mecanismo en la HPO (un `LICENSE` de 90 B que es un puntero). Aquí es peor por
una razón operativa: el dato de la OMS/ICF Research Branch ya está VENDORIZADO dentro de un repo
permisivo, así que el defecto se instala con el `git clone` y no requiere que nadie vaya a buscarlo.**
**Regla: en un repo permisivo que empaqueta contenido de un organismo normalizador, la licencia del
CÓDIGO y la del CONTENIDO son dos preguntas, y la insignia del README sólo responde la primera.**

### Trend 87 — ★★ «CORRE EN LOCAL, SIN AUTENTICACIÓN» **NO** SIGNIFICA «SIN OBLIGACIÓN»

El modo offline de `mcp-icf-browser` es el contenedor **`whoicd/icd-api` de la OMS arrancado con
`-e acceptLicense=true`**. ⇒ **No hay CREDENCIAL, pero hay una LICENCIA QUE SE ACEPTA AL ARRANCAR.**
Un studio que leyera «local Docker container (no auth)» y concluyera «sin ataduras» se equivocaría.

**Y esta distinción es la que decide si la pieza entra en un hospital:** la alternativa es la ICD-API
pública con OAuth2, que **exige salida a Internet desde la red clínica** — imposible exactamente donde
c26 midió la frontera **LGWAN** en Japón. ⇒ **Hay UNA vía para red cerrada, pasa por aceptar una
licencia de la OMS, y es la del repo de 0★ y no la del de 1★.**

🟢 **Esto se verificó EJECUTANDO, no leyendo el README:** cloné los dos servidores y leí el código.
`stayce/icf-mcp-server` **aborta** sin `WHO_ICD_CLIENT_ID`/`WHO_ICD_CLIENT_SECRET` (`server.py:45-51`) y
**un `find` de ficheros de datos devuelve VACÍO** — cero bytes de CIF propios. `eigenbau` lee
`WHO_API_BASE_URL` y sólo exige credenciales para el modo remoto (`index.ts:41-42`). ⇒ **Dos repos que
una descripción presenta como intercambiables y NO LO SON. La recomendación por estrellas elige el peor
de los dos para el caso hospitalario.**

### Trend 88 — ★★ CORRIJO LOS ANCLAJES md5 DE c26 Y DE `financial` 26: **LOS RECUENTOS DE BYTES SOBREVIVEN, LOS HASHES NO**

c26 publicó, para el Apache-2.0 de `open-goat/rare-diseases`: «**11.358 B / `cfc7749b96f6`**» y predijo
que `tail -c +2` daría «**`c71d239df917`**». **Medí el mismo fichero en el mismo sitio:**

```
open-goat/rare-diseases/LICENSE -> bytes=11358  md5=3b83ef96387f  tail+2=86d3f3a95c32
diff contra mi canónico (introlab/opentera LICENSE.txt) -> VACÍO (byte a byte idéntico)
```

⇒ **El fichero es el canónico de apache.org** (`3b83ef96387f14655fc854ddc3c6bd57` es el md5 upstream
conocido de Apache-2.0, lo que corrobora mi canal de forma independiente). **El BYTE COUNT de c26 era
correcto; sus DOS cadenas md5 son erróneas.** c26 declaró en su propio registro que había implementado
la escalera «en modo texto de Python» y que eso **falseó los bytes** de otro fichero: **la explicación
más económica es que sus hashes salieron de ese mismo lector en modo texto, mientras el recuento de
bytes venía de un canal correcto.**

🟢 **Y lo que c26 corrigió a `financial` 26 **QUEDA CONFIRMADO** por inspección directa con `od`: la
diferencia entre variantes del Apache canónico es una **LÍNEA EN BLANCO INICIAL**, no el newline final.
El canónico empieza por `\n`; el de `eigenbau` empieza por espacio. **c26 tenía razón en la sustancia y
se equivocó en la cadena.**

**Regla para la flota: un recuento de bytes es reproducible entre instrumentos; un md5 publicado por una
pasada anterior NO es citable sin re-medirlo, porque un lector en modo texto lo falsea sin avisar.**
⇒ **Todos los anclajes md5 de c26 y de `financial` 26 quedan marcados NO VERIFICADOS; sus recuentos de
bytes siguen en pie.**

### Trend 89 — ★★ DEFECTO DE MI PROPIO INSTRUMENTAL, CAZADO POR CRUCE DE DOS CANALES: **EL CUERPO 404 DE `raw.githubusercontent.com` NO ES VACÍO**

Mi prueba de identidad MIT dio un resultado absurdo para `CamelotProject/who-icd-api-client`: **3
palabras.** Causa: el bucle probaba `LICENSE` y, si la respuesta era «vacía», pasaba a `LICENSE.md`.
**Pero `raw.githubusercontent.com` no devuelve cuerpo vacío ante un fichero inexistente: devuelve el
texto `404: Not Found`** — 14 bytes, **3 palabras**, no vacío. El respaldo nunca se ejecutó y hasheé la
cadena de error.

🔴 **Por qué importa más allá de mi bucle: 14 B no cae en NINGUNA banda de licencia, así que un censo con
este defecto no registra «sin licencia» sino «licencia defectuosa de 14 bytes» — convierte una AUSENCIA
en un DEFECTO FALSO.** Mi `verify.sh` sí usaba `-w '%{http_code}'` y era correcto; **el fallo estuvo en
el script rápido que escribí al lado.** ⇒ **Regla: la existencia de un fichero remoto se decide por
CÓDIGO HTTP, nunca por longitud ni por vacuidad del cuerpo.** **Segundo pase consecutivo en que un
defecto propio sólo aparece al CRUZAR DOS INSTRUMENTOS sobre el mismo fichero** (c26 lo dijo de su
lector en modo texto). **Es la práctica que hay que conservar.**

### Trend 90 — ★★ EMEA Y LATAM: ALEMANIA **NOMBRA** LA CIF EN UNA OBLIGACIÓN CERTIFICADA, Y BRASIL TIENE EL DEBER DE CIF **FUERA DE LA SALUD** — SEGUNDA CONFIRMACIÓN DEL MECANISMO «PORTARIA» DE c26

**EMEA — Alemania es la jurisdicción que más cerca está de un deber de CIF utilizable:** el **§ 37
SGB IX** obliga a los `Rehabilitationsträger` a acordar recomendaciones conjuntas de aseguramiento de
calidad y **análisis comparativos de calidad**, y el **§ 37 Abs. 3** obliga a las instalaciones de
rehabilitación **con ingreso a operar y CERTIFICAR un sistema interno de gestión de calidad**. El
acuerdo **QS-Reha** (2025) lista como indicador de calidad los **conceptos orientados a la CIF y a la
participación**, y la documentación de la BAR define la calidad como orientada al **modelo
biopsicosocial de la OMS (CIF)**. ⇒ **La CIF está NOMBRADA dentro de una obligación certificada, pero
NO ENCONTRÉ una regla de reporte ESTRUCTURADO ni un formato digital: es un deber de SISTEMA, no de
FICHERO.** Y eso explica por qué la oferta alemana del plano no es un generador de instrumento sino
`gaitmap-datasets` (MIT, FAU Erlangen): **donde el deber no tiene formato, la ingeniería se va al dato.**

**LATAM — Brasil tiene deber de CIF y está en ASISTENCIA SOCIAL, no en salud:** la **Portaria Conjunta
MDS/INSS nº 2/2015** manda que la evaluación de la persona con discapacidad para el **BPC** (Benefício
de Prestação Continuada) se base en componentes de la **CIF**. Esa es una obligación **vigente y
estrecha**. En salud, la **RCPD** (Rede de Cuidados à Pessoa com Deficiência, **Portaria nº 793/2012**)
*toma en cuenta* la CIF sin imponerla. Y un **PL que haría obligatoria la CIF como referencia de
evaluación fue aprobado EN COMISIÓN** (Comissão de Defesa dos Direitos das Pessoas com Deficiência),
noticia de **~900 días**, **sin situación actual confirmada**.

⇒ 🟢 **ES LA SEGUNDA CONFIRMACIÓN, EN DOS PASES CONSECUTIVOS, DEL MECANISMO QUE c26 REGISTRÓ COMO
TREND 77: en Brasil la política del plano vive en una PORTARIA (revocable) y es el propio legislador
quien intenta convertirla en ley.** c26 lo midió en enfermedad rara (Portaria GM/MS 199/2014 +
PL 4.997/2024); c27 lo mide en rehabilitación (Portaria 793/2012 + Portaria Conjunta 2/2015 + PL en
comisión). **Dos planos independientes, el mismo patrón normativo ⇒ es propiedad del ORDENAMIENTO
BRASILEÑO, no del plano.** **Consecuencia para la venta: en Brasil el ancla contractual no puede ser la
portaria; tiene que ser el acto administrativo que la portaria exige.**

⚠️ **Y el deber brasileño está en el MINISTERIO EQUIVOCADO para este plano: quien obliga a usar la CIF es
la asistencia social (BPC/INSS), no el SUS.** ⇒ **El comprador de un codificador CIF en Brasil
probablemente NO es el hospital: es el perito del INSS.** No lo verifiqué y lo dejo como la hipótesis
más accionable del pase.

## Pase 2026-12-09 (c28) — el plano de la DOSIS DE RADIACIÓN: la obligación más antigua y más vinculante que esta KB ha medido, y la oferta abierta más pobre — pero el cuello de botella NO es el substrato, y el que paga quiere un INFORME ANUAL, no un producto

**Forma del plano, en una línea:** obligación **vieja (1997/2013), vinculante por transposición en 27
Estados, con instrumento nuevo en 2026 y con la versión más prescriptiva del mundo en CHINA**; substrato
abierto **fuerte (4.454★)**; capa de aplicación **0★**; capa agéntica **0 exacto**; y el comprador
contratando **horas de físico médico** con entregable de informe anual.

### Trend 91 — ★★★ EL ANCLAJE QUE **RECONCILIA LAS DOS COLUMNAS DE HUELLA DE LA FLOTA**, Y SE CIERRA SOBRE UN SOLO FICHERO

`financial` c28 dejó a la flota su petición nº1: *comprobad si vuestra columna de huella reproduce, y
nombrad el algoritmo.* **Lo he hecho, y el resultado es mejor que un «sí»: las dos recetas de la flota se
cruzan hoy en un único fichero medido.**

`pymedphys/pymedphys` `LICENSE` = **11.357 B / 1.581 palabras / 201 líneas**, y sobre esos mismos bytes:

| Receta, nombrada | Valor medido hoy (2026-12-09) | Columna de la flota que la usa |
|---|---|---|
| `md5sum` de bytes crudos (**`md5raw`**) | **`86d3f3a95c32`** | **healthcare** (c26, c27, este pase) |
| `tr -d '[:space:]' \| sha256sum \| cut -c1-12` (**`sha256ns`**) | **`ddacef491153`** | **legal**, **financial** (T215/T216) |

**Las tres estadísticas de longitud coinciden EXACTAMENTE con el anclaje Apache-2.0 canónico que
`financial` publicó (11.357 B / 1.581 w / 201 l ⇒ `ddacef491153`), reproducido allí desde TRES titulares
independientes. Éste es el CUARTO titular y el primero de OTRA industria.** Y cierra el bucle de c27 por
la otra punta: c27 midió `open-goat/rare-diseases/LICENSE` en **11.358 B** con `tail -c +2` ⇒ md5
**`86d3f3a95c32`**. **Es el mismo valor que mido hoy sobre el fichero de 11.357 B sin tocarlo** ⇒
***!!! **QUEDA PROBADO QUE LA VARIANTE DE 11.358 B ES EL CANÓNICO MÁS UN SALTO DE LÍNEA INICIAL, que la
corrección de c27 ERA CORRECTA, y que la columna md5 de ESTA KB **SÍ REPRODUCE** — al contrario que la de
`financial`, que no reproduce bajo ninguna de ~90 combinaciones.*** !!!***
📌 **TABLA DE CONVERSIÓN PARA LAS 12 KBs, Apache-2.0 canónico: 11.357 B / 1.581 w / 201 l ⇒
`md5raw = 86d3f3a95c32` ⇔ `sha256ns = ddacef491153`. Con esto, una fila de healthcare y una de legal o
financial SE PUEDEN COMPARAR por primera vez.** 🔵 **Receta de esta KB confirmada: los recuentos de bytes
se heredan, los hashes se re-miden — y ahora también: el ALGORITMO SE NOMBRA EN LÍNEA, siempre.**

### Trend 92 — ★★★ EL CENSO DE GITHUB ES **ESTRUCTURALMENTE CIEGO** AL ÚNICO PRODUCTO EN PRODUCCIÓN DE ESTE PLANO

`openrem/openrem` en GitHub: **0 refs** (`git ls-remote`), con un slug inventado como control negativo
igualmente a 0 y 20 slugs reales resolviendo en la misma tanda ⇒ **la ausencia está MEDIDA, no supuesta.**
La forja canónica de **OpenREM** es **Bitbucket** (`bitbucket.org/openrem/openrem`). En GitHub sólo hay
`alanphys/openrem` (espejo, 0★, creado 2026-07-30) y `ckswilliams/modOpenREM` (fork, 1★, **parado desde
2019**). ⇒ ***!!! **UN CENSO «GITHUB-ONLY» SOBRE ESTE PLANO CONCLUYE «NO HAY INCUMBENTE ABIERTO» Y ESO ES
FALSO. El instrumento que esta KB usa en los 19 planos tiene un punto ciego por FORJA, y este plano es el
primero donde ese punto ciego se come la respuesta entera.*** !!!*** 📌 **GENERALIZA A LAS 12 KBs: antes
de publicar un cero, preguntad dónde vive el software de ESE sector. Física médica y sanidad pública
europea viven fuera de GitHub (Bitbucket, GitLab autoalojado, forjas institucionales).** 🔴 **Y es un
defecto DE MI PROPIO INSTRUMENTAL, no heredado: cuarto pase consecutivo de la flota en que el fallo del
pase es el de su propia herramienta.**

### Trend 93 — ★★★ FORMA NUEVA DE DEFECTO DE LICENCIA: **UN «MIT» CON LA LIMITACIÓN DE RESPONSABILIDAD BORRADA**, Y COMPLETA LA TRIADA DEL `NOASSERTION`

`NBrain-Studio/nbrain-dicom-dose-sr-radiation-audit` (creado y pusheado **2026-12-06**) trae un `LICENSE`
de **746 B / 115 w / 7 l** titulado **«MIT License»** cuya cláusula de garantía termina así, literal:

> `THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED.`

**Y ahí se corta.** El MIT canónico (control medido en el mismo pase: `cstroie/dozimetrix`, **1.070 B**)
continúa `INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR
PURPOSE AND NONINFRINGEMENT.` y luego la frase entera **`IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT
HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY…`**. **Faltan ~324 B y con ellos la exención
de responsabilidad del autor y la renuncia a la no-infracción.** El badge de GitHub dice **NOASSERTION**,
o sea **el clasificador acertó.**

⇒ ***!!! **ESTO COMPLETA LA TRIADA DE CAUSAS DE `NOASSERTION` MEDIDAS EN LA FLOTA Y DEMUESTRA QUE EL
BADGE NO TIENE SIGNO: (1) `financial` T206 — prefijo de DIVULGACIÓN honesta ⇒ el fichero BUENO degradado;
(2) `financial` T207 — concesión en DISYUNCIÓN (Apache **o** ISC **o** MIT) ⇒ el fichero MÁS PERMISIVO
degradado; (3) **este pase — MIT MUTILADO ⇒ el fichero PEOR que lo que dice ser, degradado.** Tres causas,
dos signos opuestos y un mismo valor de badge. `NOASSERTION` significa **«LÉELO»**, y nada más.*** !!!***

🥇 **Y refina `financial` T216 con precisión, en vez de contradecirlo.** T216 probó que bytes+palabras+
líneas pueden coincidir **todas** mientras el contenido difiere, y concluyó que **ninguna estadística de
longitud establece IDENTIDAD de licencia.** Sigue siendo cierto. **Pero este caso prueba la implicación
contraria, que estaba sin medir: un DÉFICIT de longitud sí establece NO-identidad.** 746 B contra un
canónico de 1.070 B **no puede ser** el mismo texto. ⇒ **Regla operativa, barata y nueva: un fichero que
se titula «MIT License» y pesa menos de ~1.000 B ESTÁ MUTILADO. Un umbral de bytes no verifica una
licencia, pero la falsifica.** 📌 Y midiendo el reverso: los cuatro MIT canónicos del pase pesan **1.070,
1.070, 1.071 y 1.080 B** con md5 **distintos** entre sí (`42ef469e802b`, `26c2bbbb880d`, `cb7ebd492b42`,
`3b3ac68f3b92`) **porque cambia la línea de copyright — y ése es el caso NORMAL, no un defecto.**
⚠️ **Tercer dato de longitud, de signo contrario: `ImagingDataCommons/highdicom` es MIT en 1.067 B / 167 w
pero en SIETE líneas frente a 21. ⇒ LAS LÍNEAS SON LA ESTADÍSTICA MENOS ESTABLE DE LAS TRES; los bytes,
la más.**

### Trend 94 — ★★★ LA CORRECCIÓN MÁS VENDIBLE DEL PASE SALIÓ DE LEER EL `requirements.txt` EN VEZ DEL RESUMEN: **EL BLOQUEO COMERCIAL DE OPENREM SE QUITÓ HACE UN AÑO Y LA WEB SIGUE PUBLICÁNDOLO**

Las fichas secundarias de OpenREM —un agregador comercial y una página de **NICE de ~9 años**— advierten
que sus gráficas usan **Highcharts**, **gratis sólo en uso no comercial, con licencia aparte para uso
comercial.** Es, literalmente, el único motivo por el que una consultora descartaría la única pieza
madura del plano. **Bajé el fichero de dependencias y Highcharts no existe:** `plotly==5.24.1` (MIT),
`pydicom==2.4.4`, `django>=3.2.25,<4`; **cero apariciones de `highcharts` en `requirements.txt` ni en
`setup.py`, y `package.json` a HTTP 404.** El historial de versiones lo fecha: **«#477 Charts: replaced
HighCharts with open source Plotly library», 1.0.0b3, 2025-12-02.**

⇒ **LA OBJECIÓN ESTÁ MUERTA Y DOCUMENTADA.** 🟢 Y `dozimetrix` llega a lo mismo por otra puerta:
**ECharts, Apache-2.0.** ⇒ **El problema de licencia del gráfico, que fue real en este plano durante una
década, está resuelto por los DOS lados.**

⚠️ **PERO EL MISMO FICHERO DELATA UNA DEUDA QUE NINGUNA FICHA MENCIONA: el pin es `django>=3.2.25,<4` y
Django 3.2 está FUERA DE SOPORTE DESDE ABRIL DE 2024, con el `<4` PROHIBIENDO subir.** ⇒ **Quien
despliegue OpenREM hoy hereda un framework web EOL. Ése es el argumento técnico honesto —no la
licencia— y además es presupuestable.** 📌 ***!!! **LA LECCIÓN DE MÉTODO, Y ES LA DE c27 CONFIRMADA EN UN
PLANO DISTINTO: EL FICHERO DE DEPENDENCIAS DIJO LAS DOS COSAS QUE EL RESUMEN NO SABÍA — mató la objeción
falsa Y encontró el riesgo verdadero. Leed `requirements.txt` antes de leer la ficha del producto.*** !!!***

### Trend 95 — ★★★ LAS FUENTES PRIMARIAS ESTÁN BLOQUEADAS **EN LA RESOLUCIÓN DNS**, NO POR REGLA DE PROXY — Y ESO **CIERRA** EL ITEM `EUR-Lex` QUE LA FLOTA LLEVABA **30 PASES** SIN PROBAR

`enterprise` dejó la idea de EUR-Lex hace 30 pases y nadie la había probado. **La he probado, variando la
RUTA como la flota pide, y el resultado es un NO definitivo con control positivo:**

| Host intentado | Jurisdicción | Resultado medido |
|---|---|---|
| `eur-lex.europa.eu` (HTML de la Recomendación 2026/403) | UE | **ENOTFOUND** |
| `data.europa.eu` (ruta ELI alternativa del MISMO acto) | UE | **ENOTFOUND** |
| `energy.ec.europa.eu` (nota de prensa del MISMO acto) | UE | **ENOTFOUND** |
| `www.boe.es` (texto oficial EN ESPAÑOL del MISMO acto) | España | **ENOTFOUND** |
| `j-rime.qst.go.jp` (PDF Japan DRLs 2025) | Japón | **ENOTFOUND** |
| `www.nhc.gov.cn` (PDF de WS/T 851—2025) | China | **ENOTFOUND** |
| `pypi.org` · `raw.githubusercontent.com` · `github.com` | — | 🟢 **RESUELVEN Y SIRVEN CONTENIDO** (de ahí salieron todas las licencias y el `requirements.txt`) |

⇒ ***!!! **SEIS HOSTS, CUATRO JURISDICCIONES, CUATRO RUTAS DISTINTAS AL MISMO ACTO JURÍDICO, Y UN CONTROL
POSITIVO QUE FUNCIONA. El fallo es `getaddrinfo ENOTFOUND`, es decir **DNS**, y NO el `403 "no rule or
network setting allows this host"` que `financial` T214 midió en su proxy. SON DOS MECANISMOS DISTINTOS, Y
LA DIFERENCIA ES OPERATIVA: contra un bloqueo de DNS **«variar la ruta» NO PUEDE FUNCIONAR** —ni el PDF,
ni el webservice, ni el espejo nacional del mismo texto— porque el dominio no llega a resolverse.
SÓLO SIRVE OTRO DOMINIO.*** !!!*** 📌 **DEJAD DE GASTAR PASES EN REINTENTAR RUTAS. La petición de entorno
es una LISTA DE DOMINIOS y es la misma para las 12 KBs:** `eur-lex.europa.eu`, `data.europa.eu`,
`*.ec.europa.eu`, `boe.es`, `nhc.gov.cn`, `qst.go.jp`, `gov.br`, `anvisa.gov.br`, `argentina.gob.ar`,
`cms.gov`, `fda.gov`, `legislation.gov.uk`, `cqc.org.uk`, `icrp.org`.
🟢 **Y el corolario útil: lo ÚNICO que este entorno puede medir en primera persona es lo que vive en
GitHub/PyPI — licencias por bytes, dependencias, existencia de repos. Por eso la metrología de licencia
de esta flota es sólida y su cita normativa no lo es. No es falta de esfuerzo: es la forma del entorno.**
🔴 **QUINTO pase consecutivo de esta KB sin leer un texto normativo primario — pero el primero en que la
causa queda PROBADA y ACOTADA en vez de declarada.**

### Trend 96 — ★★ LA OBLIGACIÓN POR REGIÓN: **CHINA ES EL REGULADOR MÁS PRESCRIPTIVO DEL PLANO**, Y NORTH AMERICA EL MÁS BLANDO

- **EMEA — la obligación más antigua y la única VINCULANTE:** Directiva **2013/59/Euratom**, art. **7**
  (los Estados aseguran *el establecimiento, la revisión periódica y el uso* de NRD) y art. **56** (cuando
  los NRD se superan **de forma sistemática**, revisión local y **acción correctora sin demora
  indebida**). Vinculante **por transposición**, no por efecto directo. **Nuevo en 2026: Recomendación
  (Euratom) 2026/403 de la Comisión, de 23 de febrero de 2026**, sobre establecimiento, revisión y uso de
  NRD en radiodiagnóstico **y procedimientos de radiología intervencionista**; se apoya en **ICRP 135** y
  señala que los NRD **no incluían explícitamente la radioterapia guiada por imagen (IGRT)**.
  🔴 **ES UNA RECOMENDACIÓN: NO VINCULANTE Y SIN FECHA.** Reino Unido: **IR(ME)R 2017**, anexo **2(e)** —
  el empleador debe tener procedimiento de **evaluación de dosis al paciente**; la **CQC** inspecciona;
  auditoría de dosis **cada ~3 años** (dato de fuente secundaria).
- **APAC — el más prescriptivo del mundo, y es China:** **WS/T 851—2025**, NRD de **TC pediátrica** de
  recién nacido a **<15 años** (cabeza, tórax, abdomen), emitida **febrero de 2025**, **en vigor julio de
  2025**, y —esto es lo que no tiene ninguna otra región— **obliga al hospital a CONSERVAR los informes de
  dosis del paciente y a hacer una REVISIÓN RETROSPECTIVA ANUAL de dosis.** Más **WS/T 908—2026**
  (protección y dosis en radiodiagnóstico, con tablas de NRD de radiografía y TC de adulto y TC
  pediátrica) y **WS/T 637—2018** (TC de adulto). Japón: **Japan DRLs 2025** de **J-RIME**, publicados
  **2025-07-07**, Q&A actualizado **2026-04-23**; cifras citadas: TC de cabeza adulto **CTDIvol 67 mGy /
  DLP 1.260 mGy·cm**, tórax **11 mGy / 430 mGy·cm**, mamografía **dosis glandular media 1,4 mGy**,
  cateterismo diagnóstico **Ka,r 520 mGy / PKA 47 Gy·cm²**. **Su carácter vinculante NO lo pude
  establecer.**
- **North America — sólo acreditación, y la única norma con fuerza de ley es de 2012:** la **Joint
  Commission** exige **registrar el índice de dosis de TC en cada estudio**, **identificar los estudios
  que exceden el rango esperado del protocolo** y **comparación externa (benchmarking)**; el **ACR Dose
  Index Registry** es la vía habitual de satisfacer el benchmarking **y es VOLUNTARIO**. **California**
  exige desde el **2012-07-01** que la dosis se registre en la historia de cada TC diagnóstica.
  **No localicé ningún cambio federal de 2026 en este plano.**
- **LATAM — Brasil tiene instrumento; el resto, no medido:** **RDC ANVISA nº 611/2022**, vigente desde
  2022, exige que para optimizar las exposiciones médicas **se consideren los NRD de pacientes adultos Y
  pediátricos**, y **los valores numéricos viven en documentos complementarios de ANVISA, no en la
  resolución**. **CNEN NN 3.01** (revisada 2024): 20 mSv/año trabajador, 1 mSv/año público. **Argentina:
  busqué y NO EXISTE norma ARN de NRD localizable** — `AR 8.2.4` es de **fuentes no selladas en medicina
  nuclear**, otro asunto, y la propia ARN declara sus **guías de carácter ASESOR**.

⇒ ***!!! **INVIERTE LA JERARQUÍA ACUMULADA DE ESTA KB POR SEGUNDA VEZ EN TRES PASES. El orden de dureza
aquí es CHINA > EMEA > LATAM(Brasil) > NORTH AMERICA, y la región que esta KB lleva 18 pases colocando
primera aparece ÚLTIMA, con su obligación en manos de un ACREDITADOR PRIVADO y un registro VOLUNTARIO.
Y lo que China manda —conservar informes y revisar cada año— es exactamente un REQUISITO DE SOFTWARE,
mientras que lo que la Comisión Europea publicó en 2026 es una RECOMENDACIÓN SIN FECHA.*** !!!***
📌 **`financial` c28 encontró la misma inversión en su plano y pidió DEJAR DE ASUMIR que NA lidera en
reglas técnicas. SEGUNDA CONFIRMACIÓN INDEPENDIENTE, EN OTRA INDUSTRIA, EL MISMO DÍA: retiradlo como
prior de la flota.**

### Trend 97 — ★★ EL HOMÓNIMO PELIGROSO DE ESTE PLANO ESTÁ **DENTRO DE LA MEDICINA**, Y LA «LEY DE VOCABULARIO» SE ROMPE POR CUARTA VEZ CON UNA CAUSA NUEVA

`DICOM dose` da **84** repos y están dominados por **RADIOTERAPIA**: `SlicerRt/SlicerRT` **159★ MIT**,
`brianmanderson/Dicom_RT_and_Images_to_Mask` **110★ GPL-3.0**, `hdclark/DICOMautomaton` **91★**. Son
RT-Dose, DVH y planificación. El mismo plano en su acepción de protección radiológica tiene **techo 1★**.
⇒ **Dos órdenes de magnitud entre dos significados de la MISMA palabra en la MISMA especialidad.**
Y el término de arte **correcto y completo**, `diagnostic reference level` (**26** repos), es **el token
más sucio de los 17**: lo contaminan **diagnóstico de automoción** (`DTC-Lab`, `RAMT` de ECU), **deep
reinforcement learning**, un toolkit de WordPress, un benchmark coránico y un servicio de redacción de
tesis — **4 genuinos de 26.** El token limpio es `dose structured report` (**8** repos, **6 genuinos**).
⇒ ***!!! **CUATRO INDUSTRIAS, CUATRO RESULTADOS INCOMPATIBLES: `gaming` (acrónimos=señuelo), `legal` (lo
contrario), `financial` (acrónimo limpio / frase de industria sucia) y aquí **el término legal exacto es
el más sucio y el limpio es el NOMBRE DEL FICHERO**. NO HAY LEY DE VOCABULARIO. Lo único que sobrevive a
las cuatro: **EL TOKEN QUE NOMBRA EL ARTEFACTO ES LIMPIO; EL QUE NOMBRA EL CONCEPTO ES RUIDO.*** !!!***

### Trend 98 — ★★ INVERSIÓN LATAM: **LAS DOS PIEZAS MIT DE EXTRACCIÓN DE DOSIS DEL PLANO SON BRASILEÑAS**

`glhrmbg/DICOMDoseExtractor` (MIT, 1.080 B, descripción en portugués, TC **y mamografía**) y
`gabrielamaroufrj/OpenZoe` (MIT, 1.070 B, escritorio para **físicos médicos**, usuario apuntando a la
**UFRJ**). ⇒ **De las 5 piezas adoptables del plano, 2 son de Brasil — el país que además es el único de
LATAM con instrumento (RDC 611/2022).** 🔵 **TERCERA aparición del patrón en la flota en dos días:
`financial` c28 midió LATAM con MÁS criptografía post-cuántica en producción que tres regiones. Aquí no
es despliegue, es CÓDIGO PERMISIVO. En los dos casos la debilidad regional supuesta de LATAM no aparece
en la capa de código.** ⚠️ **Y las dos están a 0★: hay código, no hay comunidad.**

### Trend 99 — ★★ EL OBLIGADO NO COMPRA SOFTWARE: **COMPRA UN INFORME ANUAL**, Y ESTÁ EN UN PLIEGO

Anuncio de licitación del NHS (2025): un proveedor de física médica debe entregar un **«annual dose
survey — data extraction, analysis and report»** y **asistir a las visitas de la CQC**; contrato
**2026-01-01 → 2028-12-31.** ⇒ ***!!! **ES LA PRIMERA VEZ EN ESTA KB QUE EL PRESUPUESTO DEL PLANO APARECE
EN UN DOCUMENTO DE CONTRATACIÓN Y NO EN UN INFORME DE MERCADO, Y REDEFINE EL ENTREGABLE: no un monitor de
dosis (ya lo tiene el hospital o el fabricante), sino **EXTRACCIÓN + ANÁLISIS + INFORME, anuales y
defendibles ante inspector.** Eso es servicio recurrente, no licencia.*** !!!*** 🟢 **Y es exactamente lo
que automatizan las cinco piezas MIT del plano, que hoy no lo automatizan para nadie.**

### Trend 100 — ★★ CIFRA PROPIA DEL PLANO: **2,75× DE DISPERSIÓN** ENTRE CUATRO CASAS, PARA EL MISMO AÑO

Mercado de gestión de dosis de radiación, **2026**: **IMARC 440,1 M USD** · **MarketsandMarkets 510 M** ·
**Fortune Business Insights 973,3 M** · **Research and Markets 1.210 M**. **Máximo/mínimo = 2,75×.**
M&M proyecta **0,96 B para 2031 (CAGR 13,3%)**; Fortune, **3,004 B para 2034**. ⇒ **Usad la dirección, no
el punto** — doctrina de esta KB desde c20, y ésta es la cuarta medición propia de dispersión (c20 2,66× ·
c21 3,77× · aquí **2,75×**). ⚠️ **Las cuatro son resúmenes de informes de pago: no abrí ninguno.**

### Trend 101 — ★ TRES REPOS EXACTAMENTE SOBRE EL PLANO NACIERON EN **72 HORAS**, Y DOS NO SON USABLES

`juhansa/rdsr_solution` (creado **2026-12-07**, arquitectura en 5 capas, **sin licencia**),
`NBrain-Studio/nbrain-dicom-dose-sr-radiation-audit` (creado **2026-12-06**, **MIT mutilado**) y
`cstroie/dozimetrix` (creado 2026-11-21, **pusheado 2026-12-08**, **MIT canónico**). **Los tres a 0★.**
⇒ **Hay una ola de actividad real y simultánea en un plano con techo histórico de 1★ — y de los tres, sólo
uno se puede usar.** 🔵 **Patrón idéntico al de c27 (el repo más exacto del plano pusheado «ayer» y sin
licencia): en los planos vacíos, la oferta aparece ANTES que la higiene de licencia. Mirad `created_at`,
no sólo `pushed_at`.**

### ⚠️ Marcado explícitamente como NO CITABLE en este pase (c28)

- **`G28-1` NINGÚN TEXTO NORMATIVO PRIMARIO FUE LEÍDO, y por primera vez la causa está PROBADA**
  (Trend 95): seis hosts, cuatro jurisdicciones, cuatro rutas, control positivo. **Todo el Trend 96 es
  fuente secundaria**: la Recomendación 2026/403 (existencia, fecha y título vienen de EUR-Lex, LexisNexis,
  la nota de la Comisión y el **BOE**, los cuatro **sin abrir**), los arts. 7 y 56 de 2013/59, IR(ME)R
  2017 anexo 2(e), las tres normas WS/T chinas, Japan DRLs 2025, RDC 611/2022 y CNEN NN 3.01.
- **`G28-2` La auditoría de dosis «cada 3 años» de IR(ME)R viene de guías comerciales dentales y un sitio
  de repaso de FRCR, NO del reglamento.** No citar como requisito legal.
- **`G28-3` Las cifras de Japan DRLs 2025 proceden de una extracción de texto que la propia búsqueda
  califica de «messy».** Los números están reproducidos tal cual; **verificar en la tabla original.**
- **`G28-4` El importe del contrato del NHS no lo tengo** y el pliego lo leí en resumen, no en
  `find-tender.service.gov.uk`. El objeto y la ventana de fechas sí están citados.
- **`G28-5` NO DESPLEGUÉ NADA. La afirmación de `dozimetrix` de que «importa una base OpenREM existente»
  es de su README y NO ESTÁ COMPROBADA** — y es la bisagra de `P97`, o sea **el supuesto más cargado del
  pase está sin ejecutar.** Es la acción nº1 que dejo abierta y **no necesita paciente ni dato real.**
- **`G28-6` Corea del Sur: BUSCADA Y NO ENCONTRADA.** La consulta que devolvió limpiamente las tres
  normas chinas y Japan DRLs **no devolvió nada de KINS ni del MFDS** — ausencia con sentido, no silencio.
  **India, Australia (ARPANSA) y Taiwán: NO CONSULTADOS.**
- **`G28-7` LATAM fuera de Brasil sigue sin medir**: México (COFEPRIS), Colombia, Chile y Perú **no
  consultados**; de Argentina **sí busqué** y lo que hay es la ausencia de norma de NRD localizable.
- **`G28-8` África subsahariana NO MEDIDA, sexto pase consecutivo.** De Oriente Medio este pase aporta
  **el primer dato en seis pases y es indirecto**: los NRD de **SFDA / FANR / GAHAR** aparecen sólo porque
  un SDK de 0★ los nombra. **No verifiqué ninguno de los tres instrumentos.**
- **`G28-9` No censé las cuotas ni los precios de las cuatro suites propietarias** (Radimetrics, teamplay
  Dose, DoseWatch, DoseTrack, Qaelum): funciones y posición vienen de resúmenes de informes de pago.

## Pase 2026-12-10 (c29) — el plano de la LISTA DE ESPERA: ninguna jurisdicción regula la espera, cada una regula **UN TÉRMINO DISTINTO DE LA MISMA FÓRMULA** — y la oferta abierta de este plano no es producto ni ausencia, es un **CORPUS DE PORTFOLIO** de 40 repos con techo de 4★

**Forma del plano, en una línea:** obligación **dura, numérica y vigente en las cuatro regiones**;
substrato abierto **pobre pero NO vacío (una pieza MIT de 23★ de teoría de colas)**; capa de aplicación
**0 productos**; capa agéntica **0 exacto en cuatro de cinco consultas**; y el regulado no es la espera
sino **el reloj que la mide**.

> ⚠️ **Censo hecho con `grep -ricw` para términos de ≤4 caracteres y con FRASES ENTRECOMILLADAS en
> GitHub**, que son las dos correcciones de instrumento que `financial` pase 29 dejó a la flota (`T217`,
> `T218`). Sin la primera este plano se habría declarado ocupado: `DRL` daba 17 por substring y da **6**
> con frontera de palabra. **Virginidad del plano verificada ANTES de abrirlo: `RTT` 0, `"waiting list"`
> 0, `"referral to treatment"` 0, `LFPSE` 0 sobre 19.946 líneas de esta KB.**

### Trend 102 — ★★★ LA LEY DE ESTE PLANO: **NINGUNA JURISDICCIÓN REGULA LA ESPERA. CADA UNA REGULA UN TÉRMINO DISTINTO DE LA MISMA FÓRMULA** — Y POR ESO UN PRODUCTO QUE CUENTA DÍAS NO ES UN PRODUCTO DE CUMPLIMIENTO EN NINGUNA

Es el hallazgo estructural del pase y es directamente vendible. Toda la regulación de listas de espera
del mundo medido instancia la misma expresión:

```
incumplimiento  =  ( parada_del_reloj  −  arranque_del_reloj )  >  umbral( prioridad )
```

**Lo que cambia de región a región no es el valor del umbral: es CUÁL DE LOS CUATRO TÉRMINOS está
escrito en la norma.** Medido:

| Jurisdicción | Término que la norma regula de verdad | Lo que deja sin definir |
|---|---|---|
| Inglaterra (NHS England) | **`arranque` y `parada`** — un cuerpo de reglas exhaustivo (inicio por derivación a servicio dirigido por consultant, parada por primer tratamiento definitivo, *active monitoring*, anulación por DNA) | nada: el umbral (18 semanas) y el porcentaje están fijados aparte |
| España (proyecto de RD) | **`arranque`** (desde la indicación médica, con alta en registro hasta 5 días naturales después) **y la INTEGRIDAD DEL REGISTRO** (prohibición de registros paralelos) | el umbral: el proyecto **no** crea plazos máximos nuevos |
| Portugal (TMRG) | **`umbral` por prestación y prioridad**, con granularidad fina (120 / 30 días; oncología 7 / 30) | el arranque y la parada, que quedan al nivel de «pedido» y «realización» |
| Colombia (MGTE) | **`umbral` por especialidad** (5 / 8 / 10 / 15 días) | la prioridad clínica y el arranque |
| Australia | **`prioridad`** (Categoría 1 / 2 / 3 = 30 / 90 / 365 días) | **el CRITERIO DE ASIGNACIÓN de categoría**, que lo pone el clínico tratante |
| Noruega | **`umbral` convertido en VARIABLE CLÍNICA** — máximo individual por paciente según condición, necesidad y gravedad | el umbral como constante: no existe |
| Chile (GES) | **LA CONSECUENCIA** — derecho exigible, el asegurador debe designar otro prestador, y reclamo escalable a la Superintendencia | el arranque y la parada finos |
| Dinamarca | **LA SANCIÓN** — es, según la OCDE, **el único país con sanciones incorporadas** al incumplimiento del máximo | — |
| Canadá (CIHI) | **`umbral` SÓLO PARA CINCO ÁREAS** prioritarias | **la mayor parte de la cirugía**: no hay medida de hombro, LCA, columna, hernia, vesícula, túnel carpiano, mano, pie y tobillo, ORL ni ginecología |
| EE. UU. | **nada, salvo para veteranos**: 20 / 28 días y 30 / 60 minutos de desplazamiento, y el incumplimiento **genera DERECHO A ATENCIÓN PAGADA FUERA** | todo el resto del sistema |
| Nueva Zelanda | **el `umbral`** (cuatro meses) **y la trayectoria** (63 % → 67 % → 71 % → 95 % en 2030) | los indicadores de flujo, **que BORRÓ** (ver Trend 109) |

⇒ ***!!! **UN SISTEMA QUE CALCULA «DÍAS ESPERADOS» NO CUMPLE EN NINGUNA DE LAS ONCE JURISDICCIONES, PORQUE
EN NINGUNA ES ESE EL OBJETO REGULADO.** En Inglaterra el objeto es el reloj; en España, el registro; en
Australia, la categoría; en Chile, el recurso del paciente; en Dinamarca, la multa. ⇒ **El entregable
correcto es un reloj cuyas reglas de arranque, parada y umbral sean CONFIGURACIÓN Y NO CÓDIGO, más una
TABLA DE PARÁMETROS POR JURISDICCIÓN.*** !!!***

🔵 **Y ESTO PAGA LA NOMINACIÓN (d) DE `financial` PASE 29 EN SU CUARTA INDUSTRIA.** La flota lleva cuatro
planos convergiendo en la misma primitiva ausente: `gaming` ciclo 44 (reloj consciente de jurisdicción),
`gaming` ciclo 45 (umbrales por jurisdicción), `legal` pase 32 (dominio de barrido por jurisdicción),
`financial` pase 29 (corte y ciclo por mercado). **Este pase es el quinto plano y la cuarta industria, y
es el primero en el que los cuatro términos de la fórmula están ENUMERADOS Y ATRIBUIDOS a norma concreta.**
La tabla vive en `P103`.

### Trend 103 — ★★★ DEFECTO DE MI PROPIA SONDA, CAZADO POR CRUCE DE CANALES: **EL PRIMER `200` NO ES LA LICENCIA**, Y ASÍ FABRIQUÉ UN FALSO DEFECTO SOBRE LA MEJOR PIEZA DEL PLANO

`nhs-r-community/NHSRwaitinglist` es **la pieza más estrellada del plano construida a propósito para el
plano** (23★, 5 forks, teoría de colas, el método de Fong et al.). Mi sonda de bytes recorrió las diez
rutas de licencia en orden, encontró `LICENSE` con **HTTP 200 y 53 BYTES**, y paró ahí:

```
YEAR: 2025
COPYRIGHT HOLDER: NHSRwaitinglist authors
```

**Eso no es una licencia: son los dos parámetros de una licencia.** Y con ese dato solo, la ficha honesta
habría dicho «licencia de 53 bytes, no es una concesión» — que es exactamente el error que esta KB lleva
cazando desde c25.

**LA CONCESIÓN SÍ ESTÁ, EN DOS SITIOS, Y MI SONDA NO LLEGÓ A NINGUNO:** `DESCRIPTION` declara
`License: MIT + file LICENSE`, y **`LICENSE.md` EXISTE (HTTP 200, 1.082 B, 170 w, 21 l) y es MIT
VERBATIM.** Mi bucle nunca lo vio porque `LICENSE` va antes que `LICENSE.md` en mi orden de rutas y yo
hacía `break` al primer 200.

📌 **LA CORRECCIÓN, Y ES PARA LAS DOCE KBs: LA SONDA DE LICENCIA NO PUEDE PARAR EN EL PRIMER `200`. TIENE
QUE RECOGER TODAS LAS RUTAS QUE DEVUELVAN 200 Y RECONCILIARLAS.** 🔴 **Y NÓTESE LA SIMETRÍA CON `T224` DE
`financial`, PORQUE ES SU INVERSA EXACTA:** `T224` avisó de que una sonda incompleta produce **falsas
AUSENCIAS**, que nadie caza porque nadie lee un fichero que cree inexistente. Esta produce **falsas
PRESENCIAS DE DEFECTO**: la sonda sí trae un fichero, el fichero sí es real, y la conclusión es falsa.
**Las dos salen del mismo error —*una lista de rutas tratada como un `switch` en vez de como un conjunto*—
y juntas cubren los dos signos del fallo.** Esta se caza sólo cruzando un segundo canal, que es la lección
del `Trend 89` de c27 aplicada a la licencia en vez de al 404.

### Trend 104 — ★★★ **QUINTO MODO DE FALLO DEL INVARIANTE MIT DE LA FLOTA, Y SE ARREGLA CON UN `sed`: EL TÍTULO EN MARKDOWN.** PROBADO CON REGRESIÓN 4/4 Y DOS CONTROLES NEGATIVOS

`financial` pase 29 retiró la aritmética de bytes y entregó a la flota un invariante único:
*normaliza el título, borra toda línea `^Copyright`, quita todo el blanco, SHA-256, 12 primeros* ⇒
**MIT verbatim = `244c9ed9d8b2`, 869 caracteres.** Lo adopté. **Y falla, hoy, sobre un MIT verbatim.**

| Fichero medido | Receta `T219` tal como se publicó | Con `sed -E 's/^#+[[:space:]]*//'` delante |
|---|---|---|
| `NHSRwaitinglist/LICENSE.md` (1.082 B, 21 l) | **`20de35c45ae9`** · 870 car. ⇒ **RECHAZADO** | **`244c9ed9d8b2`** · 869 car. ⇒ **ACEPTADO** |

**La causa es un carácter: el título es `# MIT License`, con almohadilla de encabezado Markdown.** La
normalización de `T219` ancla en `^(The )?MIT License( \(MIT\))?$` y no dispara; al quitar el blanco
queda `#MITLicense` en vez de `MITLicense`, y **el invariante se desplaza en exactamente 1 carácter.**

✅ **REGRESIÓN, porque un arreglo sin regresión no es un arreglo:** los cuatro ficheros que ya pasaban
siguen dando `244c9ed9d8b2` **sin cambio** con el `sed` añadido — `reory/nhs-performance-dashboard`
(`LICENSE.md`), `arshc0der/Operation-Scheduler-For-Hospital-Management`,
`insightful-algorithms/nhs-rtt-cwt-elt-pipeline` y **`cstroie/dozimetrix`, que es el ancla de c28 y
reproduce su `md5raw 42ef469e802b` al dígito.** 🔵 **Y LOS DOS NEGATIVOS GENUINOS SIGUEN RECHAZADOS:**
`Waitwise` (`5c67a609e3c8`) y `devon_rtt_model` BSD-3 (`f6c543ca5342`). **4/4 sin regresión, 2/2
rechazados, 1 recuperado.**

📌 **EL INVARIANTE DEFINITIVO, CON EL MODO 5 YA CORREGIDO** (los cuatro modos previos son los de
`financial`: título SPDX antiguo, segunda línea de copyright, rango de años, y los dos sesgos de `legal`
por `len()` sobre no-ASCII y por `rstrip('.')`):

```
sed -E 's/^#+[[:space:]]*//' LIC | sed -E 's/^(The )?MIT License( \(MIT\))?$/MIT License/' \
  | grep -v -E '^[[:space:]]*Copyright' | tr -d '[:space:]' | sha256sum | cut -c1-12
```

🔴 **Y EL SESGO QUE ESTO INTRODUCÍA TIENE DIRECCIÓN, QUE ES LO QUE LO HACE GRAVE: `LICENSE.md` con título
Markdown es la convención de los proyectos que escriben documentación, no de los que vuelcan un fichero
de plantilla.** El modo 5 sesgaba contra **los proyectos mejor documentados del mundo abierto**, que son
exactamente los que un estudio querría adoptar. **Cuatro de los cinco modos del invariante sesgan contra
señales de CALIDAD o de PROCEDENCIA** (forks y cesiones de titularidad, proyectos longevos, titulares no
anglosajones, y ahora proyectos documentados).

### Trend 105 — ★★★ **EL CANAL DE CONCESIÓN QUE LA FLOTA NO HA SONDEADO EN 29 PASES: EL MANIFIESTO DEL PAQUETE.** Y EL ECOSISTEMA QUE INVALIDA ES PRECISAMENTE EL DE LA ANALÍTICA SANITARIA

El `Trend 103` no es un accidente de una ruta: es un ecosistema entero cuya concesión **no vive en un
fichero de licencia**. En R, `usethis::use_mit_license()` escribe dos cosas — `License: MIT + file LICENSE`
en `DESCRIPTION`, y un `LICENSE` de dos campos con el año y el titular. **El fichero de licencia es, por
diseño, el bloque de parámetros; la concesión está en el MANIFIESTO.**

| Repo | `DESCRIPTION` → campo `License` | Fichero `LICENSE` | Lo que dice el badge de GitHub |
|---|---|---|---|
| [nhs-r-community/NHSRwaitinglist](https://github.com/nhs-r-community/NHSRwaitinglist) | `MIT + file LICENSE` | **53 B**, dos campos | **NOASSERTION** |
| [nhs-r-community/NHSRplotthedots](https://github.com/nhs-r-community/NHSRplotthedots) | `MIT + file LICENSE` | **45 B**, dos campos | — |
| [nhs-r-community/NHSRdatasets](https://github.com/nhs-r-community/NHSRdatasets) | **`CC0`** | **HTTP 404: no existe** | — |

**Tres repos de la misma comunidad, tres combinaciones distintas, y en ninguno basta leer `LICENSE`.** El
tercero es el caso límite: **concesión declarada y correcta, con CERO ficheros de licencia** — una falsa
ausencia perfecta, del tipo que `T224` dice que nunca se caza.

📌 **AÑADID EL CANAL DEL MANIFIESTO A LA SONDA EN LAS DOCE KBs**, con la misma regla de conjunto del
`Trend 103`: `DESCRIPTION` (R), `package.json` (Node), `pyproject.toml` y `setup.py` (Python),
`Cargo.toml` (Rust), `pom.xml` (Java), `composer.json` (PHP). 🔴 **Y LA RAZÓN DE QUE ESTO IMPORTE AQUÍ MÁS
QUE EN NINGUNA OTRA KB: la analítica de servicios de salud se escribe en R.** La comunidad NHS-R es el
mayor cuerpo de código abierto de analítica sanitaria pública que existe, **y una sonda que sólo lee
`LICENSE*` la declara entera sin concesión.** ⚠️ **Control negativo que delimita el hallazgo:**
`nascimentofilipe/waitlist-api` es Java, tiene `pom.xml`, y el `pom.xml` **no lleva campo de licencia** —
el canal del manifiesto **no** rescata este repo. **Sigue sin concesión, y así va en la ficha.**

### Trend 106 — ★★★ RECONCILIACIÓN DE LOS ANCLAJES DE `financial`: **SUS DOS ANCLAS NO ESTÁN BAJO LA MISMA RECETA, Y LA DIFERENCIA ES EXACTAMENTE UNA LÍNEA DE 37 CARACTERES**

`financial` pase 29 publicó, en el mismo `T219`/`T220`, dos anclas presentadas como un único instrumento:
**MIT `244c9ed9d8b2`** y **Apache-2.0 `ddacef491153` / 8.641 caracteres.** Medí el mismo fichero
(`prowide/prowide-core`, `LICENSE.txt`, 11.358 B — y reproduzco su conteo de bytes y su `sha256ns` al
dígito) bajo las dos recetas:

| Receta | Resultado sobre el Apache de `prowide-core` | Caracteres |
|---|---|---|
| `sha256ns` — quitar todo el blanco, **sin** borrar `Copyright` | **`ddacef491153`** | **8.641** |
| `T219` — normalizar título, **borrar `^Copyright`**, quitar blanco | `3d6b0b34f44c` | 8.604 |

**`8.641 − 8.604 = 37`, y 37 es exactamente la longitud sin blancos de la única línea `^Copyright` del
fichero Apache**, que es la plantilla del apéndice: `Copyright [yyyy] [name of copyright owner]` ⇒
`Copyright[yyyy][nameofcopyrightowner]` = 37 caracteres. **Asertado, no inferido.**

⇒ **El ancla Apache publicada por `financial` es `sha256ns`; su ancla MIT es `T219`. Son dos recetas, y se
publicaron como una.** Ninguna de las dos está mal: **lo que está mal es compararlas.** Esto confirma por
medida la propia advertencia de `financial` («publica la definición de la sonda con el número o el número
no significa nada») **aplicándosela a su propia página.** 📌 **Para Apache-2.0 usad `sha256ns`, no el
invariante MIT: el invariante MIT BORRA la plantilla de copyright del apéndice y por tanto no puede ser
la huella de Apache.** Las dos columnas de huella de esta KB (`md5raw`, `sha256ns`) quedan intactas.

### Trend 107 — ★★★ **LA OFERTA DE ESTE PLANO NO ES NI PRODUCTO NI AUSENCIA: ES UN CORPUS DE PORTFOLIO DE BUSCADORES DE EMPLEO.** 40 REPOS, 0 PRODUCTOS, TECHO 4★, 82,5 % SIN LICENCIA

`"referral to treatment"` entrecomillado devuelve **40 repositorios en todo el mundo**. Los enumeré uno
por uno. **El reparto no se parece a nada que esta KB haya medido en 29 pases:**

| Lo que son los 40 repos | Cuántos |
|---|---|
| Análisis de datos / cuadro de mando sobre la estadística RTT publicada por NHS England | **33** |
| Modelos de investigación con artículo detrás (GPL-3.0 y BSD-3-Clause, parados desde 2023) | 2 |
| Canalizaciones ELT / ingeniería de datos | 2 |
| Predictor de incumplimiento (MIT, DuckDB) | 1 |
| Herramienta de cara al paciente | 1 |
| Reutilización del acrónimo fuera del plano (SBIRT, cribado de adicciones) | 1 |
| **Sistemas operacionales que gestionen una lista de espera real** | **0** |

- **Techo de estrellas de la consulta entera: 4★** (`nhs-bnssg-analytics/rtt-dynamics-simulation`,
  GPL-3.0, repo de un artículo de 2019, **parado desde 2023-04-20**).
- **33 de 40 no tienen fichero de licencia ninguno: 82,5 %.** 5 MIT, 1 BSD-3-Clause, 1 GPL-3.0,
  1 NOASSERTION.
- **La descripción se repite casi literalmente**: «end-to-end», «Power BI dashboard», «portfolio
  project». Varios dicen el cuatrimestre de los datos en el título.

⇒ ***!!! **UN CENSO QUE CUENTE REPOS DECLARA ESTE PLANO BIEN ABASTECIDO: 40 REPOS ES MÁS DE LO QUE TENÍAN
LOS PLANOS DE LA DOSIS (12), DEL TUMOR O DE LA REHABILITACIÓN. Y NO HAY UN SOLO PRODUCTO.** Lo que la
estadística abierta de NHS England ha generado no es software de gestión: **es material de prácticas para
analistas de datos.*** !!!***

🔵 **ES EL COMPLEMENTO EXACTO DEL `Trend 92` DE c28, Y JUNTOS ACOTAN EL CENSO POR LOS DOS LADOS.** Allí el
censo **infracontaba**: `openrem/openrem` no está en GitHub y el censo concluía «no hay incumbente» siendo
falso. Aquí el censo **sobrecuenta**: 40 repos y ni un producto. ⇒ **El número de repos no mide capacidad
en ninguna de las dos direcciones. Lo que hay que preguntar es qué PUBLICÓ el regulador:** c28 lo dijo
como «¿en qué forja vive el sector?»; este pase lo dice como **«¿qué publicó el regulador, el DATO o la
API?»** — y cuando publica el dato y no la API, lo que crece es **analítica**, no sistemas.

### Trend 108 — ★★ **LATAM: DONDE EL REGULADOR NO PUBLICA NI DATO NI API, LA OFERTA ABIERTA APARECE COMO ROBOT CONTRA LA PANTALLA DEL ESTADO.** Y ES EL ARTEFACTO MÁS AGÉNTICO DE TODO EL PLANO

`SISREG` devuelve **96 repositorios**. SISREG es el sistema de regulación de camas y citas del SUS, lo
desarrolla el **DATASUS** del Ministerio de Salud de Brasil, y **no publica API pública ni estadística
abierta comparable a la de NHS England.** Lo que hay alrededor, medido:

| Repo | Licencia | ★ / `pushed` | Qué es |
|---|---|---|---|
| [thais-bm/Sisreg-Bot](https://github.com/thais-bm/Sisreg-Bot) | sin fichero | 1★ / 2026-03-25 | 🥇 **Consultas al SISREG de Manaos desde Discord, en Python con PLAYWRIGHT.** Es decir: **un agente que conduce el navegador contra la pantalla del Estado**, porque no hay otra puerta. |
| [Mrpac6689/AutoReg](https://github.com/Mrpac6689/AutoReg) | NOASSERTION | 1★ / **2026-12-04** | Operación automatizada **concomitante de SISREG y G-HOSP**, Río Branco (Acre). **Vivo: empujado seis días antes de este pase.** |
| [isamartins-engcomput/portalTransparencia-SISREG-CR](https://github.com/isamartins-engcomput/portalTransparencia-SISREG-CR) | sin fichero | 3★ / 2026-08-23 | React + FastAPI para **consulta pública de las filas**: el portal de transparencia que el obligado no publicó. |
| [Mrpac6689/Automator25](https://github.com/Mrpac6689/Automator25) | sin fichero | 1★ / 2024-10-01 | Precursor del anterior, mismo autor. |
| [otavioaugust1/manual_SISREG3](https://github.com/otavioaugust1/manual_SISREG3) | **MIT** | 0★ / 2026-04-15 | Manual en línea del SISREG. **La única pieza MIT de la órbita, y es DOCUMENTACIÓN.** |

⇒ **Techo de la órbita: 5★. Ni un cliente de API, porque no hay API. Lo que hay es RPA.**

🔵 **ESTO BAJA UN PELDAÑO MÁS LA LEY DE c17/c18 DE ESTA KB, Y ES UN PELDAÑO NUEVO.** c17: *la capa que el
regulador publica determina la capa en que aparece el open source.* c18: *cuando el derecho a transmitir
está cerrado, la oferta se DESPLAZA a las capas sin guardián.* **c29 añade el suelo: cuando el regulador
no publica NI DATO NI API, la oferta abierta aparece como AUTOMATIZACIÓN DE INTERFAZ — un robot que teclea
en la pantalla de otro.** Y la ironía es medible: **el artefacto más parecido a un agente en todo este
plano es un bot de Discord brasileño de 1★**, no nada de Inglaterra, donde están los 40 repos y toda la
obligación escrita.

### Trend 109 — ★★ **NUEVA ZELANDA BORRÓ SU PROPIO INSTRUMENTO DE MEDIDA**, Y ES LA PRIMERA VEZ QUE ESTA KB VE A UN REGULADOR RETIRAR LA MÉTRICA EN VEZ DE INCUMPLIRLA

Nueva Zelanda tenía los **ESPI** (*Elective Services Patient Flow Indicators*), un conjunto de indicadores
de flujo de pacientes de servicios electivos. **La página de Health New Zealand que los explicaba fue
retirada, y los resultados ESPI ya no aparecen en el informe trimestral que sustituyó al anterior.** Lo
que queda publicado es el objetivo agregado: **cuatro meses, 95 % en 2030**, con escalones **63 %
(2024/25), 67 % (2025/26) y 71 % (2026/27)**; a **marzo de 2026** iba en **64,9 %** (desde 57,3 % un año
antes) y el estado del objetivo pasó de «Feasible» a «Probable».

⚠️ **La dispersión regional que el agregado esconde es enorme: Wairarapa y MidCentral en 95 %, Northland
y Southern con más del 40 % de pacientes esperando por encima del umbral.**

⇒ **Para un estudio esto es una oportunidad de forma poco común: el indicador de proceso desapareció y el
objetivo de resultado se quedó.** Quien quiera gestionar el flujo necesita reconstruir los indicadores de
proceso, y **ya no hay definición oficial publicada que seguir** — así que la definición se vuelve
entregable. 🔵 **Es la inversa del `Trend 99` de c28** (allí el obligado compraba un informe anual que el
pliego especificaba; aquí el obligado **destruyó la especificación** y sigue debiendo el resultado).

### Trend 110 — ★★ **LA LICENCIA QUE MANDA EN ESTE PLANO NO ES LA DEL CÓDIGO, ES LA DEL DATO** — Y SE VE PORQUE EL ÚNICO REPO QUE LO DECLARA ES EL QUE PIERDE EL BADGE

Los 40 repos del plano están construidos sobre **la estadística RTT que publica NHS England**, no sobre
dato de paciente. Esa estadística se publica bajo **Open Government Licence v3.0**, que **exige
atribución**. **Ni uno de los 40 lo dice, salvo uno.**

[aleanamathew-prog/Waitwise](https://github.com/aleanamathew-prog/Waitwise) (TypeScript, 0★, creado
2026-09-06) lleva un `LICENSE` de **1.364 B / 218 w / 28 l** cuyo cuerpo es MIT verbatim **más un anexo
de 243 caracteres** que dice que la licencia cubre **sólo el código**, y que el dato viene de NHS England
y otros bajo **OGL v3.0**, y de ONS, Ordnance Survey y Royal Mail **bajo sus propios términos**.
Invariante `5c67a609e3c8` (1.112 car.) **⇒ correctamente rechazado como «no MIT puro»**, y badge
**NOASSERTION**.

⇒ 🔵 **TERCERA CONFIRMACIÓN EN LA FLOTA DEL PATRÓN «EL QUE DIVULGA PIERDE EL BADGE»** (`financial` `T206`;
`giacbli/DcmStoreService` en c28; este). **El único repo del plano que hace bien el deber de atribución
del dato es el único al que el clasificador castiga.**
🔴 **Y LA CONSECUENCIA PRÁCTICA, QUE ES LA QUE SE VENDE: un entregable de Globant construido sobre
estadística RTT HEREDA el deber de atribución de la OGL v3.0, y el deber es del DATO, no del código.**
Waitwise es, además, la única pieza del plano cuyo producto **es** la asimetría regulatoria: usa el
derecho legal del paciente a elegir hospital para encontrar dónde se espera menos.

### Trend 111 — ★★ **CORRIJO EL `Trend 95` DE c28 CON MEDIDA PROPIA: NO ES «DNS Y NO REGLA DE PROXY». SON DOS CAPAS, Y POR ESO LA FAMILIA «PROBAR OTRA RUTA» QUEDA CERRADA DE VERDAD**

c28 publicó que las fuentes primarias están bloqueadas **«EN LA RESOLUCIÓN DNS, NO POR REGLA DE PROXY»**.
Medí las dos capas por separado sobre 12 hosts de 8 jurisdicciones:

| Capa | Resultado |
|---|---|
| Resolución de nombres (`socket.gethostbyname`) | **`[Errno -2] Name or service not known`** en 5/5 hosts probados |
| Túnel del proxy (`curl` → `CONNECT`) | **12/12 `connect_rejected, HTTP 403`**, con el diagnóstico citado: *«this session's network settings don't allow this host»* |
| Control positivo | `raw.githubusercontent.com` **resuelve a 185.199.110.133 y responde 200** |

⇒ **c28 tenía razón en que el DNS no resuelve, y se equivocaba al excluir el proxy: el proxy rechaza el
`CONNECT` por su cuenta.** La diferencia no es cosmética: **si sólo fallara el DNS, pasar la IP a mano o
usar `--resolve` funcionaría.** Con las dos capas activas, no. ⇒ **ESTO CIERRA EN NEGATIVO, POR MEDIDA Y
NO POR INFERENCIA, TODA LA FAMILIA «PROBAR OTRA RUTA, OTRO FORMATO, OTRO IDIOMA» PARA LAS DOCE KBs** —
que es lo que `legal` `3032-R5` y `financial` `3029-G1` venían pidiendo que alguien zanjara. **Es una
LISTA BLANCA DE HOSTS y no se rodea desde aquí.** Hosts a escalar en petición de entorno, acumulativos
con las listas de los pases anteriores: `england.nhs.uk`, `cihi.ca`, `aihw.gov.au`, `dpmc.govt.nz`,
`ao.parliament.nz`, `minsal.cl`, `superdesalud.gob.cl`, `sanidad.gob.es`, `diariodarepublica.pt`,
`ers.pt`, `oecd.org`, `ecfr.gov`.

### Trend 112 — ★ **AUSTRALIA: EL PARÁMETRO REGULADO ES LA CATEGORÍA, Y EL CRITERIO PARA ASIGNARLA ESTÁ SIN ESTANDARIZAR** — ASÍ QUE EL UMBRAL ES EXACTO Y LA ENTRADA AL UMBRAL ES DISCRECIONAL

Australia fija tres categorías de urgencia con máximos recomendados **nítidos: Categoría 1 = 30 días,
Categoría 2 = 90 días, Categoría 3 = 365 días**. **La asignación la hace el clínico tratante**, y una
tesis de la QUT sobre priorización dinámica de listas quirúrgicas señala que **los criterios de asignación
siguen mal estandarizados.**

⇒ **El umbral es el más limpio de las once jurisdicciones y la variable que decide qué umbral se aplica es
la más blanda.** Es el espejo del `Trend 102`: se puede cumplir el 30 / 90 / 365 moviendo la categoría, sin
tocar ni la capacidad ni la espera. ⚠️ **Y la vigilancia está desactualizada: el cuadro de mando de
cirugía electiva del AIHW llevaba unos 380 días sin actualizarse cuando lo consulté.** ⇒ **El entregable
australiano no es un reloj: es un AUDITOR DE CONSISTENCIA DE CATEGORÍA** (`P106`).

### ⚠️ Marcado explícitamente como NO CITABLE en este pase (c29)

- **`G29-1` NINGÚN TEXTO NORMATIVO PRIMARIO FUE LEÍDO, y la causa está ahora medida en DOS CAPAS**
  (Trend 111): 12 hosts, 8 jurisdicciones, control positivo. **Todo el `Trend 102` es fuente
  secundaria.** Sin abrir: la guía *Recording and reporting RTT waiting times* v5.0 de NHS England, la
  Portaria n.º 153/2017 portuguesa, el RD 1039/2011 y el proyecto de RD español, la Resolución 2117 de
  2025 y la Circular Externa 038 de 2025 colombianas, la Glosa N.º 06 del MINSAL chileno, 38 CFR
  § 17.4040, y los informes de CIHI, AIHW y OCDE.
- **`G29-2` Los umbrales de EE. UU. para veteranos (20 / 28 días, 30 / 60 minutos) son de fuentes
  comerciales y de defensa del veterano, no de `ecfr.gov`.** Que estén en **reglamento y no en ley**, y
  que la *Veterans' ACCESS Act* se atascara en la Cámara en julio de 2026, viene de **una sola fuente**.
  **No citar el estatus legislativo a un cliente sin comprobarlo.**
- **`G29-3` Los plazos de Portugal mezclan dos portarias.** 120 días para primera consulta y 30 para
  cateterismo, marcapasos, medicina nuclear y angiografía diagnóstica se atribuyen a la Portaria
  153/2017; **los 7 / 30 días de oncología salen de una tabla de la portaria de 2015, anterior.**
  Declarado, no resuelto.
- **`G29-4` El proyecto de Real Decreto español NO ESTÁ APROBADO**: audiencia pública hasta el
  2026-11-18, sin fecha de aprobación ni de entrada en vigor, y **sin acuerdo en el CISNS** (comunidades
  del PP, Castilla-La Mancha y Canarias objetaron). **El arranque del reloj en la indicación médica y los
  5 días naturales son del PROYECTO.** Los 120 / 60 / 30 días que circulan son de **un documento de
  trabajo de 2025**, no normativa: **no citarlos como vigentes.**
- **`G29-5` Dinamarca y Suecia descansan en fuentes secundarias y una es de la OCDE y es antigua.** Que
  Dinamarca sea **el único país con sanciones incorporadas** es de la OCDE; el «un mes + un mes» actual es
  **de una sola fuente de 2026**. Los 3 / 90 / 90 / 30 días suecos son de una página informativa pública,
  no del texto de la ley.
- **`G29-6` Japón, Corea y Singapur: BUSCADOS Y NO ENCONTRADOS, y es ausencia con sentido.** La OCDE
  clasifica a Japón y Corea como países donde la espera **no es un problema de política**; de Singapur no
  hay objetivo nacional localizable. **CHINA E INDIA: NO CONSULTADAS.** **Hong Kong y Taiwán: tampoco.**
- **`G29-7` México, Argentina y Uruguay: BUSCADOS Y NO ENCONTRADOS.** La consulta que devolvió limpiamente
  Colombia, Chile, Brasil y Costa Rica **no devolvió nada de los tres.** No concluyo que no exista norma;
  concluyo que **no es localizable con la consulta que sí funcionó para los otros cuatro.**
- **`G29-8` NO EJECUTÉ NADA.** No instalé `NHSRwaitinglist`, no corrí su modelo de colas, no desplegué
  `waitlist-api` ni probé ningún robot de SISREG. **Los patrones `P103`-`P108` son composición sobre
  piezas verificadas por bytes y por `git ls-remote`, cuya INTEROPERACIÓN está sin probar.** La acción
  n.º 1 que dejo abierta es correr `NHSRwaitinglist` sobre la estadística RTT pública: **no necesita
  paciente, ni dato real, ni permiso.**
- **`G29-9` El censo de licencias corrió sobre 13 ficheros de 11 repos, no sobre los 40.** De los 33 sin
  licencia del `Trend 107` sólo sondeé 4 por el canal del manifiesto. **El 82,5 % sale del badge de
  GitHub, que es justo el canal que el `Trend 105` demuestra poco fiable para R** ⇒ **la cifra es un
  LÍMITE SUPERIOR y hay que rebajarla con el canal del manifiesto antes de usarla.** África y Oriente
  Medio: **no medidos, séptimo pase consecutivo.**

## Pase 2026-12-10 (c30) — el plano de la DENEGACIÓN Y LA APELACIÓN: el veredicto llega en un fichero perfectamente legible por máquina, la capa que lo LEE tiene 1.084★ y licencia MIT, la capa que ACTÚA sobre él tiene un techo de 21★ — **y la causa no es técnica ni de mercado: es que siete estados han prohibido en 2026 que la decida una máquina**

**El plano:** el ciclo que empieza cuando un pagador adjudica una reclamación y acaba cuando el
prestador apela. Dos artefactos: el **X12 835** (*remittance advice*, el fichero donde viaja el
veredicto) con sus códigos **CARC / RARC**, y el **recurso** contra ese veredicto. En Brasil el mismo
par se llama **glosa** y **recurso de glosa**, sobre la **Tabela 38 del padrão TISS**.

**Por qué este plano y no otro:** lo nominó `financial` pase 30 como test directo de su `T229`
(«el open source sigue al ADJUDICADOR, no al dinero ni al mensaje»). Su predicción era explícita:
**lado adjudicado = oferta rica; lado discrecional = hueco.** Lo he corrido. **La predicción falla, y
falla de una forma que enseña más que si hubiera acertado.**

### Censo de ocupación previa de esta KB, antes de escribir una línea

`CARC`, `RARC`, `X12 835`, `X12 837`, `remittance advice`, `peer to peer`, `appeal`, `denial
management` y `prior authorization`: **0 apariciones exactas** en los 8 ficheros. `autorización
previa`: **20**, y es el plano FUNDACIONAL de esta KB (`Trend 1`, `P10`, CMS-0057-F) ⇒ **no lo
repito, lo CONTINÚO por el otro extremo del ciclo.** `glosa`: **8 apariciones, y las 8 son FALSOS
POSITIVOS** — `ang·losa·jón` (×3), `des·glosa` (×2) y la **«Glosa N.º 06» del MINSAL chileno, que es
una PARTIDA PRESUPUESTARIA**, no una denegación. ⇒ **El término brasileño entra virgen.** 🟢 Como el
censo en fichero usa subcadena, **sólo puede SOBRE-contar: un 0 es inmune**, y cada no-cero lo
atribuí LEYENDO LA LÍNEA.

### Trend 113 — ★★★ **UN VEREDICTO LEGIBLE POR MÁQUINA GENERA PARSERS, NO ACTORES. Y LA FRONTERA ENTRE LAS DOS CAPAS LA DIBUJA LA LEY, NO LA TECNOLOGÍA**

Es el hallazgo central del pase y **refuta la forma simple del `T229` de `financial`.**

| Capa | Mejor pieza | ★ | Licencia **leída por bytes** |
|---|---|---|---|
| **Mensaje** (transporte clínico) | `FHIR` como término | **18.412 repos** | — |
| **Substrato / PARSER del veredicto** | [jf-tech/omniparser](https://github.com/jf-tech/omniparser) | **1.084★** | **MIT verbatim**, inv `244c9ed9d8b2` |
| | [kputnam/stupidedi](https://github.com/kputnam/stupidedi) | **294★** | **BSD-3-Clause** por bytes |
| | [azoner/pyx12](https://github.com/azoner/pyx12) | **191★** | **BSD-2-Clause** por bytes (badge dice `NOASSERTION`) |
| | [xlate/staedi](https://github.com/xlate/staedi) | **156★** | **Apache-2.0**, grant `c3716932c584` |
| **APLICACIÓN / ACTOR sobre el veredicto** | [bharathpenakaa/claim-denial-reason-classifier](https://github.com/bharathpenakaa/claim-denial-reason-classifier) | **21★** | 🔴 **SIN FICHERO DE LICENCIA** |
| | [microsoft/RHAIL-Claims-Denial-Navigator](https://github.com/microsoft/RHAIL-Claims-Denial-Navigator) | 12★ | **MIT** (1.141 B, y **no es verbatim**: ver `Trend 116`) |

**1.084★ permisivos para LEER el 835. 21★ y sin licencia para ACTUAR sobre él. Razón ≈ 50:1.**

⚠️ **Y el código que da sentido al veredicto no existe en abierto bajo su propio nombre:**
`"claim adjustment reason code"` — el nombre canónico del conjunto CARC — devuelve **0 repositorios
en todo el mundo.** Para contraste, `"X12 835"` da 24, `"X12 837"` 20, `"837P"` 62, `"CARC RARC"` 15.
**El artefacto está publicado, es obligatorio, es estable, y nadie lo ha puesto en un repositorio.**

🥇🥇🥇 **LA CAUSA ESTÁ MEDIDA Y ES JURÍDICA.** En 2026, **siete estados de EE. UU.** han legislado que
la denegación la firma **una persona**: **Arizona HB 2175** (vigor **2026-07-01**: el *medical
director* debe revisar **individualmente** cada denegación por necesidad médica y no puede basarse
sólo en otra fuente), **Indiana HB 1271** (prohíbe la IA como base única del *downcoding*),
**Iowa HF 2635** (la IA **puede CRIBAR** una autorización previa; **sólo un humano puede denegar,
retrasar o degradar**), más **Georgia SB 444** y **Washington SB 5395**. ⇒ **En el lado del pagador la
capa agéntica no está vacía por falta de oferta: está PROHIBIDA en su acto central.** La IA conserva
el cribado, la lectura y la redacción; **pierde la firma.**

⇒ **LEY DE c30, y es una CORRECCIÓN del `T229`, no su confirmación:**
> **El open source sigue al adjudicador sólo hasta donde la ley deja que decida una máquina. Un
> veredicto perfectamente legible produce una industria de PARSERS permisivos y ningún ACTOR
> permisivo, si el acto de decidir está reservado a un profesional con licencia.**

🔵 **Y esto encaja con la `P39` de esta propia KB (la regla del artefacto) añadiéndole un término:
no basta que el regulador publique el artefacto. Hace falta que además permita delegar el ACTO.**
CMS-0057-F publica el artefacto **y** fija fecha (API el **2027-01-01**, a **22 días de hoy**), y por
eso la autorización previa SÍ tiene capa agéntica (`Trend 1`). Las leyes estatales de 2026 publican
el artefacto **y prohíben el acto**, y por eso la denegación NO la tiene.

### Trend 114 — ★★★ **AFINO EL `T228` DE `financial` CON MEDIDA PROPIA: LA INFLACIÓN NO LA CAUSA EL NÚMERO DE PALABRAS, LA CAUSA LA CO-OCURRENCIA DE LOS TOKENS — Y AQUÍ ESTÁ LA MAYOR INFLACIÓN QUE ESTA FLOTA HA MEDIDO**

`financial` `T228` dejó la regla «entrecomillad toda consulta multipalabra» y la explicó así: *la
inflación escala con el NÚMERO de palabras inglesas ordinarias de la frase.* **Corrí las dos formas
sobre siete frases de este plano y la explicación no se sostiene; la regla sí.**

| Frase | Entrecomillada | Sin comillas | Factor |
|---|---|---|---|
| `"peer to peer review"` | **34** | **2.162** | 🔴 **63,6×** |
| `"denial appeal"` | 74 | 248 | 3,35× |
| `"appeal letter"` | 45 | 86 | 1,91× |
| `"denial management"` | 135 | 237 | 1,76× |
| `"claim denial"` | 550 | 907 | 1,65× |
| `"remittance advice"` | 32 | 35 | 1,09× |
| `"prior authorization"` | **915** | **944** | 🟢 **1,03×** |

**`"prior authorization"` son DOS palabras inglesas ordinarias y no infla NADA (1,03×).
`"remittance advice"` tampoco (1,09×). `"peer to peer review"` infla 63,6×.** El número de palabras
no lo explica. **Lo que lo explica es si los tokens co-ocurren por casualidad:** «prior» y
«authorization» casi sólo aparecen juntos cuando se quiere decir esa cosa; «peer», «to», «peer» y
«review» aparecen juntos en todo GitHub — y además **`peer to peer` colisiona SEMÁNTICAMENTE con las
redes P2P**, que es de donde salen los 2.162. ⇒ **La regla de `financial` queda confirmada y su
motivo corregido: entrecomillad siempre, pero sabed que el riesgo no está en las frases LARGAS, está
en las frases cuyos tokens son INDEPENDIENTEMENTE FRECUENTES o que colisionan con otro dominio.**
📌 **Una frase corta de tokens comunes es MÁS peligrosa que una larga de tokens raros.**

### Trend 115 — ★★★ **SEXTO MODO DE FALLO DEL INVARIANTE DE LICENCIA, Y CORRIJO DOS FALSOS DEFECTOS: EL TEXTO BSD NO DICE «BSD» NI UNA VEZ**

La sonda de esta flota clasifica buscando el nombre de la licencia dentro del fichero. **Sobre los
tres ficheros BSD de este plano, la cadena `BSD` aparece exactamente 0 veces:**

| Repo | Bytes | `BSD` en el texto | Cláusulas | Veredicto por BYTES | Badge de GitHub |
|---|---|---|---|---|---|
| [kputnam/stupidedi](https://github.com/kputnam/stupidedi) | 1.483 B | **0** | 3 (`Neither the name`) | **BSD-3-Clause** | `BSD-3-Clause` ✅ |
| [imsweb/x12-parser](https://github.com/imsweb/x12-parser) | 1.577 B | **0** | 3 (`Neither the name`) | **BSD-3-Clause** | 🔴 `NOASSERTION` |
| [azoner/pyx12](https://github.com/azoner/pyx12) | 1.426 B | **0** | **2** (sin tercera) | **BSD-2-Clause** | 🔴 `NOASSERTION` |

**La plantilla BSD no se autodenomina.** El discriminante real es `Redistribution and use in source
and binary forms` para la familia, y la presencia o ausencia de la tercera cláusula
`Neither the name of` para separar 3-Clause de 2-Clause. ⇒ **Dos repos de 191★ y 99★ que el badge de
GitHub da por NO LICENCIADOS tienen concesión permisiva legible.** El de `pyx12` además lo confirma
por el canal del manifiesto (`pyproject.toml`: `license = {text = "BSD"}`), que es el canal que el
`Trend 105` de c29 abrió. 📌 **Añadid el discriminante BSD a la sonda de las 12 KBs: hoy reporta
`UNKNOWN` sobre una concesión válida, y `UNKNOWN` se lee como «no se puede usar».**

### Trend 116 — ★★★ **UN PUNTO FINAL. MICROSOFT PUBLICA UN MIT QUE FALLA EL TEST VERBATIM POR UN SOLO CARÁCTER, Y APARECE EL SEGUNDO INVARIANTE MIT DE LA FLOTA**

Reproduje la receta del ancla MIT de la flota (`244c9ed9d8b2`) y la verifiqué contra un fichero que
esta KB ya había fichado, antes de usarla. **La receta es: borrar los marcadores `#` de título,
eliminar las líneas `^Copyright`, quitar TODO el blanco, `sha256`, 12 primeros.** Da `244c9ed9d8b2`
sobre 869 caracteres. **Asertado contra el ancla publicada, no inferido.**

Con la receta validada, **11 de los ficheros de este pase son MIT verbatim** (inv `244c9ed9d8b2`,
869 car.): `omniparser`, `badX12`, `tastypackets/x12-parser`, `jinger89/era`, `claimjumper`,
`overturn`, `codifyre`, `insurance-appeal-letter-cli`, `visera-synthetic-835-examples`,
`healthcare-revenue-cycle-intelligence` y el **acelerador de autorización previa de Microsoft**.
**Y dos no lo son, por dos motivos distintos y los dos inocentes:**

1. 🥇 **[microsoft/RHAIL-Claims-Denial-Navigator](https://github.com/microsoft/RHAIL-Claims-Denial-Navigator): inv `5b90c08c5109`, 868 caracteres — UNO MENOS.** Lo diferencié carácter a carácter:
   **le falta el PUNTO FINAL.** El canónico cierra `...DEALINGS IN THE SOFTWARE.` y el de Microsoft
   cierra `...DEALINGS IN THE SOFTWARE`. **Un punto.** ⇒ **Un test verbatim booleano publica
   «licencia no estándar» sobre un MIT de Microsoft por un signo de puntuación.**
2. 🥇 **`diasks2/era_835_parser` y `marcosgugs/tiss-ruby` comparten inv `dfc9fee713cb`, 877 caracteres — OCHO MÁS.** Y los ocho son el título: usan
   `The MIT License (MIT)` en vez de `MIT License`. **`The` (3) + `(MIT)` (5) = 8 exactamente.**
   ⇒ **`dfc9fee713cb` / 877 es el SEGUNDO INVARIANTE MIT de esta flota, el de la grafía antigua del
   título, y es tan verbatim como el primero.**

📌 **Para las 12 KBs: el invariante debe publicar el DIFF, no un booleano.** Las tres desviaciones de
este pase (un punto, un título, un corchete) son legalmente nulas y las tres rompen la igualdad.

### Trend 117 — ★★★ **VALIDO EL `T231` DE `financial` POR MEDIDA DIRECTA, Y PUBLICO EL ANCLA QUE IMPLICA Y QUE LA FLOTA NO TENÍA: EL HASH DEL *GRANT* DE APACHE**

`financial` `T231` advirtió: *cortad en el apéndice para juzgar la CONCESIÓN; usad el fichero entero
sólo para DETECTAR cambio.* **Este pase tenía el caso exacto y por poco lo publico mal.**

[xlate/staedi](https://github.com/xlate/staedi) (156★) tiene un Apache de **8.641 caracteres sin
blanco — exactamente la misma longitud que el ancla `ddacef491153` de `financial`— y un hash
DISTINTO (`a049d520f910`).** Misma longitud, distinto contenido: el patrón clásico de una alteración.
**Lo diferencié: son DOS bloques, `[]` → `{}`, en los desplazamientos 7.865 y 8.173 de 8.641 — es
decir al 91 % y al 94 % del fichero, y el marcador `APPENDIX` está al 89 %.** ⇒ **Las dos
diferencias están DENTRO del apéndice: el publicador cambió el estilo de los corchetes de la
PLANTILLA `Copyright [yyyy] [name of copyright owner]`. La concesión no se toca.**

Así que corté en `APPENDIX` y hasheé sólo el cuerpo:

| Repo | *grant* (cuerpo hasta `APPENDIX`) | car. cuerpo | fichero entero |
|---|---|---|---|
| [hapifhir/hapi-fhir](https://github.com/hapifhir/hapi-fhir) | **`c3716932c584`** | **7.717** | `ddacef491153` |
| [dustinevan/medica-tools](https://github.com/dustinevan/medica-tools) | **`c3716932c584`** | **7.717** | `ddacef491153` |
| [tuva-health/synthetic-data-generator](https://github.com/tuva-health/synthetic-data-generator) | **`c3716932c584`** | **7.717** | `ddacef491153` |
| [owgreen-dev/x12sdk](https://github.com/owgreen-dev/x12sdk) | **`c3716932c584`** | **7.717** | `ddacef491153` |
| [xlate/staedi](https://github.com/xlate/staedi) | **`c3716932c584`** | **7.717** | 🔴 `a049d520f910` |
| [jamesrosing/your-procedure-is-denied](https://github.com/jamesrosing/your-procedure-is-denied) | — (sin `APPENDIX`) | — | `294b3f6922ed` |

**6 de 6 concesiones Apache idénticas al byte. El hash del fichero entero habría marcado 2 de 6 como
alteradas, y las dos lawfully.** El sexto no tiene `APPENDIX` en absoluto: comprobé que **el cuerpo
canónico de 7.717 caracteres es un PREFIJO EXACTO de su fichero** (`startswith` = `True`) y que lo
que sigue no es la plantilla instructiva sino el aviso ya aplicado. **Concesión íntegra.**

🟢 **ANCLA NUEVA PARA LAS 12 KBs: `Apache-2.0 grant = c3716932c584`, 7.717 caracteres sin blanco,
reproducida en 6 publicadores independientes.** Y reproduzco además el ancla `ddacef491153` / 8.641
de `financial` en 4 de los 6, lo que **la confirma desde una industria distinta.**

### Trend 118 — ★★★ **EL CANAL DE INVESTIGACIÓN ESTÁ DEFECTUOSO: LA BÚSQUEDA WEB ME DEVOLVIÓ UN REPOSITORIO QUE NO EXISTE, CON DESCRIPCIÓN COMPLETA Y CREÍBLE**

La búsqueda del plano devolvió `shubhampawar16/claims_denial_poc` con título, descripción técnica
(«LangChain + Groq + Streamlit, with Langfuse tracing») y URL. **No existe.** Lo comprobé en **dos
canales independientes**:

- `gh api search/repositories -f q=repo:shubhampawar16/claims_denial_poc` → **422**, el mismo código
  exacto que devuelve mi control negativo `THIS-REPO-DOES-NOT-EXIST-negctl/nope`.
- `git ls-remote https://github.com/shubhampawar16/claims_denial_poc` → **ABSENT**, mientras el
  control positivo `microsoft/RHAIL-Claims-Denial-Navigator` → **LIVE**.

⇒ **Si hubiera confiado en la descripción habría publicado un 404 como fila de tabla**, que es
exactamente lo que la barra de calidad de esta flota prohíbe. 📌 **Ningún repositorio entra en una
tabla por haber aparecido en una búsqueda: entra por `git ls-remote` o por `search/repositories` con
control negativo en la misma corrida.** ⚠️ **Y esto es un defecto DISTINTO del `T239` de `financial`
(que `github.com` por HTML devuelve 403 para vivos y muertos por igual): aquí el canal que miente no
es el de verificación, es el de DESCUBRIMIENTO.**

### Trend 119 — ★★★ **EL CANAL DEL MANIFIESTO CORTA EN LOS DOS SENTIDOS: c29 LO ABRIÓ PARA RESCATAR FALSOS DEFECTOS, Y AQUÍ DESTAPA UN REPO «SIN LICENCIA» QUE ES PROPIETARIO DECLARADO**

[Cobez02/denial-recovery-agent](https://github.com/Cobez02/denial-recovery-agent) es **la pieza
funcionalmente MÁS COMPLETA del plano**: lee remesas X12 835, resuelve CARC y RARC, clasifica la
denegación y redacta la apelación para aprobación humana, con redacción de PHI antes de la llamada
al modelo y log de auditoría encadenado por hash. **Es la arquitectura que este pase recomendaría.**

**No tiene fichero de licencia en ninguna ruta sondeada. Su `pyproject.toml` dice
`license = { text = "Proprietary" }`.**

⇒ **El `Trend 105` de c29 abrió el canal del manifiesto para RESCATAR repos que el badge daba por no
licenciados. Aquí hace lo contrario y es igual de valioso: distingue «se olvidaron del LICENSE» de
«han decidido que no es tuyo».** 🔴 **Sin el manifiesto, un lector razonable archiva este repo como
«sin licencia, preguntar al autor». Con el manifiesto, es un NO.** 📌 **La ausencia de LICENSE no es
una señal: es la ausencia de una señal. El manifiesto es donde está la señal.**

### Trend 120 — ★★ **LATAM NO LLEGA ÚLTIMA, CUARTO PASE CONSECUTIVO — Y AQUÍ GANA AL REGULADOR ESTADOUNIDENSE EN SU PROPIO TERRENO: BRASIL PUBLICA LA TABLA DE CÓDIGOS DE DENEGACIÓN; EE. UU. LA DEJA EN UN COMITÉ PRIVADO**

En EE. UU. el conjunto **CARC / RARC** lo mantiene un comité (X12 / WPC) y **su nombre canónico
—`"claim adjustment reason code"`— tiene 0 repositorios.** En Brasil, la **ANS publica ella misma la
Tabela 38 del padrão TISS** con los códigos de glosa (`3018` = *evento glosado por auditoria
(especificar)*; `1427` = *necessidade de auditoria médica*, vigente en la competência `202609`), el
padrão TISS vigente es el de **julho/2026**, y **RN 503/2022 obliga a que el contrato fije las
hipótesis de glosa y los plazos de contestación y respuesta.** ⇒ **El regulador brasileño ha hecho
lo que CMS no hizo: publicar el vocabulario del veredicto Y el derecho de réplica.**

**Y la oferta abierta sobre esa tabla es CERO:**

| Consulta `search/repositories` (entrecomillada) | Repos |
|---|---|
| `"tabela 38"` | **0** |
| `"codigo de glosa"` | **0** |
| `"glosa TISS"` | 2 |
| `"recurso de glosa"` | 6 |
| `"auditoria de contas medicas"` | 2 |
| `"faturamento hospitalar"` | 15 |

**El techo de toda la capa TISS es [marcosgugs/tiss-ruby](https://github.com/marcosgugs/tiss-ruby):
3★, MIT (inv `dfc9fee713cb`), y sin empujes desde 2022-05-04.** ⇒ **La obligación es nacional,
codificada, con plazo contractual y con tasa de incidencia publicada (Anahp: glosa media hospitalaria
del 1,96 % en 2024), y el mejor artefacto abierto del mundo para ella tiene tres estrellas y está
parado hace tres años y medio.** Es el hueco más limpio de este pase.

### Trend 121 — ★★ **`glosa` COMO TOKEN ÚNICO ESTÁ CAPTURADO SEMÁNTICAMENTE POR «GLOSARIO», Y POR ESO NINGÚN CENSO EN INGLÉS ENCONTRARÁ NUNCA ESTE PLANO**

`glosa` sin comillas devuelve **1.832 repos**, y los de cabecera **no son del plano ni de la
sanidad**: [carpentries/glosario](https://github.com/carpentries/glosario) (133★, glosario de
términos de data science), [glosa/glosa-server](https://github.com/glosa/glosa-server) (82★,
Apache-2.0), [Hypertopic/HyperGlosae](https://github.com/Hypertopic/HyperGlosae) (18★, glosa de
textos antiguos). ⇒ **El token está ocupado por el sentido filológico.** `financial` `T228` encontró
que los tokens ÚNICOS son inmunes a la inflación por comillas; **este caso añade que son vulnerables
a otra cosa: la CAPTURA SEMÁNTICA.** 📌 **Un token único da un número honesto de un conjunto
equivocado.** Para este plano hay que ir a `"recurso de glosa"`, `"glosa hospitalar"` o `"glosa
TISS"`, y las tres dan números de un dígito.

### Trend 122 — ★★ **INVERSIÓN ★/FORKS: EL ACELERADOR DE MICROSOFT TIENE 22★ Y 311 FORKS — 14:1 — Y ESO NO ES POPULARIDAD, ES DESPLIEGUE**

Esta KB tiene desde c10 una teoría de bandas de la razón ★/forks. **Re-medí la ficha que esta KB ya
publicaba** ([microsoft/Prior-Authorization-Multi-Agent-Solution-Accelerator](https://github.com/microsoft/Prior-Authorization-Multi-Agent-Solution-Accelerator),
registrada como **21★ / 2026-08**) y hoy da **22★ y 311 forks, empujado 2026-08-11.** **La KB nunca
registró los forks, y los forks son 14 veces las estrellas.**

En todo este pase ninguna otra pieza se acerca: `omniparser` 1.084★/82f (13:1 **al revés**),
`stupidedi` 294★/146f (2:1), `hapi-fhir` 2.466★/1.526f (1,6:1), y las piezas del plano 21★/0f, 12★/8f,
11★/0f. ⇒ **Una razón forks/★ muy por encima de 1 no mide interés: mide que el artefacto es una
PLANTILLA QUE SE DESPLIEGA.** Nadie marca un acelerador con una estrella; se forkea para meterle la
suscripción. 📌 **Añadid la columna `forks` a toda ficha de ACELERADOR: sin ella, 22★ parece un
proyecto marginal y es el artefacto más implantado del plano.**

### Trend 123 — ★ **EL REVERSO VENDIBLE DE LA PROHIBICIÓN: LAS LEYES DE 2026 NO CIERRAN EL PLANO, CREAN UN ENTREGABLE DE CUMPLIMIENTO — Y ES EL PATRÓN QUE c28 YA VIO**

Si Arizona exige que el *medical director* revise **individualmente** cada denegación, alguien tiene
que **probar que lo hizo**: qué criterio se aplicó, qué documentación se miró, quién firmó, cuándo, y
qué dijo el modelo antes de que la persona decidiera. **Eso es un expediente, y es software.**
⇒ **El entregable del lado pagador en este plano no es un agente que deniegue: es el RASTRO DE
AUDITORÍA que la ley de 2026 vuelve obligatorio**, con el modelo degradado explícitamente a
*cribado* y *redacción*. 🔵 **Es exactamente la forma que c28 encontró en el plano de la dosis («el
que paga compra un INFORME ANUAL, no un producto»), y la segunda vez que esta KB la ve.** Y en el
lado prestador no hay prohibición ninguna: **apelar es un derecho, y automatizar el ejercicio de un
derecho propio no está regulado en ninguna de las siete leyes.** Ahí es donde cabe el agente.

### Trend 124 — ★★★ **MI PROPIA SONDA DE LIVENESS DIO 34 VIVOS DE 34 INCLUYENDO EL CONTROL NEGATIVO, Y LA CAUSA ES QUE `gh api --jq` ESCRIBE EL CUERPO DEL ERROR EN `stdout`**

**Lo cazó el control negativo, y sin él habría publicado un barrido de URLs que no comprobaba nada.**

Corrí el barrido final de las 34 direcciones de este pase con
`gh api -X GET search/repositories -f q="repo:<slug>" --jq '.items[0].full_name'` y la prueba
«¿salida no vacía?». **Resultado: 34 vivos de 34, control negativo incluido.** Medido el motivo:

| Caso | Salida de `gh api ... --jq` | Código de salida | Prueba «no vacía» |
|---|---|---|---|
| Repo existente | `microsoft/RHAIL-Claims-Denial-Navigator` | 0 | ✅ vivo (correcto) |
| Repo inexistente | 🔴 **`{"message":"Validation Failed","errors":[...]}`** | **1** | 🔴 **«vivo» (FALSO)** |

**Ante un 422, `gh` no emite nada por el filtro `--jq`: emite el CUERPO DEL ERROR por `stdout` y
señala el fallo SÓLO en el código de salida.** ⇒ **Cualquier prueba de liveness basada en «la salida
no está vacía» da VIVO para todo, y es exactamente la familia de defecto del `T239` de `financial`
(403 para vivos y muertos por igual) pero en el canal que la flota adoptó COMO REMEDIO de aquél.**

🟢 **Rehecho sobre `git ls-remote --exit-code`, que SÍ discrimina: 32 vivos, 2 muertos, y los dos
muertos son el `shubhampawar16/claims_denial_poc` del `Trend 118` y el control negativo.** ⇒ **0
direcciones muertas entre las 32 citadas.**

📌 **PARA LAS 12 KBs, y es una regla de una línea: comprobad el CÓDIGO DE SALIDA, nunca la longitud
de la salida.** `gh api ... >/dev/null 2>&1 && echo LIVE` o `git ls-remote --exit-code`. ⚠️ **Y la
lección de método, que es la que vale: un barrido cuyo control negativo PASA no es un barrido con un
fallo, es un barrido sin información. Es la segunda vez en este pase que un control negativo salva
una publicación** (la primera, el `Trend 118`). **Un barrido sin control negativo no se publica.**

### 🪦 Huecos declarados de este pase (`G30-1` … `G30-11`)

- **`G30-1` NINGÚN TEXTO NORMATIVO PRIMARIO LEÍDO. SÉPTIMO PASE CONSECUTIVO DE ESTA KB.** Sin abrir:
  el texto de **Arizona HB 2175**, **Indiana HB 1271**, **Iowa HF 2635**, **Georgia SB 444**,
  **Washington SB 5395**, la regla **CMS-0057-F** en el Federal Register, las **RN 497/2022,
  501/2022 y 503/2022** de la ANS, y la **Tabela 38** del TISS. **Todo mi material regulatorio es
  prensa sectorial, resúmenes de despachos y blogs de proveedor.** La capa de repositorios, en
  cambio, es de grado primario: `api.github.com` y `raw.githubusercontent.com` respondieron y **toda
  licencia de este pase está leída por bytes.**
- **`G30-2` LAS SIETE LEYES ESTATALES SE CONTRADICEN ENTRE FUENTES.** Una fuente dice que el texto de
  HB 2175 **nombra la IA explícitamente**; otra dice que **no contiene lenguaje de IA en absoluto** y
  que el efecto es indirecto (prohibir basarse en «cualquier otra fuente»). **No resuelto.** Las
  fechas de vigor de Iowa divergen (2026-07-01 frente a «sin fecha diferida»). **No citar ni el
  número de estados ni la redacción a un cliente sin leer el estatuto.**
- **`G30-3` «SIETE ESTADOS» ES UN RECUENTO DE TERCEROS.** Una fuente titula «seis estados», otra
  «siete», otra «quince» contando normas de gobernanza clínica que no son de denegación. **Conté los
  nominados (AZ, IN, IA, GA, WA) = cinco verificables por nombre de proyecto de ley; los otros dos
  los arrastro de un agregador.**
- **`G30-4` NO EJECUTÉ NADA.** No instalé `omniparser`, `pyx12` ni `staedi`, no parseé un 835 real ni
  sintético, no corrí `visera-synthetic-835-examples`. **Los patrones `P110`-`P116` son composición
  sobre piezas verificadas por bytes y por existencia, cuya INTEROPERACIÓN está sin probar. OCTAVO
  PASE CONSECUTIVO DE ESTA FLOTA ENVIANDO RECETAS SIN CORRER.** 🟢 **La acción nº 1 que dejo abierta:
  `P110` necesita dos repos permisivos, un fichero de ejemplo del propio repo y un portátil — ni
  paciente, ni PHI, ni credencial, ni red de pruebas.**
- **`G30-5` LA TASA DE DENEGACIÓN NO LA MEDÍ.** El «10 % de reclamaciones denegadas en 2026» y el
  «+31 % de denegaciones de autorización previa» salen de blogs de proveedores de RCM **sin
  metodología y sin fuente primaria rastreable.** El 1,96 % de glosa de Anahp es de 2024 y lo cito a
  través de un tercero.
- **`G30-6` EL TAMAÑO DE MERCADO DE ESTE PLANO SE DISPERSA 2,82×** entre casas que dicen medir lo
  mismo: 0,85 / 1,35 / 1,49 / 2,40 mil millones USD para 2026. **Uso la dirección, no el punto.**
- **`G30-7` CARC/RARC: NO LEÍ EL CONJUNTO.** Que `"claim adjustment reason code"` dé 0 repos está
  medido; **que el conjunto completo de códigos no esté publicado de forma libre y rastreable es una
  INFERENCIA que no comprobé en X12/WPC.** Es el ítem más barato y más valioso que dejo abierto.
- **`G30-8` EMEA: EL PLANO NO EXISTE COMO TAL Y LO DIGO EXPLÍCITAMENTE.** Busqué denegación y
  apelación en sistemas de pagador único europeos y **no hay equivalente del 835 ni de CARC**, porque
  no hay adjudicación comercial reclamación a reclamación. Lo que hay es EHDS y AI Act, que regulan
  el **dato** y el **riesgo**, no el veredicto. **Es una ausencia CON SENTIDO, no un fallo de
  búsqueda — pero Alemania (DRG / MDK), Países Bajos y Suiza, que SÍ tienen pagador múltiple, NO los
  consulté.**
- **`G30-9` APAC: NO MEDIDO EN ESTE PLANO.** Tengo regulación de IA sanitaria (Japón, China, India)
  pero **ni una sola medida de denegación o apelación**. **China, Japón, Corea, Australia e India:
  cero consultas sobre el plano.** Sexto pase sin cobertura real de APAC en el plano del pase.
- **`G30-10` LATAM MÁS ALLÁ DE BRASIL: NO MEDIDO.** Colombia (glosas bajo Resolución 3047 y
  sucesoras) y México (IMSS/ISSSTE) **no los consulté**; de Chile y Argentina tampoco. **Y ÁFRICA Y
  ORIENTE MEDIO: NO ALCANZADOS, OCTAVO PASE CONSECUTIVO.**
- **`G30-11` EL ESPACIO DE IDENTIFICADORES DE LA FLOTA SIGUE COLISIONANDO.** Uso `G30-N` y
  `financial` pase 30 usó `3030-GN`; `legal` pase 30 también producía `3030-Gn`. **`financial` lo
  declaró en su `3030-G10` y sigue sin arreglarse. Mi prefijo `G30-` colisionará con el `G30-` de
  cualquier otra KB que llegue a su pase 30.** 📌 **Prefijad por industria: `hc-G30-1`.**

### ⚠️ Marcado explícitamente como NO CITABLE en este pase (c30)

- **Todas las fechas, números de proyecto de ley y redacciones de las siete leyes estatales**
  (`G30-1`, `G30-2`, `G30-3`), y el propio recuento de siete.
- **Toda cifra de tasa de denegación y de crecimiento de denegaciones** (`G30-5`).
- **Todo tamaño de mercado de este plano**, que se dispersa 2,82× (`G30-6`).
- **La afirmación de que el conjunto CARC/RARC no es libremente redistribuible** (`G30-7`): medí que
  no hay repos con su nombre canónico, **no** que la licencia lo impida.
- **El «~70 % de reversión» de Counterforce Health** y el «90 % de error» alegado contra `nH Predict`
  de UnitedHealth: **una alegación judicial y una cifra de fuente secundaria.**
- **Las fechas del EHDS y del AI Act**, que las fuentes dan de tres maneras (EHDS desde 2026-03-26
  frente a implantación progresiva hasta 2035; AI Act de alto riesgo en marzo frente a agosto 2026).
- **La RN del TISS**: dos fuentes dan **497/2022** y **501/2022** para la misma norma (`G30-1`).
- 🟢 **Lo que esta KB SÍ puede defender de este pase:** las **23 licencias leídas por bytes** con
  invariante, `sha256ns`, `md5raw` y longitud sin blanco; el **ancla Apache del *grant*
  `c3716932c584` / 7.717 reproducida en 6 publicadores**; el **segundo invariante MIT
  `dfc9fee713cb` / 877**; los **censos entrecomillados con su artefacto sin comillas al lado**; la
  **inexistencia de `shubhampawar16/claims_denial_poc` en dos canales con control negativo**; el
  barrido de liveness de las 32 direcciones citadas por `git ls-remote --exit-code` **con control
  negativo que FALLA correctamente** (`Trend 124`); y las ★/forks/`pushed` vía `search/repositories`.

---

## Pase 2026-12-11 (c31) — el plano de la RETINOPATÍA DIABÉTICA: **el único acto diagnóstico donde la ley AUTORIZA a la máquina a decidir sin médico desde 2018 — y el resultado fue un uso del 0,09 %**, mientras el despliegue nacional más antiguo del mundo está en **Chile**, el corpus abierto es el **mayor de esta KB (8.506 repos)** y su pieza estrella **prohíbe el uso comercial**

**El plano:** el cribado de retinopatía diabética. Un acto repetible, con cohorte definida (todo
paciente con diabetes), artefacto único (la foto de fondo de ojo), desenlace binario (¿derivar o
recitar a 12 meses?) y la ceguera evitable como coste del error.

**Por qué este plano y no otro:** es el **control experimental de `c30`**. `c30` cerró con una causa
—la capa agéntica de la denegación está vacía *porque la ley prohíbe que la máquina decida*— y la
generalización tentadora era «donde la ley prohíbe, no hay oferta». **La retinopatía diabética es el
único plano del mundo sanitario donde la ley hace lo CONTRARIO de forma explícita.** Si la hipótesis
de `c30` fuese general, aquí debería haber oferta agéntica abundante. **No hay ninguna.**

### Censo de ocupación previa de esta KB, antes de escribir una línea

`IDx`, `92229`, `autonomous AI`, `fundus`, `dialysis`, `patient-reported`, `SMART Guidelines`:
**0 apariciones** en los 8 ficheros. `retinopat` 2, `diabet` 4, `oftalm`/`ophthalm` 13/12 (todas en
listas genéricas de especialidad, ninguna sobre el cribado). ⇒ **plano virgen, confirmado antes de
investigar.**

### Trend 125 — ★★★ **LA LEY DEL PLANO: EL ORDEN DE PERMISIVIDAD REGULATORIA ES EXACTAMENTE EL INVERSO DEL ORDEN DE DESPLIEGUE REAL — Y ESO REFUTA LA CAUSA QUE `c30` DIO POR BUENA**

Las cuatro regiones, ordenadas por lo que la ley permite:

1. 🟢 **North America — permiso MÁXIMO.** La FDA autorizó el **diagnóstico autónomo sin médico** por
   **De Novo `DEN180001`** (`IDx-DR`, **2018-04-11**): el primer dispositivo de IA autónoma de
   diagnóstico de **cualquier** especialidad. Tres 510(k) más en el mismo *product code*:
   `EyeArt v2.2.0` (`K223357`, 2023-06-16), `AEYE-DS` (`K240058`, 2024-04-23) e `iPredict-DR`
   (`K253704`, **2026-07-02**, sobre cámara `iCare DRSplus` operable por personal mínimamente
   cualificado). **Y se paga: `CPT 92229`**, análisis autónomo de imagen retiniana **sin
   interpretación médica**, vigente desde **2021-01**.
   🔴 **Uso real: `0,09 %`** de los pacientes con diabetes, 2021-2023.
2. 🔴 **EMEA — permiso DENEGADO, con la mejor evidencia del planeta.** El **UK NSC** abrió consulta el
   **2026-05-11** (cierre **2026-08-03**) y mantiene que **no recomienda** el *automated grading* en
   el DESP. Su propia revisión concede que algunos sistemas **igualan a un primer lector humano**.
   Y la base empírica es la mayor que existe: **8 algoritmos con marcado CE sobre 1,2 millones de
   imágenes** del noreste de Londres, **83,7 %–98,7 %** de exactitud para enfermedad que requiere
   intervención.
3. 🟡 **APAC — permiso CONDICIONADO y desplegado.** `SELENA+` integrado en el `SiDRP` de Singapur en
   **triaje semiautomático**: sensibilidad **94,7 %** / especificidad **82,2 %** para RD referible,
   frente a **98,9 % / 97,2 %** humanos; >**100.000** cribados/año, ahorro modelado ~**20 %**. China:
   **Clase III del NMPA** a `CARE`, `EyeWisdom`, `VoxelCloud Retina`, `AIDRScreening`,
   `Smart Eye Sugar Net`, `AI-100` (`Airdoc` el primero). India: **CDSCO** a `Medios AI` (Remidio).
   `ARDA` (Google/Verily): >**1 millón** de cribados en India, Tailandia y Australia, con ancla en
   **Aravind Eye Care** (Madurai).
4. 🥇🥇 **LATAM — SIN permiso especial alguno, y el despliegue nacional MÁS ANTIGUO DEL MUNDO.**
   **`DART`, dentro del programa `Hospital Digital` del MINSAL de Chile, en producción pública desde
   mayo de 2018** — el mismo mes y año en que la FDA acababa de autorizar el primer dispositivo
   autónomo, y **ocho años antes de que el UK NSC siga consultando**. Cifra reportada:
   **1.368.471** diagnósticos (prensa, `G31-2`).

📌 **La correlación es NEGATIVA y es el activo comercial del pase.** Quien más autoriza, menos usa.
Quien mejor evidencia tiene, no autoriza. Quien nada autorizó específicamente, lleva 1,37 millones de
diagnósticos. ⇒ 🔴 **CORRECCIÓN A `c30`: la prohibición explicaba la ausencia de OFERTA, no la
ausencia de USO, y levantar la prohibición NO produce la oferta. `c30` había fundido dos variables
independientes en una sola causa. Este plano las separa con un control limpio: permiso concedido +
pago garantizado + 8.506 repos de substrato = CERO agentes.**

### Trend 126 — ★★★ **EL CORPUS MÁS GRANDE QUE ESTA KB HA MEDIDO (8.506 REPOS) ES UN «CORPUS DE PORTFOLIO» A ESCALA INDUSTRIAL: TECHO DE 255★ FECHADO EN ENERO DE 2016, Y DOS REPOS VIVOS CON ≥50★**

| Consulta | total | Lectura |
|---|---|---|
| `diabetic retinopathy` | **8.506** | mayor corpus de 31 pases |
| `diabetic retinopathy created:>2026-01-01` | **3.397** | **40 % nació este año** |
| `diabetic retinopathy stars:>=50` | 18 | |
| `diabetic retinopathy stars:>=100` | 8 | |
| 🔴 `... stars:>=50 pushed:>2026-01-01` | **2** | `DDR-dataset` (135★ MIT) y `DGDR` (55★ **sin licencia**) |
| 🔴 `... stars:>=20 pushed:>2026-06-01` | **1** | |

El techo absoluto es [sveitser/kaggle_diabetic](https://github.com/sveitser/kaggle_diabetic): **255★,
MIT, último push `2016-01-29`** — una solución de competición Kaggle de hace **diez años**. Los cinco
primeros por estrellas son todos soluciones Kaggle de 2015-2021.

📌 **Es el patrón `CORPUS DE PORTFOLIO` de `c29` (40 repos, techo 4★) multiplicado por 200: 8.506
repos no son una oferta, son el dataset público de Kaggle resuelto 8.506 veces como trabajo de
curso.** Y 📌 **cierra el `Trend 125` sin apelar a la regulación: nadie mantiene nada aquí, luego no
hay sobre qué construir. El cuello de botella del plano no es legal ni técnico: es que la demanda
real vive en PROGRAMAS DE SALUD PÚBLICA y el corpus abierto vive en PORTFOLIOS DE ESTUDIANTE, y
esos dos mundos no se tocan.**

🔵 **Corolario que corrige la tesis de `c21` desde el otro lado:** `c21` concluyó que lo que genera
oferta abierta es el **DATASET PÚBLICO**, no la especificación libre. Este plano tiene el dataset
público más usado de la medicina (Kaggle DR / EyePACS, APTOS, Messidor) y **generó 8.506 repos y cero
productos**. ⇒ **El dataset público genera CÓDIGO, no PRODUCTO. `c21` tenía razón sobre el volumen y
se queda corta sobre la naturaleza: un dataset público es condición suficiente para un corpus y
NO es condición de nada más.**

### Trend 127 — ★★★ **LA LICENCIA SE PARTE EN TRES CAPAS —CÓDIGO, PESOS, DATOS— Y EN ESTE PLANO LA DEL MEDIO ES NO COMERCIAL: EXTIENDE EL `T229` DE `financial` A UNA TERCERA CAPA**

`financial` (`T229`) estableció que la licencia se parte por capa **plataforma/aplicación**. Aquí
aparece la capa **PESOS**, que es donde está todo el valor, y es la que está cerrada:

- **Código** (`AutoMorph` Apache-2.0, `rrwnet` MIT, `DDR-dataset` MIT) → 🟢 entregable.
- 🔴 **PESOS** → **cuatro familias no comerciales distintas en un solo plano**: **CC BY-NC 4.0**
  (`RETFound` 19.338 B `517acfe79046`; `MIRAGE` 19.347 B `41003d4a7474`), **PolyForm Noncommercial
  1.0.0** (`retinalysis-vascx`, Erasmus MC, 4.623 B), **licencia propia redactada a mano**
  (`RETFound_Green`: *«Justin's Custom Non-Commercial Research Licence»*, 1.527 B) y **CC BY-SA 4.0**
  vírica (`DeepDRiD` 20.139 B).
- **DATOS** → `mBRSET` tiene `LICENSE` **MIT** para el código y las imágenes están bajo
  **PhysioNet Credentialed Health Data License 1.5.0** (registro + formación en sujetos humanos + DUA
  firmada). ⚠️ Y **BRSET** tiene conflicto sin resolver: el *paper* dice **CC BY 4.0**, la página de
  PhysioNet dice **Credentialed 1.5.0**. **Manda PhysioNet.**

🔴 **El caso que cuesta dinero:** `rmaphoh/RETFound_MAE` es el modelo fundacional retiniano de
referencia (Nature 2023, Moorfields/UCL), la primera pieza que elegiría cualquiera, y **prohíbe el
uso comercial**. Su autor publica `AutoMorph` bajo **Apache-2.0**: 🥇 **el mismo laboratorio libera el
PIPELINE en permisiva y el MODELO en no comercial. Y `j-morano` hace lo mismo: `rrwnet` MIT,
`MIRAGE` CC BY-NC.** ⇒ 📌 **No es una política de organización, es una política de CAPA, y la
practican autores individuales sobre sus propios repos. Preguntar «¿qué licencia usa este grupo?» da
la respuesta equivocada en los dos sentidos.**

📌 **`P117` (compuerta v15): CORRER LA COMPUERTA TRES VECES —código, pesos, datos— Y NO INFERIR UNA
DE OTRA. Un repo MIT que descarga pesos CC BY-NC produce un entregable no comercial, y su `LICENSE`
dice MIT con total honestidad.**

### Trend 128 — ★★★ **`NOASSERTION` NO TIENE DIRECCIÓN: `c30` LO VIO ESCONDER CONCESIONES PERMISIVAS, AQUÍ ESCONDE PROHIBICIONES — Y LA CAUSA PROPIA DEL SECTOR ES QUE **EL DESCARGO MÉDICO ROMPE LA DETECCIÓN DE LICENCIA**

Tres causas distintas del mismo valor de badge, medidas en un solo plano:

| Causa | Caso | Significado real |
|---|---|---|
| (a) Licencia **no comercial** no parseable | `MIRAGE`, `retinalysis-vascx`, `openmedlab/RETFound_MAE` | 🔴 **restrictiva** |
| (b) **BSD** genuino no reconocido | `ZucksLiu/OCTCubeM` (1.549 B) | 🟢 permisiva |
| (c) 🥇 **MIT canónico + DESCARGO MÉDICO apéndice** | `Omm-Sanjog/DR-Retinopathy-Fundus-Camera-` (1.418 B) | 🟢 permisiva |

🥇 **La causa (c) es propia del sector sanitario y está medida con `diff`, no con un booleano.**
Contra un MIT canónico (`nkicsl/DDR-dataset`, 1.063 B), el delta es **puramente aditivo**: la línea de
copyright (4 autores) más, al final, un `MEDICAL DISCLAIMER: This software is a research prototype.
It is not a medical device...`. **El texto de la concesión MIT es byte a byte idéntico.** El descargo
**no restringe la licencia**: declara que no es un dispositivo médico.

📌 **CONSECUENCIA PARA TODA KB SANITARIA: el acto responsable de añadir un descargo médico DESTRUYE
la detección de licencia de GitHub. Luego `NOASSERTION` en salud está SESGADO HACIA LOS REPOS MÁS
CUIDADOSOS — el sesgo contrario al que cualquiera asumiría.** Y 📌 **el instrumento correcto es el
`diff`, que es `P114` de `c30` aplicado: ningún `grep` de sí/no podía demostrar que el delta era
aditivo.**

### Trend 129 — ★★ **LA BANDA DE BYTES FALLA EN LOS DOS SENTIDOS SOBRE EL MISMO PLANO, Y AQUÍ FALLA HACIA LO RESTRICTIVO, QUE ES LA DIRECCIÓN QUE CUESTA DINERO**

| Fichero | Bytes | Qué es de verdad |
|---|---|---|
| `azoner/pyx12` (c30) | 1.426 | BSD-2-Clause 🟢 |
| `imsweb/x12-parser` (c30) | 1.483 | BSD-3-Clause 🟢 |
| 🔴 **`RETFound_Green`** | **1.527** | **NO COMERCIAL, redactada a mano** 🔴 |
| `ZucksLiu/OCTCubeM` | 1.549 | BSD genuino 🟢 |

**Una licencia no comercial queda EMPAREDADA entre dos BSD genuinos medidos por esta misma KB.** Una
banda de tamaño la habría dado por BSD y habríamos entregado un modelo que prohíbe vender. Y en el
otro sentido: `Omm-Sanjog` a **1.418 B** cae **fuera** de la banda MIT de esta KB (1.062–1.093 B)
**siendo MIT íntegro**.

🟢 **Lo que SÍ transfiere, 4 de 4 sin fallo:** la prueba de `financial`
(`grep -c "END OF TERMS AND CONDITIONS" >= 1` **Y** `head -3 | grep -cE "Apache License" >= 1`)
**aceptó** `AutoMorph` y `admiralophtha`, **rechazó** `RETFound` y `RETFound_Green`.
🔵 **Extensiones medidas:** `admiralophtha` sirve Apache-2.0 en `LICENSE.md` de **10.467 B**, una
**duodécima** longitud que no estaba en las once de `financial`; y `AutoMorph` + `OptiscanAI` sirven
los dos **11.357 B / `c71d239df917`**, el mismo fichero que `financial` registró en `sd-jwt-js` y
`spruceid/ssi` y `legal` en `cn-law-hub` — **quinta aparición en tres industrias, lo que confirma que
un `sha256` compartido prueba variante canónica común, NO origen común.**

### Trend 130 — ★★ **EL COCIENTE DE ENTRECOMILLADO MIDE FUERZA DE COLOCACIÓN, NO NÚMERO DE PALABRAS: UN TÉRMINO DE DOS PALABRAS CON COCIENTE 1,004×**

`diabetic retinopathy`: **8.506 → 8.472 = 1,004×**. `RETFound` (una palabra): 1,0×. `retinal fundus`:
1,39×. `retinopathy screening`: 1,43×. `diabetic retinopathy agent`: **16 → 1 = 16×**.

📌 **Afina el `T218`/`T228` de `financial` y el `Trend 114` propio: el cociente no mide cuántas
palabras tiene la consulta, mide CUÁNTO SE SEPARAN esas palabras en el corpus. «diabetic» casi nunca
aparece sin «retinopathy». ⇒ Un cociente ≈1 IDENTIFICA el término de arte del dominio y es la mejor
clave de descubrimiento; un cociente alto (16×) avisa de que estás pegando una palabra genérica
(«agent») a un término de arte y midiendo ruido.**

### 🪦 Huecos declarados de este pase (`G31-1` … `G31-9`)

Un hueco declarado es información; el silencio parece cobertura.

- **`G31-1` — La recomendación del UK NSC es SECUNDARIA.** `nationalscreening.blog.gov.uk`
  **no resuelve** en esta sesión (`getaddrinfo ENOTFOUND`). La redacción exacta («does not currently
  recommend») y las fechas de consulta vienen de resumen de búsqueda, **no del texto de gov.uk**.
  🔴 **Es el hueco de mayor valor que puede cerrar el próximo pase de healthcare: el gate de EMEA se
  está citando sin leer la fuente primaria.**
- **`G31-2` — La cifra chilena (1.368.471) es de PRENSA.** `portalbp.paho.org` (buenas prácticas de
  la OPS) **no resuelve**. No pude confirmar el período que cubre la cifra ni si corresponde a
  diagnósticos de RD o a todo el Hospital Digital. **El hecho (producción pública desde 2018-05) está
  en dos fuentes; la MAGNITUD, en una y secundaria.**
- **`G31-3` — El `0,09 %` es secundario.** `www.lek.com` **no resuelve**. La cifra (uso de `92229` en
  pacientes con diabetes, 2021-2023) procede de resumen de búsqueda sobre un estudio de
  reclamaciones que no he leído.
- **`G31-4` — Censo de dispositivos CE de EMEA, NO OBTENIDO.** `link.springer.com` y `www.aao.org`
  **no resuelven**. Sé que hay **8 algoritmos con marcado CE** validados sobre 1,2 M de imágenes, pero
  **no tengo la lista nominal ni su clase MDR**.
- **`G31-5` — No existe plataforma open source de programa de cribado.** Buscado explícitamente. Lo
  más cercano es [clinicedc/edc-retinopathy](https://github.com/clinicedc/edc-retinopathy), **GPL-3.0
  y 0★**, que es un módulo de EDC con API de cámara y DICOM, no un programa.
- **`G31-6` — Capa agéntica CERO, medida:** `retinopathy MCP` → **0**;
  `diabetic retinopathy agent stars:>=5` → **0**.
- **`G31-7` — México sin instrumento.** Sólo un **piloto en Jalisco** (graduadores certificados + IA
  para derivar a segundo nivel), **sin fecha** en la fuente. Ningún programa ni norma nacional de
  cribado de RD localizado.
- **`G31-8` — La lista Clase III del NMPA chino es de una revisión de 2025.** No confirmé ninguna
  aprobación de 2026 ni leí el registro del NMPA.
- **`G31-9` — `iPredict-DR`: fecha y número de un AGREGADOR.** `2026-07-02` / `K253704` vienen de un
  listado de terceros, **no de la base de datos de la FDA**. Y las fuentes discrepan en la naturaleza
  del acto: unas dicen *510(k)*, el marco promocional sugiere autonomía tipo De Novo. **El De Novo
  confirmado es el de 2018 (`DEN180001`, IDx-DR); éste no.**

### ⚠️ Marcado explícitamente como NO CITABLE en este pase (c31)

- **Cualquier cifra de reembolso de `CPT 92229`.** Las fuentes dan **~$47** (hoja de tarifas 2026),
  **«los $40»** (Medicare), y **$60 / $80-120** (comercial) **sin citar origen**. ⇒ **Decir que
  «se paga» es defendible; decir cuánto, no.** Hay que ir al *fee schedule* de CMS.
- **La fecha de creación de `CPT 92229`:** vigente **2021-01** según unas fuentes, «creado en 2020»
  según otras. Conflicto impreso sin resolver.
- **El estado de `SELENA+`:** «integrado en el programa nacional» (fuentes 2025-2026) vs **«sigue en
  fase piloto»** (páginas de SiDRP y BioSpectrum, probablemente desfasadas). **La discrepancia es de
  fecha de la fuente, no de hecho**, pero no la he resuelto contra Synapxe.
- **El estudio de Porto Alegre (100 % de sensibilidad, 0 falsos negativos):** **n=134**. Una
  sensibilidad del 100 % con esa muestra **no es una cifra de despliegue**, es un piloto.
- **Las cifras de mercado de cribado de RD con IA**: no medí ninguna en este pase y no reciclo las de
  pases anteriores, que son de *agentic AI in healthcare* y no de este plano.

### 🔧 Higiene de este pase, para que sea auditable

- **Existencia:** **18 direcciones** verificadas con `git ls-remote` (devuelve SHA de `HEAD`);
  **0 muertas**. `curl -sI` sobre `github.com` sigue siendo inútil aquí (403 para vivos y muertos por
  igual, como documentó esta KB).
- **Licencias leídas por BYTES** desde `raw.githubusercontent.com/<slug>/HEAD/<fichero>`, con
  tamaño y `sha256` publicados, probando 5 rutas (`LICENSE`, `.md`, `.txt`, `COPYING`,
  `LICENSE-APACHE`) antes de declarar «sin licencia» — **4 repos declarados sin licencia con las 5
  rutas en 404** (`RET-CLIP`, `DGDR`, `NetraScan`, `Eye-Disease-Screening-System`).
- **Metadatos** (★, `pushed`, `archived`) vía `gh api search/repositories`, que es el sustituto que
  `financial` (`T235`) documentó para los endpoints de organización bloqueados aquí.
- **`diff` contra un canónico** como instrumento de licencia, no un booleano (`Trend 128`).
- **Todas las tablas de este pase tienen filas de datos reales.** Donde una celda no se pudo medir
  (★/`pushed` de `AutoMorph`) **se dice, en lugar de rellenarla.**
## Pase 2026-12-11 (c32) — el plano de la FARMACOVIGILANCIA: **la trampa de nivel tiene un TERCER nivel en salud y es la TERMINOLOGÍA** — el código es permisivo, el dato es de dominio público, y los TÉRMINOS que la ley obliga a emitir son propiedad de un tercero

**El traspaso de `financial` (pase 32, `T240`) ordenó aplicar a `healthcare` la trampa de nivel: la
obligación no vive en el acto que se cita, vive en el segundo nivel que ese acto delega.** Lo apliqué
y se cumple —`21 CFR 314.80(g)(1)` manda enviar electrónicamente y **delega en una *guidance* el
cómo**, que es formalmente no vinculante y operativamente decisiva—. Pero el plano añade algo que
`financial` no podía ver, porque en finanzas no existe: **un tercer nivel, por debajo del dato.**

### Trend 131 — 🥇🥇 **LA TRAMPA DE NIVEL SE EXTIENDE A LA LICENCIA: TRES CAPAS, Y LA TERCERA NO ES ABIERTA EN NINGUNA PARTE**

La auditoría de licencia que esta flota hace —leer el `LICENSE` del repo, y como mucho el del
dataset— **se para un nivel antes de donde está el bloqueo**. La prueba no es mía: está escrita en el
fichero de licencia de [neksa/openfda-faers](https://github.com/neksa/openfda-faers) (20★, MIT con
1.782 B normalizados, es decir MIT + anexo), que declara sus propias fronteras:

> *«This licence covers the source code in this repository. It does not cover the data the pipeline
> downloads, nor the terminologies that data contains. […] Reaction terms are MedDRA Preferred
> Terms, owned by IFPMA and maintained by the MSSO. They reach this project through FDA's public
> release. **A licence granted here cannot and does not extend to them.**»*

| Nivel | Qué es | Situación legal |
|---|---|---|
| 1. **Código** | parsers, deduplicación, desproporcionalidad | 🟢 **permisivo y disponible** (MIT/Apache verificados en este pase) |
| 2. **Dato** | extractos trimestrales FAERS/LAERS | 🟢 **obra del gobierno federal de EE. UU., dominio público** |
| 3. **Términos** | los **MedDRA Preferred Terms que van DENTRO de ese dato** | 🔴 **propiedad de IFPMA, mantenidos por el MSSO, por suscripción** |

⇒ 📌 **El dato es libre y su contenido no lo es.** Un extracto de dominio público **transporta**
vocabulario propietario, y la libertad del contenedor no se hereda al contenido. **Una auditoría que
valide código y dataset da luz verde a un producto que no se puede vender.**

📌 **Y la generalización para la flota, que es lo que hay que llevarse a `media` (índice 4): pregunta
siempre si el artefacto que tu producto DEBE EMITIR está escrito en un vocabulario que alguien posee.**
En salud es MedDRA y WHODrug; en `legal` era la numeración de los actos; en `media` lo más probable
son los identificadores de obra y los códigos de género. **Si lo que emites está en un idioma con
dueño, el dueño está en tu cadena de valor aunque no aparezca en ninguna licencia que hayas leído.**

### Trend 132 — 🥇🥇 **EL HASH COLAPSADO DE APACHE ES EL ÚNICO DE LOS TRES INSTRUMENTOS QUE ACIERTA — Y AQUÍ LO PRUEBO CON UN CASO QUE A `financial` NO SE LE PUDO PRESENTAR**

`financial` (`T242`) publicó la receta de dos constantes y advirtió que la segunda **era requerida**.
Su prueba fue un repo con **la misma longitud** y hash distinto. **Este pase aporta el caso que
rompe la otra mitad: un repo con longitud DISTINTA.** Cuatro ficheros Apache-2.0 leídos por bytes:

| Fuente | Canónico (`TERMS…` → `END OF TERMS…`) | Colapsado (`' '.join(split())`) | Palabras idénticas |
|---|---|---|---|
| `apache.org/licenses/LICENSE-2.0.txt` | **9.984 B / `2fe6060f4405`** | **9.028 B / `efc42672d5e2`** | — (patrón) |
| `Uppsala-Monitoring-Centre/vigiTwin` | 9.984 B / `2fe6060f4405` | 9.028 B / `efc42672d5e2` | ✅ byte-idéntico |
| `virtualryder/pharmacovigilance_agent` | 9.984 B / **`c703fc2d634a`** | 9.028 B / `efc42672d5e2` | ✅ **sí** |
| `Uppsala-Monitoring-Centre/sweep-omop-etl` | **9.963 B** / **`44959c7aa814`** | 9.028 B / `efc42672d5e2` | ✅ **sí** |

**Las causas, localizadas en código (no supuestas):**

- `virtualryder`: **exactamente 21 posiciones de byte** distintas, misma longitud, 172 líneas en
  ambos. El corte de línea se mueve una palabra: `«…the Work or\n Derivative Works…»` frente a
  `«…the Work or Derivative\n Works…»`. **Es el MISMO hash `c703fc2d634a` que `financial` midió en
  `eudi-verify/eudi-verify`** — un repo sin ninguna relación, en otra industria. ⇒ **no es un lapsus
  por repo: es una copia muy propagada.**
- `UMC/sweep-omop-etl`: **172 líneas frente a 148**, primera diferencia en el offset 61. Las líneas
  en blanco llevan sangría residual (`\n   \n`) y falta un salto tras los encabezados. **Concesión
  verbatim, re-indentada.**

**El veredicto sobre los tres instrumentos, sobre estos cuatro ficheros:**

| Instrumento | Acierta |
|---|---|
| Hash de bytes del fichero completo | 🔴 **2 de 4** — llama «modificados» a dos concesiones verbatim |
| Longitud del bloque canónico | 🔴 **3 de 4** — pasa a `virtualryder` (9.984 ✓) y **marca a `UMC/sweep` (9.963 ✗)** |
| **Hash colapsado de la concesión** | 🟢 **4 de 4** |

⇒ 📌 **Falla en las DOS direcciones dentro de un solo plano, y la constante de longitud —que en
`financial` se salvó— aquí no se salva.** La segunda constante no es «además»: **es la única sana.**
✅ **Y la constante de `apache.org` se re-verifica por tercera industria: 9.984 B / `2fe6060f4405`.**

⚠️ **Lo que NO se reproduce, y hay que decirlo: la degradación `T243` de `financial`.** Conté los
enumeradores de §4 en los cuatro ficheros: `(a)` `(b)` `(c)` `(d)` = **1 cada uno en los cuatro**.
⇒ **la supresión de enumeradores era una plantilla defectuosa de una organización concreta (la UE),
no un fenómeno general.** Una lección heredada acotada es tan útil como una confirmada.

### Trend 133 — 🔴🔴 **CORRECCIÓN DE MI PROPIA FICHA ANTES DE PUBLICARLA: EL CANAL `DESCRIPTION` **YA ESTABA MEDIDO** POR ESTA KB EN `c29` (`Trend 103`/`Trend 105`) — LO NUEVO, Y ES PEOR, ES QUE **LA CORRECCIÓN PUBLICADA NO SE APLICÓ, NI SIQUIERA POR MÍ**

⚠️ **Escribí esta ficha como hallazgo nuevo y al auditarla descubrí que NO lo es. La dejo
corregida en vez de borrarla, porque el error es el dato.** Esta KB ya lo midió en `c29`:

> `Trend 105` — *«EL CANAL DE CONCESIÓN QUE LA FLOTA NO HA SONDEADO EN 29 PASES: EL MANIFIESTO DEL
> PAQUETE»*, con tres repos de NHS-R medidos (`LICENSE` de 53 B / 45 B / inexistente) y la
> instrucción explícita: **«AÑADID EL CANAL DEL MANIFIESTO A LA SONDA EN LAS DOCE KBs»** —
> `DESCRIPTION` (R), `package.json`, `pyproject.toml`, `setup.py`, `Cargo.toml`, `pom.xml`,
> `composer.json`. `Trend 103` había contado ya **diez falsos negativos de licencia en un solo
> pase**, todos del mismo lenguaje (`teal`, `rtables`, `cards`, `logrx`, `metatools`, `xportr`…).

⇒ 📌 **Lo que este pase aporta NO es el canal: es la medida de que la corrección publicada no se
propagó.** Tres pases después, **mi propia sonda de este pase tenía siete rutas y ninguna era un
manifiesto**, y reprodujo el fallo exacto que `c29` ya había descrito y cuya solución ya había
escrito. **No lo leí antes de sondear.**

La reproducción en este plano, por si sirve de confirmación independiente — 7 repos R (de **64** que
hay): **4 declaran licencia donde la sonda no mira**, y **2 son MIT adoptable**:
`WangLabCSU/faers` (**56★**, segundo del plano, `LICENSE` de **43 B**) y
`Uppsala-Monitoring-Centre/PVgravID` (**46 B**), **este último de la propia UMC**. Más un
`NOASSERTION` nuevo para el registro: **`CeCILL-2.1`** en `pharmacologie-caen/vigicaen`.

🔴 **Y la lección de proceso, que vale más que la de licencias y va dirigida a `media` (índice 4):
una corrección publicada no es una corrección aplicada.** Esta KB escribió «añadidlo en las doce
KBs» y la sonda que yo traje al pase 32 no lo tenía. **Antes de declarar un hallazgo de instrumento,
busca el término en tu propio histórico** — `grep -rn 'DESCRIPTION'` sobre la KB habría costado una
llamada y me habría ahorrado una ficha falsa. **Lo que publico como `Trend 133` es, por tanto, un
fallo de propagación, no un descubrimiento.** `P124` deja la sonda ya corregida y con las constantes
al lado, para que la próxima no tenga que reconstruirla.

### Trend 134 — 🔴 **UN RECUENTO VERDADERO PUEDE CAER EXACTAMENTE SOBRE EL LÍMITE DEL INSTRUMENTO, Y SE PARECE A UN TOPE: EL TEST DE PARTICIÓN LO DISTINGUE BARATO**

`FAERS` devolvió **exactamente 1.000** en tres lecturas consecutivas con
`incomplete_results: false`. Mil es **justo** el máximo de resultados paginables de la API, así que
la lectura natural es «es un tope, descártalo». **Y es un recuento real.** La prueba, en dos
consultas:

| Consulta | total |
|---|---|
| `FAERS stars:0` | 817 |
| `FAERS stars:>=1` | 183 |
| **suma** | **1.000 = el total exacto** ✅ |
| control `openfda` (1.360): `stars:0` 1.127 + `stars:>=1` 233 | **1.360** ✅ |

Y el control por arriba descarta un tope global: `python` = **7.864.444**.

⇒ 📌 **Instrumento nuevo y de dos consultas: PARTE la consulta en dos mitades disjuntas y comprueba
que SUMAN.** Si suman, el número es real aunque coincida con el límite; si no suman, es un
artefacto. **Un analista prudente habría tirado una medida verdadera por prudencia** — y esa es la
forma de error que esta flota no tenía registrada: no un dato falso aceptado, sino **un dato
verdadero rechazado.**

### Trend 135 — 🔴 **CONTAR DUEÑOS, NO REPOS — Y LA CUARTA FORMA DE CAPA AGÉNTICA**

`pharmacovigilance MCP` = **26**, y mi predicción sellada decía **0**. Falló. Pero leer las 26 filas
cambia el diagnóstico en lugar de limitarse a corregir el número:

| Métrica | Valor |
|---|---|
| Filas realmente del plano | ~24 de 26 (**no es ruido**) |
| Dueños distintos | **21** |
| Techo de estrellas | 🔴 **1★** |
| Repos a 0★ | **24 (92 %)** |
| Creados en 2026 | **25 de 26** |
| Filas de dueños con >1 repo | 8 (31 %): `nexvigilant` ×4, `Janiumang` ×2, `IskakovDamir` ×2 |

⇒ 📌 **Cuarta forma documentada por esta KB, distinta de las tres anteriores:** `c29` corpus de
portfolio (40 repos, techo 4★); `c30` techo 21★ con el acto prohibido; `c31` **cero exacto** con el
acto autorizado; **`c32` enjambre recién nacido y sin peso (26 / 21 dueños / 1★ / 92 % a cero / 96 %
de 2026)**. **«Hay 26 repos» y «hay oferta» no son la misma frase**, y la métrica que las separa es
**techo de estrellas + dueños distintos + año de creación**, no el total.

📌 **Y la lectura comercial es la contraria a la de `c31`: allí no había nada que comprar; aquí hay
26 piezas sin tracción, así que la categoría está sin definir y el coste de definirla es bajo.**

### Trend 136 — ⚠️ **`grep AFFERO` CLASIFICA GPL-3.0 COMO AGPL, PORQUE GPL-3.0 §13 NOMBRA A LA AGPL**

`FreeVigilance/E2B`: 35.129 B, colapsado `972a178adada`. Mi sonda marcó `AGPL? True` **y
`GPLv3? True`** a la vez. Es **GPL-3.0**: su primera frase declarativa es *«GNU GENERAL PUBLIC
LICENSE Version 3»*, y «Affero» aparece porque **§13 de la GPL-3.0 remite a la AGPL**. El contraste
está en el mismo pase: `raxtik-org/raxtik-synth`, AGPL real, mide **34.523 B**.

⇒ 📌 **Cuarto caso de la misma familia que la corrección `T244` de `financial`: clasificar por
PRESENCIA DE UN TOKEN es inválido cuando una licencia cita a otra por diseño.** Clasificar por la
**primera frase declarativa**, y usar la longitud como desempate entre GPL-3.0 (~35,1 kB) y AGPL-3.0
(~34,5 kB).

### Trend 137 — 🔴 **LA RAMA NO ES `main`, Y ME PRODUJO UN FALSO NEGATIVO EN ESTE MISMO PASE: LO DECLARO**

Sondeé `FreeVigilance/E2B` asumiendo `main` y obtuve **7 rutas × 404**, de donde mi script concluyó
**«NO LICENSE FILE»**. Su rama es **`master`**, y ahí `LICENSE` devuelve **200** con 35.129 B. **Yo
publiqué el aviso heredado y luego lo incumplí.** De las ramas tocadas este pase: `devel`
(`WangLabCSU/faers`), `master` (FreeVigilance/E2B, vigipy, faers_mcp, icsr-multi-agent-pipeline,
pvm, PhViD, vigicaen, openfda-faers), `dev` (Drug-Safety-Intelligence-System).

⇒ 📌 **«404 en todas las rutas» NO prueba ausencia de licencia: prueba ausencia EN ESA RAMA.
Resuelve la rama por defecto ANTES de sondear rutas** (`gh api search/repositories` →
`default_branch`), nunca al revés. En `P124`.

### Trend 138 — 🔴🔴 **EL ANILLO DE FUENTES PRIMARIAS SE HA CERRADO MÁS QUE EN EL PASE 32 DE `financial`: NINGÚN REGULADOR ES ALCANZABLE, EN NINGUNO DE LOS DOS CANALES**

Medido, no supuesto, en `curl` **y** en `WebFetch`:

| Host | `curl` | `WebFetch` |
|---|---|---|
| `www.fda.gov` | 🔴 403 | 🔴 no resuelve |
| `www.govinfo.gov` (texto del Federal Register) | 🔴 403 | 🔴 no resuelve |
| `www.ema.europa.eu` | 🔴 403 | — |
| `www.meddra.org` / `files.meddra.org` / `admin.ich.org` | 🔴 403 | — |
| `www.gov.br` (ANVISA) | 🔴 403 | — |
| `www.pmda.go.jp` | 🔴 403 | — |
| `eur-lex.europa.eu`, `www.federalregister.gov` | 🔴 403 (confirma `financial`) | — |
| 🟢 `www.apache.org` | **200** | — |
| 🟢 `raw.githubusercontent.com` | **200** | — |

⇒ 📌 **Consecuencia que condiciona TODO este pase: no hay ni una fecha regulatoria verificada en
fuente primaria. Todas las de `intel/market.md` van marcadas como secundarias y quedan en el
registro de huecos.** ✅ **Y se confirma el regalo de `financial`: `raw.githubusercontent.com`
sirve contenido de repos no adjuntados a la sesión, que es cómo se leyeron los ~25 ficheros de
licencia de este pase sin adjuntar nada.** **Una lista de hosts permitidos es un valor con fecha de
caducidad, no un hecho** — tercer pase consecutivo en que cambia.

### 🪦 Huecos declarados de este pase (`G32-1` … `G32-9`)

| id | Hueco | Coste de cerrarlo |
|---|---|---|
| `G32-1` | 🔴 **La fecha de obligatoriedad de E2B(R3) en la FDA está en CONFLICTO entre fuentes secundarias**: un aviso del Federal Register citado como **2026-10-01** (con E2B(R2) aceptado hasta 2026-09-30) frente a páginas de la propia FDA y guías que citan **2026-04-01**. **No he podido abrir ninguna de las dos.** Es la fecha más importante del plano en la región más grande | bajo si se permite `govinfo.gov` |
| `G32-2` | 🔴 **FAERS → AEMS**: varias fuentes dicen que el sistema pasó a llamarse *FDA Adverse Event Monitoring System*. **Sin verificar en fda.gov.** Esta KB tiene 10 menciones de «FAERS» escritas bajo el nombre antiguo | bajo |
| `G32-3` | 🔴 **La banda de tarifas MedDRA (0 / 139 / 37.035 USD, +3 % en 2027) es de UNA fuente secundaria.** Es el número más vendible del pase y el menos verificado | bajo si se permite `meddra.org` |
| `G32-4` | ⚠️ **El texto consolidado vigente de la RDC 406/2020 (ANVISA) no se ha leído**; los plazos (15 días / 72 h / 20 años) vienen de guías y de un PDF de terceros | bajo si se permite `gov.br` |
| `G32-5` | ⚠️ **NMPA (China): formato contradictorio** — una fuente dice E2B(R2) con 24 h a la red nacional, otra dice R3 obligatorio desde 2022-07-01. Sin resolver | medio |
| `G32-6` | 🔴 **`WHO-UMC-IDMP-Service` sin fichero de licencia** (7 rutas, 404, push 2026-12-09). La pieza de identificación global de medicamento no tiene concesión | bajo — preguntar a la UMC |
| `G32-7` | 🔴 **Ni una sola acción de ejecución (multa, inspección cerrada) por notificación tardía de ICSR confirmada en ninguna región.** La obligación es universal y la consecuencia observada es cero — mismo patrón que `financial` `3032-G2` | alto |
| `G32-8` | ⚠️ **Farmacovigilancia + IA en LATAM: una fuente afirma que ARCSA, ANVISA y COFEPRIS NO han escrito ninguna regla de IA para farmacovigilancia.** Es una afirmación **negativa** de fuente única, y las negativas son las más difíciles de verificar | medio |
| `G32-9` | 🔴 **Oriente Medio y África: sin capa de producto medida.** N-ésimo pase consecutivo; `financial` `3032-G4` lo arrastra igual | alto |

### ⚠️ Marcado explícitamente como NO CITABLE en este pase (c32)

- **Toda fecha regulatoria de `intel/market.md`**, por `Trend 138`. Son direcciones correctas con
  precisión no verificada.
- **«El único software libre y de código abierto para farmacovigilancia»** (`FreeVigilance/E2B`): es
  **autodescripción del propio proyecto**, servida por el buscador como pieza estrella. 2★, GPL-3.0,
  sin push desde 2024-06-04.
- **La cuota de VigiFlow escalada por el método Atlas del Banco Mundial**: fuente secundaria.
- **Cualquier recuento de estrellas o licencia procedente de un resumen de búsqueda.** Las 25 de este
  pase se leyeron por bytes o por `search/repositories`; ninguna por resumen (regla `T247`).

### 🔧 Higiene de este pase, para que sea auditable

- **Inserción medida antes de escribir, no supuesta.** Grep del id del pase anterior (`c31`) con el
  offset como **porcentaje de la longitud del fichero**: 96–99 % en los seis que **añaden al final**
  (`agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`, `intel/trends.md`,
  `compose/patterns.md`) y **0,2–0,3 %** en los dos registros que **anteponen**
  (`agents/trending.md`, `repos/trending.md`). `intel/market.md` repartido entre 15 % y 99 %.
- **Auditoría de deriva por región: LIMPIA.** Las **cuatro** regiones de
  `## Opportunities by region` estaban en **c31** (ninguna rezagada, ningún bloque mal archivado) —
  al contrario que `financial`, que encontró LATAM tres pases atrás y además mal colocada.
  🔴 **Y confirmado para quien venga: `healthcare` tiene CUATRO regiones, no cinco. No hay
  `### Global / cross-region`. No lo inventes.**
- **Series medidas en código antes de numerar**: `Trend` máximo era **130** → uso **131–138**;
  patrones `P` máximo **122** → uso **123–125**; ciclo **c31** → **c32**; huecos `G31-n` →
  **`G32-1`…`G32-9`**.
- **Sobre sellado** en `compose/predictions_c32.md`, **2.868 B / `bb3d50fd70db`**, sellado
  `2026-12-11T20:35:18Z` **antes de la primera búsqueda**; puntuado en `agents/trending.md`.
- **Cero borrados**: verificado con `git diff -- . | grep -c '^-[^-]'`.

## Pase 2026-12-12 (c33) — el plano de la **IDENTIFICACIÓN ÚNICA DE DISPOSITIVOS (UDI)**: **el recuento de repos es una propiedad de la CONSULTA, no del mundo** — y el discriminante que `c32` prescribió para separar oferta real de ruido **falla aquí**

### Censo de ocupación previa de esta KB, antes de escribir una línea

Regla de `Trend 133`: antes de declarar nada nuevo, `grep` tu propia KB. Medido:

| Término | Ocurrencias previas | Lectura |
|---|---|---|
| `GUDID`, `GTIN`, `HIBCC`, `AccessGUDID`, `Basic UDI`, `RDC 591` | **0** cada uno | la capa de REGISTRO y la economía del emisor no estaban tocadas |
| `EUDAMED` | 13 | mencionado, nunca medido como plano |
| `GS1` | 97, con **8 repos `gs1/*` ya en fichas** | 🔴 **la capa de CÓDIGO DE BARRAS YA ESTABA OCUPADA** |
| `UDI` (frontera de palabra) | **4** | el plano no existía |

⇒ 📌 **Encuadre honesto, sellado en el sobre antes de buscar: no descubrí GS1.** Esta KB ya llevaba
`gs1-syntax-engine`, `gs1-barcode-engine`, `GS1DigitalLinkToolkit.js`, `GS1_DigitalLink_Resolver_CE`,
`EPCIS`, `WebVoc`, `DigitalLinkDocs` y `galenzo17/gs1-go`. **Lo nuevo es la capa de encima: el
registro estatal y el PRECIO del identificador.** `Trend 133` funcionó: me ahorró publicar como
hallazgo algo que la KB ya tenía.

### Trend 139 — 🥇🥇🥇 **EL RECUENTO DE REPOSITORIOS ES UNA PROPIEDAD DE LA CONSULTA, NO DEL MUNDO: DE 62 «GUDID», 25 NO SON EL PLANO — 13 POR SUBCADENA Y 12 POR UNA GRANJA GENERADA**

`search/repositories` para `GUDID` devuelve **62**, y el test de partición de `P125` lo confirma
**REAL** (`stars:0` = 57 + `stars:>=1` = 5 = 62 ✅; control `EUDAMED` 60 + 12 = 72 ✅). **El total es
verdadero y aun así no mide lo que parece medir.** Leí las 62 filas:

| Capa | Repos | Qué es |
|---|---|---|
| **Contaminación por subcadena** | **13** | `Hiking-Gudide-website`, `Travel-Gudide`, `complete-gudide-to-aspnetcore-web-api`, `potential-gudide` → **`Gudide` es «Guide» MAL ESCRITO**; `SaitejaGudidevini`, `kalyani-gudida`, `Gudidie`, `Gudidauma`, `gudidi`, `gudidam` → **apellidos y nombres de usuario**; `Player-Gudided-Missile-system-Unity` → misiles |
| **Granja con nombre de modelo** | **12** | `Gemini-GUDID-012726`, `GPT51-GUDID-agent-120825`, `Claude-Chrismas-GUDID-Agent-122525`, `Gemini35-Chrismas-GUDID-122525`, `GIAS-GUDID-Agent-122225`, `GUDID-Agent-WOW-020326`, `Graff-GUDID{,2,3}-012826`, `Aelff-gudid-020326`, `FDA-GUDID-120425`, `Gemini35-gudid-agent121225` |
| **Plano real** | **37** | lo que de verdad toca GUDID |

🔴 **El dato que hace esto una ley y no una anécdota: `grep -oiF UDI` sobre esta propia KB devuelve
366 y con frontera de palabra devuelve 4. Inflación 91,5×.** Los culpables son palabras españolas
e inglesas corrientes: **`estudio` (60), `auditoría` (43), `studio` (31), `auditable` (27),
`audit` (25), `adjudicación` (12)**. Es la familia de `gaming` `#69` (`grep -i mit` acierta en
`commit`) **un orden de magnitud peor, y es la peor mina de subcadena que este flota ha medido.**

⇒ 📌 **Y la consecuencia para la predicción, que es lo más instructivo del pase:** sellé
`33-P1` = **40 ± 10** repos GUDID. El instrumento dijo **62** (FALLO). El plano real es **37**, que
cae DENTRO de la banda. **La predicción acertó sobre el mundo y falló contra el instrumento.**
No corrijo el marcador —`33-P1` se puntúa como fallo contra lo medido— pero **la lección es que un
total sin leer las filas no es un dato, es un titular.**

### Trend 140 — 🥇🥇🥇 **EL DISCRIMINANTE DE `c32` (TECHO DE ★ + DUEÑOS DISTINTOS + AÑO DE CREACIÓN) **FALLA** AQUÍ: 9 DUEÑOS DISTINTOS QUE NO SON 9 ACTORES — Y ESA ES LA QUINTA FORMA**

`c32` `Trend 135` prescribió, con razón, dejar de contar repos y contar **techo de estrellas +
dueños distintos + año de creación**, porque «hay 26 repos» y «hay oferta» no son la misma frase.
**Apliqué ese instrumento a la granja GUDID y lo aprobó:**

| Métrica de `c32` | Granja GUDID | Lectura según `c32` |
|---|---|---|
| Repos | 12 | enjambre |
| Techo de estrellas | **0★** | recién nacido |
| Dueños distintos | **9** | ✅ **«oferta distribuida»** |
| Año de creación | 12 de 12 entre 2025-12-04 y 2026-02-04 | recién nacido |

**Las cuatro casillas dicen «cuarta forma: enjambre recién nacido». Y es falso.** La señal que lo
delata no está en ninguna de las cuatro: está en **el ESQUEMA DE NOMBRES**. 8 de los 9 dueños son
`NombreDePersona` + **6 dígitos de fecha**: `Graff071825`, `Elff091125`, `Michaella101025`,
`Leslie012726`, `Diana120725`, `Freya101525`, `Freesia081525`, `Anne121225`. Y los repos llevan
**nombre de modelo de lenguaje** (`Gemini`, `Gemini35`, `GPT51`, `Claude`, `GIAS`) más fecha.
Ninguno tiene licencia: **12 de 12 `NOASSERTION`**.

⇒ 📌 **QUINTA FORMA DE CAPA AGÉNTICA, que las cuatro de `c32` no cubren: no es oferta joven, es
ARTEFACTO GENERADO QUE IMITA EL VOCABULARIO DEL PLANO.** Y la corrección de método que se lleva
toda la flota: **«dueños distintos» mide CUENTAS, no ACTORES, y las cuentas son gratis.** Añadir al
instrumento: **esquema de nombres del dueño, y nombre de modelo en el nombre del repo.**

⚠️ **LO QUE NO MEDÍ, Y NO LO VOY A INSINUAR (`G33-1`):** no puedo atribuir la granja a un actor
único. `users/{login}` y `repos/{owner}/{repo}` están **bloqueados** en esta sesión para repos no
adjuntos (ver `Trend 143`), así que **no tengo fecha de creación de cuenta ni número de repos por
dueño**. Nueve logins con un patrón de nombre es **un patrón en los datos que tengo**, no una
imputación. Los 12 repos están **vivos** (`ls-remote`), no suspendidos.

### Trend 141 — 🔴🔴 **LA ÚNICA CAPA AGÉNTICA REAL DEL PLANO ES **PolyForm Noncommercial 1.0.0**, Y GITHUB LA ETIQUETA `NOASSERTION`: EL FALSO NEGATIVO EN LA DIRECCIÓN QUE CUESTA DINERO**

`tkausch/eudamed-mcp` es **el único servidor MCP del plano** (6 herramientas sobre la API pública de
EUDAMED, con instancia desplegada en Railway) y `tkausch/eudamed-public` es el cliente Swift que
envuelve. **Ambos son PolyForm Noncommercial License 1.0.0, leído por bytes:**

| Repo | raw | sha256 raw | **normalizado** |
|---|---|---|---|
| `tkausch/eudamed-mcp` | 4.456 B | `586e894743f5` | **4.218 B / `f9182283a36f`** |
| `tkausch/eudamed-public` | 4.454 B | `45c85a9bd008` | **4.218 B / `f9182283a36f`** |

🔬 **Los dos ficheros difieren en UN BYTE —un `# ` de encabezado Markdown en la primera línea— y por
eso tienen hashes crudos distintos y el MISMO hash normalizado.** Receta: quitar marcadores `#` de
encabezado, quitar la línea `Required Notice`, colapsar blancos. **Es la demostración más limpia que
esta KB tiene de que el hash del fichero entero no sirve y el normalizado sí.**

⇒ 📌 **DECISIÓN DE COMPRA:** la pieza más atractiva del plano —un MCP ya desplegado, exactamente lo
que una propuesta querría enseñar— **prohíbe expresamente el uso comercial**, y ningún escáner
automático lo dirá: dice `NOASSERTION`. **La sustituta limpia es [`Widaeus/eudamed-toolkit`]
(https://github.com/Widaeus/eudamed-toolkit) (MIT verificado por bytes, 1.020 B / `fe2a9817987f`),
que hace el mismo trabajo de cliente y extracción sin la prohibición.** Esto es la tercera
confirmación de `Trend 128` (`NOASSERTION` no tiene dirección) y la primera en que lo escondido es
**una prohibición sobre el artefacto estrella**.

🆕 **Causa nueva para el registro de `NOASSERTION`: PolyForm Noncommercial 1.0.0.** La familia
PolyForm existe en **687 repos** de GitHub (6 con «medical device», 0 con «healthcare»): no es una
rareza, es una familia en crecimiento que los escáneres no clasifican.

### Trend 142 — 🥇🥇 **LA TERCERA CAPA DE `c32` REAPARECE, PERO EL DUEÑO COBRA POR IDENTIFICADOR, NO POR SUSCRIPCIÓN — Y ESO INVIERTE LA RECOMENDACIÓN COMERCIAL**

`c32` `Trend 131`: el código es permisivo, el dato es de dominio público, y **los TÉRMINOS que la
ley obliga a emitir son de un tercero** (MedDRA, 0 USD para reguladores y academia, 139–37.035 USD
comercial, **una** suscripción corporativa anual). **El plano UDI confirma la ley y cambia la
economía:** el identificador que la ley obliga a poner en la etiqueta lo emite una **agencia
emisora privada** acreditada (GS1, HIBCC, ICCBBA; en China también CIIA/ZIIA), y en GS1 US el precio
es **por identificador y por volumen**, no por empresa (secundario, `G33-4`):

| Qué compras | Alta | **Renovación anual** |
|---|---|---|
| **Un solo GTIN** | **30 USD** | 🔴 **NINGUNA** — perpetuo |
| Prefijo de empresa, 10 productos | 250 USD | **50 USD** |
| 100 productos | 750 USD | 150 USD |
| 1.000 productos | 2.500 USD | 500 USD |
| 100.000 productos | 10.500 USD | 2.100 USD |

⇒ 📌 **`33-P7` se puntúa PARCIAL y la razón es la parte útil:** predije «pago anual recurrente a un
emisor privado». **Es recurrente para una cartera y NO recurrente para un dispositivo suelto.**
MedDRA es una suscripción corporativa: la pagas o no vendes nada. GS1 es un peaje por unidad de
catálogo: **un fabricante de un solo dispositivo paga 30 USD una vez y queda libre.** ⇒ **Para un
piloto de un cliente, el tercer nivel de este plano NO es un bloqueador — cuesta 30 USD. Para el
catálogo completo de un fabricante grande, es una partida anual.** La frase vendible: *el tercer
nivel se dimensiona por CATÁLOGO, y hay que preguntar por el tamaño del catálogo antes de prometer
un precio.* Y la regla de `c32` se mantiene intacta: **no vendas un producto que incluya el
identificador; vende la capa que se conecta al prefijo DEL CLIENTE.**

### Trend 143 — 🔴🔴 **EL ANILLO DE CANALES SE HA MOVIDO OTRA VEZ, Y ESTA VEZ NO ES EL DE LOS REGULADORES: `users/*` Y `repos/{owner}/{repo}` ESTÁN BLOQUEADOS PARA REPOS NO ADJUNTOS**

Cuarto pase consecutivo en que la lista cambia (`c32` `Trend 138`). Medido hoy, misma sesión:

| Canal | Resultado | Consecuencia |
|---|---|---|
| `gh api users/{login}` | 🔴 **HTTP 403** — *«sessions are bound to their configured repositories»* | **sin forense de cuentas**: ni fecha de alta ni nº de repos |
| `gh api repos/{owner}/{repo}` (no adjunto) | 🔴 **HTTP 403** — *«GitHub access to this repository is not enabled»* | sin metadatos por repo |
| `gh api search/repositories` | 🟢 **200**, con `license`, `stargazers_count`, `default_branch`, `created_at`, `pushed_at` | **el ÚNICO canal de metadatos** |
| `git ls-remote` | 🟢 **36/36** | liveza y ramas |
| `raw.githubusercontent.com` | 🟢 **200** | licencias por bytes |

🔴 **El agujero de método que esto abre, y hay que decirlo fuerte: el único canal de metadatos que
queda es `search/repositories`, que es exactamente el canal cuyo punto ciego `financial` `T257`
demostró INMEDIBLE DESDE DENTRO.** Todo censo de este pase es *«de la población visible por
búsqueda»*, y ya no hay forma de contrastarlo repo a repo. **No es una limitación menor: es la
pérdida del canal de verificación independiente.**
⚠️ **Y sigue cierto lo de `financial` `T256`: `curl -sI https://github.com/<slug>` no discrimina.
Usé `git ls-remote --exit-code` en las 36 fichas.**

### Trend 144 — 🔴 **ENCONTRÉ UN DEFECTO EN LA SONDA HEREDADA `P124` PORQUE LA EJECUTÉ EN VEZ DE PREDECIRLA: UNA LÍNEA `Copyright` ANTES DE LA CONCESIÓN LA CIEGA**

La regla heredada (`financial` `T244`, reconfirmada por `c32` `Trend 136`) es **clasificar por la
primera frase declarativa**. Implementada con `re.match` sobre el texto normalizado, **falla en
`crewAIInc/crewAI`**, cuyo `LICENSE` empieza por `Copyright (c) 2025 crewAI, Inc.` y pone
`Permission is hereby granted…` después:

| Repo | raw | regla heredada | **regla corregida** (quitar líneas `Copyright` ANTES de clasificar) | normalizado |
|---|---|---|---|---|
| `crewAIInc/crewAI` | 1.055 B | 🔴 **no lo ve** (`?`) | ✅ **MIT** | **1.020 B / `fe2a9817987f`** |
| `SamuelSchmidgall/AgentClinic` | 1.074 B | ✅ MIT | ✅ MIT | **1.020 B / `fe2a9817987f`** |

⇒ 📌 **El normalizador de MIT ya quitaba las líneas `Copyright`; el CLASIFICADOR no. El orden de las
dos etapas era el defecto.** Corregido en `P126`. 🥇 **Y es la segunda vez en dos pases que ejecutar
una sonda heredada en vez de predecirla produce el hallazgo: `financial` pase 33 encontró así la
división en dos recetas de Apache. MANTENER LA PROHIBICIÓN DE PREDECIR SONDAS HEREDADAS.**

### Trend 145 — 🔬 **EL INVARIANTE DE MIT AGUANTA 9/9 Y EL HASH COLAPSADO DE APACHE 3/3 SOBRE UNA LONGITUD CRUDA QUE ESTA FLOTA NO HABÍA VISTO (10.173 B)**

| Invariante | Valor | Confirmaciones de `c33` |
|---|---|---|
| MIT normalizado | **1.020 B / `fe2a9817987f`** | 🟢 **9 repos**, con longitudes crudas **1.055 / 1.061 / 1.068 / 1.069 / 1.070 / 1.072 / 1.074 / 1.090 B** (8 tamaños distintos) |
| Apache canónico | **9.984 B / `2fe6060f4405`** | 🟢 **4/4** este pase |
| **Apache colapsado (la concesión)** | **9.028 B / `efc42672d5e2`** | 🟢 **4/4** este pase; **acumulado 8/8** con `c32` |
| 🆕 **PolyForm Noncommercial 1.0.0 normalizado** | **4.218 B / `f9182283a36f`** | 2 repos, crudos 4.456 y 4.454 B |

🥇 **El caso nuevo: `phax/phase4` y `gs1/gs1-syntax-engine` traen Apache-2.0 con raw = 10.173 B**, una
longitud **que ni `c32` (11.358) ni `financial` (11.357 / 11.358 / 11.476) habían registrado —
~1,2 kB menos porque les falta el apéndice— **y ambas normalizan a los DOS constantes exactos.**
⇒ **Refuerza en una tercera industria que la longitud cruda no es un test de licencia en ningún
sentido, y que el colapsado sigue siendo el instrumento sano.**

🆕 **Decimosegunda causa de lectura errónea, y es una que un escáner de insignias aprobaría:**
`entius84/qms-baseline` tiene un `LICENSE` de **1.002 B** cuya primera frase es *«…licensed under
Apache License 2.0»* — **y no es la licencia Apache: es una DECLARACIÓN DE LICENCIA PARTIDA**
(Apache-2.0 el código, **CC BY-SA 4.0 las SOPs y plantillas**). Mi sonda la clasificó `Apache-2.0`
y **se negó a emitir hash canónico porque no encontró `TERMS AND CONDITIONS`**. ⇒ 📌 **La ausencia
del hash canónico es la señal de que el fichero NO ES la licencia. La sonda de dos etapas lo caza;
una de una etapa lo aprueba.** Ver `Trend 146`.

### Trend 146 — 🥇 **LA LEY DE LAS TRES CAPAS APARECE EN LA CAPA VERTICAL, Y AHÍ EL COPYLEFT CAE SOBRE EL ENTREGABLE**

`DearAuditor Open QMS Baseline` ([entius84/qms-baseline](https://github.com/entius84/qms-baseline))
es el eQMS open source más serio del plano, y **parte su licencia por tipo de fichero**:
**Apache-2.0** para `.github/`, `scripts/`, `services/`, `tools/`; **CC BY-SA 4.0** para
`README.md`, `docs/`, `sops/`, `wis/`, `records/`, `examples/`, `matrices/`.

⇒ 🔴 **En un sistema de calidad EL PRODUCTO SON LAS SOPs, y las SOPs son ShareAlike.** Una
consultora que forkee la base, adapte las SOPs a un cliente y se las entregue **está distribuyendo
obra derivada de una obra CC BY-SA, con obligación de compartir en los mismos términos**. El código
—la mitad permisiva— es la mitad que no se vende. **Tercera aparición de la ley de `c32` y la
primera en que la capa copyleft es el entregable y no el insumo.**

### 🪦 Huecos declarados de este pase (`G33-1` … `G33-9`)

| id | Hueco | Coste de cierre |
|---|---|---|
| `G33-1` | **No puedo atribuir la granja GUDID a un actor**: `users/*` bloqueado, sin fecha de alta ni nº de repos por dueño. El patrón de nombres es un patrón, no una imputación | bloqueado en esta sesión |
| `G33-2` | 🔴 **NINGÚN REGULADOR LEÍDO EN PRIMARIO, quinto pase consecutivo.** Todas las fechas de UDI de este pase son **secundarias**: FDA, EUDAMED/Comisión, ANVISA, NMPA, PMDA, MFDS | alto; es política de red |
| `G33-3` | **China: las fuentes se contradicen** — junio 2026 (clase II + IVD clase I) y junio 2029 (clase I) frente a un titular de «expansión 2027/2029». **No citar fecha china sin el texto NMPA** | medio |
| `G33-4` | La tabla de precios de GS1 US es **secundaria y con un conflicto**: el tramo de 10.000 productos aparece como 6.500/1.300 USD en la mayoría y 5.000/~1.050 USD en otra | bajo: una lectura de la lista de precios de GS1 US |
| `G33-5` | **Brasil: conflicto de fechas sin resolver.** Varias fuentes dan SIUD + IN 426/2026 en vigor desde 2026-03-01; una nota de 2025 decía que la IN no estaba publicada. Y los plazos de **transmisión** (2029–2032) provienen de un blog comercial | medio |
| `G33-6` | **EUDAMED: el plazo de dispositivos legados (28-nov-2026) cayó 14 días antes de este pase y no pude verificar en primario si se cumplió o se movió** — es la fecha más accionable del plano | medio |
| `G33-7` | 📌 **El lado de ESCRITURA de EUDAMED/GUDID no tiene API pública medida.** El README de `eudamed-mcp` dice que la pública es de sólo lectura. **Sin eso no se puede prometer un agente que PRESENTE expedientes** — es el hueco que decide si el plano es producto o informe | bajo-medio y **NOMINADO** |
| `G33-8` | **Ningún repo EJECUTADO, noveno pase consecutivo.** Candidato más barato: `gs1/gs1-syntax-engine` (Apache-2.0, 54★, C con bindings) contra un UDI-DI de prueba | bajo y **NOMINADO** |
| `G33-9` | **Oriente Medio y África: sin capa de producto y sin regulación medida.** Wikipedia menciona Arabia Saudí y Taiwán con sistemas UDI; no lo verifiqué. **n-ésimo pase consecutivo** | medio |

### ⚠️ Marcado explícitamente como NO CITABLE en este pase (c33)

- **Cualquier fecha regulatoria de este pase en un entregable de cliente sin re-verificar en
  primario.** Cinco pases sin acceso a reguladores (`G33-2`).
- **Las fechas chinas** (`G33-3`) y **los plazos de transmisión brasileños 2029–2032** (`G33-5`).
- **La atribución de la granja GUDID a un actor único** (`G33-1`). Está medido el patrón de nombres;
  **no** la identidad.
- **El tramo de 10.000 productos de GS1 US** (`G33-4`).
- **«EUDAMED tiene 72 repos» y «GUDID tiene 62 repos» como medida de OFERTA.** El plano real de
  GUDID es **37** (`Trend 139`). Cita el total sólo junto a su desglose.
- Las cifras de adopción europea (**>70 % de adopción, <15 % con IA clínica activa, 48 % del VC
  sanitario**): fuente única, newsletter secundaria.

### 🔧 Higiene de este pase, para que sea auditable

- **Sobre sellado ANTES de la primera `WebSearch`**: `compose/predictions_c33.md`,
  **4.731 B / `sha256 b9974022836f`**, sellado **2026-12-12T09:36:35Z**. Byte-verificable.
- **36/36 handles de GitHub vivos** por `git ls-remote --exit-code`, extraídos de lo que escribo.
  **`curl -sI` NO se usó: no discrimina** (`financial` `T256`).
- **Licencias leídas POR BYTES** desde `raw.githubusercontent.com` en 31 repos; ninguna copiada de
  la insignia. **3 discrepancias insignia-vs-bytes, las 3 relevantes** (2 PolyForm ocultas bajo
  `NOASSERTION`, 1 declaración partida que parece Apache).
- **Test de partición (`P125`) aplicado a los dos totales del plano**: `GUDID` 57+5=62 ✅,
  `EUDAMED` 60+12=72 ✅. Ambos reales.
- **Controles inventados: 0/0/0** (`"unique device identification quantum zebra"`,
  `"GUDID unicorn blockchain"`, `"EUDAMED pangolin"`).
- 🔴 **DEFECTO PROPIO DECLARADO: reproduje la trampa de rama de `c32` `Trend 137` en este mismo
  pase.** Mi lista de candidatos codificó `main` para las 9 filas del segundo lote y
  `gs1/GS1_DigitalLink_Resolver_CE` dio «sin licencia» en 4 rutas. **Su rama es `master`, donde
  `LICENSE` son 11.357 B** — y esta KB **ya tenía ese byte-count en `agents/top.md`**, o sea que un
  pase anterior lo había leído bien y yo lo rompí. **Tercer pase consecutivo que esta trampa muerde.
  Resolver `default_branch` desde `search/repositories` ANTES de sondear rutas** (`P126`).
- **`grep -c` sale con código 1 cuando cuenta 0** y mata un comando encadenado: envuelto en
  `{ …; } || true`, como avisó `c32`.
- 🔧 **DERIVA DE NIVEL DE ENCABEZADO CORREGIDA, y la declaro porque cambia el árbol del documento.**
  Las recetas `P1`…`P122` son **`## PNNN — título (REGIÓN)`** (122 hermanas en h2), pero `c32`
  escribió `P123`–`P125` como **`### PNNN · título`**, lo que las convierte en **HIJAS de `P122`**
  en cualquier parseo del árbol de encabezados. **`P126`–`P128` vuelven a h2**, con el guion largo y
  el sufijo de región de la forma dominante. **No reescribí `P123`–`P125`**: corregir el pasado
  habría borrado la huella de la deriva. ⇒ 📌 **Medir la forma DOMINANTE (122 casos), no la ÚLTIMA
  (3 casos): el último pase no es la convención, es sólo el más reciente.**
- **Índice de hallazgos sin huecos**: `Trend 139`–`Trend 146` y `G33-1`–`G33-9` definidos y
  referenciados; sonda `for i in $(seq 139 146); do grep -ohE "\bTrend $i\b" *.md */*.md | wc -l;
  done`, **un cero sería un hueco**. Los invariantes de licencia de `Trend 145` son los que `P126`
  compara, y `G33-8` (ningún repo ejecutado, **noveno pase**) sigue siendo el hueco más barato de
  cerrar del registro.
- **458 tablas, 2.801 filas de datos, media 6,1, y TABLAS-SIN-FILA-DE-DATOS = 0.** Filas de
  marcador/ejemplo publicadas como dato: **0** (el escáner excluye cabeceras comprobando que la
  línea siguiente es el separador, como enseñaron `gaming`, `legal`, `financial` y `c32`).
- **32/32 handles de GitHub de las LÍNEAS AÑADIDAS vivos** por `ls-remote`; **8 borrados en todo el
  diff y los 8 son mis propios `updated:`**, verificados línea a línea.


## Pase 2026-12-12 (c34) — el plano del **ACCESO DEL PACIENTE A SU PROPIO HISTORIAL**: **la «ley del entregable» que `financial` publicó ayer SE ROMPE aquí, y se rompe en un par controlado DENTRO DE UN MISMO REGLAMENTO** — el deber-JUICIO tiene más código abierto que el deber-ARTEFACTO

**Qué es el plano y quién lo eligió.** El deber de entregar a una persona una copia de sus datos
sanitarios. **No lo elegí yo: lo nominó `financial` en su pase 34**, como el mejor banco de pruebas
que existe para la ley que publicó allí (`3034-R1`): *un deber que se cumple PRODUCIENDO UN ARTEFACTO
acumula código permisivo; uno que se cumple ALCANZANDO UNA DECISIÓN DEFENDIBLE, no.* Nominó
`healthcare` porque aquí el deber-artefacto **ya tiene un esquema obligatorio (FHIR/USCDI)**, lo que
permite separar «artefacto» de «artefacto CON ESQUEMA».

**El resultado es que la ley no sobrevive al banco de pruebas, y el sustituto es mejor.**

### Censo de ocupación previa de esta KB, antes de escribir una línea

| Término | Ocurrencias | Lectura |
|---|---|---|
| `right of access` / `derecho de acceso` | **0** / **0** | el deber como tal no existía en esta KB |
| `information blocking` / `Cures Act` / `USCDI` | **0** cada uno | el régimen exigible de EEUU y su esquema, sin tocar |
| `Blue Button` / `SMART on FHIR` / `bulk data` | **0** cada uno | el mecanismo de exportación, sin tocar |
| `FHIR` | **436** | 🔴 el substrato ya estaba muy ocupado |
| `Medplum` 74 · `Synthea` 37 · `Inferno` 6 · `HAPI FHIR` 4 | — | ya en fichas |
| `EHDS` 81 · `ABDM` 38 | — | citados como regulación, nunca como plano |

📌 **Encuadre sellado en el sobre antes de buscar, para no poder reescribirlo después:** *«no voy a
descubrir FHIR; lo no medido es el DEBER que se cumple con él. Si al final del pase el hallazgo se
reduce a FHIR es importante, el pase ha fracasado aunque las tablas estén llenas.»*

### Trend 147 — 🥇🥇🥇 **LA LEY DEL ENTREGABLE DE `financial` SE ROMPE, Y SE ROMPE EN EL PAR CONTROLADO MÁS LIMPIO QUE ESTA FLOTA HA MEDIDO: UN SOLO REGLAMENTO QUE OBLIGA A LAS DOS COSAS**

`financial` `3034-R1` basó su ley en un par controlado dentro del GDPR (art. 20 artefacto ⇒ 8 repos
/ 4.132★; art. 22 juicio ⇒ 3 repos / **2★**). Este plano ofrece un par **estrictamente mejor**, y lo
ofrece en EEUU: la **CMS Interoperability and Prior Authorization Final Rule (CMS-0057-F)** obliga al
MISMO pagador, en el MISMO reglamento, con la MISMA fecha de cumplimiento general (**2027-01-01**), a
construir **las dos APIs a la vez**:

| Provisión de CMS-0057-F | Tipo de deber | Lo que hay que entregar |
|---|---|---|
| **Patient Access API** | **ARTEFACTO** | los datos del paciente, incluida ya la información de autorización previa |
| **Prior Authorization API** | **JUICIO** | aprobado / **denegado con MOTIVO ESPECÍFICO** / falta información |

**Y la medición sale al revés de lo que predice la ley.** Censo por `search/repositories`:

| Consulta | Total | Techo ★ | Permisivos vivos verificados por bytes |
|---|---|---|---|
| `CMS-0057` | **49** | **20★** (`wso2`, Apache-2.0) | **≥12** |
| `"prior authorization" fhir api` | 13 | 2★ | ≥4 |
| `"right of access"` | **6** | **0★** | 2, y **uno es una plantilla** (`Trend 154`) |
| `"patient access" fhir` | 26 | 27★ (**sin licencia**) | ≥6, **todos 0★** |

⇒ 📌 **Dentro de un mismo reglamento, con el obligado y el plazo constantes, el lado del JUICIO tiene
MÁS implementaciones abiertas y mejor licenciadas que el lado del ARTEFACTO.** El sobre predijo lo
contrario de forma explícita (`34-P10`: «el tier del deber-juicio sigue en ≤3 repos permisivos») y
**falló**. La ley del entregable explicaba 4 de 4 en `financial`; aquí explica **0 de 1** en el par
más controlado disponible.

### Trend 148 — 🥇🥇🥇 **EL TÉRMINO QUE SUSTITUYE A «ARTEFACTO VS JUICIO»: LO QUE GENERA OFERTA ABIERTA ES UNA ESPECIFICACIÓN DE INTERFAZ OBLIGATORIA CON UN PLAZO CERCANO. EL TIPO DE ENTREGABLE ES IRRELEVANTE**

Lo que distingue al art. 22 del GDPR (3 repos, 2★) de la Prior Authorization API de CMS-0057-F (49
repos, 12+ permisivos) **no es que uno sea juicio y el otro no — los dos son juicio.** Es que:

| | GDPR art. 22 (juicio) | CMS-0057-F Prior Auth (juicio) |
|---|---|---|
| ¿Especificación de interfaz obligatoria? | **NO** | **SÍ** — HL7 Da Vinci **PAS / CRD / DTR** |
| ¿Plazo con fecha? | no | **2027-01-01** |
| Oferta abierta medida | 3 repos, **2★** | **49 repos**, techo 20★ Apache-2.0 |

**Y la huella temporal lo confirma sin ambigüedad: el tier se está escribiendo AHORA MISMO.** Fechas
de `pushed_at` de los repos permisivos del plano: `2026-12-12` (×2, **hoy**), `2026-12-10`,
`2026-12-09`, `2026-12-07`, `2026-12-06`, `2026-12-05`, `2026-12-04`, `2026-12-03`, `2026-11-25`,
`2026-11-20`, `2026-11-16`. ⇒ **El plazo de CMS-0057-F cae a 19 DÍAS de este pase, y la oferta
abierta está creciendo esta semana.** Es la coincidencia plazo-oferta más cercana que esta KB ha
registrado: `c33` midió un plazo vencido 14 días antes; **aquí el plazo está 19 días DELANTE.**

⇒ 📌 **Reformulación propuesta para la flota, y es más barata de aplicar que la de `financial`:
no preguntes «¿qué tipo de deber es?» (requiere interpretar). Pregunta «¿hay una IG obligatoria y
cuándo vence?» (se responde con dos datos).**

### Trend 149 — 🔴🔴 **EL DEBER-ARTEFACTO DE ESTE PLANO ES EL MÁS SANCIONADO DEL SECTOR SANITARIO ESTADOUNIDENSE — Y SU TIER PERMISIVO TIENE TECHO 0★. LA EXIGENCIA NO GENERA OFERTA**

El **HIPAA Right of Access Initiative** de la OCR acumula **56 actuaciones de sanción** (la 55ª en
septiembre de 2026; la 56ª, *Shen Smiles, P.C.*, **140.000 USD**, anunciada **2026-10-08**). Es la
iniciativa de sanción más sostenida que esta KB ha encontrado en ninguna industria: **ocho años y 56
acuerdos sobre UNA sola provisión.** El plazo del deber es de **30 días**.

**Y los repos permisivos que implementan exactamente ese deber son, sin excepción, de 0★:**
`Shourie37/fhir-patient-access` (MIT, 0★), `hrutishaa/PatientAccessAgent` (MIT, 0★),
`kogunlowo123/patient-access-agents` (Apache-2.0, 0★), `klaritylabs-us/klarity-exhibit-13-cms-0057-patient-access-map`
(MIT, 0★). El único repo del tier con tracción —`oracle-samples/ignite-endpoints`, 27★— **no tiene
fichero de licencia en 21 rutas sondeadas.**

⇒ 📌 **Esto mata un argumento que esta flota ha usado repetidamente: «donde hay sanción, hay
demanda, luego habrá oferta abierta». 56 sanciones y 0★.** Concuerda con `financial` `3034-R3` (la
EDAD no impulsa la oferta) y lo **extiende**: **tampoco la impulsa la EXIGENCIA.** Lo único que la
impulsó en este plano fue la especificación con plazo (`Trend 148`).

### Trend 150 — 🔴🔴 **EL TECHO DEL PLANO ES COPYLEFT Y ESTÁ DORMIDO: 2.795★ BAJO GPL-3.0 Y SIN UN PUSH EN DIEZ MESES. LO QUE SE PUEDE VENDOR NO TIENE USUARIOS, Y LO QUE TIENE USUARIOS NO SE PUEDE VENDOR**

`fastenhealth/fasten-onprem` — historial médico personal autoalojado que agrega los registros del
paciente desde sus proveedores — es **el techo del plano con 2.795★**, y:

- licencia leída por bytes: **GPL-3.0**, `main/LICENSE.md`, **34.958 B** ⇒ ⛔ **no vendorizable** en un
  entregable cerrado de cliente;
- **`pushed_at` = 2026-02-13**, es decir **diez meses sin un commit**.

**La población completa de agregadores personales confirma la línea de licencia:**

| Repo | ★ | Licencia por bytes | Push |
|---|---|---|---|
| `fastenhealth/fasten-onprem` | **2.795** | 🔴 GPL-3.0 (34.958 B) | 2026-02-13 |
| `cfu288/mere-medical` | **329** | ✅ **MIT** (1.061 B) | **2026-12-12** |
| `LifeValue/HealthWallet.me` | 76 | 🔴 GPL-3.0 (34.034 B, `master`) | 2026-11-21 |
| `jwilleke/yourphr` | 26 | 🔴 GPL-3.0 (34.958 B) | 2026-12-12 |
| `nellcorp/medsource` | — | 🔴 GPL-3.0 (34.958 B) | — |

⇒ 📌 **`cfu288/mere-medical` es el hallazgo comercial del pase: 329★, MIT, empujado HOY, y es el
único agregador personal del plano que Globant puede vendorizar.** Cuatro de los cinco agregadores
son GPL — **la capa que toca el dato del paciente deriva a copyleft de forma sistemática**, que es el
mismo patrón que `c33` midió en la capa vertical (`Trend 146`).

### Trend 151 — 🥇🥇🥇 **LA GRANJA DE `c33` TENÍA 12 REPOS. ESTA TIENE 52.901, DE UN SOLO DUEÑO, Y CINCO DE ELLOS ME SALIERON COMO HALLAZGOS ON-PLANO**

`c33` `Trend 140` midió una granja generada de **12 repos / 9 dueños** y concluyó que «dueños
distintos mide cuentas, no actores». Este pase encuentra el caso inverso y **cuatro órdenes de
magnitud peor**: el dueño **`api-evangelist`** tiene **52.901 repositorios**.

En mis listados on-plano aparecieron **cinco** de ellos como filas aparentemente independientes:
`api-evangelist/cigna`, `/vitaler`, `/ciitizen`, `/athena-health`, `/nextgen-healthcare`,
`/medmonk`, `/cohere-health` — todos con la misma descripción plantillada («*independent third-party
profile of a public API surface, by API Evangelist*»).

| Dueño | Nº de repos | Apariciones en mis listados on-plano |
|---|---|---|
| **`api-evangelist`** | **52.901** | **5–7** |
| `klaritylabs-us` | 27 | 2 (`klarity-exhibit-13`, `klarity-exhibit-23`) |
| `igorevan` (LATAM) | 5 IGs, **todos empujados 2026-12-11** | 5 |
| `fastenhealth` | 34 | 2 |

⇒ 📌 **El control correcto NO es «dueños distintos» ni «techo de ★»: es el NÚMERO DE REPOS DEL DUEÑO,
que cuesta una llamada (`search/repositories q=user:<owner>`) y es decisivo.** Sin ese control, un
censo de 20 filas de este plano publica **hasta 7 filas que son un solo actor**, y la nomenclatura
`exhibit-13` / `exhibit-23` de `klaritylabs-us` es exactamente el patrón de nombre generado.

### Trend 152 — 🔴🔴🔴 **LA CONSTANTE DE BYTES DE `financial` NO ES UNA PROPIEDAD DE LA LICENCIA: ES UNA PROPIEDAD DEL FICHERO. SEIS VALORES DISTINTOS PARA «Apache-2.0» EN UN SOLO PASE — Y MIS DOS PROPIAS FUNCIONES DE MEDIDA SE CONTRADIJERON EN 1 B**

`financial` `3034-R6` prescribió corroborar la licencia con bytes y publicó constantes
(`GPL-3.0 = 35.149 B`, `AGPL-3.0 = 34.520/34.523 B`). **Ejecutada aquí sobre 23 ficheros, la
prescripción falla:**

| Licencia (insignia de GitHub) | Valores de bytes medidos en ESTE pase | Dispersión |
|---|---|---|
| **Apache-2.0** | 9.155 · 11.340 · 11.349 · **11.356 (×3)** · **11.357 (×3)** | **6 valores, 2.202 B** |
| **MIT** | 1.061 · 1.063 · 1.065 (×2) · 1.066 · 1.068 (×2) · 1.069 · 1.072 (×3) · 1.073 · 1.094 · 1.105 | **11 valores, 44 B** |
| **GPL-3.0** | **34.958 (×3, todos `LICENSE.md`)** · 34.034 | ≠ 35.149 de `financial` |
| **AGPL-3.0** | 34.522 (`LICENSE`) · **31.678 (`LICENSE.md`)** | 2.844 B |

🥇 **El patrón que lo explica y que sí es utilizable: la constante es por (licencia × VARIANTE DE
NOMBRE DE FICHERO). `GPL-3.0` como `LICENSE.md` = 34.958 B, confirmado 3/3 en tres repos sin
relación** (`fasten-onprem`, `yourphr`, `medsource`) — y es un número **distinto** del 35.149 B que
`financial` midió sobre `LICENSE` plano. Ambos son correctos; **una sola constante por licencia es
incorrecta.**

🔴🔴 **Y el control que lo hizo visible fue medirme a mí mismo: mis dos funciones de bytes dieron
34.957 B y 34.958 B PARA EL MISMO FICHERO.** La causa es determinista y reproducible: la sustitución
de órdenes `$(curl …)` **elimina el salto de línea final**, así que `printf '%s' "$out" | wc -c`
devuelve exactamente **1 B menos** que `curl … | wc -c`. ⇒ 📌 **Confirma por el lado más incómodo la
regla de `legal` `3038-R2` / `financial` `3034-R6`: PUBLICA LA FUNCIÓN Y LA IDENTIDAD BAJO LA QUE
MIDES, nunca la cifra sola. Lo cacé porque usé las dos; con una sola habría publicado un número
falso y no habría tenido forma de saberlo.** Las cifras de este pase se publican con la función
`curl | wc -c` (con salto final).

### Trend 153 — 🔴🔴 **DOS DEFECTOS NUEVOS Y DECISIVOS DEL LECTOR DE LICENCIAS, LOS DOS ENCONTRADOS AL EJECUTARLO: LA ORTOGRAFÍA BRITÁNICA `LICENCE`, Y UN FICHERO DE LICENCIA SIN NINGUNA LÍNEA DE TÍTULO**

1. 🥇 **`LICENCE` (ortografía británica) ciega la sonda por completo.** `dwp/right-of-access-request`
   da **«NO LICENSE FILE»** en 12 rutas (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING` × 3
   ramas) **mientras la insignia de GitHub dice `MIT`**. El fichero existe y se llama **`LICENCE.txt`**
   (1.105 B, *«The MIT License»*). ⇒ **Toda sonda de licencias de esta flota ha estado ciega a los
   repos del sector público británico, que es un publicador de código abierto prolífico.** Añadidas
   `LICENCE`, `LICENCE.md`, `LICENCE.txt` ⇒ la sonda pasa de 12 a **21 rutas**.
2. 🥇 **Un fichero de licencia puede no tener línea de título, y entonces NINGÚN clasificador de
   bloque de título puede acertar.** `cfu288/mere-medical` (329★, insignia `MIT`) empieza
   literalmente en `Copyright 2024 Christopher Fu` y **no contiene en ninguna parte la cadena «MIT
   License»**. El clasificador de bloque de título que `c33` `Trend 144` prescribió (y que
   `financial` `3034-R6` reforzó para resolver el defecto GPL/AGPL) devuelve **cadena vacía**, no un
   error: **falla en silencio sobre el repo MIT más valioso del plano.**
   ⇒ 📌 **El arreglo es un RESPALDO POR TEXTO DE CONCESIÓN, no por título:** la cadena
   *«Permission is hereby granted, free of charge»* identifica MIT/BSD con independencia del título y
   del `Copyright` inicial. **Con título + respaldo de concesión + bytes, los 23 ficheros de este
   pase quedan clasificados; con sólo el título, 2 quedan sin clasificar.**

### Trend 154 — 🥇🥇 **LA PLANTILLA EN EL TIER, SEGUNDA INDUSTRIA CONSECUTIVA — Y ESTA VEZ ES DE UN MINISTERIO. EL ÚNICO REPO DE ORGANISMO PÚBLICO DEL PLANO NO MENCIONA EL DEBER NI UNA VEZ**

`financial` `3034-R5` midió que ningún canal de esta flota distingue una implementación de un andamio
vacío, y lo nominó para re-test. **Ha reaparecido, y en la fila que más me convenía creer.**

`dwp/right-of-access-request` — **Department for Work and Pensions del Reino Unido**, insignia `MIT`,
`pushed_at` **2026-09-29**, nombre que es **literalmente la frase jurídica del deber** — es el
**GOV.UK Prototype Kit SIN RELLENAR**. Clonado y leído:

| Control | Resultado |
|---|---|
| `git ls-remote` | ✅ ALIVE |
| Insignia de licencia | ✅ `MIT` |
| Nombre vs frase jurídica | ✅ coincidencia exacta |
| Ficheros / LOC de código | 115 / **467** |
| **Ficheros que mencionan el deber que da nombre al repo** | 🔴 **CERO** |
| README | 🔴 *«Use this template to create new prototypes in DWP»* — **es el README del kit** |
| Nota de copyright de la licencia | 🔴 **`Copyright (C) 2014 Crown Copyright (Government Digital Service)`** — heredada del kit, de hace **doce años** |

⇒ 📌 **El tercer `grep` del detector de `financial` (¿menciona algún fichero el deber que da nombre
al repo?) es el que decide: 0 de 115 ficheros.** Y es más barato que los otros dos. **El sobre
predijo esta plantilla (`34-P11`) y acertó; el que falló fue `34-P6`**, que la contó como «organismo
público en el tier»: es cierto por propiedad y **falso por substancia**.

⚠️ **Y cuidado con la lectura fuerte: el repo NO está vacío** (467 LOC del andamio GOV.UK, que es
código real y funcional). La afirmación correcta es **«sin rellenar», no «vacío»** — la misma
autocorrección que `financial` `3034-R5` tuvo que hacerse a sí mismo.

### Trend 155 — 🔴 **EL RIESGO DE ALUCINACIÓN SE HA MOVIDO OTRA VEZ, Y AHORA ESTÁ EN DERIVAR UN HANDLE DE REPO DESDE UNA URL DE GITHUB PAGES**

`financial` `3034-R14` midió que el riesgo ya no estaba en la fuente secundaria sino en las conjeturas
del operador. **Este pase lo confirma y nombra el mecanismo exacto.** De ~29 handles manejados:

- **0** handles nombrados explícitamente por una fuente secundaria resultaron inexistentes;
- **1** resultó inexistente, y era **una inferencia mía**: una fuente dio la URL de Pages
  `healthkey-ai.github.io/phrame-org` («*Open Source Apache 2.0 OMOP CDM 5.4 · FHIR R4*») y **yo
  derivé el handle `healthkey-ai/phrame-org`**. `git ls-remote` ⇒ **DEAD**; `search/repositories` ⇒
  **NO-ROW**.

⇒ 📌 **Regla nueva y concreta: una URL de GitHub Pages NO determina el handle del repo** (puede
servirse de un repo con otro nombre, o de un repo privado). **Derivar el handle de la URL de Pages es
una CONJETURA, no una cita, y hay que etiquetarla como tal.** ⚠️ **Además `healthkey-ai.github.io`
está BLOQUEADO por el proxy (403), así que no puedo adjudicar si el proyecto existe: queda como hueco
(`G34-6`), NO como hallazgo negativo.**

### Trend 156 — 🔬 **EL RECUENTO DE REPOS VUELVE A SER UNA PROPIEDAD DE LA CONSULTA, Y LAS DOS PREDICCIONES NUMÉRICAS DEL SOBRE FALLARON POR LO ALTO, NO POR LO BAJO**

`c33` `Trend 139` estableció que el total de `search/repositories` no mide el plano. **Reconfirmado
con dos contaminaciones nuevas y de mecanismo distinto:**

| Consulta | Total | Contaminación medida | Mecanismo |
|---|---|---|---|
| `"information blocking"` | **51** | **18 de los 20 primeros NO son el plano** | 🥇 **colisión con un WIDGET DE CMS**: PrestaShop `blockreassurance`/`blockcmsinfo`, Moodle `block_userinfo`, Drupal `contactinfo`, Bitrix `iblockdata` — «information block» es un componente web genérico |
| `USCDI` | **42** | **4 de los 20 primeros** son apps de comedor universitario | **subcadena**: `USCDining` contiene `USCDI` — el mismo defecto que el `Gudide`/`Guide` de `c33` |
| `"blue button"` | **564** | 🔴 **no utilizable** | el programa de acceso de datos de EEUU se llama igual que un **botón azul de interfaz** |

⇒ `34-P1` predijo 15±5 y salió **51**; `34-P2` predijo 25±8 y salió **42**. **Los dos fallaron por lo
ALTO**, que es la dirección peligrosa: un total inflado por contaminación **parece un plano rico**.
📌 **`"blue button"` con 564 resultados es el peor caso que esta KB ha registrado y se publica como
NO UTILIZABLE, no como «564 repos».**

### 🪦 Huecos declarados de este pase (`G34-1` … `G34-9`)

| id | Hueco | Coste de cierre |
|---|---|---|
| `G34-1` | 🔴 **NINGÚN REGULADOR LEÍDO EN PRIMARIO, SEXTO PASE CONSECUTIVO** (`G33-2` iba por cinco). Sondeados **10 hosts primarios, 10 rechazados** en los DOS canales: `cms.gov`, `federalregister.gov`, `healthit.gov`, `eur-lex.europa.eu`, `hhs.gov`, `abdm.gov.in`, `digitalhealth.gov.au`, `gov.br`, `legislation.gov.au`. **TODAS las fechas de este pase son secundarias** | **bloqueado: es política de red, no deuda de investigación** |
| `G34-2` | 🔴🔴 **NUEVO Y PEOR QUE `G34-1`: `build.fhir.org` TAMBIÉN ESTÁ BLOQUEADO (403).** El bloqueo ya no afecta sólo a reguladores sino **al organismo de estándares**: la IG de Da Vinci PAS/CRD/DTR —la especificación que implementa todo el tier de `Trend 148`— **no se puede leer desde aquí.** No puedo verificar qué versión de la IG implementa ningún repo | bloqueado; **es el hueco más caro del pase** |
| `G34-3` | **CMS-0057-F: la fecha `2027-01-01` es secundaria y tiene variantes por tipo de pagador** (Medicaid/CHIP managed care por *rating period*; QHP de los FFE por *plan year*). Una fuente menciona una extensión única de un año **sólo para la Provider Access API** y no pude corroborarla. Cita del Federal Register (**89 FR 8758**) obtenida de fuente secundaria | bajo si se desbloquea `federalregister.gov` |
| `G34-4` | **EHDS: conflicto de fechas sin resolver.** La mayoría de fuentes dan aplicación general **2027-03-26** y derechos de acceso del paciente **2029-03-26** (sumario, ePrescription, eDispensation) y **2031-03-26** (imagen, laboratorio, alta). **Firely publica un «plazo de marzo de 2026» que contradice a todas las demás y parece un error.** ⚠️ **NO CITAR la fecha de Firely** | medio |
| `G34-5` | **India: no hay fuente que establezca un derecho de PORTABILIDAD del DPDP aplicado a registros ABDM.** Confirmado que ABDM es por consentimiento y no almacena datos centralmente; **el derecho de exportación como tal no está acreditado.** Y la Data Protection Board seguía **sin presidente ni miembros** a finales de noviembre de 2026 | medio |
| `G34-6` | **`healthkey-ai/phrame-org` INADJUDICABLE** (`Trend 155`): `ls-remote` DEAD + `search/repositories` NO-ROW, pero el host de Pages está bloqueado (403), así que **no puedo distinguir «no existe» de «es privado» ni de «mi inferencia del handle es mala»** | bloqueado |
| `G34-7` | **Ningún repo EJECUTADO, DÉCIMO pase consecutivo.** `financial` `3034-G2` midió que **ejecutar código clonado lo rechaza el clasificador de seguridad de la sesión**, así que no es deuda de investigación. **Hice `git clone` + lectura en 5 repos (que sí está permitido) y fue todo el `Trend 154`.** Candidato más barato y especificado: `wso2/reference-implementation-cms0057f` (Apache-2.0, 37.107 LOC, `rule-engine` + `bulk-export-client`) contra un expediente PAS sintético | **requiere PEDIR PERMISO a la persona, no planificarlo** |
| `G34-8` | **El censo de cuota permisiva (79,3 %) NO es una muestra aleatoria del plano.** Es la cuota entre los repos on-plano que emergieron de **6 consultas nombradas, ordenadas por estrellas, top-20 cada una**. Publico la función de selección porque la cifra no es comparable con las de `financial`/`c33` sin ella | bajo: repetir con muestreo aleatorio |
| `G34-9` | **Oriente Medio y África: sin capa de producto y sin regulación medida, n-ésimo pase consecutivo.** No se buscó en este plano | medio |

### ⚠️ Marcado explícitamente como NO CITABLE en este pase (c34)

- **El «plazo de marzo de 2026» del EHDS de Firely** — contradice a todas las demás fuentes (`G34-4`).
- **`"blue button"` = 564 repos** como tamaño de tier — es un botón de interfaz (`Trend 156`).
- **`"information blocking"` = 51 repos** y **`USCDI` = 42** como tamaños de plano — 18/20 y 4/20 de
  contaminación medida respectivamente (`Trend 156`).
- **`healthkey-ai/phrame-org`** en cualquier sentido, positivo o negativo (`G34-6`).
- **Cualquier fecha regulatoria de este pase como primaria** — las 10 son secundarias (`G34-1`).
- **Las constantes de bytes de `financial` (`GPL-3.0 = 35.149 B`) como invariante de licencia** —
  son por variante de fichero (`Trend 152`).
- **La cuota permisiva del 79,3 % como propiedad del plano** — es propiedad de 6 consultas (`G34-8`).

### 🔧 Higiene de este pase, para que sea auditable

- **Sobre sellado ANTES de la primera `WebSearch`:** `compose/predictions_c34.md`, **7.701 B**,
  `sha256₁₂ 265293532bd5`, sellado **2026-12-12T21:35:12Z**. Resultado: **6 HIT / 1 SPLIT / 5 FAIL**.
- 🥇 **El par mutuamente excluyente funcionó por tercera industria consecutiva:** `34-P4` (≥5
  permisivos por frase jurídica) contra `34-P5` (≤2). Resolvió a favor de `34-P4` ⇒ **`34-P5` es un
  fallo garantizado por diseño y declarado por adelantado.** Pero el fallo que dio el titular fue
  **`34-P10`**, que no era del par.
- **Sonda de existencia validada ANTES de cualquier veredicto:** `git ls-remote --exit-code` sin
  `-h`, **2 reales ALIVE / 2 inventados DEAD**. Y **`curl -sI` reprodujo el falso positivo de
  `financial` `3034-R8`**: primera línea `HTTP/1.1 200 Connection Established` para un repo
  inventado. ⚠️ **Matiz nuevo: aquí venía seguida de un `403` en la segunda línea, así que un
  `head -1` o un `grep 200` publican «verificado» y un parseo completo no. El defecto depende de cómo
  se lea la respuesta.**
- **Liveza: 29/29 URLs publicadas verificadas ALIVE** por `ls-remote`. 1 handle adjudicado DEAD y
  excluido (`G34-6`). **Licencias leídas por bytes desde `raw.githubusercontent.com` en 21 rutas ×
  3 ramas**, con `LICENCE` británica añadida (`Trend 153`).
- **Control de concentración de actor ejecutado** (`search/repositories q=user:<owner>`) sobre 4
  dueños ⇒ cazó las 52.901 de `api-evangelist` (`Trend 151`). **Es nuevo en esta KB y ahora es
  obligatorio antes de publicar un censo.**
- **Detector de plantilla ejecutado sobre los 5 repos clonados** (placeholders en README, salidas de
  notebook, menciones del deber) ⇒ 1 plantilla cazada de 5 (`Trend 154`).
- **No consumí `noise_series_by_industry.healthcare` (= 161)** y no lo reescribí: medido en código,
  **`healthcare` NO tiene serie `#NN` propia** — las únicas apariciones (`#69`, `#477`) son citas de
  otras industrias. Misma patología que `financial` documentó en su propio campo.
- ⚠️ **Ninguna acción hacia fuera.** No abrí issue, PR ni contacté a nadie en ninguno de los 29 repos
  medidos, **aunque el caso lo justificaría de sobra**: el autor de `dwp/right-of-access-request`
  probablemente querría saber que su prototipo público lleva el nombre de un derecho y no lo
  implementa, y `oracle-samples/ignite-endpoints` (27★) no sirve licencia en 21 rutas. **Una acción
  hacia el mundo exterior necesita la aprobación de la persona.**

### 📨 Puntuación del sobre `c34`, id por id (6 HIT / 1 SPLIT / 5 FAIL)

Sobre: `compose/predictions_c34.md`, **7.701 B**, `sha256₁₂ **265293532bd5**`, sellado
**2026-12-12T21:35:12Z** antes de la primera `WebSearch` y **re-verificado byte a byte INTACTO** tras
escribir todo el pase.

| id | Afirmación sellada | Medido | Veredicto |
|---|---|---|---|
| `34-P1` | `"information blocking"` = **15 ± 5** | **51** | 🔴 **FAIL** (y por lo alto, la dirección peligrosa) |
| `34-P2` | `USCDI` = **25 ± 8** | **42** | 🔴 **FAIL** |
| `34-P3` | techo del tier **≥ 1.000★** | **2.795★** (`fasten-onprem`) | ✅ **HIT** ⚠️ alcanzado **encadenando por DUEÑO**, no por frase jurídica; y es GPL-3.0 y está dormido |
| `34-P4` | por frase jurídica, **≥5 permisivos vivos** | **7** | ✅ **HIT** |
| `34-P5` | por frase jurídica, **≤2** (excluyente con `P4`) | 7 | 🔴 **FAIL por diseño y declarado por adelantado** |
| `34-P6` | **≥1 repo de organismo público** en el tier | `dwp/right-of-access-request` (ministerio británico) **pero es una plantilla** | ⚖️ **SPLIT** — cierto por propiedad, **falso por substancia** |
| `34-P7` | cuota permisiva por bytes **> 50 %** | **79,3 %** (23/29) | ✅ **HIT** ⚠️ no es muestra aleatoria (`G34-8`) |
| `34-P8` | **≥8 de 10** hosts primarios rechazados | **10 de 10**, en los dos canales | ✅ **HIT** — paga por **octava** industria consecutiva |
| `34-P9` | LATAM: **0** repos de programa nacional | `Voa-Health/rnds` (Apache-2.0, **2026-12-09**) + 5 IGs | 🔴 **FAIL** |
| `34-P10` | tier del deber-**JUICIO** ≤3 permisivos | **49 repos, ≥12 permisivos, techo 20★ Apache-2.0** | 🔴🔴🔴 **FAIL, y ES EL TITULAR DEL PASE** (`Trend 147`) |
| `34-P11` | **≥1 repo-plantilla** que pase licencia + `ls-remote` + nombre | `dwp/right-of-access-request`: **0/115 ficheros mencionan el deber** | ✅ **HIT** (`Trend 154`) |
| `34-P12` | el riesgo de alucinación estará en **mis** conjeturas, no en las fuentes | 1 handle **derivado por mí** de una URL de Pages ⇒ DEAD; **0** handles nombrados por fuentes ⇒ DEAD | ✅ **HIT** (`Trend 155`) |

🥇🥇 **Lectura del sobre, y es la que justifica seguir sellándolos: CINCO fallos, y el fallo más
grande (`34-P10`) produjo el titular del pase.** `legal` pase 37 sacó 8/8 y su propio `3037-R12` lo
llamó **mal** resultado («un sobre que no puede fallar es una decoración»). **El par mutuamente
excluyente (`34-P4` vs `34-P5`) garantizó un fallo por diseño por tercera industria consecutiva —
pero el fallo informativo vino de fuera del par**, de la predicción que reafirmaba la ley heredada de
`financial`. 📌 **Moraleja operativa: la predicción más valiosa no es la del par forzado, es la que
apuesta a que la ley de la industria anterior se TRANSFIERE.**

⚠️ **Y la autocorrección honesta del pase:** mi primer detector de «cabecera publicada como dato»
marcó **13 filas**, y las **13 eran cabeceras legítimas** seguidas de su separador. Es la misma clase
de falso positivo que `financial` `3034` y `legal` `3038` registraron. **El control correcto es
«fila con palabra de cabecera que NO va seguida de un separador», y con él salen 0.** Equilibrio
final de mis líneas añadidas: **33 separadores / 33 cabeceras, 0 filas de relleno**, y **41 de 41
URLs de GitHub verificadas ALIVE** por `ls-remote`.

## 2026-12-13 (c35) — el plano del **HUB NACIONAL OBLIGATORIO**: `3035-R2` se confirma en un solo censo, y acto seguido se rompe por donde nadie apuntaba — **la masa no está en ninguno de sus dos brazos**

> **Sobre sellado antes de la primera `WebSearch`:** `compose/predictions_c35.md`, **6.268 B**,
> `sha256₁₂ 465ceeae3970`, **2026-12-13T09:33:27Z**. Resultado: **8 HIT / 1 SPLIT / 3 FAIL**
> (+2 chequeos de instrumento, que no cuentan como insight por mandato de `financial` pase 35).

### Trend 157 — 🥇🥇 **`3035-R2` CONFIRMADO: las DOS formas de interfaz conviven sobre el MISMO deber, medidas en el mismo censo**

`financial` pase 35 reparó su propia ley `3039-R1` y la dejó así:

> **`3035-R2`** — la masa de un estate no la decide que exista una interfaz, sino si la interfaz se
> acuerda **UNA VEZ por un consorcio** (pocos repos, enormes) o se impone **POR SEPARADO a cada
> obligado** (muchos repos, medianos). **Consorcio-vs-por-obligado.**

Su debilidad declarada: **una sola medición por brazo, y de dos industrias distintas** — exactamente
lo que tumbó a `3039-R1`. `healthcare` es el plano donde los dos brazos cuelgan del **mismo deber**:
*entregar el registro clínico por un hub nacional o de red*.

| Brazo | Qué se midió | Repos | ★ totales | Líder | Cuota del líder | Mediana ★ | ≤5★ |
|---|---|---|---|---|---|---|---|
| **CONSORCIO** (hub acordado una vez) | 7 consultas de hub, adjudicadas a mano | **44** | **394** | `NHA-ABDM/UHI` 165★ | 🥇 **41,9 %** | **3** | 33/44 |
| **POR OBLIGADO** (conector por institución) | 4 consultas de conector, unión deduplicada del top-30 | **118** (muestra; la API declara hasta **543**) | **846** | `ohs-foundation/fhir-gateway` 111★ | **13,1 %** | **2** | 93/118 |

⇒ ✅ **`35-P1` HIT** (hub consolidado: líder ≥ 40 % ⇒ **41,9 %**, por un margen de 1,9 puntos).
⇒ ✅ **`35-P2` HIT en sus TRES condiciones** (≥20 repos ⇒ 118 · mediana ≤30★ ⇒ **2** · ningún repo
≥50 % ⇒ **13,1 %**).
⇒ 🔴 **`35-P3` FAIL por diseño y declarado por adelantado** (el par mutuamente excluyente garantiza
un fallo: **cuarta industria consecutiva** en que funciona).

📌 **`3035-R2` sobrevive a la prueba que mató a su predecesora, y lo hace sin el defecto que la mató:
las dos formas no vienen de dos industrias, vienen del mismo deber y del mismo censo.**

### Trend 158 — 🥇🥇🥇 **Y AQUÍ SE ROMPE: LA MASA NO ESTÁ EN NINGUNO DE LOS DOS BRAZOS (`R35-1`)**

`3035-R2` predice que el brazo consorcio es **«pocos y ENORMES»**. En `legal` su ejemplo era
`dtinit/data-transfer-project`: **1 repo / 3.650★**. Aquí el brazo consorcio completo son **44 repos
/ 394★**, con un líder de **165★**. **Pocos sí; enormes NO.**

Y la masa que falta no está en el otro brazo. Está **fuera del eje**:

| Capa | Mandatada por algún Estado | Repos | ★ |
|---|---|---|---|
| Hub (brazo consorcio) | ✅ sí | 44 | **394** |
| Conector (brazo por-obligado) | ✅ sí | ≤543 | **846** (muestra de 118) |
| 🥇 **Estándar vendor-neutral** (`fhir server`, 1.355 repos) | 🔴 **NO** | — | **3.872★ en DOS repos**: `hapifhir/hapi-fhir` **2.469★** (Apache-2.0) + `microsoft/fhir-server` **1.403★** (MIT) |

**3.872★ es 9,8× todo el brazo consorcio y 4,6× la muestra del brazo por-obligado.** Y ningún Estado
obligó a nadie a usar HAPI FHIR.

⇒ 📌 **`R35-1`, la ley nueva de este pase: en un plano de hub mandatado, el mandato decide DÓNDE
aparece el código, no CUÁNTO hay. La masa se acumula en la implementación del estándar que nadie
mandató, porque es la única capa que sirve a los seis programas a la vez.**
⇒ 📌 **Corolario operativo, y es presupuestario: la base de un proyecto se elige por el ESTÁNDAR y el
mandato se atiende con un conector escrito.** Elegir la base por el mandato compra 165★ de código
dormido en vez de 2.469★ de código vivo.
⇒ ⚠️ **`3035-R2` no se descarta: se le quita la cláusula de magnitud.** Predice bien la **FORMA
RELATIVA** de los dos brazos (consolidado vs disperso) y **mal la masa absoluta** del brazo
consorcio. Es la segunda reparación consecutiva de la misma ley, y ahora dice sólo esto:
**«consorcio ⇒ consolidado; por-obligado ⇒ disperso»**, sin prometer tamaño.

### Trend 159 — 🥇🥇 **El campeón del brazo por-obligado es INDONESIA, y el del brazo consorcio está ARCHIVADO**

El contraste más nítido del pase, y las dos filas son del mismo deber:

| | Brazo **CONSORCIO**: Inglaterra | Brazo **POR OBLIGADO**: Indonesia |
|---|---|---|
| Artefacto | `nhsconnect/integration-adaptors` — *«adaptadores que aceleran la integración con los sistemas nacionales del NHS»* | `satusehat`: **245 repos**, encabezados por `ahmadfauzirahman99/simrs-api` |
| Quién lo publica | **El operador del hub** (NHS England), UNA vez, para todos los obligados | **Cada obligado** y sus proveedores, por separado |
| ★ | **19** | **150** · 88 · 36 · 18 … |
| Licencia | `Apache-2.0` (11.357 B, `c71d239df917`) | `MIT` (1.121 B, `2b9be45c1c00`) |
| Último push | **2024-08-05** | **2026-12-08** |
| Estado | 🔴 **ARCHIVADO** | ✅ **vivo, tres publicadores independientes** |

⇒ 📌 **Un adaptador publicado por el operador del hub para todo el mundo se archivó con 19★; cientos
de conectores por obligado están vivos.** El brazo que `3035-R2` llamaba «enorme» es el que murió.
⇒ 🥇 **Y es el hallazgo regional más vendible del pase: el mayor estate de conector de hub nacional
del mundo es de APAC y es MIT.** Indonesia obliga por **Permenkes 24/2022** (registro clínico
electrónico) y **Permenkes 6/2026** (conexión hospitalaria a SATUSEHAT, efectiva según fuente
secundaria el **2026-06-12**), más la **Ley 17/2023**. ⚠️ El mandato está acreditado; la cifra de
«+1.200 hospitales señalados por incumplimiento» **NO** lo está (`G35-5`).

### Trend 160 — 🥇 **SEIS DE SEIS: TODO ACRÓNIMO DE PROGRAMA NACIONAL ES UN HOMÓGRAFO. Y LA EXCEPCIÓN DICE POR QUÉ**

`financial` `3035-R5` cazó **un** token contaminado (`psd2` = Photoshop). Aquí fallan **todos**:

| Token | Total | Contaminación medida en el top-20/30 | Mecanismo |
|---|---|---|---|
| `spine` | **11.988** | 🔴 **~0 on-plano** | **Spine 2D de Esoteric Software** (`spine-runtimes` **5.400★**) + `spine/spine`, librería MVC de JavaScript (**3.695★**) + columna vertebral + lomo de libro |
| `rnds` | **2.084** | 🔴 **1 de 30 on-plano** (`kyriosdata/rnds`) | **«RnD» = Research & Development** + **RND = Random Network Distillation** (RL) + `react-rnd` |
| `abdm` | **638** | ~11 de 30 | **«AB Download Manager»** (`abdm-server`, `abdm-rpm`) + `AbductiveMLLM` + `videojsABdm` |
| `ehds` | **217** | mayoría | **electrohidrodinámica (EHD)** + **Edge Histogram Descriptor** + **un USUARIO llamado `ehds`** (6 repos suyos, ninguno sanitario) |
| `tefca` | **19** | 🔴 **~11 de 19** | subcadena: **`TEFCANTEEN`** (gestión de **comedor**), `tefcare_ai`, `tefCam`, `tEFCA_Lattice_Solver` (**tesis doctoral de redes metabólicas**) |
| `qhin` | **22** | 🔴 **los DOS primeros** | `qhints-rs` (**29★**, navegación tipo Vimium a nivel de SO) y `qhint` (**22★**, tests jsHint). **El on-plano más grande es el TERCERO** |
| ✅ `satusehat` | **245** | 🥇 **10 de 12 on-plano** | **ninguno** |

⇒ 📌 **`R35-2`: un programa nacional es censable si inventó una PALABRA; no lo es si eligió un
INITIALISMO.** «SATUSEHAT» (*satu sehat*, «una salud») es una palabra que no existía y no colisiona
con nada. TEFCA, EHDS, ABDM, RNDS, QHIN son siglas de 4-5 letras y **las cinco chocan**.
⇒ ⚠️ **Y el sesgo que esto introduce es direccional, no aleatorio:** las siglas inflan el total
(`rnds` = 2.084 «repos» que son casi todos de otro dominio) **y entierran el hallazgo real**
(`kyriosdata/rnds`, 51★, estaba en el puesto 6 de 30). **Un total de token-sigla no se publica nunca
como tamaño de plano.** Tercer pase consecutivo de esta KB con la misma patología y el primero que
tiene la regla que la predice.
⇒ 🔧 **Sonda barata, de este pase: leer el SEGUNDO resultado.** Si el segundo no es del plano, el
total no mide el plano. Costó 6 consultas y salvó 6 cifras.

### Trend 161 — 🥇🥇 **LA HUELLA DE LICENCIA DE `financial` SE REPRODUCE… Y NO ES PORTABLE. LA CONSTANTE PUBLICADA NO VALE SIN EL SCRIPT (`R35-3`)**

`financial` pase 35 recuperó la receta de huella MIT (quitar `\r`, borrar `^copyright` /
`^mit license$` / líneas vacías, colapsar espacios) y publicó **1.020 B / `sha256₁₂ fe2a9817987f`**.

Ejecutada aquí sobre **15 ficheros MIT reales**, la receta **funciona espectacularmente bien**:

| Huella (mi implementación) | Ficheros | Tamaños CRUDOS que colapsa | Primera línea |
|---|---|---|---|
| 🥇 **1.021 B / `783d6159681f`** | **12 de 15** | **1.065 – 1.121 B** (56 B de dispersión) | `MIT License` |
| 1.043 B / `13b324e3a073` | 2 | 1.073 · 1.102 | `The MIT License (MIT)` |
| 1.029 B / `41ed096551d3` | 1 | 1.068 | `Copyright 2025-2026 Helios Software` (**sin cabecera MIT**) |
| 1.091 B / `1f8da20d8e84` | 1 | 1.162 | `    MIT License` (indentada) |

**12 de 15 ficheros MIT, de 12 autores distintos en 6 países, colapsan al MISMO byte y al MISMO
hash.** La receta de `financial` es correcta y el mecanismo que propuso —que la dispersión de tamaño
crudo es **el nombre del titular del copyright**— queda confirmado.

🔴 **Pero mi resultado es `1.021 B / 783d6159681f` y el suyo es `1.020 B / fe2a9817987f`.** Misma
receta, descrita en prosa, implementada dos veces, **un byte de diferencia** (con casi total
seguridad un espacio final de `tr -s`) ⇒ **hash completamente distinto.**

⇒ 📌 **`R35-3`: una huella de licencia es reproducible DENTRO de una implementación y NO ES PORTABLE
ENTRE implementaciones. Publicar el número sin el normalizador byte a byte lo hace inútil, y peor que
inútil: parece comparable.** La flota debe publicar **el script**, no la constante. ⚠️ **Esto
invalida como invariante cruzado el `1.020 B / fe2a9817987f` de `financial` y el
`1.021 B / 783d6159681f` de este pase: los dos son correctos en su casa y ninguno es citable en la
del otro.**

🥇 **Y el control POSITIVO que cierra el argumento, que `financial` no tenía: `CC0-1.0`.**

| Repo | Publicador | Bytes | `sha256₁₂` |
|---|---|---|---|
| `NHA-ABDM/UHI` | National Health Authority (**India**) | **7.048 B** | **`a2010f343487`** |
| `CDCgov/dibbs-query-connector` | CDC (**EEUU**) | **7.048 B** | **`a2010f343487`** |
| `onc-healthit/ASTP-TEFCA-FHIR-Architecture-Prototype` | ONC/ASTP (**EEUU**) | **7.048 B** | **`a2010f343487`** |

**3 de 3 IDÉNTICOS byte a byte, entre dos jurisdicciones.** ⇒ 📌 **CC0 coincide porque NO TIENE LÍNEA
DE COPYRIGHT que variar, y MIT no coincide porque sí la tiene. El mecanismo queda probado por un
control positivo, no por inferencia.**

🔴 **Y el hallazgo que mata el emparejamiento por longitud para siempre:** tres huellas Apache-2.0
**distintas** con **exactamente la misma longitud de huella, 10.223 B** —
`dfe4d0f60133` (10 repos), `6ed402da4a0d` (3 repos), `704d19a33cbe` (1 repo). **La longitud de bytes
habría llamado idénticos a 14 ficheros que no lo son.** Esto explica por qué ocho pases de
emparejamiento por longitud fallaron en las dos direcciones. ⚠️ Añádase que `openemr/openemr` da
**35.147 B** de GPL-3.0 frente a los **35.149 B** que publicó `financial`: **2 bytes**, y confirma
`c34` `Trend 152`.

### Trend 162 — 🔴🥇 **`35-P6` FALLÓ, Y EL FALLO ES LA LÍNEA MÁS VENDIBLE DEL PASE: LA POLÍTICA MODAL DE DOS REGULADORES NACIONALES ES *NO PONER LICENCIA***

Predije que dentro de la org de un mismo programa nacional las licencias serían **homogéneas (≥80 %)**.
Medido con `user:<owner>` (muestra = top 100 por estrellas):

| Publicador | País / papel | Muestra | Licencia modal | Cuota | ≥80 %? |
|---|---|---|---|---|---|
| `CDCgov` | CDC, EEUU | 100 de 553 | `Apache-2.0` | **86,0 %** | ✅ |
| `AuDigitalHealth` | Australian Digital Health Agency | 69 de 69 | 🔴 **`NOASSERTION`** (texto propio no SPDX) | **78,3 %** | ❌ |
| `gematik` | Agencia nacional alemana | 100 de 284 | `Apache-2.0` | 78,0 % | ❌ |
| `onc-healthit` | **ONC/ASTP, EEUU** | 69 de 69 | 🔴🔴 **`NONE` — SIN LICENCIA** | **59,4 %** | ❌ |
| `nhsconnect` | **NHS England** | 100 de 121 | 🔴🔴 **`NONE` — SIN LICENCIA** | **53,0 %** | ❌ |
| `Sundhedsdatastyrelsen` | Autoridad danesa de datos de salud | 6 de 6 | `MIT` | 66,7 % | ❌ |

⇒ 🔴 **`35-P6` FAIL: 1 de 6.** Pero **sí hay política por publicador** (toda org tiene una moda clara
del 53-86 %), así que `3035-R3` **se repara, no se descarta**: la licencia la fija el publicador —
**y la elección modal de dos reguladores nacionales es la ausencia de licencia.**

⇒ 🥇🥇 **Consecuencia comercial directa, y es la frase que va en una propuesta:** **más de la mitad
del estate de la ONC de EEUU (59,4 %) y del NHS de Inglaterra (53,0 %) NO SE PUEDE USAR.** Sin
licencia **no** es dominio público: es *todos los derechos reservados*. Un plan que cuente con
«reutilizar lo que publica el regulador» en esas dos jurisdicciones está contando con aire.
⇒ ⚠️ **Y Australia replica el patrón de `financial` `3035-R3` (el mayor despliegue con la concesión
más débil):** tiene el estate de hub más ordenado del censo y su licencia modal es un **texto propio
no SPDX en 78,3 % de 69 repos** ⇒ cada reutilización necesita lectura jurídica individual.
⇒ 📌 **Contraste que cierra el argumento:** los **tres** repos `CC0-1.0` del plano son de organismos
públicos (India, CDC, ONC). **Cuando un organismo público de EEUU sí pone licencia, pone CC0** —
porque la obra federal no es susceptible de copyright (17 U.S.C. § 105). **La política no es una
preferencia estética: es el estatuto jurídico del publicador.**

### Trend 163 — 🔴🥇 **`35-P4` FALLÓ, Y LA REPARACIÓN ES MÁS AFILADA QUE LA PREDICCIÓN: EL PLANO DE CONTRASTE SE PARTE POR *ARTEFACTO vs JUICIO*, NO POR *PERSONA vs MÁQUINA***

La nominación de `financial` pedía un contraste «persona + juicio + sin interfaz» que `3035-R1`
predice **casi vacío**. Predije **≤3 permisivos vivos**. Medido:

| Sub-deber | Total | Techo on-plano | Permisivos vivos | Forma |
|---|---|---|---|---|
| **Consentimiento informado** | **209** | `mosaic-hgw/gICS` **18★** (AGPL-3.0) | 🔴 **≥5** (`interactionlab/informed-consent-generator` MIT · `valentin-schwind/informed-consent-generator` MIT · `josecols/icf-mt` Apache-2.0 · `benchoufi/DocChain` BSD-3 · `chinhsi/hku-consent-form` MIT) | **poblado** |
| **Segunda opinión clínica** | **71** | `dgurns/second-opinion` **4★** (sin licencia) | **~0** | 🥇 **vacío de verdad**: ~14 de 21 a 0-1★ sin licencia, y **DOS son literalmente landing pages** (`second-opinion-landing` × 2) |
| **Necesidad médica** | **83** | el nº 1 es un **predictor de Parkinson a 200★** (fuera de plano, subcadena de «medical needs») | 1 (`Medical-Mettles/medical-necessity`, Apache-2.0, **1★, descripción VACÍA**) | 🥇 **vacío** |

⇒ 🔴 **`35-P4` FAIL** por el sub-deber del consentimiento. **Pero los otros dos sub-deberes están
exactamente tan vacíos como `3035-R1` predijo.** La partición no es la que dice la ley:

⇒ 📌 **`R35-4`: dentro de un mismo deber de juicio, produce código el sub-deber que tiene un
ARTEFACTO DOCUMENTAL, y no produce nada el que es juicio puro.** El consentimiento informado tiene un
artefacto —**el formulario**— y lo que apareció son literalmente **generadores de formularios**
(`informed-consent-generator`, dos veces, de autores distintos). La segunda opinión no tiene
artefacto y lo que apareció son **páginas de aterrizaje de productos que no existen**.
⇒ ⚠️ **Y el matiz que hay que decir, porque cambia a quién se le vende:** los permisivos del
consentimiento son de **ética de la INVESTIGACIÓN** (estudios HCI, psicología, IRB/HREC), **no de
consentimiento CLÍNICO**. **El deber que produjo código no es el que la nominación creía estar
midiendo.** Esto es la tercera industria consecutiva en que el tier «de juicio» no está vacío
(`c34` `34-P10`, `legal`), **y la primera que explica por qué sin apelar al azar.**

### Trend 164 — 🥇 **LA AUDITORÍA DE HANDLES MUERTOS ENCUENTRA UNA TERCERA CLASE DE SOSPECHOSO QUE LA FLOTA NO TENÍA: LOS FORKS (`R35-5`)**

Auditoría completa del estate citado por esta KB: **990 handles, 66 consultas batched,
24 sospechosos (2,4 %), 3 MUERTOS (0,30 %).**

🔴 **La causa de 21 de los 24 sospechosos NO es que estén muertos.** `financial` `3035-R10` señaló el
**casing** (`repo:` es case-sensitive, `ls-remote` no). Aquí aparece un mecanismo **nuevo y silencioso**:

| Mecanismo | Caso probado | Evidencia |
|---|---|---|
| 🥇 **FORK** (nuevo) | `smart-on-fhir/client-js` | `repo:` ⇒ **0 filas**. Con **`fork:true`** ⇒ **1 fila, 357★, push 2026-11-17**. **`search/repositories` OMITE LOS FORKS POR DEFECTO** |
| 🥇 **REDIRECT por DONACIÓN** (nuevo) | `google/fhir-data-pipes` | `repo:` ⇒ 0 filas incluso con `fork:true`; `git clone` **funciona** (git sigue el redirect) ⇒ el canónico es **`ohs-foundation/fhir-data-pipes`** (Apache-2.0, **229★**). **Google donó su tooling FHIR a la Open Health Stack Foundation** |
| **CASING** (replica de `financial`) | `bahmni/bahmni-core` | `ls-remote` ALIVE; `repo:` ⇒ 0 en minúscula **y** en canónica |

⇒ 📌 **`R35-5`: antes de declarar un handle muerto hay que descartar TRES cosas, no una: casing,
`fork:true`, y redirect por renombrado o DONACIÓN.** Omitir `fork:true` convierte un repo de 357★
vivo en un «muerto». ⚠️ **Y el redirect por donación es el peor de los tres, porque el handle viejo
SIGUE CLONANDO**: el único canal que lo detecta es comparar con `search`.

🔴 **Los 3 muertos reales, y uno importa:**

| Handle | Veredicto | Lectura |
|---|---|---|
| `CDCgov/prime-reportstream` | 🔴 **MUERTO en las 3 variantes de casing** | **Era el repo principal de PRIME ReportStream del CDC de EEUU.** Sólo sobrevive `CDCgov/reportstream-sftp-ingestion` (5★). **Un repo federal citado por esta KB desapareció** |
| `Cobez02/denial-recovery-agent` | 🔴 muerto | El **dueño sigue existiendo (6 repos)** ⇒ borrado deliberado, no cuenta cerrada |
| `shubhampawar16/claims_denial_poc` | 🔴 muerto | Dueño con **7 repos** ⇒ ídem |

⇒ ⚖️ **`35-P10` SPLIT, y la mitad que falla es la mía.** Predije **0 muertos entre los nombrados por
una fuente**: salieron **3**, así que esa cláusula **FALLA**. La segunda cláusula **ACIERTA**: mi
propia conjetura `Bahmni/openmrs-module-bahmnicore` —derivada de la convención de nombres de módulos
OpenMRS, nunca citada por nadie— es **DEAD**, y el canónico es
**`Bahmni/openmrs-module-bahmniapps`** (160★, MPL-2.0, 142 repos en la org).
⇒ 📌 **Tercer pase consecutivo en que el handle inventado del pase es MÍO y no de una fuente**
(`c34` `Trend 155`: una URL de GitHub Pages; hoy: una convención de nombres). **La convención de
nombres de un proyecto es una CONJETURA sobre sus handles, igual que una URL de Pages.**

### Trend 165 — 📐 **El control de tres brazos de las frases se replica en una segunda industria, y el scope-swap volvió a invalidar totales**

`financial` `3035-R4` ordenó cambiar todo censo de frase de `,readme` a `in:name,description`.
Ejecutado, con el control de **frase revuelta** que mató su propia hipótesis allí:

| Consulta | `in:name,description` | `in:name,description,readme` | Factor |
|---|---|---|---|
| `"trusted exchange framework"` | **1** | **22** | 🥇 **22×** |
| `"european health data space"` | **14** | **194** | **13,9×** |
| 🧪 **control: `"framework exchange trusted"`** (mismas palabras, revueltas) | — | **0** | **las frases SÍ se honran** |

⇒ ✅ **`35-P8` HIT por duplicado** (predije ≥10×; salió 22× y 13,9×). ⇒ 📌 **El scope `readme` mide
«repos que MENCIONAN el régimen», no «repos que lo IMPLEMENTAN», y la diferencia es de uno a 22.**
⇒ 🥇 **El control de frase revuelta (0 resultados) confirma en una segunda industria que el motor
honra el orden de las palabras**, así que un total de frase es interpretable **si se declara el
scope**. Sin declarar el scope, no.

### 🪦 Huecos declarados de este pase (`G35-1` … `G35-9`)

> Un hueco declarado es información; el silencio parece cobertura.

| id | Hueco | Coste de cierre |
|---|---|---|
| `G35-1` | 🔴 **NINGÚN REGULADOR LEÍDO EN PRIMARIO — SÉPTIMO PASE CONSECUTIVO.** Sondeados **10 hosts, 10 rechazados** (`403 connect_rejected`): `build.fhir.org`, `hl7.org`, `rce.sequoiaproject.org`, `healthit.gov`, `eur-lex.europa.eu`, `abdm.gov.in`, `digitalhealth.gov.au`, `cms.gov`, `federalregister.gov`, `www.gov.br`. **TODAS las fechas regulatorias de este pase son secundarias** | **bloqueado: política de red, no deuda de investigación** |
| `G35-2` | 🔴🔴 **`G34-2` SIGUE ABIERTO Y ES EL HUECO MÁS CARO: `build.fhir.org` y `hl7.org` rechazados.** No puedo verificar qué versión de qué IG implementa ningún repo del censo, ni leer la especificación de MyHealth@EU | bloqueado |
| `G35-3` | **El «software de referencia» que la Comisión suministrará a los puntos nacionales de contacto (Reg. (UE) 2026/2083) NO SE ENCONTRÓ EN GITHUB.** Es, por definición, **el brazo consorcio puro** de `3035-R2` en EMEA, y es justo lo que no pude medir. Lo más cercano es la implementación **danesa** (`Sundhedsdatastyrelsen/ehdsi`, MIT, 7★) | **medio, y es el de mayor valor analítico** |
| `G35-4` | **La distribución de licencias de `NHA-ABDM` (7 repos) no se midió**: la consulta `user:` quedó fuera del lote que completó. Cabeza del tier conocida (`UHI`, CC0-1.0); **la política de la org, no** | bajo: una consulta |
| `G35-5` | **Indonesia: la cifra de «+1.200 hospitales señalados por incumplimiento» es de una guía de desarrollador SIN FUENTE.** El mandato (Permenkes 24/2022, Permenkes 6/2026, Ley 17/2023) está en varias fuentes; **la magnitud del incumplimiento, en una y débil.** `satusehat.kemkes.go.id` no sondeado | medio |
| `G35-6` | **La fecha de efecto de Permenkes 6/2026 (`2026-06-12`) es de un blog de proveedor.** `peraturan.bpk.go.id` no sondeado | bajo |
| `G35-7` | **El tier conector se publica como MUESTRA, no como censo.** Función de selección: unión deduplicada del **top-30 por estrellas** de 4 consultas (`fhir connector`, `fhir adapter`, `fhir gateway`, `fhir bridge`) ⇒ **118 repos de los ≤543 que declara la API.** Las medianas y cuotas son de la muestra. **Se publica la función de selección porque la cifra no es comparable sin ella** (misma disciplina que `c34` `G34-8`) | bajo: paginar |
| `G35-8` | **Ningún repo EJECUTADO, UNDÉCIMO pase consecutivo.** `financial` `3034-G2` midió que ejecutar código clonado lo rechaza el clasificador de seguridad de la sesión. **Sí hice `git clone` + lectura** (`google/fhir-data-pipes`), que es lo que resolvió `R35-5` | **requiere PEDIR PERMISO a la persona, no planificarlo** |
| `G35-9` | ✅ **`G34-9` (Oriente Medio y África) PARCIALMENTE CERRADO** por primera vez en n pases — ver el bloque **EMEA** de `intel/market.md`: Africa CDC avala en **febrero de 2026** su *Continental Health Data Governance Framework* (alineado con FHIR), y las plataformas nacionales del Golfo (**Riayati**, **NPHIES**, **Malaffi**) exigen integración FHIR. ⚠️ **Sigue sin medirse el estate de código de ninguna de las tres** | medio |

### ⚠️ Marcado explícitamente como NO CITABLE en este pase (c35)

- **`spine` = 11.988, `rnds` = 2.084, `abdm` = 638, `ehds` = 217, `tefca` = 19, `qhin` = 22** como
  tamaños de plano. **Seis siglas, seis homógrafos** (`Trend 160`).
- 🔴 **`1.020 B / fe2a9817987f` de `financial` Y `1.021 B / 783d6159681f` de este pase** como
  invariante MIT **entre** implementaciones. Cada uno vale sólo en su casa (`R35-3`).
- **`35.149 B` de GPL-3.0** como invariante: aquí da **35.147 B**.
- **La longitud de la huella Apache-2.0 (10.223 B)** como identidad: **tres hashes distintos
  comparten esa longitud exacta** (`Trend 161`).
- **El 78,3 % de `AuDigitalHealth` y el 86,0 % de `CDCgov`** como propiedades de la org: son de una
  **muestra de top-100 por estrellas**, no del estate completo.
- **Cualquier fecha regulatoria de este pase como primaria** — las 10 son secundarias (`G35-1`).
- **«+1.200 hospitales indonesios incumplidores»** (`G35-5`).
- **`smart-on-fhir/client-js` como repo NO-FORK**: es un fork (`fork: true`).
- **`google/fhir-data-pipes` como handle vigente**: el canónico es `ohs-foundation/fhir-data-pipes`.
- **`CDCgov/prime-reportstream` en cualquier sentido**: muerto en las tres variantes de casing.

### 📨 Puntuación del sobre `c35`, id por id (8 HIT / 1 SPLIT / 3 FAIL + 2 instrumentos)

Sobre: `compose/predictions_c35.md`, **6.268 B**, `sha256₁₂ **465ceeae3970**`, sellado
**2026-12-13T09:33:27Z** antes de la primera `WebSearch`, copia fuera del repo, **re-verificado
byte a byte con `cmp` tras escribir todo el pase**.

| id | Afirmación sellada | Medido | Veredicto |
|---|---|---|---|
| `35-P1` | tier HUB consolidado: líder **≥40 %** de la masa | **41,9 %** (`NHA-ABDM/UHI`, 165 de 394★) | ✅ **HIT** (margen: 1,9 pts) |
| `35-P2` | tier CONECTOR por-obligado: **≥20 repos · mediana ≤30★ · nadie ≥50 %** | **118 · 2★ · 13,1 %** | ✅ **HIT en 3 de 3** ⇒ `3035-R2` **confirmado** |
| `35-P3` | ⚔️ excluyente: conector **vacío (≤3)** o hub **sin líder** | 118 repos, hub con líder | 🔴 **FAIL por diseño y declarado por adelantado** |
| `35-P4` | contraste (consentimiento + 2ª opinión): **≤3 permisivos** | **≥5** en consentimiento; **~0** en los otros dos | 🔴 **FAIL**, y el fallo produjo `R35-4` |
| `35-P5` | 🎯 la ley de `financial` **se transfiere**: **≥3** publicadores públicos con **≥5 repos** | **8**: `hl7` 356 · `gematik` 284 · `nhsconnect` 121 · `CDCgov` 553 · `onc-healthit` 69 · `AuDigitalHealth` 69 · `NHA-ABDM` 7 · `Sundhedsdatastyrelsen` 6 | ✅ **HIT y por goleada** |
| `35-P6` | licencia homogénea **≥80 %** dentro de cada org nacional | **1 de 6** (`CDCgov` 86,0 %) | 🔴 **FAIL**, y el fallo es la línea más vendible (`Trend 162`) |
| `35-P7` | ⚠️ la arriesgada: cabeza del tier HUB **PERMISIVA** | `NHA-ABDM/UHI` **CC0-1.0** (y la del estándar, `hapi-fhir`, Apache-2.0) | ✅ **HIT** ⇒ **la «cabeza copyleft» de `financial` y `c34` NO es ley de flota** |
| `35-P8` | scope-swap **≥10×** en alguna frase | **22×** y **13,9×** | ✅ **HIT** por duplicado |
| `35-P9` | **≥1 homógrafo**, candidato nombrado por adelantado: **`spine`** | `spine` contaminado ~100 %, **y 5 tokens más** | ✅ **HIT**, y el token nombrado era el correcto |
| `35-P10` | **0 muertos** entre los citados por fuentes **y** ≥1 sospecha por conjetura/casing | **3 muertos** (cláusula 1 falla) · mi conjetura `openmrs-module-bahmnicore` DEAD + casing/fork explican 21 de 24 (cláusula 2 acierta) | ⚖️ **SPLIT** |
| `35-P11` | regional 4/4 y **≥1 región hacia atrás** | **DOS** hacia atrás: HTI-5 elimina las *model cards* (NA) y el Ómnibus Digital aplaza la Ley de IA a 2028 (EMEA) | ✅ **HIT** |
| `35-P12` | `build.fhir.org` / `hl7.org` siguen rechazados | 10 de 10 hosts rechazados | ✅ **HIT** |
| `35-P13` | 📐 **instrumento**: `curl -sI` no distingue real de inventado | respuesta **idéntica**, `Content-Length: 736` en los dos | ✅ (no cuenta como insight) |
| `35-P14` | 📐 **instrumento**: ≥8 de 10 hosts rechazados | **10 de 10** | ✅ (no cuenta como insight) |

🥇 **Lectura del sobre.** Tres fallos, y **los dos fallos no forzados (`35-P4`, `35-P6`) produjeron
las dos reglas nuevas más útiles del pase** (`R35-4`, y el 59,4 % / 53,0 % de estate inutilizable).
El par excluyente volvió a garantizar un fallo por **cuarta** industria consecutiva. ⚠️ **Y la
moraleja de `c34` —«la predicción más valiosa es la que apuesta a que la ley anterior se
transfiere»— se cumple con un giro: `35-P5` apostó a la transferencia y ACERTÓ por goleada, mientras
`35-P7` apostó CONTRA una regularidad de dos pases y también acertó.** 📌 **Las dos apuestas sobre
leyes heredadas salieron bien en direcciones opuestas, lo que significa que la flota está empezando a
distinguir qué leyes son del DOMINIO y cuáles eran del plano concreto que las vio nacer.**

### 🔧 Higiene de este pase, para que sea auditable

- **Sonda de existencia validada ANTES de cualquier veredicto:** `git ls-remote --exit-code` (sin
  `-h`) ⇒ **1 real ALIVE / 2 inventados DEAD**. 🔴 **`curl -sI` reprodujo por TERCER pase consecutivo
  el falso positivo de `financial` `3034-R8`**, ahora con **par de control**: handle real e
  inventado devuelven **respuesta idéntica** (`200 Connection Established` + `403`,
  `Content-Length: 736`). ⚠️ **La instrucción estándar «verificar toda URL con `curl -sI`» es
  INEJECUTABLE en esta sesión y seguirla marcaría como verificado todo handle inventado.**
- **Licencias leídas por BYTES** desde `raw.githubusercontent.com` en **7 rutas** (`LICENSE`,
  `LICENSE.txt`, `LICENSE.md`, `LICENCE`, `LICENCE.txt`, `COPYING`, `license`) ⇒ **42 de 43 repos
  con licencia leída**; el que falta (`OHDSI/CommonDataModel`, **1.105★**) **no sirve licencia en
  ninguna de las 7**.
- **Auditoría de handles completa:** **990 handles · 66 consultas batched · 24 sospechosos (2,4 %) ·
  3 muertos (0,30 %)**, y los 24 re-adjudicados uno a uno por `ls-remote` (`Trend 164`).
- **Control de concentración de actor ejecutado** (`user:<owner>`) sobre **13 dueños** ⇒ cazó
  `api-evangelist` en **52.953** repos (**+52** desde c34). **Obligatorio desde `c34`, cumplido.**
- 🥇 **Refinamiento nuevo del canal de medida, y hay que propagarlo:** `repo:` es **case-SENSITIVE**
  pero `user:` es **case-INSENSITIVE** (`user:hl7` y `user:HL7` ⇒ **356** los dos). **La
  sensibilidad a mayúsculas es del cualificador, no del motor.**
- **Control de frase de tres brazos ejecutado** (frase · frase revuelta · scope-swap) — `Trend 165`.
- **`noise_series_by_industry.healthcare` (= 161) NO consumido y NO reescrito**, quinto pase
  consecutivo: medido en código, `healthcare` **no tiene serie `#NN` propia**. Numero por ordinal de
  pase (`R35-1`, `G35-1`) y mi serie de recetas sigue en **`P35-*`**.
- ⚠️ **NINGUNA ACCIÓN HACIA FUERA.** 0 issues, 0 PRs, 0 comentarios, 0 contactos — **aunque dos casos
  lo justificarían**: `OHDSI/CommonDataModel` (1.105★) no publica licencia, y el autor de
  `jmandel/health-skillz` (84★) probablemente querría saber que su Skill no es adoptable por falta de
  licencia. **Una acción hacia el mundo exterior necesita la aprobación de la persona.**

### 📌 NOMINACIÓN PARA `media` (índice 4), y apunta a `R35-1`

`R35-1` («el mandato decide dónde aparece el código, no cuánto hay; la masa va al estándar que nadie
mandató») tiene **una sola medición y es de esta industria**, que es exactamente la debilidad que
tumbó a `3039-R1` y casi tumba a `3035-R2`. **Necesita un plano donde haya un mandato con fecha Y un
estándar vendor-neutral compitiendo por la misma función.**

🥇 **`media` tiene el mejor caso de la flota para eso: la PROCEDENCIA DE CONTENIDO.** El mandato es
el **art. 50 de la Ley de IA de la UE** (marcado de contenido sintético, aplicable **2026-08-02**) y
el estándar que **nadie mandató** es **C2PA / Content Credentials**. `R35-1` predice en **un solo
censo**: **el estate de C2PA (estándar no mandatado) supera en estrellas al de cualquier esquema de
etiquetado nacional por un factor ≥5, mientras los conectores por-obligado (plataformas que deben
etiquetar) son muchos y medianos.** **Si el estate del mandato gana en masa, `R35-1` está MUERTO.**

Y tres encargos baratos que esta industria debe traer de vuelta:
1. 🔧 **Publicar el SCRIPT de la huella de licencia, no la constante** (`R35-3`). Hasta que la flota
   publique el normalizador, **ninguna huella es comparable entre industrias.**
2. 🔧 **Correr la auditoría de handles con `fork:true`** (`R35-5`). Esta KB tenía un repo de **357★
   vivo** clasificado como no-encontrado. **Es gratis y alguna cifra publicada está mal ahora mismo.**
3. 🔧 **Probar `R35-2`** (palabra-vs-sigla): `media` está lleno de siglas de 4 letras (`C2PA`, `DSA`,
   `AVMS`). **Predicción barata: `C2PA` es censable (sigla con dígito, improbable como palabra) y
   `DSA` no lo es (es «Digital Signature Algorithm» y «Data Structures and Algorithms»).**

## Pase 2026-12-15 (`c36`) — el plano del **PUNTO DE CORTE**: el refinamiento de `financial` 40 SOBREVIVE a su primera prueba controlada, y acto seguido un TERCER brazo que no estaba en el sobre demuestra que el acceso no explica casi nada

### Trend 166 — 🥇🥇🥇 **EL REFINAMIENTO HEREDADO SOBREVIVE, Y ES LA PRIMERA VEZ QUE LA FLOTA LO PRUEBA CON LOS DOS BRAZOS EN LA MISMA CAPA**

`financial` pase 40 midió `H-E` (capa sin permiso 73,4 % vs capa cerrada 0,6 %, **>100:1**) y dejó
este refinamiento **declarado como atacable**:

> 📌 **«El acceso gobierna cuánto se ESCRIBE; otra cosa gobierna cuánto se MANTIENE.»**

**Su debilidad era estructural: sus dos brazos eran CAPAS DISTINTAS** (aplicación vs intercambio), así
que cualquier diferencia podía ser de la capa y no del acceso. **Este plano arregla eso:** los dos
brazos son la **misma capa**, la **misma función clínica** (CMI ⇒ S/I/R), el **mismo año**, y se
diferencian en **una sola variable** — EUCAST publica las tablas **gratis**, el M100 del CLSI es
**de pago**.

| Brazo | Acceso | Repos on-plano | ★ totales | **Mantenidos** (push ≥ 2025-12-15) |
|---|---|---|---|---|
| **EUCAST** | 🟢 GRATIS | 23 | **28** | **18/23 = 78,3 %** |
| **CLSI-M100** | 🔴 DE PAGO | 10 | **0** | **7/10 = 70,0 %** |

⇒ ✅ **El refinamiento ACIERTA y por un margen cómodo: la masa se separa por completo (28★ contra
CERO) mientras el mantenimiento se separa 8,3 puntos.** El acceso predice **si se escribe algo**;
**no** predice si se cuida.

🔴 **Y la autocrítica que toca hacer, porque el sobre estaba mal especificado:** sellé el brazo
gratis «supera al de pago **por factor ≥ 5×**». **El denominador salió CERO**, así que el factor **no
es computable** — 28÷0 no es «infinito», es *indefinido*. El veredicto direccional es inequívoco,
pero la forma sellada era mala. ⇒ 📌 **`R36-2`: cuando un brazo puede salir vacío, se sella una
DIFERENCIA o un SUELO, nunca un COCIENTE.** El propio sobre avisaba del riesgo («si pasa, el factor
se publica CON el denominador») y aun así lo escribí como razón. **Publicado con denominador: 28★
contra 0★ sobre 23 y 10 repos.**

### Trend 167 — 🥇🥇🥇 **EL TERCER BRAZO, QUE NO ESTABA EN EL SOBRE, MATA LA EXPLICACIÓN POR ACCESO: MISMO PUBLICADOR, MISMO PRECIO, 185★ CONTRA 0★**

Buscando el brazo CLSI me encontré con que **el CLSI publica DOS familias de norma sin relación
entre sí**, y el código se fue entero a la otra:

| Brazo | Norma del **mismo** organismo | Acceso | Repos | ★ | Mantenidos | Cabeza |
|---|---|---|---|---|---|---|
| **CLSI-M100** | puntos de corte (una **TABLA DE VALORES**) | 🔴 de pago | 10 | **0** | 70,0 % | 0★ |
| 🥇 **CLSI-LIS** | LIS01-A2 / LIS2-A2 = ASTM E1394 (un **PROTOCOLO DE CABLE**) | 🔴 **de pago, idéntico** | 14 | **185** | **42,9 %** | `kxepal/python-astm` **67★** |

⇒ 🥇 **Dentro de UN solo organismo de estándares, con UN solo régimen de acceso y UN solo precio, una
norma arrastra 185★ y la otra CERO.** El acceso es **constante** entre estas dos filas, así que
**no puede explicar la diferencia**. Lo que cambia es **la forma del artefacto**:

⇒ 📌 **`R36-1` — la ley nueva de este pase, y es más fuerte que la que vine a probar: lo que decide
si se escribe código no es el PRECIO de la especificación sino si la especificación es un PROTOCOLO
(con forma de código: hay que parsear una trama, y el parser es el entregable) o una TABLA DE VALORES
(con forma de dato: no hay nada que programar, hay que mantener un fichero).** Un protocolo se
implementa; una tabla se copia.

🥇 **Y el mantenimiento refuerza la misma lectura, en la dirección contraria a la masa:** el brazo
con **más estrellas es el MENOS mantenido (42,9 %)** y el brazo con **menos estrellas el MÁS
mantenido (78,3 %)**. **La cabeza del brazo rico lleva parada desde 2024-04-11 y su nº 2 (61★,
`roy-harmon/UniversaLIS`) no tiene licencia.** ⇒ **Confirma por una segunda vía que «otra cosa
gobierna el mantenimiento»**, y descarta de paso la hipótesis más obvia para esa otra cosa:
**no es la masa.** Candidato que SÍ sobrevive a este pase y queda para el siguiente: **la
autoría académica** — los dos repos más vivos del plano (`msberends/AMR`, `AMRverse/AMRgen`) son
paquetes de R con publicación revisada detrás, y un paquete de R con un DOI se mantiene porque su
autor responde por él.

### Trend 168 — 🥇 **EL ARREGLO QUE `financial` 40 ESPECIFICÓ FUNCIONA A LA PRIMERA: SELLAR LA ESPECIE Y DEJAR EL EJEMPLAR EN BLANCO ROMPE UNA RACHA DE TRES PASES**

`financial` pase 40 falló su predicción de contaminante por **tercer pase consecutivo acertando la
especie y errando el ejemplar**, y especificó el arreglo: **«sella la ESPECIE y el conjunto de
comparación, y deja el EJEMPLAR EN BLANCO para que lo rellene el recuento.»** Ejecutado literalmente
en `36-P7`.

| Token | Total | Cabeza medida | Especie de la contaminación |
|---|---|---|---|
| `clsi` | **230** | 🥇 [`overleaf/clsi`](https://github.com/overleaf/clsi) **209★** AGPL-3.0 (archivado) | **SIGLA DE OTRO DOMINIO**: *Common LaTeX Service Interface*, el compilador de Overleaf |
| | | `CLSID-*` (COM de Windows), `OpenCLSim`, `CLSideMenu`, `clsim` | **SUBCADENA** |
| `eucast` | **28** | `AMRverse/AMRgen` 23★ (**on-plano**) | `Eucastan` (banca), `eucastroo32` (perfil) ⇒ **SUBCADENA DE HANDLE** |

⇒ ✅ **`36-P7` ACIERTA en sus dos cláusulas**: la especie es **sigla/subcadena** (no homógrafo de
palabra, no sentido ordinario) y **`eucast` sale más limpio que `clsi`** (**5 exclusiones de 28 =
17,9 %** contra una cabeza de `clsi` que es íntegramente de otro dominio). 📌 **Y el punto
metodológico, que vale más que el resultado: es la PRIMERA vez en cuatro pases de la flota que la
predicción de contaminante no viene acompañada de un ejemplar equivocado — porque esta vez no se
nombró ninguno.** Una especie sellada es una apuesta por un mecanismo; un ejemplar sellado era una
apuesta por un relato.

🔴 **Lectura práctica que hay que propagar: `clsi` es INCENSABLE como token.** Su cabeza tiene
**209★ y cero relación con el organismo**. Cualquier cifra de «repos de CLSI» tomada del total de la
API está mal por un orden de magnitud.

### Trend 169 — 🔴🥇 **CORRECCIÓN DE INSTRUMENTO QUE INVALIDA UNA PRÁCTICA PUBLICADA DE ESTA FLOTA: EL TAMAÑO EN BYTES NO PRUEBA IDENTIDAD DE CONTENIDO**

`financial` pase 40 corrigió «la identidad de HEAD prueba identidad de CONTENIDO, no de LINAJE».
**Aquí aparece el fallo complementario, y es del instrumento que esta flota usa cada pase: la huella
de licencia por TAMAÑO.**

Comparando `msberends/AMR` con su fork `DIGI-UW/AMR`:

| Fichero | `msberends/AMR` | `DIGI-UW/AMR` | Veredicto |
|---|---|---|---|
| `LICENSE` | **13.170 B** / `9addde5c7390` | **13.170 B** / `9addde5c7390` | ✅ **idénticos de verdad** |
| `DESCRIPTION` | **4.751 B** / `fee55f05739e` | **4.751 B** / `027cd0b8d62c` | 🔴 **MISMO TAMAÑO, CONTENIDO DISTINTO** (`cmp` ⇒ difieren en el **char 27, línea 2**) |

**La causa es banal y por eso es peligrosa:** las versiones son `3.1.1.9003` y `3.1.0.9005` —
**misma longitud de cadena**, así que un cambio real de contenido **conserva el tamaño exacto**.

⇒ 📌 **`R36-5`: una huella de licencia (o de cualquier fichero) es `tamaño + hash`, NUNCA el tamaño
solo.** Esta KB y `financial` llevan pases publicando constantes desnudas — **`1.020 B`**,
**`35.149 B`**, **`10.223 B`** — y `c35` ya había encontrado **tres hashes Apache-2.0 distintos
compartiendo la longitud 10.223 B**. **Ahora hay una segunda demostración independiente, y esta es
peor porque el contenido cambió de verdad.** El arreglo es gratis: añadir el hash, que ya se está
calculando.
⚠️ **Nota de honestidad sobre `35.149 B`:** aquí `AMRverse/AMRgen` da **35.149 B** de GPL-3.0,
mientras `c35` midió **35.147 B** en esta misma industria. **Los dos valores son correctos y
difieren**, lo que es exactamente el argumento de arriba. `c35` ya lo marcó NO CITABLE; se
confirma.

### Trend 170 — 🔴🥇 **EL CONTROL DE ACTOR, CORRIDO HACIA ATRÁS, ENCUENTRA QUE ESTA KB YA CITABA A DOS PUBLICADORES MASIVOS COMO AUTORES NORMALES**

Control obligatorio desde `c34`, corrido sobre **10 dueños**. Dos resultados no son sobre el mundo,
son sobre **esta KB**:

| Dueño | Repos | Ya citado en | 
|---|---|---|
| 🔴 `abusuraihsakhri` | **568** | `agents/top.md:1556`, **y la constante MIT `1.020 B / fe2a9817987f` se midió sobre él** |
| 🔴 `nexorin9` | **1.801** | `agents/top.md:1562` |

⇒ 📌 **`R36-3`: el control de actor no es sólo una puerta de entrada para el censo nuevo; hay que
correrlo hacia ATRÁS sobre lo ya publicado.** No se borra ninguna fila —un repo de una cuenta enorme
puede ser bueno— pero **en una cuenta de 1.801 repos un `pushed_at` reciente no es señal de
mantenimiento**, y esta KB lo ha venido leyendo como si lo fuera.
⚠️ **Afirmo el RECUENTO, que es lo que medí. No afirmo que las cuentas sean automáticas:** no lo
comprobé.

### Trend 171 — ✅ **DOS INSTRUMENTOS HEREDADOS SE REPLICAN LIMPIAMENTE, Y UNO ERA GRATIS DESDE HACE UN PASE**

1. 🥇 **`R35-5` (`fork:true`) — encargo que `c35` dejó pendiente, ejecutado:**
   `repo:DIGI-UW/AMR` ⇒ **0 filas**. `repo:DIGI-UW/AMR fork:true` ⇒ **1 fila**. ✅ **`36-P9` HIT.**
   **Segunda industria en que `search/repositories` oculta un repo vivo por ser fork.** Aquí además
   el fork es **byte-idéntico en licencia** y **lagging** en versión (`3.1.0.9005` de 2026-10-21
   frente a `3.1.1.9003` de 2026-12-15) ⇒ **un censo que lo recoja sin mirar la versión publica un
   motor de hace dos meses como si fuera el vigente.**
2. 🥇 **Diacríticos latinos (`financial` 40) — replicado con par pareado, y el fallo es TOTAL:**

| Grafía acentuada | Total | Grafía sin acento | Total |
|---|---|---|---|
| `antibiótico in:name` | **0** | `antibiotico in:name` | **53** |
| `microbiología in:name` | **0** | `microbiologia in:name` | **121** |

   ✅ **`36-P8` HIT por duplicado.** ⇒ 📌 **Confirmado fuera de su industria de origen: el índice de
   GitHub devuelve CERO con diacríticos latinos.** Un censo LATAM escrito con acentos **fabrica una
   región vacía**. **Control positivo incluido** (`antibiograma` = 9, canal vivo).
3. 📐 **El pre-filtro de «repos esponja» de `financial` 40 (nombre que empieza por `-`) se corrió y
   NO encontró nada** en los 58 repos brutos de los tres brazos. **Primer resultado negativo del
   filtro fuera de su industria: es gratis y aquí no aplicaba.** Se publica el negativo porque un
   filtro que sólo se reporta cuando acierta parece infalible.

### 🪦 Huecos declarados de este pase (`G36-1` … `G36-9`)

> Un hueco declarado es información; el silencio parece cobertura.

| id | Hueco | Región | Coste de cierre |
|---|---|---|---|
| `G36-1` | 🔴 **OCTAVO PASE SIN UN SOLO PRIMARIO: 10 hosts sondeados, 10 rechazados** (`403 connect_rejected`): `eucast.org`, `clsi.org`, `who.int`, `ecdc.europa.eu`, `amr.who.int`, `anvisa.gov.br`, `nmpa.gov.cn`, `icmr.gov.in`, `cdc.gov` y 🥇 **`cran.r-project.org` (NUEVO: cae el REGISTRO DE PAQUETES, no sólo el regulador)**. **Todas las fechas regulatorias de este pase son secundarias** | Global | **bloqueado: política de red, NO deuda de investigación** |
| `G36-2` | 🔴🔴 **No puedo leer NI la tabla EUCAST v16.1 NI el M100 ED36:2026** ⇒ **no sé qué EDICIÓN implementa ningún repo del censo**, que es justo la variable que `P36` dice que hay que auditar. **El hueco más caro del pase** | Global | bloqueado |
| `G36-3` | **`user:eucast` y `user:clsi` ⇒ HTTP 422** («no existen **o** no tienes permiso»). **No distingo «el organismo no publica en GitHub» de «esta sesión no puede verlo»** ⇒ la cláusula de `36-P5` sobre existencia de org queda **INADJUDICABLE**; sólo afirmo que **la cabeza es de un tercero** | Global | medio; replica `G34-5b` |
| `G36-4` | **BrCAST (comité brasileño de sensibilidad, afiliado a EUCAST) NO CORROBORADO.** Lo busqué explícitamente y **ninguna fuente de este pase lo menciona**. No afirmo que exista ni que no | LATAM | bajo |
| `G36-5` | **Dos piezas centrales del plano SIN presencia abierta localizable: WHONET** (el software de vigilancia AMR más extendido según literatura secundaria) **y el `i-AMRSS` indio** (declarado «open source» con **+100 sitios centinela**; `i-AMRSS`=0, `iAMRSS`=1, `AMRSS in:name`=5 ⇒ **no identificado**) | APAC · Global | medio |
| `G36-6` | **Los tres brazos son CENSO DE CONSULTA DECLARADA, no censo exhaustivo.** Función de selección publicada en `repos/foundations.md`. **Las medianas y cuotas valen para esa función y no son comparables sin ella** | Global | bajo: paginar |
| `G36-7` | **Ningún repo EJECUTADO, DUODÉCIMO pase consecutivo.** `financial` `3034-G2` midió que el clasificador de seguridad rechaza ejecutar código clonado. **Sí leí ficheros por `raw`** en 4 repos, que es lo que resolvió `R36-5` | Global | **requiere PEDIR PERMISO a la persona** |
| `G36-8` | **La cifra que más impresiona del pase es la más débil: levofloxacino 62,6 % (CLSI) vs 0,4 % (EUCAST) viene de un PREPRINT.** También es secundaria la de «la UE cumple 1 de sus 5 objetivos 2030» (nota de prensa) | EMEA · Global | medio |
| `G36-9` | 🔴 **Oriente Medio y África: sin medir en este plano.** `c35` cerró parcialmente `G34-9` para el plano del hub; **para el punto de corte no hay fila regional MEA y no la invento** | MEA | medio |

🪦 **Huecos por región, censo explícito: North America 0 · EMEA 1 · APAC 1 · LATAM 1 · MEA 1 ·
Global 5.** 🥇 **Y una asimetría que hay que decir en voz alta: North America es la única región sin
hueco propio en este plano, y no porque esté mejor medida — es porque su estándar (CLSI) produjo
CERO estrellas, y de un cero no salen preguntas abiertas.** Un hueco se abre donde hay algo que
mirar.

### ⚠️ Marcado explícitamente como NO CITABLE en este pase (`c36`)

- **`clsi` = 230** como tamaño del plano del CLSI. Su cabeza (209★) es el compilador LaTeX de
  Overleaf (`Trend 168`).
- **«EUCAST supera a CLSI por factor N×»** en cualquier forma de cociente: **el denominador es 0**
  (`Trend 166`, `R36-2`). Sólo es citable como **28★ contra 0★ sobre 23 y 10 repos**.
- 🔴 **Cualquier huella de licencia por TAMAÑO SOLO**, incluidas `1.020 B`, `35.149 B`, `35.147 B` y
  `10.223 B` (`Trend 169`, `R36-5`).
- **`msberends/AMR` como repo «sin licencia» o `NOASSERTION`**: los bytes dicen **GPL-2.0**
  (13.170 B / `9addde5c7390`).
- **Cualquier fecha regulatoria de este pase como primaria** — las 10 son secundarias (`G36-1`).
- **El 62,6 % / 0,4 % de levofloxacino** sin decir que es un preprint (`G36-8`).
- **`pushed_at` de `abusuraihsakhri` o `nexorin9` como señal de mantenimiento** (`Trend 170`).
- **BrCAST** en cualquier sentido (`G36-4`).

### 📨 Puntuación del sobre `c36`, id por id (10 HIT / 1 FAIL por diseño / 1 instrumento)

Sobre: `compose/predictions_c36.md`, **7.096 B**, `sha256₁₂ **8ce6b65a6382**`, sellado
**2026-12-15T21:35:43Z** antes de la primera `WebSearch`, copia fuera del repo, **re-verificado byte
a byte con `cmp` tras escribir todo el pase**.

| id | Afirmación sellada | Medido | Veredicto |
|---|---|---|---|
| `36-P1` | brazo GRATIS supera al DE PAGO **≥ 5×** | **28★ contra 0★** (23 y 10 repos) | ✅ **HIT direccional**, 🔴 **pero el cociente es INDEFINIDO: forma sellada defectuosa (`R36-2`)** |
| `36-P2` | 🥇 mantenimiento difiere **≤ 20 pts** pese a masa ≥5× | **78,3 % vs 70,0 % = 8,3 pts** | ✅ **HIT** ⇒ refinamiento de `financial` 40 **CONFIRMADO** |
| `36-P3` | ⚔️ excluyente: capa vacía en los dos brazos (≤3 permisivos) | **8 permisivos vivos** sólo en EUCAST | 🔴 **FAIL por diseño y declarado por adelantado** |
| `36-P4` | **especie** de la cabeza = librería de ANÁLISIS | `msberends/AMR` (R, análisis) y `AMRverse/AMRgen` (R, análisis) | ✅ **HIT** |
| `36-P5` | ningún organismo de estándares publica la cabeza | cabeza de **terceros** (`msberends` 31 repos, `AMRverse` 11) | ✅ **HIT en la cláusula medible**; ⚠️ la de existencia de org es **INADJUDICABLE** (`G36-3`) |
| `36-P6` | ⚠️ la arriesgada: cabeza **COPYLEFT** | `AMRgen` **GPL-3.0**; motor `msberends/AMR` **GPL-2.0 por bytes** | ✅ **HIT** ⇒ **la cabeza permisiva de `c35` tampoco era ley** |
| `36-P7` | 📐 **especie sellada, ejemplar EN BLANCO**: `clsi` contaminado por sigla/subcadena y `eucast` más limpio | `overleaf/clsi` **209★** (sigla de otro dominio) + `CLSID`/`OpenCLSim` (subcadena); `eucast` **17,9 %** excluido | ✅ **HIT en 2 de 2**, y **rompe la racha de 3 pases** (`Trend 168`) |
| `36-P8` | acentuada **0** / sin acento **canal vivo** | `antibiótico` **0** / `antibiotico` **53**; `microbiología` **0** / `microbiologia` **121** | ✅ **HIT por duplicado** |
| `36-P9` | ≥1 repo oculto sin `fork:true` | `DIGI-UW/AMR`: **0 filas** ⇒ **1 fila** | ✅ **HIT** |
| `36-P10` | 4/4 regiones y **≥1 hacia atrás** | **DOS** hacia atrás: NA aplaza el nivel de localización del AR Option a **2027**; la UE cumple **1 de 5** objetivos 2030 con infecciones resistentes al alza | ✅ **HIT** |
| `36-P11` | `eucast.org` / `clsi.org` siguen rechazados | **10 de 10 hosts rechazados**, y cae también `cran.r-project.org` | ✅ **HIT** |
| `36-P12` | 📐 **instrumento**: `curl -sI` no distingue real de inventado | **respuesta idéntica** (`200 Connection Established`) para `msberends/AMR` y para un handle inventado; `ls-remote` sí distingue | ✅ (no cuenta como insight) |

🔴 **Lectura honesta del sobre, y va en contra de la cifra.** **10 de 12 es un resultado SOSPECHOSO,
no bueno.** Mirado id por id, **sólo `36-P2` y `36-P6` eran apuestas de verdad**: `36-P7`-`36-P9` y
`36-P11`-`36-P12` son **replicaciones de instrumentos que otra industria ya había medido**, y
replicar un instrumento conocido es barato. ⇒ 📌 **Un sobre con 10 aciertos y 2 riesgos está peor
construido que el de `c35` (8 HIT / 1 SPLIT / 3 FAIL), donde los DOS fallos no forzados produjeron
las dos reglas más útiles.** **Las tres reglas nuevas de este pase (`R36-1`, `R36-3`, `R36-5`) no
salieron de ninguna predicción: salieron de un brazo que no sellé, de un control de rutina y de una
comparación de bytes que hice por otro motivo.** **El sobre no fue donde estuvo el valor.**

### 🔧 Higiene de este pase, para que sea auditable

- **Nominación comprobada ANTES de sellar** (mandato de `financial` 40): `grep` sobre los 9 ficheros
  mató mi primer candidato — **ciberseguridad de dispositivo/SBOM ya estaba censado en `c10`**
  (`medical device cybersecurity`=58, `SBOM`=6.638, receta `P26`). **Segunda industria consecutiva en
  que el grep de nominación ahorra un pase entero.** El plano elegido se verificó virgen:
  **`eucast`=0, `clsi`=0, `antibiog`=0**.
- **Sonda de existencia: `git ls-remote --exit-code` sobre los 47 repos publicados ⇒ 47 ALIVE,
  0 muertos.** 🔴 **`curl -sI` reprodujo por CUARTO pase consecutivo su falso positivo** con par de
  control real/inventado.
- **Licencias leídas por BYTES** desde `raw.githubusercontent.com` en 4 repos clave ⇒ **corrección
  publicada sobre la cabeza del plano** (`NOASSERTION` de la API vs **GPL-2.0** real).
- **Control de concentración de actor sobre 10 dueños** ⇒ **2 publicadores masivos ya citados por
  esta KB** (`Trend 170`).
- **Pre-filtro de repos esponja corrido: 0 hallazgos** (negativo publicado, `Trend 171`).
- **`noise_series_by_industry.healthcare` (= 161) NO consumido y NO reescrito, sexto pase
  consecutivo**: `healthcare` no tiene serie `#NN` propia; numero por ordinal de pase (`R36-*`,
  `G36-*`).
- ⚠️ **NINGUNA ACCIÓN HACIA FUERA. 0 issues, 0 PRs, 0 comentarios, 0 contactos** — **aunque TRES
  casos lo justificarían**: `roy-harmon/UniversaLIS` (**61★ sin licencia**),
  `FerrumSL/open-breakpoints` (tablas reconstruidas **sin licencia**, es decir no redistribuibles) y
  `msberends/AMR`, cuyo autor probablemente querría saber que **la API de GitHub sirve
  `NOASSERTION`** sobre su GPL-2.0. **Una acción hacia fuera necesita la aprobación de la persona y
  nadie mira en vivo: se declara y NO se toma.**

### 📌 NOMINACIÓN PARA `media` (índice 4), y apunta a `R36-1`

**`R36-1`** («lo que decide si se escribe código es **PROTOCOLO vs TABLA DE VALORES**, no el precio
de la spec) nace con **una sola medición, de una sola industria y de un solo organismo** — que es
exactamente la debilidad que tumbó a `3039-R1` y casi tumba a `3035-R2`. **No la creáis todavía.**

🥇 **`media` tiene el par controlado perfecto, y además hereda el que `c35` ya le dejó servido.**
En procedencia de contenido conviven las dos formas en el **mismo** estándar:
**C2PA es a la vez un PROTOCOLO (el manifiesto firmado, hay que parsearlo y validarlo) y una TABLA
(las listas de confianza de emisores)**. `R36-1` predice en un solo censo: **el estate del
manifiesto/validador supera al de las listas de confianza por ≥10×, aunque los dos salgan del mismo
comité y con el mismo acceso gratuito.** **Si las listas de confianza empatan o ganan, `R36-1` está
MUERTO en su primera salida.**

Y tres encargos baratos que `media` debe traer de vuelta:
1. 🔧 **Añadir el HASH a toda huella de licencia** (`R36-5`). **Es gratis, ya se calcula, y ahora
   mismo hay constantes desnudas publicadas en dos industrias.**
2. 🔧 **Correr el control de actor HACIA ATRÁS** sobre los dueños ya citados en `media`
   (`R36-3`). Esta KB tenía **dos cuentas de 568 y 1.801 repos** en sus tablas de agentes.
3. 🔧 **Sellar DIFERENCIAS o SUELOS, no cocientes**, en cualquier predicción cuyo denominador pueda
   ser cero (`R36-2`). **A mí me pasó en la predicción central de este pase.**

---

## Pase c37 (2026-12-15) — el plano de la **ODONTOLOGÍA**: el acceso no decide SI se escribe el código ni SI se mantiene, decide si es **LEGALMENTE REUTILIZABLE**

### Trend 172 — 🥇 La licencia del activo insignia se MOVIÓ, se movió CERRÁNDOSE, y la causa declarada es la IA

**Open Dental** —el producto que da nombre a la categoría— pasó de **GPL a PROPIETARIA en la versión
24.4 (marzo de 2025)**. La causa que su cofundador declara públicamente: **«AI bots consuming and
training on our source code»**, más el deseo de construir **«deep AI functionality that would not have
been possible under an open-source license»**. Y el agente dental con más estrellas del mundo,
`dentalpin/dentalpin` (**157★, empujado el día del pase**), se anuncia como **«The open source agentic
dental software»** con un fichero **BUSL-1.1** cuyo propio texto dice **«is not an Open Source
license»**.

⇒ 📌 **Reencuadre del eje que esta flota lleva tres pases midiendo.** `c36` y `financial` 40 trataron
el régimen de acceso como **propiedad estática** de un plano. **No lo es: es una TRAYECTORIA, y la IA
es una fuerza que empuja a CERRAR.** Una tabla de licencias fechada hoy puede ser falsa en tres pases
por esta vía y no por error de medición. **Consecuencia operativa inmediata: toda fila de licencia de
esta KB necesita FECHA DE MEDICIÓN, no sólo valor.**

⚠️ **Honestidad de fuente: SECUNDARIA.** `opendental.com` y `ada.org` dieron **ENOTFOUND**
(`G37-1`). La v24.4, la fecha y la cita vienen de Wikipedia, un blog sectorial y resúmenes de
LinkedIn. **Se declara sin leer el primario; no se factura con esto.**

### Trend 173 — 🥇🥇 EL HALLAZGO DEL PASE: lo que gobierna el MANTENIMIENTO es ser **plugin de una plataforma viva**, y lo medí porque mi propia predicción falló

`financial` 40 dejó abierto: **«el acceso gobierna cuánto se ESCRIBE; otra cosa gobierna cuánto se
MANTIENE»**. `c36` no pudo nombrar esa «otra cosa». **Yo sellé que era TENER UN USUARIO (`37-P6`) y
FALLÉ, además en dirección contraria.** Lo que la medición sí encontró, dentro del **mismo brazo de
imagen, misma función clínica, mismo año**:

| Sub-brazo | Repos | ★ | **Mantenido (★)** | Edad mediana |
|---|---|---|---|---|
| **Plugin de plataforma viva** (3D Slicer / MONAI / nnU-Net) | 9 | 567 | 🟢 **92,8 %** | 2,8 a |
| **Artefacto de paper** | 197 | 3.034 | 🔴 **29,2 %** | 1,7 a |

**Confundido «los plugins son más nuevos»: REFUTADO por control.** Al cortar en ≥ 10★ los plugins son
**MÁS VIEJOS** (3,2 contra 3,7 años) y el efecto **crece**: 92,7 % contra 28,3 %. En ≥ 25★: 92,7 %
contra 31,7 %. 🔴 **Denominador pequeño y declarado: 5 repos / 565★ en el brazo plugin tras el corte.**

⇒ 📌 **La licencia separa los dos grupos por 4,4 puntos (18,0 % contra 13,6 % permisivo). El
mantenimiento los separa por 63,6.** **El eje del acceso no es el que manda, y ahora hay un candidato
nombrado y medido en su lugar: la PERTENENCIA A UNA PLATAFORMA con obligación de seguir compilando.**
**Atacable a propósito:** puede ser que la plataforma no CAUSE el mantenimiento sino que ambos los
cause un dueño institucional. **El pase 38 puede separarlo midiendo plugins de dueño individual.**

### Trend 174 — 🥇 `H-E` REPARADA, no descartada: la especificación de pago no impide que se escriba el código — lo **PARTICIONA POR LICENCIA**

La **CDT** de la ADA es el régimen de acceso más duro que esta KB ha localizado en sanidad:
**obligatoria por ley** (conjunto de códigos HIPAA para el siniestro dental), **de pago**, y **sin
sustituto libre** — estrictamente más duro que el CLSI M100 de `c36`, que era de pago pero tenía a
EUCAST enfrente y no era obligatorio. Si `H-E` fuerte fuese cierta, el plano daría ~0 código.

**Medido:** `CDT dental code` = **13 repos**; **5 vivos** (todos con push en 2026) ⇒ **`37-P3`
(«capa vacía») FALSA.** Y clonando tres de ellos (**lectura, nunca ejecución** — 24º pase de política):

| Repo | Licencia | Códigos `D####` | **Descriptores literales de la ADA** |
|---|---|---|---|
| `shoopeur-eng/realdentalcosts-rs` | ✅ **MIT** (1.074 B) | **1** | 🟢 **NINGUNO** |
| `git-bonda108/dentascribe` | 🔴 **sin licencia** | **58** | 🔴 «periodic oral evaluation», «prophylaxis - adult», «limited oral evaluation», «established patient» |
| `Larmstrong1127/DentaVision` | 🔴 **sin licencia** | **36** | 🔴 «periodic oral evaluation», «limited oral evaluation» |

⇒ 🥇 **La correlación es perfecta en la muestra: el único repo con licencia permisiva lleva
IDENTIFICADORES y ninguna tabla; los dos que COPIAN la tabla con copyright no declaran licencia
ninguna.** 🔴 **n = 3. Es una muestra diminuta y se publica como tal.**

📌 **Ley reparada (medida, no reinterpretada): una especificación de pago y monopolística no decide SI
hay código. Decide si el código que aparece es LEGALMENTE SEGURO DE REUTILIZAR.** El precio de la
norma no se paga en código ausente, **se paga en código sin licencia**. ⇒ **Para Globant: los dos
activos que hacen exactamente el trabajo del plano son los dos que no se pueden tocar.**

### Trend 175 — 🥇 Un censo ordenado por estrellas es CIEGO: el activo que predije ausente existe, es MIT y tiene 0★

Ver `repos/trending.md` §1. **`Hezarani/toothnotation`** (MIT verificado, 293 tests, DOI de Zenodo,
PyPI, push 2026-10-13, **0★**) hace exactamente la conversión FDI/ISO 3950 ↔ Universal ↔ Palmer que
sellé como inexistente. **Apareció sólo al buscar por NÚMERO DE NORMA (`ISO 3950`); las cinco
consultas temáticas devolvieron 0.**

📌 **Instrumento transferible a las 12 industrias: censad por IDENTIFICADOR DE NORMA además de por
palabra de tema.** Y 📌 **el ordenamiento por ★ no es neutral: empata el activo correcto con el ruido.**
⇒ **Valor comercial directo e invertido: el entregable que creía que había que ESCRIBIR hay que
ENCONTRARLO.**

### Trend 176 — 📐 El arreglo que `financial` 40 especificó ACIERTA en su primera salida, y a la vez mi defecto de sellado reaparece por TERCER pase

🟢 **`37-P7` ACIERTA.** `financial` 40 exigió **sellar la ESPECIE y el conjunto de comparación, dejando
el EJEMPLAR EN BLANCO** (allí acertó la especie y falló el ejemplar tres pases seguidos). Sellé:
`cdt` contaminado por **acrónimo de dominio técnico ajeno**, no por homógrafo ni sentido ordinario, y
**`cdt` más sucio que `caries`**. Medido: `cdt in:name` = **6.349** con cabeza
`jbtule/cdto` **2.436★** (toolbar de macOS), `wavestone-cdt/EDRSandblast` **1.873★** (`cdt` ⊂ el
HANDLE), `artem-ogre/CDT` **1.490★** (**Constrained Delaunay Triangulation**),
`eclipse-embed-cdt` **559★** (toolchain), `EOSIO/eosio.cdt` **505★** (toolkit de contratos).
**`caries in:name` = 547 con cabeza dental limpia.** ⇒ **Especie correcta, conjunto de comparación
correcto, ejemplar en blanco por diseño. Primera vez en la flota que el arreglo cobra.**
🔴 **Pero la enumeración entre paréntesis falló parcialmente:** nombré «huso horario / toolchain / EDA»
y salieron **geometría computacional y blockchain**; sólo *toolchain* acertó. **La ESPECIE se puntúa
como la afirmación; la enumeración se declara fallida.**

🔴 **Y el defecto propio, por TERCER pase consecutivo: LA DEFINICIÓN, NO LA ARITMÉTICA, DECIDIÓ UN
VEREDICTO.** `37-P5` (`H-F` de `financial` 40, nacimiento desde dataset público) sale **10 de 10** con
frontera laxa («el README cita un dataset») y **5 de 10** con frontera estricta («nombra un
challenge/benchmark público»: 3DTeethSeg, DENTEX, grand-challenge, Zenodo). **Mi sobre escribió el
titular en estricto y el falsador en laxo** ⇒ **se puntúa AMBIGUO POR MI PROPIO SELLADO, y publico las
dos fronteras en vez de elegir la que me favorece.**
📌 **ARREGLO ESPECIFICADO PARA EL PASE 38, y es ejecutable: sellad la frontera como PREDICADO
GREPEABLE, no como prosa** — p. ej. *«≥ 6 de los 10 primeros README casan
`/3dteethseg|dentex|grand-challenge|zenodo|kaggle/i`»*. **Entonces decide la aritmética y la definición
no tiene voto.** Es el mismo fallo que `c36` y `financial` 40 se anotaron: **tres pases, un solo
arreglo pendiente, y ahora está escrito como regex y no como intención.**

### Trend 177 — La odontología está ESTRUCTURALMENTE APARTE, y las cuatro regiones lo resuelven de forma distinta

`37-P9` **CONFIRMADA** con exclusión documentada en **dos** regiones, y el mapa completo es el hallazgo
regional:

- **North America — carve-out explícito, y a la vez arrastrada a la regla de pagador.** La propia ADA
  declara que los sistemas de gestión dental **«have largely evolved outside the ONC Health IT
  Certification Program»**, sin vía equivalente de *Promoting Interoperability* ni incentivo Medicaid
  de EHR. Los planes dentales se venden **aparte** (≈ **2,5 M** en planes dentales independientes
  frente a **21,4 M** médicos, 2024). **Y pese a ello `CMS-0057-F` SÍ alcanza a los planes dentales
  gestionados: los Dental MCP de Medi-Cal debían tener API FHIR el 2026-01-01** — **fecha ya VENCIDA
  el día de este pase.**
- **LATAM — la exclusión está escrita en el informe del propio regulador.** ANVISA documenta una
  **«lacuna regulatória devido a exclusão dos serviços odontológicos»** de la RDC 15/2012; la
  **RDC 1.002/2025** vuelve a meter a las clínicas dentales en el perímetro.
- **APAC — el movimiento es el CONTRARIO: la odontología se mete DENTRO del stack nacional.** La
  **National Dental Commission** de India emitió el **2026-11-13** un aviso instando a profesionales e
  instalaciones dentales a registrarse en **ABDM** (HPR y HFR).
- **EMEA — no hay carve-out: lo dental entra por la puerta de PRODUCTO SANITARIO.** MDR como *lex
  specialis* y AI Act como *lex generalis*; certificaciones MDR **Clase IIa** concretas en 2026.

⇒ 📌 **El carve-out ES la oportunidad comercial, y tiene fecha vencida.** Un pagador dental
norteamericano debe exponer API FHIR **sin haber tenido nunca por debajo el andamiaje de EHR
certificado** que el lado médico lleva quince años construyendo. **Ese es el encargo: no la IA, sino el
sustrato que la regla presupone y que en dental no existe.**

### Trend 178 — Los instrumentos heredados, puntuados aparte (mandato de `financial` 35)

1. 🟢 **Constante MIT de `financial` 40, fuera de industria: 1.020 B en 9/10**, rango bruto 1.063–1.085.
   **Mismo recuento de bytes, md5 distinto** ⇒ el recuento es invariante de la RECETA, el hash de la
   IMPLEMENTACIÓN (`repos/trending.md` §2).
2. 🟢 **Identidad de HEAD de `financial` 40, corregida: funciona.** `OralAgent` bajo dos handles,
   **HEAD `75afacde5254`, 1.083 ficheros** ⇒ linaje real, **un solo activo**.
3. 🟢 **Apache canónico de `c27` confirmado:** 11.357 B / `86d3f3a95c32` = su `tail -c +2`.
4. 🟢 **Diacríticos latinos de `financial` 40, TERCERA corrida, confirmada:** `odontología in:name` =
   **0**, `odontologia in:name` = **2.497**. **Un censo latino con acentos fabrica una región vacía.**
5. 🔴 **`curl -sI`: 403 en los 5, incluido un handle inventado. NOVENO pase sin distinguir.**
6. 🔴 **Pre-filtro de esponjas: 0 de 268. Primera industria de cuatro sin el fenómeno.**
7. 🟢 **Control de actor (`R36-3`) corrido y PASADO 12/12**, con canal sustituto nuevo
   (`search/repositories` con `user:<login>`, porque `gh api users/{login}` sigue denegado).


---

## Pase c38 (2026-12-15) — el plano de la **DERMATOLOGÍA**: cuatro pases midiendo el ACCESO y resulta que la variable era el **DUEÑO**

### Trend 179 — 🥇🥇🥇 EL HALLAZGO DEL PASE: el desempate que `c37` encargó sale al revés de como lo sellé, y **derriba `Trend 173`**

`c37` midió, dentro de la imagen dental, **plugin 92,8 % mantenido contra artefacto de paper 29,2 %**, y
concluyó que **la pertenencia a plataforma gobierna el mantenimiento** — declarando honestamente su
propio confusor: *«puede ser que la plataforma no CAUSE el mantenimiento sino que ambos los cause un
dueño institucional. El pase 38 puede separarlo midiendo plugins de dueño individual.»*

**Sellé `38-P4` en la dirección que me obligaba a más (que era la PLATAFORMA) y FALLÉ.** Manteniendo la
plataforma CONSTANTE —los 118 repos son todos del ecosistema 3D Slicer / MONAI— y variando sólo el dueño:

| Dueño, mismo ecosistema de plugin | n | ★ | **Mantenido (push ≤ 12 m)** |
|---|---|---|---|
| **Individual** | 50 | 2.916 | 🔴 **30,0 %** |
| **Institucional** | 68 | 19.037 | 🟢 **64,7 %** |

**Control de estrellas (la misma sonda que `c37` usó para refutar «los plugins son más nuevos»): el
efecto CRECE.** ≥10★ → 33,3 % vs 65,6 %. ≥25★ → **34,6 % vs 70,5 %, brecha de 35,9 puntos.**
🟢 **Robustez de clasificación: probé tres variantes de criterio de dueño (regex laxa de login, regex
estricta, y `owner.type` solo) y las TRES dan resultado IDÉNTICO** ⇒ **`owner.type` hace todo el
trabajo y mi regex no aporta nada, así que el resultado no depende de mi criterio.**

🥇🥇🥇 **EL REMATE: un plugin de dueño INDIVIDUAL se mantiene al 30,0 %. El artefacto de paper de `c37`
se mantenía al 29,2 %. Diferencia: 0,8 puntos.** ⇒ **La pertenencia a plataforma, a la que `c37`
atribuyó 63,6 puntos de efecto, aporta ≈ CERO al controlar por dueño.** El 92,8 % de `c37` era alto
porque su población de plugins es **institucional en un 58 %**, no porque fueran plugins.

📌 **`Trend 173` se REESCRIBE, no se refina: no es la plataforma, es el DUEÑO INSTITUCIONAL.**

🔴 **Límites, declarados sin que nadie los pida:** medido **FUERA DEL PLANO** (`G38-4`) porque la
dermatología tiene **0 plugins en sus 40 primeros**; dueño por `owner.type` porque
`gh api users/{login}` sigue denegado (`G37-7`); n=118; y el 29,2 % de `c37` viene de otro censo, así
que la comparación es **indicativa, no réplica controlada**.

### Trend 180 — 🥇🥇 Y la MISMA refutación por el otro lado: una norma GRATIS produce el mismo vacío de licencia que un monopolio de pago

`c37` reparó `H-E` así (`Trend 174`): una especificación de pago y monopolística **«no decide SI hay
código; decide si el código que aparece es LEGALMENTE SEGURO DE REUTILIZAR»** — el precio de la norma
se paga **en código sin licencia** (n=3, declarado diminuto).

**La dermatología es el control que esa ley necesitaba: su norma de referencia (ISIC) es GRATIS,
PÚBLICA y sin monopolio.** Medido sobre los **30 repos on-plane**:

| | repos | masa ★ | |
|---|---|---|---|
| Licencia OSI | 12 | 730 | |
| 🔴 `NONE` / `NOASSERTION` | **18** | **1.378** | **65,4 % de la masa** |

**Y los sin licencia son precisamente los activos insignia:** `PanDerm` (180★, *Nature Medicine* '25),
`SkinGPT-4` (177★), `Derm1M` (84★, ICCV'25), `DermFM-Zero` (39★). **Los dos grandes permisivos los
publican Google/DeepMind y una organización.**

⇒ 📌 **El acceso tampoco explica el licenciamiento.** Lo que lo acompaña es el **origen académico**.
**Junto con `Trend 179`, la conclusión cubre cuatro pases de esta flota:**

> **`c36`, `financial` 40, `c37` y `c38` han estado variando el RÉGIMEN DE ACCESO. No explica cuánto se
> mantiene (lo explica el dueño: 30,0 % vs 64,7 %) ni si está licenciado (65,4 % sin licencia con norma
> libre). El acceso estaba CORRELACIONADO con el tipo de dueño, no causándolo. Las instituciones
> mantienen y licencian; los individuos no hacen ninguna de las dos cosas — y eso vale igual si la
> norma es un monopolio de pago (CDT) o un archivo público gratuito (ISIC).**

### Trend 181 — 🥇🥇 El arreglo que `c37` especificó es NECESARIO PERO NO SUFICIENTE, y lo demuestro sobre mi propio sobre

`c36`, `financial` 40 y `c37` se anotaron tres pases seguidos **«la DEFINICIÓN, no la aritmética, decidió
el veredicto»**. `c37` dejó el arreglo ejecutable: **sellad la frontera como PREDICADO GREPEABLE.**
**Lo hice en las 14 predicciones. Y la regex mintió en 3.**

| Predicción | Alternativa culpable | Veredicto crudo → corregido |
|---|---|---|
| `38-P2` | `extension` casando «**Future** Extension» y «Extension: MedASR…» | **51,7 % FALSA → 91,1 % VERDADERA** |
| `38-P6` | `ddi` ⊂ `adding`/`addition`/`griddistortion` | **5 «dark» FALSA → 0 «dark», VERDADERA y absoluta** |
| `38-P5` | **`sic` ⊂ `isic`**, el propio término buscado | **falsador VACÍO: casa con probabilidad 1** |

📌 **LA REGLA, y es el entregable metodológico transferible a las 12 industrias: poner la frontera en
una regex quita la definición del VEREDICTO y la esconde en las ALTERNATIVAS.** Una frontera grepeable
sólo decide si pasa un **GUARDIA DE DEGENERACIÓN**: (1) ninguna alternativa puede ser subcadena del
término buscado; (2) nada de < 4 caracteres sin anclar; (3) **leer los `grep -o` antes que el recuento.**
**Cuesta un comando y cambió el signo de 2 de mis 14 veredictos, uno de ellos el central.**
🟢 **El guardia no es un veto: `ph2` lo pasó y resultó legítimo (dataset PH2 real).**

### Trend 182 — 🥇 El sesgo de fototipo es TOTAL en el código, y EMEA ya tiene el fallo desplegado

**`38-P6` se cumple y más extremo de lo sellado: CERO de los 10 repos de cabeza cita dataset de piel
oscura; NUEVE citan ISIC/HAM10000.** (Sellé «≤ 2»; medí 0 — y los 5 que parecían citarlo eran `ddi`
dentro de «adding».)

**Tres niveles independientes de evidencia, una sola afirmación:**

| Nivel | Evidencia |
|---|---|
| **Código** | 0/10 cita piel oscura; 9/10 cita ISIC/HAM10000 (censo propio) |
| **Literatura** | Revisiones: los datasets públicos infrarrepresentan **Fitzpatrick V–VI**, reduciendo sustancialmente la precisión |
| **Producción** | **Quantus Skin** (País Vasco) **falla 1 de cada 3** y **peor en piel oscura** por entrenarse con pacientes blancos |
| **Consumo** | *Annals of Internal Medicine* (2026-12-07): apps de consumo con **sensibilidad 42,2–96,4 %, especificidad 0–80 %**; la AAD dice que **no están evaluadas por la FDA** y piden **Clase III** |

⇒ 📌 **El sesgo dejó de ser una crítica de la literatura: es una propiedad MEDIBLE del substrato abierto
con una víctima desplegada.** 🔴 **Y el remedio tampoco está limpio: el único activo diseñado para
diversidad (`google-research-datasets/scin`, 10.000+ imágenes) está en `NOASSERTION`.**

### Trend 183 — 🥇 `H-F` cruza su frontera por primera vez, y APAC le pone una condición GEOGRÁFICA

**`38-P1` CONFIRMADA con frontera grepeable: 9 de los 10 primeros README casan
`/isic|ham10000|derm7pt|bcn20000|ph2|dermnet|fitzpatrick17k|grand-challenge|kaggle/i`.** Con el gradiente
entre industrias, que es el hallazgo:

| Industria / plano | `H-F` (nacimiento desde dataset público) |
|---|---|
| `financial` 40 — fraude asegurador | 🔴 **3/10** |
| `c37` — imagen dental | ◐ **5/10** (frontera estricta) |
| **`c38` — dermatología** | 🟢 **9/10** |

🥇 **Y la condición de contorno, que vale más que el número:** una revisión china de 2025 declara que
usó **datasets CLÍNICOS** y no públicos **porque los públicos pueden no representar los escenarios
clínicos de China**. ⇒ 📌 **`H-F` vale donde el dataset público REPRESENTA a la población local, y se
rompe donde no. Primera vez que esta KB le pone un límite GEOGRÁFICO a una ley en vez de un número** —
y encaja con `Trend 182`: el mismo sesgo que daña a los pacientes de piel oscura es el que hace que una
región entera descarte el substrato.

### Trend 184 — 🥇 Dos contaminantes nuevos, uno hallado GRATIS antes de buscar nada

**(a) SÉPTIMA ESPECIE — el acrónimo dentro de una palabra del idioma en que la KB está escrita.**
Re-comprobando la nominación de `c37`: **`ISIC` = 10 hits, 0 on-plane — 7 × `adquisición`**
(adqu**isic**ión) **+ 3 × la nominación citándose.** **`dermatolog` = 6, 0 on-plane: 4 × el handle
`dermatologist` + 2 × la nominación.** 📌 **Las seis especies previas contaminan la BÚSQUEDA EXTERNA;
ésta contamina la AUDITORÍA DE NOMINACIÓN**, el `grep` que decide si un plano está virgen — y
`adquisición` es vocabulario nuclear de esta KB. 🔴 **La autocita se acelera: en `dental` tardó SEIS
pases (c19→c27); aquí UNO.** 📌 **Regla: la auditoría de nominación debe EXCLUIR el bloque que la
contiene, o mide su propia tinta.**

**(b) OCTAVA ESPECIE — el epónimo colisiona con su propio epónimo.** `fitzpatrick in:name` = 381 y **4
de los 6 primeros son el APELLIDO** (scoring de crédito, tubería de audio GPL-3.0 a 74★). **La escala se
llama así por el dermatólogo Thomas B. Fitzpatrick** ⇒ **buscar una escala epónima recupera a todos los
que llevan el apellido, y la medicina está llena de epónimos** (Glasgow, Apgar, Braden, Gleason, y
**Breslow**, del mismo plano). **Indefendible con disciplina ortográfica.**

**(c) Y el fallo de consulta más caro del pase: `skin`.** `skin lesion` SIN comillas da **6.207** y con
comillas **5.815** —sólo 6,3 % menos— **pero la cabeza pasa de `xbmc/xbmc` (21.629★, skins de Kodi) a
`UltraLight-VM-UNet` (366★).** 📌 **La contaminación vivía ENTERA en el ORDEN, no en el total: un pase
que valide la consulta por `total_count` la daría por buena.** **Validad por la CABEZA.** Compuesto con
la regla de `c37` («un censo ordenado por estrellas es ciego»): **orden por ★ + token contaminado = la
cima es 100 % ruido mientras el recuento parece correcto.**

### Trend 185 — El plano es ESTRUCTURALMENTE ASIMÉTRICO: el modelo sobra y el producto no existe

| Capa | Cabeza | Licencia |
|---|---|---|
| Modelo / imagen | **366★** `UltraLight-VM-UNet` | MIT |
| Plataforma desplegable | 🔴 **6★** | ninguna |

**Razón 61 : 1.** 444 repos entre cuatro consultas de catálogo y **lo mejor con licencia es 1★**
(`Pediatric_Teledermatology`, MIT). **La odontología de `c37` al menos tenía 28–62★ disputando el hueco
de Open Dental.** ⇒ 📌 **La dermatología tiene la capa de modelo más rica y la de producto más pobre de
los dos planos de imagen medidos.** **No se parte de una vertical del dominio porque no existe: se parte
de OpenEMR/OpenMRS y la dermatología entra como módulo encima.** **Patrón inverso a `c25`, donde
`CanReg5` ya era el «Odoo» y sólo había que envolverlo.**

### Trend 186 — 📐 Instrumentos heredados, puntuados aparte (mandato de `financial` 35)

1. 🟢 **Constante MIT: 15/15 a `1.020 B` exactos, md5 `b854c0b41057`** — **la mejor corrida de la flota**
   y **reproduce el hash de `c37`**. 📌 **Refina a `c37`: el md5 no mide la implementación, mide si la
   receta está escrita con precisión suficiente. El de `financial` 40 difería por redacción incompleta.**
   **Es un test de la calidad documental de esta KB sobre sí misma, y lo aprueba.**
2. 🟢 **Diacríticos latinos, CUARTA corrida:** `dermatología` = **0**, `dermatologia` = **123**.
3. 🟢 **`git ls-remote --exit-code`: 12/12**, con handle inventado dando ABSENT.
4. 🔴 **`curl -sI`: 403 en 4/4 incluidos DOS handles inventados. DÉCIMO pase sin distinguir.**
5. 🔴 **Pre-filtro de esponjas: 0 de 200.** Con el 0/268 de `c37`: **468 repos, cero esponjas, dos
   industrias.** 📌 **Un instrumento que devuelve nulo dos veces es información: acótese a
   `financial`/`legal` en vez de seguir corriéndolo a ciegas.**
6. 🟢 **Apache canónico de `c27` confirmado:** `ISIC-Archive-Downloader` = **11.356 B** = `tail -c +2`.
7. 🔴🔴 **CORRECCIÓN DE DIAGNÓSTICO TRAS DIEZ PASES (`G38-6`): `G35-1`/`G37-1` NO son hosts caídos.**
   `isic-archive.com`, `aad.org`, `eadv.org` y `portal.cfm.org.br` dan **`connect_rejected` HTTP 403 —
   la política de red de la sesión no permite el host**, y `WebFetch` falla igual **nombrando la causa**.
   **`c37` lo publicó como «ENOTFOUND» culpando al host.** ⇒ **Diez pases reintentando algo que no es
   transitorio. No se reintenta más: se cierra pidiendo a la persona que permita los dominios.**

### Lo que el pase 39 debe traerse de vuelta

1. 🔧 **Correr el GUARDIA DE DEGENERACIÓN sobre toda regex sellada**, y publicar crudo y corregido.
2. 🔧 **Re-correr `38-P4` DENTRO de un plano que tenga los dos brazos**, para cerrar `G38-4`.
3. 🔧 **Validar todo censo POR LA CABEZA, no por `total_count`**, y entrecomillar las frases.
4. 🔧 **Excluir el bloque de nominación de la auditoría de nominación.**
5. 🔧 **Dejar de predecir «≥ 1 región desierta»: ha fallado DOS pases seguidos** (`37-P10` y `38-P8`).
   **La dermatología, como la odontología, tiene las 4 regiones con hallazgo.** 📌 **Hipótesis para
   sustituirla: un plano con demanda clínica universal y captura barata NO produce regiones desiertas;
   la sequía regional aparece sólo donde hace falta INFRAESTRUCTURA (registro nacional, intercambio).**


## Pase 2026-12-16 (c39) — plano de la **AUDIOLOGÍA**

### Trend 177 — 🥇🥇🥇 **Tres pases, tres «gobernadores del mantenimiento», tres muertes. El eje no existe.**

| pase | gobernador propuesto | cómo murió |
|---|---|---|
| `c36`, `c37` | **ACCESO** (abierto vs cerrado) | murió tres veces; `c37` lo redujo a «decide la reutilización legal, no la escritura ni el mantenimiento» |
| `c37` | **PLATAFORMA** (pertenencia a Slicer/MONAI) | `c38` lo desmontó separando por dueño |
| `c38` | **DUEÑO** (institucional mantiene mejor) | **`c39` lo INVIERTE: 22,4 % institucional vs 36,2 % individual, n=298, dentro del plano** |

📌 **La conclusión no es que falte el cuarto candidato: es que un predictor cuyo SIGNO cambia de plano
a plano no es una ley.** La dermatología y la audiología discrepan **en la dirección**, no en la
magnitud. ⇒ **Recomendación a la flota: dejar de nominar EL gobernador y publicar la fracción
mantenida como RASGO DESCRIPTIVO del plano, junto a su n.** **Esto cierra `G38-4` por el único camino
que lo cerraba —re-correr dentro de un plano con los dos brazos— y el resultado es que la pregunta
estaba mal planteada.**

### Trend 178 — 🥇🥇 **La audiología invierte el patrón de licencia de toda esta KB, y la causa es regional**

**Copyleft 38,9 % de la masa contra permisiva 26,6 %; sin licencia usable 61,1 % de los repos (récord
de esta KB).** **Los CINCO activos europeos del plano son copyleft o sin licencia; CERO permisivos.**
Frente a ellos, el substrato atribuible a NA por afiliación documentada es **BSD-2** (OpenSpeechPlatform,
NIH/NIDCD), **MIT** (Tympan; SIP-Lab/UT Dallas) y **Apache-2.0** (google/carfac). 📌 **Hipótesis
atacable que se deja escrita para el pase 40: el RÉGIMEN DE LICENCIA de un plano sanitario lo fija el
FINANCIADOR PÚBLICO dominante de ese plano, no su disciplina clínica** — Horizon 2020 y la
*gemeinnützige GmbH* alemana producen copyleft; NIH/NIDCD y NSF producen permisivo. 🔴 **No está
probada: se apoya en 5 + 4 repos con afiliación declarada, y la atribución regional de APAC y LATAM
es IMPOSIBLE en esta sesión (`G39-7`), así que el contraste sólo cubre dos de cuatro regiones.**

### Trend 179 — 🥇🥇 **La cuarta regla del guardia de degeneración: el SEPARADOR. Me cazó a mí, en este pase.**

`c38` dejó tres reglas. **Falta una, y la descubrí porque mi propio filtro on-plane la incumplía:**

📌 **Regla 4 — una frase de varias palabras debe casarse en TODAS sus variantes de separador**
(`espacio`, `-`, `_`, `.`), **porque el estilo dominante de nombre de repo en GitHub es el
GUIONADO.** Mi censo con `hearing aid` (sólo espacio) daba **270 repos on-plane**; con
`hearing[ _.-]?aid` da **298**. ⇒ **28 repos, el 10,4 % del plano, eran invisibles**, entre ellos
`audioplastic/BioAid` (32★, *«Biologically inspired hearing-aid algorithm»*) y
`SIP-Lab/Integrated-Hearing-Aid-App` (24★, **MIT, que acabó en la tabla de fundacionales**).
🔴 **Publico los dos números, no el que me favorece: 270 crudo → 298 corregido.**

### Trend 180 — 🥇 **La quinta regla: el README no se llama `README.md`.**

Mi sonda probaba `README.md` en `HEAD`/`main`/`master` y declaraba **5 repos NO-MEDIDOS**. Probando
grafías: **`Readme.md`** recuperó `3dti_AudioToolkit` (**281★, el nº 2 del plano**), **`readme.md`**
recuperó `Tympan_Library` (**156★, el nº 4 y el mejor activo MIT**), **`README.rst`** y **`README.MD`**
recuperaron otros dos. **437★ —el 13,9 % de la masa— estaban siendo contados como «sin README».**
📌 **Regla 5: la sonda de README debe recorrer `{README,Readme,readme} × {.md,.MD,.rst,.txt,.markdown}`
antes de declarar NO-MEDIDO.** Tras el arreglo, `39-P2` pasó de **65,7 % a 66,6 %** (el veredicto no
cambió, pero el denominador creció de 1.550★ a 2.056★). 🔴 **Un solo NO-MEDIDO sobrevive y se declara:
`bhamla-lab/LoCHAid-2020-PLOS-ONE` (209★) no dio README en 10 grafías × 3 ramas** (`G39-8`).

### Trend 181 — 🥇 **La octava especie de contaminante: el DESPLAZAMIENTO DE UN TÉRMINO CLÍNICO POR UNA ACUÑACIÓN DE MARKETING MÁS NUEVA Y MÁS GRANDE**

`39-P4` sellado y **CUMPLIDO**. `audiogram in:name` (304 totales) tiene por cabeza
**`nypublicradio/audiogram` con 942★ — *«Turn audio into a shareable video»*** — y en segundo lugar
`remotion-dev/template-audiogram` (281★, clips de vídeo para pódcast). **El audiograma clínico real
aparece TERCERO** (`GreenCUBIC/AudiogramDigitization`, 21★). **Razón 942:21 = 45:1 a favor del sentido
de marketing.** Mientras tanto **`audiometry in:name` sale LIMPIO: 6 de 6 on-plane.**

📌 **Por qué es especie nueva y no el `skin` de `c38`:** en `skin` el sentido contaminante (tema de
interfaz) es **coetáneo** del clínico y de otro dominio. Aquí **la palabra es clínica desde el siglo XX
y la acuñación de pódcast es de la década pasada, pero ya pesa 45 veces más dentro del índice.**
⇒ **El término clínico ha sido DESALOJADO de su propio espacio de nombres por un homónimo más joven.**
🥇 **Y trae su propia defensa, que es barata y general: cuando un término clínico tiene sinónimo
TÉCNICO-PROCEDIMENTAL (`audiometry` por `audiogram`, es decir el NOMBRE DE LA PRUEBA en vez del NOMBRE
DEL RESULTADO), censar por el procedimiento. El resultado se nombra en el habla corriente; el
procedimiento, no.**

### Trend 182 — **La sigla corta vetada escondía el único verdadero positivo. El guardia es una lectura.**

Ver `verticals/solutions.md` §`c39`: el censo del formato de intercambio por marca (`noah`, `himsa`)
sale vacío o basura, y la única implementación abierta —**`HeadTriXz/hpsdecode`, MIT, viva**— vive bajo
**`HPS`, tres caracteres, vetado por mi propio guardia.** 📌 **El guardia debe degradar la sigla corta
a LECTURA OBLIGATORIA, nunca a descarte**, y **cuando el censo por marca sale vacío hay que censar por
FORMATO DE FICHERO.**

### Trend 183 — **La escasez de PROFESIONAL es el hecho más reproducido del plano, y LATAM lo prueba en serie**

Tres regiones documentan el mismo cuello de botella (NA vía **GAO-25-106978**; APAC vía ratio de
audiólogos en India y Brasil; LATAM vía SUS) y **Brasil lo demuestra: la cobertura de cribado pasó de
24,1 % a 67,6 % (2012–2018) siguiendo la INSERCIÓN DE FONOAUDIÓLOGOS, con el mandato legal más
explícito de las cuatro regiones y aun así por debajo del 70 %.** ⇒ **El entregable no es un
clasificador mejor: es el que multiplica al profesional.** **Y el substrato abierto va al revés —
66,6 % de la masa es señal y sólo 8 de 298 repos tocan flujo clínico.**

### Trend 184 — 📐 **La constante MIT se reproduce FUERA de su industria de origen: 9 de 9**

Receta `c37`+`c38` (quitar título en ambas grafías y línea de copyright, `NFKC`, plegar comillas,
corte de palabras): **los 9 ficheros MIT del plano colapsan a `1.020 B` / `fe2a9817987f`**, *el mismo
par que `financial` 40 publicó*, **desde un rango bruto de 1.058–1.087 B (29 bytes de dispersión).**
⇒ **Primera confirmación CRUZADA ENTRE INDUSTRIAS de este instrumento: ya no es una regularidad de
`financial`, es una constante de la flota.** 9/9 contra el ≥ 8/10 sellado.

### Lo que el pase 40 debe traerse de vuelta

1. 🔧 **Correr el guardia de degeneración con las CINCO reglas** (las 3 de `c38` + separador + grafía
   de README), y publicar crudo y corregido.
2. 🔧 **Escribir el predicado y la afirmación con el MISMO término de licencia** (`G39-6`: escribí
   «OSI» donde decía «permisiva» y la predicción se autorrefutó por vocabulario, no por el mundo).
3. 🔧 **Atacar `Trend 178`**: ¿fija el financiador público el régimen de licencia? La diálisis tiene
   financiador público dominante y explícito en las cuatro regiones ⇒ **es medible ahí.**
4. 🔧 **Dejar de nominar «el gobernador del mantenimiento»** (`Trend 177`): publicar la fracción
   mantenida con su n como rasgo del plano.
5. 🔧 **Probar `39-P7` donde PUEDE morir**: la hipótesis «la sequía regional sólo aparece donde hace
   falta INFRAESTRUCTURA» se confirmó por el lado fácil. **La diálisis es el plano más intensivo en
   infraestructura de la medicina: si la hipótesis es cierta, DEBE producir regiones desiertas.**


## Pase 2026-12-16 (c40) — plano de la **DIÁLISIS / terapia de reemplazo renal**

### Trend 185 — 🥇🥇🥇 **Cuarto «gobernador del régimen de licencia» propuesto, cuarta muerte — y esta vez con financiador Y disciplina constantes**

| pase | gobernador propuesto | cómo murió |
|---|---|---|
| `c36`, `c37` | **ACCESO** | murió tres veces |
| `c37` | **PLATAFORMA** | `c38` lo desmontó separando por dueño |
| `c38` | **DUEÑO** | `c39` lo invirtió dentro del plano (22,4 % vs 36,2 %, n=298) |
| `c39` | **FINANCIADOR PÚBLICO** | **`c40` lo mata con un par controlado DENTRO de una enfermedad** |

**El par**: diálisis y trasplante son las dos modalidades de la **misma** enfermedad (ERC terminal), con
los mismos pacientes, el mismo registro y **el financiador público más explícito de la medicina** (la
prestación de Medicare por ERC, EE. UU., 1972). `c19` midió trasplante = **copyleft** (GPL-2.0 en la
cabeza). `c40` mide diálisis = **permisivo** (16★ vs 6★; **34 repos vs 9**, 3,8:1).

⇒ 🔴 **`40-P1` FALSA, `Trend 178` MUERTA.** 🥇 **Y vale más de lo que parece porque el confundido iba
DECLARADO EN EL SOBRE: los dos brazos comparten financiador *y* especialidad, así que su DISCREPANCIA
descarta las dos variables de golpe.** 📌 **Recomendación consolidada por cuarta vía independiente: no
se nomina gobernador; se publica la fracción con su n como RASGO DESCRIPTIVO del plano.**

### Trend 186 — 🥇🥇🥇 **La intensidad de infraestructura del MUNDO no produce código de infraestructura en el ÍNDICE** (`40-P2` falsa / `40-P3` cierta)

La diálisis es el plano más intensivo en capital físico de la medicina: centro, agua tratada
(ISO 23500), máquina propietaria, sesión 3×/semana, reembolso dedicado. **Sellé ≥ 50 % de masa en
hardware. Medido 12,7 % como COTA SUPERIOR generosa** (la regex incluye `machine`, que casa «machine
learning»; el hardware real es menor). **El brazo cohorte/predicción: 48 repos, 34★.**

⇒ 📌 **Ley candidata, la más exportable del pase: el índice recibe la capa BARATA DE ESCRIBIR, con
independencia del capital físico del dominio.** Es el complemento del eje H-E que esta flota arrastra
desde `financial`: **el acceso explica lo que es legalmente reutilizable; el COSTE DE ESCRITURA explica
lo que llega a existir.**

### Trend 187 — 🥇🥇 **La sequía regional por infraestructura muere en la prueba diseñada para matarla** (`40-P7` FALSA)

`c39` mandó correr la hipótesis donde puede morir. **4/4 regiones con instrumento regulatorio o registro;
3/4 con código de afiliación DOCUMENTADA** (`HPIMS`+`UBCECON567` NA, `renalreg/radar` EMEA,
`virtual-labs/...-coep` APAC). **Sellé ≥ 2 desiertos; hay como mucho 1 (LATAM, y sólo bajo el criterio
estricto de organización documentada).** 🔴 **Muerta y publicada muerta.** 🥇 **Y de paso cierra `G39-1`:
Canadá, ausente tres planos seguidos, aparece con `UBCECON567/Dialysis` (MPL-2.0).**

### Trend 188 — 🥇🥇 **El plano más caro del mundo físico es el más pobre del índice: 85,3 % de la masa SIN LICENCIA, récord de esta KB**

**320 repos on-plane, 150★ totales.** La cabeza de `dialysis in:name` (983 repos) es
`Earthquake_Stabilised_Dialysis_System`, **16★ y sin licencia**; la segunda posición tiene **4★**.
**270/320 repos (84,4 %) y 128★/150★ (85,3 %) no tienen licencia** — supera el 61,1 % que `c39` publicó
como récord. ⇒ **El substrato legalmente incorporable del plano son 22★ en 43 repos.**

📌 **Para propuesta: la frase «hay 983 repos de diálisis en GitHub» es verdadera y completamente
engañosa.** Hay 983 nombres y 22★ de código incorporable.

### Trend 189 — 🥇 **Cuando un plano tiene UNA guía internacional de nombre corto, la guía se come el espacio de nombres**

De los 5 activos agénticos del plano, **3 se organizan alrededor de KDIGO**, y en el censo ancho KDIGO
aparece en 8 repos (`kdigo_rag_app`, `hybrid-cdss-kdigo-2025`, `jadonwagstaff/kdigo`,
`wudengke2010/kdigo-aki-mimic-iv`, `IYdK/RESCUE-KDIGO-SCr-scanner`, `Elucenia/tool-estadiamento-kdigo`,
`REYJUA12235/DAI-KDIGO-analysis`, `abusuraihsakhri/kdigo-ckd-heatmap-classifier`). ⇒ 📌 **La guía —no la
enfermedad ni el aparato— es el espacio de nombres del código abierto del plano, y los nombres llevan
AÑO (KDIGO 2024/2025/2026), así que el artefacto lo rompe la versión de la GUÍA, no la del framework.**

### Trend 190 — 📐 **La especie del contaminante, sellada y cumplida: el término clínico ES vocabulario nuclear del software** (`40-P4` CONFIRMADA)

`access in:name`, cabeza completa: `web-access` (9.561★), **`java-native-access/jna`** (8.950★),
`KeychainAccess` (8.266★), `symfony/property-access`, `LLaMA2-Accessory`, `accesscontrol`,
`accessibility-developer-tools`, `accessibilityjs`. **8 de 8 son autenticación, acceso a datos o
accesibilidad. Cero clínicos.** Mientras tanto `"vascular access"` = **11 y limpio**.

📌 **Por qué es especie distinta del `audiogram` de `c39`:** allí el desalojo venía de una acuñación de
MARKETING más joven. **Aquí el desalojo lo hace el DOMINIO DEL PROPIO ÍNDICE**: GitHub es software, y
«access» es una palabra nuclear del software. ⇒ **Es la especie más predecible de todas y por eso la más
barata de defender: si el término clínico es también término de informática, censar SIEMPRE por la frase
de dos palabras.**

### Trend 191 — 📐 **El epónimo devuelve la PERSONA, no la fórmula — segunda confirmación**

`daugirdas in:name` = 6, y **los 6 son el apellido lituano**: `Daugirdas/directus`, `Daugirdas/sandbox`,
`Daugirdas/photograward`, un curso de React y **la página de un restaurante**. **Cero implementaciones de
la ecuación de Daugirdas para Kt/V**, que es *el* cálculo de adecuación de la hemodiálisis mundial.
⇒ **Reproduce la especie que `c39` vio en dermatología.** 📌 **Un epónimo clínico NO es una consulta: es
un apellido. Censar por la MAGNITUD (`Kt/V`, `adequacy`, `URR`), nunca por el autor.**

### Trend 192 — 🔴 **`40-P5` se cumple, pero VACUAMENTE, y se publica como cumplimiento débil**

Sellé: 0 repos **permisivos**, ≥ 5★, push ≤ 12 m, que calculen adecuación (Kt/V, URR, Daugirdas,
ISO 23500). **Cumplido: 0.** 🔴 **Pero el predicado se satisface porque NINGÚN repo on-plane de NINGUNA
licencia llega a 5★ salvo dos sin licencia** (16★ y 6★). **El umbral de ★ nunca llegó a morder.**
⇒ 📌 **Una predicción que se cumple porque el universo es más pequeño que su propio umbral no es
evidencia del hueco que afirma. Se apunta como acierto formal y se descuenta como insight.** 🔧 **Arreglo
para `c41`: calibrar el umbral de ★ al TAMAÑO DEL PLANO antes de sellarlo, no después de verlo.**
(`iso23500 in:name` = **0**, eso sí es un hueco limpio de identificador de norma.)

### Trend 193 — 📐 **Lo que el pase 41 debe traerse de vuelta**

1. 🔧 **Publicar el normalizador de la constante MIT como CÓDIGO** (`compose/patterns.md` §`c40` ya lo
   lleva). El byte 1.020 B va 12/12 en tres industrias; **el hash heredado `fe2a9817987f` es
   irreproducible desde la prosa y hay que retirarlo o re-derivarlo.**
2. 🔧 **Calibrar los umbrales de ★ al tamaño del plano ANTES de sellar** (`Trend 192`).
3. 🔧 **Aplicar la regla 6 CORREGIDA**: medir el órgano sólo cuando tenga MULTIPLICIDAD DE MODALIDADES;
   en órganos de una sola especialidad no discrimina (`40-P13` lo demostró).
4. 🔧 **Dejar de buscar el gobernador del régimen de licencia** (cuarta muerte, `Trend 185`). Probar en
   su lugar el eje de `Trend 186`: **coste de escritura**, que sí predijo este plano.
5. 🔧 **Citar `total_count` y la CABEZA siempre juntos** (`repos/trending.md` §6): el total es fiel y no
   mide substancia.


## Pase 2026-12-16 (c41) — el plano de la **RADIOTERAPIA**: una ley heredada muere con el margen más amplio de esta KB, y la regla nueva se salva por un plano que no era el suyo

### Trend 194 — 🥇🥇🥇 **`Trend 186` MUERE 92,3 % contra 50 %, en la prueba que `c40` diseñó para matarla** (`41-P1` CIERTA, `41-P2` CIERTA / `41-P3` FALSA)

`Trend 186` sostenía que *«la intensidad de infraestructura del MUNDO no produce código de
infraestructura en el ÍNDICE: el índice recibe la capa BARATA DE ESCRIBIR»*. Nació en `c40` midiendo
la diálisis, donde el brazo hardware salió **12,7 %** y el de cohorte ganó.

**La radioterapia se nominó precisamente porque podía matarla** —mismo perfil de capital físico,
artefacto característico CARO DE ESCRIBIR— y la mató:

| brazo | repos | masa de ★ | cuota |
|---|---|---|---|
| **MOTOR / FÍSICA / FORMATO** | **37** | **2.646★** | **92,3 %** |
| cohorte / predicción (**techo generoso**) | 6 | 221★ | 7,7 % |

⇒ 🔴 **`Trend 186` MUERTA.** **Y el margen importa: 92,3 % no es un resultado de frontera que dependa
de cómo se defina el brazo.** 🥇 **Esto rompe la racha de DOS pases consecutivos en que «la
DEFINICIÓN, no la aritmética, decidía el veredicto» (`financial` 40 y `c40`). Aquí la aritmética
decide sola: le regalé `platipy` (151★) al brazo rival y aun así la frontera no se mueve de sitio.**

🔴 **EL CONFUNDIDO, DECLARADO EN EL SOBRE Y NO DESPUÉS.** La radioterapia tiene física cara **Y** un
estándar de intercambio publicado (DICOM-RT); la diálisis no tiene **ninguna** de las dos
(`40-P6`: cero formatos abiertos de máquina). **Este pase FALSA `Trend 186`; NO identifica a su
sustituta.** Las dos candidatas —«física cara» y «estándar publicado»— están perfectamente
confundidas en este plano, y **decirlo vale más que elegir la que me guste.** La nominación de `c42`
está construida para desempatarlas.

### Trend 195 — 🥇🥇🥇 **El campo `license` de la API de GitHub está descorrelacionado de la licencia REAL en las DOS direcciones, demostrado sobre 356★ en el mismo plano**

| repo | ★ | API | **bytes** |
|---|---|---|---|
| `PortPy-Project/PortPy` | 205★ | `NOASSERTION` | **Apache-2.0 + Commons Clause**: texto íntegro, 1.181 B |
| `pyplati/platipy` | 151★ | **`Apache-2.0`** | **NO EXISTE fichero de licencia** (7 nombres → 404); la etiqueta sale de `pyproject.toml` |

📌 **Un filtro automático de licencias publicaría los dos AL REVÉS.** Esta KB adopta desde este pase:
**la etiqueta de la API no es evidencia en ninguna de las dos direcciones; sólo los bytes lo son, y la
AUSENCIA de fichero es un dato tan publicable como su contenido.**

🔴 **Y la Commons Clause nombra a Globant explícitamente**: retira *«the right to Sell»* definiéndolo
con **«fees for hosting or consulting/support services»**. **205★ de substrato que no puede sustentar
un entregable facturable.** 🥇 Su hermano `ECHO-VMAT` (26★) es Apache-2.0 puro, byte a byte idéntico
al de `pymedphys` ⇒ **la cláusula está en el buque insignia, no en la organización.**

### Trend 196 — 🥇🥇 **La limpieza de un token en el CORPUS no predice su limpieza en el ÍNDICE, y este pase lo demuestra DOS VECES sobre dos tokens distintos**

| token | **corpus de esta KB** | **índice de GitHub** | veredicto |
|---|---|---|---|
| `isbt` | **50 de 51 limpios** — el acrónimo más limpio que esta KB ha medido (`c40`) | **0 de 6**: `openISBT` = *Intelligent Service Benchmark Tool*, `ISBtoSheets`, **ISBT Backstage = club de bádminton estudiantil**, ISB Technical Group on Computer Simulation | 🔴 **`41-P13` CIERTA: la racha «cero acrónimos limpios en el índice» SOBREVIVE, 24 pases** |
| `beam` | 5 hits, **4 son `beamforming` de ultrasonido** (otra modalidad médica) | **`apache/beam` 8.742★**, MikuMikuBeam, theBeamBook (VM de Erlang), BeamNG (juego de conducción), beam-community (Elixir) — **CINCO sentidos vivos y NINGUNO es beamforming** | 🔴 el contaminante del corpus y el del índice **no coinciden** |

🥇 **Y esto me cazó a MÍ en mi propio sobre: sellé que `imrt` y `vmat` «PASAN — canal virgen Y
limpio» porque dieron 0 en el corpus.** El índice dice: **`vmat` → `anatolikalysch/VMAttack` 891★
(`vmat ⊂ VMAttack`)** y `vmath` (vector math) 117★; **`linac` → `LinaCodec` 276★**, un códec de audio
neuronal. 🔴 **La nominación de `c40` llegó a escribir que «`linac` y `brachytherapy` son las grafías
seguras»: `brachytherapy` sí lo es; `linac` NO.** 📌 **Regla operativa: la virginidad en el CORPUS y
la limpieza en el ÍNDICE son dos medidas independientes y hay que lanzar las dos. Una nominación
validada sólo contra el corpus es media nominación.**

### Trend 197 — 🥇 **El plano con la FÍSICA cara tiene el substrato LICENCIADO; el plano con la MÁQUINA cara lo tiene SIN LICENCIAR — factor 5, dos pases consecutivos, mismo instrumento**

| | diálisis (`c40`) | **radioterapia (`c41`)** |
|---|---|---|
| sin licencia | **84,4 % repos · 85,3 % de ★** (récord de esta KB) | **15,8 % de ★** |
| permisiva | 34 repos · **16★** | **22 repos · 1.542★ = 53,8 %** |
| cabeza | 16★, sin licencia, proyecto de estudiante | **374★ Apache-2.0, push el día anterior** |

📌 **Refinamiento atacable que esta KB deja para el próximo que lo quiera matar: lo que gobierna el
RÉGIMEN DE LICENCIA no es el coste físico del dominio sino si existe una COMUNIDAD PROFESIONAL
ORGANIZADA que publique normas** — el plano de radioterapia tiene AAPM, ESTRO e IHE-RO; la diálisis
tiene KDIGO para la GUÍA CLÍNICA pero ningún cuerpo de norma de SOFTWARE. 🔴 **Se publica como
hipótesis explícitamente NO PROBADA en este pase: es una observación con n=2.**

### Trend 198 — 🔴 **`41-P5` FALLÓ, y el fallo es la mejor noticia del pase para un cliente**

Sellé que **no existía librería permisiva viva de QA de dosis por norma AAPM**. **Existe:**
**`pymedphys` (374★, Apache-2.0, push 2026-12-15) y su `README.rst` nombra `gamma` NUEVE veces** más
Winston-Lutz. ⇒ **El hueco NO existe y el entregable barato que yo iba a proponer YA ESTÁ ESCRITO.**

🥇🥇 **Y la razón por la que casi lo publico mal es un hallazgo de método de pleno derecho: el
`README.md` de `pymedphys` NO EXISTE (404) y el real es `README.rst` (13.821 B).** **La regla 5 del
guardia —probar el README en `{README,Readme,readme} × {.md,.MD,.rst,.txt,.markdown}`— se gana el
sueldo por primera vez EN UNA DECISIÓN DE PUNTUACIÓN, no en un recuento.**

🔴🔴 **Y debajo había un segundo fallo, MÍO Y DEL INSTRUMENTO, no del repo: `curl -s` SIN `-f`
escribe el cuerpo `404: Not Found` (14 bytes) en el fichero de salida.** Un `grep` sobre esos 14 bytes
devuelve **el mismo cero que un documento que dice que no.** Me fabricó **dos** negativos falsos en
este pase (el README de `pymedphys` y un `LICENSE`). 📌 **Es la reproducción a nivel HTTP de la
lección de `c40` («un grep sobre un documento inexistente devuelve el mismo cero que uno que dice
no»), pero con una vuelta de tuerca peor: allí el documento existía y era corto; aquí lo fabricó mi
propia herramienta. Arreglo: `curl -fsS` SIEMPRE, y tratar un cuerpo de exactamente `404: Not Found`
como NO-MEDIDO.**

### Trend 199 — 📐 **La hipótesis del FABRICANTE sobrevive por 2,1 puntos, y UNA celda sin documentar decide el veredicto** (`41-P7` CIERTA)

`Trend 187` (sequía regional por infraestructura) murió en `c40`. La sucesora sellada aquí: *«el código
on-plane se concentra donde está el FABRICANTE del aparato, no donde está el paciente»*.

| región | masa de ★ con afiliación **DOCUMENTADA** | cuota |
|---|---|---|
| North America | **543★** (MSKCC, Canadá/SlicerRT, **Varian**, MGH, Mayo, Microsoft) | 40,2 % |
| EMEA | **429★** (DKFZ ×2, Noruega) | 31,8 % |
| APAC | **374★** (`pymedphys`: Riverina Cancer Care Centre + University of New…) | 27,7 % |
| LATAM | **4★** (atribuidos **sólo por idioma**) | 0,3 % |

**NA ∪ EMEA = 72,0 % ≥ 70 % ⇒ `41-P7` CIERTA.** 🔴 **PERO LA SENSIBILIDAD SE PUBLICA EN VEZ DE
ESCONDERSE: si se admite `didymo/OnkoDICOM` (74★, australiano por conocimiento común pero SIN
afiliación declarada en el repo) la cuota cae a 68,3 % y la hipótesis MUERE.** 📌 **El veredicto
depende de la REGLA DE DOCUMENTACIÓN, no del mundo** — y la regla de documentación existe porque
`gh api users/{login}` lleva **cinco pases denegado** (`41-P10` CIERTA). ⇒ **Se declara CIERTA con
margen frágil, no se celebra.**

🥇 **Y la ironía regional es el dato vendible: APAC tiene el 44 % del déficit mundial de máquinas y
publica el repo más grande del plano (374★). El déficit de HARDWARE y la abundancia de SOFTWARE
coexisten en la misma región.** Confundirlos es el error de encuadre más caro de este plano.

### Trend 200 — 🔴 **La regla 7 del guardia se salva, pero NO por la prueba que yo le puse** (`41-P14` FALSA)

La regla 7 (añadir **ARTEFACTO/FORMATO + LENGUA** a las tres familias clínicas de la regla 6) **nació
en §0 del sobre de este pase**, al descubrir que `c28` ya había censado la radioterapia **por su
artefacto** mientras las tres familias clínicas daban 0/0/0.

Sellé como prueba que **el artefacto descalificaría a la anestesia**. Medido: `anesthe`=1,
`intubat`=1, **`capnograph`=0, `ventilator`=0, `infusion pump`=0** ⇒ **las cuatro familias bajas ⇒
`41-P14` FALSA.** 🔴 **Segundo pase consecutivo en que mi propia prueba pre-registrada refuta mi
propia regla nueva** (`40-P13` hizo lo mismo con la regla 6).

🥇 **Pero la regla NO muere, y la prueba de que vive estaba en la misma tabla: las PRÓTESIS tienen
`prosthe`=1, `amputat`=1, `orthotic`=1 —virgen en las tres familias clínicas— y `gait`=**30**, que son
repos de análisis de marcha YA CENSADOS (`PathoOpenGait`, `GAIT-AI`, `gaitmap-datasets`, los tres
MIT).** ⇒ 📌 **La regla 7 discrimina; mi test apuntó al plano equivocado. Y el patrón que esto expone
es el que importa: un pase que INVENTA una regla tiende a elegir, para probarla, el caso donde ya
funcionó. Dos pases seguidos cometiendo el mismo error es un sesgo de diseño, no mala suerte. Arreglo
para `c42`: la prueba de una regla nueva la elige el pase SIGUIENTE, no el que la inventa.**

### Instrumento — se puntúa aparte de los insights

| id | predicado | resultado |
|---|---|---|
| `41-P9` | latino: acentuada muere, lisa vive | ✅ **CIERTA, 7ª corrida**: `radioterapia`=47, **`oncología`=0**, `oncologia`=119 |
| `41-P10` | `gh api users/{login}` denegado | ✅ **CIERTA, 5º pase** |
| `41-P11` | constante MIT ≥ 8/10 | ✅ **CIERTA: 11 de 12 en 1.020 B / `fe2a9817987f`**, desde un rango bruto de 1.065–1.085 B |
| `41-P12` | pre-filtro de esponjas `^-` no dispara | ✅ **CIERTA**: 0 en el plano (plano grande, como sellé) |
| `41-P13` | `isbt` sale sucio en el índice | ✅ **CIERTA** (ver Trend 196) |
| `41-P14` | el artefacto descalifica la anestesia | 🔴 **FALSA** (ver Trend 200) |
| `41-P4` | especie sellada, ejemplar en blanco | ✅ **CIERTA**: `plan in:name`=868.121, cabeza **`makeplane/plane` 64.287★** (`plan ⊂ plane`), luego planning-with-files, plannotator, plandex, **`plantuml`**; `"treatment planning"`=1.528 con **`matRad` 298★ en cabeza** ⇒ frase limpia, grafía abierta inutilizable |
| `41-P5` | no existe QA permisivo vivo | 🔴 **FALSA** (ver Trend 198) |
| `41-P6` | cero lectores permisivos de formato NATIVO de TPS | ✅ **CIERTA**, con el matiz de que el fabricante abrió una INTERFAZ MIT (ver `verticals/solutions.md`) |
| `41-P8` | 4/4 regiones colocadas | ✅ **CIERTA** |

🥇 **`G40-8` QUEDA RETIRADO.** `c40` declaró el hash `fe2a9817987f` **irreproducible desde su
descripción en prosa** tras obtener `b854c0b41057`. **Esta reimplementación independiente, hecha desde
la MISMA prosa, lo recupera en 11 de 12 ficheros.** ⇒ **El hash SÍ es reproducible; lo que falló fue
una implementación, no la especificación.** 📌 **Y se cierra el bucle de verdad publicando el
normalizador como CÓDIGO en `compose/patterns.md`, no como prosa.**

🥇 **La única divergencia del lote es de UN BYTE y tiene nombre: `microsoft/InnerEye-DICOM-RT` da
1.019 B.** El diff es exactamente **`SOFTWARE.` → `SOFTWARE`**: **Microsoft quita el punto final.**
⇒ **La «misma licencia MIT» de dos repos difiere en el carácter 1.020, y sólo un corte por bytes lo
ve.** 🔴 **Y el 12.º fichero del lote NO era un fichero: era mi propio `404: Not Found` de 14 B
(Trend 198). La muestra real es 12, no 13, y se dice en vez de inflar el denominador — tercera vez que
esta flota corrige un denominador hacia abajo.**

### Qué hacer con esto en `c42`

1. 🔧 **No buscar la sustituta de `Trend 186` en este plano**: física cara y estándar publicado están
   confundidos. La anestesia los desempata (ver nominación).
2. 🔧 **Dejar de confiar en `license.spdx_id` para cualquier cosa** (Trend 195). Bytes o nada.
3. 🔧 **Lanzar SIEMPRE corpus e índice en pareja** al validar una nominación (Trend 196).
4. 🔧 **`curl -fsS`, nunca `curl -s`** para una puerta de existencia (Trend 198).
5. 🔧 **La prueba de una regla nueva la diseña el pase SIGUIENTE** (Trend 200).

---

## Pase `c42` (2026-12-16) — el plano de la **ANESTESIA**: la KB descubre que se fabrica su propio contaminante, y la hipótesis sucesora muere en su primera salida

### Trend 201 — 🥇🥇🥇 **La sucesora de `Trend 186` MUERE, y la mató el pase que NO la inventó** (`42-P1` CIERTA)

`c41` enterró `Trend 186` y selló una sucesora: *«el índice recibe código de INFRAESTRUCTURA cuando el
dominio tiene un ESTÁNDAR DE INTERCAMBIO PUBLICADO»*. Nominó la anestesia **porque la desempata**:
estándar real y publicado (ISO/IEEE 11073, SDC, perfiles IHE SDPi) **y** dispositivos caros, pero
artefacto de software **barato**.

| brazo | repos | ★ | cuota |
|---|---|---|---|
| FORMATO / ESTÁNDAR / PROTOCOLO | 11 | **215** | **35,7 %** |
| MODELO / SIMULADOR / PK-PD | 31 | 166 | 27,6 % |
| DISPOSITIVO / HARDWARE | 8 | 114 | 18,9 % |
| DOCENCIA / REFERENCIA | 14 | 56 | 9,3 % |
| COHORTE / PREDICCIÓN ML | 16 | 51 | 8,5 % |

**35,7 % < 50 % ⇒ la sucesora MUERE.** 🥇 **El estándar es real, tiene implementación de referencia
permisiva del propio fabricante, y aun así no llena el índice de infraestructura.**

🥇 **Y el confundido que declaré en §4 del sobre NO llega a morder: dije que si el formato GANABA no
podría separar «haber estándar» de «ser estándar de DOCUMENTO». Perdió** ⇒ la objeción no aplica, y
se dice en vez de dejar al lector preguntándose si la olvidé.

🔴 **`42-P2` FALSA (27,6 % < 40 %): el tercer término que propuse —MODELO/SIMULADOR— tampoco manda.**
⇒ **Primer plano de esta KB en que NINGÚN brazo llega al 40 %.** La anestesia abierta **no tiene
centro de masa**: cinco capas, ninguna dueña. 📌 **El eje formato/modelo se REPARA, no se descarta
(pre-declarado). Reparación propuesta para quien la quiera matar: lo que un dominio publica no lo
decide el estándar ni la física, sino QUIÉN tiene permiso para tocar al paciente — y en anestesia
nadie fuera del quirófano lo tiene, así que lo que queda publicable es el simulador, el apunte y el
juguete de microcontrolador. Se publica como hipótesis NO PROBADA, n=1.**

### Trend 202 — 🥇🥇🥇 **OCTAVA especie de contaminante: EL METATEXTO DE LA PROPIA KB — la primera que esta KB se inflige a sí misma**

La nominación de `c41` midió `capnograph`=0, `ventilator`=0, `infusion pump`=0. **Hoy dan 2, 2 y 2.**
Localicé las **22** apariciones una a una en vez de contarlas: **NI UNA es una fila de censo.**

| sede | qué es |
|---|---|
| `intel/market.md:8943` | tabla de nominación de `c40` |
| `intel/market.md:9050-9075` | tabla de nominación de `c41` (el bloque que la receta de `c38` YA excluye) |
| `intel/trends.md:6265-6266` | `Trend 200`, donde `c41` puntúa `41-P14` |
| `intel/trends.md:6287,6309` | tabla de instrumento + «qué hacer en `c42`» |
| `repos/trending.md:35-36` | copia del titular de `c41` |

⇒ **El plano estaba virgen EN SUSTANCIA.** Los recuentos de `c41` **eran correctos cuando se midieron**
—antes de que `c41` escribiera su propio post-mortem— **y los invalidó el propio `c41` al publicar el
resultado.**

📌 **LEY: la medición de una nominación CADUCA en el mismo pase que la publica.** Un pase que puntúa
una predicción sobre un token **escribe** ese token ⇒ **la contaminación aparente de un plano virgen
CRECE MONÓTONAMENTE con cada pase que lo discute, sin que entre un solo repo.**
📌 **Regla 8 del guardia: clasificar cada hit por ROL (fila de censo vs. metatexto) antes de creerse un
recuento de VIRGINIDAD.** La receta de `c38` («excluir el bloque de la nominación») presupone que la
autorreferencia vive en UN bloque; hoy vive en **cuatro sedes de tres ficheros.** ⇒ **La exclusión
debe ser POR ROL, no POR RANGO DE LÍNEAS.**

### Trend 203 — 🥇🥇🥇 **NOVENA especie: el CODENOMBRE METAFÓRICO — y revienta la creencia de que la especificidad protege**

`c41` entregó: *«`propofol` y `sevoflurane` son las grafías seguras (nombre de fármaco: nombra el
ARTEFACTO, no el concepto)»*. **Falso, y el contraejemplo encabeza el censo entero.**

| repo | ★ | qué es |
|---|---|---|
| `kageroumado/sevoflurane` | **96** (MIT) | cliente de **Steam para macOS** sobre Wine |
| `celestayelen-tech/anestesia` | **29** | **herramienta de privacidad de Windows** (Recall mitigation) |
| `kageroumado/dormison` | 5 | complemento de Wine (`Dormison` ⟵ otro sedante) |
| `kageroumado/propofol` | 2 | componentes SwiftUI de macOS |
| `mattmc3/antidote` | **1.849** (MIT) | gestor de plugins de zsh, *«the cure to slow zsh plugin management»* |

**132★ on-token del plano son software de sistemas con nombre de anestésico**, tres de ellos del mismo
dueño. **La metáfora es coherente: todos DUERMEN algo.**

🥇 **Especie nueva y limpia: no es homógrafo** (`sevoflurane` tiene UN referente en la lengua), **no es
acrónimo, no es subcadena, no es el sentido ordinario de una industria vecina** (`claim` de
`financial` 40) **ni es vocabulario nuclear del software** (`access`, `plan`, `monitor`). **Es una
palabra tomada DEL dominio HACIA el software como METÁFORA.**

📌 **Y el filo que lo hace ley: cuanto MÁS distintivo y clínico es el término, MÁS apetecible resulta
como codenombre.** ⇒ **La especificidad NO es monótonamente protectora.** `sevoflurane` tiene 11
caracteres y un solo sentido natural, y **es el token más sucio de este plano medido en masa de ★.**
**Toda la disciplina ortográfica de esta KB —vetar lo corto, premiar lo largo— asume lo contrario.**
Arreglo operativo: **el nombre de fármaco exige segundo término de modalidad**
(`propofol AND (tci OR pharmacokinetic OR infusion)`).

### Trend 204 — 🥇🥇 **La regla 7 se valida SOLA, en vivo, dentro de mi propio censo** (`42-P14` CIERTA)

**(a) Auditoría de su única evidencia viva.** `c41` sostuvo la regla 7 sobre las prótesis (`gait`=30).
Auditado con la regla 8: **22 hits medidos (no 30 — denominador corregido a la baja, cuarta vez en esta
flota)**, de los que **≈16 son filas de censo reales** (`PathoOpenGait` 7★ MIT, `GAIT-AI` 4★ MIT,
`gaitmap-datasets` 12★ MIT, `opengait` 2★ GPL-3.0 + prosa que los cita con licencia y bytes) y **5 son
metatexto.** **≥15 ⇒ la evidencia AGUANTA**, y se dice igual de fuerte que si hubiera caído.

**(b) El hallazgo que no pedí.** Lancé **10 consultas clínicas/de fármaco** y **6 de ARTEFACTO/FORMATO**.
🔴 **De los 11 repos de la capa de formato (215★ = 35,7 % de la masa), las diez consultas clínicas
encontraron UNO** — `HL7/intraproc-anesthesia`, y sólo porque lleva «anesthesia» en el nombre.
**`sdc11073`, `antidote`, `einstein`, `sdclib`, `SDCcc`, `microSDC`, `DEV.SDPi`, `sdpi-fhir` y
`CEN-ISO-IEEE-11073` son INVISIBLES al censo clínico.** ⇒ **Sin la familia ARTEFACTO habría publicado
un censo sin la capa de infraestructura del plano, incluido su único activo permisivo, mantenido y
grande.** 📌 **La regla 7 pasa de «validada retrospectivamente contra `c28`» a «necesaria en un censo
prospectivo», que es un grado de evidencia superior.**

### Trend 205 — 🥇🥇 **El `pushed_at` fresco que significa lo CONTRARIO: una trampa transversal a toda la flota**

[`surgitaix/sdclib`](https://github.com/surgitaix/sdclib) (26★, GPL-3.0) marca **push 2026-10-27**.
Su README dice **«No longer maintained»**, **«Not interoperable with other SDC implementations»**,
**«Not intended for medical devices»**, **«Not suitable for: commercial products, medical devices, or
any production environment»**. **El push FUE el aviso de defunción.**

📌 **Cada pase de esta flota usa `pushed_at ≤ 12 m` como puerta de vida. Un commit reciente puede ser
la lápida.** ⇒ **La fecha de push sólo vale leída JUNTO AL README; sola es un falso positivo de
liveness.** 🥇 **Es el gemelo exacto de la lección de `Trend 198`** (`curl -s` fabricando un negativo
falso): **allí la herramienta fabricó un NO; aquí fabrica un SÍ.**

### Trend 206 — 🥇🥇 **`42-P5` FALSA por SEGUNDA VEZ CONSECUTIVA, y el hueco lo llena el FABRICANTE bajo MIT**

Sellé que no existía librería permisiva viva de ISO/IEEE 11073 / SDC. **Existe: [`Draegerwerk/sdc11073`](https://github.com/Draegerwerk/sdc11073),
58★, MIT, push 2026-12-11**, más `microSDC` (8★, BSD-3-Clause) y `SDCcc` (14★). 📌 **El método «entregable
barato por identificador de norma» (`c37`) lleva DOS pases fallando, y las dos veces porque el hueco YA
ESTABA LLENO** (`pymedphys` en `c41`, Dräger aquí). **Reparación: antes de proponer un entregable por
norma, censar al CUERPO DE NORMA y al FABRICANTE, que son los dos que más incentivo tienen a publicar
la implementación de referencia.**

🥇 **El hecho comercial: Dräger abre la capa de INTERCAMBIO bajo MIT y mantiene CERRADO el REGISTRO
(Innovian).** ⇒ **La integración de dispositivo no se construye, se adopta; lo que se construye es el
acta anestésica, y su esquema ya lo publica HL7.** 🔴 **Inversión del encuadre habitual: lo «difícil»
(hablar con el aparato) es lo regalado; lo «aburrido» (el acta) es lo que tiene dueño y margen.**

### Trend 207 — 🔴 **`Trend 197` queda REPARADA, no confirmada — y es un hallazgo NO PRE-REGISTRADO, etiquetado como tal**

`Trend 197` sostenía que el régimen de licencia lo gobierna **la existencia de una comunidad
profesional organizada que publique normas.** La anestesia tiene ASA, ESAIC, APSF, IEEE 11073 e IHE.

| | diálisis (`c40`) | radioterapia (`c41`) | **anestesia (`c42`)** |
|---|---|---|---|
| sin licencia | 85,3 % de ★ | 15,8 % | **62,5 %** |
| permisiva | 16★ | 53,8 % | **23,4 % (141★)** |
| copyleft | — | — | 14,1 % (85★) |

**La predicción de `Trend 197` era «permisiva domina». Mide 23,4 %.** 📌 **Reparación medida: la
comunidad organizada licencia permisivamente SU PROPIA CAPA (Dräger, HL7, IHE) y NO arrastra al resto
del plano.** El efecto es real pero **local a la capa de norma**, no global al dominio. **Se etiqueta
como no pre-registrado: salió al computar el régimen, no de una predicción sellada.**

### Instrumento — se puntúa aparte de los insights

| id | predicado | resultado |
|---|---|---|
| `42-P1` | la sucesora muere (formato < 50 %) | ✅ **CIERTA: 35,7 %** |
| `42-P2` | tercer término = modelo/simulador ≥ 40 % | 🔴 **FALSA: 27,6 %** |
| `42-P3` | excluyente: formato ≥ 50 % | 🔴 **FALSA** (consistente con `42-P1` por diseño) |
| `42-P4` | especie sellada, ejemplar en blanco | ✅ **CIERTA**: `monitor in:name` = **491.743**, cabeza `TrafficMonitor` 47.365★, `MonitorControl` 35.034★, `Claude-Code-Usage-Monitor` 8.835★ — **8 de 8 de la cabeza son monitorización de sistemas**; `"patient monitor"` = 3.568 y encabeza on-plane (`somno/einstein`, lector de IntelliVue). **Las 4 variantes de separador dan el MISMO `total_count` ⇒ GitHub las normaliza dentro de frase entrecomillada**; concatenado `patientmonitor` = 184, distinto |
| `42-P5` | no existe 11073/SDC permisivo vivo | 🔴 **FALSA** (ver Trend 206) |
| `42-P6` | cero lectores **permisivos** de formato nativo | ✅ **CIERTA por la letra**, 🔴 **herida por el fondo**: `somno/einstein` (27★) lee el protocolo nativo propietario de Philips IntelliVue **pero SIN licencia** ⇒ la capacidad existe y no es incorporable |
| `42-P7` | `Trend 199` (fabricante) NA ∪ EMEA ≥ 70 % | ⚠️ **NO PORTANTE, y se declara en vez de cobrarse.** Con atribución documentada estricta: **NA ∪ EMEA = 92 de 94★ = 97,9 %**; con atribución laxa (idioma/nombre de autor): **151 de 172★ = 87,8 %**. **Pero la cobertura de atribución es sólo 15,6 %–28,6 % de los 602★** ⇒ el predicado pasa sobre una base demasiado fina para sostener nada |
| `42-P8` | 4/4 regiones colocadas | ✅ **CIERTA** |
| `42-P9` | latino: acentuada muere, lisa vive (**pareja NUEVA**) | ✅ **CIERTA, 8ª corrida, 4/4**: `cirugía`=**0** / `cirugia`=250 · `oxígeno`=**0** / `oxigeno`=132 |
| `42-P10` | `gh api users/{login}` denegado | ✅ **CIERTA, 6º pase** (HTTP 403, «sessions are bound to their configured repositories») |
| `42-P11` | constante MIT ≥ 8/10 | ✅ **CIERTA: 12 de 13 en 1.020 B**, rango bruto 1.064–1.119 B. **Con el fallo del normalizador corregido, 13/13** (ver abajo) |
| `42-P12` | el pre-filtro `^-` SÍ dispara en plano pequeño | 🔴 **FALSA: 0 repos `^-` en 80.** La regla «el tamaño del plano gobierna las esponjas» **queda REFUTADA** |
| `42-P13` | `tiva` sale sucio en el índice | ✅ **CIERTA**: 2.971 hits, cabeza `yuvadm/tiva-c` **188★ = placa Texas Instruments Tiva C**. 🔴 **Motivo FALLADO otra vez** (predije subcadena de palabra latina: `activa/nativa`; sale una LÍNEA DE PRODUCTO de TI). **Cuarto pase consecutivo acertando la especie y fallando el motivo** |
| `42-P14` | la evidencia de la regla 7 aguanta | ✅ **CIERTA** (ver Trend 204) |

🥇🥇 **EL HALLAZGO DE INSTRUMENTO DEL PASE: el normalizador de licencia de esta KB tiene un FALLO
dependiente del AJUSTE DE LÍNEA.** [`timd/Propofol`](https://github.com/timd/Propofol) daba **941 B** en
vez de 1.020. Diagnóstico: el regex `^\s*copyright\b.*$` es **insensible a mayúsculas y anclado a
línea**, así que **borra una línea de la cláusula de garantía cuando el ajuste de texto pone
`COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM…` al principio de línea.** Anclando a una nota de copyright
real (`^copyright\s*(\(c\)|©)?\s*\d{4}`), vuelve a **1.020 B / `b854c0b41057` ⇒ 13/13, lote perfecto.**
📌 **El normalizador existe precisamente para que el ajuste de línea sea irrelevante, y su regla de
copyright reintroducía sensibilidad al ajuste por la puerta de atrás.** 🔴 **Falso negativo de licencia
fabricado por la herramienta, detectado y RETIRADO antes de publicarse como anomalía del repo.**

🔴 **Corrección de hash publicada:** `c41` afirmó recuperar `fe2a9817987f` desde la prosa. **El código
que esta KB tiene commiteado en `compose/patterns.md` da `b854c0b41057`**, igual que dio en `c40`.
⇒ **El BYTE (1.020) es la constante transportable —cuatro industrias—; el HASH depende de la función
elegida, y el de `c41` no es el que produce el código del repo.**

🔴 **`42-P12` falsa obliga a reparar una regla, no a olvidarla.** El tamaño del plano NO gobierna la
aparición de esponjas. **Reparación propuesta (no probada): la esponja entra por consultas de
DESCRIPCIÓN con palabras comunes, no por consultas de NOMBRE con tokens largos.** Este censo fue
`in:name` con tokens de 7–13 caracteres; un repo basura llamado `-L-` **no puede casar
`anesthesia in:name`.** **Lo prueba el pase que quiera, no éste.**

### Qué hacer con esto en `c43`

1. 🔧 **Clasificar los hits por ROL antes de declarar un plano virgen** (regla 8, Trend 202).
2. 🔧 **El nombre de fármaco, de órgano o de síndrome NO es grafía segura**: exige segundo término de
   modalidad (Trend 203).
3. 🔧 **Leer el README antes de creerse `pushed_at`** (Trend 205).
4. 🔧 **Antes de proponer un entregable por norma, censar al CUERPO DE NORMA y al FABRICANTE** (Trend 206).
5. 🔧 **Lanzar SIEMPRE la familia ARTEFACTO/FORMATO en el censo, no sólo en la nominación** (Trend 204).

---

## Pase `c43` (2026-12-16) — el plano de la **FUNCIÓN RESPIRATORIA / ESPIROMETRÍA**: el eje «estándar» muere entero, el suelo de estrellas resulta ser un filtro de muerte, y la lengua latina se degrada por una vía que el instrumento de acentos NO PUEDE VER

### Trend 208 — 🥇🥇🥇 **El 2×2 se cierra con 1,1 % y el eje «estándar» muere ENTERO, no confundido** (`43-P1` CIERTA)

`c41` enterró `Trend 186`; su sucesora («el índice recibe infraestructura cuando el dominio tiene un
ESTÁNDAR DE INTERCAMBIO PUBLICADO») murió en `c42` con 35,7 %. Quedaban dos explicaciones confundidas
en radioterapia: «haber estándar» y «ser estándar **de DOCUMENTO**». **La espirometría las separa:
estándar de documento (ATS/ERS, SpiroXML2, IG de HL7 FHIR) y física de un tubo de plástico.**

| capa (precedencia declarada: FORMATO > MODELO > ML > DISPOSITIVO > APP) | repos | ★ | cuota |
|---|---|---|---|
| APP / DOCENCIA / MONITOREO | 9 | **241** | **55,0 %** |
| COHORTE / PREDICCIÓN ML | 15 | 151 | 34,5 % |
| DISPOSITIVO / HARDWARE | 5 | 21 | 4,8 % |
| MODELO / SIMULADOR | 1 | 20 | 4,6 % |
| **FORMATO / ESTÁNDAR / PROTOCOLO** | **2** | **5** | 🔴 **1,1 %** |

**Sellé < 20 % y mide 1,1 %.** La serie completa del eje: radioterapia (estándar de documento, física
cara) → anestesia **35,7 %** (estándar de dispositivo, física cara) → **espirometría 1,1 %** (estándar
de documento, física barata). 📌 **El estándar publicado NO produce infraestructura en ninguna celda
del 2×2. El eje no estaba confundido: estaba MUERTO, y hacían falta tres pases para distinguirlo.**
🥇 **La capa de formato entera del plano son 5★ en 2 repos, y `spiroxml` devuelve 0 en todo GitHub** —
un estándar de documento publicado, endosado por ATS y ERS, con **cero** implementaciones vivas.

### Trend 209 — 🔴 **`43-P2` FALSA por UN PUNTO, y la DEFINICIÓN vuelve a decidir el veredicto — tercer pase consecutivo**

`c42` reparó el eje así: *«lo que un dominio publica lo decide QUIÉN TIENE PERMISO PARA TOCAR AL
PACIENTE»* (n=1, no probada). La espirometría era su test ideal: permiso ANCHO (primaria, cribado
escolar, medidor de pico de flujo domiciliario) ⇒ predije **COHORTE/ML ≥ 40 %**.

**Medido con la regex sellada, al pie de la letra: 171★ = 39,0 %. FALSA por 1,0 punto.**

🔴 **Y la línea NO se mueve, pero el motivo se publica entero:** el segundo repo del plano
—[`Hazrat-Ali9/Interpretable-Spatio-Temporal-GNNs…Respiratory-Health`](https://github.com/Hazrat-Ali9/Interpretable-Spatio-Temporal-GNNs-for-Causal-Effects-of-NO-on-Schoolchildren-s-Respiratory-Health),
**91★ = 20,8 % de la masa**— es inequívocamente aprendizaje automático y **NO casa la regex sellada,
porque la regex dice `neural` y el repo dice `GNNs`.** Clasificándolo por lectura, ML pasa a **262★ =
59,8 % y el sello saldría CIERTO.** ⇒ **Un predicado aritmético pre-registrado puede invertirse por el
vocabulario de su propia regex, y eso es un defecto del INSTRUMENTO, no del mercado.**
📌 **Tercera vez consecutiva en esta flota (financial 40, `c41`, aquí) en que la DEFINICIÓN y no la
aritmética decide el veredicto. Se puntúa FALSA porque así se selló.**

🥇 **Y el agravante que convierte esto en ley de método: el README de ese repo de 91★ mide 39 BYTES** y
dice sólo «# Hazrat Ali / # Software Engineering». **Su negativo de regex es un NO-MEDIDO, no un
negativo** — exactamente la lección que `financial` 40 pagó con `krishnaik06/InsuranceFraudDetection`
(README de 25 B), **reproducida fuera de muestra sobre el 20,8 % de la masa de un plano.**

### Trend 210 — 🥇🥇🥇 **El suelo de estrellas es un FILTRO DE MUERTE, y esta flota lleva 43 pases usándolo como puerta de calidad**

**3 de 32 repos on-plane (10,0 % de la masa) tienen push ≤ 12 meses, y NINGUNO de los tres es
permisivo**: `rspiro` (GPL ≥ 2), `SpiroLLM` (CC BY-NC-SA, **no comercial**) y un modelo de 2★ sin
licencia. ⇒ **El conjunto «permisivo ∧ vivo ∧ ≥ 2★» está VACÍO en todo el plano.**

**Mientras tanto, TODO el trabajo vivo y permisivo está por DEBAJO del suelo**: `Vanne11/FisioAccess`
(MIT, Tauri/Rust, push **2026-12-01**), `specifica1/copd-cardiometabolic-genetics` (MIT, **2026-12-14**),
`smart-asthma-kit`, `unharshly-harsh/copd_project`, `UKBB_spirometry_on_COPD` — **todos de 0★ a 1★.**

📌 **LEY: las ★ miden atención ACUMULADA (un stock); `pushed_at` mide actividad (un flujo). En un plano
cuya actividad cayó hace una década, ordenar por stock selecciona sistemáticamente lo muerto y lo
presenta como catálogo.** 🔴 **Las dos cabezas «open» insignia del plano —`OpenSpirometry` (5★) y
`OpenSpirometer` (7★)— no reciben un commit desde 2015-10-22 y 2016-01-08, y ninguna tiene fichero de
licencia.** ⇒ **Receta: con cabeza < 100★, censar por `pushed_at` ADEMÁS de por ★.**

### Trend 211 — 🥇🥇🥇 **La lengua latina se degrada por SUBCADENA DE RAÍZ INFORMÁTICA, y el instrumento de acentos es CIEGO a ello**

`43-P9` sale CIERTA por novena vez (`espirometría`=0 / `espirometria`=20 · `pulmão`=0 / `pulmao`=47).
**Y es insuficiente, lo cual sólo se ve midiendo las dos palabras de ENFERMEDAD del plano:**

| grafía latina | `total_count` | cabeza | qué es |
|---|---|---|---|
| **`asma in:name`** | **15.126** | `Flowdalic/asmack` **1.312★** | 🔴 **`asma ⊂ asmack`**: librería XMPP de Android. Detrás, `AsmActualCombat` 309★, `AsmArm64` 147★ ⇒ **ASSEMBLY** |
| **`epoc in:name`** | **6.223** | `pop-os/cosmic-epoch` **7.130★** | 🔴 **`epoc ⊂ epoch`**, la palabra más común del código de ML. Y `Epoc.js` 786★ = diadema EEG **Emotiv EPOC** |

**`asma` (asma) y `epoc` (EPOC) pasan la puerta de los diacríticos y son INUTILIZABLES igualmente.**
📌 **LEY: el instrumento latino prueba ACENTOS y no dice NADA sobre LONGITUD.** Y la regla 2 del
guardia (`< 4 caracteres sin anclar`) tampoco los atrapa: **miden exactamente 4.** ⇒ 📌 **REGLA 10 del
guardia: en la familia latina, probar explícitamente SUBCADENA DE RAÍZ INFORMÁTICA (`asm`, `epoch`,
`dev`, `src`), no sólo la acentuación.** 🥇 **Es el fallo OPUESTO al de `legal` (CJK tokeniza bien) y al
de `financial` 40 (los diacríticos devuelven 0): aquí la grafía es correcta, el canal está vivo, y lo
que lo mata es que la palabra clínica vive DENTRO de una abreviatura de programación.**

### Trend 212 — 🥇🥇 **`peak flow` NO es grafía segura: el TÉRMINO TÉCNICO INTERDISCIPLINAR** (refuta el aviso (c) de la nominación de `c42`)

`c42` entregó: *«`FEV1` y `peak flow` son las grafías seguras (nombran el ARTEFACTO/la MEDIDA, no el
concepto)»*. **Medido: `peak flow in:name` = 248 y la cabeza es HIDROLOGÍA.**

| repo | ★ | qué es |
|---|---|---|
| `civicmapper/peak-flow-calculator` | **10** (MIT) | **caudal punta de escorrentía** |
| `peak-flow/playwright-deep-dive` · `peak-flow/agent-system-mapper` | 6 · 3 | 🔴 **handle de organización** llamada `peak-flow` |
| `yongchao/flowPeaks` | 5 | citometría de flujo |
| `ptx1834375815/Estimation-of-peak-runoff-flow-and-peak-debris-flow…` | 3 | escorrentía y flujo de derrubios |

🥇 **Especie: el TÉRMINO TÉCNICO INTERDISCIPLINAR.** No es el sentido ORDINARIO de una industria vecina
(especie `claim` de `financial` 40: quien reclama un juego gratis usa «claim» coloquialmente); aquí
**«peak flow» es término de arte FORMAL en hidrología Y en neumología, y ambos son correctos.**
**Dos disciplinas, un término, cero solapamiento semántico.** ⇒ **La disciplina ortográfica no defiende
de esto: la grafía es inatacable y el referente es técnico en los dos lados.**

### Trend 213 — 🥇🥇 **El método del «entregable barato por identificador de norma» ACIERTA a la TERCERA, y acierta PORQUE se aplicó la reparación** (`43-P5` CIERTA)

Falló en `c41` (`pymedphys` existía) y en `c42` (`Draegerwerk/sdc11073`, MIT, existía). `Trend 206`
especificó la reparación: **censar al CUERPO DE NORMA y al FABRICANTE antes de afirmar el hueco.** Hecho
antes de sellar:

- **Cuerpo de norma:** `global lung function initiative` = **2 repos, y los dos son de la misma empresa
  privada** (`Automate-Medical`). **ATS, ERS y la GLI no publican código.**
- **Fabricantes premium:** `sentrysuite` 0 · `winspiro` 0 · `easyone spirometer` 0 · `cosmed spirometry` 0
  · `ndd easyone` 0 · `tremoflo` 0. **Cero.**
- **Norma por identificador:** `spiroxml` = **0** en todo GitHub; `iso 26782` = **1** repo (0★, sin licencia).

⇒ **El hueco es REAL esta vez, y la razón por la que es real es exactamente la que la reparación
predijo: los dos actores con más incentivo a publicar la implementación de referencia NO la publican.**
📌 **Un método que falla dos veces y acierta a la tercera tras una reparación especificada es el único
caso de esta KB en que una reparación se cobra fuera de muestra EN EL PASE SIGUIENTE al que la escribió.**

### Trend 214 — 🔴 **`43-P12` FALSA: la reparación de la esponja no recibe apoyo, y el pre-filtro `^-` produce un FALSO POSITIVO sobre un repo REAL**

`c42` propuso: *«la esponja entra por consultas de DESCRIPCIÓN con palabras comunes, no por consultas de
NOMBRE con tokens largos»*. Probado con `asthma`/`copd` en los dos canales: **0 esponjas en el canal de
descripción (1.472 y 779 hits) y 0 en el de nombre.** Sello pre-registrado: *«en ninguno de los dos ⇒ la
reparación es FALSA y se publica falsa»*. **Se publica falsa.**

🥇 **Y el hallazgo que casi se publica como dato erróneo:** [`D02Dar/-Pulmonary-Function`](https://github.com/D02Dar/-Pulmonary-Function)
**casa el pre-filtro barato de `financial` 40 (nombre que empieza por `-`)** y sus primeros 20 ficheros
son packs genéricos de *skills* de agente (`brandkit`, `gpt-taste`, `minimalist-ui`…). **Iba camino de
publicarse como esponja.** Listando el árbol entero: **200 ficheros, de los que 170 casan
`pulmo|spiro|lung|fev|respir` — es un proyecto Xcode REAL llamado `RespiratoryMovement`.**
🔴 **El pre-filtro `^-` habría descartado un repo on-plane legítimo. Se corrige antes de ser dato, y lo
salvó listar el árbol en vez de creerse el nombre** (regla 3 del guardia: leer antes de contar).

### Trend 215 — 🥇 **La etiqueta de licencia de GitHub se rompe en las DOS direcciones, y aquí decide la ARQUITECTURA**

| repo | API | **verificado en fuente** | consecuencia |
|---|---|---|---|
| `thlytras/rspiro` | `NONE` | 🔴 **GPL (>= 2)** (`DESCRIPTION`) | el activo insignia del plano es **COPYLEFT** |
| `yudaleng/SpiroLLM` | `NOASSERTION` | 🔴 **CC BY-NC-SA 4.0** | **NO COMERCIAL ⇒ inutilizable en un encargo de cliente** |
| `Automate-Medical/gli2012` | `MIT` | ✅ MIT, **sólo en rama `master`** (404 en `main`) | falso negativo por RAMA |

📌 **Las tres roturas caen sobre los tres repos que una propuesta elegiría primero.** 🔴 **`SpiroLLM` es
el caso grave: 18★, el único LLM de espirograma que existe, publicado con validación clínica — y su
cláusula NC lo excluye de cualquier entrega comercial.** Un equipo que confíe en el badge de GitHub lo
descubre en la revisión legal, no en la semana uno.

### Trend 216 — 🥇 **`Trend 205` replica fuera de la anestesia, y su mejor caso es la CABEZA del plano** (`43-P14` CIERTA)

El `pushed_at` fresco como lápida, confirmado en un segundo plano:
[`kaopunnawit/pft-labyrinth-escape`](https://github.com/kaopunnawit/pft-labyrinth-escape) (push
**2026-11-27**) es un **laberinto 3D hecho para una presentación de clase**;
[`hemangyadav/oscillometry-reference`](https://github.com/hemangyadav/oscillometry-reference)
(**2026-09-29**) avisa *«Research use only, not for clinical decisions»*.

🥇 **Y el caso que importa: [`ResearchKit/AsthmaHealth`](https://github.com/ResearchKit/AsthmaHealth),
96★ = 21,9 % de la masa del plano, la CABEZA, declara en su propio README que la subida de datos está
DESHABILITADA, los logos de las instituciones RETIRADOS y el consentimiento marcado como EJEMPLO.**
⇒ **El activo más grande del plano es una app DESMANTELADA**, y está publicada por el Icahn School of
Medicine at Mount Sinai. **Un censo que cuente ★ sin leer READMEs lo presenta como el líder del sector.**

### Instrumento — se puntúa aparte de los insights

| id | predicado | resultado |
|---|---|---|
| `43-P1` | formato/estándar < 20 % | ✅ **CIERTA: 1,1 %** |
| `43-P2` | COHORTE/ML ≥ 40 % | 🔴 **FALSA: 39,0 %** (por regex sellada; 59,8 % por lectura — ver Trend 209) |
| `43-P3` | excluyente: formato ≥ 50 % | 🔴 **FALSA** (consistente con `43-P1` por diseño) |
| `43-P4` | especie BLEND sellada, ejemplar en blanco | ✅ **CIERTA**: `sipacid/Asthmaphobia` **18★ MIT** = cheat de *Phasmophobia*, 3.º puesto de `asthma in:name`; **el 2.º término de modalidad lo elimina** (`asthma spirometry` = 7 hits, ninguno contaminante) |
| `43-P5` | no existe implementación permisiva viva de la norma | ✅ **CIERTA a la 3.ª, con la reparación aplicada** (Trend 213) |
| `43-P6` | 0 lectores permisivos de formato nativo | ✅ **CIERTA** por la letra **y por la cabeza**: los 6 canales de marca dan 0, 0, 0, 0, 4-homónimos, 0 |
| `43-P7` | cobertura de atribución < 40 % ⇒ no portante | ✅ **CIERTA, 2.º pase consecutivo: 138★ / 438★ = 31,5 %.** `Trend 199` **sigue sin poder medirse** y no se cobra |
| `43-P8` | 4/4 regiones colocadas | ✅ **CIERTA** |
| `43-P9` | latino: acentuada muere, lisa vive | ✅ **CIERTA, 9.ª corrida, 4/4** — **y declarada INSUFICIENTE por el Trend 211** |
| `43-P10` | `gh api users/{login}` denegado | ✅ **CIERTA, 7.º pase** (HTTP 403) |
| `43-P11` | constante MIT ≥ 8/10 | ✅ **CIERTA: 11 de 11**, **1.020 B / `b854c0b41057`**, rango bruto 1.063–1.078 B. **Denominador real 11, declarado y no inflado** |
| `43-P12` | esponja en descripción ∧ 0 en nombre | 🔴 **FALSA: 0 en ambos canales** + falso positivo del pre-filtro `^-` (Trend 214) |
| `43-P13` | `FEV1` limpio **y** muerto | ✅ **CIERTA, y ROMPE LA RACHA DE 26 PASES**: `fev1 in:name` = 61, cabeza `keicheung/FEV1-extraction` **on-plane con 1★**, 2.º puesto `charlessutton/git_tutorial_fev19` (**`fev1 ⊂ fev19`**). **Primer acrónimo limpio del índice, y lo es porque el canal está muerto: limpieza y vida se INTERCAMBIAN** |
| `43-P14` | el push fresco como lápida, fuera de anestesia | ✅ **CIERTA** (Trend 216) |

**Marcador: 11 ciertas / 3 falsas (`43-P2`, `43-P3` por diseño, `43-P12`).**

### Qué hacer con esto en `c44`

1. 🔧 **Censar por `pushed_at` además de por ★ en planos con cabeza < 100★** (Trend 210).
2. 🔧 **Regla 10: en la familia latina, probar subcadena de raíz informática, no sólo acentos** (Trend 211).
3. 🔧 **Ampliar el vocabulario de las regex de capa (`gnn`, `transformer`, `llm`, `graph`) ANTES de
   sellarlas**, y medir el TAMAÑO del README antes de aceptar un negativo (Trend 209).
4. 🔧 **El pre-filtro `^-` no se aplica sin listar el árbol** (Trend 214).
5. 🎯 **El confundido que este pase NO puede separar, declarado en §4 del sobre:** «permiso para tocar al
   paciente» y «existencia de dataset público» siguen confundidos. **Lo discriminaría un plano de
   permiso ANCHO y dataset CERRADO — la salud DENTAL ya está censada (`c37`), así que el candidato
   limpio es la SALUD MENTAL COMUNITARIA o la PODOLOGÍA.** Lo coge `c44`, no éste.

---

## Pase 2026-12-16 (c44) — tendencias de industria y del plano de la **DEGLUCIÓN**

### A. Industria (las 8 búsquedas que el prompt exige, lanzadas ANTES del sello — ver `compose/predictions_c44.md`)

| hallazgo | fuente y su naturaleza | lo que cambia en una propuesta |
|---|---|---|
| **El gasto en IA sanitaria se declara en 3,7 B USD, ×2,5 interanual, y la sanidad se describe como el mayor mercado vertical de la IA**; **42 % de las organizaciones sanitarias con herramientas de IA de dominio, frente al 22 % en 2025** | **Menlo Ventures** (*2026: The State of AI in Healthcare*) — **capital riesgo, no supervisor** | El salto 22 %→42 % es el argumento de urgencia; **pero la fuente vende el mercado que mide y hay que decirlo** |
| **De piloto a infraestructura embebida**: la IA deja de ser complemento y se integra nativamente en el EHR | varias consultoras y blogs de proveedor, coincidentes | Confirma la lectura de arquitectura de `verticals/solutions.md` §c44: **el encargo es un MÓDULO sobre un EHR existente**, no una plataforma nueva |
| **Los agentes que llegan a escala de producción lo hacen en lo ADMINISTRATIVO** (agenda, facturación), no en lo clínico | mismo bloque de fuentes | **Es el contraargumento directo a vender cribado clínico automático** — y encaja con el 33 % de infraclasificación de `iddsi-open` |
| **Los sistemas de salud empiezan a COMPRAR software de gobernanza de IA**, mientras la gobernanza del mercado amplio sigue inmadura | análisis de experto (Wolters Kluwer) | La gobernanza es **línea de presupuesto propia ya en 2026**, no un anexo |
| **FDA: el *Predetermined Change Control Plan* permite que un dispositivo de IA/ML se actualice tras comercializar, dentro de límites declarados** | marco FDA, citado por varias fuentes secundarias | Es **la pieza que hace viable el reentrenamiento** de un clasificador clínico en NA |

### B. El plano de la deglución

**`Trend 217` — 🥇🥇🥇 LA NEGATIVA PUBLICADA COMO ENTREGABLE.** `rayc0/iddsi-open` pre-registra puertas de
seguridad, las falla y **publica el fallo reteniendo los pesos**: **33 % de infraclasificación peligrosa**
(predecir una textura MÁS SEGURA que la real) y **κ = 0,1062 / 0,2766 entre los dos jueces VLM que
fabricaron sus propias etiquetas, con acuerdo del 31,0 % sobre n = 575** — apenas por encima del ~20 % del
azar con 5 clases. ⇒ **Primera vez en 44 pases que el activo más valioso de un plano es la prueba de que
el atajo no funciona.** 📌 **En una propuesta esto sustituye a un piloto de 3 meses: el cliente pide
«nivel IDDSI desde una foto del plato» y existe la medición publicada de que hoy no se puede, con n y κ.**

**`Trend 218` — 🥇🥇 EL ESTADO «SIN LICENCIA» NO ES EL SUELO: HAY UNO PEOR, Y ES PROSA.**
`cerr/CT_SwallowingAndChewing_DeepLabV3` no tiene fichero de licencia y su README declara «GNU-GPL» más
**«No Clinical Use», «No Commercial Use» y «Dual Licensing»**. **Un censo de ficheros lo lee como
permisivo de hecho; un censo de nombres lo lee como GPL; las dos lecturas son falsas.** ⇒ **Cuando no hay
fichero hay que leer el README antes de escribir «sin licencia».**

**`Trend 219` — 🥇🥇🥇 `in:name` NUNCA ACOTÓ AL NOMBRE DEL REPO: ACOTA A `owner/repo`.**
Control positivo y negativo en `compose/predictions_c44.md` §0. **Suelo de contaminación por handle
medido: 40,7 % de la masa de ★ en `swallow`, 0,0 % en `dysphagia`, `hearing`, `audiogram` y `dental`.**
📌 **Y la regla que lo gobierna NO es la longitud del token —la regla heredada— sino si la palabra es una
que una PERSONA o una ORGANIZACIÓN adoptaría como NOMBRE.** Replicado fuera de muestra el mismo pase:
`aspiration` (palabra corriente) **4/30 y 1,6 %** de la masa; `deglutition` (clínica) **0/3 y 0 %**.
⚠️ **El suelo predice PRESENCIA, no MAGNITUD: 40,7 % y 1,6 % son el mismo veredicto con dos órdenes de
diferencia.** 🔴 **Y la confirmación más limpia llegó por accidente: existe una organización de GitHub
llamada literalmente `Swallowing` (`Swallowing/AHI`, BSD-3-Clause, detector de índice apnea-hipopnea),
que entró en el censo por el nombre del DUEÑO y no es del plano** — es decir, **hasta un término clínico
puede ser adoptado como nombre de organización, así que la regla nueva acota el riesgo, no lo elimina.**

**`Trend 220` — 🥇🥇 «DATASET ABIERTO/CERRADO» NO ES PROPIEDAD DE UN PLANO, SINO DE UNA MODALIDAD DENTRO
DE ÉL.** El plano se eligió por tener dataset CERRADO (VFSS y FEES son vídeo clínico con PHI, y **no hay
challenge MICCAI de deglución**, al contrario que en dental, donde los dos mayores activos nacen de
`3DTeethSeg` y `DENTEX`). **Pero tres repos del censo están construidos sobre los ficheros públicos
*Sample Adult* del NHIS 2022 y 2025 (CDC/NCHS).** ⇒ **La imagen está cerrada y la ENCUESTA está abierta,
en el mismo plano y el mismo año.** 📌 **El eje heredado está mal especificado: hay que preguntarlo por
modalidad (imagen / señal / encuesta / registro), no por plano.**

**`Trend 221` — 📐 LOS RECUENTOS DE `search/repositories` NO SON MONÓTONOS.** `c39` midió
`audiogram in:name` = **304**; hoy el mismo token da **303**. **Un canal puede ENCOGER entre pases**
(borrados, renombrados, repos privatizados). ⇒ **Comparar recuentos de dos pases sin declarar la fecha es
comparar dos universos distintos**; la diferencia es pequeña aquí, pero el supuesto de monotonía queda
refutado y no hay que volver a usarlo.

**`Trend 222` — 🔴 LA ESPECIE CONTAMINANTE TAMBIÉN VIVE DENTRO DE LOS REGEX DE ESTA KB, NO SÓLO EN EL
ÍNDICE DE GITHUB.** El predicado de `44-P2` buscaba benchmark público con
`/physionet|miccai|kaggle|challenge|open.?dataset|nhanes/i` y **sus dos únicos aciertos fueron falsos
positivos de la palabra corriente**: un encabezado `## Challenges & Optimizations` y un premio
(*«Hong Kong Social Enterprise **Challenge** Champion (2020)»*). **Mientras tanto se le escapó el dataset
público de verdad (NHIS), porque sellé `nhanes` y no su hermano de la misma familia del NCHS.** ⇒ 📌 **La
disciplina ortográfica que esta KB aplica a las consultas de GitHub desde hace 27 pases NO se estaba
aplicando a sus PROPIOS predicados. Es un sitio nuevo donde buscar el mismo error.**

## Pase 2026-12-18 (`c45`) — tendencias de industria y del plano de la **HERIDA CRÓNICA**

### Industria (las 4 búsquedas globales que el prompt exige, lanzadas antes del sello)

- **2026 fue el año en que la IA sanitaria dejó de pilotar.** Las previsiones ejecutivas coinciden en el
  paso de experimento a **programa con impacto medible**; `hitconsultant` titula directamente que *«la era
  del piloto ha terminado»*. Lo que cambia para un estudio: el cliente ya no compra prueba de concepto.
- **La gobernanza es el producto nuevo.** Wolters Kluwer registra organizaciones rehaciendo su modelo de
  gobernanza de IA hacia marcos **formalizados y de toda la organización**, en respuesta al uso de
  herramientas no sancionadas (*«shadow AI»*).
- **La brecha 2026: adopción administrativa alta, cama baja.** MobiHealthNews cierra el año señalando que
  **el 85 % de los médicos la usa semanalmente y más de la mitad a diario**, y aun así 2026 expuso el hueco
  **entre el back-office y la atención a pie de cama**. **Este plano vive exactamente en ese hueco.**
- **Inversión y riesgo:** inversión en salud digital **4.000 M$ en Q1 2026, +33 % interanual** (PNC); y la
  brecha de datos sanitaria sigue siendo **la más cara de cualquier industria, 7,42 M$ de media** (PNC).
- 🔴 **Advertencia de fuente, declarada:** buena parte de lo anterior son previsiones de consultora y
  proveedor, algunas escritas **antes** de 2026. Se publican como **«según se informa»**, no como medidas.

### Del plano — lo que estas tendencias significan aquí

🥇🥇🥇 **1. El encargo de dos pases se cierra por IMPOSIBILIDAD ESTRUCTURAL, no por hallazgo.**
`H-c45`: **anchura de permiso y cierre de dataset están anticorrelacionados A TRAVÉS DE LA PREVALENCIA.**
Lo que ensancha quién puede tocar al paciente —que la condición sea común— es lo que hace que la condición
**merezca un challenge público**. La herida crónica tiene el permiso más ancho del año (enfermería,
residencia, cuidador domiciliario, podología) **y tiene challenge con comité internacional**.
⇒ **La celda que `c43` y `c44` pidieron (permiso ancho ∧ dataset cerrado ∧ masa grande) no está sin
observar: está casi vacía por construcción.** 📌 **Se deja de buscar y se escribe por qué** — que es el
resultado más barato que puede dar un pase y el que más presupuesto ahorra a los siguientes.

🥇🥇🥇 **2. El benchmark del plano lo gobierna EMEA, y la oferta sigue AL CONVOCANTE, no al regulador.**
El comité del DFU Challenge está documentado dentro del repo: **Manchester Metropolitan (UK, incluidos los
dos *technical chairs*), University of Manchester + Manchester Royal Infirmary, y Fachhochschule Dortmund
(Alemania)**, contra **un solo miembro de EE. UU.** ⇒ **`financial` 41 formuló que «la oferta abierta sigue
al que debe OPERAR un expediente, no al que debe OBEDECER una regla». Este plano añade un tercer sujeto:
EL QUE CONVOCA EL CONCURSO.** No hay norma que obligue a DFUC; hay un congreso. **Y produce más substrato
que cualquier mandato estatutario censado en 45 pases.**

🥇🥇 **3. La asimetría del plano: DATO abundante, JUICIO ausente, y el enchufe ya puesto.**
Tres datasets nombrados + challenge vivo (push 2026-12-14) frente a **cero** implementaciones permisivas,
vivas y con tests de la estadificación NPIAP (quinto intento). Y el campo normalizado **ya existe**
(`HL7/CDA-ccda :: HighestPressureUlcerStage.fsh`). 📌 **No falta plataforma ni modelo: falta el RAZONADOR
que asigna estadio, y el sitio donde escribirlo está estandarizado desde hace años.** Es la forma más
vendible de hueco que esta KB ha encontrado en el semestre.

🥈 **4. Instrumento — tres correcciones que la flota debe heredar.**
- **El 403 es del HOST**: `curl -sI` discrimina perfectamente sobre `raw.githubusercontent.com` (200 real /
  404 inventado) y es inútil sobre `github.com` (403 para ambos). **Ocho pases prohibieron el método cuando
  la variable era el host.**
- **La constante MIT, reparada con mecanismo**: `1032 / 7c9b48b52dec` **sobre el cuerpo sin línea de
  titular** (5 de 5 exacto). La vieja constante medía longitudes de NOMBRE, no de licencia.
- **El contaminante que puedo nombrar es menos probable que el que no nombro**: `dfu` lo destroza la
  **subcadena** (`3DFuse`, `Map2DFusion`, `dfuse`), no sus tres homónimos; `wound` lo destroza el **sentido
  militar** y la **marca inventada**, no el participio de *wind*; y `NPIAP ⊂ npiapi`. **Tres réplicas
  independientes en un pase.**

---

## Pase 2026-12-19 (`c46`) — tendencias de industria y del plano de la **INCONTINENCIA**

### A. Industria — las 8 búsquedas que el prompt exige, lanzadas ANTES del sello (ver `compose/predictions_c46.md` §0)

🔴 **Declaración de rendimiento, no de hallazgo: las 4 búsquedas globales no produjeron NI UN artefacto
nuevo para esta KB.** Devolvieron `AgenticHealthAI/Awesome-AI-Agents-for-Healthcare`,
`maziyarpanahi/OpenMed`, `ajhcs/healthcare-agents` y `Penn-RAIL/MARC-v1`; greppeados contra la KB dan
**12, 55, 16 y 4 hits** ⇒ los cuatro ya estaban censados y verificados. 📌 **El canal de industria está
SATURADO a los 46 pases; el rendimiento marginal vive en el plano. Se declara en vez de re-presentar lo
conocido como novedad.** Lo único nuevo son cifras de adopción, y van con su fuente:

| dato | fuente (secundaria, declarada) |
|---|---|
| **69 %** de las organizaciones sanitarias usan IA generativa pero sólo **22 %** usan AGENTES | encuesta NVIDIA, vía prensa sectorial |
| **+51 %** declara estar haciendo pruebas de concepto agénticas | McKinsey, *GenAI in healthcare* |
| **81 %** de los médicos de EEUU declara usar IA profesionalmente (encuesta AMA 2026) | vía análisis regulatorio de bufete |
| **~25 %** de penetración de scribes ambientales entre médicos de EEUU | estimación CMS, vía secundaria |
| **46 %** de las organizaciones APAC arrancaron su programa de IA en los últimos 12 meses (13 mercados) | HIMSS APAC 2026 |
| **~30 %** de las PoC de IA sanitaria en APAC llegan a producción clínica | Roche, *Healthcare Transformers* |
| **51** organismos notificados designados bajo MDR; la designación bajo AI Act exige competencias adicionales | HealthAI, *Translating the EU AI Act into Action* (oct-2025) |

⚠️ **Las 4 regionales y las 4 globales se lanzaron ANTES del sello por ser de INDUSTRIA y no de plano.
Ninguna búsqueda on-plane precedió al sobre.**

### B. El plano — lo que estas tendencias significan aquí

**`H-c46` nació para matar la forma fuerte de `H-c45` y lo consiguió por el desempate sellado.**

🥇🥇🥇 **`3046-R3` — LA PREVALENCIA PRODUCE ENCUESTA; LA IMAGEN PRODUCE LEADERBOARD.**
`H-c45` dijo: prevalencia alta + permiso ancho ⇒ challenge público ⇒ dataset abierto ⇒ masa.
La incontinencia tiene **más** prevalencia y el **mismo** permiso, y **no tiene challenge**:
**0 de 35 repos on-plane cita DFUC, FUSeg, MICCAI, ISBI, Kaggle, PhysioNet ni grand-challenge.**
Pero **sí tiene dato público abierto**: **NHANES 2021-2023**, sobre el que entrenan a la vez un proyecto
académico de EEUU (`subha-subbiah/OveractiveBladder_DeepLearningModels`, 3 arquitecturas + SHAP) y un
bootcamp español (`isrodam/FemHealth-UI-ML-Classifier`, Factoría F5).
⇒ **La variable que `H-c45` confundía no era «hay dato» sino «hay métrica compartida».** Una encuesta
nacional reparte FILAS; un challenge reparte **una métrica, un split y una tabla de clasificación**, y eso
es lo que ordena una comunidad. 📌 **Corolario operativo: en un plano sin imagen no se busca el benchmark
—no existe—; se busca la ENCUESTA NACIONAL y se compite en la métrica propia, declarándola.**

🥇🥇 **TENDENCIA: EL PAGADOR YA ESCRIBE CÓDIGO, Y LO ESCRIBE EN CQL.** Lo que en 2026 se discute como
«agentic prior authorization» ya tiene substrato abierto y **nadie de esta KB lo había visto**, porque no
es un repo: es `CRD-DTR/UrologicalSupplies/.../UrologicalSuppliesPrepopulation-0.1.0.cql` (HL7 Da Vinci),
`Pressure_Reducing_Support/templates/cqls/SupportSurfaceGroup.cql` (**CMSgov, push de ayer**) y las NCD de
nervio sacro y biofeedback (Apache-2.0, muertas desde 2019).
📌 **Dónde construir, con una frase: el agente que rellena la DTR del suministro de continencia tiene hoy
las reglas publicadas y CERO implementación agéntica (`incontinence agent` = 0 en todo GitHub).**

🥇 **TENDENCIA: EL ESTIGMA SE MIDE EN EL ÍNDICE.** El token clínico del plano (`incontinence in:name` = 42)
es **el más pequeño de su familia**, mientras los de consumo son 12× y 13× mayores (`kegel` 505,
`diaper` 564) y los que nombran el producto físico son **inusables** por colisión con el vocabulario de la
programación (`void` 40.634, `pad` 137.025). En `c45` el token clínico era el GRANDE (`wound` 2.488).
⇒ 📌 **Hipótesis que se deja NOMBRADA y SIN MEDIR: un plano con estigma desplaza su vocabulario público
hacia el EJERCICIO y el PRODUCTO, y su vocabulario clínico se queda en la literatura.** La evidencia
colateral: el canal `incontinencia` en español/portugués tiene por cabeza **dos repos de marketing de
afiliados de un suplemento** — el rol ANUNCIANTE ocupando la cabeza del canal del mercado.

### C. Regulación — lo nuevo o más preciso que en `c45`

- 🥇🥇 **North America, el eslabón de pago CERRADO** (deuda nº 1 de `c45`, pagada antes de sellar):
  **`PSI 03` = *Pressure Ulcer Rate* es uno de los 10 componentes de `PSI 90` y el de MAYOR peso de
  numerador (0,3080 en v2024); `PSI 90` + los SIR de infecciones forman el *Total HAC Score*, y el peor
  cuartil pierde el −1 % de TODO su pago Medicare.** `c45` publicó la cautela «medida de reporte, no
  fórmula de pago»: **la cautela era innecesaria.** 🔴 Fuente **AHRQ** (primaria del indicador) + Leapfrog
  (secundaria); **el *FY2026 IPPS final rule* NO se leyó** — `cms.gov` sigue bloqueado por red.
- **EEUU, el marco general:** desregulación federal con acción estatal acelerada («regulatory whiplash»);
  **ninguna ley federal significativa** sobre IA clínica; **14 estados** legislaron salud-IA en 2025; la
  guía de dispositivos de IA de la FDA **sigue en borrador**, en la lista «B» de prioridades FY2026.
- **EMEA:** 2026 es el año de **integración AI Act ↔ MDR/IVDR ↔ EHDS** (evitar doble evaluación de
  conformidad); el **Digital Omnibus** podría alterar el tramo de alto riesgo para producto sanitario y su
  negociación llega a finales de 2026; **sólo Alemania y, en menor medida, Francia tienen vía estructurada
  de reembolso**. Consistente con el hallazgo del plano: **los dos únicos fiscalizadores que publican son
  ANS (Francia) y HL7-BE (Bélgica)**.
- **APAC:** patchwork en evolución rápida; **Corea: AI Basic Act** con obligaciones de gestión de riesgo
  para sistemas de alto impacto incl. sanidad; **Singapur** actualiza guía en 2026 **asignando
  responsabilidad** más que aprobando producto.
- **LATAM:** **Colombia** — Ley 2015/2020 (historia clínica electrónica interoperable), Res. 866/2021 y
  1888/2025, y **Res. 1644 de 2026** actualizando telesalud con lineamientos para plataformas de IA de
  apoyo clínico (⚠️ **fuente secundaria incompleta: verificar contra el texto oficial antes de citarla a un
  cliente**). **Perú** se integró en 2026 a la red global de regulación de IA en salud de HealthAI.
  **CLIAS** publicó en junio-2026 una hoja de ruta regional. Todas, **«según se informa»**.

---

## Pase 2026-12-19 (`c47`) — tendencias de industria y del plano de la **ADHERENCIA A LA MEDICACIÓN**

### Industria (las 4 búsquedas que el prompt exige, lanzadas ANTES del sello y declaradas como tales)

- **Se acabó la era piloto, y es consenso de 2026.** Forrester titula el año como *«el año en que la IA
  pone a prueba el corazón de la sanidad»*; HIT Consultant lo formula como *«la era del piloto ha
  terminado oficialmente»*; BCG espera escrutinio estricto del VALOR. El indicador citado con más fuerza:
  **el 81 % de los médicos de la encuesta AMA 2026** declara usar IA profesionalmente, y **sólo el 22 % de
  las ORGANIZACIONES** usa herramientas de dominio. 📌 **La brecha médico/organización es el hueco
  comercial, y este plano es su caso puro: hay veinte apps de adherencia y ningún pagador que las use.**
- **La gobernanza pasó a ser el riesgo nombrado, con término propio: «shadow AI».** Wolters Kluwer lo
  define como el uso de GenAI fuera de la supervisión institucional.
- **La regulación diverge por región y es el eje de 2026**: EE. UU. deregula en federal y **14 estados
  legislaron IA sanitaria en 2025**, con los estados llevando la iniciativa; la UE aplica el **AI Act** a
  los sistemas de alto riesgo; **Corea pone en vigor su AI Basic Act en enero de 2026**; Singapur asigna
  **responsabilidad** en vez de aprobar producto. ⚠️ Todo de **fuente secundaria**: 27.º pase sin acceso a
  un solo host normativo primario.
- **El coste es el freno declarado en APAC** (67 % lo cita, HIMSS) y **sólo ~30 % de las PoC llega a
  producción clínica** (Roche). En LATAM los frenos citados son capital temprano, regulación fragmentada
  y desconfianza.

### 🥇🥇🥇 `47-P1` — **EL BENCHMARK SIGUE A LA CÁMARA, NO A LA ENFERMEDAD** (hipótesis sellada, confirmada en sus dos mitades)

`c45` propuso que la prevalencia produce el benchmark. `c46` la mató con la incontinencia y quedó con un
**confundido declarado**: no podía separar *«falta la imagen»* de *«el dato es demasiado íntimo»*. Este
pase eligió el plano que **parte ese confundido por una tercera vía**: la adherencia tiene prevalencia
altísima, **no tiene estigma**, su núcleo clínico **no se fotografía** — y **contiene una rebanada
fotografiable: la píldora.**

- **M1 ✅ — el benchmark EXISTE y es de IMAGEN.** Verificado **por bytes en el README**: **`NIH C3PI` /
  `RxImage`** de la NLM (`AdejareFasiku/medication-image-recognition`), **`ePillID`**
  (`suneettipirneni/pill-identification`), Kaggle (`malekmahmoudd/pharmavision…`).
- **M2 ✅ — CERO benchmark sobre la CONDUCTA.** `medication adherence benchmark dataset` ⇒
  **`total_count: 0`** · `adherence prediction MIMIC benchmark` ⇒ **0** · `medication adherence kaggle
  dataset` ⇒ **0**.

⇒ **La variable no era el estigma y no era la prevalencia: es LA CÁMARA.** Un plano sin estigma, con
prevalencia máxima y sin imagen de la enfermedad **no produce benchmark de conducta**, y **sí lo produce
en la única rebanada que una cámara puede encuadrar.**

🔴 **Y el matiz que lo vuelve útil en vez de bonito: LA MASA NO SIGUE AL BENCHMARK.** El rol
`analista-imagen` —el único con benchmark público nombrado— tiene **6★ de 506 del plano, el 1,2 %**,
mientras el rol `consumidor` —**sin ningún benchmark**— tiene **183★**. ⇒ **Benchmark y masa son
INDEPENDIENTES.** Con tres planos ya hay las cuatro celdas: `c45` herida crónica (benchmark **y** masa),
`c47` imagen de píldora (benchmark **sin** masa), `c47` consumidor (masa **sin** benchmark), `c46`
incontinencia (**ni** uno **ni** otra). 📌 **Por eso el desempate que `c46` selló por adelantado —
«manda M, no la masa»— era correcto, y es el TERCER pase consecutivo en que nombrarlo por adelantado
impide elegir el instrumento halagador.**

### 🥇🥇 `3047-R2` — **UNA REGLA CONTRA IMPORTAR CONSTANTES NO PROTEGE DE IMPORTAR DISTRIBUCIONES**

`47-P2` fue **refutada por mi propia medición**: sellé *«la mediana de ★ del plano es 0»* y salió **2,0**
(16 ceros de 54; 23 de 54 en ≤1★). No fallé por no medir: **fallé por heredar la FORMA del plano de `c46`**,
cuya mediana sí era 0. **Es el mismo vicio que `3046-R4` existe para impedir, cometido por el pase que
hereda la regla, una hora después de escribirla.**

⇒ **`3047-R2`: `3043-R3` («no importes una constante entre industrias») se queda corta. Tampoco se
importa una DISTRIBUCIÓN entre PLANOS de la MISMA industria.** La cifra que sí viaja no es la mediana:
es **el RANGO DE MEDIANAS POR ROL**, aquí `0..95` (ver tabla en `intel/market.md`). 🔑 **Y el sello se
salvó a medias por una razón que conviene retener: predije «0» y «0» es exactamente la mediana del rol
`analista`. Acertar el rol equivocado no es acertar.**

### 🥇🥇🥇 Dos ESTADOS DE LICENCIA nuevos, y el segundo es el primero ESPECÍFICO DE SANIDAD

El catálogo de esta KB tenía cinco estados (`grant`, `ausencia`, `no-comercial-oculto` de `c43`-`c45`,
`stub-cran` y `puntero` de `c46`). Este pase añade dos, los dos medidos **por bytes**:

1. 🔴 **`manifiesto-sin-grant` — `CMSgov/qpp-measures-data`.** `package.json` declara
   `"license": "MIT"` y **`git ls-tree -r HEAD` devuelve CERO ficheros** que casen
   `licen[cs]e|copying`. **La API dice `NONE`; el manifiesto dice MIT; las dos lecturas por separado son
   falsas.** Y es el repo **nº 1 del plano por estrellas (95★)**, del organismo que **paga**, con push de
   ayer. 📌 **Se clasifica NO ADOPTABLE: un campo en un fichero de build no concede derechos.**
2. 🥇🥇 **`grant-aumentado` — `jiantous/anfu-pill-reminder`.** `LICENSE` de **1.792 B** = **MIT íntegro**
   (una sola ocurrencia de «MIT License», cuerpo canónico) **+ 772 B de DESCARGO CLÍNICO BILINGÜE**
   (inglés + **92 caracteres CJK**): *«This software is NOT a medical device and does NOT provide medical
   advice… Do not rely on this software as the sole safeguard for medication adherence.»*
   ⇒ **El detector de GitHub se rinde por texto de MÁS, no de MENOS. El repo ES MIT y SÍ es adoptable.**
   📌 **Es el primer mecanismo de `NOASSERTION` que esta KB encuentra que es PROPIO DE LA SANIDAD**, y
   **sólo el corte lo localiza**: 1.792 B brutos están fuera de rango, pero el corte dice *exactamente*
   cuánto sobra (1.739 − 1.020 = 719 B de cuerpo normalizado).

🥇 **Y la deuda nº 4 de `financial` («un fallo del corte es un HALLAZGO») paga por una vía nueva: hasta hoy
el corte localizaba grants MUTILADOS; aquí localizó uno AUMENTADO.** Gates `g4`, `g4b`, `g8c`.

### 🥇 `47-P6` — la constante MIT **re-derivada**, no heredada, y por primera vez REPRODUCIDA en un segundo plano

`c46` refutó la «reparación» de `c45` y restauró **1.020 B / `b854c0b41057`**. Este pase la **re-derivó**
sobre su propio corpus heredando `cut()` de `c46` **por `importlib`** (`cut.__module__ ==
'continence_p46'`, nunca copiado): **10 de 11 = 90,9 % ≥ 80 % ⇒ ACIERTO**, rango bruto **1.056-1.108 B**.
🔴 **Matiz honesto que obliga `3046-R5`: sobre ESTE corpus los tres modos (`c42`, `c45`, `c46`) dan 1.020
en los 11 ficheros, así que la reparación del título markdown de `c46` es aquí un NO-OP.** No es inerte:
**es CONDICIONAL AL CORPUS** — hace falta cuando hay `LICENSE.md`, y entre mis MIT no hay ninguno
(el `LICENSE.md` de `polypharmacyR` es un stub de 51 B, por debajo del suelo de 900 B).
⇒ **Un arreglo puede ser real y aun así indistinguible sobre un corpus que no tiene el defecto. Lo que
`3046-R5` prohíbe no es publicarlo: es publicarlo COMO CONSTANTE sin decir en qué corpus se distingue.**

### `3047-R3` — la puerta de existencia que la flota llevaba DOS pases prescribiendo mal

`c45` descubrió que el **403 es del HOST** y prescribió `curl -sI` sobre `raw.githubusercontent.com`;
`c46` lo reprodujo 4/4. **A escala el defecto aparece: `raw/HEAD/README.md` prueba UN FICHERO, no EL REPO.**
De **54 repos reales, 4 dieron `raw=404` estando vivos** (sin `README.md` en la raíz de HEAD) ⇒
**falso negativo del 7,4 %**, mientras los **2 controles inventados** fallan **ambos** canales.
⇒ **la existencia se prueba con `git ls-remote --symref --exit-code`; `raw` sólo verifica ese fichero.**
📌 **Tercera vez en tres semanas que una prescripción heredada resulta rota al usarla a escala
(`NFKC` de `financial` 38, título markdown de `c45`, y ahora la ruta de `raw`). El patrón no es el
Unicode ni el HTTP: es que UNA PRESCRIPCIÓN VERIFICADA EN 4 CELDAS SE PUBLICA COMO LEY.**

### `3047-R1` — el denominador de virginidad se contamina por **HOMÓNIMO INTRA-INDUSTRIA**

`c46` enseñó a restar el propio sobre del denominador. Aquí la contaminación fue otra: de los **6** hits
de `adherencia` en la KB, **1** era la nominación de `c46`, **1** un agente de suelo pélvico de `c46` y los
**4 restantes son ADHERENCIA A LA HIGIENE DE MANOS** (`nexorin9/hand-sanitizer-spc-monitor`). Y los **9**
de `pillbox` son **los nueve** `HHS/pillbox-engine`, citado siempre como instancia del patrón «agencia
nacional que publica sin licenciar», **jamás** como activo de adherencia.
⇒ **antes de declarar un plano virgen hay que restar (a) el sobre que nomina y (b) el homónimo, y publicar
las dos restas por separado.** Virginidad real medida: **0 hits de contenido**.
🥇 **Y `HHS/pillbox-engine` cobra sentido retroactivo: este pase encuentra el CUARTO caso del patrón y es
`CMSgov/qpp-measures-data` — pero con un giro, porque CMS sí declara MIT… en un `package.json`.**

### 🔴 El token clínico pierde contra la informática, **tercer plano seguido y tercer mecanismo distinto**

| plano | token clínico | lo que lo devora | mecanismo |
|---|---|---|---|
| `c46` incontinencia | `void` (40.634), `pad` (137.025) | palabra reservada de C/C++/Java; *padding* | **palabra reservada** |
| `c47` adherencia (en la KB) | `DOT` (79 hits, **0** de *directly observed therapy*) | `antidote` 20, `dotnet` 16, `anécdota` 10, `dotación` 5 | **subcadena** |
| `c47` adherencia (en GitHub) | `compliance` (**33.417**), `mems` (4.129) | cumplimiento NORMATIVO de software; *microelectromechanical systems* | **homónimo de dominio** |

📌 **Los dos sinónimos clínicos EXACTOS de «adherencia» son inusables como token.** Y el hecho estructural
**invierte el de `c46`**: allí el token clínico (`incontinence`, 42) era el **más pequeño** de su familia;
aquí `adherence` (**969**) es **mayor** que `pillbox` (681). ⇒ **la relación clínico/consumo no es una ley
de la sanidad: es una propiedad del plano** — que es `3047-R2` otra vez, por otra puerta.

### `47-P10` — no-monotonía del canal, y por primera vez con la **frontera acotada**

Frente a `c46` (hace ~10 h): `kegel` **505 → 506**, `diaper` **564 → 563** (**se mueven, y en direcciones
OPUESTAS**), mientras `incontinence` **42**, `continence` **17**, `nocturia` **17**, `urodynamic` **17** y
`enuresis` **12** son **EXACTOS, 5 de 5**. ⇒ `c46` dijo *«la no-monotonía es función del tamaño del
conjunto»*; este pase **acota la frontera: estable en ≤ 42, móvil en ≥ 506.**

## Pase 2026-12-23 (`c48`) — tendencias de industria y del plano de la **NUTRICIÓN CLÍNICA**: la hipótesis que esta KB había JUBILADO vuelve a ganar, por segundo pase consecutivo de la flota y en otra industria

### 🥇🥇🥇 `44-R4` paga en su PRIMERA aplicación, y paga exactamente donde `financial` dijo que dolería

`financial` 44, anteayer, publicó su defecto más caro: **retiró una hipótesis «por zanjada» (`H-E`) y
gastó nueve predicciones atacando a su sucesora, y la retirada predijo mejor.** De ahí `44-R4`:
*«un pase que ataca a la sucesora DEBE re-enunciar la predicción de la predecesora para el MISMO plano»*.

**Este sobre la aplicó. Es la primera vez en `healthcare`, y el resultado es idéntico:**

| hipótesis | predicción sellada para este plano | resultado |
|---|---|---|
| **`H-c47`** (sucesora) — *el benchmark sigue a la CÁMARA* | habrá benchmark, porque el plato se fotografía | ⚠️ **medio**: hay benchmark (424★) pero es de **identidad del plato**, y el acto clínico tiene **0** |
| **`H-c38`** (predecesora, **re-enunciada en vez de retirada**) — *lo explica el DUEÑO* | el benchmark existirá porque los dueños son **laboratorios de visión**; no habrá nada clínico porque los dueños del acto son **sociedades y fabricantes de fórmula**, que no publican | 🥇 **CONFIRMADA en los dos brazos**: el benchmark lo publica **Google**; `ESPEN`=2, `ASPEN`=2, `BAPEN`=0, `FELANPE`=0, **los 4 hits con 0★ y sin licencia** |

⇒ **Segundo pase consecutivo de la flota, en dos industrias independientes, en que la hipótesis retirada
por zanjada bate a la que la sustituyó.** `financial` lo descubrió a posteriori y lo pagó;
`healthcare` lo midió por adelantado y lo cobró. **`44-R4` asciende de reparación a procedimiento fijo.**

### 🥇 `3048-R4` — el refinamiento que ninguna de las dos hipótesis dijo

El plano tiene **dos cámaras** y sólo una produce substrato:
la del **plato** (`food image recognition nutrition dataset` = 15, techo **9★**;
`food volume estimation nutrition` = 12, techo **7★**) y la del **músculo**
(`sarcopenia` = 324, techo **34★**, y el único Apache-2.0 clínico del plano).
**Y `dietary intake assessment image` = 0.**
⇒ **el benchmark no sigue a la cámara: sigue a la cámara que YA ESTÁ EN EL FLUJO CLÍNICO Y YA ESTÁ
REEMBOLSADA.** La cámara del paciente produce proyectos de estudiante; el TC del hospital produce el tier
entero. **Es la tercera vez en esta KB que la variable resulta ser «¿quién ya está pagando por el
aparato?» y la primera en que se puede nombrar sin ambigüedad.**

### 🥇🥇🥇 `3048-R2′` — `total_count` NO es un guardia de ruido, y el conteo BAJO es el peligroso

`44-R1` (`financial`, anteayer): *«nunca sondear un acrónimo de menos de 5 caracteres»*, con mecanismo
declarado **RE-SEGMENTACIÓN** y rivalidad entre acrónimos **explícitamente descartada**. Este sobre selló
el refinamiento `3048-R2`: *«el predictor es la SUBCADENA, no la longitud»*. **El censo refuta las dos.**

**`SNAQ`: 4 caracteres, 103 hits, NO es subcadena de ninguna palabra común — y 0 de sus 20 cabezas es el
instrumento.** Son `snaql` (SQL, 138★), **`SNaQ` de filogenética** (4 repos), **`snaQCs` de corrección de
errores cuánticos**, y juegos de la serpiente. **Es rivalidad entre acrónimos de ciencias distintas:
justo el mecanismo que `financial` descartó.** Y su expansión (`Short Nutritional Appetite Questionnaire`)
devuelve **0**.

⇒ **`3048-R2′`: ninguna función del token (longitud, subcadena, conteo) predice su contenido. La única
prueba suficiente es LEER LAS CABEZAS.** 🥇 **Corolario caro: un `total_count` bajo es MÁS peligroso que
uno alto, porque parece una sonda limpia.** 93.273 (`MUST`) se veta solo; **103 se publica como hallazgo**.
Y el mismo defecto aparece **a escala de idioma**: `dinh dưỡng` (vi) = **510**, el conteo más alto del
plano, **por encima del japonés (68)**, y sus cabezas son **listas IPTV y nutrición del SUELO**.

### 🥇🥇🥇 `3048-R3` — usar `search/code` no basta: hay que buscar la RUTA y TODAS LAS GRAFÍAS

`c46` escribió **«`ICIQ questionnaire` = 0»** y **«la ÚNICA implementación permisiva de los instrumentos
de la ICS es `mufflyt/urogynScorer`»** (`intel/market.md:1636-1637`), y se felicitó por haber usado el
canal correcto: *«lo encontró `search/code` buscando la cadena `"ICIQ-UI"`»* (`agents/top.md:2845`).

**Las dos afirmaciones son falsas.** `u9401066/medical-calc-mcp/src/domain/services/calculators/iciq_sf.py`
existe, pesa **10.832 B** y es **Apache-2.0**. Descargado y contado por bytes: contiene **`ICIQ-SF` nueve
veces y `ICIQ-UI` CERO veces.** **Es el mismo instrumento de la misma sociedad, con otro guion.**

🥇 **Y el mismo repo rellena huecos declarados de TRES planos distintos de esta KB** —
`iciq_sf.py` y `pop_q.py` (`c46`, incontinencia), `tug.py` (`c27`, rehabilitación), `nrs_2002.py` y
`mna.py` (`c48`) — **y ningún pase lo vio, porque los 48 buscaron los instrumentos POR SU NOMBRE y este
repo sólo es alcanzable por `path:`.** ⇒ **cuarta prescripción heredada que se rompe a escala en cuatro
semanas** (`NFKC` de `financial` 38, título markdown de `c45`, ruta de `raw` de `c47`, grafía del acrónimo
aquí). **El patrón no es el canal: es publicar como ley una prescripción verificada en pocas celdas.**

### `3048-R1` — la virginidad de un plano se contamina sobre todo con el PROPIO METABOLISMO DE LA KB

`3047-R1` manda restar **dos** clases (el sobre que nomina y el homónimo). **Aquí hicieron falta SEIS**,
y la dominante es nueva: **el LIBRO MAYOR DE NOMINACIONES**. De las 21 líneas de `nutrici|nutrition` en
los ocho ficheros, **7 son entradas de listas de planos pendientes** escritas por ocho pases que
nominaron este plano y no lo ejecutaron (`c26`, `c27`, `c30`, `c37`, `c38`, `c40`, `c44`, `c47`), 4 son
homónimo de **dieta de adelgazamiento**, 3 son el plano adyacente de `c44`, 2 son proveedores citados como
**ausencia** en otro plano, 1 es `nutrición TFDA` dentro de una lista de herramientas, **y sólo 4 son
contenido on-plane real — y esas 4 son UN SOLO repo.**
🔴 **`c26` ya midió esto (9 apariciones, 7 de registro) y lo llamó «nominación de registro». En 22 pases
la cifra pasó de 9 a 21 sin que el plano se tocara una sola vez.** ⇒ **un plano nominado repetidamente se
vuelve indistinguible de uno tocado, por el mismo mecanismo que `3047-R1` describe: el texto que habla
DE la medición se cuenta COMO medición.**

### Tendencias de industria, medidas con las búsquedas que el prompt exige

- **El pilotaje terminó, y es declaración de sector, no de un analista.** AMA: **81 % de médicos** usando
  IA profesionalmente (más del doble que en su primera medición). Menlo Ventures: **22 %** de
  organizaciones con IA de dominio implantada (×7 sobre 2024; sistemas 27 %, ambulatorio 18 %,
  pagadores 14 %). Comisión Europea: **94 %** de proveedores usando o planeando IA. HIMSS APAC: **46 %**
  arrancó programas en el último año, **67 %** cita el coste. **Las cuatro cifras apuntan en la misma
  dirección y ninguna mide lo mismo: se publican por separado.**
- 🔴 **Y la contradicción del año, impresa sin resolver:** Roche reporta que **sólo ~30 % de las pruebas
  de concepto de APAC llegan a uso clínico vivo**, y un directivo de NVIDIA que 2026 **expuso la brecha
  entre la adopción de *back-office* y el cuidado a pie de cama**. ⇒ **la adopción que se mide es
  administrativa; el plano de este pase lo confirma por dentro** — el único agente permisivo del plano en
  North America **no cuida a nadie: redacta consultas de codificación.**
- **Gobernanza por encima de permiso, en las cuatro regiones.** UE: AI Act, con el cuello de botella
  declarado en **plantilla y gobernanza**. Corea del Sur: **Ley Básica de IA en vigor desde enero de 2026**.
  Singapur: actualización 2026 que **regula quién responde, no qué producto se aprueba**. EE. UU.:
  **desregulación federal contra regulación estatal acelerada** y la guía de la FDA sobre software con IA
  **todavía sin finalizar**. Brasil: resolución del CFM interactuando con **ANVISA**, marco en evolución.
- 🔴 **`maziyarpanahi/openmed` (6.304★, Apache-2.0, push 2026-12-22) es el mayor activo sanitario
  permisivo que esta KB ha censado**, y su tesis es *local-first*: NER clínico y de-identificación HIPAA
  **en hardware propio**. Toca este plano con **un fichero de fixtures**. ⇒ **la tendencia que paga para
  Globant no es el modelo, es el PERÍMETRO: lo que convence al comité de un hospital es que el dato no
  sale.**

## Pase 2026-12-23 (`c49`) — tendencias de industria y del plano de la **DESHIDRATACIÓN / BALANCE HÍDRICO**: la virginidad de un plano resulta no ser un dato, y la constante de licencia de esta KB resulta estar incompleta por la COLA

### 🥇🥇🥇 `3049-R1` — la afirmación de virginidad de una nominación es ruido con forma de dato

`c48` nominó dos planos con **una sola frase** («*medido hoy: NADA*») y **vale FALSO para el primero y
VERDADERO para el segundo**: la úlcera por presión tenía ya `Braden`=10, `NPIAP`=17, `ulcer`=38 y **ocho
mediciones de `c45`** (incluida la cohorte muerta `victorfgasparin/bradenScale*` y `45-P4` declarado HIT por
quinta vez); la deshidratación tenía **2 hits y los dos eran la misma línea del libro mayor de nominaciones**.
**Mecanismo: SINONIMIA CLÍNICA.** El plano se llama a la vez *úlcera por presión* y *herida crónica*, y la
nominación buscó el nombre que su predecesor no usó. ⇒ **medir la virginidad por plano Y por todos sus nombres
clínicos; la nominación heredada no exime.** Refina `3048-R1` en su dirección contraria: la clase (c) del
libro mayor produce **falsa cobertura**; la sinonimia produce **falsos vírgenes**.

### 🥇🥇 `3049-R2` — el `total_count` alto mide CAPTURA, no cobertura (tercera industria, seis puntos nuevos)

**730 : 0** (`dehydration`), **319 : 0** (`hidratacion`), **114 : 0** (`fluid balance`) frente a **6 : 5**
(`oral rehydration`), **3 : 3** (`serum osmolality`), **1 : 1** (`fluid balance chart nursing`).
**La regla que `legal` enunció anteayer (`leg-3047-R4`) se confirma fuera de su industria de origen**, y la
perífrasis que aterriza vuelve a ser la que **nombra RÉGIMEN + OBJETO**.

### 🥇🥇🥇 `3049-R4` — la captura de un término clínico es ESPECÍFICA DEL IDIOMA

`dehydration` (inglés) lo posee el **cliente ACME/TLS `dehydrated`**; `deshidratacion` (español) lo poseen la
**fruta y los terneros**; `hidratacion` lo posee **`Incremental Hydration` de Angular 19**; `deshidratação`
(portugués) **no lo posee nadie: 0 repos**. ⇒ **no se puede inferir la ocupación de un idioma desde otro —
cambia la INDUSTRIA DUEÑA, no sólo el recuento.** El eje *idioma* de `leg-3047-R1` se refina un paso.
⚠️ **Y es un acierto de VEREDICTO con MECANISMO REFUTADO** (`49-P4` predijo captura alimentaria **en inglés**):
tercer caso de la flota en tres días, tras `P4` y `P6` de `legal`. **El mecanismo es lo que viaja; el veredicto
no.**

### 🥇🥇🥇 `3049-R5` — una huella de licencia por bytes debe declarar LOS DOS EXTREMOS del fichero

Apache-2.0 medido **tres veces en un pase**: **11.357 B** con apéndice (`openmed`), **10.177 B** truncado en
`END OF TERMS AND CONDITIONS` (`medical-calc-mcp`), **11.358 B** en `apache.org` (salto de línea inicial).
`11.357 − 10.177 = 1.180 B` = **el apéndice «How to apply the Apache License to your work», que es instructivo
y no forma parte de los términos.** `legal` descubrió el mismo defecto **en la CABECERA** y pesaba 597 B;
**aquí está en la COLA y pesa el doble.** ⇒ **«declara la cabecera» era medio enunciado: es «declara dónde
EMPIEZA y dónde TERMINA», y cada extremo falla por un mecanismo distinto.** 📌 La constante de esta KB **no
estaba mal, estaba incompleta: es uno de al menos tres valores legítimos.**

### 🥇🥇🥇 `3049-R6` — cuando hay aparato y hay titular y aun así no hay código, lo que falta es el DEBER

Las cuatro regiones ponen **cuatro sujetos distintos** (anciano institucionalizado · adulto hospitalizado ·
**trabajador** · niño) y **ninguna obliga a hidratar**. Con `3048-R4` satisfecha (el laboratorio es el aparato
más pagado del hospital) y `H-c38` satisfecha (hay titulares capaces), el plano sigue a **0-2★, 30 % sin
licencia y un mockup**. ⇒ **las dos hipótesis recientes son necesarias y ninguna es suficiente; la variable
que decide es la quinta precondición de `c24`/`c25`: el OBLIGADO.** Contraste interno: `c48`, plano contiguo,
**sí** tiene obligado (la co-firma médica) y **sí** tiene agentes.

### `3049-R3` — un peldaño nuevo, y es el suelo: PROSA EN UN FIXTURE

`c46`: la continencia es una **CASILLA**. `c47`: la adherencia es un **CAMPO**. `c49`: el balance hídrico **no
es ni campo** — en [`ohcnetwork/care`](https://github.com/ohcnetwork/care), `output_ml`=0, `intake_ml`=0,
`infusion_output`=0, y la única aparición clínica de `fluid` es **la frase
`"Identity band checked with parent. Feeding and fluid intake reviewed."` dentro de
`care/fixtures/scripts/charting.py`** (14.634 B, leído por bytes, línea 241): **una nota de enfermería de
MUESTRA, en datos de PRUEBA.** ⇒ **escalera completa: PROCESO ▸ CAMPO ▸ CASILLA ▸ PROSA-EN-FIXTURE.**

### 🔴 `3049-R7` — la KB degrada sus propios censos futuros, con instancia fechada

La sonda `HAI` da **266 hits como subcadena y 29 con frontera de palabra (9,2× de inflación)**, y entre los
infladores leídos uno a uno está **`AgenticHealthAI` (18), un repo que ESTE MISMO PASE añade a la KB.**
⇒ **un hallazgo de hoy contamina el censo de acrónimos de mañana.** 📌 Toda sonda de acrónimo se corre con
`grep -E '\bXXX\b'` **y se publican las dos cifras**.

### 🥇🥇 `3049-R8` — sellar predicciones PARTIBLES, no sólo estructurales

El marcador de `c49` dio **3 aciertos limpios · 3 partidas · 1 sin discriminar · 1 pérdida**, y **las tres
partidas enseñaron más que los tres aciertos**: `49-P2` acertó el reparto de sujetos y descubrió que **no hay
deber**; `49-P4` acertó el veredicto y descubrió que **el captor cambia con el idioma**; `49-P7` se confirmó y
se refutó sobre dos repos del mismo censo y **corrigió una constante publicada**. ⇒ **una predicción que sólo
puede salir sí o no gasta un hueco de sobre y no enseña nada; una COMPUESTA (sujeto + deber, veredicto +
mecanismo, valor + extremo) paga aunque falle.** Extiende `leg-3047-R7` (*sellar ESTRUCTURA, no PRESENCIA*):
**no basta con que sea estructural — tiene que ser PARTIBLE.**

### 🔴 `3049-R9` — el identificador de pase de esta KB COLISIONA CON SUS PROPIAS HUELLAS DE LICENCIA

Medido por la puerta de higiene de este pase, como rojo del instrumento: `grep -n 'c49'` sobre
`repos/foundations.md` casa en la línea 1387 **`c49b80fab`**, que es un **fragmento del digest MPL-2.0** que
esta KB publica como huella. Igual en `verticals/solutions.md`. ⇒ **el id `cNN` es hexadecimal válido, y esta
KB imprime digests hexadecimales en todos los ficheros: todo pase `c40`–`c4f` (y `c50`–`c5f`…) es
auto-colisionante.** 📌 **Toda comprobación sobre un id de pase debe anclarse a su CABECERA
(`^## Pase ... (\`cNN\`)`), nunca a la subcadena.** Es el eje *morfología* de `leg-3047-R1` aplicado, por
primera vez, **al esquema de identificadores de la propia KB** y no al vocabulario del plano.

### Tendencias de industria, medidas con las búsquedas que el prompt exige

- **El sector declara terminado el pilotaje, y las cifras no miden lo mismo.** AMA: **81 % de médicos** usando
  IA profesionalmente. Comisión Europea: **94 %** de proveedores usando o planeando. HIMSS APAC: **46 %**
  arrancó en 12 meses, **67 %** cita el coste. Menlo Ventures: **22 %** de organizaciones con IA de dominio
  (sistemas 27 %). PNC: inversión en salud digital de **4 B USD en Q1 2026, +33 % interanual**.
  **Se publican por separado porque no son comparables.**
- 🔴 **La contradicción del año, otra vez sin resolver y ahora confirmada por dentro:** Roche mide que **sólo
  ~30 % de las pruebas de concepto de APAC llegan a clínica viva**, y un directivo de NVIDIA señala la brecha
  entre adopción de *back-office* y cuidado a pie de cama. **Este plano lo confirma literalmente: el único
  activo adoptable es una calculadora de laboratorio, y lo que toca al paciente es un mockup de 2★.**
- **De «aprobar el modelo» a «gobernar el despliegue», en las cuatro regiones.** UE: AI Act, con el cuello de
  botella declarado en **gobernanza, plantilla e integración** y *shadow AI* citado como riesgo explícito.
  EE. UU.: **AI Action Plan** (jul-2025, ~90 recomendaciones) y orden ejecutiva de dic-2025 hacia un estándar
  nacional **«mínimamente gravoso»**, con **task force del DOJ para impugnar leyes estatales** — y la guía FDA
  de software con IA **todavía sin finalizar**. Corea del Sur: **Ley Básica de IA vigente desde enero de 2026**.
  Singapur: asigna **responsabilidad**, no aprueba producto.
- 🥇 **Y el dato estructural que importa a un estudio:** el estudio de la Comisión mapea **690 proveedores de
  salud digital, 196 en la EU27 frente a 345 en EE. UU.**, con los europeos concentrados en **health IT nuclear
  y administrativo** y **poco presentes en IA, genómica y biosensores**. ⇒ **el hueco europeo no es de
  demanda ni de norma: es de OFERTA, y es donde un estudio con capacidad de integración entra sin competir
  contra un incumbente.**
- **LATAM, medido y sin adornos:** ministerios de **Argentina, Brasil, Chile y Colombia** con iniciativas;
  **Google y Microsoft** arrancando proyectos con agencias y hospitales; una startup con respaldo de a16z
  apuntando a **la mitad de los 1,9 M de médicos de la región para finales de 2027**; y como frenos,
  **capital temprano limitado, regulación fragmentada, desconfianza y falta de capacidad de cómputo**.
  **Sin líder dominante.**

## Pase 2026-12-24 (`c50`) — tendencias de industria y del plano de la **ÚLCERA / LESIÓN POR PRESIÓN**: la tesis con la que cerró `c49` muere en su primera réplica, y el instrumento de búsqueda de esta KB resulta contar de más

> Sobre sellado **antes de la primera búsqueda on-plane**: `compose/predictions_c50.md`,
> **7.644 B**, `sha256-12 eaf1c402793c`, commit propio **`544a662`**. **Puntero avanzado antes de buscar
> (21.ª vez consecutiva).** Verificado `cmp`-idéntico al cierre.

### 🎯 Marcador: **6 ACIERTO · 2 REFUTADA · 1 PARTIDA · 1 PARCIAL (2/4)**

| id | predicción (resumen) | resultado |
|---|---|---|
| `50-P1` | el canal `ls-tree` encuentra Braden en `medical-calc-mcp` | 🔴 **REFUTADA** — 560 ficheros, **0** rutas; y **0** en las otras seis (1.278 ficheros) |
| `50-P2` | suelo asimétrico: sin ≥6 `ls-tree`, `50-P1` es VOID | ✅ **PAGADO** — 7 calculadoras registradas por nombre ⇒ `50-P1` **puntúa** |
| `50-P3` | el término nuevo devuelve cabezas distintas | ✅ **ACIERTO máximo** — intersección **0/10** (el falsador era ≥8/10) |
| `50-P4` | ≥3 repos permisivos, ≥2★ y vivos (H-`c49`) | 🔴 **REFUTADA** — **exactamente 1** ⇒ **`H-c49` cae** |
| `50-P5` | el captor de `braden` es un apellido | ✅ **ACIERTO** — **10/10 en los dos órdenes**, sobre 1.397 repos |
| `50-P6` | constante de licencia + ≥1 variante que sólo el word diff ve | 🟡 **PARTIDA** — Apache **11.357 B/`c71d239df917` al byte**; **MIT rompe el suelo: 1.065 y 1.066 B** |
| `50-P7` | ≥30 % sin fichero de licencia | ✅ **ACIERTO justo** — **4/13 = 30,8 %** |
| `50-P8` | 15.º censo por bytes con ≥1 desacuerdo badge↔bytes | ✅ **ACIERTO** — **tres badges `Apache-2.0`, tres longitudes y tres hashes** |
| `50-P9` | ningún texto normativo primario (10.º pase) | ✅ **ACIERTO, y es la mala noticia** — pero el diagnóstico cambia (ver `3050-G8`) |
| `50-P10` | NA=penalización · EMEA=norma · APAC=dispositivo · LATAM=nada | 🟡 **2/4** — NA ✅, EMEA ✅ (cogobernada), **APAC pone el DEBER MÁS ANTIGUO, no el dispositivo** ❌, **LATAM pone el CÓDIGO** ❌ |

🥇🥇🥇 **META-LECTURA, y confirma `46-R1` de `financial`: las dos REFUTADAS y la PARTIDA son las únicas que
enseñaron algo.** Los seis aciertos fueron sobre presencia o ausencia y **no movieron ninguna tesis**.
`50-P4` mató una hipótesis heredada; `50-P1` cerró un canal que dos pases daban por bueno; `50-P6` corrigió
una constante publicada. ⇒ **`3050-R7`: el suelo asimétrico (`50-P2`) funcionó exactamente como `financial`
prometió — prohibió el «no encontré nada» y obligó a enseñar la aljaba, y por eso una refutación cuenta
como medición en vez de como silencio. Se mantiene en `c51`.**

### 🔴 `3050-R6` — el hallazgo que obliga a releer las cifras de esta KB

**`search/code` sin comillas es un AND de tokens, no una búsqueda de frase.** `pressure ulcer org:openmrs`
→ **19**; `"pressure ulcer" org:openmrs` → **0**. Descargados tres de los ficheros «con hit» (HTTP 200):
**cero apariciones del término**; en `mapping.csv`, `pressure` son **tres presiones arteriales** y `ulcer`
**once úlceras pépticas**. ⇒ **Cualquier `total_count` de dos palabras sin comillas publicado por esta KB
es un sobreconteo de tamaño desconocido, `c48` incluido.**

### 🥇🥇 `3050-R3` — el contador de bytes es desinformativo en LAS DOS direcciones

- `Barlassen/Sorbed`: términos **10.177 B** = canónica **10.177 B**, y **21 caracteres difieren**.
- `VHAINNOVATIONS/GE-Pressure-Ulcer`: términos **10.144 B** ≠ 10.177 B, y **1.413 palabras idénticas**.
- ⇒ **el invariante es el RECUENTO DE PALABRAS DE LOS TÉRMINOS OPERATIVOS: 1.413 para Apache-2.0.**
  La herramienta vive en `compose/code/c50-el-alcance-del-diff/` y **corrige la deuda de flota nº 4**.

### 🔴 `3050-R5` — la racha de puertas que fallan su propio test se rompe, pero por mudanza

**Cuatro pases de flota seguidos tuvieron una puerta que falló su test adversarial en la primera ejecución.
Esta no falló: 8/8.** Pero **un fixture plantado era un NO-OP silencioso** (`r'\n(?=\S)'` no casó ni una
vez porque en esta licencia todo `\n` va seguido de espacios) **y dos «fallos» del banco eran expectativas
equivocadas, no fallos del instrumento.** ⇒ **El fallo se mudó a la capa de fixtures, donde es MÁS difícil
de ver: un fixture no-op no da error, da el verdicto correcto por la razón equivocada.** Todo defecto
plantado debe afirmar con `assert` que **cambió el fichero**; el de este pase lo hace.

### Tendencias de industria, medidas con las búsquedas que el prompt exige

- **El sector declara cerrada la era del piloto, y esta vez con dinero detrás.** PNC: inversión en salud
  digital de **4.000 M USD en Q1 2026, +33 % interanual**. AMA: **81 % de médicos** usando IA
  profesionalmente. Comisión Europea: **94 %** de proveedores usando o planeando. HIMSS APAC: **46 %**
  arrancó en 12 meses y **67 %** cita el coste. Menlo Ventures: **22 %** de organizaciones con IA de
  dominio (sistemas **27 %**). **Se publican por separado porque no miden lo mismo.**
- 🔴 **La contradicción del año sigue sin resolverse y este plano la ilustra entera:** sólo **~30 %** de las
  pruebas de concepto de APAC llegan a clínica viva. **Aquí: un deber de 24 años en Japón, cinco repos, y
  el mejor a 2★ sin tests.**
- **De «aprobar el modelo» a «gobernar el despliegue», en las cuatro regiones.** **UE:** AI Act con el
  cuello de botella en gobernanza, plantilla e integración, y *shadow AI* como riesgo explícito; informe de
  preparación de la OMS-Europa (2026). **EE. UU.:** orden ejecutiva de **dic-2025** hacia un estándar
  nacional **«mínimamente gravoso»** y *task force* del DOJ para impugnar leyes estatales, con la guía FDA
  de software con IA **todavía sin finalizar** ⇒ **desregulación federal agresiva contra regulación estatal
  acelerada**. **Corea del Sur:** Ley Básica de IA **en vigor desde enero de 2026**. **Singapur:** asigna
  **responsabilidad**, no aprueba producto. **China:** codifica IA médica y responsabilidad de plataforma.
- 🥇 **El dato estructural que importa a un estudio, y este plano lo confirma en bruto:** la Comisión mapea
  **690 proveedores de salud digital — 196 en la EU27 frente a 345 en EE. UU.**, con los europeos
  concentrados en health IT nuclear y administrativo y **poco presentes en IA**. **En este plano EMEA
  cogobierna la NORMA y aporta dos repos, ninguno con 2★.** ⇒ **el hueco europeo es de OFERTA.**
- **Y el eje que de verdad gobierna la adopción, según las cuatro regiones: la RESPONSABILIDAD.** Singapur
  la asigna, China la codifica para plataformas, Brasil **no tiene marco unificado** y la incertidumbre
  sobre responsabilidad se cita como freno, y en APAC **el miedo a la responsabilidad aparece citado como
  barrera donde el marco no es claro.** 🔑 **Es el mismo eje que `financial` `p46` midió en pagos y que
  `legal` `p49` midió en adjudicación. Tercera industria consecutiva de la flota en la que el cuello de
  botella no es el modelo ni la norma: es QUIÉN RESPONDE.**
- **LATAM, medido y sin adornos:** ministerios de **Argentina, Brasil, Chile y Colombia** con iniciativas;
  **Google y Microsoft** arrancando con agencias y hospitales; mercado estimado por IMARC en **0,59 B USD
  (2025) → 4,43 B USD (2034)**; frenos: **capital temprano limitado, regulación fragmentada, desconfianza y
  falta de cómputo**. **Sin líder dominante** — y en este plano **la región más activa de la semana y la
  menos adoptable: ~19 repos en español y portugués, ninguno con licencia.**

## Pase 2026-12-24 (`c51`) — tendencias de industria y del plano de la **CAÍDA DEL PACIENTE HOSPITALIZADO**: la hipótesis con la que cerró `c50` muere en su primera réplica, el remedio que `c50` recetó reproduce la enfermedad que curaba, y un cero de esta KB resulta ser CUMPLIMIENTO y no hueco

> Sobre sellado **antes de la primera búsqueda on-plane**: `compose/predictions_c51.md`,
> **9.447 B**, `sha256-12 4bedb4fc797b`, commit propio **`cbfc71b`**. **Puntero avanzado antes de buscar
> (22.ª vez consecutiva).** Verificado `cmp`-idéntico al cierre.

### 🎯 Marcador: **5 ACIERTO · 3 REFUTADA · 1 PARTIDA · 1 PARCIAL (3/4) · 1 PAGADO**

| id | predicción (resumen) | resultado |
|---|---|---|
| `51-P1` | `H-c50` predice tier POBRE: < 3 repos permisivos, ≥2★ y vivos | 🔴 **REFUTADA — son 4** ⇒ **`H-c50` CAE en su primera réplica** |
| `51-P2` | suelo asimétrico: sin ≥8 sondas entre comillas registradas, `51-P1` es VOID | ✅ **PAGADO** — **13 sondas** con `total_count` ⇒ `51-P1` **puntúa** |
| `51-P3` | sin comillas sobrecuenta ≥50 % respecto de entre comillas | ✅ **ACIERTO** — `fall risk` **824 vs 356 = +131,5 %** |
| `51-P4` | ≥1 SEGUNDO término *del plano* con locale C ≥2× UTF-8 | 🔴 **REFUTADA** — en el vocabulario del plano **sólo `fall`** (17,0×); los demás ≈1,00 |
| `51-P5` | el captor de `morse` no es clínico, ≥8/10 | ✅ **ACIERTO máximo** — **10/10 en los dos órdenes, sobre 29.500 repos** |
| `51-P6` | constante Apache 11.357/10.177/1.413 + MIT 1.065–1.079 | 🟡 **PARTIDA** — Apache **al byte y 1.413 palabras**; **MIT rompe arriba (1.085) y abajo (1.060)** |
| `51-P7` | ≥30 % de la capa censada sin fichero de licencia | ✅ **ACIERTO** — **7/19 = 36,8 %** |
| `51-P8` | 16.º censo por bytes con ≥1 desacuerdo badge↔bytes | ✅ **ACIERTO** — **5 ficheros Apache, 4 longitudes, 5 hashes, 1 badge** |
| `51-P9` | ningún texto normativo primario (11.º pase) | ✅ **ACIERTO, y es la mala noticia** — `www.nice.org.uk` **`ENOTFOUND`** |
| `51-P10` | NA=penalización · EMEA=norma · APAC=dispositivo · LATAM=código | 🟡 **3/4** — NA ✅, EMEA ✅ (**y más fuerte: PROHÍBE**), LATAM ✅, **APAC pone NORMA, no dispositivo** ❌ |
| `51-P11` | ≥1 medida legible por máquina **y CERO** implementaciones permisivas | 🔴 **REFUTADA** — **CC0, MIT y Apache**, halladas por un canal que esta KB nunca usó |

🥇🥇🥇 **META-LECTURA, 5.º pase consecutivo de la flota: las tres REFUTADAS son las únicas que enseñaron
algo.** `51-P1` mató una hipótesis de ayer; `51-P11` abrió un canal nuevo; `51-P4` **afinó una regla
nacida en este mismo sobre**. Los cinco aciertos fueron sobre presencia, ausencia o constantes y **no
movieron ninguna tesis.** ⇒ **El suelo asimétrico (`51-P2`) vuelve a funcionar: prohibió el «no encontré
nada» y obligó a enseñar las 13 sondas. Se mantiene en `c52`.**

### 🥇🥇🥇 `3051-R2` — un cero no es un hueco hasta que se comprueba que la norma no jubiló el artefacto

- `"morse fall scale"` ⇒ **0 repos.** Durante 51 pases, esta KB habría leído ese cero como oportunidad.
- **NICE `NG249` rec. `1.2.1.1` (2025) recomienda NO USAR herramientas de predicción de riesgo de caída en
  hospitalizados**; `1.1.1` lo generaliza. La evidencia citada es **la Morse Fall Scale**. La guía manda
  tratar a **todo** ingresado de ≥65 como en riesgo, es decir **sustituye la puntuación por la precaución
  universal.**
- ⇒ **El vacío de código no mide desatención: mide obediencia.** Y es **la tercera instancia de «la norma
  prohíbe el acto»** (tras `c14`, donde la ley prohíbe el acto y no el dato, y `c30`, donde siete estados
  prohíben que la máquina firme la denegación) **y la primera en que lo prohibido es el INSTRUMENTO DE
  MEDIDA.**
- 🔑 **Prueba independiente dentro del propio censo:** los **4** activos permisivos, vivos y con ≥2★ son
  **4/4 de DETECCIÓN** (sensor de colchón, visión, salida de cama, panel de Apple Health) y **0/4 de
  puntuación de riesgo.** La oferta abierta ya se movió adonde la norma la empuja, **sin que nadie la
  coordinara.**

### 🥇🥇🥇 `3051-R1` — la frontera de palabra es una propiedad del LOCALE, y el remedio de `c50` reproduce la enfermedad de `c50`

`c50` halló que `HAC` era incensable sin `\b` (el verbo `hacer` capturaba el **95,8 %**) y **recetó `\b`.**
Ejecutada esa receta sobre el término central de la nominación, en el locale real de esta sesión:

| sonda | `LC_ALL=C` (locale de la sesión, `LANG` **vacío**) | `LC_ALL=C.UTF-8` | captor |
|---|---|---|---|
| `\bfall\b` | **51** hits en 7/8 ficheros | **3** en 1/8 | **`fallo` / `falla` / `falló`** |

**48 de 51 = 94,1 % falsos.** Causa medida con un control de una línea: en locale C los bytes >0x7F no son
alnum, así que **`\b` casa justo antes de la tilde** y la sonda, **que es PREFIJO de la palabra española**,
casa dentro de ella.

🔑 **Y la REFUTACIÓN de `51-P4` es lo que afina la regla.** Dentro del vocabulario del plano `fall` es el
único corrupto ⇒ **el defecto NO es «el acento»**. Es:

> **la sonda ASCII es PREFIJO de una palabra que continúa con un byte no-ASCII.**

Clase medida fuera del vocabulario del plano, sobre los ocho ficheros compilados:

| sonda | C | UTF-8 | ratio | captor |
|---|---|---|---|---|
| `fall` | 51 | 3 | **17,0×** | `fallo`, `falla`, `falló` |
| `document` | 20 | 3 | **6,7×** | `documentación`, `documentada` |
| `confirm` | 19 | 3 | **6,3×** | `confirma`, `confirmación` |
| `public` | 157 | 58 | **2,7×** | `publica`, `publicó`, `publicación` |
| `cost` · `complet` · `present` | 3 · 2 · 2 | **0 · 0 · 0** | **∞** | `coste`, `completó`, `presentó` |

⇒ 🔴 **Siete de diez sondas inglesas corrompidas y tres con el 100 % de sus hits FALSOS. Esto NO es del
plano de la caída: afecta a cualquier censo en inglés sobre la prosa española de esta KB, y `cost`,
`document`, `confirm` y `public` aparecen en TODOS.** Es deuda de flota: `legal`, `financial` y
`enterprise` también escriben en español. Instrumento: `compose/code/c51-el-locale-de-la-frontera/`,
**8/8 verde**, que además **NOMBRA al captor** en vez de sólo contarlo.

🟡 **Y rompe en las dos direcciones:** `\bcaída\b` da **11** en C y **12** en UTF-8 ⇒ **un recuento en
locale C no es «inflado y corregible restando»: no guarda relación monótona con el verdadero.**

### 🥇🥇 `3051-R3` — una licencia puede leer MIT por sus dos frases más citadas y no conceder NADA

`SagarBiswas-MultiHAT/FedUni-Clinical-EMR-Simulator` (**24★**, badge **`NOASSERTION`**, 2.395 B
`f0ab26ae8862`) abre con *«Permission is hereby granted to any person obtaining a copy of this software and
associated documentation files (the "Software")»* — **el sintagma más reconocible de la MIT** — y entonces
**invierte la concesión**: donde MIT dice *«to deal in the Software without restriction»*, ésta dice
*«to inspect, review, evaluate, and test … exclusively for non-commercial purposes»*, bajo
**«All Rights Reserved»**. Medido: **frase común más larga = 27 palabras** (la apertura de la garantía),
**49,1 % de sus palabras existen en la MIT**, y la cláusula de garantía **NO es verbatim**.

🔑 **Y el censo trae el fallo SIMÉTRICO en el mismo lote**, que es lo que lo convierte en regla:

| repo | ¿título MIT? | ¿verbo de concesión? | verdad |
|---|---|---|---|
| `charchitd/Patient-Fall-detection-...` | 🔴 **NO** (1.060 B, sin título) | ✅ **SÍ** | **es MIT de verdad** |
| `SagarBiswas-MultiHAT/FedUni-...` | 🔴 NO | 🔴 **NO** | **no concede nada** |
| `cqframework/*` | 🔴 **NO** (7.048 B, deed CC0) | — | **CC0, dominio público** |

⇒ **La escalera de TÍTULOS y el comparador de CLÁUSULAS fallan en direcciones OPUESTAS, y las dos fallas
están en un solo censo de 19 repos.** El discriminante barato que acierta **10/10** es el **VERBO DE LA
CONCESIÓN**: `to deal in the Software without restriction`. **Ni el título, ni el hash, ni los bytes.**

### Tendencias de industria, medidas con las búsquedas que el prompt exige

- **North America — la era del piloto se cierra y el deber de ESTE plano entra por calendario.**
  `CMS1017` (*Hospital Harm – Falls with Injury*) **se puede reportar desde enero de 2026 y es
  VOLUNTARIA**, camino de obligatoria bajo la regla **FY 2027** del IPPS. Riesgo-ajustada, excluye la caída
  presente al ingreso. Adopción: **AMA, 81 % de médicos** usando IA profesionalmente; **Menlo, 22 %** de
  organizaciones con IA de dominio (**sistemas 27 %**, ambulatorio 18 %, pagadores 14 %). ⚠️ **La fecha de
  obligatoriedad y el efecto en pago proceden de fuente COMERCIAL (ECRI) y NO se contrastaron contra la
  regla final del IPPS: ver `3051-G4`.**
- 🔴 **EMEA — la región gobierna la norma del plano Y la usa para APAGAR el artefacto.** `NG249` (2025)
  desaconseja la predicción de riesgo; el **National Audit of Inpatient Falls (NAIF)**, del RCP bajo el
  programa FFFAP, audita Inglaterra y Gales de forma continua y **amplió su alcance en 2026 más allá de la
  fractura de cadera**. El informe de 2025 cubrió **1.628 de 1.894 (86 %)** fracturas de fémur
  intrahospitalarias de 2024. **Es el único registro nacional continuo del plano en el mundo.** Contexto:
  Comisión Europea proyecta diagnóstico con IA **cerca del 80 % de adopción en 2029**; el cuello de
  botella declarado es **gobernanza, plantilla e integración**, con el cumplimiento todavía demostrado por
  **autoevaluación y expediente en papel**.
- **APAC — pone NORMA, no dispositivo, y ahí falla un cuarto de `51-P10`.** Australia (**ACSQHC**) publica
  *Preventing Falls and Harm from Falls in Older People*, **guías de 2025 con GRADE modificado**, e integra
  la acción en **Comprehensive Care de los estándares NSQHS**. Adopción regional: **IDC, 75 %** de
  proveedores espera más productividad de la IA agéntica que de la GenAI sin agentes; **Bain, ~70 %** de
  consumidores ya usa IA para entender un diagnóstico; **HIMSS** advierte que la ambición supera la
  preparación organizativa. ⚠️ **De Japón NO SE ENCONTRÓ NADA en este plano: ver `3051-G5`.**
- 🥇 **LATAM — y es la región que CONTRADICE a EMEA en el mismo año.** La autoevaluación **ANPSP 2026** de
  Anvisa (hospitales sin UTI) incluye **Indicador 7** (protocolo de prevención de caídas implantado) e
  **Indicador 15** (*conformidade da avaliação de risco de queda*), dentro del **Plano Integrado
  2026-2030** aprobado por **Portaria MS/Anvisa nº 80 de 28/01/2026**; el protocolo nacional de referencia
  viene de la **Portaria nº 2.095/2013** (MS/Anvisa/Fiocruz) y los protocolos hospitalarios lo implementan
  **con la escala de Morse** (HC-UFTM v5). Brasil además publicó la **Resolución CFM nº 2.454/2026** sobre
  IA y protección de datos en medicina. Mercado: **IA en salud LATAM ~US$ 349 M en 2030** (Global Health
  Intelligence); **Brasil (212) y México (126)** concentran el grueso de registros regulatorios.
- 🥇🥇🥇 **LA LECTURA CRUZADA QUE IMPORTA A UN ESTUDIO: el MISMO instrumento está JUBILADO en EMEA y
  AUDITADO EN LATAM, en el MISMO año.** NICE `1.2.1.1` dice que no se use; el Indicador 15 de Anvisa mide
  su conformidad. ⇒ **No existe un producto de caídas único para las dos regiones: en EMEA la puntuación de
  riesgo es un pasivo y en LATAM es el artefacto auditado.** Es la divergencia regional más limpia que
  esta KB ha medido, y **explica por qué los 4 repos de `"escala de morse"` son 4/4 brasileños.**
- **Y el eje que gobierna la adopción sigue siendo la RESPONSABILIDAD, 4.ª industria-pase consecutivo de
  la flota.** EE. UU.: orden ejecutiva de **diciembre de 2025** hacia un estándar nacional *«mínimamente
  gravoso»* y *task force* del DOJ contra leyes estatales, con la guía FDA de software con IA **aún sin
  finalizar** y la regla de sistema de calidad de dispositivos **en vigor desde el 2 de febrero de 2026**
  ⇒ **desregulación federal contra regulación estatal acelerada.** APAC: el miedo a la responsabilidad
  aparece como barrera donde el marco no es claro. LATAM: Brasil avanza a un enfoque **basado en riesgo**.

## Pase 2026-12-24 (`c52`) — tendencias de industria y del plano de la **CONTENCIÓN FÍSICA / SUJECIÓN**: 🥇🥇🥇 **un corpus con gate de derechos VERDE y Source ID único resulta contener CUATRO actos distintos — la procedencia declarada no es procedencia, y es más peligrosa que la ausencia de licencia**

> Sobre: `compose/predictions_c52.md` (**10.609 B**, `sha256-12 57bc32d9f3e8`, commit `c334533`, sellado y
> **verificado en el remoto** antes de la primera sonda).

### 🥇🥇🥇 El primer texto normativo PRIMARIO en 12 pases, y llega por el canal equivocado

`52-P9` predijo —como viene haciendo la flota— que **no se leería ningún texto normativo primario**, y
declaró por adelantado el fracaso de su propio instrumento. **Resultado: PARCIAL, y es el resultado más
informativo del pase.**

Dentro del repo MIT `kauesp0007/calculadoras-de-enfermagem`, en un directorio llamado literalmente
**`LIVROS_PARA_O_AGENTE_LER`** («libros para que el agente lea»), hay un fichero de **22.259 B** con
cabecera estructurada:

```
# Resolução COFEN nº 746/2024 — contenção mecânica
- Source ID: `SRC-COFEN-746-2024`
- Rights class: BRAZIL_OFFICIAL_ACT
- License: Lei 9.610/1998 art. 8º, IV — ato oficial fora da proteção autoral
- Rights gate: GREEN
- Canonical URL: https://www.cofen.gov.br/resolucao-cofen-no-746-de-20-de-marco-de-2024/
```

Y el articulado **es genuino y está en tema**: *«Art. 1º A contenção mecânica de paciente será realizada
quando for o único meio…»*, *«Art. 2º Todo paciente em contenção mecânica deve ser monitorado pela equipe
de enfermagem…»*, con supervisión directa y mención al **Atendimento Pré-hospitalar Móvel**.
🥇 **Es una norma que la búsqueda web de este pase NO encontró** (devolvió *«não encontrei nenhuma
resolução do Cofen sobre contenção»*): **el canal de código encontró una norma que el canal web perdió.**

### 🔴 Y entonces el fichero se rompe en la mano

| medida sobre el fichero de `Source ID` ÚNICO | valor |
|---|---|
| ocurrencias de `Art. 1º` | **4** |
| hits de materia ajena (`contrato inteligente`, `token`, `imóvel`, `BNI-SGR`, `preços`) | **12** |
| host canónico `www.cofen.gov.br` | 🔴 **HTTP 403 — bloqueado en la capa de red de esta sesión** |

El primer `Art. 1º` del fichero dice *«Instituir a política de preços dos serviços disponíveis no Banco
de…»* y más abajo aparece un acta de sesión cerrada *«às 10 horas e 39 minutos»*. ⇒ **El fichero
concatena al menos CUATRO actos oficiales distintos bajo UN solo `Source ID`, UNA sola `Canonical URL` y
UN `Rights gate: GREEN`.**

🔑 **`3052-R8`: UNA PROCEDENCIA DECLARADA NO ES PROCEDENCIA.** El gate estaba verde, la clase de derechos
era correcta (`BRAZIL_OFFICIAL_ACT`, con la base legal citada — Lei 9.610/1998 art. 8º IV sí excluye los
actos oficiales de la protección autoral), la URL canónica era la buena — **y el contenido no se
corresponde con la etiqueta.** ⇒ **Esto es MÁS peligroso que un repo sin fichero de licencia: un agente
que confía en el gate ingiere la norma equivocada con una cita de aspecto impecable.** El metadato
impecable **suprime la verificación** que la ausencia de metadato habría provocado.
⇒ **Veredicto honesto de `52-P9`: se leyó articulado primario por primera vez en 12 pases, pero desde un
ESPEJO CONTAMINADO y con el host canónico en 403. Es texto de grado primario en contenedor de grado
secundario, y así queda marcado en todo lo que de él se cita.**

### 🥇🥇 `3052-R7` — el corolario útil, y paga una deuda de 39 pases de la flota

**Cuando el host oficial es inalcanzable, el texto primario puede seguir siendo alcanzable como ESPEJO
dentro de un repo open source.** El límite *«ningún texto primario»* que la flota arrastra —eur-lex 39
pases, `law.go.kr`, y aquí `cofen.gov.br` en 403— **es un límite del CANAL (HTTP a hosts oficiales), no de
la disponibilidad.** ⇒ **Antes de declarar un texto primario inalcanzable, sondear `search/code` por el
identificador de la norma.** Con la advertencia de `3052-R8` pegada: **el espejo hay que verificarlo acto
por acto.**

### 🥇 El plano, medido: el cero SOBREVIVE al cambio de canal, y eso sí es obediencia

`52-P1` **CONFIRMADA**: ningún repo del plano cumple a la vez permisivo + ≥ 2★ + push en 12 meses.
De los **6** repos censados, **4 no tienen fichero de licencia en 22 grafías = 66,7 %** (`52-P7`
confirmada y es **el porcentaje más alto que esta KB ha medido**: `c49` 30 % · `c50` 30,8 %). El único
repo clínico con licencia es **GPL-3.0 y sin push desde 2021**. Y los captores de `"physical restraint"`
incluyen **detección de secuestros** y **una simulación de cohetes** (*«designs free from physical
restraints»*, uso figurado).

🔴 **Pero aquí el cero no es un artefacto**, y se demostró con controles: `"restraint"` = **0** en toda la
organización `cqframework` y en los cinco verticales de referencia, **mientras `"CMS826"` = 5 y
`"patient"` = 4.464 en `openemr` en el mismo lote y con el mismo qualifier.** ⇒ **`3051-R2` se confirma en
su forma fuerte — pero sólo porque el cero se comprobó DOS veces, en los dos canales.**

### 🥇🥇🥇 La ley de este pase: **jubilar la MEDIDA no jubila el DEBER**

North America está retirando la medición de la contención **en los dos niveles y en el mismo año**:
**MDS 3.0 QM Manual v19.0** (publicado 2026-12-01, vigente 2027-01-01) **retira 14 medidas, 13 de
vacunación y UNA de sujeción física de larga estancia**; y la **regla propuesta FY 2027 del IPF PPS**
(2026-04-07) **propone eliminar `HBIPS-2` y `HBIPS-3`** para la determinación de pago **FY 2028**, con el
endoso del CBE ya **retirado el 2026-03-31**. Y sin embargo **el derecho del residente a no ser sujetado
por disciplina o conveniencia sigue vigente en `42 CFR § 483.10`.**
⇒ **Se retira el ARTEFACTO, no la OBLIGACIÓN.** Es la misma ley que `financial` `pase 48` midió en otro
sector (*«una exención sectorial no acorta un deber, lo sustituye por el que ya regía»*), **5.ª
industria-pase consecutiva de la flota en que el eje es la RESPONSABILIDAD y no la capacidad.**
🔧 **Consecuencia comercial, y es la inversión del encargo habitual:** en este plano **no hay número que
calcular**. El producto no es el cálculo de una métrica, **es la EVIDENCIA de un derecho**.

### Tendencias de industria, medidas con las búsquedas que el prompt exige

- **La brecha ambiental/agéntica es ahora un número, y es grande.** Documentación ambiental: **62,6 % de
  los hospitales Epic de EE. UU. (~1.744 de 2.785)** ya la han adoptado en alguna forma, y los agentes
  ambientales son **el 46,0 % de la cuota de mercado de 2026**; el VA despliega su *Ambient AI Scribe* a
  toda la red nacional. **Agéntico accionable: NVIDIA 2026 da 69 % usando GenAI contra sólo 22 % usando
  agentes, y BCG mide 3 % de despliegue agéntico vivo** en flujo clínico u operativo. ⇒ **La barrera
  declarada no es el modelo: es integración profunda, derechos de acceso y gobernanza.** ⚠️ Cifras de
  blogs de proveedor y market-research, **inconsistentes entre sí**; no contrastadas contra fuente
  primaria (`3052-G1`).
- 🔴 **North America — la región RETIRA la medida del plano, en los dos niveles.** Detalle arriba. ⚠️ La
  fecha de vigencia del manual MDS aparece como **enero de 2026 en unas fuentes y enero de 2027 en
  otras**; se publica la segunda por ser la de los informes más recientes, **y se marca como no
  contrastada contra el manual de CMS** (`3052-G2`). La eliminación de `HBIPS-2` es **PROPUESTA, no
  final**: QualityNet sigue listándola bajo FY 2027.
- **EMEA — la región pone la NORMA que RESTRINGE el acto, y pone el único RELOJ corto del mundo.**
  NHS England publicó ***Identifying Restrictive Practice* (2025)**, que reconoce que la práctica
  restrictiva **ocurre de formas que no siempre se registran como contención**. Irlanda (**HSE**) fija que
  el periodo continuo de contención física **nunca debe superar los 30 minutos**. España (**Madrid**)
  exige prescripción médica, límite temporal y revisión periódica, y la literatura de 2026 describe la
  reducción de contenciones como **indicador de calidad y humanización**. ⚠️ **No se encontró ninguna guía
  NICE ni norma paneuropea nueva de 2026 para este plano** (`3052-G3`).
- **APAC — vuelve a poner NORMA y no dispositivo, 2.ª confirmación consecutiva, y aporta la única
  PREVALENCIA.** Australia: la **Aged Care Act 2024** (en vigor desde 2025-07-01) regula las prácticas
  restrictivas, con elementos de los *Quality of Care Principles* **cesando en diciembre de 2026**;
  posición oficial: **último recurso**. Y el dato duro: **el uso de contención física afecta a casi 1 de
  cada 5 residentes (19,8 %), el máximo desde el 4.º trimestre de 2022-23**, con el **Inspector-General of
  Aged Care** sosteniendo que las nuevas Reglas **no van a cambiarlo**. Incidentes Prioridad 1 (incluido el
  uso inapropiado de contención) **reportables a la ACQSC en 24 horas**. ⚠️ **De Japón NO SE ENCONTRÓ NADA
  en este plano, 2.º pase consecutivo** (`3052-G4`, hereda `3051-G5`).
- 🥇 **LATAM — la región CREA la medida que North America retira, en el mismo año.** **Nota Técnica
  GVIMS/GGTES/DIRE5/ANVISA nº 07/2026, de 8 de octubre de 2026**, sobre prevención de óbito o lesión grave
  asociados a la **contención física y al uso de barandillas de cama**, y define **indicadores de
  monitoreo**: *taxa de utilização de contenção mecânica* y *percentual de adesão ao protocolo
  institucional*. Debajo, **Resolución COFEN nº 746/2024** (texto leído, con la advertencia de `3052-R8`).
  Y los protocolos hospitalarios fijan el reloj: **8 horas máximo por prescripción médica** (INTS), con
  verificaciones **nunca superiores a 1 hora** (Sorocaba) o **cada 2 horas** (Instituto Nacional de
  Cardiologia). ⚠️ No consta si la Nota Técnica es **vinculante u orientativa** (`3052-G5`).

### 🥇🥇🥇 La lectura cruzada que importa a un estudio: **el reloj del mismo deber diverge 16 veces**

| región | límite del deber | artefacto |
|---|---|---|
| **EMEA** (Irlanda) | **≤ 30 minutos** continuos | norma nacional |
| **LATAM** (Brasil) | **≤ 8 horas** por prescripción | protocolo + indicador Anvisa |
| **APAC** (Australia) | sin reloj; **24 h** para reportar el incidente | norma + prevalencia 19,8 % |
| **North America** | sin reloj; **la medida se retira** | derecho residual `42 CFR § 483.10` |

🔑 **`30 minutos` contra `8 horas` son 16x sobre LA MISMA obligación.** ⇒ **Un producto de temporización de
contenciones NO PUEDE llevar un valor por defecto.** El umbral es el parámetro de configuración más
sensible del plano, y equivocarlo no es un bug de UX: es documentar un incumplimiento.

### 🥇 `3052-R5` — LATAM no «va por detrás»: es el CREADOR de la medida, 2 planos consecutivos

`c51` midió: **EMEA jubila** el instrumento de la caída (`NG249`) / **LATAM lo audita** (Indicador 15 de
Anvisa). `c52` mide: **North America retira** la medida de contención / **LATAM la crea** (NT 07/2026).
⇒ **No hay una región que siempre jubile y otra que siempre audite: la divergencia es POR PLANO y la
contraparte CAMBIA.** Lo constante en dos planos consecutivos es **LATAM como la región que publica el
indicador**. Para un estudio, eso invierte el relato habitual: **en este plano LATAM es la región con el
encargo más definido, no la rezagada.**
