from turtle import Turtle

ALIGN="center"
FONT="Courier",50,"normal"

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.left_score=0;
        self.right_score=0
        self.updatescoreboard()

    def updatescoreboard(self):
        self.clear()
        self.goto(-100,230)
        self.write(self.left_score,align=ALIGN,font=FONT)
        self.goto(100, 230)
        self.write(self.right_score, align=ALIGN, font=FONT)

    def update_score_left(self):
        self.left_score+=1

        self.updatescoreboard()

    def update_score_right(self):
        self.right_score+=1

        self.updatescoreboard()