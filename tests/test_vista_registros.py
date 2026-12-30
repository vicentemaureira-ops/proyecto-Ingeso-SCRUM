from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from src.backend.modelo import AsistenciaRepositorio, RegistroAsistencia

APP = str(Path(__file__).parent.parent / "app.py")


@pytest.fixture
def app(tmp_path, monkeypatch):
    """Abre la app en una carpeta temporal y entra a Ver registros, como lo haría una persona."""
    monkeypatch.chdir(tmp_path)
    repositorio = AsistenciaRepositorio()
    repositorio.guardar(RegistroAsistencia("Eva Mora", "Ayudante", "eva@u.cl", "2026-03-10 09:00:00"))
    repositorio.guardar(RegistroAsistencia("Luis Paz", "Académico", "luis@u.cl", "2026-07-02 12:00:00"))
    app = AppTest.from_file(APP, default_timeout=30).run()
    app.button[0].click().run()
    app.number_input[0].set_value(2026).run()
    return app


def test_muestra_el_anio(app):
    assert list(app.dataframe[0].value["Nombre completo"]) == ["Eva Mora", "Luis Paz"]


def test_avisa_si_no_hay_resultados(app):
    app.number_input[0].set_value(2024).run()
    assert not app.dataframe
    assert any("No se encontraron registros" in aviso.value for aviso in app.info)


def test_filtra_por_mes_y_dia(app):
    app.selectbox[0].select("Marzo").run()
    app.selectbox[1].select("10").run()
    assert list(app.dataframe[0].value["Nombre completo"]) == ["Eva Mora"]


def test_filtra_por_nombre(app):
    app.text_input[0].input("Luis").run()
    assert list(app.dataframe[0].value["Nombre completo"]) == ["Luis Paz"]


def test_filtra_por_cargo(app):
    app.selectbox[2].select("Ayudante").run()
    assert list(app.dataframe[0].value["Nombre completo"]) == ["Eva Mora"]