from turtle import Turtle, Screen
from paddle import Paddle

turtle = Turtle()
screen = Screen()

left_paddle = Paddle(350, 0)
right_paddle = Paddle(-350, 0)

screen.bgcolor("black")
screen.setup(height=600, width=800)
screen.title("Pong")
screen.tracer()
screen.listen()
screen.onkey(right_paddle.move_up, "w", )
screen.onkey(right_paddle.move_down, "s", )

screen.onkey(left_paddle.move_up, "Up", )
screen.onkey(left_paddle.move_down, "Down", )

is_game_on = True
while is_game_on:
    screen.update()


screen.exitonclick()
