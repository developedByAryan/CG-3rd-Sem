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

def flood_fill_4(x, y, target_color, fill_color):
    stack = [(x, y)]
    while stack:
        cx, cy = stack.pop()
        color = get_pixel(cx, cy)

        if color == target_color:
            set_pixel(cx, cy, fill_color)

            stack.append((cx+1, cy))
            stack.append((cx-1, cy))
            stack.append((cx, cy+1))
            stack.append((cx, cy-1))

def flood_fill_8(x, y, target_color, fill_color):
    stack = [(x, y)]
    while stack:
        cx, cy = stack.pop()
        color = get_pixel(cx, cy)

        if color == target_color:
            set_pixel(cx, cy, fill_color)

            for dx in [-1,0,1]:
                for dy in [-1,0,1]:
                    if dx != 0 or dy != 0:
                        stack.append((cx+dx, cy+dy))

draw.rectangle([50,250,250,350], outline="black")

draw.rectangle([350,250,550,350], outline="black")

flood_fill_4(100,300,(255,255,255),(0,255,0)) 
flood_fill_8(400,300,(255,255,255),(0,0,255)) 

img.show()
img.save("fill_algorithms_output.png")