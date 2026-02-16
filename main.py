from turtle import Screen
from player import Igralec
from objects import Objekt
from strup import strupenaBarva
from stanje import stanjeIgralca
import random
import time

ekran = Screen()
ekran.bgcolor("white")
ekran.screensize(canvwidth=600, canvheight=600)
ekran.listen()
ekran.tracer(0)
ekran.update()

igralec = Igralec()
seDogaja = True
stObjektov = 6
objekti = []
cas = 0.05
prveTocke = 0
strup = strupenaBarva()
izpisStanja = stanjeIgralca()
cikel = 0
rob = 0

def desno():
    igralec.goto(igralec.xcor() + 15, igralec.ycor())

def levo():
    igralec.goto(igralec.xcor() - 15, igralec.ycor())

ekran.onkeypress(desno, "Right")
ekran.onkeypress(levo, "Left")

for a in range(stObjektov):
    stvar = Objekt()
    stvar.goto(random.randint(-300, 300), 300)
    stvar.speed_value = random.randint(20, 25)
    objekti.append(stvar)

while seDogaja:
    time.sleep(cas)
    rob = random.randint(5, 10)
    for zadeva in objekti[:]:
        zadeva.move_down()
        if zadeva.ycor() < -290:
            zadeva.goto(random.randint(-300, 300), 300)
            zadeva.speed_value = random.randint(5, 10)
            if zadeva.color()[0] == strup.strup:
                izpisStanja.odstejPrehranjenost()
        if igralec.tocke >= prveTocke + 5:
            prveTocke = igralec.tocke
            for _ in range(random.randint(2, 4)):
                nov_objekt = Objekt()
                nov_objekt.goto(random.randint(-300, 300), 300)
                nov_objekt.speed_value = random.uniform(0.5, 2.0)
                objekti.append(nov_objekt)
        if zadeva.distance(igralec) < 40:
            zadeva.hideturtle()
            objekti.remove(zadeva)
            igralec.tocke += 1
            cikel += 1
            if zadeva.color()[0] == strup.strup:
                izpisStanja.odstejZdravje()
            elif zadeva.color()[0] != strup.strup and izpisStanja.prehranjenost < 5:
                izpisStanja.pristejPrehranjenost()
            if len(objekti) < 12:
                nov_objekt = Objekt()
                nov_objekt.goto(random.randint(-300, 300), 300)
                nov_objekt.speed_value = random.randint(5, 10)
                objekti.append(nov_objekt)
        if izpisStanja.prehranjenost == 0:
            izpisStanja.smrtOdLakote()
            seDogaja = False
        if izpisStanja.zdravje == 0:
            izpisStanja.smrtOdZastrupitve()
            seDogaja = False
    if cikel == rob:
        strup.noveBarve()
        cikel = 0
        rob = random.randint(5, 10)

    ekran.update()

ekran.exitonclick()