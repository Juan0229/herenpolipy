class Animal:
    def comer(self):
        print("El animal está comiendo")

class Perro(Animal):
    def ladrar(self):
        print("El perro está ladrando")

class PastorAleman(Perro):
    def cuidar(self):
        print("El pastor alemán está cuidando")


if __name__ == "__main__":
    perro = PastorAleman()
    perro.comer()
    perro.ladrar()
    perro.cuidar()
