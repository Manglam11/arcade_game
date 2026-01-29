from turtle import Turtle

# PADDLE_X_COR = 350

class Paddle(Turtle):
    def __init__(self, paddle_x_cor, paddle_y_cor):
        super().__init__()
        self.paddle_x_cor = paddle_x_cor
        self.paddle_y_cor = 0
        # self.speed("fastest")
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.penup()
        self.goto(paddle_x_cor, paddle_y_cor)

        # paddle_y_cor = 350

    def move_up(self):
        y_cor = self.ycor()
        self.goto(self.paddle_x_cor, y_cor+20)

    def move_down(self):
        y_cor = self.ycor()
        self.goto(self.paddle_x_cor, y_cor - 20)



