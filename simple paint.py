from turtle import *

t = Turtle()

def draw(x, y):
    t.goto(x, y)

def move(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()

def goRight():
    t.goto(t.xcor() + 5, t.ycor())

def goLeft():
    t.goto(t.xcor() - 5, t.ycor())

def goBack():
    t.goto(t.xcor(),t.ycor() - 5)

def goForward():
    t.goto(t.xcor(),t.ycor() + 5)

def setRed():
    t.color('red')

def setBlue():
    t.color('blue')

def setYellow():
    t.color('yellow')

t.color('blue')
t.pensize(3)
t.shape('circle')
t.pendown()
t.speed(3)


def beginFill():
    t.begin_fill()

def endFill():
    t.end_fill()





scr = t.getscreen()
scr.listen()

scr.onkey(beginFill, 'q')
scr.onkey(endFill, 'z')
scr.onkey(goRight, 'd')
scr.onkey(goLeft, 'a')
scr.onkey(goBack, 's')
scr.onkey(goForward, 'w')
scr.onkey(setRed,'r')
scr.onkey(setBlue,'b')
scr.onkey(setYellow,'y')



scr.onscreenclick(move)



t.ondrag(draw)