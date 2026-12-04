class Punto:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y
    def distancia(self, otro):
        return ((otro.x - self.x) ** 2 + (otro.y - self.y) ** 2) ** 0.5

class Circulo(Punto):
    def __init__(self, x, y, radio):
        super().__init__(x, y)
        self.radio = radio


if __name__ == "__main__":
    p1 = Punto(0, 0)
    p2 = Punto(3, 4)
    print("Distancia:", p1.distancia(p2))
    c = Circulo(0, 0, 5)
    print("Centro:", c.x, c.y, "Radio:", c.radio)
