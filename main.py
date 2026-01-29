from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time

screen = Screen()
screen.bgcolor("black")
screen.setup(height=600, width=800)
screen.title("Pong")
screen.tracer(0)

right_paddle = Paddle(350, 0)
left_paddle = Paddle(-350, 0)
ball = Ball()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(right_paddle.move_up, "Up", )
screen.onkey(right_paddle.move_down, "Down", )

screen.onkey(left_paddle.move_up, "w", )
screen.onkey(left_paddle.move_down, "s", )

is_game_on = True
while is_game_on:
    ball.moving_ball()
    time.sleep(0.1)
    screen.update()
    # detect collision with wall
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_ball_y()

    #detect collision with paddle
    # if ball.distance(left_paddle) < 10 or ball.distance(right_paddle) < 10:
    if ball.distance(right_paddle) < 50 and ball.xcor() > 320 or ball.distance(left_paddle) < 50 and ball.xcor() < -320:
        print("made contact")
        ball.bounce_ball_x()
    #detect if R player misses the ball
    if ball.xcor() > 380:
        print("R player misses the ball")
        scoreboard.l_point()
        ball.reset_ball()

    #detect if L player misses the ball
    if ball.xcor() < -380:
        print("L player misses the ball")
        scoreboard.r_point()
        ball.reset_ball()











screen.exitonclick()
