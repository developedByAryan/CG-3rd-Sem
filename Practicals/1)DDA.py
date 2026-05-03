import turtle

screen = turtle.Screen()
screen.bgcolor("#0f172a")

t = turtle.Turtle()
t.speed(0)
t.color("#38bdf8") 
t.pensize(2)
t.penup()

def dda_line(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1

    steps = max(abs(dx), abs(dy))

    x_inc = dx / steps
    y_inc = dy / steps

    x = x1
    y = y1

    t.goto(round(x), round(y))
    t.pendown()

    for _ in range(steps):
        x += x_inc
        y += y_inc
        t.goto(round(x), round(y))

    t.penup()

x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))


dda_line(x1, y1, x2, y2)

turtle.done()