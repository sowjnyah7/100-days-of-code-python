from turtle import Screen
import time
from snake import Snake
from food import Food
from scoreboard import Score


screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("SNAKE GAME")
screen.tracer(0)


snake=Snake()
food=Food()
score=Score()

screen.listen()
screen.onkey(snake.up,"Up")
screen.onkey(snake.down,"Down")
screen.onkey(snake.left,"Left")
screen.onkey(snake.right,"Right")

sleep_time = 0.5

game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(sleep_time)

    snake.move()


    if snake.head.distance(food) < 15:
        food.refresh()
        snake.extend()
        score.increase_score()
        sleep_time*=0.7
    if snake.head.xcor()>290 or snake.head.xcor()<-290 or snake.head.ycor()<-300 or snake.head.ycor()>300:
        score.game_over()
        score.reset_score()
        snake.reset()
        sleep_time=0.5


    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            score.game_over()
            score.reset_score()
            snake.reset()
            sleep_time=0.5










screen.exitonclick()