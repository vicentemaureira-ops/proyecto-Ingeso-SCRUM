#Pendiente: Explicar el test

import pytest

from src.backend.controlador import PersonaController
from src.backend.modelo import PersonaRepositorio
from src.simuladorCredencial import LectorSimulado


@pytest.fixture
def controlador(tmp_path):
    repositorio = PersonaRepositorio(str(tmp_path / "prueba.db"))
    return PersonaController(repositorio, LectorSimulado("123"))


def test_agrega_credencial_nueva(controlador):
    assert controlador.agregar_persona("123", "Ana Soto", "Ayudante", "ana@u.cl")
    assert controlador.esta_registrada("123")


def test_rechaza_credencial_repetida(controlador):
    controlador.agregar_persona("123", "Ana Soto", "Ayudante", "ana@u.cl")
    assert not controlador.agregar_persona("123", "Luis Rojas", "Académico", "luis@u.cl")


def test_rechaza_campos_vacios(controlador):
    assert not controlador.agregar_persona("123", "  ", "Ayudante", "ana@u.cl")
    assert not controlador.esta_registrada("123")


def test_sin_credencial_devuelve_none(controlador):
    controlador.SEGUNDOS_ESPERA = 0
    controlador._lector = LectorSimulado(None)
    assert controlador.esperar_credencial() is None