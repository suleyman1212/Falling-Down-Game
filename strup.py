from turtle import Turtle
import random


class strupenaBarva(Turtle):
    def __init__(self):
        super().__init__()
        self.colors = ("red", "yellow", "blue", "green")
        self.strup = random.choice(self.colors)
        self.penup()
        self.hideturtle()
        self.izpisi()

    def noveBarve(self):
        nova_barva = random.choice(self.colors)
        while nova_barva == self.strup:
            nova_barva = random.choice(self.colors)
        self.strup = nova_barva
        self.izpisi()

    def izpisi(self):
        self.clear()
        self.goto(-300, 250)
        self.write(arg=f"Strupena barva je {self.strup}", align="left", font=("courier", 18, "normal"))