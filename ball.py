import random
from turtle import Turtle
from random import Random


paces = 10
max_angle = 90
min_angle = 30

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.shape("circle")
        self.goto(0,0)
        self.penup()
        self.x = 10
        self.y = 10
        self.speed = .1

    def backwards(self):
        self.x *= -1
        self.speed *= .9

    def new_direction(self):
        direction = random.randint(0, 360)
        self.right(direction)

    def reset_ball(self):
        self.goto(0,0)
        self.new_direction()

    def bounce(self):
        x = self.xcor() + self.x
        y = self.ycor() + self.y
        self.goto(x,y)

        if self.ycor() >= 290:
            self.y *= -1
        elif self.ycor() <= -290:
            self.y *= -1
