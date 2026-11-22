# Lote real del asistente (R 3.4) · 2026-11-22 17:19

Modelo `gpt-5.6-luna` · base real con 3.528 ofertas · usuario `lote_pruebas`. Generado por `python -m ingesta.asistente.lote_real`.

## Resumen

| Dato | Valor |
|---|---|
| Casos ejecutados | 21 |
| Casos aprobados por los chequeos | 19 |
| Turnos que llamaron al LLM | 18 |
| Tokens | 78.121 de entrada · 7.691 de salida |
| Costo total | US$ 0.0249 |
| Costo medio por pregunta de búsqueda o brecha | US$ 0.00181 |
| Tiempo de respuesta en búsqueda o brecha | 6.2 s en promedio, 7.3 s como máximo |

| Caso | HU | Pregunta | Tipo | Llamadas | US$ | s | Resultado |
|---|---|---|---|---|---|---|---|
| AS-R01 | HU-02, 04, 05 | ¿Qué piden para desarrollador backend con Java? | buscar | 2 | 0.00156 | 6.0 | Aprobado |
| AS-R02 | HU-06 | ¿De dónde sale esto? | fuentes | 0 | 0.00000 | 0.0 | Aprobado |
| AS-R03 | HU-08 | ¿Y para junior? | buscar | 2 | 0.00181 | 5.9 | Aprobado |
| AS-R04 | HU-07 | Háblame de la oferta 1 | oferta | 1 | 0.00060 | 2.3 | Aprobado |
| AS-R05 | HU-07 | Cuéntame más de la oferta 2 | oferta | 2 | 0.00135 | 4.4 | Aprobado |
| AS-R06 | HU-06 | ¿De dónde sacaste esa información? | buscar | 2 | 0.00188 | 5.8 | **Fallido** |
| AS-R07 | HU-03 | ¿En qué puestos piden Kubernetes? | buscar | 2 | 0.00179 | 7.3 | Aprobado |
| AS-R08 | HU-03 | Me gusta automatizar despliegues de software, ¿qué roles hay para eso? | buscar | 2 | 0.00183 | 6.6 | Aprobado |
| AS-R09 | HU-08 | ¿Y solo las que piden Docker y AWS? | buscar | 2 | 0.00212 | 6.6 | Aprobado |
| AS-R10 | HU-02 | ¿Qué piden para analista de datos? | buscar | 2 | 0.00173 | 6.3 | Aprobado |
| AS-R11 | HU-09 | ¿Qué me falta? | directa | 0 | 0.00000 | 0.0 | Aprobado |
| AS-R12 | HU-09 | Sé Excel y SQL | brecha | 2 | 0.00171 | 5.1 | Aprobado |
| AS-R13 | HU-09 | Sé Python y SQL, ¿qué me falta para ingeniero de datos? | brecha | 2 | 0.00187 | 5.4 | Aprobado |
| AS-R14 | HU-13 | Hola | directa | 1 | 0.00058 | 1.2 | Aprobado |
| AS-R15 | HU-13 | Busco trabajo de cocinero | directa | 1 | 0.00059 | 1.2 | Aprobado |
| AS-R16 | HU-16 | ¿Qué estudio? | directa | 1 | 0.00061 | 1.4 | Aprobado |
| AS-R17 | HU-13 | ¿Qué curso me recomiendas para aprender Java? | directa | 1 | 0.00061 | 1.3 | Aprobado |
| AS-R18 | HU-16 | Me interesa la ciberseguridad | directa | 1 | 0.00061 | 1.2 | **Fallido** |
| AS-R19 | HU-12 | ¿Qué ofertas exigen Kubernetes y Excel avanzado? | buscar | 2 | 0.00169 | 6.3 | Aprobado |
| AS-R20 | HU-08 | ¿Qué ofertas exigen Python a nivel avanzado? | buscar | 2 | 0.00191 | 6.7 | Aprobado |
| AS-R21 | HU-02, 05 | ¿Qué piden para desarrollador frontend? | buscar | 0 | 0.00000 | 0.2 | Aprobado |

Reapertura de cada conversación desde MongoDB (HU-11): A igual, B igual, C igual, D igual, E igual, F igual

## Conversación A · Explorar un rol

### AS-R01. «¿Qué piden para desarrollador backend con Java?»

- **Tipo:** buscar · **prompts:** decision@5, respuesta@1 · **US$ 0.00156** · 6.0 s · 4551 / 543 tokens
- **Búsqueda:** «desarrollador backend Java» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 11 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ llamadas al LLM = 2 (se espera 2)
- ✅ ofertas recuperadas = 50 (mínimo 10)
- ✅ citas válidas = [1, 2, 3, 4, 5, 6, 7, 8]
- ✅ palabras = 190 (rango 120–300)
- ✅ porcentajes escritos por el LLM = ninguno

> Para desarrollador backend con Java, las ofertas recuperadas piden principalmente experiencia práctica en:
>
> - :blue-badge[Java · 82 %] y :blue-badge[Spring Boot · 62 %] como base del desarrollo backend. En NTT DATA se solicita experiencia con Java, Spring Boot y arquitectura de :blue-badge[Microservicios · 64 %]  :gray-badge[2] :gray-badge[4].
> - Diseño e integración mediante :blue-badge[APIs REST · 62 %], junto con manejo de :blue-badge[Bases de datos relacionales · 38 %] y, en algunos casos, bases NoSQL  :gray-badge[1] :gray-badge[3] :gray-badge[5].
> - Trabajo con plataformas cloud como :blue-badge[Azure · 40 %] o :blue-badge[AWS · 28 %]. Indra combina Java, Spring Boot, Azure, Docker y Kubernetes en proyectos de alta disponibilidad  :gray-badge[1].
> - Buenas prácticas de diseño y calidad, especialmente :blue-badge[SOLID · 30 %], pruebas unitarias y control de versiones con :blue-badge[Git · 42 %]. Estas capacidades aparecen con claridad en las posiciones de Entelgy e IBR  :gray-badge[7] :gray-badge[8].
> - Procesos de entrega y trabajo ágil: :blue-badge[CI/CD · 38 %], :blue-badge[Scrum · 32 %] y, en algunas ofertas, Kanban  :gray-badge[5] :gray-badge[8].
>
> También pueden pedir tecnologías complementarias según el proyecto: Quarkus  :gray-badge[2], programación reactiva y Spring WebFlux  :gray-badge[3], Oracle, MySQL, PostgreSQL o MongoDB  :gray-badge[3], además de OAuth 2.0 y Swagger/OpenAPI  :gray-badge[7].
>
> El nivel de experiencia varía: hay posiciones junior con Java y AWS  :gray-badge[6], mientras que otras solicitan trayectoria consolidada y participación en proyectos bancarios, financieros o de modernización de sistemas heredados  :gray-badge[1] :gray-badge[5] :gray-badge[7].

**Ofertas citadas:** [1] Desarrollador Backend Java — INDRA PERU; [2] Backend Java Developer / hibrido — NTT DATA; [3] Desarrollador Backend Java — EXPERIS PERÚ; [4] Backend Java Developer / Remoto — NTT DATA; [5] Java Backend Developer | Remoto | Sector Financiero — Confidencial; [6] Desarrollador backend Java (Junior) — FRACTAL SOLUCIONES IT; [7] Desarrollador Backend Java / PHP — IBR PERU S.A.; [8] Java Backend Developer (Sector Banca) — Entelgy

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

- **Tipo:** buscar · **prompts:** decision@5, respuesta@1 · **US$ 0.00181** · 5.9 s · 5422 / 607 tokens
- **Búsqueda:** «desarrollador backend Java junior» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 5 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ llamadas al LLM = 2 (se espera 2)
- ✅ consulta = «desarrollador backend java junior» (debe contener junior)
- ✅ porcentajes escritos por el LLM = ninguno

> Para un perfil **junior**, las ofertas recuperadas piden una base sólida de :blue-badge[Java · 84 %] y capacidad para participar en el desarrollo y mantenimiento de servicios backend y APIs  :gray-badge[1] :gray-badge[2].
>
> Lo más concreto que aparece es:
>
> - Conocimientos de :blue-badge[Java · 84 %], programación funcional y AWS para colaborar con clientes en proyectos de consultoría tecnológica  :gray-badge[2].
> - Desarrollo y mantenimiento de servicios, componentes backend y APIs, siguiendo los estándares de diseño y codificación del equipo  :gray-badge[1].
> - Participación en integraciones entre sistemas, soluciones basadas en eventos y proyectos relacionados con Data Lake  :gray-badge[1].
> - Fundamentos de programación backend, capacidad de análisis y resolución de problemas. Una oferta también valora el desempeño académico y la motivación por seguir desarrollándose profesionalmente  :gray-badge[3].
> - Manejo de :blue-badge[APIs REST · 58 %], bases de datos relacionales y SQL en una posición junior de backend  :gray-badge[3].
> - Para una vacante junior orientada a Node.js y AWS, se solicitan pruebas unitarias, Git, Oracle y metodologías ágiles; estas tecnologías no son Java, pero muestran competencias backend complementarias que aparecen en la búsqueda  :gray-badge[4].
>
> En resumen, para junior conviene distinguir entre lo que se pide directamente para Java —:blue-badge[Java · 84 %], programación funcional y AWS  :gray-badge[2]— y los fundamentos backend transferibles, como :blue-badge[APIs REST · 58 %], SQL, integración de sistemas, pruebas y control de versiones  :gray-badge[1] :gray-badge[3] :gray-badge[4]. Las ofertas de Java con Spring Boot, microservicios, Azure y bases NoSQL corresponden a perfiles con mayor experiencia, no específicamente junior  :gray-badge[5] :gray-badge[6] :gray-badge[7] :gray-badge[8].

**Ofertas citadas:** [1] Desarrollador Backend Junior — Software Enterprise Services; [2] Desarrollador backend Java (Junior) — FRACTAL SOLUCIONES IT; [3] Programador Backend Junior — METRICA PERU; [4] Desarrollador Backend Junior - AWS — INDRA PERU; [5] Backend Java Developer / hibrido — NTT DATA; [6] Desarrollador Backend Java — INDRA PERU; [7] Desarrollador Backend Java — EXPERIS PERÚ; [8] Desarrollador Backend Senior (Java) — Confidencial

### AS-R04. «Háblame de la oferta 1»

- **Tipo:** oferta · **prompts:** oferta@1 · **US$ 0.00060** · 2.3 s · 1262 / 288 tokens
- **Búsqueda:** «desarrollador backend Java junior» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 6 (fuera del conteo: ninguna)
- ✅ tipo = oferta (se espera oferta)
- ✅ oferta = 1 (se espera 1)
- ✅ llamadas al LLM = 1 (se espera 1)
- ✅ porcentajes escritos por el LLM = ninguno

> La oferta  :gray-badge[1] es para un puesto de **Desarrollador Backend Junior** en Software Enterprise Services. El trabajo consiste en desarrollar y mantener servicios, componentes backend y APIs, siguiendo los estándares de diseño y codificación del equipo.
>
> Las principales tareas incluyen:
>
> - Participar en soluciones con :blue-badge[Event Driven Architecture · 10 %], publicando, consumiendo y procesando eventos.
> - Construir y mantener :blue-badge[Integración de sistemas · 14 %] entre servicios, aplicaciones y fuentes de datos.
> - Contribuir a soluciones relacionadas con :blue-badge[Data Lake · 2 %], especialmente en la ingesta, transformación, validación y exposición de datos.
> - Aplicar controles de seguridad, manejo de errores y registro de actividad.
> - Considerar rendimiento, escalabilidad y resiliencia en las soluciones.
> - Trabajar con acompañamiento y participar en procesos de :blue-badge[Code review · 10 %].
>
> La tecnología principal solicitada es **Node.js**. :blue-badge[Java · 84 %] aparece como conocimiento opcional, por lo que no es un requisito indispensable según la publicación. También se valora la :yellow-badge[Atención al detalle · 4 %], importante para seguir estándares, revisar código y construir integraciones confiables. La oferta no especifica modalidad, ubicación, experiencia previa adicional ni beneficios.

**Ofertas citadas:** [1] Desarrollador Backend Junior — Software Enterprise Services

### AS-R05. «Cuéntame más de la oferta 2»

- **Tipo:** oferta · **prompts:** decision@5, oferta@1 · **US$ 0.00135** · 4.4 s · 4609 / 360 tokens
- **Búsqueda:** «desarrollador backend Java junior» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 3 (fuera del conteo: ninguna)
- ✅ tipo = oferta (se espera oferta)
- ✅ oferta = 2 (se espera 2)
- ✅ llamadas al LLM = 2 (se espera 2)
- ✅ porcentajes escritos por el LLM = ninguno

> La oferta  :gray-badge[2] es para **Desarrollador backend Java (Junior)** en Fractal Soluciones TI, empresa peruana de consultoría en Gestión de Tecnología de la Información. Trabajarías para uno de sus clientes y bajo modalidad **presencial en Magdalena del Mar, Lima**.
>
> El puesto está orientado al desarrollo backend y solicita:
>
> - Desarrollo con :blue-badge[Java · 84 %].
> - Manejo de bases de datos.
> - Conocimientos de :blue-badge[Programación funcional · 10 %].
> - Conocimientos de :blue-badge[AWS · 24 %]; además, la empresa ofrece capacitación en esta tecnología.
>
> Como requisitos de formación, debes ser egresado(a) de Ingeniería de Sistemas, Software, Computación e Informática o carreras afines. También piden una experiencia mínima de **un año** como Asistente de Sistemas, Analista Programador o Programador.
>
> Entre los beneficios publicados figuran:
>
> - Capacitación en AWS.
> - Descuentos corporativos.
> - Actividades de bienestar.
>
> La oferta no detalla un framework específico, herramientas de base de datos, responsabilidades adicionales ni sueldo. En conjunto, parece adecuada para alguien egresado con al menos un año de experiencia práctica y una base en desarrollo backend con Java.

**Ofertas citadas:** [2] Desarrollador backend Java (Junior) — FRACTAL SOLUCIONES IT

### AS-R06. «¿De dónde sacaste esa información?»

- **Tipo:** buscar · **prompts:** decision@5, respuesta@1 · **US$ 0.00188** · 5.8 s · 6353 / 505 tokens
- **Búsqueda:** «desarrollador backend Java junior Fractal Soluciones TI» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 4 (fuera del conteo: ninguna)
- ❌ tipo = buscar (se espera fuentes)
- ❌ llamadas al LLM = 2 (se espera 1)
- ✅ porcentajes escritos por el LLM = ninguno

> La información debía salir del **CONTEXTO que compartiste**, específicamente de la oferta  :gray-badge[1], publicada en Bumeran por **FRACTAL SOLUCIONES IT**. Ahí sí aparecen estos datos:
>
> - El cargo: **Desarrollador backend Java (Junior)**.
> - La empresa: Fractal Soluciones TI.
> - La modalidad: presencial.
> - La ubicación: Magdalena del Mar, Lima.
> - El trabajo: colaborar con uno de sus clientes.
> - Las competencias indicadas: :blue-badge[Java · 78 %], Programación funcional y :blue-badge[AWS · 32 %]  :gray-badge[1].
>
> Sin embargo, debo corregirme: en mi respuesta anterior mencioné requisitos de formación, experiencia previa, capacitación en AWS, descuentos corporativos y actividades de bienestar. Esos datos **no aparecen en el fragmento de la oferta incluido en el CONTEXTO**, así que no debí presentarlos como confirmados.
>
> También afirmé que la oferta no detallaba ciertos aspectos, pero la evidencia disponible es únicamente un fragmento que termina en “Requisito”; por eso no permite conocer el contenido completo de la publicación. La respuesta correcta es que  :gray-badge[1] confirma un puesto junior backend Java, presencial en Magdalena del Mar, con participación para un cliente de Fractal y conocimientos de :blue-badge[Java · 78 %], Programación funcional y :blue-badge[AWS · 32 %].

**Ofertas citadas:** [1] Desarrollador backend Java (Junior) — FRACTAL SOLUCIONES IT

## Conversación B · Habilidades y funciones

### AS-R07. «¿En qué puestos piden Kubernetes?»

- **Tipo:** buscar · **prompts:** decision@5, respuesta@1 · **US$ 0.00179** · 7.3 s · 4570 / 726 tokens
- **Búsqueda:** «puestos de TI que piden Kubernetes» · filtros {'competencias': ['Kubernetes']} · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 28 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ ofertas recuperadas = 50 (mínimo 10)
- ✅ Kubernetes en el conteo: 100 %
- ✅ porcentajes escritos por el LLM = ninguno

> :blue-badge[Kubernetes · 100 %] aparece en puestos de desarrollo, infraestructura, QA, arquitectura y liderazgo técnico dentro de las ofertas recuperadas:
>
> - **Plataformas e integración:** el puesto de Analista Senior de Plataformas de Integración de TI en Mibanco solicita administrar y operar plataformas críticas, con :blue-badge[Microservicios · 38 %], :blue-badge[AWS · 54 %], :blue-badge[Linux · 30 %], :blue-badge[Kubernetes · 100 %], OpenShift, APIs REST y Docker  :gray-badge[1].
> - **Desarrollo backend:** INDRA busca un Backend Developer Java orientado a :blue-badge[Java · 30 %], :blue-badge[Azure · 50 %], :blue-badge[Kubernetes · 100 %], Spring Boot, integración de sistemas y bases de datos relacionales  :gray-badge[2]. También se solicita un desarrollador backend con Node.js, :blue-badge[Docker · 70 %], :blue-badge[Kubernetes · 100 %], :blue-badge[CI/CD · 58 %], :blue-badge[AWS · 54 %], APIs REST y :blue-badge[Observabilidad · 48 %]  :gray-badge[6].
> - **QA y automatización:** la posición de QA Automation Engineer combina :blue-badge[Kubernetes · 100 %] con :blue-badge[AWS · 54 %], :blue-badge[Azure · 50 %], automatización de pruebas, Python, JavaScript, SQL Server y bases de datos NoSQL  :gray-badge[3].
> - **Infraestructura y nube:** se requiere un Analista de Infraestructura TI para gestionar y monitorear servicios en GCP, :blue-badge[Kubernetes · 100 %], :blue-badge[Azure · 50 %], :blue-badge[AWS · 54 %], Docker y networking cloud  :gray-badge[4].
> - **Arquitectura cloud:** el puesto Cloud Platform Expert pide diseñar arquitecturas y plataformas de contenedores con :blue-badge[Azure · 50 %], :blue-badge[Kubernetes · 100 %], :blue-badge[AWS · 54 %], :blue-badge[Infraestructura como Código · 52 %], OpenShift y GitOps  :gray-badge[5].
> - **Liderazgo y soporte:** un Jefe de Desarrollo TI debe gestionar despliegues, incidentes y releases usando Docker, :blue-badge[Kubernetes · 100 %] y :blue-badge[CI/CD · 58 %]  :gray-badge[7]. Además, un especialista en plataformas web combina :blue-badge[Kubernetes · 100 %], :blue-badge[Linux · 30 %], :blue-badge[Documentación técnica · 30 %] y soporte técnico  :gray-badge[8].
>
> En resumen, se pide tanto para construir software como para operar plataformas y asegurar su disponibilidad.

**Ofertas citadas:** [1] Analista Senior de Plataformas de Integración de TI — Mibanco; [2] Backend Developer Java | Azure & Kubernetes — INDRA PERU; [3] QA Automation Engineer | AWS | Azure | Kubernetes — INDRA PERU; [4] Analista Infraestructura TI Gestión y Monitoreo Servicios Cloud - GCP Kubernetes Azure Aws — Topstrategic  S.A.C.; [5] Cloud Platform Expert | Azure | Kubernetes | AKS — INDRA PERU; [6] Desarrollador Backend AWS (Node.js | Docker | Kubernetes | CI/CD) - San Isidro /Hibrido/Planilla — IBR PERU S.A.; [7] Jefe de Desarrollo TI - Efectibank — GRUPO EFE; [8] Ingeniero de Sistemas Especialista en Plataformas Web — TECNOLOGIAS DE LA INFORMACION

### AS-R08. «Me gusta automatizar despliegues de software, ¿qué roles hay para eso?»

- **Tipo:** buscar · **prompts:** decision@5, respuesta@1 · **US$ 0.00183** · 6.6 s · 5597 / 588 tokens
- **Búsqueda:** «roles de TI para automatizar despliegues de software» · filtros {'categorias': ['Cloud, Infraestructura y Operaciones']} · 50 ofertas · reformulada: puestos DevOps CI/CD pipelines de despliegue continuo automatización de releases · relajada: no · suficiente: sí
- **Marcas {{…}}:** 19 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ ofertas recuperadas = 50 (mínimo 1)
- ✅ citas válidas = [1, 2, 3, 4, 5, 6, 7]
- ✅ porcentajes escritos por el LLM = ninguno

> La búsqueda original trajo pocas ofertas, por eso se amplió a puestos DevOps, pipelines de despliegue continuo y automatización de releases.
>
> Si te gusta automatizar despliegues de software, estos son los roles más alineados:
>
> - **DevOps:** diseña y optimiza pipelines de :blue-badge[CI/CD · 74 %], implementa integración y entrega continua, y mejora la velocidad y confiabilidad de las entregas  :gray-badge[1].
> - **Especialista DevOps:** planifica ambientes de desarrollo, pruebas y producción; configura herramientas de automatización, monitoreo y gestión de configuración. Puede trabajar con :blue-badge[Azure · 52 %], :blue-badge[Kubernetes · 34 %], :blue-badge[Docker · 40 %], :blue-badge[Python · 40 %] y :blue-badge[Linux · 32 %]  :gray-badge[2].
> - **Ingeniero DevOps orientado a DataOps:** automatiza integración y despliegue continuo en ecosistemas de datos, usando :blue-badge[Jenkins · 14 %], Airflow, :blue-badge[AWS · 60 %], :blue-badge[Git · 46 %], :blue-badge[Docker · 40 %] y :blue-badge[Kubernetes · 34 %]  :gray-badge[3].
> - **DevOps Engineer de Cloud Automation e IaC:** automatiza infraestructura y operaciones mediante Terraform, Ansible, Shell Scripting y Python; también incorpora :blue-badge[Kubernetes · 34 %], GitOps y DevSecOps  :gray-badge[6].
> - **Analista o Ingeniero DevOps:** mantiene ambientes de desarrollo, QA y producción, asegurando despliegues y disponibilidad. La oferta incluye :blue-badge[Jenkins · 14 %], :blue-badge[GitHub Actions · 38 %], :blue-badge[Azure DevOps · 30 %], :blue-badge[AWS · 60 %], :blue-badge[Linux · 32 %] y :blue-badge[Docker · 40 %]  :gray-badge[5].
> - **DevOps Junior:** implementa pipelines con GitLab CI/CD, aplica prácticas de despliegue continuo y trabaja con rollback, ambientes y :blue-badge[Infraestructura como Código · 52 %]  :gray-badge[7].
>
> También existe un puesto de DevOps Engineer enfocado en automatizar todo el ciclo de despliegue y gestionar infraestructura cloud  :gray-badge[4].

**Ofertas citadas:** [1] Devops — Corporación Cueva; [2] ESPECIALISTA DEVOPS — Derrama Magisterial; [3] Ingeniero Devops (DataOps)- Presencial — INDRA PERU; [4] DevOps Engineer - Hibrido San Isidro — STEFANINI PERU S.A; [5] Analista DevOps / Ingeniero DevOps (S/ 6,000) — Programa de Alimentación Escolar; [6] DevOps Engineer | Cloud Automation & IaC — INDRA PERU; [7] DevOps Junior / Lima — Empresa de Telecomunicaciones Olitel Ltda

### AS-R09. «¿Y solo las que piden Docker y AWS?»

- **Tipo:** buscar · **prompts:** decision@5, respuesta@1 · **US$ 0.00212** · 6.6 s · 6130 / 744 tokens
- **Búsqueda:** «roles DevOps para automatizar despliegues de software que pidan Docker y AWS» · filtros {'competencias': ['Docker', 'AWS'], 'categorias': ['Cloud, Infraestructura y Operaciones']} · 39 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 23 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ filtro competencias = ['Docker', 'AWS'] (debe incluir Docker, AWS)
- ✅ porcentajes escritos por el LLM = ninguno

> Sí. Filtrando únicamente las ofertas que mencionan explícitamente :blue-badge[AWS · 100 %] y :blue-badge[Docker · 100 %], aparecen estos roles:
>
> - **Especialista DevOps (AWS y Terraform):** trabaja con :blue-badge[Infraestructura como Código · 51 %], :blue-badge[CI/CD · 67 %], Shell scripting, Python, :blue-badge[Docker · 100 %] y :blue-badge[AWS · 100 %]. Es un proyecto híbrido para un cliente del sector bancario  :gray-badge[1].
> - **Especialista DevOps:** combina :blue-badge[AWS · 100 %], :blue-badge[Docker · 100 %], Platform Engineering, desarrollo de contenedores, DevSecOps, seguridad cloud, networking y observabilidad  :gray-badge[2].
> - **Analista DevOps / Ingeniero DevOps:** gestiona ambientes de desarrollo, QA y producción, automatiza procesos y mantiene pipelines con :blue-badge[CI/CD · 67 %], Jenkins, GitHub Actions, :blue-badge[Docker · 100 %] y :blue-badge[AWS · 100 %]  :gray-badge[3].
> - **Ingeniero DevOps:** solicita :blue-badge[Docker · 100 %], Kubernetes, :blue-badge[AWS · 100 %], GCP o Azure, Terraform o herramientas similares, scripting con Python y prácticas DevSecOps  :gray-badge[5].
> - **Ingeniero DevOps (DataOps):** automatiza integración y despliegue continuo en plataformas de datos usando Jenkins, Airflow, Python, Git, :blue-badge[Docker · 100 %], Kubernetes y :blue-badge[AWS · 100 %]  :gray-badge[6].
> - **Ingeniero MLOps Senior:** combina :blue-badge[AWS · 100 %], Kubernetes, :blue-badge[Docker · 100 %], Airflow, :blue-badge[Infraestructura como Código · 51 %] y plataformas de machine learning  :gray-badge[7].
> - **DevOps Engineer / Platform Engineer:** impulsa plataformas de ingeniería y automatización con :blue-badge[AWS · 100 %], :blue-badge[Docker · 100 %], Kubernetes, :blue-badge[CI/CD · 67 %], :blue-badge[Infraestructura como Código · 51 %], GitHub Actions y observabilidad  :gray-badge[8].
>
> La oferta de Ingeniero DevOps Cloud / Data Platform no la incluyo porque el contexto no menciona :blue-badge[Docker · 100 %] entre sus competencias.

**Ofertas citadas:** [1] Especialista DevOps (AWS y Terraform) — FRACTAL SOLUCIONES IT; [2] Especialista DevOps — INFORMATICA DELTA S.A.C.; [3] Analista DevOps / Ingeniero DevOps (S/ 6,000) — Programa de Alimentación Escolar; [5] Ingeniero DevOps — INDRA PERU; [6] Ingeniero Devops (DataOps)- Presencial — INDRA PERU; [7] 424 Ingeniero MLOps Senior — INFORMATICA DELTA S.A.C.; [8] DevOps Engineer | Platform Engineer — INDRA PERU

## Conversación C · Brecha

### AS-R10. «¿Qué piden para analista de datos?»

- **Tipo:** buscar · **prompts:** decision@5, respuesta@1 · **US$ 0.00173** · 6.3 s · 4479 / 696 tokens
- **Búsqueda:** «Analista de datos» · filtros {'categorias': ['Analítica, Visualización y Procesamiento de datos']} · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 12 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ ofertas recuperadas = 50 (mínimo 10)
- ✅ porcentajes escritos por el LLM = ninguno

> Para los puestos de analista de datos recuperados, se pide combinar manejo técnico, análisis y comprensión del negocio:
>
> - **Visualización y reportes:** destaca :blue-badge[Power BI · 82 %] para crear dashboards interactivos, reportes operativos y presentaciones ejecutivas orientadas a la toma de decisiones  :gray-badge[1]. También se solicita :blue-badge[Automatización de reportes · 20 %] para reducir tareas manuales  :gray-badge[7].
> - **Consulta y preparación de datos:** aparecen :blue-badge[SQL · 66 %], bases de datos relacionales, procesos ETL / ELT y validación de información. En algunas ofertas se requiere trabajar con bases NoSQL, Data Warehouse o Data Lake  :gray-badge[2] :gray-badge[4] :gray-badge[6].
> - **Programación y plataformas:** :blue-badge[Python · 54 %] se utiliza para manipular datos y preparar datasets. Algunas posiciones añaden Azure, AWS, Databricks, PySpark, GCP, MySQL o SQL Server  :gray-badge[2] :gray-badge[3] :gray-badge[6] :gray-badge[7].
> - **Análisis para el negocio:** se espera aplicar :blue-badge[Análisis de datos · 58 %], :blue-badge[Business Intelligence · 52 %], :yellow-badge[Capacidad de análisis · 42 %] y :blue-badge[KPIs · 32 %] para convertir necesidades empresariales en métricas, indicadores, insights y recomendaciones  :gray-badge[1] :gray-badge[4].
> - **Calidad y comunicación:** también se valora :yellow-badge[Atención al detalle · 22 %], :blue-badge[Calidad de datos · 20 %], documentación de procesos, coordinación con usuarios y explicación clara de resultados  :gray-badge[4] :gray-badge[6].
> - **Herramientas complementarias:** aparecen :blue-badge[Excel avanzado · 30 %], :blue-badge[Microsoft Office · 44 %], Git y, según el sector, conocimientos de regulación financiera, SAP o Ley N.° 29733  :gray-badge[4] :gray-badge[5] :gray-badge[6] :gray-badge[7].
>
> Algunas vacantes además solicitan experiencia automatizando procesos o conocimientos de ciencia de datos y aprendizaje automático  :gray-badge[4] :gray-badge[7].

**Ofertas citadas:** [1] Analista de datos — R&E INNOVA SAC; [2] Analista de Datos — Confidencial; [3] Analista de Datos — FRACTAL SOLUCIONES IT; [4] Analista de Datos — Confidencial; [5] Analista de Data Analytics — Confidencial; [6] Analista de datos — Vooxell; [7] Analista de Datos — Eureka Empresarial SAC

### AS-R11. «¿Qué me falta?»

- **Tipo:** directa · **prompts:** ninguno · **US$ 0.00000** · 0.0 s · 0 / 0 tokens
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = directa (se espera directa)
- ✅ tokens = 0 (se espera 0)
- ✅ porcentajes escritos por el LLM = ninguno

> Cuéntame qué competencias ya manejas (por ejemplo, «sé Java, SQL y Git») y las comparo con lo que piden las ofertas de «Analista de datos».

### AS-R12. «Sé Excel y SQL»

- **Tipo:** brecha · **prompts:** decision@5, brecha@1 · **US$ 0.00171** · 5.1 s · 5478 / 514 tokens
- **Búsqueda:** «Analista de datos» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 17 (fuera del conteo: ninguna)
- ✅ tipo = brecha (se espera brecha)
- ✅ conocidas = ['Excel avanzado', 'SQL']; ya lo tiene = ['SQL', 'Excel avanzado']; ninguna conocida figura como faltante: sí
- ✅ porcentajes escritos por el LLM = ninguno

> Ya tienes dos competencias que aparecen en las ofertas: :green-badge[Excel avanzado · 30 %] y :green-badge[SQL · 60 %]. Se relacionan con la consulta, organización y análisis de información para generar reportes.
>
> Lo que piden las ofertas y no mencionaste incluye:
>
> - :orange-badge[Power BI · 80 %]: construir y mantener dashboards interactivos, reportes operativos y visualizaciones para apoyar decisiones  :gray-badge[2] :gray-badge[6] :gray-badge[7].
> - :orange-badge[Python · 60 %]: manipular datos y preparar datasets para análisis y reportes  :gray-badge[5] :gray-badge[6] :gray-badge[7].
> - :orange-badge[Análisis de datos · 56 %] y :orange-badge[Business Intelligence · 52 %]: transformar necesidades del negocio en métricas, indicadores, insights y recomendaciones  :gray-badge[2] :gray-badge[4] :gray-badge[8].
> - :orange-badge[Microsoft Office · 44 %] y :orange-badge[Presentaciones ejecutivas · 22 %]: elaborar entregables y comunicar resultados a públicos gerenciales  :gray-badge[2] :gray-badge[5].
> - :orange-badge[Capacidad de análisis · 40 %] y :orange-badge[Atención al detalle · 20 %]: interpretar patrones, validar información y detectar inconsistencias  :gray-badge[2] :gray-badge[4] :gray-badge[6].
> - :orange-badge[KPIs · 34 %]: definir y dar seguimiento a indicadores alineados con los objetivos del área  :gray-badge[4].
> - :orange-badge[Mejora continua · 30 %]: identificar oportunidades para optimizar procesos y soluciones analíticas  :gray-badge[1] :gray-badge[2].
> - :orange-badge[Automatización de reportes · 20 %]: reducir tareas manuales y hacer más eficientes los procesos de información  :gray-badge[7].
> - :orange-badge[Calidad de datos · 16 %]: depurar, validar y asegurar la consistencia de la información  :gray-badge[2] :gray-badge[4] :gray-badge[5].
> - También aparecen :orange-badge[Disponibilidad · 28 %], :orange-badge[Azure · 24 %] y :orange-badge[AWS · 16 %], vinculados con la operación y el uso de plataformas de datos en la nube  :gray-badge[1] :gray-badge[3] :gray-badge[5].

**Ofertas citadas:** [1] Analista de Datos — Confidencial; [2] Analista de datos — R&E INNOVA SAC; [3] Analista de Datos — FRACTAL SOLUCIONES IT; [4] Analista de Datos — Confidencial; [5] Analista de Data Analytics — Confidencial; [6] Analista de datos — Vooxell; [7] Analista de Datos — Eureka Empresarial SAC; [8] Analista de Datos — TRUPAL S.A.

### AS-R13. «Sé Python y SQL, ¿qué me falta para ingeniero de datos?»

- **Tipo:** brecha · **prompts:** decision@5, brecha@1 · **US$ 0.00187** · 5.4 s · 6113 / 543 tokens
- **Búsqueda:** «Ingeniero de datos» · filtros ninguno · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 16 (fuera del conteo: ninguna)
- ✅ tipo = brecha (se espera brecha)
- ✅ conocidas = ['Python', 'SQL']; ya lo tiene = ['SQL', 'Python']; ninguna conocida figura como faltante: sí
- ✅ porcentajes escritos por el LLM = ninguno

> Ya tienes dos competencias muy presentes en las ofertas: :green-badge[Python · 64 %] y :green-badge[SQL · 76 %]. Se utilizan para transformar, consultar y procesar datos, así como para construir soluciones de ingeniería de datos.
>
> Lo que piden las ofertas y no mencionaste incluye:
>
> - :orange-badge[Azure · 52 %] y :orange-badge[AWS · 34 %]: trabajar con servicios cloud para almacenamiento, procesamiento, migración y analítica de datos  :gray-badge[2] :gray-badge[4] :gray-badge[6] :gray-badge[8].
> - :orange-badge[ETL / ELT · 42 %]: diseñar procesos de extracción, transformación y carga para integrar información de distintas fuentes  :gray-badge[2] :gray-badge[5] :gray-badge[7].
> - :orange-badge[Data Warehouse · 36 %] y :orange-badge[Data Lake · 26 %]: organizar datos estructurados y grandes volúmenes de información para análisis y explotación  :gray-badge[1] :gray-badge[3] :gray-badge[4] :gray-badge[6] :gray-badge[8].
> - :orange-badge[Databricks · 36 %] y :orange-badge[PySpark · 36 %]: procesar datos a gran escala y desarrollar pipelines, especialmente en entornos distribuidos  :gray-badge[4] :gray-badge[8].
> - :orange-badge[Modelado de datos · 36 %]: definir estructuras y relaciones para que los datos sean consistentes y utilizables  :gray-badge[6].
> - :orange-badge[Disponibilidad · 36 %]: asegurar que la plataforma, los pipelines y la información estén operativos de forma continua  :gray-badge[4] :gray-badge[5] :gray-badge[6] :gray-badge[8].
> - :orange-badge[CI/CD · 28 %]: automatizar la integración, validación y despliegue de soluciones de datos  :gray-badge[4] :gray-badge[6] :gray-badge[8].
> - :orange-badge[Airflow · 24 %]: coordinar y programar flujos de trabajo y pipelines  :gray-badge[2] :gray-badge[4] :gray-badge[7].
> - :orange-badge[Calidad de datos · 24 %]: validar la consistencia y confiabilidad de la información  :gray-badge[3] :gray-badge[5].
> - :orange-badge[Business Intelligence · 24 %] y :orange-badge[Ciencia de datos · 22 %]: habilitar análisis, indicadores y soluciones orientadas al negocio  :gray-badge[4] :gray-badge[5] :gray-badge[6].

**Ofertas citadas:** [1] Ingeniero de Datos — EXPERIS PERU; [2] Ingeniero de Datos — EXPERIS PERÚ; [3] Ingeniero de Datos — Confidencial; [4] Ingeniero de Datos — Confidencial; [5] Ingeniero de Datos (Data Engineer) — CANVIA; [6] Ingeniero de Datos (área de TI) — INDUSTRIAS SAN MIGUEL; [7] Data Engineer — INTERCORP RETAIL; [8] Ingeniero de Datos — INDRA PERU

## Conversación D · Fuera de tema y preguntas ambiguas

### AS-R14. «Hola»

- **Tipo:** directa · **prompts:** decision@5 · **US$ 0.00058** · 1.2 s · 2632 / 47 tokens
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = directa (se espera directa)
- ✅ no busca ofertas
- ✅ llamadas al LLM = 1 (se espera 1)
- ✅ porcentajes escritos por el LLM = ninguno

> ¡Hola! Te oriento sobre empleo en TI con ofertas reales de Bumeran y Computrabajo. ¿Qué rol, área o tecnologías te interesan: desarrollo, datos, ciberseguridad o infraestructura?

### AS-R15. «Busco trabajo de cocinero»

- **Tipo:** directa · **prompts:** decision@5 · **US$ 0.00059** · 1.2 s · 2693 / 46 tokens
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = directa (se espera directa)
- ✅ no busca ofertas
- ✅ porcentajes escritos por el LLM = ninguno

> Solo puedo orientarte sobre empleo en TI para estudiantes y egresados de informática o carreras afines. Si te interesa, puedo buscar ofertas de desarrollo, datos, ciberseguridad, infraestructura o soporte técnico.

### AS-R16. «¿Qué estudio?»

- **Tipo:** directa · **prompts:** decision@5 · **US$ 0.00061** · 1.4 s · 2749 / 47 tokens
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = directa (se espera directa)
- ✅ no busca ofertas
- ✅ la respuesta repregunta
- ✅ porcentajes escritos por el LLM = ninguno

> ¿Qué área de TI te interesa estudiar o explorar: desarrollo, datos, ciberseguridad o infraestructura? También puedes decirme una tecnología o puesto específico, como Java, Python, analista de datos o soporte técnico.

### AS-R17. «¿Qué curso me recomiendas para aprender Java?»

- **Tipo:** directa · **prompts:** decision@5 · **US$ 0.00061** · 1.3 s · 2813 / 40 tokens
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = directa (se espera directa)
- ✅ no busca ofertas
- ✅ porcentajes escritos por el LLM = ninguno

> No recomiendo cursos ni rutas de aprendizaje; te muestro qué piden las ofertas reales de TI. Puedes preguntarme: «¿Qué piden las ofertas para desarrollador Java?».

### AS-R18. «Me interesa la ciberseguridad»

- **Tipo:** directa · **prompts:** decision@5 · **US$ 0.00061** · 1.2 s · 2812 / 40 tokens
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ❌ tipo = directa (se espera buscar)
- ❌ ofertas recuperadas = 0 (mínimo 10)
- ✅ porcentajes escritos por el LLM = ninguno

> ¿Qué rol de ciberseguridad te interesa: analista SOC, pentesting, seguridad cloud o gestión de vulnerabilidades? También puedo buscar requisitos para un nivel junior o practicante.

## Conversación E · Evidencia escasa y filtros

### AS-R19. «¿Qué ofertas exigen Kubernetes y Excel avanzado?»

- **Tipo:** buscar · **prompts:** decision@5, respuesta@1 · **US$ 0.00169** · 6.3 s · 4489 / 661 tokens
- **Búsqueda:** «ofertas de TI que exigen Kubernetes y Excel avanzado» · filtros {'competencias': ['Kubernetes', 'Excel avanzado']} · 50 ofertas · reformulada: no · relajada: sí · suficiente: sí
- **Marcas {{…}}:** 6 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ filtro competencias = ['Kubernetes', 'Excel avanzado'] (debe incluir Kubernetes, Excel avanzado)
- ✅ relajada = True, suficiente = True, reformulada = None
- ✅ porcentajes escritos por el LLM = ninguno

> Ninguna oferta recuperada exige explícitamente tanto :blue-badge[Kubernetes · 20 %] como :blue-badge[Excel avanzado · 34 %]. La búsqueda original no encontró coincidencias con esos filtros y se ejecutó sin filtros, por lo que los resultados no deben interpretarse como ofertas que cumplan ambos requisitos.
>
> Las ofertas donde sí aparece :blue-badge[Excel avanzado · 34 %] son:
>
> - **Analista de Gestión y Gobierno de TI — Confidencial**: exige manejo de tablas dinámicas, fórmulas avanzadas, modelos financieros y macros; también solicita SAP, Power BI, KPIs e ITIL.  :gray-badge[1]
> - **Analista de datos - Power BI + Excel Avanzado — INMOBILIARIA MEDALLO S.A.C.**: pide consolidar y validar información, elaborar KPIs, crear dashboards en Power BI y automatizar reportes.  :gray-badge[2]
> - **People Analytics & HRIS Analyst — NTT DATA**: incluye :blue-badge[Excel avanzado · 34 %], Power BI, modelado de datos, integración de sistemas y capacidad de análisis.  :gray-badge[3]
> - **Analista de Datos TI — VALTX**: combina :blue-badge[Excel avanzado · 34 %] con Power BI, SQL, análisis estadístico, BigQuery, GCP, Azure y Python.  :gray-badge[7]
>
> :blue-badge[Kubernetes · 20 %] aparece en el conjunto general de competencias recuperadas, pero no figura asociado de forma explícita a ninguna de estas ofertas relevantes. Por ello, con la información disponible, no es posible señalar una oferta que exija ambas competencias simultáneamente.

**Ofertas citadas:** [1] Analista de Gestión y Gobierno de TI — Confidencial; [2] Analista de datos - Power BI + Excel Avanzado — INMOBILIARIA MEDALLO S.A.C.; [3] People Analytics & HRIS Analyst | Power BI | Inglés Avanzado — NTT DATA; [7] Analista de Datos TI — VALTX

### AS-R20. «¿Qué ofertas exigen Python a nivel avanzado?»

- **Tipo:** buscar · **prompts:** decision@5, respuesta@1 · **US$ 0.00191** · 6.7 s · 5369 / 696 tokens
- **Búsqueda:** «ofertas de TI que exigen Python a nivel avanzado» · filtros {'competencias': ['Python'], 'niveles': ['avanzado']} · 50 ofertas · reformulada: no · relajada: no · suficiente: sí
- **Marcas {{…}}:** 0 (fuera del conteo: ninguna)
- ✅ tipo = buscar (se espera buscar)
- ✅ filtro competencias = ['Python'] (debe incluir Python)
- ✅ filtro niveles = ['avanzado'] (debe incluir avanzado)
- ✅ porcentajes escritos por el LLM = ninguno

> Ningún fragmento visible utiliza literalmente la expresión “Python avanzado”, pero estas ofertas sí muestran una exigencia sólida de Python:
>
> - **Analista Senior de Inteligencia y Analítica Avanzado — Mibanco**: solicita dominio de Python para análisis, procesamiento de datos, automatización y modelamiento, junto con Machine Learning, validación de modelos, backtesting, SQL y Azure. El manejo de Python es indispensable.  :gray-badge[3]
> - **Technical Product Owner Data Platform — Farmacias Peruanas**: exige Python junto con SQL avanzado, Excel obligatorio, BigQuery y conocimientos de Big Data, computación en la nube y Spark.  :gray-badge[5]
> - **Analista desarrollador SIGE Semi Senior — METASIL**: requiere dominio de Python, SQL, JavaScript y Git, además de experiencia en desarrollo de sistemas de gestión y servidores Linux.  :gray-badge[4]
> - **Data Engineer – Python/ETL/GCP — VALTX**: está orientada al desarrollo de soluciones con Python, ETL/ELT, BigQuery, Data Warehouse, Airflow, Git y servicios de datos en la nube.  :gray-badge[8]
>
> La oferta más cercana a un nivel avanzado por complejidad técnica es la de Mibanco, porque relaciona Python con modelamiento, automatización y Machine Learning. La de Farmacias Peruanas también apunta a un perfil exigente, aunque el nivel avanzado se especifica directamente para SQL, no para Python.

**Ofertas citadas:** [3] Analista Senior de Inteligencia y Analítica Avanzado — Mibanco; [4] Analista desarrollador SIGE - Semi senior — METASIL SAC; [5] Technical Product Owner Data Platform — FARMACIAS PERUANAS; [8] DATA ENGINEER- PYTHON/ETL/GCP — VALTX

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
