from turtle import Turtle
from turtle import Screen

ALIGNMENT = "center"
FONT = ('Courier', 40, 'normal')

screen = Screen()
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.current_score = 0
        self.ht()
        self.penup()
        self.color("white")
        self.l_score = 0
        self.r_score = 0
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.goto(-80, 230)
        self.write(self.l_score, move=False, align='center', font=FONT)
        self.goto(80, 230)
        self.write(self.r_score, move=False, align='center', font=FONT)

    def l_point(self):
        self.l_score += 1
        self.update_scoreboard()

    def r_point(self):
        self.r_score += 1
        self.update_scoreboard()

