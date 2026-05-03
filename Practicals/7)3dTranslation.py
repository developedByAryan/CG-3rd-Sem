import turtle

screen = turtle.Screen()
screen.bgcolor("#0f172a")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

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

def translate3D(cube, tx, ty, tz):
    return [(x+tx, y+ty, z+tz) for x,y,z in cube]


cube = [
(-120,-120,0),(-40,-120,0),(-40,-40,0),(-120,-40,0),
(-120,-120,80),(-40,-120,80),(-40,-40,80),(-120,-40,80)
]

drawCube(cube,"cyan")

translated = translate3D(cube,150,120,60)

drawCube(translated,"yellow")

turtle.done()