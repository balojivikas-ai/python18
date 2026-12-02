import random
import time
import turtle

# Screen setup
wn = turtle.Screen()
wn.title("Snake Game")
wn.bgcolor("black")
wn.setup(width=600, height=600)
wn.tracer(0)

# Game state
delay = 0.1
score = 0
high_score = 0
direction = "stop"
segments = []

# Snake head
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("lime")
head.penup()
head.goto(0, 0)

# Food
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)

# Scoreboard
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Score: 0  High Score: 0", align="center", font=("Courier", 20, "normal"))


def update_scoreboard():
    pen.clear()
    pen.write(
        f"Score: {score}  High Score: {high_score}",
        align="center",
        font=("Courier", 20, "normal"),
    )


def go_up():
    global direction
    if direction != "down":
        direction = "up"


def go_down():
    global direction
    if direction != "up":
        direction = "down"


def go_left():
    global direction
    if direction != "right":
        direction = "left"


def go_right():
    global direction
    if direction != "left":
        direction = "right"


def move():
    if direction == "up":
        head.sety(head.ycor() + 20)
    elif direction == "down":
        head.sety(head.ycor() - 20)
    elif direction == "left":
        head.setx(head.xcor() - 20)
    elif direction == "right":
        head.setx(head.xcor() + 20)


def reset_game():
    global score, delay, direction
    time.sleep(0.5)
    head.goto(0, 0)
    direction = "stop"

    for seg in segments:
        seg.goto(1000, 1000)
    segments.clear()

    score = 0
    delay = 0.1
    update_scoreboard()


# Keyboard bindings
wn.listen()
wn.onkeypress(go_up, "w")
wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, "s")
wn.onkeypress(go_down, "Down")
wn.onkeypress(go_left, "a")
wn.onkeypress(go_left, "Left")
wn.onkeypress(go_right, "d")
wn.onkeypress(go_right, "Right")

# Main game loop
while True:
    wn.update()

    # Wall collision check (600x600 window -> bounds at +/-290)
    if (
        head.xcor() > 290
        or head.xcor() < -290
        or head.ycor() > 290
        or head.ycor() < -290
    ):
        reset_game()

    # Food collision check
    if head.distance(food) < 20:
        x = random.randrange(-280, 281, 20)
        y = random.randrange(-280, 281, 20)
        food.goto(x, y)

        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("green")
        new_segment.penup()
        segments.append(new_segment)

        # Slightly speed up as score rises
        delay = max(0.04, delay - 0.002)
        score += 10
        if score > high_score:
            high_score = score
        update_scoreboard()

    # Move tail segments in reverse order
    for idx in range(len(segments) - 1, 0, -1):
        x = segments[idx - 1].xcor()
        y = segments[idx - 1].ycor()
        segments[idx].goto(x, y)

    # Move segment 0 to where the head was
    if len(segments) > 0:
        segments[0].goto(head.xcor(), head.ycor())

    move()

    # Self-collision check
    for seg in segments:
        if seg.distance(head) < 20:
            reset_game()
            break

    time.sleep(delay)