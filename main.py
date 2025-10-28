import time
import winsound
import turtle
from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
from scoreboard import ScoreBoard
from constants import INIT_X_POS, INIT_Y_POS, ALIGNMENT, FONT

game_ongoing = True
paused = False
delay = 0.06


def draw_pong_table(obj, x_pos=INIT_X_POS, y_pos=INIT_Y_POS):
    obj.hideturtle()
    obj.speed("fastest")
    obj.color('white')
    obj.pensize(5)
    obj.penup()
    obj.goto(x=x_pos, y=y_pos)
    for _ in range(4):
        obj.pendown()
        obj.right(90)
        if _ % 2 == 0:
            new_y_pos = obj.ycor() * -1
            obj.goto(obj.xcor(), new_y_pos)
        else:
            new_x_pos = obj.xcor() * -1
            obj.goto(new_x_pos, obj.ycor())
    obj.goto(0, y_pos)
    obj.right(90)
    for _ in range(17):
        obj.pendown()
        obj.forward(20)
        obj.penup()
        obj.forward(20)


def pause():
    global paused
    turtle.clear()
    if not paused:
        paused = True
        turtle.color("red")
        turtle.hideturtle()
        turtle.write("Paused!!", align=ALIGNMENT, font=FONT)
    else:
        paused = False


screen = Screen()
screen.title('Ping Pong Game')
screen.setup(width=1200, height=700)
screen.bgcolor('black')
game_mode = screen.textinput(title="Select Game Mode", prompt="Type '1' for single player mode\n"
                                                              "Type '2' for multiplayer mode")
screen.listen()

screen.tracer(0)
marker = Turtle()
draw_pong_table(obj=marker)
l_paddle = Paddle("left")
r_paddle = Paddle("right")
scoreboard = ScoreBoard()
ball = Ball()

if game_mode == '2':
    screen.onkeypress(fun=l_paddle.move_up, key='w')
    screen.onkeypress(fun=l_paddle.move_down, key='s')
elif game_mode == '1':
    l_paddle.auto_mode()
else:
    game_ongoing = False
    turtle.bye()
screen.onkeypress(fun=r_paddle.move_up, key='Up')
screen.onkeypress(fun=r_paddle.move_down, key='Down')
screen.onkey(fun=pause, key='space')

num_ball_hits = 0
while game_ongoing:
    if not paused:
        screen.update()
        time.sleep(delay)
        ball_x = ball.xcor()
        ball_y = ball.ycor()

        # Detect collision of ball with wall
        if ball_y >= INIT_Y_POS - 10 or ball_y <= -INIT_Y_POS + 10:
            ball.y_increase *= -1

        # Detect collision with paddle
        if (ball.xcor() >= 550 and ball.distance(r_paddle) < 41) or (
                ball.xcor() <= -550 and ball.distance(l_paddle) < 41):
            winsound.PlaySound("hit.wav", winsound.SND_ASYNC)
            print(ball.xcor())
            print(ball.distance(l_paddle))
            num_ball_hits += 1
            ball.x_increase *= -1
            ball.move()
            if num_ball_hits > 25:
                delay *= 0.98
                num_ball_hits = 0
        # Detect goals
        if ball_x >= INIT_X_POS:
            ball.refresh()
            scoreboard.update_l_score()
            delay *= 0.98
            r_paddle.increase_paddle_speed()
            l_paddle.increase_paddle_speed()
        elif ball_x <= -INIT_X_POS:
            ball.refresh()
            scoreboard.update_r_score()
            delay *= 0.98
            r_paddle.increase_paddle_speed()
            l_paddle.increase_paddle_speed()

        # Move left paddle automatically in single mode
        if game_mode == '1':
            if l_paddle.ycor() < ball.ycor():
                l_paddle.move_up()
            elif l_paddle.ycor() > ball.ycor():
                l_paddle.move_down()

        ball.move()
    else:
        screen.update()

screen.mainloop()
