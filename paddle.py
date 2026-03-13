from turtle import Turtle

class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=0.5, stretch_len=4)
        self.penup()
        self.goto(position)

    def move_left(self):
        if self.xcor() > -350:
            new_x = self.xcor() - 60
            self.goto(new_x, self.ycor())
    
    def move_right(self):
        if self.xcor() < 350:
            new_x = self.xcor() + 60
            self.goto(new_x, self.ycor())

    

