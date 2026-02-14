import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from app.servicios import ServicioUsuarios, ServicioCitas


def setup_function():
    global usuarios, citas
    usuarios = ServicioUsuarios()
    citas = ServicioCitas(usuarios)

    usuarios.registrar("Jose", "jose@test.com", "password123")


def test_creacion_cita_valida():
    resultado = citas.crear_cita("jose@test.com", "2026-03-15", "Cardiología")
    assert resultado is True


def test_creacion_cita_usuario_no_registrado():
    with pytest.raises(ValueError):
        citas.crear_cita("otro@test.com", "2026-02-10", "Dermatología")


def test_creacion_cita_fecha_vacia():
    with pytest.raises(ValueError):
        citas.crear_cita("jose@test.com", "", "Cardiología")


def test_creacion_cita_especialidad_vacia():
    with pytest.raises(ValueError):
        citas.crear_cita("jose@test.com", "2026-03-15", "")


def test_citas_por_paciente():
    citas.crear_cita("jose@test.com", "2026-03-15", "Cardiología")
    citas.crear_cita("jose@test.com", "2026-04-01", "Pediatría")

    resultado = citas.citas_por_paciente("jose@test.com")
    assert len(resultado) == 2
