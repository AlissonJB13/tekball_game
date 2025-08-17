from turtle import Turtle

class Field(Turtle):
    def __init__(self):
        super(Field, self).__init__()
        self.penup()
        self.pensize(4)
        self.goto(300,300)
        self.pendown()
        self.goto(300,-300)
        self.goto(-300,-300)
        self.goto(-300,300)
        self.goto(300,300)
        self.shapesize(1.5)
        self.penup()
        self.goto(0,0)
        self.pendown()
        self.goto(-300,0)
        self.goto(300,0)
        self.goto(0,0)
        self.shape("circle")
        self.color("white")
        self.shapesize(1.5)