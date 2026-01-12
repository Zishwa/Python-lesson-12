import turtle
turtle.Screen().bgcolor("lightblue")
t = turtle.Turtle()
turtle.Screen().title("My Turtle Drawing")
turtle.Screen().setup(800,600)
side = 15
a = 360/side
for i in range(side):
    t.forward(100)
    t.left(a)

turtle.done()


