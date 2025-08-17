from turtle import Turtle

class Score(Turtle):
    def __init__(self):
        super(Score, self).__init__()
        self.penup()
        self.player_1= 0 
        self.player_2= 0 
        self.display_score()
        
    def display_score(self):
        self.clear()
        self.penup()
        self.hideturtle()
        self.goto(0,-150)
        self.write(f"{self.player_1}", align="center", font=("arial", 20, "bold"))   
        self.goto(0,150)
        self.write(f"{self.player_2}", align="center", font=("arial", 20, "bold"))   
        
    def increase_player_1(self):
        self.player_1 += 1
        self.display_score()
        
    def increase_player_2(self):
        self.player_2 += 1
        self.display_score()
         