import turtle

def form_tri(side):
    for i in range(6):
        my_pen.fd(side)
        my_pen.left(120)
        side-=10
        
        
tut=turtle.Screen()
tut.bgcolor("green")
tut.title("turtle")

my_pen=turtle.Turtle()
my_pen.color("orange")

tut = turtle._Screen()

side=300
for i in range (100):
    form_tri(side)
    side -=30
