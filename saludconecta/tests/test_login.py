import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from app.servicios import ServicioUsuarios


def setup_function():
    global servicio
    servicio = ServicioUsuarios()
    servicio.registrar("Jose", "jose@test.com", "password123")


def test_login_valido():
    assert servicio.login("jose@test.com", "password123") is True


def test_usuario_no_existe():
    with pytest.raises(ValueError):
        servicio.login("nadie@test.com", "password123")


def test_password_incorrecta():
    with pytest.raises(ValueError):
        servicio.login("jose@test.com", "incorrecta")
