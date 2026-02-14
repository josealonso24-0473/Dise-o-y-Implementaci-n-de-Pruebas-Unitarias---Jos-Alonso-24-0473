from .modelos import Paciente, Cita


class ServicioUsuarios:
    def __init__(self):
        self.usuarios = {}

    def _validar_correo(self, correo):
        if not correo:
            raise ValueError("El correo no puede estar vacío.")
        if "@" not in correo or "." not in correo:
            raise ValueError("El correo no es válido.")

    def _validar_password(self, password):
        if len(password) < 8:
            raise ValueError("La contraseña debe tener al menos 8 caracteres.")

    def registrar(self, nombre, correo, password):
        self._validar_correo(correo)
        self._validar_password(password)

        if correo in self.usuarios:
            raise ValueError("El usuario ya está registrado.")

        nuevo_usuario = Paciente(nombre, correo, password)
        self.usuarios[correo] = nuevo_usuario
        return True

    def login(self, correo, password):
        if correo not in self.usuarios:
            raise ValueError("El usuario no existe.")

        if self.usuarios[correo].password != password:
            raise ValueError("Contraseña incorrecta.")

        return True


class ServicioCitas:
    def __init__(self, servicio_usuarios):
        self.citas = []
        self.servicio_usuarios = servicio_usuarios

    def crear_cita(self, correo, fecha, especialidad):
        if correo not in self.servicio_usuarios.usuarios:
            raise ValueError("Paciente no registrado.")

        if not fecha:
            raise ValueError("La fecha no puede estar vacía.")

        if not especialidad:
            raise ValueError("Debe especificar una especialidad.")

        nueva_cita = Cita(correo, fecha, especialidad)
        self.citas.append(nueva_cita)
        return True

    def citas_por_paciente(self, correo):
        return [c for c in self.citas if c.paciente_correo == correo]
