class Deportes:
    def jugar(self):
        print("Practicando un deporte")

class Futbol(Deportes):
    def jugar(self):
        print("Jugando fútbol")

class Baloncesto(Deportes):
    def jugar(self):
        print("Jugando baloncesto")

class Volley_Ball(Deportes):
    def jugar(self):
        print("Jugando voleibol")


if __name__ == "__main__":
    f = Futbol()
    b = Baloncesto()
    v = Volley_Ball()
    f.jugar()
    b.jugar()
    v.jugar()
