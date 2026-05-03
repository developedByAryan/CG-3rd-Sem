import turtle
import math

screen = turtle.Screen()
screen.bgcolor("#0f172a")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.pensize(2)


def project3D(p):
    x = p[0] + p[2] * 0.5
    y = p[1] - p[2] * 0.5
    return x, y


def drawCube(cube, color):
    t.color(color)

    proj = [project3D(p) for p in cube]

    edges = [
        (0,1),(1,2),(2,3),(3,0),
        (4,5),(5,6),(6,7),(7,4),
        (0,4),(1,5),(2,6),(3,7)
    ]

    for e in edges:
        t.penup()
        t.goto(proj[e[0]])
        t.pendown()
        t.goto(proj[e[1]])


def rotateX(cube, angle):
    rad = math.radians(angle)
    rotated = []

    for x, y, z in cube:
        y_new = y * math.cos(rad) - z * math.sin(rad)
        z_new = y * math.sin(rad) + z * math.cos(rad)
        rotated.append((x, y_new, z_new))

    return rotated


def rotateY(cube, angle):
    rad = math.radians(angle)
    rotated = []

    for x, y, z in cube:
        x_new = x * math.cos(rad) + z * math.sin(rad)
        z_new = -x * math.sin(rad) + z * math.cos(rad)
        rotated.append((x_new, y, z_new))

    return rotated

def rotateZ(cube, angle):
    rad = math.radians(angle)
    rotated = []

    for x, y, z in cube:
        x_new = x * math.cos(rad) - y * math.sin(rad)
        y_new = x * math.sin(rad) + y * math.cos(rad)
        rotated.append((x_new, y_new, z))

    return rotated


cube = [
(-80,-80,0),(0,-80,0),(0,0,0),(-80,0,0),
(-80,-80,80),(0,-80,80),(0,0,80),(-80,0,80)
]

drawCube(cube, "cyan")


cube_x = [(x+200, y, z) for x,y,z in cube]
rotX = rotateX(cube_x, 45)
drawCube(rotX, "yellow")


cube_y = [(x-200, y, z) for x,y,z in cube]
rotY = rotateY(cube_y, 45)
drawCube(rotY, "orange")


cube_z = [(x, y+200, z) for x,y,z in cube]
rotZ = rotateZ(cube_z, 70)
drawCube(rotZ, "lime")


turtle.done()