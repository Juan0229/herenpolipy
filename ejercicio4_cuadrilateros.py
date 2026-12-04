class Cuadrilatero:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    def calcula_area(self):
        return self.base * self.altura

class Cuadrado(Cuadrilatero):
    def __init__(self, lado):
        super().__init__(lado, lado)

class Rectangulo(Cuadrilatero):
    pass

class Trapezoide(Cuadrilatero):
    def calcula_area(self):
        return ((self.base + self.altura) / 2) * self.base


if __name__ == "__main__":
    figuras = [Cuadrado(5), Rectangulo(6, 4), Trapezoide(8, 5)]
    for f in figuras:
        print("Área:", f.calcula_area())
