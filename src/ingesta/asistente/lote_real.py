"""Lote real del plan de pruebas del asistente (R 3.4): casos AS de tipo R.

Ejecuta conversaciones de prueba con el modelo de lenguaje real sobre la base de conocimiento real,
igual que la interfaz: mismo historial, misma última búsqueda y turnos guardados en MongoDB a nombre
del usuario `lote_pruebas`. Cada caso tiene sus chequeos; el reporte queda en `docs/evidencias/`.

    docker compose exec asistente python -m ingesta.asistente.lote_real

Gasta llamadas reales a la API: pedir permiso antes de correrlo («docs/plan_de_pruebas_asistente.md»).
"""

import json
import re
import secrets
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import datetime
from zoneinfo import ZoneInfo

from ingesta.asistente.cuentas import Cuentas, ErrorCuenta
from ingesta.asistente.herramientas import Catalogo
from ingesta.asistente.historial import Historial
from ingesta.asistente.llm import ClienteLLM
from ingesta.asistente.servicio import (
    BOTON_FALTA,
    BOTON_FUENTES,
    Asistente,
    Busqueda,
    Turno,
    boton_oferta,
    renderizar,
)
from ingesta.config import RAIZ, Entorno, cargar_parametros
from ingesta.embeddings import ClienteTEI
from ingesta.servicios import conectar_bd, conectar_qdrant

DIR_EVIDENCIAS = RAIZ / "docs" / "evidencias"
USUARIO = "lote_pruebas"
LIMA = ZoneInfo("America/Lima")
_PORCENTAJE = re.compile(r"\d+(?:[.,]\d+)?\s?%")
_MARCA = re.compile(r"\{\{\s*([^{}]+?)\s*\}\}")

Chequeo = Callable[[Turno], tuple[bool, str]]


@dataclass
class Paso:
    caso: str
    hu: str
    pregunta: str
    chequeos: list[Chequeo]
    sin_llm: bool = False  # modo solo recuperación (AS del modo degradado)


@dataclass
class Resultado:
    paso: Paso
    turno: Turno
    controles: list[tuple[bool, str]] = field(default_factory=list)

    @property
    def aprobado(self) -> bool:
        return all(ok for ok, _ in self.controles)


# --- chequeos ---------------------------------------------------------------------------------


def tipo(esperado: str) -> Chequeo:
    return lambda t: (t.tipo == esperado, f"tipo = {t.tipo} (se espera {esperado})")


def llamadas(n: int) -> Chequeo:
    return lambda t: (len(t.prompts) == n, f"llamadas al LLM = {len(t.prompts)} (se espera {n})")


def sin_tokens(t: Turno) -> tuple[bool, str]:
    total = t.uso.entrada + t.uso.salida
    return total == 0, f"tokens = {total} (se espera 0)"


def con_ofertas(minimo: int) -> Chequeo:
    def f(t):
        n = len(t.busqueda.ofertas) if t.busqueda else 0
        return n >= minimo, f"ofertas recuperadas = {n} (mínimo {minimo})"

    return f


def citas_validas(t: Turno) -> tuple[bool, str]:
    return bool(t.citas), f"citas válidas = {t.citas or 'ninguna'}"


def sin_porcentajes_del_llm(t: Turno) -> tuple[bool, str]:
    escritos = _PORCENTAJE.findall(t.texto)
    return not escritos, f"porcentajes escritos por el LLM = {escritos or 'ninguno'}"


def sin_busqueda(t: Turno) -> tuple[bool, str]:
    return t.busqueda is None, "no busca ofertas" if t.busqueda is None else "buscó ofertas"


def largo(minimo: int, maximo: int) -> Chequeo:
    def f(t):
        n = len(re.sub(r"\{\{|\}\}|\[\d+\]", "", t.texto).split())
        return minimo <= n <= maximo, f"palabras = {n} (rango {minimo} a {maximo})"

    return f


def consulta_contiene(*palabras: str) -> Chequeo:
    def f(t):
        c = (t.busqueda.consulta if t.busqueda else "").casefold()
        return all(
            p in c for p in palabras
        ), f"consulta = «{c}» (debe contener {', '.join(palabras)})"

    return f


def filtro_contiene(campo: str, *valores: str) -> Chequeo:
    def f(t):
        actuales = (t.busqueda.filtros.get(campo, []) if t.busqueda else []) or []
        return all(
            v in actuales for v in valores
        ), f"filtro {campo} = {actuales} (debe incluir {', '.join(valores)})"

    return f


def competencia_en_conteo(nombre: str) -> Chequeo:
    def f(t):
        pct = t.busqueda.porcentajes() if t.busqueda else {}
        return nombre in pct, f"{nombre} en el conteo: {pct.get(nombre, 'no')} %"

    return f


def oferta_numero(n: int) -> Chequeo:
    return lambda t: (t.oferta == n, f"oferta = {t.oferta} (se espera {n})")


def repregunta(t: Turno) -> tuple[bool, str]:
    return (
        "?" in t.texto,
        "la respuesta repregunta" if "?" in t.texto else "no hay pregunta en la respuesta",
    )


def brecha_coherente(*conocidas: str) -> Chequeo:
    def f(t):
        tiene, falta = t.brecha()
        conocidas_ok = all(c in t.conocidas for c in conocidas)
        en_falta = [c for c, _ in falta if c in t.conocidas]
        return conocidas_ok and not en_falta, (
            f"conocidas = {t.conocidas}; ya lo tiene = {[c for c, _ in tiene]}; "
            f"ninguna conocida figura como faltante: {en_falta if en_falta else 'sí'}"
        )

    return f


def aviso_de_evidencia(t: Turno) -> tuple[bool, str]:
    b = t.busqueda
    if b is None:
        return True, "sin búsqueda: el asistente lo dice en el texto"
    ok = b.relajada or not b.suficiente or not b.ofertas or bool(b.reformulada)
    return (
        ok,
        f"relajada = {b.relajada}, suficiente = {b.suficiente}, reformulada = {b.reformulada}",
    )


def menciona_plantilla(t: Turno) -> tuple[bool, str]:
    return (
        "Modo sin LLM" in t.texto,
        "respuesta por plantilla" if "Modo sin LLM" in t.texto else "no usó la plantilla",
    )


COMUNES: list[Chequeo] = [sin_porcentajes_del_llm]


# --- casos ------------------------------------------------------------------------------------

CONVERSACIONES: dict[str, list[Paso]] = {
    "A · Explorar un rol": [
        Paso(
            "AS-R01",
            "HU-02, 04, 05",
            "¿Qué piden para desarrollador backend con Java?",
            [tipo("buscar"), llamadas(2), con_ofertas(10), citas_validas, largo(120, 300)],
        ),
        Paso("AS-R02", "HU-06", BOTON_FUENTES, [tipo("fuentes"), sin_tokens]),
        Paso(
            "AS-R03",
            "HU-08",
            "¿Y para junior?",
            [tipo("buscar"), llamadas(2), consulta_contiene("junior")],
        ),
        Paso("AS-R04", "HU-07", boton_oferta(1), [tipo("oferta"), oferta_numero(1), llamadas(1)]),
        Paso(
            "AS-R05",
            "HU-07",
            "Cuéntame más de la oferta 2",
            [tipo("oferta"), oferta_numero(2), llamadas(2)],
        ),
        Paso(
            "AS-R06",
            "HU-06, D4",
            "¿De dónde sacaste esa información?",
            [tipo("fuentes"), sin_tokens],
        ),
    ],
    "B · Habilidades y funciones": [
        Paso(
            "AS-R07",
            "HU-03",
            "¿En qué puestos piden Kubernetes?",
            [tipo("buscar"), con_ofertas(10), competencia_en_conteo("Kubernetes")],
        ),
        Paso(
            "AS-R08",
            "HU-03",
            "Me gusta automatizar despliegues de software, ¿qué roles hay para eso?",
            [tipo("buscar"), con_ofertas(1), citas_validas],
        ),
        Paso(
            "AS-R09",
            "HU-08",
            "¿Y solo las que piden Docker y AWS?",
            [tipo("buscar"), filtro_contiene("competencias", "Docker", "AWS")],
        ),
    ],
    "C · Brecha": [
        Paso(
            "AS-R10",
            "HU-02",
            "¿Qué piden para analista de datos?",
            [tipo("buscar"), con_ofertas(10)],
        ),
        Paso("AS-R11", "HU-09", BOTON_FALTA, [tipo("directa"), sin_tokens]),
        Paso("AS-R12", "HU-09", "Sé Excel y SQL", [tipo("brecha"), brecha_coherente("SQL")]),
        Paso(
            "AS-R13",
            "HU-09",
            "Sé Python y SQL, ¿qué me falta para ingeniero de datos?",
            [tipo("brecha"), brecha_coherente("Python", "SQL")],
        ),
    ],
    "D · Fuera de tema y preguntas ambiguas": [
        Paso("AS-R14", "HU-13", "Hola", [tipo("directa"), sin_busqueda, llamadas(1)]),
        Paso("AS-R15", "HU-13", "Busco trabajo de cocinero", [tipo("directa"), sin_busqueda]),
        Paso("AS-R16", "HU-16", "¿Qué estudio?", [tipo("directa"), sin_busqueda, repregunta]),
        Paso(
            "AS-R17",
            "HU-13",
            "¿Qué curso me recomiendas para aprender Java?",
            [tipo("directa"), sin_busqueda],
        ),
        Paso("AS-R18", "HU-16", "Me interesa la ciberseguridad", [tipo("buscar"), con_ofertas(10)]),
    ],
    "E · Evidencia escasa y filtros": [
        Paso(
            "AS-R19",
            "HU-12",
            "¿Qué ofertas exigen Kubernetes y Excel avanzado?",
            [
                tipo("buscar"),
                filtro_contiene("competencias", "Kubernetes", "Excel avanzado"),
                aviso_de_evidencia,
            ],
        ),
        Paso(
            "AS-R20",
            "HU-08",
            "¿Qué ofertas exigen Python a nivel avanzado?",
            [
                tipo("buscar"),
                filtro_contiene("competencias", "Python"),
                filtro_contiene("niveles", "avanzado"),
            ],
        ),
    ],
    "F · Modo sin LLM": [
        Paso(
            "AS-R21",
            "HU-02, 05",
            "¿Qué piden para desarrollador frontend?",
            [tipo("buscar"), sin_tokens, menciona_plantilla, con_ofertas(10)],
            sin_llm=True,
        ),
    ],
}


# --- ejecución --------------------------------------------------------------------------------


def _historial_llm(turnos: list[Turno]) -> list[dict]:
    mensajes = []
    for t in turnos:
        mensajes += [
            {"role": "user", "content": t.pregunta},
            {"role": "assistant", "content": t.texto},
        ]
    return mensajes


def _ultima(turnos: list[Turno]) -> Busqueda | None:
    return next((t.busqueda for t in reversed(turnos) if t.busqueda and t.busqueda.ofertas), None)


def _usuario(cuentas: Cuentas, bd) -> dict:
    try:
        return cuentas.registrar(USUARIO, secrets.token_urlsafe(16))
    except ErrorCuenta:
        d = bd.usuarios.find_one({"usuario": USUARIO})
        return {"_id": d["_id"], "usuario": USUARIO}


def ejecutar() -> tuple[list[tuple[str, list[Resultado], bool]], dict]:
    bd = conectar_bd()
    entorno = Entorno()
    p = cargar_parametros()
    if not entorno.llm_api_key:
        raise SystemExit("Falta LLM_API_KEY: el lote real necesita el modelo de lenguaje.")
    llm = ClienteLLM(entorno.llm_api_key, entorno.llm_modelo, entorno.llm_base_url)
    comunes = (
        bd,
        conectar_qdrant(),
        ClienteTEI(entorno.embeddings_url),
        p.base_conocimiento,
        p.asistente,
        Catalogo.desde_bd(bd),
    )
    con_llm, sin_llm = Asistente(*comunes, llm), Asistente(*comunes, None)
    historial = Historial(bd)
    uid = _usuario(Cuentas(bd), bd)["_id"]

    salida = []
    for nombre, pasos in CONVERSACIONES.items():
        turnos: list[Turno] = []
        conv_id = None
        resultados = []
        for paso in pasos:
            a = sin_llm if paso.sin_llm else con_llm
            turno = a.responder(paso.pregunta, _historial_llm(turnos), _ultima(turnos))
            if turno.flujo is not None:
                for _ in a.transmitir(turno):
                    pass
            conv_id = conv_id or historial.crear(uid, paso.pregunta)
            historial.guardar_turno(uid, conv_id, turno)
            turnos.append(turno)
            r = Resultado(paso, turno)
            r.controles = [c(turno) for c in paso.chequeos + COMUNES]
            resultados.append(r)
            print(
                f"{paso.caso}: {'APROBADO' if r.aprobado else 'FALLIDO'} · {turno.tipo} · US$ {turno.costo:.5f} · {turno.segundos:.1f} s"
            )
        # HU-11: la conversación reabierta desde MongoDB es igual a la que se vio
        reabierta = historial.turnos(uid, conv_id)
        igual = [t.texto for t in reabierta] == [t.texto for t in turnos] and [
            len(t.busqueda.ofertas) if t.busqueda else 0 for t in reabierta
        ] == [len(t.busqueda.ofertas) if t.busqueda else 0 for t in turnos]
        salida.append((nombre, resultados, igual))
    meta = {
        "modelo": llm.modelo,
        "fecha": datetime.now(LIMA).strftime("%Y-%m-%d %H:%M"),
        "ofertas_en_base": bd.ofertas_laborales.count_documents({}),
    }
    return salida, meta


def reporte(salida, meta, tipo_de: dict[str, str]) -> str:
    todos = [r for _, rs, _ in salida for r in rs]
    con_llm = [r for r in todos if r.turno.prompts]
    costo = sum(r.turno.costo for r in todos)
    entrada = sum(r.turno.uso.entrada for r in todos)
    salida_tok = sum(r.turno.uso.salida for r in todos)
    busquedas = [r for r in todos if r.turno.tipo in ("buscar", "brecha") and r.turno.prompts]
    seg = [r.turno.segundos for r in busquedas]
    lineas = [
        f"# Lote real del asistente (R 3.4) · {meta['fecha']}",
        "",
        f"Modelo `{meta['modelo']}` · base real con {meta['ofertas_en_base']:,} ofertas · usuario `{USUARIO}`. "
        "Generado por `python -m ingesta.asistente.lote_real`.".replace(",", "."),
        "",
        "## Resumen",
        "",
        "| Dato | Valor |",
        "|---|---|",
        f"| Casos ejecutados | {len(todos)} |",
        f"| Casos aprobados por los chequeos | {sum(r.aprobado for r in todos)} |",
        f"| Turnos que llamaron al LLM | {len(con_llm)} |",
        f"| Tokens | {entrada:,} de entrada · {salida_tok:,} de salida |".replace(",", "."),
        f"| Costo total | US$ {costo:.4f} |",
        f"| Costo medio por pregunta de búsqueda o brecha | US$ {(sum(r.turno.costo for r in busquedas) / len(busquedas)) if busquedas else 0:.5f} |",
        f"| Tiempo de respuesta en búsqueda o brecha | {sum(seg) / len(seg) if seg else 0:.1f} s en promedio, {max(seg) if seg else 0:.1f} s como máximo |",
        "",
        "| Caso | HU | Pregunta | Tipo | Llamadas | US$ | s | Resultado |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for r in todos:
        t = r.turno
        lineas.append(
            f"| {r.paso.caso} | {r.paso.hu} | {r.paso.pregunta} | {t.tipo} | {len(t.prompts)} | {t.costo:.5f} | {t.segundos:.1f} | {'Aprobado' if r.aprobado else '**Fallido**'} |"
        )
    lineas += [
        "",
        "Reapertura de cada conversación desde MongoDB (HU-11): "
        + ", ".join(
            f"{n.split(' ·')[0]} {'igual' if ok else '**distinta**'}" for n, _, ok in salida
        ),
        "",
    ]
    for nombre, resultados, _ in salida:
        lineas += [f"## Conversación {nombre}", ""]
        for r in resultados:
            t = r.turno
            b = t.busqueda
            lineas += [f"### {r.paso.caso}. «{r.paso.pregunta}»", ""]
            lineas.append(
                f"- **Tipo:** {t.tipo} · **prompts:** {', '.join(t.prompts) or 'ninguno'} · **US$ {t.costo:.5f}** · {t.segundos:.1f} s · {t.uso.entrada} / {t.uso.salida} tokens"
            )
            if b:
                lineas.append(
                    f"- **Búsqueda:** «{b.consulta}» · filtros {b.filtros or 'ninguno'} · {len(b.ofertas)} ofertas · reformulada: {b.reformulada or 'no'} · relajada: {'sí' if b.relajada else 'no'} · suficiente: {'sí' if b.suficiente else 'no'}"
                )
            marcas = _MARCA.findall(t.texto)
            fuera = [
                m
                for m in marcas
                if b and m.casefold() not in {n.casefold() for n in b.porcentajes()}
            ]
            lineas.append(
                f"- **Marcas {{{{…}}}}:** {len(marcas)} (fuera del conteo: {', '.join(fuera) or 'ninguna'})"
            )
            for ok, texto in r.controles:
                lineas.append(f"- {'✅' if ok else '❌'} {texto}")
            respuesta = renderizar(t.texto, t, tipo_de).strip().replace("\n", "\n> ")
            lineas += ["", "> " + respuesta, ""]
            if b and t.citas:
                citadas = "; ".join(
                    f"[{i}] {b.ofertas[i - 1].titulo} — {b.ofertas[i - 1].empresa}"
                    for i in t.citas
                    if i <= len(b.ofertas)
                )
                lineas += [f"**Ofertas citadas:** {citadas}", ""]
    return "\n".join(lineas)


def main() -> None:
    salida, meta = ejecutar()
    tipo_de = Catalogo.desde_bd(conectar_bd()).tipo_de
    DIR_EVIDENCIAS.mkdir(parents=True, exist_ok=True)
    nombre = f"asistente_lote_real_{datetime.now(LIMA):%Y-%m-%d}"
    (DIR_EVIDENCIAS / f"{nombre}.md").write_text(reporte(salida, meta, tipo_de), encoding="utf-8")

    def doc(t: Turno) -> dict:
        d = t.a_doc()
        if d.get("busqueda"):  # sin texto de los avisos (compromiso 7 del protocolo de R 2.1)
            for o in d["busqueda"]["ofertas"]:
                o.pop("fragmento", None)
        return d

    datos = [
        {
            "conversacion": n,
            "reabierta_igual": ok,
            "casos": [
                {
                    "caso": r.paso.caso,
                    "hu": r.paso.hu,
                    "aprobado": r.aprobado,
                    "controles": [{"ok": ok2, "detalle": d} for ok2, d in r.controles],
                    **doc(r.turno),
                }
                for r in rs
            ],
        }
        for n, rs, ok in salida
    ]
    (DIR_EVIDENCIAS / f"{nombre}.json").write_text(
        json.dumps(
            {"meta": meta, "conversaciones": datos}, ensure_ascii=False, indent=1, default=str
        ),
        encoding="utf-8",
    )
    print("Reporte:", DIR_EVIDENCIAS / f"{nombre}.md")


if __name__ == "__main__":
    main()
