from turtle import Turtle
import random
COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]


class Bricks:
    def __init__(self):
        self.all_bricks = []
        self.create_bricks()


    def create_bricks(self):
        for y in range(100, 280, 30): 
            for x in range(-350, 380, 65): 
                new_brick = Turtle("square")
                new_brick.shapesize(stretch_wid=1, stretch_len=3)
                new_brick.penup()
                new_brick.color(random.choice(COLORS))
                new_brick.goto(x, y) 
                self.all_bricks.append(new_brick)
