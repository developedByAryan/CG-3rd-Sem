import turtle

# Screen setup
screen = turtle.Screen()
screen.bgcolor("#0f172a")

t = turtle.Turtle()
t.speed(0)
t.color("#14b8a6")
t.pensize(2)
t.penup()

def bresenham_line(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    x, y = x1, y1
    sx = 1 if x2 > x1 else -1
    sy = 1 if y2 > y1 else -1

    t.goto(x, y)
    t.pendown()

    if dx > dy:
        p = 2 * dy - dx
        for _ in range(dx):
            if p >= 0:
                y += sy
                p -= 2 * dx
            x += sx
            p += 2 * dy
            t.goto(x, y)
    else:
        p = 2 * dx - dy
        for _ in range(dy):
            if p >= 0:
                x += sx
                p -= 2 * dy
            y += sy
            p += 2 * dx
            t.goto(x, y)

    t.penup()

# ---- User Input ----
x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

# Draw line
bresenham_line(x1, y1, x2, y2)

turtle.done()