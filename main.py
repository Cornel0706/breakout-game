from turtle import Screen
from paddle import Paddle
from ball import Ball
from bricks import Bricks
from scoreboard import Scoreboard
import time


# --- Screen Setup ---

screen = Screen()
screen.setup(width=800, height= 600)
screen.bgcolor("black")
screen.title("Breakout Game")
screen.tracer(0)

# --- Object Init --- 

paddle = Paddle((0, -250))
ball = Ball()
brick_manager = Bricks()
scoreboard = Scoreboard()


# --- Controls ---

screen.listen()
screen.onkey(paddle.move_left, "Left")
screen.onkey(paddle.move_right, "Right")

# --- Start ---

game_is_on = True

while game_is_on:
    time.sleep(0.01)
    screen.update()
    ball.move()

    if ball.xcor() > 380 or ball.xcor() < -380:
        ball.bounce_x()

    if ball.ycor() > 280:
        ball.bounce_y()

    if ball.distance(paddle) < 50 and ball.ycor() < -230:
        ball.bounce_y()
    
    for brick in brick_manager.all_bricks:
        if ball.distance(brick) < 30:
            brick.hideturtle()
            scoreboard.increase_score()
            brick_manager.all_bricks.remove(brick)
            ball.bounce_y()
            break

    if ball.ycor() < -280:
        scoreboard.game_over()


