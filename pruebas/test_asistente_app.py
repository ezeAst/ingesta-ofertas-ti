"""Prueba de humo de la interfaz del asistente (R 3.4): HU-14 y HU-15 sobre datos de prueba.

No envía ninguna pregunta, así que no llama al LLM."""

import pytest
from streamlit.testing.v1 import AppTest

from ingesta.asistente.cuentas import Cuentas
from ingesta.campana import ejecutar_campana
from ingesta.config import RAIZ

from .test_campana import simular_portales

APP = str(RAIZ / "src" / "ingesta" / "asistente" / "app.py")


def _ejemplos() -> list[tuple[str, str]]:
    """EJEMPLOS se lee del código fuente: importar la app la ejecutaría."""
    import ast
    from pathlib import Path

    arbol = ast.parse(Path(APP).read_text(encoding="utf-8"))
    for nodo in arbol.body:
        if isinstance(nodo, ast.Assign) and getattr(nodo.targets[0], "id", "") == "EJEMPLOS":
            return ast.literal_eval(nodo.value)
    raise AssertionError("EJEMPLOS no está en la app")


pytestmark = [pytest.mark.integracion, pytest.mark.respx(assert_all_called=False)]


def test_as_conversacion_vacia_muestra_ejemplos_y_fecha(
    respx_mock, bd, dep, params_bow, monkeypatch
):
    simular_portales(respx_mock, params_bow)
    respx_mock.route(host="embeddings").pass_through()
    respx_mock.route(host="qdrant").pass_through()
    ejecutar_campana(dep())
    monkeypatch.setenv("MONGO_BD", bd.name)
    usuario = Cuentas(bd).registrar("prueba_app", "clave-de-prueba")

    at = AppTest.from_file(APP, default_timeout=120)
    at.session_state["usuario"] = usuario
    at.session_state["gasto"] = {"entrada": 0, "salida": 0, "costo": 0.0}
    at.session_state["conv_id"] = None
    at.session_state["turnos"] = []
    at.session_state["vista"] = "chat"
    at.run()

    assert not at.exception, at.exception
    botones = [b.label for b in at.button]
    ejemplos = _ejemplos()
    for _, ejemplo in ejemplos:  # HU-14: 4 a 6 preguntas de ejemplo como botones
        assert any(ejemplo in b for b in botones), ejemplo
    assert 4 <= len(ejemplos) <= 6
    leyendas = " ".join(c.value for c in at.sidebar.caption)
    assert "3 ofertas · actualizadas al" in leyendas  # HU-15: total y fecha de actualización
