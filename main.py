from turtle import Screen,Turtle
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time

screen=Screen()
screen.bgcolor("black")
screen.setup(height=600 ,width=800)
screen.title("Pong")
screen.tracer(0)

paddle_right=Paddle(370,0)
paddle_left=Paddle(-370,0)
ball=Ball()
scoreboard=Scoreboard()


screen.listen()
screen.onkey(paddle_right.go_up, "Up")
screen.onkey(paddle_right.go_down, "Down")
screen.onkey(paddle_left.go_up, "w")
screen.onkey(paddle_left.go_down, "s")


game_is_on=True



while game_is_on:
    time.sleep(ball.ball_speed)



    screen.update()
    ball.move_ball()

    if ball.ycor()>270 or ball.ycor()<-270:
        ball.bounce_y()

    if ball.distance(paddle_right)<50 and ball.xcor()>340:
        ball.bounce_x()

    if ball.distance(paddle_left)<50 and ball.xcor()<-340:
        ball.bounce_x()

    if ball.xcor()>380:
        ball.reset_position()
        scoreboard.update_score_left()

    if ball.xcor()<-380:
        ball.reset_position()
        scoreboard.update_score_right()

    if scoreboard.left_score==2:
        game_is_on=False
        game_over=Turtle()
        game_over.penup()
        game_over.color("White")
        game_over.write(arg="GAME OVER", align="center", font=("Courier", 50, "normal"))
        game_over.goto(0, -100)
        game_over.write(arg="LEFT WON", align="center", font=("Courier", 50, "normal"))

    if scoreboard.right_score==2:
        game_is_on=False
        game_over=Turtle()
        game_over.penup()
        game_over.color("White")
        game_over.write(arg="GAME OVER",align="center",font=("Courier",50,"normal"))
        game_over.goto(0,-100)
        game_over.write(arg="RIGHT WON",align="center",font=("Courier",50,"normal"))


screen.exitonclick()