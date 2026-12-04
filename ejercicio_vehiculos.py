class Vehiculo:
    def __init__(self, marca):
        self.marca = marca

class Automovil(Vehiculo):
    def __init__(self, marca, modelo):
        super().__init__(marca)
        self.modelo = modelo

class Deportivo(Automovil):
    def __init__(self, marca, modelo, velocidad_maxima):
        super().__init__(marca, modelo)
        self.velocidad_maxima = velocidad_maxima

    def mostrar_datos(self):
        print("Marca:", self.marca)
        print("Modelo:", self.modelo)
        print("Velocidad máxima:", self.velocidad_maxima, "km/h")


if __name__ == "__main__":
    auto = Deportivo("Toyota", "Supra", 250)
    auto.mostrar_datos()
