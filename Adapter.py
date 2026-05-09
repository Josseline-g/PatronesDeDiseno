class BancoAdapter:
    def convertir_datos(self, datos_externos):
        return {
            "monto": datos_externos["amount"],
            "fecha": datos_externos["date"]
        }