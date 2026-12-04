class Circulo:
    PI = 3.1416
    def __init__(self, radio=0):
        self.radio = radio
    def leer_radio(self, radio):
        self.radio = radio
    def area(self):
        return Circulo.PI * self.radio * self.radio
    def circunferencia(self):
        return 2 * Circulo.PI * self.radio

class Cilindro(Circulo):
    def __init__(self, radio=0, altura=0):
        super().__init__(radio)
        self.altura = altura
    def area(self):
        return 2 * Circulo.PI * self.radio * (self.radio + self.altura)

class CilindroHueco(Cilindro):
    def __init__(self, radio=0, radio_interno=0, altura=0):
        super().__init__(radio, altura)
        self.radio_interno = radio_interno
    def area(self):
        area_externo = 2 * Circulo.PI * self.radio * (self.radio + self.altura)
        area_interno = 2 * Circulo.PI * self.radio_interno * self.altura
        return area_externo - area_interno


if __name__ == "__main__":
    c = Circulo(5)
    print("Círculo - Área:", c.area(), "Circunferencia:", c.circunferencia())

    cil = Cilindro(5, 10)
    print("Cilindro - Área:", cil.area())

    chill = CilindroHueco(5, 3, 10)
    print("Cilindro hueco - Área:", chill.area())
