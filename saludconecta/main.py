import sys
import os
sys.path.append(os.path.dirname(__file__))

from app.servicios import ServicioUsuarios, ServicioCitas


usuarios = ServicioUsuarios()
citas = ServicioCitas(usuarios)


usuarios.registrar("Jose", "jose@test.com", "contra123")


usuarios.login("jose@test.com", "contra123")


citas.crear_cita("jose@test.com", "2026-03-15", "Cardiología")

print("Citas de Jose:", citas.citas_por_paciente("jose@test.com"))
