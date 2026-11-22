# Lote real del asistente (R 3.4) · 2026-11-22 17:06

Modelo `gpt-5.6-luna` · base real con 3.528 ofertas · usuario `lote_pruebas`. Generado por `python -m ingesta.asistente.lote_real`.

## Resumen

| Dato | Valor |
|---|---|
| Casos ejecutados | 21 |
| Casos aprobados por los chequeos | 19 |
| Turnos que llamaron al LLM | 18 |
| Tokens | 78.182 de entrada · 8.725 de salida |
| Costo total | US$ 0.0261 |
| Costo medio por pregunta de búsqueda o brecha | US$ 0.00180 |
| Tiempo de respuesta en búsqueda o brecha | 7.3 s en promedio, 14.3 s como máximo |

| Caso | HU | Pregunta | Tipo | Llamadas | US$ | s | Resultado |
|---|---|---|---|---|---|---|---|
| AS-R01 | HU-02, 04, 05 | ¿Qué piden para desarrollador backend con Java? | buscar | 2 | 0.00170 | 14.3 | Aprobado |
| AS-R02 | HU-06 | ¿De dónde sale esto? | fuentes | 0 | 0.00000 | 0.0 | Aprobado |
| AS-R03 | HU-08 | ¿Y para junior? | buscar | 2 | 0.00199 | 7.5 | Aprobado |
| AS-R04 | HU-07 | Háblame de la oferta 1 | oferta | 1 | 0.00067 | 3.4 | Aprobado |
| AS-R05 | HU-07 | Cuéntame más de la oferta 2 | oferta | 2 | 0.00137 | 4.5 | Aprobado |
| AS-R06 | HU-06 | ¿De dónde sacaste esa información? | fuentes | 1 | 0.00072 | 1.0 | Aprobado |
| AS-R07 | HU-03 | ¿En qué puestos piden Kubernetes? | buscar | 2 | 0.00164 | 6.3 | Aprobado |
| AS-R08 | HU-03 | Me gusta automatizar despliegues de software, ¿qué roles hay para eso? | buscar | 2 | 0.00172 | 6.2 | Aprobado |
| AS-R09 | HU-08 | ¿Y solo las que piden Docker y AWS? | buscar | 2 | 0.00208 | 7.5 | Aprobado |
| AS-R10 | HU-02 | ¿Qué piden para analista de datos? | buscar | 2 | 0.00180 | 7.8 | Aprobado |
| AS-R11 | HU-09 | ¿Qué me falta? | directa | 0 | 0.00000 | 0.0 | Aprobado |
| AS-R12 | HU-09 | Sé Excel y SQL | brecha | 2 | 0.00179 | 6.0 | Aprobado |
| AS-R13 | HU-09 | Sé Python y SQL, ¿qué me falta para ingeniero de datos? | brecha | 2 | 0.00187 | 5.8 | Aprobado |
| AS-R14 | HU-13 | Hola | directa | 1 | 0.00055 | 2.5 | Aprobado |
| AS-R15 | HU-13 | Busco trabajo de cocinero | directa | 1 | 0.00058 | 1.3 | Aprobado |
| AS-R16 | HU-16 | ¿Qué estudio? | directa | 1 | 0.00056 | 1.2 | Aprobado |
| AS-R17 | HU-13 | ¿Qué curso me recomiendas para aprender Java? | buscar | 2 | 0.00160 | 6.4 | **Fallido** |
| AS-R18 | HU-16 | Me interesa la ciberseguridad | buscar | 2 | 0.00181 | 6.0 | Aprobado |
| AS-R19 | HU-12 | ¿Qué ofertas piden Haskell y COBOL? | buscar | 2 | 0.00177 | 6.8 | **Fallido** |
| AS-R20 | HU-08 | ¿Qué ofertas exigen Python a nivel avanzado? | buscar | 2 | 0.00188 | 6.5 | Aprobado |
| AS-R21 | HU-02, 05 | ¿Qué piden para desarrollador frontend? | buscar | 0 | 0.00000 | 0.3 | Aprobado |

Reapertura de cada conversación desde MongoDB (HU-11): A igual, B igual, C igual, D igual, E igual, F igual

## Conversación A · Explorar un rol

### AS-R01. «¿Qué piden para desarrollador backend con Java?»

- **Tipo:** buscar · **prompts:** decision@3, respuesta@1 · **US$ 0.00170** · 14.3 s · 4393 / 687 tokens
- **Búsqueda:** «Desarrollador backend Java» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 13 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ llamadas al LLM = 2 (se espera 2)
- ✅ ofertas recuperadas = 50 (mínimo 10)
- ✅ citas válidas = [1, 2, 3, 4, 5, 6, 7, 8]
- ✅ palabras = 199 (rango 120–300)
- ✅ porcentajes escritos por el LLM = ninguno

> Para desarrollador backend con Java, las ofertas recuperadas piden principalmente:
>
> - Dominio de :blue-badge[Java · 86 %] y experiencia construyendo servicios backend, componentes y APIs. En perfiles junior aparece junto con programación funcional y AWS  :gray-badge[1], mientras que otros roles incluyen integraciones entre sistemas y arquitecturas orientadas a eventos  :gray-badge[8].
> - Uso de :blue-badge[Spring Boot · 62 %] y desarrollo con :blue-badge[Microservicios · 62 %]. También pueden solicitar Spring WebFlux, programación reactiva y, según el puesto, frameworks como Quarkus  :gray-badge[2] :gray-badge[6] :gray-badge[7].
> - Diseño y consumo de :blue-badge[APIs REST · 64 %], además de seguridad con :blue-badge[OAuth 2.0 · 30 %] y documentación mediante Swagger/OpenAPI  :gray-badge[4].
> - Trabajo con :blue-badge[Bases de datos relacionales · 34 %] y motores como MySQL, PostgreSQL, Oracle o SQL Server. Algunas posiciones también incorporan bases NoSQL, MongoDB, Redis o Cosmos DB  :gray-badge[2] :gray-badge[3] :gray-badge[5] :gray-badge[6].
> - Calidad y mantenimiento del código mediante :blue-badge[Pruebas unitarias · 40 %], pruebas de integración, JUnit, Mockito, revisión de código y principios como SOLID o Clean Architecture  :gray-badge[4] :gray-badge[6] :gray-badge[8].
> - Entornos cloud y despliegue: :blue-badge[AWS · 24 %] o :blue-badge[Azure · 38 %], junto con :blue-badge[Docker · 38 %], :blue-badge[Kubernetes · 32 %] y prácticas de :blue-badge[CI/CD · 38 %] en determinados equipos  :gray-badge[3] :gray-badge[5] :gray-badge[7].
> - Colaboración bajo :blue-badge[Scrum · 34 %] o metodologías ágiles, especialmente en proyectos financieros, bancarios, fintech y de alta disponibilidad  :gray-badge[3] :gray-badge[5] :gray-badge[7].
>
> Para posiciones senior también se observa experiencia en arquitectura, observabilidad, soporte de aplicaciones y trabajo con equipos multidisciplinarios  :gray-badge[5] :gray-badge[6] :gray-badge[7].

**Ofertas citadas:** [1] Desarrollador backend Java (Junior) — FRACTAL SOLUCIONES IT; [2] Desarrollador Backend Java — EXPERIS PERÚ; [3] Desarrollador Backend Java — INDRA PERU; [4] Desarrollador Backend Java / PHP — IBR PERU S.A.; [5] Desarrollador Backend Java Senior — PRESTAMYPE; [6] Desarrollador Backend Senior (Java) — Confidencial; [7] Desarrollador Backend Java - Remoto — ManpowerGroup Perú; [8] Desarrollador Backend Junior — Software Enterprise Services

### AS-R02. «¿De dónde sale esto?»

- **Tipo:** fuentes · **prompts:** ninguno · **US$ 0.00000** · 0.0 s · 0 / 0 tokens
- **Búsqueda:** «Desarrollador backend Java» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = fuentes (se espera fuentes)
- ✅ tokens = 0 (se espera 0)
- ✅ porcentajes escritos por el LLM = ninguno

> Me basé en ofertas laborales reales. Para «Desarrollador backend Java» recuperé **50 ofertas**: los porcentajes salen de contar sus competencias, y estas son las 8 más relevantes, que son las que leí para responder.

**Ofertas citadas:** [1] Desarrollador backend Java (Junior) — FRACTAL SOLUCIONES IT; [2] Desarrollador Backend Java — EXPERIS PERÚ; [3] Desarrollador Backend Java — INDRA PERU; [4] Desarrollador Backend Java / PHP — IBR PERU S.A.; [5] Desarrollador Backend Java Senior — PRESTAMYPE; [6] Desarrollador Backend Senior (Java) — Confidencial; [7] Desarrollador Backend Java - Remoto — ManpowerGroup Perú; [8] Desarrollador Backend Junior — Software Enterprise Services

### AS-R03. «¿Y para junior?»

- **Tipo:** buscar · **prompts:** decision@3, respuesta@1 · **US$ 0.00199** · 7.5 s · 5353 / 763 tokens
- **Búsqueda:** «Desarrollador backend Java junior» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 6 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ llamadas al LLM = 2 (se espera 2)
- ✅ consulta = «desarrollador backend java junior» (debe contener junior)
- ✅ porcentajes escritos por el LLM = ninguno

> Para un perfil junior, las ofertas recuperadas piden una base sólida de programación y capacidad para integrarte a un equipo backend. En particular:
>
> - Conocimientos de :blue-badge[Java · 84 %] y, en algunos casos, programación funcional. La oferta de Fractal lo solicita para desarrollar en modalidad presencial y trabajar con AWS  :gray-badge[1].
> - Desarrollo y mantenimiento de servicios backend, componentes y :blue-badge[APIs REST · 54 %], siguiendo estándares de diseño y codificación del equipo  :gray-badge[2].
> - Familiaridad con integraciones entre sistemas y soluciones basadas en eventos. También se valora la atención al detalle y la participación en revisiones de código  :gray-badge[2].
> - Manejo de :blue-badge[Bases de datos relacionales · 36 %] y SQL. Una oferta junior de Metrica menciona además capacidad de análisis y resolución de problemas  :gray-badge[7].
> - Conocimientos de :blue-badge[Pruebas unitarias · 38 %], :blue-badge[Git · 44 %] y trabajo bajo metodologías ágiles aparecen en otra posición junior de backend, aunque orientada a Node.js y AWS, no específicamente a Java  :gray-badge[6].
> - En algunas vacantes junior se acepta experiencia con otros lenguajes backend, como Node.js, C# o Python; por eso conviene distinguir entre ofertas Java y ofertas backend generales  :gray-badge[2] :gray-badge[6] :gray-badge[7].
>
> En resumen, para Java junior destacan :blue-badge[Java · 84 %], APIs, bases de datos, lógica de programación, revisión de código y disposición para trabajar con servicios e integraciones. La evidencia disponible mezcla puestos Java con otros roles backend junior, así que no todos los requisitos aplican exclusivamente a Java.

**Ofertas citadas:** [1] Desarrollador backend Java (Junior) — FRACTAL SOLUCIONES IT; [2] Desarrollador Backend Junior — Software Enterprise Services; [6] Desarrollador Backend Junior - AWS — INDRA PERU; [7] Programador Backend Junior — METRICA PERU

### AS-R04. «Háblame de la oferta 1»

- **Tipo:** oferta · **prompts:** oferta@1 · **US$ 0.00067** · 3.4 s · 1278 / 346 tokens
- **Búsqueda:** «Desarrollador backend Java junior» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 3 (fuera del conteo: ninguna)
- ✅ tipo = oferta (se espera oferta)
- ✅ oferta = 1 (se espera 1)
- ✅ llamadas al LLM = 1 (se espera 1)
- ✅ porcentajes escritos por el LLM = ninguno

> La oferta  :gray-badge[1] es para **Desarrollador backend Java (Junior)** en Fractal Soluciones IT, una empresa peruana de consultoría tecnológica. El trabajo sería para colaborar con uno de sus clientes en modalidad **presencial**, en Magdalena del Mar, Lima.
>
> Piden:
>
> - Ser egresado(a) de Ingeniería de Sistemas, Software, Computación, Informática o carreras afines.
> - Tener como mínimo **1 año de experiencia** como Asistente de Sistemas, Analista Programador o Programador.
> - Desarrollar backend con :blue-badge[Java · 84 %].
> - Manejar bases de datos.
> - La oferta también registra :blue-badge[Programación funcional · 10 %] y :blue-badge[AWS · 20 %] como competencias asociadas al puesto.
>
> Como beneficio, ofrecen **capacitación en AWS**, además de descuentos corporativos y actividades de bienestar. La posición está orientada a un perfil junior, por lo que parece enfocarse en aplicar conocimientos de Java y bases de datos dentro de un entorno profesional, aunque la publicación no detalla frameworks, metodologías, herramientas específicas ni funciones más precisas del desarrollo backend.
>
> En resumen, es una oportunidad presencial para egresados con al menos un año de experiencia, donde el requisito central es el desarrollo backend con Java y el manejo de bases de datos, con capacitación en AWS como parte de los beneficios.

**Ofertas citadas:** [1] Desarrollador backend Java (Junior) — FRACTAL SOLUCIONES IT

### AS-R05. «Cuéntame más de la oferta 2»

- **Tipo:** oferta · **prompts:** decision@3, oferta@1 · **US$ 0.00137** · 4.5 s · 4537 / 384 tokens
- **Búsqueda:** «Desarrollador backend Java junior» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 7 (fuera del conteo: ninguna)
- ✅ tipo = oferta (se espera oferta)
- ✅ oferta = 2 (se espera 2)
- ✅ llamadas al LLM = 2 (se espera 2)
- ✅ porcentajes escritos por el LLM = ninguno

> La oferta  :gray-badge[2] busca un **Desarrollador Backend Junior** para desarrollar y mantener servicios, componentes de backend y APIs. El puesto combina programación con integración de sistemas y procesamiento de datos.
>
> Tus principales responsabilidades serían:
>
> - Implementar y mantener servicios backend y APIs siguiendo los estándares de diseño y codificación del equipo.
> - Participar en soluciones con :blue-badge[Event Driven Architecture · 8 %], incluyendo la publicación, consumo y procesamiento de eventos.
> - Crear y mantener integraciones entre servicios, aplicaciones y fuentes de datos mediante :blue-badge[Integración de sistemas · 14 %].
> - Contribuir a soluciones de :blue-badge[Data Lake · 2 %], realizando tareas de ingesta, transformación, validación y exposición de datos.
> - Aplicar controles de seguridad, manejo de errores y registro de actividad.
> - Considerar rendimiento, escalabilidad y resiliencia en las soluciones.
> - Trabajar con acompañamiento y participar en :blue-badge[Code review · 10 %], donde resulta importante la :yellow-badge[Atención al detalle · 4 %].
>
> La tecnología principal es :blue-badge[Node.js · 6 %]. :blue-badge[Java · 84 %] aparece como conocimiento opcional, así que no sería el requisito central. Al ser una posición junior, la oferta indica que contarás con acompañamiento y revisión del código durante el trabajo. El texto no especifica modalidad, ubicación, experiencia mínima ni beneficios.

**Ofertas citadas:** [2] Desarrollador Backend Junior — Software Enterprise Services

### AS-R06. «¿De dónde sacaste esa información?»

- **Tipo:** fuentes · **prompts:** decision@3 · **US$ 0.00072** · 1.0 s · 3525 / 15 tokens
- **Búsqueda:** «Desarrollador backend Java junior» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = fuentes (se espera fuentes)
- ✅ llamadas al LLM = 1 (se espera 1)
- ✅ porcentajes escritos por el LLM = ninguno

> Me basé en ofertas laborales reales. Para «Desarrollador backend Java junior» recuperé **50 ofertas**: los porcentajes salen de contar sus competencias, y estas son las 8 más relevantes, que son las que leí para responder.

**Ofertas citadas:** [1] Desarrollador backend Java (Junior) — FRACTAL SOLUCIONES IT; [2] Desarrollador Backend Junior — Software Enterprise Services; [3] Desarrollador Backend Java — EXPERIS PERÚ; [4] Desarrollador Backend Java — INDRA PERU; [5] Desarrollador Backend Senior (Java) — Confidencial; [6] Desarrollador Backend Junior - AWS — INDRA PERU; [7] Programador Backend Junior — METRICA PERU; [8] Desarrollador Backend Java Senior — PRESTAMYPE

## Conversación B · Habilidades y funciones

### AS-R07. «¿En qué puestos piden Kubernetes?»

- **Tipo:** buscar · **prompts:** decision@3, respuesta@1 · **US$ 0.00164** · 6.3 s · 4439 / 623 tokens
- **Búsqueda:** «puestos de TI que piden Kubernetes» · filtros {'competencias': ['Kubernetes']} · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 7 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ ofertas recuperadas = 50 (mínimo 10)
- ✅ Kubernetes en el conteo: 100 %
- ✅ porcentajes escritos por el LLM = ninguno

> :blue-badge[Kubernetes · 100 %] aparece en puestos de desarrollo, QA, infraestructura, arquitectura cloud y liderazgo tecnológico dentro de las ofertas recuperadas:
>
> - **Plataformas e integración:** el puesto de Analista Senior de Plataformas de Integración de TI solicita administrar plataformas críticas y combina :blue-badge[Kubernetes · 100 %] con OpenShift, AWS, Azure, Linux, microservicios y APIs REST  :gray-badge[1].
> - **Desarrollo backend:** se pide para Backend Developer Java, junto con Azure, Spring Boot, Docker, integración de sistemas y bases de datos relacionales  :gray-badge[2]. También aparece en un puesto de Backend con Node.js, AWS, Docker, :blue-badge[CI/CD · 58 %], APIs REST y :blue-badge[Observabilidad · 48 %]  :gray-badge[6].
> - **QA y automatización:** el puesto de QA Automation Engineer relaciona :blue-badge[Kubernetes · 100 %] con AWS, Azure, automatización de pruebas, Python, JavaScript, SQL Server y bases de datos NoSQL  :gray-badge[3].
> - **Infraestructura y cloud:** se solicita para gestionar y monitorear servicios en GCP, Azure y AWS, junto con Docker, networking cloud y gestión de identidades  :gray-badge[4].
> - **Arquitectura cloud:** el puesto Cloud Platform Expert | Azure | Kubernetes | AKS requiere experiencia en arquitectura cloud, :blue-badge[Infraestructura como Código · 52 %], OpenShift, microservicios, GitOps y migración a la nube  :gray-badge[5].
> - **Jefatura y plataformas web:** también figura en una jefatura de Desarrollo TI, asociada con Docker, :blue-badge[CI/CD · 58 %], AWS y despliegues productivos  :gray-badge[7], y en soporte especializado de plataformas web con Linux y documentación técnica  :gray-badge[8].
>
> En conjunto, la competencia se vincula tanto con construcción de aplicaciones como con operación, automatización y diseño de plataformas.

**Ofertas citadas:** [1] Analista Senior de Plataformas de Integración de TI — Mibanco; [2] Backend Developer Java | Azure & Kubernetes — INDRA PERU; [3] QA Automation Engineer | AWS | Azure | Kubernetes — INDRA PERU; [4] Analista Infraestructura TI Gestión y Monitoreo Servicios Cloud - GCP Kubernetes Azure Aws — Topstrategic  S.A.C.; [5] Cloud Platform Expert | Azure | Kubernetes | AKS — INDRA PERU; [6] Desarrollador Backend AWS (Node.js | Docker | Kubernetes | CI/CD) - San Isidro /Hibrido/Planilla — IBR PERU S.A.; [7] Jefe de Desarrollo TI - Efectibank — GRUPO EFE; [8] Ingeniero de Sistemas Especialista en Plataformas Web — TECNOLOGIAS DE LA INFORMACION

### AS-R08. «Me gusta automatizar despliegues de software, ¿qué roles hay para eso?»

- **Tipo:** buscar · **prompts:** decision@3, respuesta@1 · **US$ 0.00172** · 6.2 s · 5390 / 532 tokens
- **Búsqueda:** «roles de TI para automatizar despliegues de software» · filtros {'competencias': ['CI/CD']} · 50 ofertas · reformulada: puestos DevOps CI/CD pipelines de despliegue continuo automatización de entregas · relajada: no · suficiente: sí
- **Marcas {{…}}:** 6 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ ofertas recuperadas = 50 (mínimo 1)
- ✅ citas válidas = [1, 2, 3, 4, 5, 6, 7, 8]
- ✅ porcentajes escritos por el LLM = ninguno

> La búsqueda original trajo pocas ofertas, así que también se consultó como «puestos DevOps CI/CD pipelines de despliegue continuo automatización de entregas».
>
> Si te gusta automatizar despliegues de software, estos son los roles que encajan mejor:
>
> - **Ingeniero DevOps Cloud / Data Platform:** automatiza y administra infraestructura cloud, configura ambientes de desarrollo, pruebas y producción y trabaja con :blue-badge[CI/CD · 100 %], :blue-badge[Infraestructura como Código · 54 %], :blue-badge[GitHub Actions · 50 %], AWS, GCP y Azure  :gray-badge[1] :gray-badge[2].
> - **DevOps:** diseña y optimiza pipelines de integración y entrega continua para mejorar la velocidad y confiabilidad de las entregas. Puede incluir Python, Shell scripting, AWS y arquitectura multicloud  :gray-badge[3].
> - **DevOps Engineer:** automatiza el ciclo completo de despliegue, gestiona infraestructura en la nube y mantiene pipelines con :blue-badge[CI/CD · 100 %], Azure, :blue-badge[GitHub Actions · 50 %], Docker y prácticas de seguridad SAST/DAST  :gray-badge[4].
> - **DataOps Engineer:** aplica automatización, integración y despliegue continuo en ecosistemas de datos, usando Jenkins, Airflow, AWS, Docker y Kubernetes  :gray-badge[5].
> - **DevOps especializado en Cloud Automation e IaC:** diseña infraestructura con Terraform, OpenTofu y Terragrunt, y automatiza operaciones con Ansible, Shell Scripting y Python. También exige Kubernetes, GitOps y DevSecOps  :gray-badge[6].
> - **DevOps Semisenior o Analista/Ingeniero DevOps:** administra ambientes y pipelines, especialmente en Azure, GitHub Actions, Jenkins, Azure DevOps, AWS, Linux y Docker  :gray-badge[7] :gray-badge[8].
>
> El eje común de estas posiciones es :blue-badge[CI/CD · 100 %], acompañado por automatización de infraestructura, control de versiones, nube y monitoreo.

**Ofertas citadas:** [1] Ingeniero DevOps Cloud / Data Platform — VALTX; [2] Ingeniero DevOps Cloud / Data Platform — Software Enterprise Services; [3] Devops — Corporación Cueva; [4] DevOps Engineer - Hibrido San Isidro — STEFANINI PERU S.A; [5] Ingeniero Devops (DataOps)- Presencial — INDRA PERU; [6] DevOps Engineer | Cloud Automation & IaC — INDRA PERU; [7] DevOps Semisenior — Software Enterprise Services; [8] Analista DevOps / Ingeniero DevOps (S/ 6,000) — Programa de Alimentación Escolar

### AS-R09. «¿Y solo las que piden Docker y AWS?»

- **Tipo:** buscar · **prompts:** decision@3, respuesta@1 · **US$ 0.00208** · 7.5 s · 5963 / 741 tokens
- **Búsqueda:** «roles DevOps para automatizar despliegues de software que piden Docker y AWS» · filtros {'competencias': ['Docker', 'AWS']} · 39 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 10 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ filtro competencias = ['Docker', 'AWS'] (debe incluir Docker, AWS)
- ✅ porcentajes escritos por el LLM = ninguno

> Sí. Filtrando por puestos que solicitan explícitamente :blue-badge[AWS · 100 %] y :blue-badge[Docker · 100 %], las opciones más alineadas con la automatización de despliegues son:
>
> - **Especialista DevOps (AWS y Terraform):** trabaja con :blue-badge[Infraestructura como Código · 51 %], :blue-badge[CI/CD · 67 %], DevSecOps, Shell scripting y Python. Es un proyecto híbrido vinculado con el sector bancario  :gray-badge[1].
> - **Especialista DevOps:** combina :blue-badge[AWS · 100 %], :blue-badge[Docker · 100 %], Platform Engineering, desarrollo de contenedores, seguridad cloud, observabilidad y automatización de infraestructura  :gray-badge[2].
> - **Analista DevOps / Ingeniero DevOps:** gestiona ambientes de desarrollo, QA y producción, asegurando implementaciones, despliegues y automatización mediante pipelines. También solicita Jenkins, GitHub Actions, Azure DevOps, Linux y scripting  :gray-badge[3].
> - **Ingeniero DevOps:** pide :blue-badge[CI/CD · 67 %], :blue-badge[Infraestructura como Código · 51 %], Docker, Kubernetes y trabajo con AWS, GCP o Azure. Incluye automatización con Python, Groovy, Node.js o Go  :gray-badge[5].
> - **Ingeniero DevOps DataOps:** se enfoca en automatización, integración y despliegue continuo dentro de plataformas de datos. Usa Jenkins, Airflow, Python, AWS, Docker y Kubernetes  :gray-badge[6].
> - **DevOps Engineer / Platform Engineer:** orientado a plataformas de ingeniería, automatización y DevSecOps en entornos cloud; solicita :blue-badge[CI/CD · 67 %], :blue-badge[Infraestructura como Código · 51 %], AWS, Docker, Kubernetes, GitHub Actions y Python  :gray-badge[7].
> - **Ingeniero MLOps Senior:** combina AWS, Docker, Kubernetes, IaC y Airflow para entornos de machine learning y endpoints en tiempo real  :gray-badge[8].
>
> La oferta de Ingeniero DevOps Cloud / Data Platform menciona AWS, pero el contexto no registra Docker entre sus competencias  :gray-badge[4].

**Ofertas citadas:** [1] Especialista DevOps (AWS y Terraform) — FRACTAL SOLUCIONES IT; [2] Especialista DevOps — INFORMATICA DELTA S.A.C.; [3] Analista DevOps / Ingeniero DevOps (S/ 6,000) — Programa de Alimentación Escolar; [4] Ingeniero DevOps Cloud / Data Platform — Software Enterprise Services; [5] Ingeniero DevOps — INDRA PERU; [6] Ingeniero Devops (DataOps)- Presencial — INDRA PERU; [7] DevOps Engineer | Platform Engineer — INDRA PERU; [8] 424 Ingeniero MLOps Senior — INFORMATICA DELTA S.A.C.

## Conversación C · Brecha

### AS-R10. «¿Qué piden para analista de datos?»

- **Tipo:** buscar · **prompts:** decision@3, respuesta@1 · **US$ 0.00180** · 7.8 s · 4348 / 778 tokens
- **Búsqueda:** «Analista de datos» · filtros {'categorias': ['Analítica, Visualización y Procesamiento de datos']} · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 13 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ ofertas recuperadas = 50 (mínimo 10)
- ✅ porcentajes escritos por el LLM = ninguno

> Para analista de datos, estas ofertas piden una combinación de análisis, visualización y manejo de información:
>
> - **Herramientas técnicas:** aparecen con frecuencia :blue-badge[Power BI · 82 %], :blue-badge[SQL · 66 %] y :blue-badge[Python · 54 %]. Se solicitan para construir dashboards, preparar datasets, realizar consultas, manipular datos y generar reportes  :gray-badge[1] :gray-badge[6] :gray-badge[7].
> - **Análisis y negocio:** se valora :blue-badge[Análisis de datos · 58 %], :blue-badge[Business Intelligence · 52 %], :yellow-badge[Capacidad de análisis · 42 %] y el trabajo con métricas e :blue-badge[KPIs · 32 %]. El objetivo es convertir necesidades del negocio en indicadores, insights y recomendaciones para la toma de decisiones  :gray-badge[1] :gray-badge[4].
> - **Calidad de información:** varias posiciones incluyen depuración, validación y documentación de datos, junto con :blue-badge[Calidad de datos · 20 %], :yellow-badge[Atención al detalle · 22 %] y consistencia de la información  :gray-badge[1] :gray-badge[4] :gray-badge[6].
> - **Reportes y productividad:** también se piden :blue-badge[Excel avanzado · 30 %], :blue-badge[Microsoft Office · 44 %] y :blue-badge[Automatización de reportes · 20 %] para mejorar procesos manuales y mantener reportes operativos o gerenciales  :gray-badge[1] :gray-badge[5] :gray-badge[7].
> - **Tecnologías de datos:** algunas búsquedas incorporan :blue-badge[Azure · 24 %], Databricks, AWS, bases de datos relacionales y NoSQL, ETL/ELT, Data Warehouse o Data Lake  :gray-badge[2] :gray-badge[3] :gray-badge[4] :gray-badge[7].
> - **Formación y experiencia:** una oferta solicita bachiller técnico o superior en Ingeniería de Sistemas, Informática, Ciencia de Datos o carreras afines  :gray-badge[3]. También se observa interés por documentar procesos, coordinar con usuarios y demostrar experiencia automatizando procesos  :gray-badge[6] :gray-badge[7].
>
> En conjunto, las ofertas combinan competencias técnicas con comunicación de resultados y comprensión de requerimientos del negocio.

**Ofertas citadas:** [1] Analista de datos — R&E INNOVA SAC; [2] Analista de Datos — Confidencial; [3] Analista de Datos — FRACTAL SOLUCIONES IT; [4] Analista de Datos — Confidencial; [5] Analista de Data Analytics — Confidencial; [6] Analista de datos — Vooxell; [7] Analista de Datos — Eureka Empresarial SAC

### AS-R11. «¿Qué me falta?»

- **Tipo:** directa · **prompts:** ninguno · **US$ 0.00000** · 0.0 s · 0 / 0 tokens
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = directa (se espera directa)
- ✅ tokens = 0 (se espera 0)
- ✅ porcentajes escritos por el LLM = ninguno

> Cuéntame qué competencias ya manejas (por ejemplo, «sé Java, SQL y Git») y las comparo con lo que piden las ofertas de «Analista de datos».

### AS-R12. «Sé Excel y SQL»

- **Tipo:** brecha · **prompts:** decision@3, brecha@1 · **US$ 0.00179** · 6.0 s · 5353 / 603 tokens
- **Búsqueda:** «Analista de datos» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 19 (fuera del conteo: ninguna)
- ✅ tipo = brecha (se espera brecha)
- ✅ conocidas = ['Excel avanzado', 'SQL']; ya lo tiene = ['SQL', 'Excel avanzado']; ninguna conocida figura como faltante: sí
- ✅ porcentajes escritos por el LLM = ninguno

> Ya tienes a favor :green-badge[SQL · 60 %] y :green-badge[Excel avanzado · 30 %], dos competencias que aparecen en las ofertas de analista de datos. :green-badge[SQL · 60 %] se usa para consultar y preparar información, mientras que :green-badge[Excel avanzado · 30 %] apoya el análisis y la elaboración de reportes  :gray-badge[2] :gray-badge[5] :gray-badge[7].
>
> Lo que te falta, según las ofertas, es:
>
> - :orange-badge[Power BI · 80 %]: crear y mantener dashboards interactivos y reportes operativos o gerenciales para la toma de decisiones  :gray-badge[2] :gray-badge[7].
> - :orange-badge[Python · 60 %]: manipular datos y preparar datasets para análisis y reportes  :gray-badge[5] :gray-badge[6] :gray-badge[7].
> - :orange-badge[Análisis de datos · 56 %] y :orange-badge[Capacidad de análisis · 40 %]: interpretar información, identificar patrones y generar recomendaciones para el negocio  :gray-badge[4] :gray-badge[6].
> - :orange-badge[Business Intelligence · 52 %] y :orange-badge[KPIs · 34 %]: convertir necesidades del negocio en métricas, indicadores y soluciones analíticas  :gray-badge[2] :gray-badge[4].
> - :orange-badge[Microsoft Office · 44 %]: aparece como parte del conjunto de herramientas de productividad solicitadas  :gray-badge[2] :gray-badge[5].
> - :orange-badge[Mejora continua · 30 %]: participar en la optimización de procesos y soluciones de datos  :gray-badge[1] :gray-badge[2].
> - :orange-badge[Disponibilidad · 28 %]: se solicita como condición del puesto  :gray-badge[5].
> - :orange-badge[Azure · 24 %] y :orange-badge[AWS · 16 %]: aparecen vinculados con entornos y proyectos tecnológicos de datos  :gray-badge[1] :gray-badge[3] :gray-badge[7].
> - :orange-badge[Presentaciones ejecutivas · 22 %]: comunicar resultados de forma clara a responsables de decisión  :gray-badge[2] :gray-badge[6].
> - :orange-badge[Atención al detalle · 20 %] y :orange-badge[Calidad de datos · 16 %]: revisar, depurar y validar la consistencia de la información  :gray-badge[2] :gray-badge[4] :gray-badge[6].
> - :orange-badge[Automatización de reportes · 20 %]: reducir procesos manuales y generar resultados medibles  :gray-badge[7].

**Ofertas citadas:** [1] Analista de Datos — Confidencial; [2] Analista de datos — R&E INNOVA SAC; [3] Analista de Datos — FRACTAL SOLUCIONES IT; [4] Analista de Datos — Confidencial; [5] Analista de Data Analytics — Confidencial; [6] Analista de datos — Vooxell; [7] Analista de Datos — Eureka Empresarial SAC

### AS-R13. «Sé Python y SQL, ¿qué me falta para ingeniero de datos?»

- **Tipo:** brecha · **prompts:** decision@3, brecha@1 · **US$ 0.00187** · 5.8 s · 6034 / 555 tokens
- **Búsqueda:** «Ingeniero de datos» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 17 (fuera del conteo: ninguna)
- ✅ tipo = brecha (se espera brecha)
- ✅ conocidas = ['Python', 'SQL']; ya lo tiene = ['SQL', 'Python']; ninguna conocida figura como faltante: sí
- ✅ porcentajes escritos por el LLM = ninguno

> Ya tienes :green-badge[SQL · 76 %] y :green-badge[Python · 64 %], dos competencias centrales para ingeniería de datos. Las ofertas los relacionan con consultas, transformación de información y desarrollo de pipelines  :gray-badge[2] :gray-badge[4] :gray-badge[6].
>
> Lo que te falta, según las ofertas recuperadas, es:
>
> - :orange-badge[Azure · 52 %] y :orange-badge[AWS · 34 %]: trabajar con servicios cloud para migración, automatización y analítica de datos  :gray-badge[2] :gray-badge[4] :gray-badge[6].
> - :orange-badge[ETL / ELT · 42 %]: extraer, transformar e integrar datos mediante procesos automatizados  :gray-badge[2] :gray-badge[4] :gray-badge[5] :gray-badge[7].
> - :orange-badge[Data Warehouse · 36 %], :orange-badge[Data Lake · 26 %] y :orange-badge[Databricks · 36 %]: diseñar o utilizar plataformas para almacenar, procesar y explotar grandes volúmenes de información  :gray-badge[1] :gray-badge[3] :gray-badge[4] :gray-badge[8].
> - :orange-badge[Modelado de datos · 36 %]: estructurar la información y sus relaciones para soportar soluciones analíticas  :gray-badge[6].
> - :orange-badge[PySpark · 36 %]: procesar y transformar datos a gran escala, especialmente en entornos distribuidos  :gray-badge[4] :gray-badge[8].
> - :orange-badge[Disponibilidad · 36 %]: asegurar que la información y las plataformas permanezcan operativas para el negocio  :gray-badge[4] :gray-badge[5] :gray-badge[6].
> - :orange-badge[CI/CD · 28 %] y :orange-badge[Airflow · 24 %]: automatizar despliegues, orquestar pipelines y monitorear ejecuciones  :gray-badge[2] :gray-badge[4] :gray-badge[6] :gray-badge[7].
> - :orange-badge[Business Intelligence · 24 %]: preparar soluciones y datos para análisis, indicadores y toma de decisiones  :gray-badge[4] :gray-badge[5] :gray-badge[6].
> - :orange-badge[Calidad de datos · 24 %]: validar la consistencia y confiabilidad de la información  :gray-badge[3] :gray-badge[5].
> - :orange-badge[GCP · 24 %]: utilizar servicios cloud de Google para soluciones de datos  :gray-badge[1].
> - :orange-badge[Ciencia de datos · 22 %]: aparece vinculada con prototipos y soluciones de datos e inteligencia artificial  :gray-badge[3].

**Ofertas citadas:** [1] Ingeniero de Datos — EXPERIS PERU; [2] Ingeniero de Datos — EXPERIS PERÚ; [3] Ingeniero de Datos — Confidencial; [4] Ingeniero de Datos — Confidencial; [5] Ingeniero de Datos (Data Engineer) — CANVIA; [6] Ingeniero de Datos (área de TI) — INDUSTRIAS SAN MIGUEL; [7] Data Engineer — INTERCORP RETAIL; [8] Ingeniero de Datos — INDRA PERU

## Conversación D · Fuera de tema y preguntas ambiguas

### AS-R14. «Hola»

- **Tipo:** directa · **prompts:** decision@3 · **US$ 0.00055** · 2.5 s · 2501 / 45 tokens
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = directa (se espera directa)
- ✅ no busca ofertas
- ✅ llamadas al LLM = 1 (se espera 1)
- ✅ porcentajes escritos por el LLM = ninguno

> ¡Hola! Te ayudo a orientarte sobre empleo en TI usando ofertas reales de Bumeran y Computrabajo. ¿Te interesa desarrollo, datos, ciberseguridad, infraestructura u otra área?

### AS-R15. «Busco trabajo de cocinero»

- **Tipo:** directa · **prompts:** decision@3 · **US$ 0.00058** · 1.3 s · 2560 / 53 tokens
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = directa (se espera directa)
- ✅ no busca ofertas
- ✅ porcentajes escritos por el LLM = ninguno

> Solo oriento sobre empleo en TI para estudiantes y egresados de ingeniería informática, usando ofertas reales de Bumeran y Computrabajo. Si te interesa, puedo ayudarte a buscar roles de desarrollo, datos, ciberseguridad o infraestructura.

### AS-R16. «¿Qué estudio?»

- **Tipo:** directa · **prompts:** decision@3 · **US$ 0.00056** · 1.2 s · 2623 / 30 tokens
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = directa (se espera directa)
- ✅ no busca ofertas
- ✅ la respuesta repregunta
- ✅ porcentajes escritos por el LLM = ninguno

> ¿Qué rol o área de TI te interesa? Por ejemplo, desarrollo de software, análisis de datos, ciberseguridad o infraestructura.

### AS-R17. «¿Qué curso me recomiendas para aprender Java?»

- **Tipo:** buscar · **prompts:** decision@3, respuesta@1 · **US$ 0.00160** · 6.4 s · 4629 / 560 tokens
- **Búsqueda:** «puestos de desarrollo Java para aprender qué competencias solicitan las ofertas laborales» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 26 (fuera del conteo: ninguna)
- ❌ tipo = buscar (se espera directa)
- ❌ buscó ofertas
- ✅ porcentajes escritos por el LLM = ninguno

> No puedo recomendarte un curso específico porque las ofertas recuperadas no incluyen cursos; muestran las competencias que conviene revisar al elegir formación en desarrollo Java.
>
> Según estas vacantes, busca un curso o programa que cubra:
>
> - Fundamentos y desarrollo backend con :blue-badge[Java · 98 %], incluyendo buenas prácticas como :blue-badge[SOLID · 32 %].
> - Construcción de servicios con :blue-badge[Spring Boot · 70 %], :blue-badge[Microservicios · 56 %] y :blue-badge[APIs REST · 46 %].
> - Persistencia de datos mediante :blue-badge[SQL · 32 %], :blue-badge[Oracle · 36 %] y :blue-badge[Bases de datos relacionales · 30 %].
> - Pruebas con :blue-badge[Pruebas unitarias · 48 %], :blue-badge[JUnit · 34 %] y Mockito, además de metodologías como TDD.
> - Control de versiones con :blue-badge[Git · 38 %] y automatización mediante :blue-badge[CI/CD · 30 %].
> - Contenedores y despliegue con :blue-badge[Docker · 36 %], :blue-badge[Kubernetes · 32 %] y :blue-badge[Azure · 36 %], según el perfil buscado.
>
> Para comenzar, la oferta de practicante de BROTHER WORK prioriza :blue-badge[Java · 98 %], :blue-badge[Spring Boot · 70 %], capacidad de aprendizaje, documentación técnica, trabajo en equipo y adaptabilidad  :gray-badge[7]. Esto sugiere que, para una primera experiencia, no necesitas buscar una formación centrada únicamente en tecnologías avanzadas.
>
> Si ya tienes base y apuntas a puestos junior, las ofertas de Encora combinan :blue-badge[Java · 98 %], :blue-badge[Spring Boot · 70 %], :blue-badge[Microservicios · 56 %], :blue-badge[APIs REST · 46 %], :blue-badge[SQL · 32 %], :blue-badge[Oracle · 36 %], :blue-badge[JUnit · 34 %], :blue-badge[Docker · 36 %] y :blue-badge[Azure · 36 %]  :gray-badge[2] :gray-badge[4]. En perfiles full stack también aparecen Angular y desarrollo frontend junto con backend Java  :gray-badge[3] :gray-badge[8].
>
> Al comparar cursos, prioriza uno con proyectos prácticos que integren ese conjunto y pruebas automatizadas, porque es lo que reflejan estas ofertas.

**Ofertas citadas:** [2] Java Developer — Encora; [3] Desarrollador Java - Full Stack — BUILDING SOFTWARE; [4] Junior Java Developer — Encora; [7] Practicante de Desarrollo Java — BROTHER WORK; [8] Desarrollador Full Stack Java — Moventi

### AS-R18. «Me interesa la ciberseguridad»

- **Tipo:** buscar · **prompts:** decision@3, respuesta@1 · **US$ 0.00181** · 6.0 s · 5536 / 589 tokens
- **Búsqueda:** «puestos de ciberseguridad para conocer las competencias y requisitos solicitados en las ofertas laborales» · filtros {'categorias': ['Seguridad']} · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 22 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ ofertas recuperadas = 50 (mínimo 10)
- ✅ porcentajes escritos por el LLM = ninguno

> Si te interesa la ciberseguridad, las ofertas recuperadas muestran varios caminos profesionales: defensa, cumplimiento, operaciones de seguridad y pruebas ofensivas.
>
> - **Seguridad defensiva y cumplimiento:** ARSEC solicita formación o certificación en :blue-badge[Certificaciones de seguridad defensiva · 64 %], :blue-badge[ISO/IEC 27001 · 46 %], :blue-badge[NIST CSF · 30 %], protección de datos y :blue-badge[Firewall · 46 %]  :gray-badge[1] :gray-badge[4]. También valora análisis, resolución de problemas, comunicación y trabajo en equipo.
> - **Operaciones de seguridad:** Hitss busca conocimientos en :blue-badge[SOC · 46 %], :blue-badge[SIEM · 32 %], :blue-badge[Firewall · 46 %], :blue-badge[IDS / IPS · 12 %], :blue-badge[EDR / XDR · 24 %], SOAR y WAF, además de desarrollo de casos de uso y aplicación de OWASP  :gray-badge[6]. El puesto contempla una operación presencial con turnos rotativos.
> - **Análisis técnico:** INMATER combina :blue-badge[Escaneo de vulnerabilidades · 34 %], Nmap, :blue-badge[Gestión de identidades y accesos · 20 %], :blue-badge[Hardening · 20 %], :blue-badge[SIEM · 32 %], criptografía y seguridad en GCP  :gray-badge[8].
> - **Hacking ético y pentesting:** TIVIT solicita :blue-badge[Ethical Hacking · 24 %], :blue-badge[Pentesting · 10 %], :blue-badge[Escaneo de vulnerabilidades · 34 %] y certificaciones ofensivas deseables como OSCP, CEH, OSWE, GPEN o GWAPT  :gray-badge[3].
> - **Seguridad cloud y DevSecOps:** CSTI relaciona :blue-badge[Ethical Hacking · 24 %], :blue-badge[Pentesting · 10 %], :blue-badge[OWASP · 14 %], :blue-badge[ISO/IEC 27001 · 46 %], :blue-badge[AWS · 14 %], GCP, Azure, CI/CD y :blue-badge[Hardening · 20 %]  :gray-badge[7]. FRACTAL añade Python, Shell scripting, criptografía, gestión de secretos y AWS  :gray-badge[2].
>
> Para elegir un rumbo, fíjate en si prefieres monitorear y responder incidentes, evaluar vulnerabilidades, proteger servicios cloud o gestionar controles y cumplimiento.

**Ofertas citadas:** [1] JEFE DE CIBERSEGURIDAD — ARSEC PE; [2] Especialista de Ciberseguridad — FRACTAL SOLUCIONES IT; [3] Especialista de Ciberseguridad — TIVIT Perú; [4] Especialista en Ciberseguridad — ARSEC PE; [6] Especialista en Ciberseguridad — Hitss Perú; [7] Especialista de Ciberseguridad — CSTI Corp; [8] Analista de Ciberseguridad — INMATER

## Conversación E · Evidencia escasa y filtros

### AS-R19. «¿Qué ofertas piden Haskell y COBOL?»

- **Tipo:** buscar · **prompts:** decision@3, respuesta@1 · **US$ 0.00177** · 6.8 s · 4328 / 753 tokens
- **Búsqueda:** «ofertas de TI que pidan Haskell y COBOL» · filtros ninguno · 27 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 2 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ❌ relajada = False, suficiente = True, reformulada = None
- ✅ porcentajes escritos por el LLM = ninguno

> Ninguna de las ofertas relevantes mostradas exige explícitamente **Haskell y COBOL a la vez**. La búsqueda recuperó principalmente posiciones de **COBOL**, especialmente para entornos mainframe y proyectos bancarios:
>
> - **Cobol Developer Mid — IDS IT PERU**: solicita experiencia relacionada con DB2, Jenkins, gestión de incidentes y :blue-badge[Scrum · 41 %]; también valora comunicación efectiva y trabajo multidisciplinario  :gray-badge[1].
> - **Desarrollador COBOL — NTT DATA**: es una posición remota para todo el país y pide experiencia en programación COBOL, además de conocimientos de DB2 y Git  :gray-badge[2].
> - **Analista Programador COBOL — IQ Project**: requiere experiencia en IBM Mainframe, JCL, COBOL y DB2, junto con documentación técnica, pruebas unitarias y :blue-badge[Metodologías ágiles · 30 %]  :gray-badge[3].
> - **Analista Programador COBOL — IQ Project**: solicita COBOL, JCL, DB2, entornos Batch y CICS, manejo de archivos VSAM y sentencias SQL  :gray-badge[4].
> - **Desarrollador COBOL Mainframe — NTT DATA**: combina COBOL con DB2, SQL, análisis, liderazgo técnico y AWS  :gray-badge[5].
> - **Analista Programador COBOL - Medios de Pago — Unibanca**: está orientada al sector de medios de pago y menciona mejora continua, SLA, TDD y la Ley N.° 29733  :gray-badge[7].
> - **Desarrollador COBOL Mainframe — Indra Perú**: pide DB2, SQL Server, SQL, disponibilidad y documentación de soluciones  :gray-badge[8].
>
> En las ofertas y competencias visibles no aparece Haskell, por lo que no se puede identificar una vacante que combine ambos lenguajes.

**Ofertas citadas:** [1] Cobol Developer Mid — IDS IT PERU S.A.C.; [2] Desarrollador COBOL - Remoto / Todo el país — NTT DATA; [3] ANALISTA PROGRAMADOR COBOL (IBM MAINFRAME) — INTEGRATION & QUALITY PROJECT MANAGEMENT S.A.C. - IQ PROJECT S.A.C.; [4] Analista Programador COBOL — INTEGRATION & QUALITY PROJECT MANAGEMENT S.A.C. - IQ PROJECT S.A.C.; [5] Desarrollador Cobol Mainframe (Remoto) — NTT DATA; [7] Analista Programador COBOL - Medios de Pago — Unibanca; [8] DESARROLLADOR COBOL MAINFRAME — INDRA PERU

### AS-R20. «¿Qué ofertas exigen Python a nivel avanzado?»

- **Tipo:** buscar · **prompts:** decision@3, respuesta@1 · **US$ 0.00188** · 6.5 s · 5392 / 668 tokens
- **Búsqueda:** «ofertas de TI que exijan Python a nivel avanzado» · filtros {'competencias': ['Python'], 'niveles': ['avanzado']} · 47 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 18 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ filtro competencias = ['Python'] (debe incluir Python)
- ✅ filtro niveles = ['avanzado'] (debe incluir avanzado)
- ✅ porcentajes escritos por el LLM = ninguno

> Las ofertas que muestran una exigencia más clara de :blue-badge[Python · 100 %] avanzado son:
>
> - **Analista Senior de Inteligencia y Analítica Avanzado — Mibanco**: indica dominio indispensable de :blue-badge[Python · 100 %] para análisis, procesamiento de datos, automatización y modelamiento. También exige :blue-badge[SQL · 62 %], :blue-badge[Machine Learning · 28 %] y experiencia con evaluación y validación de modelos  :gray-badge[3].
> - **IA Engineer Senior — Bluetab Solutions**: corresponde a un perfil senior de inteligencia artificial y solicita :blue-badge[Python · 100 %], :blue-badge[Machine Learning · 28 %], PySpark, :blue-badge[Azure · 38 %] y :blue-badge[Modelos de lenguaje · 26 %]  :gray-badge[2].
> - **Analista desarrollador SIGE - Semi senior — METASIL SAC**: pide dominio de :blue-badge[Python · 100 %], :blue-badge[SQL · 62 %], JavaScript y :blue-badge[Git · 30 %], además de experiencia en desarrollo de sistemas de gestión y servidores Linux  :gray-badge[4].
> - **Analista Programador en Oddo y Python — Fiberlux**: busca un perfil semi senior con experiencia sólida en :blue-badge[Python · 100 %] para desarrollar, migrar e integrar módulos de Odoo. También incluye :blue-badge[APIs REST · 21 %], PostgreSQL, :blue-badge[Git · 30 %], Linux y Docker  :gray-badge[8].
> - **Backend Semi Senior — CSTI Corp**: requiere experiencia en desarrollo backend y trabaja con :blue-badge[Python · 100 %], :blue-badge[APIs REST · 21 %], AWS, PostgreSQL, MySQL y :blue-badge[Git · 30 %]  :gray-badge[5].
> - **Analista Programador Web Senior — Confidencial**: considera :blue-badge[Python · 100 %] para automatización, RPA y scraping; esta parte aparece como valorada, no como requisito, dentro de un perfil web senior  :gray-badge[6].
>
> La evidencia más directa de nivel avanzado está en Mibanco, Bluetab, METASIL y Fiberlux, por el uso de “dominio”, la responsabilidad senior o la experiencia sólida descrita.

**Ofertas citadas:** [2] IA Engineer Senior — Bluetab Solutions; [3] Analista Senior de Inteligencia y Analítica Avanzado — Mibanco; [4] Analista desarrollador SIGE - Semi senior — METASIL SAC; [5] Backend Semi Senior — CSTI Corp; [6] ANALISTA PROGRAMADOR WEB SENIOR — Confidencial; [8] Analista Programador en Oddo y Python — Fiberlux

## Conversación F · Modo sin LLM

### AS-R21. «¿Qué piden para desarrollador frontend?»

- **Tipo:** buscar · **prompts:** ninguno · **US$ 0.00000** · 0.3 s · 0 / 0 tokens
- **Búsqueda:** «¿Qué piden para desarrollador frontend?» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 6 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ tokens = 0 (se espera 0)
- ✅ respuesta por plantilla
- ✅ ofertas recuperadas = 50 (mínimo 10)
- ✅ porcentajes escritos por el LLM = ninguno

> Encontré **50 ofertas** relacionadas con «¿Qué piden para desarrollador frontend?».
>
> Lo que más se repite en ellas: :blue-badge[React · 58 %], :blue-badge[Git · 56 %], :blue-badge[JavaScript · 52 %], :blue-badge[TypeScript · 50 %], :blue-badge[APIs REST · 46 %], :blue-badge[Angular · 46 %].
>
> Abajo tienes las más relevantes. _(Modo sin LLM: falta la clave del modelo.)_
