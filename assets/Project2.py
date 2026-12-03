# Name: Jordan Gelhar
# Date: October 13, 2026
# Description: Underwater area with bubbles, seaweed, sand, fish, and birds


import turtle
import math


def setup_turtle():
    t = turtle.Turtle()
    t.speed(0)
    screen = turtle.Screen()
    screen.setup(width=800, height=600)
    screen.title("Underwater Scene")
    return t, screen


def draw_rectangle(t, width, height, fill_color=None):
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()

    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height)
        t.right(90)

    if fill_color:
        t.end_fill()


def draw_square(t, size, fill_color=None):
    draw_rectangle(t, size, size, fill_color)


def draw_triangle(t, size, fill_color=None):
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()

    for _ in range(3):
        t.forward(size)
        t.left(120)

    if fill_color:
        t.end_fill()


def draw_circle(t, radius, fill_color=None):
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()

    t.circle(radius)

    if fill_color:
        t.end_fill()


def draw_polygon(t, sides, size, fill_color=None):
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()

    angle = 360 / sides
    for _ in range(sides):
        t.forward(size)
        t.left(angle)

    if fill_color:
        t.end_fill()


def draw_curve(t, length, height, steps=100):
    for i in range(steps):
        x = i / steps * length
        y = math.sin(i / steps * math.pi) * height
        t.goto(t.xcor() + length / steps, t.ycor() + y / steps)

    t.setheading(0)


def jump_to(t, x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()


def draw_scene(t):
    screen = t.getscreen()
    screen.bgcolor("lightskyblue")
    t.pensize(2)

    # Sky above the water
    jump_to(t, -400, 300)
    t.setheading(0)
    t.fillcolor("lightblue")
    t.begin_fill()
    for _ in range(2):
        t.forward(800)
        t.right(90)
        t.forward(55)
        t.right(90)
    t.end_fill()

    # Sand floor
    jump_to(t, -400, -190)
    t.setheading(0)
    draw_rectangle(t, 800, 110, "goldenrod")

    # Lighter strip of sand
    jump_to(t, -400, -190)
    t.setheading(0)
    draw_rectangle(t, 800, 12, "khaki")

    # Small patches in the sand
    jump_to(t, -270, -245)
    draw_circle(t, 5, "darkgoldenrod")

    jump_to(t, -80, -270)
    draw_circle(t, 7, "darkgoldenrod")

    jump_to(t, 150, -235)
    draw_circle(t, 5, "darkgoldenrod")

    jump_to(t, 290, -275)
    draw_circle(t, 6, "darkgoldenrod")

    # Seaweed on the left
    jump_to(t, -300, -190)
    t.setheading(0)
    draw_triangle(t, 75, "darkgreen")

    jump_to(t, -275, -190)
    t.setheading(0)
    draw_triangle(t, 55, "forestgreen")

    jump_to(t, -240, -190)
    t.setheading(0)
    draw_triangle(t, 65, "green")

    # Seaweed on the right
    jump_to(t, 220, -190)
    t.setheading(0)
    draw_triangle(t, 60, "darkgreen")

    jump_to(t, 250, -190)
    t.setheading(0)
    draw_triangle(t, 85, "forestgreen")

    jump_to(t, 285, -190)
    t.setheading(0)
    draw_triangle(t, 50, "green")

    # Pink fish tail
    jump_to(t, -240, 100)
    t.setheading(0)
    t.fillcolor("deeppink")
    t.begin_fill()
    t.goto(-205, 120)
    t.goto(-205, 80)
    t.goto(-240, 100)
    t.end_fill()

    # Pink fish body
    jump_to(t, -210, 100)
    t.setheading(0)
    t.pencolor("deeppink")
    t.fillcolor("hotpink")
    t.begin_fill()
    t.goto(-190, 120)
    t.goto(-150, 120)
    t.goto(-130, 100)
    t.goto(-150, 80)
    t.goto(-190, 80)
    t.goto(-210, 100)
    t.end_fill()

    # Blue fish tail
    jump_to(t, 45, -20)
    t.setheading(0)
    t.pencolor("royalblue")
    t.fillcolor("royalblue")
    t.begin_fill()
    t.goto(75, 0)
    t.goto(75, -40)
    t.goto(45, -20)
    t.end_fill()

    # Blue fish body
    jump_to(t, 70, -20)
    t.setheading(0)
    t.pencolor("royalblue")
    t.fillcolor("dodgerblue")
    t.begin_fill()
    t.goto(90, 0)
    t.goto(130, 0)
    t.goto(150, -20)
    t.goto(130, -40)
    t.goto(90, -40)
    t.goto(70, -20)
    t.end_fill()

    # Bubbles
    jump_to(t, -310, 170)
    draw_circle(t, 16, "lightcyan")

    jump_to(t, -305, 194)
    draw_circle(t, 5, "white")

    jump_to(t, -60, 210)
    draw_circle(t, 13, "lightcyan")

    jump_to(t, -56, 230)
    draw_circle(t, 4, "white")

    jump_to(t, 15, 100)
    draw_circle(t, 18, "lightcyan")

    jump_to(t, 21, 126)
    draw_circle(t, 5, "white")

    jump_to(t, 230, 170)
    draw_circle(t, 20, "lightcyan")

    jump_to(t, 237, 200)
    draw_circle(t, 6, "white")

    jump_to(t, 300, 35)
    draw_circle(t, 14, "lightcyan")

    jump_to(t, 305, 56)
    draw_circle(t, 4, "white")

    # Three squiggle birds above the water
    t.pencolor("darkslategray")
    t.pensize(2)

    # Bird 1
    jump_to(t, -250, 290)
    t.setheading(45)
    t.circle(-12, 90)
    t.circle(12, 90)

    # Bird 2
    jump_to(t, -70, 275)
    t.setheading(45)
    t.circle(-9, 90)
    t.circle(9, 90)

    # Bird 3
    jump_to(t, 150, 295)
    t.setheading(45)
    t.circle(-14, 90)
    t.circle(14, 90)

    # Main white water surface line
    jump_to(t, -400, 245)
    t.setheading(0)
    t.pencolor("white")
    t.pensize(3)
    t.forward(800)

    # Second cyan line on water surface
    jump_to(t, -400, 239)
    t.setheading(0)
    t.pencolor("lightcyan")
    t.pensize(2)
    t.forward(800)

    t.pensize(1)
    t.pencolor("black")
    t.hideturtle()


def main():
    t, screen = setup_turtle()
    draw_scene(t)
    screen.mainloop()


if __name__ == "__main__":
    main()