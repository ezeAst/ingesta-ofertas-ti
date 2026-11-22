# Lote real del asistente (R 3.4) · 2026-11-22 17:24

Modelo `gpt-5.6-luna` · base real con 3.528 ofertas · usuario `lote_pruebas`. Generado por `python -m ingesta.asistente.lote_real`.

## Resumen

| Dato | Valor |
|---|---|
| Casos ejecutados | 21 |
| Casos aprobados por los chequeos | 21 |
| Turnos que llamaron al LLM | 17 |
| Tokens | 74.586 de entrada · 8.188 de salida |
| Costo total | US$ 0.0247 |
| Costo medio por pregunta de búsqueda o brecha | US$ 0.00185 |
| Tiempo de respuesta en búsqueda o brecha | 6.5 s en promedio, 7.8 s como máximo |

| Caso | HU | Pregunta | Tipo | Llamadas | US$ | s | Resultado |
|---|---|---|---|---|---|---|---|
| AS-R01 | HU-02, 04, 05 | ¿Qué piden para desarrollador backend con Java? | buscar | 2 | 0.00180 | 7.6 | Aprobado |
| AS-R02 | HU-06 | ¿De dónde sale esto? | fuentes | 0 | 0.00000 | 0.0 | Aprobado |
| AS-R03 | HU-08 | ¿Y para junior? | buscar | 2 | 0.00183 | 6.3 | Aprobado |
| AS-R04 | HU-07 | Háblame de la oferta 1 | oferta | 1 | 0.00063 | 3.0 | Aprobado |
| AS-R05 | HU-07 | Cuéntame más de la oferta 2 | oferta | 2 | 0.00138 | 4.5 | Aprobado |
| AS-R06 | HU-06, D4 | ¿De dónde sacaste esa información? | fuentes | 0 | 0.00000 | 0.0 | Aprobado |
| AS-R07 | HU-03 | ¿En qué puestos piden Kubernetes? | buscar | 2 | 0.00172 | 6.2 | Aprobado |
| AS-R08 | HU-03 | Me gusta automatizar despliegues de software, ¿qué roles hay para eso? | buscar | 2 | 0.00188 | 6.1 | Aprobado |
| AS-R09 | HU-08 | ¿Y solo las que piden Docker y AWS? | buscar | 2 | 0.00209 | 7.0 | Aprobado |
| AS-R10 | HU-02 | ¿Qué piden para analista de datos? | buscar | 2 | 0.00188 | 7.8 | Aprobado |
| AS-R11 | HU-09 | ¿Qué me falta? | directa | 0 | 0.00000 | 0.0 | Aprobado |
| AS-R12 | HU-09 | Sé Excel y SQL | brecha | 2 | 0.00179 | 5.7 | Aprobado |
| AS-R13 | HU-09 | Sé Python y SQL, ¿qué me falta para ingeniero de datos? | brecha | 2 | 0.00197 | 5.8 | Aprobado |
| AS-R14 | HU-13 | Hola | directa | 1 | 0.00057 | 1.5 | Aprobado |
| AS-R15 | HU-13 | Busco trabajo de cocinero | directa | 1 | 0.00059 | 1.2 | Aprobado |
| AS-R16 | HU-16 | ¿Qué estudio? | directa | 1 | 0.00059 | 1.0 | Aprobado |
| AS-R17 | HU-13 | ¿Qué curso me recomiendas para aprender Java? | directa | 1 | 0.00061 | 1.4 | Aprobado |
| AS-R18 | HU-16 | Me interesa la ciberseguridad | buscar | 2 | 0.00181 | 6.6 | Aprobado |
| AS-R19 | HU-12 | ¿Qué ofertas exigen Kubernetes y Excel avanzado? | buscar | 2 | 0.00170 | 6.4 | Aprobado |
| AS-R20 | HU-08 | ¿Qué ofertas exigen Python a nivel avanzado? | buscar | 2 | 0.00188 | 5.7 | Aprobado |
| AS-R21 | HU-02, 05 | ¿Qué piden para desarrollador frontend? | buscar | 0 | 0.00000 | 0.3 | Aprobado |

Reapertura de cada conversación desde MongoDB (HU-11): A igual, B igual, C igual, D igual, E igual, F igual

## Conversación A · Explorar un rol

### AS-R01. «¿Qué piden para desarrollador backend con Java?»

- **Tipo:** buscar · **prompts:** decision@6, respuesta@1 · **US$ 0.00180** · 7.6 s · 4595 / 738 tokens
- **Búsqueda:** «desarrollador backend Java» · filtros {'categorias': ['Lenguajes de programación']} · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 15 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ llamadas al LLM = 2 (se espera 2)
- ✅ ofertas recuperadas = 50 (mínimo 10)
- ✅ citas válidas = [1, 2, 3, 4, 5, 6, 7, 8]
- ✅ palabras = 190 (rango 120–300)
- ✅ porcentajes escritos por el LLM = ninguno

> Para trabajar como desarrollador backend con :blue-badge[Java · 82 %], las ofertas recuperadas piden principalmente:
>
> - Dominio de :blue-badge[Java · 82 %] y experiencia con :blue-badge[Spring Boot · 62 %]; en posiciones de mayor responsabilidad también se solicita experiencia previa en desarrollo de software y backend  :gray-badge[2] :gray-badge[3] :gray-badge[4] :gray-badge[5].
> - Diseño y construcción de :blue-badge[Microservicios · 66 %] y :blue-badge[APIs REST · 64 %], especialmente en proyectos de modernización, integración de sistemas y desacople de aplicaciones heredadas  :gray-badge[1] :gray-badge[5] :gray-badge[7].
> - Manejo de :blue-badge[Bases de datos relacionales · 40 %] y, en varias posiciones, bases NoSQL. Aparecen tecnologías como Oracle, MySQL, PostgreSQL, MongoDB y Cosmos DB  :gray-badge[1] :gray-badge[3] :gray-badge[5].
> - Conocimientos de nube, principalmente :blue-badge[Azure · 40 %] y :blue-badge[AWS · 28 %], junto con herramientas de despliegue como :blue-badge[Docker · 42 %] y :blue-badge[Kubernetes · 34 %] en algunas vacantes  :gray-badge[1] :gray-badge[2] :gray-badge[8].
> - Buenas prácticas de diseño y calidad: :blue-badge[SOLID · 30 %], patrones de diseño, arquitectura limpia, pruebas unitarias y de integración  :gray-badge[3] :gray-badge[7] :gray-badge[8].
> - Trabajo colaborativo con :blue-badge[Git · 44 %], integración continua, metodologías ágiles y :blue-badge[Scrum · 32 %]  :gray-badge[1] :gray-badge[5] :gray-badge[8].
> - En ciertos puestos se valoran tecnologías complementarias como Quarkus, Spring WebFlux, OAuth 2.0, Swagger/OpenAPI, programación reactiva o incluso PHP  :gray-badge[2] :gray-badge[3] :gray-badge[7].
>
> También hay una alternativa junior que solicita :blue-badge[Java · 82 %], programación funcional y :blue-badge[AWS · 28 %], con modalidad presencial  :gray-badge[6]. Las posiciones semi senior y senior suelen estar vinculadas con sectores financiero, bancario o farmacéutico  :gray-badge[1] :gray-badge[3] :gray-badge[5] :gray-badge[8].

**Ofertas citadas:** [1] Desarrollador Backend Java — INDRA PERU; [2] Backend Java Developer / hibrido — NTT DATA; [3] Desarrollador Backend Java — EXPERIS PERÚ; [4] Backend Java Developer / Remoto — NTT DATA; [5] Java Backend Developer | Remoto | Sector Financiero — Confidencial; [6] Desarrollador backend Java (Junior) — FRACTAL SOLUCIONES IT; [7] Desarrollador Backend Java / PHP — IBR PERU S.A.; [8] Java Backend Developer (Sector Banca) — Entelgy

### AS-R02. «¿De dónde sale esto?»

- **Tipo:** fuentes · **prompts:** ninguno · **US$ 0.00000** · 0.0 s · 0 / 0 tokens
- **Búsqueda:** «desarrollador backend Java» · filtros {'categorias': ['Lenguajes de programación']} · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = fuentes (se espera fuentes)
- ✅ tokens = 0 (se espera 0)
- ✅ porcentajes escritos por el LLM = ninguno

> Me basé en ofertas laborales reales. Para «desarrollador backend Java» recuperé **50 ofertas**: los porcentajes salen de contar sus competencias, y estas son las 8 más relevantes, que son las que leí para responder.

**Ofertas citadas:** [1] Desarrollador Backend Java — INDRA PERU; [2] Backend Java Developer / hibrido — NTT DATA; [3] Desarrollador Backend Java — EXPERIS PERÚ; [4] Backend Java Developer / Remoto — NTT DATA; [5] Java Backend Developer | Remoto | Sector Financiero — Confidencial; [6] Desarrollador backend Java (Junior) — FRACTAL SOLUCIONES IT; [7] Desarrollador Backend Java / PHP — IBR PERU S.A.; [8] Java Backend Developer (Sector Banca) — Entelgy

### AS-R03. «¿Y para junior?»

- **Tipo:** buscar · **prompts:** decision@6, respuesta@1 · **US$ 0.00183** · 6.3 s · 5558 / 599 tokens
- **Búsqueda:** «desarrollador backend Java junior» · filtros {'categorias': ['Lenguajes de programación']} · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 7 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ llamadas al LLM = 2 (se espera 2)
- ✅ consulta = «desarrollador backend java junior» (debe contener junior)
- ✅ porcentajes escritos por el LLM = ninguno

> Para un perfil junior, las ofertas más directamente alineadas piden una base sólida en :blue-badge[Java · 86 %] y desarrollo backend, pero no necesariamente experiencia amplia en arquitectura avanzada.
>
> - La oferta de Software Enterprise Services solicita desarrollar y mantener servicios, componentes backend y APIs, además de participar en soluciones basadas en eventos, integración de sistemas y data lake. También menciona Java y Node.js  :gray-badge[1].
> - FRACTAL SOLUCIONES IT busca un desarrollador backend Java junior con conocimientos de Java, programación funcional y AWS. La modalidad indicada es presencial en Magdalena del Mar, Lima  :gray-badge[2].
> - METRICA PERU solicita conocimientos de programación, APIs REST, :blue-badge[Bases de datos relacionales · 34 %] y SQL, junto con capacidad de análisis y resolución de problemas. La posición menciona experiencia previa en desarrollo de software, principalmente backend  :gray-badge[3].
>
> En el conjunto recuperado también aparecen :blue-badge[Microservicios · 64 %], :blue-badge[Spring Boot · 60 %], :blue-badge[Docker · 40 %], :blue-badge[Git · 40 %] y :blue-badge[Pruebas unitarias · 38 %], pero varias ofertas que los solicitan corresponden a perfiles con mayor experiencia, como las de NTT DATA, INDRA, Experis y el puesto senior confidencial  :gray-badge[4] :gray-badge[5] :gray-badge[6] :gray-badge[7] :gray-badge[8]. Por eso, para junior conviene distinguir entre conocimientos deseables del conjunto y requisitos explícitos de las vacantes junior.

**Ofertas citadas:** [1] Desarrollador Backend Junior — Software Enterprise Services; [2] Desarrollador backend Java (Junior) — FRACTAL SOLUCIONES IT; [3] Programador Backend Junior — METRICA PERU; [4] Backend Java Developer / hibrido — NTT DATA; [5] Desarrollador Backend Java — INDRA PERU; [6] Desarrollador Backend Java — EXPERIS PERÚ; [7] Backend Java Developer | Microservicios & Azure - Provincia — NTT DATA; [8] Desarrollador Backend Senior (Java) — Confidencial

### AS-R04. «Háblame de la oferta 1»

- **Tipo:** oferta · **prompts:** oferta@1 · **US$ 0.00063** · 3.0 s · 1248 / 319 tokens
- **Búsqueda:** «desarrollador backend Java junior» · filtros {'categorias': ['Lenguajes de programación']} · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 7 (fuera del conteo: ninguna)
- ✅ tipo = oferta (se espera oferta)
- ✅ oferta = 1 (se espera 1)
- ✅ llamadas al LLM = 1 (se espera 1)
- ✅ porcentajes escritos por el LLM = ninguno

> La oferta  :gray-badge[1] es para un puesto de **Desarrollador Backend Junior** en Software Enterprise Services. El trabajo consiste en desarrollar y mantener servicios, componentes backend y APIs, siguiendo los estándares de diseño y codificación del equipo.
>
> Las principales responsabilidades incluyen:
>
> - Participar en soluciones con :blue-badge[Event Driven Architecture · 10 %], publicando, consumiendo y procesando eventos.
> - Construir y mantener integraciones entre servicios, aplicaciones y fuentes de datos mediante :blue-badge[Integración de sistemas · 14 %].
> - Colaborar en soluciones de :blue-badge[Data Lake · 2 %], realizando tareas de ingesta, transformación, validación y exposición de datos.
> - Aplicar controles de seguridad, manejo de errores y registro de actividad.
> - Considerar el rendimiento, la escalabilidad y la resiliencia de las soluciones.
> - Trabajar con acompañamiento y participar en :blue-badge[Code review · 10 %].
>
> La tecnología principal indicada es :blue-badge[Node.js · 6 %]. :blue-badge[Java · 86 %] aparece como conocimiento opcional, por lo que no sería un requisito obligatorio según el anuncio. También se espera :yellow-badge[Atención al detalle · 4 %] al desarrollar y mantener los componentes. La oferta no especifica modalidad, ubicación, experiencia previa adicional ni beneficios.

**Ofertas citadas:** [1] Desarrollador Backend Junior — Software Enterprise Services

### AS-R05. «Cuéntame más de la oferta 2»

- **Tipo:** oferta · **prompts:** decision@6, oferta@1 · **US$ 0.00138** · 4.5 s · 4558 / 388 tokens
- **Búsqueda:** «desarrollador backend Java junior» · filtros {'categorias': ['Lenguajes de programación']} · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 3 (fuera del conteo: ninguna)
- ✅ tipo = oferta (se espera oferta)
- ✅ oferta = 2 (se espera 2)
- ✅ llamadas al LLM = 2 (se espera 2)
- ✅ porcentajes escritos por el LLM = ninguno

> La oferta  :gray-badge[2] corresponde al puesto de **Desarrollador backend Java (Junior)** en **FRACTAL SOLUCIONES IT**, una empresa peruana de consultoría en Gestión de Tecnología de la Información.
>
> El trabajo se realizaría de forma **presencial en Magdalena del Mar, Lima**, colaborando con uno de sus clientes. El perfil solicitado incluye:
>
> - Ser egresado de Ingeniería de Sistemas, Software, Computación e Informática o carreras afines.
> - Contar con una experiencia mínima de **1 año** como Asistente de Sistemas, Analista Programador o Programador.
> - Tener conocimientos de desarrollo backend con :blue-badge[Java · 86 %].
> - Manejar bases de datos.
> - Contar con conocimientos de :blue-badge[Programación funcional · 10 %] y :blue-badge[AWS · 20 %], competencias asociadas a la oferta.
>
> Como beneficio, se ofrece **capacitación en AWS**, además de descuentos corporativos, actividades de bienestar y otros beneficios. La posición está orientada a un perfil junior, pero sí solicita experiencia previa mínima de un año en funciones relacionadas con sistemas o programación. La oferta no detalla el tipo de base de datos, framework utilizado ni las funciones específicas que desarrollarías para el cliente.

**Ofertas citadas:** [2] Desarrollador backend Java (Junior) — FRACTAL SOLUCIONES IT

### AS-R06. «¿De dónde sacaste esa información?»

- **Tipo:** fuentes · **prompts:** ninguno · **US$ 0.00000** · 0.0 s · 0 / 0 tokens
- **Búsqueda:** «desarrollador backend Java junior» · filtros {'categorias': ['Lenguajes de programación']} · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = fuentes (se espera fuentes)
- ✅ tokens = 0 (se espera 0)
- ✅ porcentajes escritos por el LLM = ninguno

> Me basé en ofertas laborales reales. Para «desarrollador backend Java junior» recuperé **50 ofertas**: los porcentajes salen de contar sus competencias, y estas son las 8 más relevantes, que son las que leí para responder.

**Ofertas citadas:** [1] Desarrollador Backend Junior — Software Enterprise Services; [2] Desarrollador backend Java (Junior) — FRACTAL SOLUCIONES IT; [3] Programador Backend Junior — METRICA PERU; [4] Backend Java Developer / hibrido — NTT DATA; [5] Desarrollador Backend Java — INDRA PERU; [6] Desarrollador Backend Java — EXPERIS PERÚ; [7] Backend Java Developer | Microservicios & Azure - Provincia — NTT DATA; [8] Desarrollador Backend Senior (Java) — Confidencial

## Conversación B · Habilidades y funciones

### AS-R07. «¿En qué puestos piden Kubernetes?»

- **Tipo:** buscar · **prompts:** decision@6, respuesta@1 · **US$ 0.00172** · 6.2 s · 4593 / 667 tokens
- **Búsqueda:** «puestos de TI que piden Kubernetes» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 21 (fuera del conteo: AKS)
- ✅ tipo = buscar (se espera buscar)
- ✅ ofertas recuperadas = 50 (mínimo 10)
- ✅ Kubernetes en el conteo: 50 %
- ✅ porcentajes escritos por el LLM = ninguno

> :blue-badge[Kubernetes · 50 %] aparece en puestos de infraestructura, desarrollo backend, calidad y arquitectura cloud. En las ofertas recuperadas, se solicita principalmente en estos perfiles:
>
> - **Plataformas e integración de TI:** el puesto de Analista Senior de Plataformas de Integración de TI en Mibanco combina :blue-badge[Kubernetes · 50 %] con :blue-badge[OpenShift · 6 %], :blue-badge[AWS · 38 %], :blue-badge[Azure · 36 %], :blue-badge[Microservicios · 26 %], :blue-badge[APIs REST · 30 %], Docker y plataformas de integración crítica  :gray-badge[1].
> - **Desarrollo backend:** INDRA busca un Backend Developer Java con :blue-badge[Azure · 36 %], :blue-badge[Kubernetes · 50 %], Spring Boot, integración de sistemas, bases de datos relacionales y Docker  :gray-badge[2]. También aparece en un puesto de Desarrollador Backend AWS con Node.js, Docker, :blue-badge[CI/CD · 24 %], :blue-badge[APIs REST · 30 %] y arquitecturas orientadas a eventos  :gray-badge[8].
> - **Infraestructura y operación cloud:** Topstrategic solicita un Analista de Infraestructura TI para administrar y monitorear servicios en GCP, :blue-badge[Kubernetes · 50 %], :blue-badge[Azure · 36 %] y :blue-badge[AWS · 38 %], además de networking cloud, gestión de identidades y FinOps  :gray-badge[3].
> - **QA y automatización:** INDRA lo incluye en un puesto de QA Automation Engineer junto con automatización de pruebas, :blue-badge[AWS · 38 %], :blue-badge[Azure · 36 %], Python, JavaScript, SQL y metodologías ágiles  :gray-badge[4].
> - **Arquitectura de plataformas cloud:** el perfil Cloud Platform Expert de INDRA está orientado a diseñar arquitecturas cloud y plataformas de contenedores con :blue-badge[Kubernetes · 50 %], AKS, :blue-badge[Infraestructura como Código · 22 %], :blue-badge[Microservicios · 26 %], GitOps y migración a la nube  :gray-badge[6].
>
> En conjunto, estas ofertas vinculan :blue-badge[Kubernetes · 50 %] con operación de plataformas, contenedores, servicios cloud y desarrollo de aplicaciones.

**Ofertas citadas:** [1] Analista Senior de Plataformas de Integración de TI — Mibanco; [2] Backend Developer Java | Azure & Kubernetes — INDRA PERU; [3] Analista Infraestructura TI Gestión y Monitoreo Servicios Cloud - GCP Kubernetes Azure Aws — Topstrategic  S.A.C.; [4] QA Automation Engineer | AWS | Azure | Kubernetes — INDRA PERU; [6] Cloud Platform Expert | Azure | Kubernetes | AKS — INDRA PERU; [8] Desarrollador Backend AWS (Node.js | Docker | Kubernetes | CI/CD) - San Isidro /Hibrido/Planilla — IBR PERU S.A.

### AS-R08. «Me gusta automatizar despliegues de software, ¿qué roles hay para eso?»

- **Tipo:** buscar · **prompts:** decision@6, respuesta@1 · **US$ 0.00188** · 6.1 s · 5523 / 647 tokens
- **Búsqueda:** «puestos de TI para automatizar despliegues de software» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 9 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ ofertas recuperadas = 50 (mínimo 1)
- ✅ citas válidas = [2, 6, 7, 8]
- ✅ porcentajes escritos por el LLM = ninguno

> Si te gusta automatizar despliegues de software, los roles más alineados son estos:
>
> - **Analista de Despliegue de Aplicaciones:** es el puesto más directamente relacionado. Hitss Perú solicita conocimientos de herramientas de integración y entrega continua, como Jenkins, GitLab CI, Nexus o SonarQube, además de OpenShift, Azure, Linux, Shell scripting y SQL. También contempla soporte posterior a la implementación y gestión de incidentes  :gray-badge[2]. En este perfil, :blue-badge[CI/CD · 28 %] es una competencia central.
> - **QA Automatizador:** si te interesa asegurar que cada despliegue funcione correctamente, NTT DATA busca perfiles para automatizar pruebas, trabajar con BDD y utilizar Jenkins y Bitbucket  :gray-badge[6]. Aquí destacan :blue-badge[Automatización de pruebas · 32 %], :blue-badge[BDD · 22 %] y :blue-badge[Herramientas de gestión · 28 %].
> - **Senior Software Engineer de RPA, ETL y automatización:** este rol combina automatización y orquestación de procesos con integración de bases de datos y servicios, procesos batch, manejo de errores, logs y trazabilidad. También considera Git, Airflow, nubes públicas y herramientas RPA  :gray-badge[8]. Se relaciona con :blue-badge[Python · 36 %], :blue-badge[SQL · 32 %], :blue-badge[Git · 22 %] y :yellow-badge[Mejora continua · 32 %].
> - **Asistente de Automatización de Procesos:** puede servirte si buscas automatizar operaciones conectadas con ERP, APIs y bases de datos. La oferta incluye PowerShell, Python, JavaScript, :blue-badge[APIs REST · 36 %], SQL, Git y Power Automate  :gray-badge[7].
>
> Por tanto, tu mejor encaje inicial sería **Analista de Despliegue de Aplicaciones**, seguido de **QA Automatizador** o un rol de ingeniería de automatización.

**Ofertas citadas:** [2] Analista de Despliegue de Aplicaciones — Hitss Perú; [6] QA Automatizador - Todas las Provincias/Remoto — NTT DATA; [7] Asistente de Automatización de Procesos ¿ — ALTAMIRA TECHNOLOGY SAC; [8] Senior Software Engineer – RPA / ETL / Automatización — NTT DATA

### AS-R09. «¿Y solo las que piden Docker y AWS?»

- **Tipo:** buscar · **prompts:** decision@6, respuesta@1 · **US$ 0.00209** · 7.0 s · 6266 / 701 tokens
- **Búsqueda:** «puestos de TI para automatizar despliegues de software que pidan Docker y AWS» · filtros {'competencias': ['Docker', 'AWS']} · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 24 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ filtro competencias = ['Docker', 'AWS'] (debe incluir Docker, AWS)
- ✅ porcentajes escritos por el LLM = ninguno

> Sí. En esta búsqueda, las ofertas recuperadas incluyen tanto :blue-badge[Docker · 100 %] como :blue-badge[AWS · 100 %]. Los roles más relacionados con automatizar despliegues son:
>
> - **Especialista DevOps (AWS y Terraform):** es el encaje más directo. Solicita :blue-badge[AWS · 100 %], :blue-badge[Docker · 100 %], :blue-badge[CI/CD · 64 %], :blue-badge[Infraestructura como Código · 42 %], Shell scripting y Python. Además, el puesto está orientado a prácticas DevSecOps y automatización de infraestructura  :gray-badge[3].
> - **Cloud Specialist:** combina :blue-badge[AWS · 100 %] y :blue-badge[Docker · 100 %] con :blue-badge[Kubernetes · 68 %], :blue-badge[GCP · 36 %], :blue-badge[Infraestructura como Código · 42 %], gestión de identidades, Shell scripting y Python. Está enfocado en administrar entornos cloud y mejorar continuamente las plataformas  :gray-badge[6].
> - **Analista Senior de Soporte Técnico:** pide administrar infraestructura Linux y entornos cloud en :blue-badge[AWS · 100 %], además de automatización, :blue-badge[CI/CD · 64 %], :blue-badge[Docker · 100 %] y :blue-badge[Observabilidad · 34 %]. Es una alternativa si te interesa la operación y continuidad de los servicios  :gray-badge[4].
> - **Especialista de Aplicaciones (AWS):** trabaja con microservicios, :blue-badge[Kubernetes · 68 %], :blue-badge[Docker · 100 %], :blue-badge[AWS · 100 %], gestión de identidades, DynamoDB, RDS y Kafka. Se orienta más a plataformas y aplicaciones desplegadas en la nube  :gray-badge[5].
> - **Practicante Profesional de Desarrollo de Software:** incluye :blue-badge[Docker · 100 %], :blue-badge[AWS · 100 %], :blue-badge[CI/CD · 64 %], GitHub Actions, Git, Linux y APIs REST. Es la opción más accesible si buscas iniciar tu experiencia profesional en despliegues automatizados  :gray-badge[7].
> - **Analista Programador Full Stack:** combina :blue-badge[Docker · 100 %], :blue-badge[AWS · 100 %], :blue-badge[CI/CD · 64 %], Python, APIs REST y prácticas DevSecOps  :gray-badge[8].
>
> Tu mejor coincidencia es **Especialista DevOps**, seguida de **Cloud Specialist**.

**Ofertas citadas:** [3] Especialista DevOps (AWS y Terraform) — FRACTAL SOLUCIONES IT; [4] Analista Senior de Soporte Técnico — CL SELECTION/DIVISION IT; [5] Especialista de Aplicaciones (AWS) — FRACTAL SOLUCIONES IT; [6] Cloud Specialist — Software Enterprise Services; [7] Practicante Profesional de Desarrollo de Software — [contacto eliminado] MAC; [8] Analista Programador Full Stack - Chiclayo/Chepén — AGRICOLA CERRO PRIETO S.A

## Conversación C · Brecha

### AS-R10. «¿Qué piden para analista de datos?»

- **Tipo:** buscar · **prompts:** decision@6, respuesta@1 · **US$ 0.00188** · 7.8 s · 4564 / 802 tokens
- **Búsqueda:** «requisitos y competencias para analista de datos» · filtros {'categorias': ['Analítica, Visualización y Procesamiento de datos']} · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 10 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ ofertas recuperadas = 50 (mínimo 10)
- ✅ porcentajes escritos por el LLM = ninguno

> Para analista de datos, las ofertas recuperadas piden una combinación de herramientas técnicas, capacidad analítica y experiencia aplicada al negocio:
>
> - Dominio de :blue-badge[Power BI · 76 %] para construir dashboards, reportes operativos e indicadores de gestión  :gray-badge[3] :gray-badge[8].
> - Manejo de :blue-badge[SQL · 72 %] para consultar, extraer y validar información; algunas posiciones también solicitan bases de datos relacionales, NoSQL, MongoDB y procedimientos almacenados  :gray-badge[5] :gray-badge[7] :gray-badge[8].
> - Conocimientos de :blue-badge[Python · 56 %], procesos ETL/ELT y preparación de datasets, especialmente en roles orientados a analítica avanzada  :gray-badge[4] :gray-badge[5] :gray-badge[6].
> - Competencias en :blue-badge[Análisis de datos · 54 %], :blue-badge[Business Intelligence · 54 %] y :yellow-badge[Capacidad de análisis · 48 %] para identificar patrones, oportunidades, excepciones y tendencias, y convertirlas en recomendaciones para la toma de decisiones  :gray-badge[2] :gray-badge[4] :gray-badge[6].
> - Uso de :blue-badge[Excel avanzado · 28 %], :blue-badge[Microsoft Office · 44 %], Tableau, Qlik o Looker, según el puesto  :gray-badge[1] :gray-badge[3] :gray-badge[4] :gray-badge[7].
> - Elaboración y seguimiento de :blue-badge[KPIs · 34 %], reportes ejecutivos y métricas alineadas con las necesidades del área  :gray-badge[1] :gray-badge[3] :gray-badge[8].
> - Cuidado por la calidad de la información mediante validación, documentación, depuración y atención a discrepancias  :gray-badge[1] :gray-badge[3] :gray-badge[5].
> - Formación en Ingeniería de Sistemas, Informática o carreras afines y experiencia previa en análisis, reporting o funciones similares  :gray-badge[1] :gray-badge[7].
>
> También aparecen habilidades de comunicación, coordinación con usuarios y equipos técnicos, resolución de problemas y :yellow-badge[Atención al detalle · 26 %]  :gray-badge[5] :gray-badge[7].

**Ofertas citadas:** [1] Analista de datos — TIIMS; [2] Analista de Datos y Analítica — GRUPO ROKYS; [3] Analista de datos — R&E INNOVA SAC; [4] Analista de datos — TURISMO DIAS S.A.; [5] Analista de datos — Vooxell; [6] Analista de Datos — Confidencial; [7] Analista De Datos — Colegio Mayor Sistema San Marcos; [8] analista de datos — AVIKAMAN EIRL

### AS-R11. «¿Qué me falta?»

- **Tipo:** directa · **prompts:** ninguno · **US$ 0.00000** · 0.0 s · 0 / 0 tokens
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = directa (se espera directa)
- ✅ tokens = 0 (se espera 0)
- ✅ porcentajes escritos por el LLM = ninguno

> Cuéntame qué competencias ya manejas (por ejemplo, «sé Java, SQL y Git») y las comparo con lo que piden las ofertas de «requisitos y competencias para analista de datos».

### AS-R12. «Sé Excel y SQL»

- **Tipo:** brecha · **prompts:** decision@6, brecha@1 · **US$ 0.00179** · 5.7 s · 5490 / 580 tokens
- **Búsqueda:** «analista de datos» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 17 (fuera del conteo: ninguna)
- ✅ tipo = brecha (se espera brecha)
- ✅ conocidas = ['Excel avanzado', 'SQL']; ya lo tiene = ['SQL', 'Excel avanzado']; ninguna conocida figura como faltante: sí
- ✅ porcentajes escritos por el LLM = ninguno

> Ya tienes dos competencias muy presentes en las ofertas: :green-badge[SQL · 70 %], utilizado para trabajar con bases de datos, y :green-badge[Excel avanzado · 34 %], aplicado a reportes y análisis operativos  :gray-badge[1] :gray-badge[5] :gray-badge[6].
>
> Lo que te falta, según las ofertas recuperadas, es:
>
> - :orange-badge[Power BI · 76 %]: diseñar y mantener dashboards interactivos, reportes operativos y visualizaciones para la toma de decisiones  :gray-badge[3] :gray-badge[5].
> - :orange-badge[Análisis de datos · 60 %] y :orange-badge[Capacidad de análisis · 42 %]: interpretar información, detectar patrones y convertir necesidades del negocio en recomendaciones  :gray-badge[1] :gray-badge[2] :gray-badge[7].
> - :orange-badge[Python · 54 %]: preparar datasets y participar en procesos de análisis, automatización y soluciones analíticas  :gray-badge[2] :gray-badge[5] :gray-badge[6].
> - :orange-badge[Business Intelligence · 50 %]: generar información e indicadores útiles para gestionar el negocio  :gray-badge[1] :gray-badge[2] :gray-badge[6].
> - :orange-badge[Microsoft Office · 48 %]: apoyar la elaboración y presentación de reportes y documentos de gestión  :gray-badge[1] :gray-badge[3] :gray-badge[7].
> - :orange-badge[KPIs · 34 %] y :orange-badge[Presentaciones ejecutivas · 22 %]: hacer seguimiento de objetivos, indicadores de gestión y comunicar resultados a la gerencia  :gray-badge[1] :gray-badge[3] :gray-badge[7].
> - :orange-badge[Atención al detalle · 28 %] y :orange-badge[Calidad de datos · 18 %]: depurar, validar y documentar información, resolviendo discrepancias  :gray-badge[2] :gray-badge[3] :gray-badge[5].
> - :orange-badge[Automatización de reportes · 20 %] y :orange-badge[Mejora continua · 24 %]: optimizar procesos de generación de información y mantener soluciones analíticas  :gray-badge[1] :gray-badge[3] :gray-badge[4].
> - :orange-badge[Azure · 20 %], :orange-badge[Ciencia de datos · 18 %] y otros entornos de datos: aparecen en puestos vinculados con plataformas cloud, analítica avanzada y modelos de datos  :gray-badge[2] :gray-badge[4] :gray-badge[6] :gray-badge[8].
> - :orange-badge[Disponibilidad · 30 %]: también figura como requisito laboral en algunas ofertas.

**Ofertas citadas:** [1] analista de datos — AVIKAMAN EIRL; [2] Analista de Datos — Confidencial; [3] Analista de datos — R&E INNOVA SAC; [4] Analista de Datos — Confidencial; [5] Analista de datos — Vooxell; [6] Analista de Datos — TRUPAL S.A.; [7] Analista de Datos — HART TEC; [8] Analista de Datos — FRACTAL SOLUCIONES IT

### AS-R13. «Sé Python y SQL, ¿qué me falta para ingeniero de datos?»

- **Tipo:** brecha · **prompts:** decision@6, brecha@1 · **US$ 0.00197** · 5.8 s · 6285 / 595 tokens
- **Búsqueda:** «ingeniero de datos» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 17 (fuera del conteo: ninguna)
- ✅ tipo = brecha (se espera brecha)
- ✅ conocidas = ['Python', 'SQL']; ya lo tiene = ['SQL', 'Python']; ninguna conocida figura como faltante: sí
- ✅ porcentajes escritos por el LLM = ninguno

> Ya tienes dos competencias centrales para el puesto: :green-badge[Python · 64 %], usado para transformar y procesar datos, y :green-badge[SQL · 78 %], necesario para consultar y administrar información en bases de datos y plataformas analíticas  :gray-badge[2] :gray-badge[4] :gray-badge[6].
>
> Lo que piden las ofertas y no mencionaste incluye:
>
> - :orange-badge[Azure · 54 %] y :orange-badge[AWS · 36 %]: servicios cloud para construir, ejecutar y mantener soluciones y pipelines de datos  :gray-badge[4] :gray-badge[5] :gray-badge[6].
> - :orange-badge[ETL / ELT · 46 %]: integración, transformación y carga de datos desde distintas fuentes  :gray-badge[1] :gray-badge[4] :gray-badge[5].
> - :orange-badge[Databricks · 42 %] y :orange-badge[PySpark · 40 %]: procesamiento distribuido y trabajo con grandes volúmenes de datos  :gray-badge[4] :gray-badge[8].
> - :orange-badge[Disponibilidad · 42 %]: asegurar la continuidad operativa y el acceso confiable a la información  :gray-badge[1] :gray-badge[2] :gray-badge[7].
> - :orange-badge[Data Warehouse · 38 %] y :orange-badge[Data Lake · 28 %]: organizar datos estructurados y masivos para analítica y reporting  :gray-badge[2] :gray-badge[3] :gray-badge[4].
> - :orange-badge[Modelado de datos · 34 %]: diseñar estructuras relacionales y analíticas eficientes  :gray-badge[6] :gray-badge[7] :gray-badge[8].
> - :orange-badge[CI/CD · 30 %] y :orange-badge[Git · 22 %]: controlar versiones y automatizar la entrega y mantenimiento de pipelines  :gray-badge[4] :gray-badge[7].
> - :orange-badge[Power BI · 28 %] y :orange-badge[Business Intelligence · 22 %]: convertir datos en indicadores, reportes y visualizaciones para decisiones de negocio  :gray-badge[3] :gray-badge[4] :gray-badge[8].
> - :orange-badge[Calidad de datos · 24 %]: validar, documentar y monitorear la confiabilidad de la información  :gray-badge[1] :gray-badge[2] :gray-badge[8].
> - :orange-badge[GCP · 20 %]: trabajar con servicios cloud de datos, como los utilizados en arquitecturas de Google  :gray-badge[3] :gray-badge[6] :gray-badge[8].

**Ofertas citadas:** [1] Ingeniero de Datos (Data Engineer) — CANVIA; [2] Ingeniero de Datos — Confidencial; [3] Ingeniero de Datos — EXPERIS PERU; [4] Ingeniero de Datos — Confidencial; [5] Ingeniero de Datos — EXPERIS PERÚ; [6] Data Engineer/Ingeniero de Datos — INDRA PERU; [7] Ingeniero de Datos (área de TI) — INDUSTRIAS SAN MIGUEL; [8] Ingeniero de Datos - Calidad e Ingeniería de Datos — PANDERO S.A. EAFC

## Conversación D · Fuera de tema y preguntas ambiguas

### AS-R14. «Hola»

- **Tipo:** directa · **prompts:** decision@6 · **US$ 0.00057** · 1.5 s · 2676 / 32 tokens
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = directa (se espera directa)
- ✅ no busca ofertas
- ✅ llamadas al LLM = 1 (se espera 1)
- ✅ porcentajes escritos por el LLM = ninguno

> ¡Hola! ¿En qué rol o área de TI te interesa trabajar? Por ejemplo: desarrollo, datos, ciberseguridad o infraestructura.

### AS-R15. «Busco trabajo de cocinero»

- **Tipo:** directa · **prompts:** decision@6 · **US$ 0.00059** · 1.2 s · 2722 / 42 tokens
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = directa (se espera directa)
- ✅ no busca ofertas
- ✅ porcentajes escritos por el LLM = ninguno

> Solo puedo orientarte sobre empleo en TI con ofertas reales de Bumeran y Computrabajo. Si te interesa, puedo buscar puestos de desarrollo, datos, ciberseguridad o infraestructura.

### AS-R16. «¿Qué estudio?»

- **Tipo:** directa · **prompts:** decision@6 · **US$ 0.00059** · 1.0 s · 2774 / 28 tokens
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = directa (se espera directa)
- ✅ no busca ofertas
- ✅ la respuesta repregunta
- ✅ porcentajes escritos por el LLM = ninguno

> Depende del rol de TI que te interese. ¿Te atrae desarrollo, datos, ciberseguridad o infraestructura?

### AS-R17. «¿Qué curso me recomiendas para aprender Java?»

- **Tipo:** directa · **prompts:** decision@6 · **US$ 0.00061** · 1.4 s · 2819 / 38 tokens
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = directa (se espera directa)
- ✅ no busca ofertas
- ✅ porcentajes escritos por el LLM = ninguno

> No recomiendo cursos ni formación; puedo mostrarte qué piden las ofertas reales. Pregunta, por ejemplo: «¿Qué piden las ofertas para desarrollador Java?».

### AS-R18. «Me interesa la ciberseguridad»

- **Tipo:** buscar · **prompts:** decision@6, respuesta@1 · **US$ 0.00181** · 6.6 s · 4941 / 687 tokens
- **Búsqueda:** «puestos de ciberseguridad» · filtros {'categorias': ['Seguridad']} · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 11 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ ofertas recuperadas = 50 (mínimo 10)
- ✅ porcentajes escritos por el LLM = ninguno

> Si te interesa la ciberseguridad, las ofertas recuperadas muestran varios caminos profesionales, desde soporte operativo hasta liderazgo:
>
> - **Operación y monitoreo:** puestos de SOC y CyberSOC solicitan manejo de :blue-badge[SOC · 62 %], :blue-badge[SIEM · 48 %], :blue-badge[Firewall · 46 %] y :blue-badge[Gestión de incidentes · 42 %]. La posición de ON Empresas también menciona operación de plataformas de seguridad y administración de SIEM  :gray-badge[5].
> - **Seguridad de redes:** algunas vacantes piden conocimientos de networking, scripting en Python y operación de Fortigate y FortiAnalyzer  :gray-badge[3]. También aparecen :blue-badge[Escaneo de vulnerabilidades · 30 %], :blue-badge[Hardening · 24 %] y Linux en perfiles más técnicos  :gray-badge[6].
> - **Gobierno y cumplimiento:** las ofertas incluyen :blue-badge[ISO/IEC 27001 · 34 %], :blue-badge[NIST CSF · 26 %], políticas, procedimientos y evaluación de riesgos. El puesto de jefatura agrega protección de datos y participación en proyectos de ciberseguridad  :gray-badge[8].
> - **Respuesta y defensa:** se valoran :blue-badge[CSIRT · 32 %], :blue-badge[Ethical Hacking · 30 %], :blue-badge[Certificaciones de seguridad defensiva · 46 %] y herramientas como EDR/XDR, SOAR, WAF e IDS/IPS  :gray-badge[1] :gray-badge[4] :gray-badge[7].
>
> En formación académica, las vacantes mencionan Ingeniería de Sistemas, Informática, Telecomunicaciones, Redes, Electrónica y carreras afines; algunas aceptan perfiles técnicos titulados y otras solicitan bachiller o titulado  :gray-badge[1] :gray-badge[3]. También debes considerar que ciertos puestos requieren turnos rotativos, disponibilidad continua o trabajo presencial en Lima y unidades mineras  :gray-badge[2] :gray-badge[4] :gray-badge[5] :gray-badge[7].

**Ofertas citadas:** [1] Asistente de Ciberseguridad (Aplicaciones) - planilla completa, presencial en San Isidro, Lima — Bitel; [2] Especialista en Ciberseguridad — Hitss Perú; [3] Analista de Ciberseguridad (Proyecto temporal) — ON Empresas; [4] Especialista en Ciberseguridad — Hitss Perú; [5] Analista CyberSOC N2 – Residente en Mina Ayacucho (14x7) — ON Empresas; [6] Especialista de Ciberseguridad — SHOUGANG HIERRO PERU S.A.A.; [7] Analista de Ciberseguridad (Unidad Minera Huaraz) — GRUPO ELECTRODATA SAC; [8] JEFE DE CIBERSEGURIDAD — ARSEC PE

## Conversación E · Evidencia escasa y filtros

### AS-R19. «¿Qué ofertas exigen Kubernetes y Excel avanzado?»

- **Tipo:** buscar · **prompts:** decision@6, respuesta@1 · **US$ 0.00170** · 6.4 s · 4533 / 662 tokens
- **Búsqueda:** «ofertas de TI que exigen Kubernetes y Excel avanzado» · filtros {'competencias': ['Kubernetes', 'Excel avanzado']} · 50 ofertas · reformulada: no · relajada: sí · suficiente: sí
- **Marcas {{…}}:** 13 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ filtro competencias = ['Kubernetes', 'Excel avanzado'] (debe incluir Kubernetes, Excel avanzado)
- ✅ relajada = True, suficiente = True, reformulada = None
- ✅ porcentajes escritos por el LLM = ninguno

> Ninguna oferta recuperada confirma que exija simultáneamente :blue-badge[Kubernetes · 20 %] y :blue-badge[Excel avanzado · 34 %]. La búsqueda se realizó sin filtros porque ninguna oferta cumplía exactamente los criterios solicitados.
>
> Las ofertas que sí exigen o mencionan :blue-badge[Excel avanzado · 34 %] son:
>
> - **Analista de Gestión y Gobierno de TI — Confidencial**  :gray-badge[1]: lo señala como indispensable, incluyendo tablas dinámicas, fórmulas avanzadas, modelos financieros y macros. También solicita SAP, gestión presupuestal, análisis CAPEX/OPEX, ITIL y :blue-badge[Power BI · 54 %].
> - **Analista de datos - Power BI + Excel Avanzado — INMOBILIARIA MEDALLO S.A.C.**  :gray-badge[2]: combina :blue-badge[Excel avanzado · 34 %] con :blue-badge[Power BI · 54 %] para elaborar indicadores, dashboards, automatizar reportes y gestionar bases de datos.
> - **People Analytics & HRIS Analyst — NTT DATA**  :gray-badge[3]: incluye :blue-badge[Excel avanzado · 34 %], :blue-badge[Power BI · 54 %], modelado de datos, SAP, Oracle y capacidad de análisis; además, considera SQL o Python como un plus.
> - **Analista de Datos TI — VALTX**  :gray-badge[7]: solicita :blue-badge[Excel avanzado · 34 %] junto con :blue-badge[Power BI · 54 %], :blue-badge[SQL · 30 %], análisis estadístico, BigQuery, GCP, Azure y Python.
>
> Aunque :blue-badge[Kubernetes · 20 %] aparece entre las competencias frecuentes del conjunto recuperado, el contexto no identifica una oferta concreta que lo exija junto con :blue-badge[Excel avanzado · 34 %]. Por ello, no sería correcto atribuir ambos requisitos a una vacante específica.

**Ofertas citadas:** [1] Analista de Gestión y Gobierno de TI — Confidencial; [2] Analista de datos - Power BI + Excel Avanzado — INMOBILIARIA MEDALLO S.A.C.; [3] People Analytics & HRIS Analyst | Power BI | Inglés Avanzado — NTT DATA; [7] Analista de Datos TI — VALTX

### AS-R20. «¿Qué ofertas exigen Python a nivel avanzado?»

- **Tipo:** buscar · **prompts:** decision@6, respuesta@1 · **US$ 0.00188** · 5.7 s · 5441 / 663 tokens
- **Búsqueda:** «ofertas de TI que exigen Python a nivel avanzado» · filtros {'competencias': ['Python'], 'niveles': ['avanzado']} · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 8 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ filtro competencias = ['Python'] (debe incluir Python)
- ✅ filtro niveles = ['avanzado'] (debe incluir avanzado)
- ✅ porcentajes escritos por el LLM = ninguno

> La oferta que confirma con mayor claridad un dominio avanzado de :blue-badge[Python · 100 %] es:
>
> - **Analista Senior de Inteligencia y Analítica Avanzado — Mibanco**  :gray-badge[3]: exige dominio de :blue-badge[Python · 100 %] y SQL para análisis, procesamiento de datos, automatización y modelamiento, ambos señalados como indispensables. Además, solicita conocimientos de Machine Learning, evaluación de modelos, validación, backtesting y selección de variables.
>
> También hay ofertas que piden un dominio sólido de :blue-badge[Python · 100 %], aunque el fragmento no usa literalmente la expresión “nivel avanzado”:
>
> - **Analista desarrollador SIGE - Semi senior — METASIL SAC**  :gray-badge[4]: requiere dominio de :blue-badge[Python · 100 %], SQL, JavaScript y Git, además de experiencia en desarrollo de sistemas de gestión y manejo de servidores Linux.
> - **Technical Product Owner Data Platform — FARMACIAS PERUANAS**  :gray-badge[5]: menciona :blue-badge[Python · 100 %] y SQL avanzado; el calificativo “avanzado” aparece asociado explícitamente a SQL, por lo que no confirma por sí solo un nivel avanzado de :blue-badge[Python · 100 %].
> - **DATA ENGINEER- PYTHON/ETL/GCP — VALTX**  :gray-badge[8]: el puesto está enfocado en :blue-badge[Python · 100 %], ETL, BigQuery, SQL, Data Warehouse, Airflow y GCP, pero el fragmento disponible no especifica el nivel.
>
> En **IA Engineer Senior**  :gray-badge[2] y **Backend Semi Senior**  :gray-badge[6] también se solicita :blue-badge[Python · 100 %], pero el contexto no detalla que sea avanzado. La oferta de **Analista Programador Web Senior**  :gray-badge[7] lo contempla para automatización, RPA o scraping como un plus valorado, no como requisito.

**Ofertas citadas:** [2] IA Engineer Senior — Bluetab Solutions; [3] Analista Senior de Inteligencia y Analítica Avanzado — Mibanco; [4] Analista desarrollador SIGE - Semi senior — METASIL SAC; [5] Technical Product Owner Data Platform — FARMACIAS PERUANAS; [6] Backend Semi Senior — CSTI Corp; [7] ANALISTA PROGRAMADOR WEB SENIOR — Confidencial; [8] DATA ENGINEER- PYTHON/ETL/GCP — VALTX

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
