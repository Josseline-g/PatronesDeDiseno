class ReportePDF:
    def generar(self):
        return "Reporte PDF generado"

class ReporteExcel:
    def generar(self):
        return "Reporte Excel generado"

class ReporteFactory:
    @staticmethod
    def crear_reporte(tipo):
        if tipo == "pdf":
            return ReportePDF()
        elif tipo == "excel":
            return ReporteExcel()