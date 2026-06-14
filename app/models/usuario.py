"""
Módulo que define las entidades de usuarios del sistema Help Desk.
Aplica encapsulamiento y herencia.
"""

class Usuario:
    def __init__(self, username, password, nombre, rol):
        self.username = username
        self.__password = password  # Atributo privado (Encapsulamiento)
        self.nombre = nombre
        self.rol = rol  # 'Empleado' o 'SoporteIT'

    def verificar_password(self, password):
        """Valida si la contraseña ingresada coincide."""
        return self.__password == password


class Empleado(Usuario):
    def __init__(self, username, password, nombre):
        # Hereda de la clase base Usuario
        super().__init__(username, password, nombre, rol="Empleado")


class SoporteIT(Usuario):
    def __init__(self, username, password, nombre):
        # Hereda de la clase base Usuario
        super().__init__(username, password, nombre, rol="SoporteIT")