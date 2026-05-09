class ConexionDB:
    _instancia = None

    @staticmethod
    def obtener_instancia():
        if ConexionDB._instancia is None:
            ConexionDB._instancia = ConexionDB()
        return ConexionDB._instancia