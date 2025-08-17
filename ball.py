from turtle import Turtle

class Ball(Turtle):
    def __init__(self):
        super(Ball, self).__init__()
        self.shape("circle")
        self.penup()
        self.shapesize(1)
        self.move_x = 2
        self.move_y = 2
        
    def move(self): 
        new_x = self.xcor() + self.move_x
        new_y = self.ycor() + self.move_y
        self.goto(new_x, new_y)
        
    def move_pos_x(self):
        self.move_x *= -1
        
    def move_pos_y(self):
        self.move_y *= -1
        
    def ball_position(self):
        self.goto(0,0)