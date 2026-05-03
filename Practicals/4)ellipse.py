import turtle

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

screen = turtle.Screen()
screen.bgcolor("#0f172a")
screen.title("Midpoint Ellipse Algorithm")

def plot(x, y):
    t.penup()
    t.goto(x, y)
    t.dot(4, "#38bdf8")  

def midpoint_ellipse(xc, yc, a, b):
    x = 0
    y = b

    a2 = a * a
    b2 = b * b

    p1 = b2 - a2 * b + 0.25 * a2
    dx = 2 * b2 * x
    dy = 2 * a2 * y

    while dx < dy:
        plot(xc + x, yc + y)
        plot(xc - x, yc + y)
        plot(xc + x, yc - y)
        plot(xc - x, yc - y)

        x += 1
        dx = dx + 2 * b2

        if p1 < 0:
            p1 = p1 + dx + b2
        else:
            y -= 1
            dy = dy - 2 * a2
            p1 = p1 + dx - dy + b2

    p2 = (b2 * (x + 0.5) ** 2) + (a2 * (y - 1) ** 2) - (a2 * b2)

    while y >= 0:
        plot(xc + x, yc + y)
        plot(xc - x, yc + y)
        plot(xc + x, yc - y)
        plot(xc - x, yc - y)

        y -= 1
        dy = dy - 2 * a2

        if p2 > 0:
            p2 = p2 + a2 - dy
        else:
            x += 1
            dx = dx + 2 * b2
            p2 = p2 + dx - dy + a2

screen.tracer(2)
midpoint_ellipse(0, 0, 150, 100)
screen.update()

turtle.done()