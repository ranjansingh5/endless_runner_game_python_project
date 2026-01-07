import random
import time

player = 0
obstacle = random.randint(5, 10)
score = 0

print("🏃 Endless Runner")
print("Press ENTER to jump")

while True:
    print(f"Player at {player} | Obstacle at {obstacle}")
    jump = input()

    if jump == "":
        player = 1
    else:
        player = 0


    obstacle -= 1
    score += 1

    if obstacle == player:
        print("💥 Collision!")
        print("Score:", score)
        break

    if obstacle <= 0:
        obstacle = random.randint(5, 10)

    time.sleep(0.5)
