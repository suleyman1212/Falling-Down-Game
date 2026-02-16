from turtle import Turtle

class stanjeIgralca(Turtle):
    def __init__(self):
        super().__init__()
        self.zdravje = 5
        self.prehranjenost = 5
        self.penup()
        self.hideturtle()
        self.izpisiStanje()

    def izpisiStanje(self):
        self.clear()
        self.goto(-300, 230)
        self.write(arg=f"Zdravje: {self.zdravje}", align="left", font=("courier", 18, "normal"))
        self.goto(-300, 210)
        self.write(arg=f"Prehranjenost: {self.prehranjenost}", align="left", font=("courier", 18, "normal"))

    def odstejZdravje(self):
        self.zdravje -= 1
        self.izpisiStanje()

    def odstejPrehranjenost(self):
        self.prehranjenost -= 1
        self.izpisiStanje()

    def pristejPrehranjenost(self):
        self.prehranjenost += 1
        self.izpisiStanje()

    def smrtOdLakote(self):
        self.goto(0, 0)
        self.write(arg=f"KONEC", align="center", font=("courier", 18, "normal"))
        self.goto(0, -20)
        self.write(arg=f"Umrl si od lakote", align="center", font=("courier", 12, "normal"))

    def smrtOdZastrupitve(self):
        self.goto(0, 0)
        self.write(arg=f"KONEC", align="center", font=("courier", 18, "normal"))
        self.goto(0, -20)
        self.write(arg=f"Umrl si od zastrupitve", align="center", font=("courier", 12, "normal"))