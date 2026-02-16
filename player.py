from turtle import Turtle

class Igralec(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.setheading(90)
        self.penup()
        self.shapesize(2, 2)
        self.shapesize(3, 3)
        self.tocke = 0
        self.goto(0, -250)