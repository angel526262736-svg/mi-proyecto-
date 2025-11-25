import turtle
turtle.title("ANGEL jESUS - Daylin Ximena")
def for_sq(side):
    for i in range(4): 
        my_pen.fd(side)
        my_pen.left(90)
        side-=5
        
my_pen = turtle.Turtle()
my_pen.color("pink")


tut = turtle.Screen()
  
side=200
  
for i in range(10):
    for_sq(side)
    side-=20
    