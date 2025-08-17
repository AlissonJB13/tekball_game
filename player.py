from turtle import Turtle

class Player(Turtle):
    def __init__(self,pos):
        super(Player, self).__init__()
        self.shape("square")
        self.penup()
        self.shapesize(0.5, 2)
        self.goto(pos)
        
    def move_left(self): 
        new_pos = self.xcor() - 50
        self.goto(new_pos, self.ycor())
    
    def move_right(self): 
        new_pos = self.xcor() + 50
        self.goto(new_pos, self.ycor())