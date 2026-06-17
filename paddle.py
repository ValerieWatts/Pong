from turtle import Turtle

top_screen = 250
bottom_screen = -250
up = 90
down = 270

class Paddle(Turtle):
    def __init__(self):
        super().__init__()
        self.paces = 10

    def set_paddle(self,xcor):
        self.color("white")
        self.shape("square")
        self.shapesize(stretch_len=5)
        self.setheading(90)
        self.penup()
        self.goto(xcor,0)

    def move_up(self):
        self.setheading(up)
        if self.ycor() == top_screen:
            self.paces = 0
        else:
            self.paces = 10
        self.forward(self.paces)

    def move_down(self):
        self.setheading(down)
        if self.ycor() == bottom_screen:
            self.paces = 0
        else:
            self.paces = 10
        self.forward(self.paces)