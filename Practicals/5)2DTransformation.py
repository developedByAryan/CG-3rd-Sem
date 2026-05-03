import turtle
import math

screen = turtle.Screen()
screen.bgcolor("#0f172a")
t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.color("#38bdf8") 

def draw_polygon(points):
    t.penup()
    t.goto(points[0])
    t.pendown()
    for point in points[1:] + [points[0]]:
        t.goto(point)
    t.penup()

def translate(points, tx, ty):
    return [(x + tx, y + ty) for x, y in points]

def rotate(points, angle):
    rad = math.radians(angle)
    return [(x * math.cos(rad) - y * math.sin(rad),
             x * math.sin(rad) + y * math.cos(rad)) for x, y in points]

def scale(points, sx, sy):
    return [(x * sx, y * sy) for x, y in points]

def reflect(points, axis):
    if axis == 'x':
        return [(x, -y) for x, y in points]
    elif axis == 'y':
        return [(-x, y) for x, y in points]
    elif axis == 'origin':
        return [(-x, -y) for x, y in points]

def shear(points, shx=0, shy=0):
    return [(x + shx*y, y + shy*x) for x, y in points]

polygon = [(0, 0), (100, 0), (80, 80), (0, 50)]
draw_polygon(polygon)

# t.color("yellow")
# translated = translate(polygon, 50, 30)
# draw_polygon(translated)

# t.color("beige")
# rotated = rotate(polygon, 45)
# draw_polygon(rotated)

# t.color("orange")
# scaled = scale(polygon, 1.5, 0.5)
# draw_polygon(scaled)

# t.color("chartreuse")
# reflected_x = reflect(polygon, 'x')
# draw_polygon(reflected_x)

# t.color("pink")
# reflected_y = reflect(polygon, 'y')
# draw_polygon(reflected_y)

# t.color("white")
# reflected_origin = reflect(polygon, 'origin')
# draw_polygon(reflected_origin)

t.color("cyan")
sheared = shear(polygon, shx=0.5, shy=0)
draw_polygon(sheared)

turtle.done()