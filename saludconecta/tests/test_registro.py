import sys, os


ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT_DIR)

import pytest
from app.servicios import ServicioUsuarios


def setup_function():
    global servicio
    servicio = ServicioUsuarios()


def test_registro_valido():
    resultado = servicio.registrar("Jose", "jose@test.com", "password123")
    assert resultado is True


def test_correo_vacio():
    with pytest.raises(ValueError):
        servicio.registrar("Jose", "", "password123")


def test_correo_invalido():
    with pytest.raises(ValueError):
        servicio.registrar("Jose", "correo_malo", "password123")


def test_password_corta():
    with pytest.raises(ValueError):
        servicio.registrar("Jose", "jose@test.com", "123")


def test_usuario_ya_registrado():
    servicio.registrar("Jose", "jose@test.com", "password123")
    with pytest.raises(ValueError):
        servicio.registrar("Jose", "jose@test.com", "password123")
