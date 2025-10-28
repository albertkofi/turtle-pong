import turtle
from turtle import Turtle
import random
from constants import BALL_SIZE, BALL_SPEED

turtle.colormode(255)


class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.speed("fastest")
        self.color(self.generate_color())
        self.shape('circle')
        self.shapesize(stretch_wid=BALL_SIZE, stretch_len=BALL_SIZE)
        self.y_increase = BALL_SPEED
        self.x_increase = BALL_SPEED

    def generate_color(self):
        r = random.randint(0, 255)
        g = random.randint(0, 255)
        b = random.randint(0, 255)
        while r == 0 and g == 0 and b == 0:
            r = random.randint(0, 255)
        color = (r, g, b)
        return color

    def move(self):
        x_pos = self.xcor()
        y_pos = self.ycor()
        self.goto(x=x_pos+self.x_increase, y=y_pos+self.y_increase)

    def refresh(self):
        self.home()
        self.color(self.generate_color())



