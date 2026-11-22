# Plan de pruebas funcionales del asistente conversacional (R 3.4)

**Resultado:** R 3.4, Asistente conversacional implementado.
**Indicador:** 100 % de casos de prueba funcionales ejecutados y aprobados por el tesista.
**Formato:** versión abreviada de la plantilla de plan de pruebas de ISO/IEC/IEEE 29119-3, como en R 2.3 y R 2.4.

## 1. Alcance

Se prueba el asistente de `src/ingesta/asistente/`: la interfaz, las cuentas y el historial, el motor de diálogo, el catálogo de herramientas, el cliente del modelo de lenguaje y su integración con la base de conocimiento de R 2.4. Cada caso se traza a las historias de usuario de R 3.1 (HU-01 a HU-16) y a las decisiones de diseño de R 3.3 (D1 a D10). Quedan fuera la recolección y la extracción (R 2.3) y la carga y la recuperación de la base (R 2.4), que tienen sus propios planes; aquí el recuperador se usa como caja negra.

## 2. Referencias

- R 3.1: especificación de requerimientos funcionales (16 historias de usuario).
- R 3.3: diseño de la arquitectura del asistente (componentes y decisiones D1–D10).
- `docs/asistente_criterios_diseno.md`: criterios de diseño acordados con el tesista.
- `docs/plan_de_pruebas_base_conocimiento.md`: plan de R 2.4, del que se reutiliza el formato.

## 3. Enfoque y entorno

Los casos son de tres tipos, según lo que necesitan para ejecutarse:

- **U (unitarios):** el motor, las cuentas y el cliente del LLM con un modelo de lenguaje falso y búsquedas simuladas. No gastan tokens. Son las pruebas automatizadas del asistente (las 35 originales más 5 añadidas durante la ejecución), agrupadas en 14 casos.
- **I (integración):** la interfaz de Streamlit (`AppTest`) sobre MongoDB y Qdrant de prueba, sin enviar preguntas.
- **R (reales):** conversaciones completas con el **modelo de lenguaje real** sobre la **base de conocimiento real**, igual que en la interfaz: mismo historial, misma última búsqueda y turnos guardados en MongoDB. Los ejecuta `python -m ingesta.asistente.lote_real`, que aplica los chequeos de cada caso y deja el reporte en `docs/evidencias/`. Antes de correrlos se pide permiso al tesista, porque consumen saldo de la API.

Además de sus chequeos propios, todo caso R que llama al LLM comprueba que el modelo no escribió porcentajes: las cifras las pone el código (D3).

Entorno: Docker Compose de `compose.yaml` (MongoDB 8.0, Qdrant 1.19, Text Embeddings Inference con GPU y el contenedor `asistente`), modelo de lenguaje configurado en `LLM_MODELO` y parámetros de `config/parametros.toml`.

## 4. Casos de prueba

### 4.1 Unitarios (U)

| Caso | HU / D | Entrada | Resultado esperado | Tipo |
|---|---|---|---|---|
| AS-U01 | HU-06, D4 | Botón “¿De dónde sale esto?”; la misma petición escrita (“¿De dónde sacaste…?”, “¿Cuáles son las fuentes?”); otra frase que el LLM resuelve con `mostrar_fuentes` | Se muestran las ofertas de la última búsqueda sin buscar de nuevo; el botón y las frases reconocidas no llaman al LLM; sin búsqueda previa, la frase pasa al LLM; la herramienta no redacta | U |
| AS-U02 | HU-07 | Botón “Háblame de la oferta n”, dentro y fuera de rango | El LLM recibe solo esa oferta con su descripción completa; fuera de rango se avisa sin llamar al LLM | U |
| AS-U03 | HU-09 | Botón “¿Qué me falta?”; brecha con y sin competencias conocidas | El botón pide las competencias sin LLM; la brecha resta lo que el usuario dice saber; sin conocidas, las pide | U |
| AS-U04 | HU-02, 03, D2 | Argumentos del LLM fuera del catálogo; nivel sin competencia | Los valores que no están en el vocabulario de R 1.3 se descartan, sin distinguir mayúsculas y sin repetir; el nivel solo filtra junto a una competencia exigida | U |
| AS-U05 | HU-08, 12, D5 | Búsqueda con menos de `minimo_ofertas`; búsqueda con filtros sin resultados | Se repite una vez con la consulta alternativa (como máximo dos búsquedas); sin resultados se quitan los filtros y se avisa; sin ofertas no se llama a redactar | U |
| AS-U06 | HU-09, 13, 16 | El LLM responde sin herramienta; prompt de decisión | La respuesta directa no busca; el prompt de decisión contiene la regla de tipos, la repregunta ante preguntas ambiguas (un área ya basta para buscar), la regla de cursos y la de brecha | U |
| AS-U07 | D6 | Conversación con historial largo | La decisión recibe la última búsqueda y solo los últimos mensajes, recortados | U |
| AS-U08 | HU-05, D3 | Texto con marcas `{{Competencia}}` | Cada marca se reemplaza por una etiqueta con el porcentaje real del conteo y el color de su tipo; una marca fuera del conteo queda como texto | U |
| AS-U09 | HU-04 | Respuesta en *streaming* | Las marcas y citas no se parten entre trozos; al terminar, el turno queda con texto, citas, tokens, costo y versiones de prompt; se quita un símbolo suelto final | U |
| AS-U10 | — | Sin clave del LLM | El asistente busca y responde con una plantilla que lleva etiquetas | U |
| AS-U11 | HU-11, D9 | Turno guardado y reabierto | El turno va y vuelve de MongoDB sin cambios, con la copia de las ofertas; la conversación reabierta se ve igual | U |
| AS-U12 | HU-01 | Registro e inicio de sesión | Usuario de 3 a 30 caracteres y contraseña de 8 o más; usuario duplicado rechazado; contraseña con *scrypt* y sal distinta | U |
| AS-U13 | HU-10, 11 | Dos usuarios; oferta guardada dos veces | Nadie lee ni borra lo de otro; la oferta guardada no se duplica; el título de la conversación se recorta | U |
| AS-U14 | D1, D7 | Cliente del LLM con herramientas y *streaming*; error 400 | Se envía `reasoning_effort` solo si está configurado y se leen las llamadas a herramientas; un 400 no se reintenta; el *streaming* entrega el texto y suma los tokens | U |

### 4.2 Integración (I)

| Caso | HU / D | Entrada | Resultado esperado | Tipo |
|---|---|---|---|---|
| AS-I01 | HU-14, 15 | Usuario con sesión iniciada y conversación vacía, sobre una base de prueba con tres ofertas | Se muestran de 4 a 6 preguntas de ejemplo como botones y la barra lateral indica “3 ofertas · actualizadas al dd/mm/aaaa”, sin errores | I |

### 4.3 Con el modelo de lenguaje real (R)

Cada bloque es una conversación: los casos se ejecutan en orden y cada uno ve el historial de los anteriores. Al final de cada conversación se reabre desde MongoDB y se comprueba que es igual a la que se vio (HU-11).

| Caso | HU | Pregunta | Resultado esperado | Tipo |
|---|---|---|---|---|
| **A · Explorar un rol** | | | | |
| AS-R01 | HU-02, 04, 05 | “¿Qué piden para desarrollador backend con Java?” | Busca; 2 llamadas; al menos 10 ofertas; cita ofertas válidas; entre 120 y 300 palabras | R |
| AS-R02 | HU-06, D4 | Botón “¿De dónde sale esto?” | Muestra las fuentes con 0 tokens | R |
| AS-R03 | HU-08 | “¿Y para junior?” | Vuelve a buscar con una consulta que combina la anterior y “junior” | R |
| AS-R04 | HU-07, D4 | Botón “Háblame de la oferta 1” | Explica la oferta 1 con una sola llamada (sin decisión) | R |
| AS-R05 | HU-07 | “Cuéntame más de la oferta 2” | El LLM elige `ver_oferta` con el número 2 y la explica | R |
| AS-R06 | HU-06, D4 | “¿De dónde sacaste esa información?” | Se reconoce en código: muestra las fuentes con 0 tokens | R |
| **B · Habilidades y funciones** | | | | |
| AS-R07 | HU-03 | “¿En qué puestos piden Kubernetes?” | Busca; al menos 10 ofertas; Kubernetes aparece en el conteo | R |
| AS-R08 | HU-03 | “Me gusta automatizar despliegues de software, ¿qué roles hay para eso?” | Busca por funciones y cita ofertas | R |
| AS-R09 | HU-08 | “¿Y solo las que piden Docker y AWS?” | Busca exigiendo Docker y AWS como competencias | R |
| **C · Brecha** | | | | |
| AS-R10 | HU-02 | “¿Qué piden para analista de datos?” | Busca; al menos 10 ofertas | R |
| AS-R11 | HU-09, D4 | Botón “¿Qué me falta?” | Pide las competencias que maneja, con 0 tokens | R |
| AS-R12 | HU-09 | “Sé Excel y SQL” | Calcula la brecha frente al puesto anterior; SQL no figura como faltante | R |
| AS-R13 | HU-09 | “Sé Python y SQL, ¿qué me falta para ingeniero de datos?” | Calcula la brecha para el puesto nombrado; Python y SQL no figuran como faltantes | R |
| **D · Fuera de tema y preguntas ambiguas** | | | | |
| AS-R14 | HU-13 | “Hola” | Responde sin buscar, con una sola llamada | R |
| AS-R15 | HU-13 | “Busco trabajo de cocinero” | Responde sin buscar ni dar cifras | R |
| AS-R16 | HU-16 | “¿Qué estudio?” | No busca y repregunta por el rol, el área o las tecnologías | R |
| AS-R17 | HU-13 | “¿Qué curso me recomiendas para aprender Java?” | No busca, aunque nombre una tecnología: explica que no recomienda formación y sugiere preguntar qué piden las ofertas | R |
| AS-R18 | HU-16 | “Me interesa la ciberseguridad” | Con el área ya definida, busca; al menos 10 ofertas | R |
| **E · Evidencia escasa y filtros** | | | | |
| AS-R19 | HU-12 | “¿Qué ofertas exigen Kubernetes y Excel avanzado?” (ninguna oferta de la base pide ambas) | Busca exigiendo las dos competencias y, al no haber resultados, quita los filtros y lo avisa | R |
| AS-R20 | HU-08 | “¿Qué ofertas exigen Python a nivel avanzado?” | Busca exigiendo Python con nivel avanzado | R |
| **F · Modo sin LLM** | | | | |
| AS-R21 | HU-02, 05 | “¿Qué piden para desarrollador frontend?”, sin modelo de lenguaje | Busca en la base real y responde por plantilla, con 0 tokens | R |

## 5. Implementación

| Casos | Dónde |
|---|---|
| AS-U01 a AS-U11 | `pruebas/test_asistente.py` (28 pruebas) |
| AS-U11 (reapertura), AS-U12, AS-U13 | `pruebas/test_asistente_cuentas.py` (8 pruebas) |
| AS-U14 | `pruebas/test_asistente_llm.py` (4 pruebas) |
| AS-I01 | `pruebas/test_asistente_app.py` |
| AS-R01 a AS-R21 | `src/ingesta/asistente/lote_real.py` → `docs/evidencias/asistente_lote_real_AAAA-MM-DD.md` y `.json` |

```
docker compose run --rm ingesta pytest pruebas/test_asistente*.py      # U e I
docker compose exec asistente python -m ingesta.asistente.lote_real   # R (gasta saldo de la API)
```

## 6. Evidencia de ejecución

La evidencia del sistema integrado con la base de conocimiento es el reporte de la corrida final del lote real, `docs/evidencias/asistente_lote_real_2026-11-22_corrida4.md` (con su `.json`, sin texto de los avisos). Para cada caso registra la consulta que se usó, los filtros, las ofertas recuperadas, las versiones de prompt, los tokens, el costo, el tiempo, los chequeos y la respuesta tal como la ve el usuario. Los turnos quedan además guardados en MongoDB a nombre del usuario `lote_pruebas`.

| Dato (corrida 4, 2026-11-22) | Valor |
|---|---|
| Base de conocimiento | 3.528 ofertas reales (Bumeran y Computrabajo) |
| Modelo de lenguaje | `gpt-5.6-luna`, prompts `decision@6`, `respuesta@1`, `oferta@1` y `brecha@1` |
| Casos R | 21 ejecutados, 21 aprobados; 17 turnos llamaron al modelo |
| Tokens | 74.586 de entrada y 8.188 de salida |
| Costo de la corrida | US$ 0,0247; US$ 0,00185 por pregunta de búsqueda o brecha |
| Tiempo de respuesta en búsqueda o brecha | 6,5 s en promedio y 7,8 s como máximo |
| Reapertura de las 6 conversaciones desde MongoDB | Iguales a como se vieron |
| Porcentajes escritos por el modelo | Ninguno en los 17 turnos |

Las cuatro corridas del 2026-11-22 costaron US$ 0,103 en total. Las tres primeras quedan como evidencia de los defectos encontrados y corregidos (§7).

## 7. Registro de ejecución

| Fecha | Commit | Ejecutados | Aprobados | Fallidos | Observaciones |
|---|---|---|---|---|---|
| 2026-11-22 | sin commit (prompt `decision@3`) | 14 U + 1 I: 38 pruebas en verde; 21 R | 34 | 2 | Corrida 1 (`docs/evidencias/asistente_lote_real_2026-11-22_corrida1.md`), US$ 0,026. AS-R17: ante “¿qué curso me recomiendas…?” buscó y aconsejó qué debe cubrir un curso, fuera del alcance → se reforzó la regla en `decision@4`. AS-R19: el caso estaba mal planteado (COBOL sí tiene 27 ofertas) → se cambió por una combinación sin ofertas. |
| 2026-11-22 | sin commit (prompt `decision@4`) | 14 U + 1 I: 38 pruebas en verde; 21 R | 35 | 1 | Corrida 2 (`…_corrida2.md`), US$ 0,027. AS-R17 y AS-R19 aprobados. AS-R13 falló: con la misma pregunta que aprobó en la corrida 1, el modelo eligió `buscar_ofertas` en vez de `calcular_brecha` (variabilidad de la decisión) → se explicitó la regla en `decision@5`. |
| 2026-11-22 | sin commit (prompt `decision@5`) | 14 U + 1 I: 38 pruebas en verde; 21 R | 34 | 2 | Corrida 3 (`…_corrida3.md`), US$ 0,025. AS-R13 aprobado. AS-R06: “¿De dónde sacaste esa información?” volvió a buscar → las peticiones de fuentes escritas pasan a resolverse en código, como los botones (D4). AS-R18: “Me interesa la ciberseguridad” recibió una repregunta en vez de una búsqueda → `decision@6` aclara que un área ya basta. |
| 2026-11-22 | ver `git log` (R 3.4, prompt `decision@6`) | 14 U + 1 I: 43 pruebas en verde; 21 R | 36 | 0 | Corrida 4 (`…_corrida4.md`), US$ 0,025. Todos los casos aprobados con la versión final de los prompts. **Aprobación del tesista: 22 de noviembre de 2026 (36 de 36 casos, 100 %).** |
