from turtle import Turtle, Screen

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.home()
        self.shape("circle")
        self.color("purple")
        self.penup()
        self.ball_speed = 0.1
        self.x_move = 10
        self.y_move = 10

    def moving_ball(self):
        x_cor = self.xcor()+self.x_move
        y_cor = self.ycor()+self.y_move
        self.goto(x_cor, y_cor)

    def bounce_ball_y(self):
        self.y_move *= -1
        self.ball_speed = 0.1
    def bounce_ball_x(self):
        self.ball_speed *= 0.9
        self.x_move *= -1
    def reset_ball(self):
        self.home()
        self.bounce_ball_x()
        self.bounce_ball_y()