class RespuestaBuilder:
    def __init__(self):
        self.respuesta = {}

    def agregar_usuario(self, usuario):
        self.respuesta["usuario"] = usuario
        return self

    def agregar_movimientos(self, movimientos):
        self.respuesta["movimientos"] = movimientos
        return self

    def build(self):
        return self.respuesta