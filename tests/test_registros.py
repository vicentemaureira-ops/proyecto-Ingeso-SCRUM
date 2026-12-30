import pytest

from src.backend.controlador import RegistroController
from src.backend.modelo import AsistenciaRepositorio, RegistroAsistencia


@pytest.fixture
def controlador(tmp_path):
    """Crea una base temporal con registros de ejemplo, para no tocar la real."""
    repositorio = AsistenciaRepositorio(str(tmp_path / "prueba.db"))
    repositorio.guardar(RegistroAsistencia("Eva Mora", "Ayudante", "eva@u.cl", "2026-03-10 18:00:00"))
    repositorio.guardar(RegistroAsistencia("Luis Paz", "Académico", "luis@u.cl", "2026-03-10 09:00:00"))
    repositorio.guardar(RegistroAsistencia("Eva Mora", "Ayudante", "eva@u.cl", "2026-07-02 12:00:00"))
    repositorio.guardar(RegistroAsistencia("Luis Paz", "Académico", "luis@u.cl", "2025-11-20 10:00:00"))
    return RegistroController(repositorio)


def test_ordenado_por_hora(controlador):
    registros = controlador.buscar(2026, 3, 10)
    assert [registro.fecha_hora for registro in registros] == ["2026-03-10 09:00:00", "2026-03-10 18:00:00"]


def test_sin_resultados(controlador):
    assert controlador.buscar(2024) == []


def test_rechaza_dia_sin_mes(controlador):
    with pytest.raises(ValueError):
        controlador.buscar(2026, dia=10)



def test_por_anio(controlador):
    registros = controlador.buscar(2025)
    assert [registro.fecha_hora for registro in registros] == ["2025-11-20 10:00:00"]


def test_por_mes(controlador):
    registros = controlador.buscar(2026, 7)
    assert [registro.fecha_hora for registro in registros] == ["2026-07-02 12:00:00"]


def test_por_nombre(controlador):
    registros = controlador.buscar(2026, nombre="Eva")
    assert [registro.fecha_hora for registro in registros] == ["2026-03-10 18:00:00", "2026-07-02 12:00:00"]


def test_por_cargo(controlador):
    registros = controlador.buscar(2026, cargo="Académico")
    assert [registro.nombre_completo for registro in registros] == ["Luis Paz"]

