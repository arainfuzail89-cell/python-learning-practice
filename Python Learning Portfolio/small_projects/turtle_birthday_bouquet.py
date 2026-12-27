import math
import random
import turtle as t

NAME = "FRIEND"  # put her name here

screen = t.Screen()
screen.setup(800, 700)
screen.bgcolor("#0f1028")
screen.title("Happy Birthday!")
screen.tracer(4)  # higher number = faster drawing
pen = t.Turtle(visible=False)
pen.speed(0)


def jump(x, y):
    pen.penup()
    pen.goto(x, y)
    pen.pendown()


def stem(x, y):
    """Curved stem from the bottom of the bouquet to the flower."""
    start, control = (0, -230), (x * 0.2, (y - 230) / 2)
    pen.color("#3fa34d")
    pen.pensize(6)
    jump(*start)
    for i in range(1, 41):
        s = i / 40
        pen.goto(
            (1 - s) ** 2 * start[0] + 2 * (1 - s) * s * control[0] + s ** 2 * x,
            (1 - s) ** 2 * start[1] + 2 * (1 - s) * s * control[1] + s ** 2 * y,
        )


def petal(x, y, angle, size, color):
    jump(x, y)
    pen.setheading(angle - 30)
    pen.color("white", color)
    pen.pensize(1)
    pen.begin_fill()
    for _ in range(2):
        pen.circle(size, 60)
        pen.left(120)
    pen.end_fill()


def flower(x, y, size, color):
    for i in range(10):
        petal(x, y, i * 36, size, color)
    jump(x, y - size * 0.22)
    pen.setheading(0)
    pen.color("#ffd23f")
    pen.begin_fill()
    pen.circle(size * 0.22)
    pen.end_fill()


flowers = [
    (0, 190, 75, "#ff4d6d"),
    (-150, 110, 65, "#ff8fab"),
    (150, 110, 65, "#c77dff"),
    (-75, 45, 60, "#ffa94d"),
    (80, 40, 60, "#4dabf7"),
]

for x, y, _, _ in flowers:
    stem(x, y)

for f in flowers:
    flower(*f)

# ribbon
for side in (0, 180):
    petal(0, -190, side + 10, 55, "#e63946")
    petal(0, -190, 270 + (25 if side else -25), 50, "#e63946")

# sparkles
for _ in range(60):
    jump(random.randint(-380, 380), random.randint(-180, 320))
    pen.dot(random.randint(2, 5), "#fff3b0")

jump(0, -285)
pen.color("#ffd6e0")
pen.write(f"Happy Birthday, {NAME}!", align="center", font=("Georgia", 30, "bold"))
jump(0, -320)
pen.color("white")
pen.write("May your year bloom beautifully", align="center", font=("Georgia", 16, "italic"))

screen.update()
t.done()