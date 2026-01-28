import turtle
def draw_square():
    window = turtle.Screen()
    window.bgcolor("lightblue")
    screen = turtle.Turtle()
    screen.pensize(5)
    for i in range(4):
        screen.forward(200)
        screen.right(90)
    turtle.done()
draw_square()