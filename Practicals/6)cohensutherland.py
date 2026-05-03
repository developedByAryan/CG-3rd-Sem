import turtle

LEFT = 1
RIGHT = 2
BOTTOM = 4
TOP = 8

def compute_code(x, y, xw_min, yw_min, xw_max, yw_max):
    code = 0
    if x < xw_min:
        code |= LEFT
    elif x > xw_max:
        code |= RIGHT

    if y < yw_min:
        code |= BOTTOM
    elif y > yw_max:
        code |= TOP

    return code


def cohen_sutherland_clip(x1, y1, x2, y2, xw_min, yw_min, xw_max, yw_max):

    code1 = compute_code(x1, y1, xw_min, yw_min, xw_max, yw_max)
    code2 = compute_code(x2, y2, xw_min, yw_min, xw_max, yw_max)

    accept = False

    while True:

        if code1 == 0 and code2 == 0:
            accept = True
            break

        elif (code1 & code2) != 0:
            break

        else:

            code_out = code1 if code1 != 0 else code2

            if code_out & TOP:
                x = x1 + (x2 - x1) * (yw_max - y1) / (y2 - y1)
                y = yw_max

            elif code_out & BOTTOM:
                x = x1 + (x2 - x1) * (yw_min - y1) / (y2 - y1)
                y = yw_min

            elif code_out & RIGHT:
                y = y1 + (y2 - y1) * (xw_max - x1) / (x2 - x1)
                x = xw_max

            elif code_out & LEFT:
                y = y1 + (y2 - y1) * (xw_min - x1) / (x2 - x1)
                x = xw_min

            if code_out == code1:
                x1, y1 = x, y
                code1 = compute_code(x1, y1, xw_min, yw_min, xw_max, yw_max)
            else:
                x2, y2 = x, y
                code2 = compute_code(x2, y2, xw_min, yw_min, xw_max, yw_max)

    if accept:
        return (x1, y1), (x2, y2)
    else:
        return None


screen = turtle.Screen()
screen.bgcolor("#0f172a")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()


def draw_line(p1, p2, color):
    t.penup()
    t.goto(p1)
    t.pendown()
    t.color(color)
    t.goto(p2)
    t.penup()


def draw_window(xmin, ymin, xmax, ymax):
    t.penup()
    t.goto(xmin, ymin)
    t.pendown()
    t.color("white")

    for _ in range(2):
        t.forward(xmax - xmin)
        t.left(90)
        t.forward(ymax - ymin)
        t.left(90)

    t.penup()


window = (-150, -100, 150, 100)

x1, y1 = -200, 50
x2, y2 = 200, 120

draw_window(*window)

draw_line((x1, y1), (x2, y2), "red")

clipped = cohen_sutherland_clip(x1, y1, x2, y2, *window)

if clipped:
    draw_line(clipped[0], clipped[1], "cyan")

turtle.done()