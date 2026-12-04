class Figura:
    def area(self):
        pass
    def perimetro(self):
        pass

class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio
    def area(self):
        return 3.1416 * self.radio * self.radio
    def perimetro(self):
        return 2 * 3.1416 * self.radio

class Cuadrado(Figura):
    def __init__(self, lado):
        self.lado = lado
    def area(self):
        return self.lado * self.lado
    def perimetro(self):
        return 4 * self.lado

class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    def area(self):
        return self.base * self.altura
    def perimetro(self):
        return 2 * (self.base + self.altura)


if __name__ == "__main__":
    figuras = [Circulo(5), Cuadrado(4), Rectangulo(6, 3)]
    for f in figuras:
        print("Área:", f.area(), "Perímetro:", f.perimetro())
