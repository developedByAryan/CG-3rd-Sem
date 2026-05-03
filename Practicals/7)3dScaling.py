import turtle

screen = turtle.Screen()
screen.bgcolor("#0f172a")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

def project3D(p):
    x=p[0]+p[2]*0.5
    y=p[1]-p[2]*0.5
    return x,y

def drawCube(cube,color):

    t.color(color)

    proj=[project3D(p) for p in cube]

    edges=[
    (0,1),(1,2),(2,3),(3,0),
    (4,5),(5,6),(6,7),(7,4),
    (0,4),(1,5),(2,6),(3,7)
    ]

    for e in edges:
        t.penup()
        t.goto(proj[e[0]])
        t.pendown()
        t.goto(proj[e[1]])

def scale3D(cube,sx,sy,sz):

    scaled=[]

    for x,y,z in cube:
        scaled.append((x*sx,y*sy,z*sz))

    return scaled


cube=[
(40,-40,0),(120,-40,0),(120,40,0),(40,40,0),
(40,-40,60),(120,-40,60),(120,40,60),(40,40,60)
]

drawCube(cube,"cyan")

scaled=scale3D(cube,2,2,2)

drawCube(scaled,"lime")

turtle.done()