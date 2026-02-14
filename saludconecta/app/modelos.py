class Paciente:
    def __init__(self, nombre, correo, password):
        self.nombre = nombre
        self.correo = correo
        self.password = password


class Cita:
    def __init__(self, paciente_correo, fecha, especialidad):
        self.paciente_correo = paciente_correo
        self.fecha = fecha
        self.especialidad = especialidad
