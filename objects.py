from turtle import Turtle
import random

class Objekt(Turtle):
    def __init__(self):
        super().__init__()
        self.shapes = ("circle", "square", "triangle")
        self.colors = ("red", "yellow", "blue", "green")
        self.shapesize(2, 2)
        self.shape(random.choice(self.shapes))
        self.color(random.choice(self.colors))
        self.hitrost = random.randint(5, 10)
        self.penup()

    def move_down(self):
        self.sety(self.ycor() - self.hitrost)