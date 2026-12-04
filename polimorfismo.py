class Pajaro:
    def desplazar(self):
        print("Volar")

class Serpiente:
    def desplazar(self):
        print("Reptar")

def mover(animal):
    animal.desplazar()


if __name__ == "__main__":
    p = Pajaro()
    s = Serpiente()
    p.desplazar()
    s.desplazar()
    mover(p)
    mover(s)
