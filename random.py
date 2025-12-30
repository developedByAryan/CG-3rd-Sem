import turtle
import math

# Screen setup
screen = turtle.Screen()
screen.bgcolor("black")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.pensize(2)

angle_offset = 0

def draw_black_hole(rotation):
    t.clear()
    t.penup()
    t.goto(0, 0)
    t.pendown()

    # Event horizon (center dark circle)
    t.color("#000000")
    t.begin_fill()
    t.circle(40)
    t.end_fill()

    # Accretion disk
    for i in range(80):
        angle = i * 6 + rotation
        radius = 50 + i * 1.5

        x = radius * math.cos(math.radians(angle))
        y = radius * math.sin(math.radians(angle))

        t.penup()
        t.goto(x, y)
        t.pendown()

        t.color("#22d3ee" if i % 2 == 0 else "#14b8a6")
        t.forward(8)

def animate():
    global angle_offset
    draw_black_hole(angle_offset)
    angle_offset += 2     # rotation speed
    screen.update()
    screen.ontimer(animate, 40)

animate()
turtle.done()
