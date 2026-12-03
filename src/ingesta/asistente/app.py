"""Interfaz del asistente (R 3.2): http://localhost:8502.

Solo presenta: la lógica vive en `servicio.py` (motor), `cuentas.py` e `historial.py`.
El diseño sigue los mockups de Figma de R 3.2; los colores vienen del tema (`tema.toml`).
"""

from html import escape
from itertools import chain

import streamlit as st

from ingesta.asistente.cuentas import Cuentas, ErrorCuenta
from ingesta.asistente.herramientas import Catalogo
from ingesta.asistente.historial import Historial
from ingesta.asistente.llm import ClienteLLM, ErrorLLM
from ingesta.asistente.servicio import (
    BOTON_FALTA,
    BOTON_FUENTES,
    BOTON_JUNIOR,
    Asistente,
    Busqueda,
    Turno,
    renderizar,
)
from ingesta.config import Entorno, cargar_parametros
from ingesta.embeddings import ClienteTEI
from ingesta.servicios import conectar_bd, conectar_qdrant

EJEMPLOS = [
    ("Por puesto", "¿Qué piden para analista de datos?"),
    ("Por habilidades", "Sé Python y SQL, ¿a qué puedo postular?"),
    ("Por funciones", "Me gusta proteger sistemas y detectar vulnerabilidades"),
    ("Con requisitos", "¿Qué piden en ofertas que exijan SQL y Power BI?"),
    ("Habilidades blandas", "¿Qué habilidades blandas piden en TI?"),
    (
        "Pregunta abierta",
        "Quiero trabajar con inteligencia artificial pero no sé por dónde empezar",
    ),
]

BENEFICIOS = [
    ("database", "Respuestas basadas en ofertas laborales reales de portales de empleo del Perú"),
    ("bar_chart", "Porcentajes calculados por el sistema, no por la IA"),
    ("link", "Cada respuesta enlaza a las ofertas de las que sale"),
    ("track_changes", "Compara lo que sabes con lo que piden las empresas"),
]

ICONO_SUGERENCIA = {
    BOTON_FUENTES: ":material/link:",
    BOTON_FALTA: ":material/track_changes:",
    BOTON_JUNIOR: ":material/school:",
}

AVATAR = {"user": ":material/person:", "assistant": ":material/auto_awesome:"}

# Barras de datos: (relleno, pista). Mismos tonos que el tema y que los mockups de Figma.
COLOR_BARRA = {
    "técnica": ("#0F766E", "#CCFBF1"),
    "transversal": ("#B45309", "#FEF3C7"),
    "falta": ("#F26B4F", "#FDE7E1"),
}

# Indicador de «pensando». No se usa st.spinner: aparece recién a los 0,5 s y se cierra antes de
# que llegue el primer trozo del LLM, así que a veces no se veía y otras se cortaba en el hueco.
_PENSANDO = (
    "<style>"
    "@keyframes pensando{0%,80%,100%{opacity:.25;transform:translateY(0)}"
    "40%{opacity:1;transform:translateY(-3px)}}"
    ".pensando{display:flex;align-items:center;gap:10px;color:#475569;font-size:15px;"
    "min-height:28px}"
    ".pensando i{width:7px;height:7px;border-radius:50%;background:#6D28D9;display:inline-block;"
    "animation:pensando 1.2s infinite ease-in-out}"
    ".pensando i:nth-child(2){animation-delay:.15s}.pensando i:nth-child(3){animation-delay:.3s}"
    "@media (prefers-reduced-motion:reduce){.pensando i{animation:none;opacity:.6}}"
    "</style>"
    '<div class="pensando" role="status" aria-live="polite">'
    '<span style="display:flex;gap:4px"><i></i><i></i><i></i></span><span>{texto}</span></div>'
)


# Scroll libre durante el streaming. Con st.chat_input, Streamlit (1.64) pega la página al final
# con una animación que se reinicia con cada trozo de texto; una rueda del ratón durante esa
# animación solo la corta, y 17 ms después vuelve a bajar: no se podía subir mientras el LLM
# escribía. Si el usuario sube (rueda, barra, táctil o teclado), se ignora la bajada automática
# hasta que vuelve al final por su cuenta o envía otra pregunta.
_SCROLL_LIBRE = """<script>
(() => {
  if (window.__scrollLibre) return;
  window.__scrollLibre = true;
  const SEL = '[data-testid="stAppScrollToBottomContainer"]';
  const NATIVO = Object.getOwnPropertyDescriptor(Element.prototype, "scrollTop");
  const TECLAS = ["PageUp", "ArrowUp", "Home"];
  let libre = false, gesto = 0;
  const marcar = () => { gesto = Date.now(); };
  // Al enviar una pregunta se baja al final: así Streamlit vuelve a seguir la respuesta nueva.
  const seguir = () => {
    libre = false;
    for (const ms of [50, 400]) setTimeout(() => {
      const m = document.querySelector(SEL);
      if (m) NATIVO.set.call(m, m.scrollHeight);
    }, ms);
  };
  function preparar(m) {
    if (m.__scrollLibre) return;
    m.__scrollLibre = true;
    let previo = NATIVO.get.call(m);
    Object.defineProperty(m, "scrollTop", {
      configurable: true,
      get() { return NATIVO.get.call(this); },
      set(v) { if (!(libre && v > NATIVO.get.call(this))) NATIVO.set.call(this, v); },
    });
    m.addEventListener("wheel", (e) => { if (e.deltaY < 0) libre = true; },
                       { capture: true, passive: true });
    m.addEventListener("scroll", () => {
      const actual = NATIVO.get.call(m);
      if (actual < previo - 1 && Date.now() - gesto < 1000) libre = true;
      if (m.scrollHeight - m.clientHeight - actual < 4) libre = false;
      previo = actual;
    }, { passive: true });
  }
  addEventListener("pointerdown", marcar, { capture: true, passive: true });
  addEventListener("touchmove", marcar, { capture: true, passive: true });
  addEventListener("keydown", (e) => {
    const t = e.target, campo = t.closest && t.closest("textarea, input");
    if (TECLAS.includes(e.key) && !campo) { marcar(); libre = true; }
    const chat = t.closest && t.closest('[data-testid="stChatInput"]');
    if (e.key === "Enter" && !e.shiftKey && chat && t.value.trim()) seguir();
  }, true);
  const ENVIA = '[data-testid="stChatInputSubmitButton"], [class*="st-key-ej-"], '
    + '[class*="st-key-s-"]';
  addEventListener("click", (e) => {
    if (e.target.closest && e.target.closest(ENVIA)) seguir();
  }, true);
  setInterval(() => { const m = document.querySelector(SEL); if (m) preparar(m); }, 500);
})();
</script>"""


def _pensando(lugar, texto: str) -> None:
    lugar.html(_PENSANDO.replace("{texto}", escape(texto)))


st.set_page_config(
    page_title="Orientación profesional en TI", page_icon=":material/work:", layout="centered"
)


@st.cache_resource
def _recursos():
    bd = conectar_bd()
    entorno = Entorno()
    parametros = cargar_parametros()
    llm = (
        ClienteLLM(entorno.llm_api_key, entorno.llm_modelo, entorno.llm_base_url)
        if entorno.llm_api_key
        else None
    )
    asistente = Asistente(
        bd,
        conectar_qdrant(),
        ClienteTEI(entorno.embeddings_url),
        parametros.base_conocimiento,
        parametros.asistente,
        Catalogo.desde_bd(bd),
        llm,
    )
    return bd, parametros.asistente, asistente, Cuentas(bd), Historial(bd)


@st.cache_data(ttl=600)
def _estado_base() -> tuple[int, str]:
    bd = _recursos()[0]
    ultima = bd.ofertas_laborales.find_one(
        {}, {"fuente.fecha_extraccion": 1}, sort=[("fuente.fecha_extraccion", -1)]
    )
    fecha = ultima["fuente"]["fecha_extraccion"].strftime("%d/%m/%Y") if ultima else "—"
    return bd.ofertas_laborales.count_documents({}), fecha


def _md(texto: str) -> str:
    """Texto de un aviso dentro de Markdown: sin enlaces rotos ni LaTeX accidental."""
    return texto.replace("[", "(").replace("]", ")").replace("$", r"\$")


def _barras(filas: list[tuple[str, int, str]]) -> None:
    """Barras de porcentaje en dos columnas, coloreadas por tipo (`COLOR_BARRA`).

    `st.progress` solo usa el color primario; para codificar el tipo hace falta HTML propio."""
    celdas = []
    for nombre, valor, clave in filas:
        relleno, pista = COLOR_BARRA.get(clave, COLOR_BARRA["técnica"])
        celdas.append(
            '<div style="display:flex;flex-direction:column;gap:6px">'
            '<div style="display:flex;justify-content:space-between;gap:8px">'
            f"<span>{escape(nombre)}</span>"
            f'<span style="color:#475569;font-weight:500">{valor} %</span></div>'
            f'<div role="img" aria-label="{escape(nombre)}: {valor} %" '
            f'style="height:8px;border-radius:4px;background:{pista};overflow:hidden">'
            f'<div style="height:8px;width:{valor}%;background:{relleno};border-radius:4px"></div>'
            "</div></div>"
        )
    st.html(
        '<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));'
        f'gap:14px 32px;font-size:13px;color:#1E1B4B">{"".join(celdas)}</div>'
    )


# --------------------------------------------------------------------------------------------
# Estado de la sesión
# --------------------------------------------------------------------------------------------


def _nueva_conversacion() -> None:
    st.session_state.conv_id = None
    st.session_state.turnos = []
    st.session_state.vista = "chat"
    st.session_state.pop("error", None)


def _iniciar_sesion(usuario: dict) -> None:
    st.session_state.clear()
    st.session_state.usuario = usuario
    st.session_state.gasto = {"entrada": 0, "salida": 0, "costo": 0.0}
    _nueva_conversacion()


def _historial_llm(turnos: list[Turno]) -> list[dict]:
    mensajes = []
    for t in turnos:
        mensajes += [
            {"role": "user", "content": t.pregunta},
            {"role": "assistant", "content": t.texto},
        ]
    return mensajes


def _ultima_busqueda(turnos: list[Turno]) -> Busqueda | None:
    return next((t.busqueda for t in reversed(turnos) if t.busqueda and t.busqueda.ofertas), None)


# --------------------------------------------------------------------------------------------
# Pantallas
# --------------------------------------------------------------------------------------------


def pantalla_entrada(cuentas: Cuentas) -> None:
    st.set_page_config(layout="wide")  # dos columnas; el chat vuelve a «centered» al recargar
    # Panel de marca en violeta (mockup 01). Es el único CSS propio: el tema no colorea contenedores.
    st.html(
        "<style>.st-key-panel_marca{background:#6D28D9;border-radius:20px;padding:40px 36px}"
        ".st-key-panel_marca *{color:#FFFFFF !important}</style>"
    )
    marca, formulario = st.columns([1.1, 1], gap="large", vertical_alignment="center")
    with marca, st.container(key="panel_marca", gap="medium"):
        st.markdown("**:material/work: Orientación en TI**")
        st.title("Descubre qué pide el mercado de TI, con datos que puedes comprobar")
        for icono, texto in BENEFICIOS:
            st.markdown(f":material/{icono}: {texto}")
        st.caption("Tesis PUCP · Ingeniería Informática")
    with formulario, st.container(border=True):
        st.subheader("Te damos la bienvenida")
        st.caption("Entra para guardar tus conversaciones y ofertas.")
        entrar, crear = st.tabs(["Iniciar sesión", "Crear cuenta"])
        with entrar, st.form("entrar", border=False):
            usuario = st.text_input("Usuario")
            clave = st.text_input("Contraseña", type="password")
            if st.form_submit_button("Entrar", type="primary", width="stretch"):
                cuenta = cuentas.autenticar(usuario, clave)
                if cuenta:
                    _iniciar_sesion(cuenta)
                    st.rerun()
                st.error("Usuario o contraseña incorrectos.", icon=":material/error:")
        with crear, st.form("crear", border=False):
            usuario = st.text_input(
                "Elige un usuario",
                help="3 a 30 caracteres: letras sin tilde, números, punto, guion o guion bajo.",
            )
            clave = st.text_input("Contraseña (mínimo 8 caracteres)", type="password")
            repetida = st.text_input("Repite la contraseña", type="password")
            if st.form_submit_button("Crear cuenta", type="primary", width="stretch"):
                if clave != repetida:
                    st.error("Las contraseñas no coinciden.", icon=":material/error:")
                else:
                    try:
                        _iniciar_sesion(cuentas.registrar(usuario, clave))
                        st.rerun()
                    except ErrorCuenta as e:
                        st.error(str(e), icon=":material/error:")
        st.caption(
            ":material/lock: Solo guardamos tu usuario, tu contraseña protegida con hash, tus "
            "conversaciones y las ofertas que marques. No pedimos correo ni datos personales."
        )


def barra_lateral(asistente: Asistente, historial: Historial) -> None:
    uid = st.session_state.usuario["_id"]
    with st.sidebar:
        st.html(_SCROLL_LIBRE, unsafe_allow_javascript=True)  # texto fijo, sin datos del usuario
        st.markdown("### :violet[:material/work:] Orientación en TI")
        st.caption("Mercado laboral de TI · Perú")
        en_guardadas = st.session_state.vista == "guardadas"
        if st.button(
            "Nueva conversación",
            icon=":material/add:",
            type="secondary" if en_guardadas else "primary",
            width="stretch",
        ):
            _nueva_conversacion()
            st.rerun()
        guardadas = len(historial.claves_guardadas(uid))
        if st.button(
            f"Mis ofertas guardadas · {guardadas}",
            icon=":material/bookmarks:",
            type="primary" if en_guardadas else "secondary",
            width="stretch",
        ):
            st.session_state.vista = "guardadas"
            st.rerun()

        conversaciones = historial.listar(uid)
        if conversaciones:
            st.caption("**CONVERSACIONES**")
        for c in conversaciones:
            actual = c["_id"] == st.session_state.conv_id
            col_titulo, col_borrar = st.columns([6, 1], vertical_alignment="center")
            if col_titulo.button(
                c["titulo"],
                key=f"conv-{c['_id']}",
                icon=":material/chat_bubble:",
                width="stretch",
                type="secondary" if actual else "tertiary",
            ):
                st.session_state.conv_id = c["_id"]
                st.session_state.turnos = historial.turnos(uid, c["_id"])
                st.session_state.vista = "chat"
                st.session_state.pop("error", None)
                st.rerun()
            if col_borrar.button(
                ":material/delete:",
                key=f"borrar-{c['_id']}",
                type="tertiary",
                help="Borrar conversación",
            ):
                st.session_state.por_borrar = (c["_id"], c["titulo"])
                st.rerun()

        if por_borrar := st.session_state.get("por_borrar"):
            cid, titulo = por_borrar
            with st.container(border=True):
                st.markdown(f"¿Borrar “{_md(titulo)}”? No se puede deshacer.")
                col_si, col_no = st.columns(2)
                if col_si.button("Borrar", type="primary", width="stretch"):
                    historial.borrar(uid, cid)
                    if cid == st.session_state.conv_id:
                        _nueva_conversacion()
                    st.session_state.pop("por_borrar")
                    st.rerun()
                if col_no.button("Cancelar", width="stretch"):
                    st.session_state.pop("por_borrar")
                    st.rerun()

        st.divider()
        total, fecha = _estado_base()
        st.caption(
            f":material/database: {total:,} ofertas · actualizadas al {fecha}".replace(",", ".")
        )
        g = st.session_state.gasto
        st.caption(
            f":material/toll: Consumo de la sesión: US$ {g['costo']:.4f} · "
            f"{g['entrada'] + g['salida']:,} tokens".replace(",", ".")
        )
        if asistente.con_llm:
            st.caption(f":material/memory: Modelo: {asistente.modelo}")
        else:
            st.warning(
                "Sin clave de LLM: modo solo recuperación (define LLM_API_KEY en .env).",
                icon=":material/warning:",
            )
        col_usuario, col_salir = st.columns([5, 1], vertical_alignment="center")
        col_usuario.markdown(f":material/account_circle: **{st.session_state.usuario['usuario']}**")
        if col_salir.button(":material/logout:", type="tertiary", help="Cerrar sesión"):
            st.session_state.clear()
            st.rerun()


def recuadro_datos(t: Turno, p, tipo_de: dict[str, str]) -> None:
    b = t.busqueda
    if not b or not b.ofertas or t.tipo == "directa":
        return
    pct = b.porcentajes()
    n = len(b.ofertas)
    with st.container(border=True):
        if t.tipo == "brecha":
            st.markdown("**:material/track_changes: Tu brecha frente a las ofertas**")
            st.caption(
                f"Calculado por el sistema sobre {n} ofertas recuperadas · no lo genera la IA"
            )
            tiene, falta = t.brecha()
            st.markdown(":green[**Ya lo tienes**]")
            st.markdown(
                " ".join(f":green-badge[{_md(nom)} · {v} %]" for nom, v in tiene)
                or "_Ninguna de las que mencionaste aparece en estas ofertas._"
            )
            st.markdown(":orange[**Lo piden y no lo mencionaste**]")
            _barras([(nom, v, "falta") for nom, v in falta[: p.barras_en_recuadro]])
            return
        col_titulo, col_leyenda = st.columns([3, 2], vertical_alignment="center")
        if t.tipo == "oferta":
            col_titulo.markdown(f"**:material/bar_chart: Competencias de la oferta {t.oferta}**")
            o = b.ofertas[t.oferta - 1]
            filas = sorted(((c, pct[c]) for c in o.competencias if c in pct), key=lambda x: -x[1])
            st.caption(
                f"Cuánto se pide cada una en las {n} ofertas recuperadas · calculado por el sistema"
            )
        else:
            col_titulo.markdown("**:material/bar_chart: Datos de las ofertas**")
            filas = list(pct.items())
            st.caption(
                f"Calculado por el sistema sobre {n} ofertas recuperadas · no lo genera la IA"
            )
        col_leyenda.markdown(
            ":blue-badge[Técnica] :yellow-badge[Transversal]", text_alignment="right"
        )
        _barras([(c, v, tipo_de.get(c, "técnica")) for c, v in filas[: p.barras_en_recuadro]])


def fuentes(t: Turno, indice: int, historial: Historial) -> None:
    b = t.busqueda
    if not b or not b.ofertas or t.tipo == "directa":
        return
    if t.tipo == "fuentes":
        numeros = t.citas
    elif t.tipo == "oferta":
        numeros = [t.oferta]
    else:
        numeros = t.citas or list(range(1, min(3, len(b.ofertas)) + 1))
    uid = st.session_state.usuario["_id"]
    guardadas = historial.claves_guardadas(uid)
    if t.tipo == "oferta":
        titulo = "Oferta citada"
    else:
        titulo = "Fuentes" if t.citas else "Ofertas más relevantes"
    cantidad = f"{len(numeros)} oferta" + ("s" if len(numeros) != 1 else "")
    # Plegado: las tarjetas solo ocupan sitio si el usuario las abre (no empujan la pantalla).
    desplegable = st.expander(f"**{titulo}** · {cantidad}", icon=":material/link:")
    for n in numeros:
        o = b.ofertas[n - 1]
        fecha = o.fecha_publicacion.strftime("%d/%m/%Y") if o.fecha_publicacion else "s/f"
        with desplegable, st.container(border=True):
            col_texto, col_boton = st.columns([12, 1], vertical_alignment="center")
            col_texto.markdown(
                f":gray-badge[{n}] **[{_md(o.titulo)}]({o.url})** :gray[:material/open_in_new:]"
                f"  \n:gray[{_md(o.empresa)} · {o.portal} · {fecha}]"
            )
            col_texto.caption(
                "Pide: " + ", ".join(o.competencias[:8]) + ("…" if len(o.competencias) > 8 else "")
            )
            guardada = (o.portal, o.id_aviso) in guardadas
            if col_boton.button(
                ":material/bookmark_added:" if guardada else ":material/bookmark_add:",
                key=f"g-{indice}-{n}",
                type="tertiary",
                help="Quitar de guardadas" if guardada else "Guardar oferta",
            ):
                if guardada:
                    historial.quitar_oferta(uid, o.portal, o.id_aviso)
                else:
                    historial.guardar_oferta(uid, o)
                st.rerun()


def sugerencias(t: Turno, indice: int) -> None:
    if not t.sugerencias:
        return
    with st.container(horizontal=True, gap="small"):
        for j, texto in enumerate(t.sugerencias):
            icono = ICONO_SUGERENCIA.get(
                texto,
                ":material/description:" if texto.startswith("Háblame") else ":material/help:",
            )
            if st.button(texto, key=f"s-{indice}-{j}", icon=icono):
                st.session_state.pendiente = texto
                st.rerun()


def mostrar_turno(
    t: Turno, indice: int, ultimo: bool, historial: Historial, p, tipo_de: dict[str, str]
) -> None:
    with st.chat_message("user", avatar=AVATAR["user"]):
        st.markdown(t.pregunta)
    with st.chat_message("assistant", avatar=AVATAR["assistant"]):
        st.markdown(renderizar(t.texto, t, tipo_de))
        recuadro_datos(t, p, tipo_de)
        fuentes(t, indice, historial)
        # Hueco fijo (como la bienvenida): al enviar otra pregunta, los botones del último turno
        # desaparecen en el acto en lugar de quedar atenuados mientras se escribe la respuesta.
        hueco = st.empty()
        if ultimo and t.sugerencias:
            with hueco.container():
                sugerencias(t, indice)


def procesar(pregunta: str, asistente: Asistente, historial: Historial) -> None:
    turnos: list[Turno] = st.session_state.turnos
    with st.chat_message("user", avatar=AVATAR["user"]):
        st.markdown(pregunta)
    with st.chat_message("assistant", avatar=AVATAR["assistant"]):
        # El indicador se ve desde el primer instante y sigue hasta que hay texto que mostrar.
        indicador = st.empty()
        _pensando(indicador, "Buscando en las ofertas…")
        try:
            turno = asistente.responder(pregunta, _historial_llm(turnos), _ultima_busqueda(turnos))
            if turno.flujo is not None:
                _pensando(indicador, "Redactando la respuesta…")
                flujo = asistente.transmitir(turno)
                primero = next(flujo, None)  # espera al primer trozo con el indicador visible
                indicador.empty()
                st.write_stream(chain([primero] if primero else [], flujo))
            else:
                indicador.empty()
                st.markdown(renderizar(turno.texto, turno, asistente.tipo_de))
        except ErrorLLM as e:
            st.session_state.error = (pregunta, str(e))
            st.rerun()
    uid = st.session_state.usuario["_id"]
    if st.session_state.conv_id is None:
        st.session_state.conv_id = historial.crear(uid, pregunta)
    historial.guardar_turno(uid, st.session_state.conv_id, turno)
    g = st.session_state.gasto
    g["entrada"] += turno.uso.entrada
    g["salida"] += turno.uso.salida
    g["costo"] += turno.costo
    turnos.append(turno)
    st.rerun()


def _bienvenida() -> None:
    st.space("large")
    st.markdown("## :violet[:material/auto_awesome:]", text_alignment="center")
    st.title("¿Qué quieres saber del mercado laboral de TI?", text_alignment="center")
    st.markdown(
        ":gray[Te respondo con ofertas laborales reales: qué competencias piden, en qué "
        "ofertas aparece cada dato y qué te falta frente a lo que piden.]",
        text_alignment="center",
    )
    st.space("small")
    columnas = st.columns(2)
    for i, (caso, ejemplo) in enumerate(EJEMPLOS):
        with columnas[i % 2]:
            if st.button(f":violet[**{caso}**]  \n{ejemplo}", key=f"ej-{i}", width="stretch"):
                st.session_state.pendiente = ejemplo
                st.rerun()
    st.caption(
        "Respuestas basadas en ofertas reales de portales de empleo del Perú. "
        "Comprueba cada dato en su oferta de origen.",
        text_alignment="center",
    )


def pantalla_chat(asistente: Asistente, historial: Historial, p) -> None:
    turnos: list[Turno] = st.session_state.turnos
    # La pregunta se lee antes de dibujar: si hay una en proceso, no se muestran la bienvenida,
    # un error anterior ni los botones de repregunta del último turno (quedarían obsoletos).
    # st.chat_input queda fijo abajo aunque se llame aquí.
    pregunta = st.chat_input("Pregunta por un puesto, una tecnología o unas funciones…")
    pregunta = pregunta or st.session_state.pop("pendiente", None)
    if pregunta:
        st.session_state.pop("error", None)

    # La bienvenida vive en un solo hueco, siempre en la misma posición. Streamlit deja a la vista
    # los elementos de la ejecución anterior hasta que termina la actual: si la bienvenida fueran
    # elementos sueltos, quedaría de fondo bajo la respuesta en streaming y ocuparía el final de la
    # página (el scroll se iba hacia ella). Así, al preguntar, el hueco se vacía en el acto.
    bienvenida = st.empty()
    if not turnos and not pregunta:
        with bienvenida.container():
            _bienvenida()
    for i, t in enumerate(turnos):
        mostrar_turno(
            t,
            i,
            ultimo=i == len(turnos) - 1 and "error" not in st.session_state and not pregunta,
            historial=historial,
            p=p,
            tipo_de=asistente.tipo_de,
        )

    if pregunta:
        procesar(pregunta, asistente, historial)
    elif "error" in st.session_state:
        pregunta_fallida, mensaje = st.session_state.error
        with st.chat_message("assistant", avatar=AVATAR["assistant"]):
            st.error(
                "**El modelo de lenguaje no respondió.** Este mensaje no se guardó; puedes "
                f"reintentarlo y tu pregunta se conserva.\n\n`{mensaje}`",
                icon=":material/error:",
            )
            if st.button("Reintentar", type="primary", icon=":material/refresh:"):
                st.session_state.pop("error")
                st.session_state.pendiente = pregunta_fallida
                st.rerun()


def pantalla_guardadas(historial: Historial) -> None:
    uid = st.session_state.usuario["_id"]
    if st.button("Volver al chat", icon=":material/arrow_back:", type="tertiary"):
        st.session_state.vista = "chat"
        st.rerun()
    st.title("Mis ofertas guardadas")
    ofertas = historial.ofertas_guardadas(uid)
    if not ofertas:
        st.info(
            "Todavía no guardaste ofertas. En el chat, toca :material/bookmark_add: en una fuente "
            "para guardarla aquí.",
            icon=":material/bookmarks:",
        )
        return
    st.caption(
        f"{len(ofertas)} ofertas · quedan en tu cuenta aunque cierres sesión. "
        "Toca :material/bookmark_added: para quitar una."
    )
    for i, d in enumerate(ofertas, start=1):
        fecha = d["fecha_publicacion"].strftime("%d/%m/%Y") if d.get("fecha_publicacion") else "s/f"
        with st.container(border=True):
            col_texto, col_boton = st.columns([12, 1], vertical_alignment="center")
            col_texto.markdown(
                f":gray-badge[{i}] **[{_md(d['titulo'])}]({d['url']})** :gray[:material/open_in_new:]"
                f"  \n:gray[{_md(d['empresa'])} · {d['portal']} · {fecha}]"
            )
            col_texto.caption("Pide: " + ", ".join(d.get("competencias", [])[:10]))
            if col_boton.button(
                ":material/bookmark_added:",
                key=f"q-{d['portal']}-{d['id_aviso']}",
                type="tertiary",
                help="Quitar de guardadas",
            ):
                historial.quitar_oferta(uid, d["portal"], d["id_aviso"])
                st.rerun()


# --------------------------------------------------------------------------------------------

try:
    _bd, params, asistente, cuentas, historial = _recursos()
except Exception as e:
    st.error(f"No se pudo conectar con los servicios (MongoDB, Qdrant o embeddings): {e}")
    st.stop()

if "usuario" not in st.session_state:
    pantalla_entrada(cuentas)
    st.stop()

barra_lateral(asistente, historial)
if st.session_state.vista == "guardadas":
    pantalla_guardadas(historial)
else:
    pantalla_chat(asistente, historial, params)
