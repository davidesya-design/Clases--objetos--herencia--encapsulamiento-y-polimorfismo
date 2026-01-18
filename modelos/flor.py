from modelos.planta import Planta

# Clase Flor hereda de Planta
class Flor(Planta):
    def __init__(self, nombre, color):
        super().__init__(nombre)
        self.color = color

    # Método sobrescrito (polimorfismo)
    def describir(self):
        return f"Soy una flor {self.get_nombre()} de color {self.color}"
