from turtle import Turtle

top_screen = 200
bottom_screen = -280
pensize = 5
north = 90


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.l_score = 0
        self.r_score = 0
        self.hideturtle()
        self.setheading(north)
        self.color("white")
        self.pensize(pensize)


    def print_score(self):
        self.penup()
        self.goto(0, bottom_screen)

        for i in range(0, 19):
            self.pendown()
            self.forward(20)
            self.penup()
            self.forward(10)

        self.penup()
        self.goto(0, top_screen)
        self.write(f"{self.l_score}   {self.r_score}", font=("Minecraft", 70, "normal"), align="center")

    def update_score(self, paddle):
        if paddle.xcor == -350:
            self.l_score += 1
        else:
            self.r_score += 1

        self.clear()
        self.write(f"{self.l_score}   {self.r_score}", font=("Minecraft", 70, "normal"), align="center")