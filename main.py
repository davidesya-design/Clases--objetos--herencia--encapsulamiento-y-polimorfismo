from modelos.planta import Planta
from modelos.flor import Flor
from servicios.jardin import Jardin

def main():
    jardin = Jardin()

    planta = Planta("Helecho")
    flor = Flor("Rosa", "Rojo")

    jardin.agregar_planta(planta)
    jardin.agregar_planta(flor)

    # Aquí se demuestra el polimorfismo
    jardin.mostrar_plantas()

if __name__ == "__main__":
    main()
