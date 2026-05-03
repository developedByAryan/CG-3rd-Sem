import turtle

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

screen = turtle.Screen()
screen.bgcolor("#0f172a")  

def plot(x, y):
    t.penup()
    t.goto(x, y)
    t.dot(4, "#38bdf8")  

def midpoint_circle_clockwise(xc, yc, r):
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


def midpoint_circle_anticlockwise(xc, yc, r):
    x = r
    y = 0
    p = 1 - r

    while y <= x:
        plot(xc + x, yc + y)
        plot(xc - x, yc + y)
        plot(xc + x, yc - y)
        plot(xc - x, yc - y)

        plot(xc + y, yc + x)
        plot(xc - y, yc + x)
        plot(xc + y, yc - x)
        plot(xc - y, yc - x)

        y += 1
        if p < 0:
            p = p + 2*y + 1
        else:
            x -= 1
            p = p + 2*y - 2*x + 1


midpoint_circle_clockwise(0, 0, 100)
midpoint_circle_anticlockwise(200, 0, 50)

turtle.done()