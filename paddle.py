from turtle import Turtle
from constants import INIT_Y_POS, INIT_X_POS, PADDLE_WIDTH, PADDLE_LEN


class Paddle(Turtle):
    def __init__(self, pos):
        super().__init__()
        self.penup()
        self.shape("square")
        self.color("white")
        self.seth(90)
        self.shapesize(stretch_wid=PADDLE_WIDTH, stretch_len=PADDLE_LEN)
        self.position_paddle(position=pos)
        self.paddle_move_distance = 15

    def position_paddle(self, position):
        if position == 'left':
            self.goto(x=-INIT_X_POS, y=0)
        elif position == 'right':
            self.goto(x=INIT_X_POS, y=0)

    def move_up(self):
        if self.ycor() < INIT_Y_POS - 30:
            self.forward(self.paddle_move_distance)

    def move_down(self):
        if self.ycor() > -INIT_Y_POS + 30:
            self.backward(self.paddle_move_distance)

    def auto_mode(self):
        self.paddle_move_distance *= 0.6

    def increase_paddle_speed(self):
        self.paddle_move_distance *= 1.05

