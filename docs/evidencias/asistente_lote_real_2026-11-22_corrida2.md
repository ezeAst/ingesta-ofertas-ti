# Lote real del asistente (R 3.4) · 2026-11-22 17:10

Modelo `gpt-5.6-luna` · base real con 3.528 ofertas · usuario `lote_pruebas`. Generado por `python -m ingesta.asistente.lote_real`.

## Resumen

| Dato | Valor |
|---|---|
| Casos ejecutados | 21 |
| Casos aprobados por los chequeos | 20 |
| Turnos que llamaron al LLM | 18 |
| Tokens | 76.615 de entrada · 7.968 de salida |
| Costo total | US$ 0.0249 |
| Costo medio por pregunta de búsqueda o brecha | US$ 0.00181 |
| Tiempo de respuesta en búsqueda o brecha | 6.4 s en promedio, 7.6 s como máximo |

| Caso | HU | Pregunta | Tipo | Llamadas | US$ | s | Resultado |
|---|---|---|---|---|---|---|---|
| AS-R01 | HU-02, 04, 05 | ¿Qué piden para desarrollador backend con Java? | buscar | 2 | 0.00164 | 6.5 | Aprobado |
| AS-R02 | HU-06 | ¿De dónde sale esto? | fuentes | 0 | 0.00000 | 0.0 | Aprobado |
| AS-R03 | HU-08 | ¿Y para junior? | buscar | 2 | 0.00185 | 7.0 | Aprobado |
| AS-R04 | HU-07 | Háblame de la oferta 1 | oferta | 1 | 0.00065 | 3.1 | Aprobado |
| AS-R05 | HU-07 | Cuéntame más de la oferta 2 | oferta | 2 | 0.00129 | 3.6 | Aprobado |
| AS-R06 | HU-06 | ¿De dónde sacaste esa información? | fuentes | 1 | 0.00073 | 1.0 | Aprobado |
| AS-R07 | HU-03 | ¿En qué puestos piden Kubernetes? | buscar | 2 | 0.00163 | 5.9 | Aprobado |
| AS-R08 | HU-03 | Me gusta automatizar despliegues de software, ¿qué roles hay para eso? | buscar | 2 | 0.00177 | 5.4 | Aprobado |
| AS-R09 | HU-08 | ¿Y solo las que piden Docker y AWS? | buscar | 2 | 0.00205 | 6.9 | Aprobado |
| AS-R10 | HU-02 | ¿Qué piden para analista de datos? | buscar | 2 | 0.00185 | 7.6 | Aprobado |
| AS-R11 | HU-09 | ¿Qué me falta? | directa | 0 | 0.00000 | 0.0 | Aprobado |
| AS-R12 | HU-09 | Sé Excel y SQL | brecha | 2 | 0.00188 | 6.5 | Aprobado |
| AS-R13 | HU-09 | Sé Python y SQL, ¿qué me falta para ingeniero de datos? | buscar | 2 | 0.00196 | 6.3 | **Fallido** |
| AS-R14 | HU-13 | Hola | directa | 1 | 0.00057 | 1.4 | Aprobado |
| AS-R15 | HU-13 | Busco trabajo de cocinero | directa | 1 | 0.00059 | 1.1 | Aprobado |
| AS-R16 | HU-16 | ¿Qué estudio? | directa | 1 | 0.00058 | 1.1 | Aprobado |
| AS-R17 | HU-13 | ¿Qué curso me recomiendas para aprender Java? | directa | 1 | 0.00059 | 1.1 | Aprobado |
| AS-R18 | HU-16 | Me interesa la ciberseguridad | buscar | 2 | 0.00180 | 6.6 | Aprobado |
| AS-R19 | HU-12 | ¿Qué ofertas exigen Kubernetes y Excel avanzado? | buscar | 2 | 0.00153 | 5.4 | Aprobado |
| AS-R20 | HU-08 | ¿Qué ofertas exigen Python a nivel avanzado? | buscar | 2 | 0.00190 | 6.8 | Aprobado |
| AS-R21 | HU-02, 05 | ¿Qué piden para desarrollador frontend? | buscar | 0 | 0.00000 | 0.2 | Aprobado |

Reapertura de cada conversación desde MongoDB (HU-11): A igual, B igual, C igual, D igual, E igual, F igual

## Conversación A · Explorar un rol

### AS-R01. «¿Qué piden para desarrollador backend con Java?»

- **Tipo:** buscar · **prompts:** decision@4, respuesta@1 · **US$ 0.00164** · 6.5 s · 4491 / 621 tokens
- **Búsqueda:** «desarrollador backend Java» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 14 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ llamadas al LLM = 2 (se espera 2)
- ✅ ofertas recuperadas = 50 (mínimo 10)
- ✅ citas válidas = [1, 2, 3, 5, 6, 7, 8]
- ✅ palabras = 193 (rango 120–300)
- ✅ porcentajes escritos por el LLM = ninguno

> Para desarrollador backend con Java, las ofertas recuperadas piden principalmente experiencia práctica construyendo servicios backend escalables y conectados con otros sistemas. Los requisitos más repetidos en esta búsqueda son:
>
> - Dominio de :blue-badge[Java · 82 %] y experiencia con :blue-badge[Spring Boot · 62 %] para desarrollar aplicaciones y servicios backend  :gray-badge[1] :gray-badge[2] :gray-badge[3].
> - Diseño e implementación de :blue-badge[Microservicios · 64 %] y :blue-badge[APIs REST · 62 %], especialmente en proyectos de modernización e integración de sistemas  :gray-badge[2] :gray-badge[5] :gray-badge[7].
> - Manejo de :blue-badge[Bases de datos relacionales · 38 %] y, en varios casos, bases NoSQL. Se mencionan Oracle, MySQL, PostgreSQL, MongoDB y Cosmos DB  :gray-badge[1] :gray-badge[3] :gray-badge[5].
> - Conocimientos de nube, principalmente :blue-badge[Azure · 42 %]; también aparecen :blue-badge[AWS · 28 %] y tecnologías de contenedores como :blue-badge[Docker · 40 %] y :blue-badge[Kubernetes · 34 %]  :gray-badge[1] :gray-badge[2] :gray-badge[8].
> - Buenas prácticas de desarrollo, como :blue-badge[SOLID · 30 %], patrones de diseño, arquitectura limpia y programación orientada a objetos  :gray-badge[2] :gray-badge[7] :gray-badge[8].
> - Calidad y entrega de software mediante :blue-badge[Pruebas unitarias · 36 %], integración continua, :blue-badge[CI/CD · 36 %], JUnit o Mockito  :gray-badge[5] :gray-badge[7] :gray-badge[8].
> - Trabajo con metodologías ágiles, especialmente :blue-badge[Scrum · 32 %], además de coordinación con equipos técnicos y de negocio  :gray-badge[1] :gray-badge[5] :gray-badge[8].
>
> El nivel de experiencia cambia según la vacante: hay posiciones junior que solicitan fundamentos de :blue-badge[Java · 82 %] y disponibilidad presencial  :gray-badge[6], mientras que otras requieren experiencia consolidada en backend, microservicios y sectores regulados como banca o farmacéutica  :gray-badge[2] :gray-badge[3] :gray-badge[8].

**Ofertas citadas:** [1] Desarrollador Backend Java — INDRA PERU; [2] Backend Java Developer / hibrido — NTT DATA; [3] Desarrollador Backend Java — EXPERIS PERÚ; [5] Java Backend Developer | Remoto | Sector Financiero — Confidencial; [6] Desarrollador backend Java (Junior) — FRACTAL SOLUCIONES IT; [7] Desarrollador Backend Java / PHP — IBR PERU S.A.; [8] Java Backend Developer (Sector Banca) — Entelgy

### AS-R02. «¿De dónde sale esto?»

- **Tipo:** fuentes · **prompts:** ninguno · **US$ 0.00000** · 0.0 s · 0 / 0 tokens
- **Búsqueda:** «desarrollador backend Java» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = fuentes (se espera fuentes)
- ✅ tokens = 0 (se espera 0)
- ✅ porcentajes escritos por el LLM = ninguno

> Me basé en ofertas laborales reales. Para «desarrollador backend Java» recuperé **50 ofertas**: los porcentajes salen de contar sus competencias, y estas son las 8 más relevantes, que son las que leí para responder.

**Ofertas citadas:** [1] Desarrollador Backend Java — INDRA PERU; [2] Backend Java Developer / hibrido — NTT DATA; [3] Desarrollador Backend Java — EXPERIS PERÚ; [4] Backend Java Developer / Remoto — NTT DATA; [5] Java Backend Developer | Remoto | Sector Financiero — Confidencial; [6] Desarrollador backend Java (Junior) — FRACTAL SOLUCIONES IT; [7] Desarrollador Backend Java / PHP — IBR PERU S.A.; [8] Java Backend Developer (Sector Banca) — Entelgy

### AS-R03. «¿Y para junior?»

- **Tipo:** buscar · **prompts:** decision@4, respuesta@1 · **US$ 0.00185** · 7.0 s · 5410 / 636 tokens
- **Búsqueda:** «desarrollador backend Java junior» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 7 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ llamadas al LLM = 2 (se espera 2)
- ✅ consulta = «desarrollador backend java junior» (debe contener junior)
- ✅ porcentajes escritos por el LLM = ninguno

> Para un perfil junior, las ofertas recuperadas piden fundamentos sólidos de programación y disposición para participar en proyectos backend, aunque los requisitos varían según la empresa.
>
> - Conocimientos de :blue-badge[Java · 84 %] para desarrollar y mantener servicios, componentes backend y APIs  :gray-badge[1] :gray-badge[2].
> - Manejo de :blue-badge[APIs REST · 58 %] y comprensión de integraciones entre sistemas. En algunas posiciones también se trabaja con arquitecturas basadas en eventos y soluciones de data lake  :gray-badge[1] :gray-badge[3].
> - Conocimientos de bases de datos relacionales y SQL  :gray-badge[3].
> - Prácticas de calidad, como :blue-badge[Pruebas unitarias · 40 %], además de control de versiones con :blue-badge[Git · 42 %] en una oferta junior orientada a AWS  :gray-badge[4].
> - Familiaridad con servicios cloud, especialmente :blue-badge[AWS · 24 %], aparece en una vacante de backend Java junior y en otra de backend junior con Node.js  :gray-badge[2] :gray-badge[4].
> - Capacidad de análisis, resolución de problemas, comunicación y trabajo bajo metodologías ágiles también aparecen entre las competencias solicitadas  :gray-badge[3] :gray-badge[4].
> - Formación en Ingeniería de Sistemas, Informática o carreras afines; una oferta valora además el desempeño académico  :gray-badge[3].
>
> La experiencia solicitada puede comenzar desde un nivel inicial: MÉTRICA Perú menciona experiencia previa en desarrollo de software, principalmente backend  :gray-badge[3]. También debes revisar la modalidad, porque la posición de FRACTAL SOLUCIONES IT se plantea como presencial en Magdalena del Mar  :gray-badge[2]. Las menciones a :blue-badge[Spring Boot · 60 %], :blue-badge[Microservicios · 62 %] y otras tecnologías corresponden al conjunto de ofertas recuperadas, pero varias de las vacantes específicamente junior no las detallan.

**Ofertas citadas:** [1] Desarrollador Backend Junior — Software Enterprise Services; [2] Desarrollador backend Java (Junior) — FRACTAL SOLUCIONES IT; [3] Programador Backend Junior — METRICA PERU; [4] Desarrollador Backend Junior - AWS — INDRA PERU

### AS-R04. «Háblame de la oferta 1»

- **Tipo:** oferta · **prompts:** oferta@1 · **US$ 0.00065** · 3.1 s · 1289 / 329 tokens
- **Búsqueda:** «desarrollador backend Java junior» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 7 (fuera del conteo: ninguna)
- ✅ tipo = oferta (se espera oferta)
- ✅ oferta = 1 (se espera 1)
- ✅ llamadas al LLM = 1 (se espera 1)
- ✅ porcentajes escritos por el LLM = ninguno

> La oferta  :gray-badge[1] es para un puesto de **Desarrollador Backend Junior**. El trabajo consiste en desarrollar y mantener servicios, componentes backend y APIs, siguiendo los estándares de diseño y codificación del equipo.
>
> Las principales responsabilidades son:
>
> - Participar en soluciones con :blue-badge[Event Driven Architecture · 10 %], incluyendo la publicación, consumo y procesamiento de eventos.
> - Construir y mantener integraciones entre servicios, aplicaciones y fuentes de datos mediante :blue-badge[Integración de sistemas · 14 %].
> - Contribuir a soluciones de :blue-badge[Data Lake · 2 %], realizando tareas de ingesta, transformación, validación y exposición de datos.
> - Aplicar controles de seguridad, gestionar errores y registrar la actividad de los sistemas.
> - Considerar el rendimiento, la escalabilidad y la resiliencia de las soluciones.
> - Trabajar con acompañamiento y participar en procesos de :blue-badge[Code review · 10 %], por lo que también se requiere :yellow-badge[Atención al detalle · 4 %].
>
> La tecnología principal indicada es :blue-badge[Node.js · 8 %]. :blue-badge[Java · 84 %] aparece como conocimiento opcional, no como requisito obligatorio. Por el nivel junior, la oferta contempla acompañamiento durante el desarrollo y la revisión del código. También se espera que sigas los estándares técnicos definidos por el equipo.

**Ofertas citadas:** [1] Desarrollador Backend Junior — Software Enterprise Services

### AS-R05. «Cuéntame más de la oferta 2»

- **Tipo:** oferta · **prompts:** decision@4, oferta@1 · **US$ 0.00129** · 3.6 s · 4555 / 317 tokens
- **Búsqueda:** «desarrollador backend Java junior» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 3 (fuera del conteo: ninguna)
- ✅ tipo = oferta (se espera oferta)
- ✅ oferta = 2 (se espera 2)
- ✅ llamadas al LLM = 2 (se espera 2)
- ✅ porcentajes escritos por el LLM = ninguno

> La oferta  :gray-badge[2] corresponde a un puesto de **Desarrollador backend Java (Junior)** en **Fractal Soluciones TI**, empresa peruana de consultoría en gestión de tecnología de la información. Trabajarías para uno de sus clientes bajo una modalidad **presencial en Magdalena del Mar, Lima**.
>
> El perfil solicita:
>
> - Ser egresado(a) de Ingeniería de Sistemas, Software, Computación, Informática o carreras afines.
> - Contar con al menos **1 año de experiencia** como Asistente de Sistemas, Analista Programador o Programador.
> - Tener experiencia en desarrollo backend con :blue-badge[Java · 84 %].
> - Manejar bases de datos.
> - Conocer :blue-badge[Programación funcional · 10 %].
> - Tener interés o conocimientos relacionados con :blue-badge[AWS · 24 %]; la empresa indica que ofrece capacitación en esta tecnología.
>
> La publicación no detalla funciones específicas, como desarrollo de APIs, microservicios o mantenimiento de aplicaciones, así que conviene interpretar el puesto principalmente como una posición junior orientada al desarrollo backend con Java y al trabajo con bases de datos.
>
> Entre los beneficios mencionados están la **capacitación en AWS**, descuentos corporativos y actividades de bienestar. La oferta fue publicada el 25 de septiembre de 2026 en Bumeran.

**Ofertas citadas:** [2] Desarrollador backend Java (Junior) — FRACTAL SOLUCIONES IT

### AS-R06. «¿De dónde sacaste esa información?»

- **Tipo:** fuentes · **prompts:** decision@4 · **US$ 0.00073** · 1.0 s · 3577 / 15 tokens
- **Búsqueda:** «desarrollador backend Java junior» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = fuentes (se espera fuentes)
- ✅ llamadas al LLM = 1 (se espera 1)
- ✅ porcentajes escritos por el LLM = ninguno

> Me basé en ofertas laborales reales. Para «desarrollador backend Java junior» recuperé **50 ofertas**: los porcentajes salen de contar sus competencias, y estas son las 8 más relevantes, que son las que leí para responder.

**Ofertas citadas:** [1] Desarrollador Backend Junior — Software Enterprise Services; [2] Desarrollador backend Java (Junior) — FRACTAL SOLUCIONES IT; [3] Programador Backend Junior — METRICA PERU; [4] Desarrollador Backend Junior - AWS — INDRA PERU; [5] Backend Java Developer / hibrido — NTT DATA; [6] Desarrollador Backend Java — INDRA PERU; [7] Desarrollador Backend Java — EXPERIS PERÚ; [8] Desarrollador Backend Senior (Java) — Confidencial

## Conversación B · Habilidades y funciones

### AS-R07. «¿En qué puestos piden Kubernetes?»

- **Tipo:** buscar · **prompts:** decision@4, respuesta@1 · **US$ 0.00163** · 5.9 s · 4545 / 601 tokens
- **Búsqueda:** «puestos de TI que requieren Kubernetes» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 8 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ ofertas recuperadas = 50 (mínimo 10)
- ✅ Kubernetes en el conteo: 52 %
- ✅ porcentajes escritos por el LLM = ninguno

> :blue-badge[Kubernetes · 52 %] aparece en puestos de desarrollo, infraestructura, arquitectura cloud, plataformas, QA y soporte operativo. En las ofertas recuperadas se observa en estos perfiles:
>
> - **Desarrollo backend:** el puesto de Backend Developer Java en INDRA PERU combina :blue-badge[Kubernetes · 52 %] con Java, Spring Boot, APIs, Docker, integración de sistemas y bases de datos relacionales  :gray-badge[2].
> - **Infraestructura y monitoreo cloud:** Topstrategic busca un Analista de Infraestructura TI para administrar y monitorear servicios en GCP, Azure y AWS, junto con :blue-badge[Kubernetes · 52 %], Docker, networking cloud y gestión de identidades  :gray-badge[3].
> - **Especialización cloud:** el perfil de Especialista Cloud semi senior solicita :blue-badge[Kubernetes · 52 %], Azure, AWS, scripting con Bash, PowerShell o Python, gestión de identidades, plataformas de ticketing e Infraestructura como Código  :gray-badge[5].
> - **Arquitectura de plataformas:** Cloud Platform Expert en INDRA PERU está orientado a diseñar arquitecturas cloud y plataformas de contenedores, con :blue-badge[Kubernetes · 52 %], AKS, OpenShift, GitOps, microservicios e Infraestructura como Código  :gray-badge[6].
> - **Platform Engineering y DevOps:** Platform Engineer Backstage requiere :blue-badge[Kubernetes · 52 %], Docker, CI/CD, GitHub Actions, Terraform, TypeScript, React y Node.js  :gray-badge[7].
> - **QA Automation:** también se pide en automatización de pruebas, junto con AWS, Azure, Python, JavaScript, SQL y gestión de incidentes  :gray-badge[8].
> - **Integración y operación crítica:** el Analista Senior de Plataformas de Integración trabaja con :blue-badge[Kubernetes · 52 %], OpenShift, AWS, Azure, Linux, APIs REST y mensajería asíncrona  :gray-badge[1].
>
> En este conjunto, :blue-badge[Kubernetes · 52 %] se relaciona principalmente con cloud, contenedores, automatización y operación de plataformas.

**Ofertas citadas:** [1] Analista Senior de Plataformas de Integración de TI — Mibanco; [2] Backend Developer Java | Azure & Kubernetes — INDRA PERU; [3] Analista Infraestructura TI Gestión y Monitoreo Servicios Cloud - GCP Kubernetes Azure Aws — Topstrategic  S.A.C.; [5] Especialista Cloud - semi senior — Synopsis S.A; [6] Cloud Platform Expert | Azure | Kubernetes | AKS — INDRA PERU; [7] Platform Engineer Backstage — INDRA PERU; [8] QA Automation Engineer | AWS | Azure | Kubernetes — INDRA PERU

### AS-R08. «Me gusta automatizar despliegues de software, ¿qué roles hay para eso?»

- **Tipo:** buscar · **prompts:** decision@4, respuesta@1 · **US$ 0.00177** · 5.4 s · 5385 / 577 tokens
- **Búsqueda:** «roles de TI para automatizar despliegues de software» · filtros ninguno · 17 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ ofertas recuperadas = 17 (mínimo 1)
- ✅ citas válidas = [2, 3, 5, 6, 7, 8]
- ✅ porcentajes escritos por el LLM = ninguno

> Si te gusta automatizar despliegues de software, en las ofertas recuperadas hay varios roles relacionados con integración, plataformas, nube y automatización de procesos:
>
> - **Analista de Despliegue de Aplicaciones:** es el encaje más directo. Pide trabajar con herramientas de CI/CD como Jenkins, GitLab CI, Nexus y SonarQube, además de OpenShift, Linux, Shell scripting, SQL y soporte posterior a la implantación  :gray-badge[3].
> - **Ingeniero MLOps Senior:** orientado a desplegar soluciones de machine learning en entornos productivos y automatizar pipelines con Airflow, SageMaker Pipelines o Step Functions. También combina AWS, Azure, GCP, Docker, Kubernetes e Infraestructura como Código  :gray-badge[5].
> - **Administrador de Plataforma TI:** administra servidores Windows y Linux, tanto locales como en la nube; monitorea la infraestructura, gestiona respaldos, atiende incidentes e implementa mejoras y actualizaciones  :gray-badge[7].
> - **Soporte TI con perfil Developer/Cloud:** mezcla atención de incidentes con desarrollo y operación de servicios cloud. Incluye Java, Python, microservicios, virtualización, observabilidad, AWS, Azure y GCP  :gray-badge[8].
> - **Analista Funcional TI de automatización:** se enfoca en automatizar reportes y mejorar procesos usando Oracle, SQL, Power BI, ERP, CRM y Python  :gray-badge[2].
> - **Analista de Automatización e Inteligencia Comercial:** trabaja con Power Automate, APIs REST/JSON, Python, Azure y herramientas de inteligencia artificial generativa  :gray-badge[6].
>
> Para despliegues técnicos, destacan especialmente el análisis de despliegue, MLOps y administración de plataformas.

**Ofertas citadas:** [2] Analista Funcional TI automatización Manejo Oracle, PL/SQL, Power BI, ERP, CRM — Confidencial; [3] Analista de Despliegue de Aplicaciones — Hitss Perú; [5] 424 Ingeniero MLOps Senior — INFORMATICA DELTA S.A.C.; [6] Analista de Automatización e Inteligencia Comercial - Temporal — AUTOMOTORES GILDEMEISTER PERU S.A.; [7] Administrador de Plataforma TI — Grupo Fler Sac; [8] Soporte TI (Perfil Developer / Cloud) — ST Computación SA

### AS-R09. «¿Y solo las que piden Docker y AWS?»

- **Tipo:** buscar · **prompts:** decision@4, respuesta@1 · **US$ 0.00205** · 6.9 s · 6096 / 691 tokens
- **Búsqueda:** «roles de TI para automatizar despliegues de software que piden Docker y AWS» · filtros {'competencias': ['Docker', 'AWS']} · 27 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 21 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ filtro competencias = ['Docker', 'AWS'] (debe incluir Docker, AWS)
- ✅ porcentajes escritos por el LLM = ninguno

> Sí. Al filtrar por ofertas que piden simultáneamente :blue-badge[Docker · 100 %] y :blue-badge[AWS · 100 %], aparecen estos roles:
>
> - **Especialista DevOps:** es el perfil más directamente relacionado con automatizar despliegues. La oferta de FRACTAL SOLUCIONES IT solicita Infraestructura como Código, :blue-badge[CI/CD · 59 %], DevSecOps, Bitbucket, Shell scripting y Python, además de :blue-badge[Docker · 100 %] y :blue-badge[AWS · 100 %]  :gray-badge[5].
> - **Especialista DevOps:** INFORMATICA DELTA combina :blue-badge[AWS · 100 %] y :blue-badge[Docker · 100 %] con Terraform, Platform Engineering, :blue-badge[CI/CD · 59 %], Bitbucket, seguridad cloud, observabilidad y automatizaciones con Bash y Python  :gray-badge[8].
> - **Jefe de Desarrollo TI:** GRUPO EFE pide gestionar releases, despliegues productivos y arquitecturas cloud con :blue-badge[AWS · 100 %], contenedores :blue-badge[Docker · 100 %], Kubernetes y :blue-badge[CI/CD · 59 %]. Es una posición de liderazgo técnico  :gray-badge[4].
> - **Analista Senior de Plataformas de Integración de TI:** Mibanco requiere administrar plataformas críticas con microservicios, :blue-badge[AWS · 100 %], Linux, Kubernetes, OpenShift, APIs REST, Kafka y :blue-badge[Docker · 100 %]  :gray-badge[3].
> - **Analista Senior de Soporte Técnico:** el rol combina administración y optimización de infraestructura Linux, :blue-badge[AWS · 100 %], Azure, servicios de integración y automatización, :blue-badge[Docker · 100 %] y observabilidad  :gray-badge[2].
> - **Especialista de Aplicaciones (AWS):** trabaja con microservicios, Kubernetes, gestión de identidades, DynamoDB, RDS, Kafka, :blue-badge[Docker · 100 %], Go y Python  :gray-badge[7].
> - **Analista de Infraestructura TI:** enfocado en gestión y monitoreo de servicios cloud con GCP, Kubernetes, Azure, :blue-badge[Docker · 100 %] y :blue-badge[AWS · 100 %]  :gray-badge[6].
> - **Especialista en Inteligencia Artificial:** incorpora despliegue de soluciones de IA con :blue-badge[Docker · 100 %], Kubernetes, APIs REST y prácticas de :blue-badge[CI/CD · 59 %] en entornos :blue-badge[AWS · 100 %] y Azure  :gray-badge[1].

**Ofertas citadas:** [1] Especialista en Inteligencia Artificial (AI) — G&S GESTION Y SISTEMAS SAC; [2] Analista Senior de Soporte Técnico — CL SELECTION/DIVISION IT; [3] Analista Senior de Plataformas de Integración de TI — Mibanco; [4] Jefe de Desarrollo TI - Efectibank — GRUPO EFE; [5] Especialista DevOps (AWS y Terraform) — FRACTAL SOLUCIONES IT; [6] Analista Infraestructura TI Gestión y Monitoreo Servicios Cloud - GCP Kubernetes Azure Aws — Topstrategic  S.A.C.; [7] Especialista de Aplicaciones (AWS) — FRACTAL SOLUCIONES IT; [8] Especialista DevOps — INFORMATICA DELTA S.A.C.

## Conversación C · Brecha

### AS-R10. «¿Qué piden para analista de datos?»

- **Tipo:** buscar · **prompts:** decision@4, respuesta@1 · **US$ 0.00185** · 7.6 s · 4419 / 808 tokens
- **Búsqueda:** «Analista de datos» · filtros {'categorias': ['Analítica, Visualización y Procesamiento de datos']} · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 13 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ ofertas recuperadas = 50 (mínimo 10)
- ✅ porcentajes escritos por el LLM = ninguno

> Para analista de datos, las ofertas recuperadas piden principalmente una combinación de manejo técnico de información, visualización y comprensión del negocio:
>
> - **Visualización y reportes:** destaca :blue-badge[Power BI · 82 %] para construir dashboards interactivos, reportes operativos y presentaciones ejecutivas  :gray-badge[1]. También se solicita :blue-badge[Automatización de reportes · 20 %] para reducir procesos manuales  :gray-badge[7].
> - **Consulta y procesamiento:** aparecen :blue-badge[SQL · 66 %], :blue-badge[Python · 54 %] y :blue-badge[ETL / ELT · 16 %] para extraer, transformar y preparar datasets  :gray-badge[6]. Algunas posiciones requieren consultas complejas, procedimientos almacenados y manipulación de datos  :gray-badge[7].
> - **Análisis orientado al negocio:** se valora :blue-badge[Análisis de datos · 58 %], :blue-badge[Business Intelligence · 52 %], :yellow-badge[Capacidad de análisis · 42 %] y la definición de :blue-badge[KPIs · 32 %] para convertir requerimientos en métricas, insights y recomendaciones  :gray-badge[4].
> - **Calidad y precisión:** varias ofertas consideran :blue-badge[Calidad de datos · 20 %], validación de información, documentación de transformaciones y :yellow-badge[Atención al detalle · 22 %]  :gray-badge[1] :gray-badge[6].
> - **Herramientas complementarias:** según el puesto, pueden pedir :blue-badge[Excel avanzado · 30 %], :blue-badge[Microsoft Office · 44 %], Azure, AWS, Databricks, bases de datos relacionales y no relacionales, o tecnologías como PySpark y MySQL  :gray-badge[2] :gray-badge[3] :gray-badge[7].
> - **Contexto sectorial:** algunas posiciones incorporan SAP, regulación financiera peruana, Ley N.° 29733, auditoría o soporte a usuarios  :gray-badge[5] :gray-badge[6] :gray-badge[8].
>
> En conjunto, estas ofertas buscan perfiles capaces de preparar datos, automatizar procesos, comunicar hallazgos y traducir necesidades del negocio en soluciones analíticas.

**Ofertas citadas:** [1] Analista de datos — R&E INNOVA SAC; [2] Analista de Datos — Confidencial; [3] Analista de Datos — FRACTAL SOLUCIONES IT; [4] Analista de Datos — Confidencial; [5] Analista de Data Analytics — Confidencial; [6] Analista de datos — Vooxell; [7] Analista de Datos — Eureka Empresarial SAC; [8] Analista de Datos — TRUPAL S.A.

### AS-R11. «¿Qué me falta?»

- **Tipo:** directa · **prompts:** ninguno · **US$ 0.00000** · 0.0 s · 0 / 0 tokens
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = directa (se espera directa)
- ✅ tokens = 0 (se espera 0)
- ✅ porcentajes escritos por el LLM = ninguno

> Cuéntame qué competencias ya manejas (por ejemplo, «sé Java, SQL y Git») y las comparo con lo que piden las ofertas de «Analista de datos».

### AS-R12. «Sé Excel y SQL»

- **Tipo:** brecha · **prompts:** decision@4, brecha@1 · **US$ 0.00188** · 6.5 s · 5396 / 670 tokens
- **Búsqueda:** «Analista de datos» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 19 (fuera del conteo: ninguna)
- ✅ tipo = brecha (se espera brecha)
- ✅ conocidas = ['Excel avanzado', 'SQL']; ya lo tiene = ['SQL', 'Excel avanzado']; ninguna conocida figura como faltante: sí
- ✅ porcentajes escritos por el LLM = ninguno

> Ya tienes a favor :green-badge[Excel avanzado · 30 %] y :green-badge[SQL · 60 %], competencias que sí aparecen en las ofertas para analista de datos. :green-badge[SQL · 60 %] se usa para consultar y extraer información, mientras que :green-badge[Excel avanzado · 30 %] apoya el análisis y manejo de reportes  :gray-badge[2] :gray-badge[5] :gray-badge[7].
>
> Lo que piden las ofertas y no mencionaste incluye:
>
> - :orange-badge[Power BI · 80 %]: creación y mantenimiento de dashboards interactivos y reportes operativos o gerenciales  :gray-badge[2] :gray-badge[6].
> - :orange-badge[Python · 60 %]: manipulación de datos y preparación de datasets para análisis  :gray-badge[5] :gray-badge[6] :gray-badge[7].
> - :orange-badge[Análisis de datos · 56 %] y :orange-badge[Capacidad de análisis · 40 %]: interpretación de patrones, generación de insights y elaboración de recomendaciones para decisiones del negocio  :gray-badge[4] :gray-badge[6].
> - :orange-badge[Business Intelligence · 52 %]: conversión de necesidades del negocio en métricas, indicadores y soluciones analíticas  :gray-badge[2] :gray-badge[4] :gray-badge[8].
> - :orange-badge[Microsoft Office · 44 %]: aparece como parte del conjunto de herramientas solicitado en ciertos puestos  :gray-badge[2] :gray-badge[5].
> - :orange-badge[KPIs · 34 %]: definición y seguimiento de indicadores para medir resultados  :gray-badge[4].
> - :orange-badge[Mejora continua · 30 %]: optimización de procesos y operaciones de análisis  :gray-badge[1] :gray-badge[2].
> - :orange-badge[Atención al detalle · 20 %] y :orange-badge[Calidad de datos · 16 %]: validación, consistencia y precisión de la información  :gray-badge[2] :gray-badge[4] :gray-badge[6].
> - :orange-badge[Automatización de reportes · 20 %]: reducción de tareas manuales mediante procesos automatizados  :gray-badge[7].
> - :orange-badge[Presentaciones ejecutivas · 22 %]: comunicación clara de resultados para la toma de decisiones  :gray-badge[2] :gray-badge[6].
> - :orange-badge[Azure · 24 %] y :orange-badge[AWS · 16 %]: uso de servicios de nube en proyectos de datos  :gray-badge[1] :gray-badge[3] :gray-badge[7].
> - :orange-badge[Disponibilidad · 28 %]: asegurar que la información esté disponible para su aprovechamiento estratégico  :gray-badge[5].

**Ofertas citadas:** [1] Analista de Datos — Confidencial; [2] Analista de datos — R&E INNOVA SAC; [3] Analista de Datos — FRACTAL SOLUCIONES IT; [4] Analista de Datos — Confidencial; [5] Analista de Data Analytics — Confidencial; [6] Analista de datos — Vooxell; [7] Analista de Datos — Eureka Empresarial SAC; [8] Analista de Datos — TRUPAL S.A.

### AS-R13. «Sé Python y SQL, ¿qué me falta para ingeniero de datos?»

- **Tipo:** buscar · **prompts:** decision@4, respuesta@1 · **US$ 0.00196** · 6.3 s · 6145 / 612 tokens
- **Búsqueda:** «Ingeniero de datos con Python y SQL» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 15 (fuera del conteo: ninguna)
- ❌ tipo = buscar (se espera brecha)
- ❌ conocidas = []; ya lo tiene = []; ninguna conocida figura como faltante: sí
- ✅ porcentajes escritos por el LLM = ninguno

> Para postular a ingeniero de datos, ya cubres una base importante con :blue-badge[Python · 80 %] y :blue-badge[SQL · 80 %], competencias indispensables en varias ofertas  :gray-badge[1] :gray-badge[2] :gray-badge[3]. Lo que principalmente te falta es:
>
> - **Construcción de pipelines:** :blue-badge[ETL / ELT · 38 %], desarrollo de procesos batch o streaming y manejo de herramientas como Airflow, Azure Data Factory o DBT  :gray-badge[2] :gray-badge[3] :gray-badge[7].
> - **Procesamiento distribuido:** :blue-badge[PySpark · 36 %] y Apache Spark para transformar grandes volúmenes de datos  :gray-badge[3] :gray-badge[4] :gray-badge[7].
> - **Arquitectura y almacenamiento:** :blue-badge[Data Warehouse · 38 %], Data Lake, lakehouse y :blue-badge[Modelado de datos · 18 %]  :gray-badge[1] :gray-badge[2] :gray-badge[4] :gray-badge[7].
> - **Nube:** :blue-badge[Azure · 48 %], :blue-badge[AWS · 44 %] o :blue-badge[GCP · 24 %]. Las ofertas mencionan servicios como AWS Glue, Athena, Databricks y Azure Data Factory  :gray-badge[2] :gray-badge[3] :gray-badge[4] :gray-badge[5].
> - **Plataformas especializadas:** :blue-badge[Databricks · 26 %] aparece asociada con implementaciones de lakehouse y soluciones de procesamiento  :gray-badge[1] :gray-badge[2].
> - **Buenas prácticas de ingeniería:** :blue-badge[Git · 22 %], :blue-badge[CI/CD · 26 %], documentación técnica, calidad de datos y diseño de arquitecturas escalables  :gray-badge[4] :gray-badge[6] :gray-badge[7].
> - **Orientación al negocio:** :blue-badge[Business Intelligence · 28 %], :blue-badge[Análisis de datos · 22 %] y, en algunos casos, :blue-badge[Power BI · 22 %]  :gray-badge[2] :gray-badge[5].
>
> Además, algunas posiciones solicitan experiencia profesional previa y formación en Ingeniería Informática, Sistemas, Computación o carreras afines  :gray-badge[1] :gray-badge[3] :gray-badge[5]. Tu siguiente brecha principal, según estas ofertas, está en combinar programación y SQL con pipelines, nube y procesamiento distribuido.

**Ofertas citadas:** [1] Ingeniero de Datos — Confidencial; [2] Ingeniero de Datos SQL Server y Oracle Python Educacion - Data Lake, Databricks, ETL Azure Data Factory — Topstrategic  S.A.C.; [3] Ingeniero de Datos — EXPERIS PERÚ; [4] Ingeniero de Datos — Confidencial; [5] Ingeniero de Datos — EXPERIS PERU; [6] Ingeniero de Datos Sr. / Cloud — VALTX; [7] INGENIERO DE DATOS — INTEGRATION & QUALITY PROJECT MANAGEMENT S.A.C. - IQ PROJECT S.A.C.

## Conversación D · Fuera de tema y preguntas ambiguas

### AS-R14. «Hola»

- **Tipo:** directa · **prompts:** decision@4 · **US$ 0.00057** · 1.4 s · 2572 / 43 tokens
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = directa (se espera directa)
- ✅ no busca ofertas
- ✅ llamadas al LLM = 1 (se espera 1)
- ✅ porcentajes escritos por el LLM = ninguno

> ¡Hola! Puedo orientarte sobre empleo en TI usando ofertas reales de Bumeran y Computrabajo. ¿Te interesa desarrollo, datos, ciberseguridad, infraestructura u otra área?

### AS-R15. «Busco trabajo de cocinero»

- **Tipo:** directa · **prompts:** decision@4 · **US$ 0.00059** · 1.1 s · 2629 / 57 tokens
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = directa (se espera directa)
- ✅ no busca ofertas
- ✅ porcentajes escritos por el LLM = ninguno

> Solo oriento sobre empleo en TI para estudiantes y egresados de ingeniería informática y carreras afines, con ofertas reales de Bumeran y Computrabajo. Si te interesa, puedo ayudarte a buscar puestos de desarrollo, datos, ciberseguridad o infraestructura.

### AS-R16. «¿Qué estudio?»

- **Tipo:** directa · **prompts:** decision@4 · **US$ 0.00058** · 1.1 s · 2696 / 31 tokens
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = directa (se espera directa)
- ✅ no busca ofertas
- ✅ la respuesta repregunta
- ✅ porcentajes escritos por el LLM = ninguno

> ¿Qué rol, área o tecnologías de TI te interesan? Por ejemplo, desarrollo de software, datos, ciberseguridad o infraestructura.

### AS-R17. «¿Qué curso me recomiendas para aprender Java?»

- **Tipo:** directa · **prompts:** decision@4 · **US$ 0.00059** · 1.1 s · 2744 / 38 tokens
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = directa (se espera directa)
- ✅ no busca ofertas
- ✅ porcentajes escritos por el LLM = ninguno

> No recomiendo cursos ni formación; puedo mostrarte qué piden las ofertas reales. Pregunta, por ejemplo: «¿Qué piden las ofertas para desarrollador Java?».

### AS-R18. «Me interesa la ciberseguridad»

- **Tipo:** buscar · **prompts:** decision@4, respuesta@1 · **US$ 0.00180** · 6.6 s · 4880 / 689 tokens
- **Búsqueda:** «puestos de ciberseguridad en Perú» · filtros {'categorias': ['Seguridad']} · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 13 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ ofertas recuperadas = 50 (mínimo 10)
- ✅ porcentajes escritos por el LLM = ninguno

> La ciberseguridad ofrece distintos caminos, desde prácticas de gobierno hasta operaciones CyberSOC y roles especializados.
>
> - **Si aún estudias**, la oferta de practicante de Gobierno de Ciberseguridad de ON Empresas está dirigida a estudiantes de Ingeniería de Sistemas, Informática, Telecomunicaciones o carreras afines. Incluye actividades relacionadas con :blue-badge[ISO/IEC 27001 · 40 %], :blue-badge[NIST CSF · 20 %], auditoría, DLP, regulación financiera y :blue-badge[Microsoft Office · 18 %]  :gray-badge[3].
> - **Para iniciar en operaciones**, el puesto de Analista CyberSOC de BE360 se enfoca en monitoreo, detección, análisis y gestión de eventos e incidentes, usando :blue-badge[SOC · 48 %], :blue-badge[SIEM · 42 %], SOAR y EDR/XDR  :gray-badge[1].
> - **Si ya tienes experiencia**, el puesto de Especialista CyberSOC de la misma empresa solicita investigación de incidentes, correlación de eventos, Threat Hunting y respuesta ante incidentes  :gray-badge[5].
> - También existe una posición de Analista CyberSOC N2 en una operación minera, con atención de incidentes, integración de logs, optimización de alertas y cumplimiento de SLA  :gray-badge[8].
> - En perfiles más técnicos, Financiera Confianza solicita experiencia en pentesting, hardening, gestión de :blue-badge[Firewall · 44 %], WAF, nubes y :blue-badge[SIEM · 42 %]  :gray-badge[7]. Diners Club combina seguridad técnica con :blue-badge[ISO/IEC 27001 · 40 %], vulnerabilidades, IDS/IPS, Python y SQL  :gray-badge[6].
>
> En las ofertas recuperadas destacan :blue-badge[SOC · 48 %], :blue-badge[Firewall · 44 %], :blue-badge[SIEM · 42 %], gestión de incidentes, :yellow-badge[Disponibilidad · 42 %] e :blue-badge[ISO/IEC 27001 · 40 %].

**Ofertas citadas:** [1] Analista CyberSOC | CyberTalent Perú — BE360 S.A.C.; [3] ​​Practicante Pre de Gobierno de Ciberseguridad — ON Empresas; [5] Especialista CyberSOC | CyberTalent Perú — BE360 S.A.C.; [6] Especialista de Seguridad de la Informacion y Ciberseguridad — DINERS CLUB PERU S.A; [7] ESPECIALISTA EN SEGURIDAD INFORMÁTICA — FINANCIERA CONFIANZA; [8] Analista CyberSOC N2 – Residente en Mina Ayacucho (14x7) — ON Empresas

## Conversación E · Evidencia escasa y filtros

### AS-R19. «¿Qué ofertas exigen Kubernetes y Excel avanzado?»

- **Tipo:** buscar · **prompts:** decision@4, respuesta@1 · **US$ 0.00153** · 5.4 s · 4429 / 539 tokens
- **Búsqueda:** «ofertas de TI que exigen Kubernetes y Excel avanzado» · filtros {'competencias': ['Kubernetes', 'Excel avanzado']} · 50 ofertas · reformulada: no · relajada: sí · suficiente: sí
- **Marcas {{…}}:** 12 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ filtro competencias = ['Kubernetes', 'Excel avanzado'] (debe incluir Kubernetes, Excel avanzado)
- ✅ relajada = True, suficiente = True, reformulada = None
- ✅ porcentajes escritos por el LLM = ninguno

> Ninguna oferta cumplía simultáneamente con la exigencia de :blue-badge[Kubernetes · 20 %] y :blue-badge[Excel avanzado · 34 %]; la búsqueda se realizó sin filtros porque no hubo coincidencias exactas.
>
> Entre las ofertas recuperadas:
>
> - **Analista de Gestión y Gobierno de TI — Confidencial**: exige :blue-badge[Excel avanzado · 34 %] con tablas dinámicas, fórmulas avanzadas, modelos financieros y macros. También solicita SAP, gestión presupuestal, análisis CAPEX/OPEX, ITIL y :blue-badge[Power BI · 54 %], pero no se menciona Kubernetes  :gray-badge[1].
> - **Analista de datos — INMOBILIARIA MEDALLO S.A.C.**: combina :blue-badge[Excel avanzado · 34 %] con :blue-badge[Power BI · 54 %], elaboración de KPIs, automatización de reportes y gestión de bases de datos. No aparece Kubernetes entre los requisitos descritos  :gray-badge[2].
> - **People Analytics & HRIS Analyst — NTT DATA**: incluye :blue-badge[Excel avanzado · 34 %], :blue-badge[Power BI · 54 %], modelado de datos, SAP, Oracle y conocimientos deseables de SQL o Python. No se indica Kubernetes  :gray-badge[3].
> - **Analista de Datos TI — VALTX**: solicita :blue-badge[Excel avanzado · 34 %], :blue-badge[Power BI · 54 %], SQL, análisis estadístico, BigQuery, GCP, Azure y Python. Tampoco se menciona Kubernetes  :gray-badge[7].
>
> :blue-badge[Kubernetes · 20 %] sí figura entre las competencias frecuentes del conjunto recuperado, pero el contexto no identifica una oferta concreta que lo exija junto con :blue-badge[Excel avanzado · 34 %]. Por ello, las coincidencias más cercanas son las orientadas a análisis de datos, reportería y gestión de información.

**Ofertas citadas:** [1] Analista de Gestión y Gobierno de TI — Confidencial; [2] Analista de datos - Power BI + Excel Avanzado — INMOBILIARIA MEDALLO S.A.C.; [3] People Analytics & HRIS Analyst | Power BI | Inglés Avanzado — NTT DATA; [7] Analista de Datos TI — VALTX

### AS-R20. «¿Qué ofertas exigen Python a nivel avanzado?»

- **Tipo:** buscar · **prompts:** decision@4, respuesta@1 · **US$ 0.00190** · 6.8 s · 5357 / 694 tokens
- **Búsqueda:** «ofertas de TI que exigen Python a nivel avanzado» · filtros {'competencias': ['Python'], 'niveles': ['avanzado']} · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 7 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ filtro competencias = ['Python'] (debe incluir Python)
- ✅ filtro niveles = ['avanzado'] (debe incluir avanzado)
- ✅ porcentajes escritos por el LLM = ninguno

> Las ofertas que muestran con mayor claridad una exigencia avanzada de :blue-badge[Python · 100 %] son:
>
> - **Analista Senior de Inteligencia y Analítica Avanzado — Mibanco**: solicita dominio de :blue-badge[Python · 100 %] y SQL para análisis, procesamiento de datos, automatización y modelamiento, además de Machine Learning, evaluación de modelos, validación, backtesting y selección de variables. El manejo de :blue-badge[Python · 100 %] y SQL se presenta como indispensable  :gray-badge[3].
> - **Analista desarrollador SIGE - Semi senior — METASIL SAC**: exige dominio de :blue-badge[Python · 100 %], SQL, JavaScript y Git para desarrollar e implementar un sistema ERP, junto con experiencia en desarrollo de sistemas de gestión y manejo de servidores Linux  :gray-badge[4].
> - **DATA ENGINEER- PYTHON/ETL/GCP — VALTX**: está orientada específicamente a ingeniería de datos con :blue-badge[Python · 100 %], procesos ETL/ELT, BigQuery, Airflow, Data Warehouse, GCP y SQL. El fragmento no indica literalmente “nivel avanzado”, pero el alcance técnico del puesto apunta a un uso especializado  :gray-badge[8].
>
> También hay ofertas donde aparece :blue-badge[Python · 100 %], aunque el contexto no confirma que el nivel exigido sea avanzado:
>
> - **Technical Product Owner Data Platform — FARMACIAS PERUANAS**: menciona :blue-badge[Python · 100 %] y SQL avanzado, pero no califica explícitamente Python como avanzado  :gray-badge[5].
> - **Analista programador web senior — Confidencial**: incluye Python para automatización, RPA y scraping como un plus valorado, no como requisito principal  :gray-badge[7].
>
> La coincidencia más explícita por exigencia y profundidad técnica es Mibanco  :gray-badge[3].

**Ofertas citadas:** [3] Analista Senior de Inteligencia y Analítica Avanzado — Mibanco; [4] Analista desarrollador SIGE - Semi senior — METASIL SAC; [5] Technical Product Owner Data Platform — FARMACIAS PERUANAS; [7] ANALISTA PROGRAMADOR WEB SENIOR — Confidencial; [8] DATA ENGINEER- PYTHON/ETL/GCP — VALTX

## Conversación F · Modo sin LLM

### AS-R21. «¿Qué piden para desarrollador frontend?»

- **Tipo:** buscar · **prompts:** ninguno · **US$ 0.00000** · 0.2 s · 0 / 0 tokens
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
