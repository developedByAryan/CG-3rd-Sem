import turtle

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

screen = turtle.Screen()
screen.bgcolor("white")

def plot(x, y):
    t.penup()
    t.goto(x, y)
    t.dot(4, "black")

def midpoint_circle(xc, yc, r):
    x = 0
    y = r
    p = 1 - r   

    while x <= y:
        plot(xc + x, yc + y)
        plot(xc - x, yc + y)
        plot(xc + x, yc - y)
        plot(xc - x, yc - y)

        plot(xc + y, yc + x)
        plot(xc - y, yc + x)
        plot(xc + y, yc - x)
        plot(xc - y, yc - x)

        x += 1

        if p < 0:
            p = p + 2*x + 1
        else:
            y -= 1
            p = p + 2*x - 2*y + 1



midpoint_circle(0, 0, 100)