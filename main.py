from turtle import Turtle, Screen
from paddle import Paddle

turtle = Turtle()
screen = Screen()
paddle = Paddle()
screen.bgcolor("black")
screen.setup(height=600, width=800)
screen.title("Pong")
screen.tracer()

# paddle = Turtle()
# paddle.shape("square")
# paddle.color("white")
# paddle.shapesize(stretch_wid=5, stretch_len=1)
# paddle.penup()
# paddle.goto(350, 0)
#
# paddle_x_cor = 350
# # paddle_y_cor = 350
#
# def move_up():
#     paddle_x_cor += 20
#     paddle.setheading(90)
#     paddle.fd(20)
# def move_down():
#     paddle.setheading(270)
#     paddle.fd(20)

is_game_on = True
screen.listen()
screen.onkey(paddle.move_up, "Up", )
screen.onkey(paddle.move_down, "Down", )

while is_game_on:
    screen.update()


screen.exitonclick()
