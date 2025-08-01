"""
Modelo de datos para requisitos (funcionales, no funcionales, etc)
"""

class Requirement:
    def __init__(self, texto, tipo=None, prioridad=None):
        self.texto = texto
        self.tipo = tipo
        self.prioridad = prioridad

    def __str__(self):
        return f"[{self.prioridad}] {self.texto}"
