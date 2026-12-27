"""Pruebas unitarias para el módulo de vista principal (HU-06)."""

from src.frontend.vista import (
    EstadoLectura,
    EstadoMenu,
    MENSAJE_CREDENCIAL_INVALIDA,
)


def test_menu_muestra_las_tres_opciones() -> None:
    """Verifica que el menú contenga las tres opciones requeridas."""
    estado = EstadoMenu()
    opciones = estado.obtener_opciones_menu()

    assert opciones == ("Ver registros", "Agregar credencial", "Préstamo")


def test_prestamo_desactivado_al_inicio() -> None:
    """Verifica que 'Préstamo' inicie desactivado sin lectura previa."""
    estado = EstadoMenu()

    assert estado.prestamo_habilitado() is False


def test_credencial_no_registrada_muestra_invalida() -> None:
    """Verifica mensaje de error y bloqueo ante credencial no registrada."""
    estado = EstadoMenu()
    tipo, mensaje = estado.registrar_resultado_lectura(
        EstadoLectura.NO_REGISTRADA,
    )

    assert tipo == "error"
    assert mensaje == MENSAJE_CREDENCIAL_INVALIDA
    assert estado.prestamo_habilitado() is False


def test_lectura_fallida_muestra_invalida() -> None:
    """Verifica mensaje de error y bloqueo ante fallo de lectura."""
    estado = EstadoMenu()
    tipo, mensaje = estado.registrar_resultado_lectura(
        EstadoLectura.FALLO_LECTURA,
    )

    assert tipo == "error"
    assert mensaje == MENSAJE_CREDENCIAL_INVALIDA
    assert estado.prestamo_habilitado() is False


def test_lectura_correcta_confirma_y_habilita_prestamo() -> None:
    """Verifica confirmación y activación de 'Préstamo' tras lectura válida."""
    estado = EstadoMenu()
    tipo, mensaje = estado.registrar_resultado_lectura(
        EstadoLectura.VALIDA,
        "Ana Pérez",
    )

    assert tipo == "exito"
    assert "confirmado" in mensaje.lower()
    assert "Ana Pérez" in mensaje
    assert estado.prestamo_habilitado() is True


def test_lectura_invalida_desactiva_prestamo_previo() -> None:
    """Verifica que una lectura fallida desactive un préstamo ya habilitado."""
    estado = EstadoMenu()
    estado.registrar_resultado_lectura(EstadoLectura.VALIDA, "Ana Pérez")
    estado.registrar_resultado_lectura(EstadoLectura.FALLO_LECTURA)

    assert estado.prestamo_habilitado() is False