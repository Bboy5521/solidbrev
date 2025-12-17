import random, pyautogui, pgzrun

WIDTH, HEIGHT = pyautogui.size()
print(pyautogui.size())

ship = Actor("ship.png")
ship.pos = WIDTH / 2, HEIGHT-200
score=0
high_score=0
gamestate="start"
SPEED = 5 
enemies=[]
bullets=[]
def draw():
    screen.clear()
    ship.draw()
    screen.draw.text(f"score=>{score}",(50,50))
    screen.draw.text(f"high_score=>{high_score}",(WIDTH-200,50))
    if gamestate=="start":
        screen.draw.text("press space start the game\n use left and right arrow key to control the ship\n press space to shoot the enemies",center=(WIDTH/2,HEIGHT/2)) 
    elif gamestate=="play":
        for i in enemies:
            i.draw()
        for i in bullets:
            i.draw()
    else:
        screen.draw.text("gameover",center=(WIDTH/2,HEIGHT/2))
def update():
    global score, high_score
    if gamestate=="play":
        if high_score<score:
            high_score=score
        #print(len(enemies))
        for i in bullets:
            i.y-=5
            if i.y<0:
                bullets.remove(i)
            for g in enemies:
                if i.colliderect(g):
                    score+=10
                    bullets.remove(i)
                    enemies.remove(g)
        if ship.x<0:
            ship.x=WIDTH
        if ship.x>WIDTH:
            ship.x=0

        if keyboard.left:
            ship.x -= SPEED
        if keyboard.right:
            ship.x += SPEED
        for i in enemies:
            i.y+=5
            if i.colliderect(ship):
                enemies.remove(i)
            if i.y>HEIGHT:
                
                enemies.remove(i)
def on_key_down(key):
    global gamestate
    if key==keys.SPACE and gamestate=="start":
        gamestate="play"
    if key==keys.SPACE and gamestate=="play":
        bullet= Actor("bullets")
        bullet.pos= ship.x,ship.y
        bullets.append(bullet)
def create_enemies():
    if gamestate=="play":
        enemy= Actor("brolin.png")
        enemy.pos = random.randint(0,WIDTH),0
        enemies.append(enemy)
clock.schedule_interval(create_enemies,1.0)
pgzrun.go()
#28/11/25