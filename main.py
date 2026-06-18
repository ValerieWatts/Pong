import time
from paddle import Paddle
from scoreboard import Scoreboard
from turtle import Screen
from ball import Ball

screen = Screen()
paddle_left = Paddle()
paddle_right = Paddle()
score = Scoreboard()
ball = Ball()

width = 800
height = 600
right_paddle = 350
left_paddle = -350

screen.bgcolor("black")
screen.setup(width,height)
screen.tracer(0)

paddle_right.set_paddle(right_paddle)
paddle_left.set_paddle(left_paddle)

score.print_score()

screen.listen()
screen.onkeypress(paddle_right.move_up, key="Up")
screen.onkeypress(paddle_right.move_down, key="Down")
screen.onkeypress(paddle_left.move_up, key="w")
screen.onkeypress(paddle_left.move_down, key="s")
ball.new_direction()

while True:
    screen.update()
    time.sleep(ball.speed)
    ball.bounce()

    if ball.distance(paddle_right) < 50 and ball.xcor() > right_paddle:
        ball.backwards()
    if ball.distance(paddle_left) < 50 and ball.xcor() < left_paddle:
        ball.backwards()

    if ball.xcor() > 380:
        score.update_score(paddle_left)
        ball.reset_ball()
    if ball.xcor() < -380:
        score.update_score(paddle_right)
        ball.reset_ball()

screen.exitonclick()

