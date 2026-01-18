# Clase que gestiona las plantas
class Jardin:
    def __init__(self):
        self.plantas = []

    def agregar_planta(self, planta):
        self.plantas.append(planta)

    def mostrar_plantas(self):
        for planta in self.plantas:
            print(planta.describir())
