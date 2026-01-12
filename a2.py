import turtle
wind=  turtle.Screen()
wind.bgcolor("lightblue")
t = turtle.Turtle()
s= 0
while True:
  for i in range(5):
    t.fd(s+1)
    t.left(72)
    s=s-5
  s=s+1
 