from turtle import Turtle

PADDLE_X_COR = 350

class Paddle(Turtle):
    def __init__(self):
        super().__init__()
        self.paddle_y_cor = 0
        # self.speed("fastest")
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.penup()
        self.goto(PADDLE_X_COR, self.paddle_y_cor)

        # paddle_y_cor = 350

    def move_up(self):
        self.paddle_y_cor += 20
        self.goto(PADDLE_X_COR, self.paddle_y_cor )

    def move_down(self):
        self.paddle_y_cor -= 20
        self.goto(PADDLE_X_COR, self.paddle_y_cor)


