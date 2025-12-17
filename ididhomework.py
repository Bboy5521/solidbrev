import random, pyautogui, pgzrun

WIDTH, HEIGHT = pyautogui.size()
print(pyautogui.size())

ship = Actor("ship.png")
ship.pos = WIDTH / 2, HEIGHT - 200

score = 0
gamestate = "start"

SPEED = 5
enemies = []
bullets = []

def draw():
    screen.clear()
    ship.draw()

    if gamestate == "start":
        screen.draw.text(
            "press space start the game\n"
            "use left and right arrow key to control the ship\n"
            "press space to shoot the enemies",
            center=(WIDTH/2, HEIGHT/2)
        )

    elif gamestate == "play":
        for i in enemies:
            i.draw()
        for i in bullets:
            i.draw()

    elif gamestate == "over":
        screen.draw.text(
            "GAME OVER\npress space to restart",
            center=(WIDTH/2, HEIGHT/2)
        )

def update():
    global gamestate

    if gamestate == "play":

        for i in bullets[:]:
            i.y -= 5
            if i.y < 0:
                bullets.remove(i)

            for g in enemies[:]:
                if i.colliderect(g):
                    bullets.remove(i)
                    enemies.remove(g)
                    break

        # ship wrap movement
        if ship.x < 0:
            ship.x = WIDTH
        if ship.x > WIDTH:
            ship.x = 0

        if keyboard.left:
            ship.x -= SPEED
        if keyboard.right:
            ship.x += SPEED

        # enemy movement
        for i in enemies[:]:
            i.y += 5
            if i.colliderect(ship):
                enemies.remove(i)
                gamestate = "over"

            if i.y > HEIGHT:
                enemies.remove(i)
                gamestate = "over"

def on_key_down(key):
    global gamestate

    if key == keys.SPACE and gamestate == "start":
        gamestate = "play"

    elif key == keys.SPACE and gamestate == "play":
        bullet = Actor("bullets")
        bullet.pos = ship.x, ship.y
        bullets.append(bullet)

    elif key == keys.SPACE and gamestate == "over":
        enemies.clear()
        bullets.clear()
        ship.pos = WIDTH / 2, HEIGHT - 200
        gamestate = "play"

def create_enemies():
    if gamestate == "play":
        enemy = Actor("brolin.png")
        enemy.pos = random.randint(0, WIDTH), 0
        enemies.append(enemy)

clock.schedule_interval(create_enemies, 1.0)
pgzrun.go()

