from turtle import Turtle
from constants import FONT, ALIGNMENT, SCOREBOARD_Y_POS


class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.speed("fastest")
        self.penup()
        self.color("white")
        self.l_score = 0
        self.r_score = 0
        self.goto(x=0, y=SCOREBOARD_Y_POS)
        self.display_score()

    def display_score(self):
        self.clear()
        self.write(f"{self.l_score}  {self.r_score}", align=ALIGNMENT, font=FONT)

    def update_l_score(self):
        self.l_score += 1
        self.display_score()

    def update_r_score(self):
        self.r_score += 1
        self.display_score()
