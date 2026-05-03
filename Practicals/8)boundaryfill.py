from PIL import Image, ImageDraw

width, height = 600, 400
img = Image.new("RGB", (width, height), "white")
draw = ImageDraw.Draw(img)

def get_pixel(x, y):
    if 0 <= x < width and 0 <= y < height:
        return img.getpixel((x, y))
    return None

def set_pixel(x, y, color):
    if 0 <= x < width and 0 <= y < height:
        img.putpixel((x, y), color)

def boundary_fill_4(x, y, fill_color, boundary_color):
    stack = [(x, y)]
    while stack:
        cx, cy = stack.pop()
        color = get_pixel(cx, cy)

        if color != boundary_color and color != fill_color:
            set_pixel(cx, cy, fill_color)

            stack.append((cx+1, cy))
            stack.append((cx-1, cy))
            stack.append((cx, cy+1))
            stack.append((cx, cy-1))

def boundary_fill_8(x, y, fill_color, boundary_color):
    stack = [(x, y)]
    while stack:
        cx, cy = stack.pop()
        color = get_pixel(cx, cy)

        if color != boundary_color and color != fill_color:
            set_pixel(cx, cy, fill_color)

            for dx in [-1,0,1]:
                for dy in [-1,0,1]:
                    if dx != 0 or dy != 0:
                        stack.append((cx+dx, cy+dy))

draw.rectangle([50,50,250,150], outline="black")

draw.rectangle([350,50,550,150], outline="black")


boundary_fill_4(100,100,(255,255,0),(0,0,0))  
boundary_fill_8(400,100,(255,0,0),(0,0,0))    

img.show()
img.save("fill_algorithms_output.png")