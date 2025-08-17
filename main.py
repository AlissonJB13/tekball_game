from turtle import Screen
from player import Player
from ball import Ball
from field import Field
from score import Score

import time

screen = Screen()
field = Field()

screen.setup(630,620)
screen.title("Tekball")
screen.tracer(0)
screen.bgcolor("#66d50a")
screen.listen()

player_1 = Player((0,-280))
player_2 = Player((0,280))

screen.onkey(player_1.move_right, "Right")
screen.onkey(player_1.move_left, "Left")

ball = Ball()

screen.onkey(player_2.move_right, "d")
screen.onkey(player_2.move_left, "a")

score = Score()

game_on = True
while game_on:
    time.sleep(0.01)
    ball.move()
    screen.update()
    if ball.distance(player_1) < 30 or ball.distance(player_2) < 30:
        ball.move_pos_y()
    if ball.xcor() > 280 or ball.xcor() < -280:
        ball.move_pos_x()
    if ball.ycor() >  320:
        score.increase_player_1()
        ball.ball_position()
    if ball.ycor() < -320:
        score.increase_player_2()
        ball.ball_position()

screen.exitonclick()