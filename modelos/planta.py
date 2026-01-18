# Clase base Planta
# Aplica encapsulación usando un atributo privado

class Planta:
    def __init__(self, nombre):
        self.__nombre = nombre  # atributo encapsulado

    def get_nombre(self):
        return self.__nombre

    # Método que será sobrescrito (polimorfismo)
    def describir(self):
        return f"Soy una planta llamada {self.__nombre}"
