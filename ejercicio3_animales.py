class Animal:
    def vivir(self):
        print("El animal vive")

class Mamifero(Animal):
    def amamantar(self):
        print("El mamífero amamanta")

class Carnivoro(Mamifero):
    def cazar(self):
        print("El carnívoro caza")

class Leon(Carnivoro):
    def rugir(self):
        print("El león ruge")


if __name__ == "__main__":
    l = Leon()
    l.vivir()
    l.amamantar()
    l.cazar()
    l.rugir()
