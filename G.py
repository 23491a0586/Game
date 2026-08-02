from textwrap import dedent

code = dedent(r'''
import pygame
import random
import math

pygame.init()

WIDTH, HEIGHT = 900, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Animated Catch The Balls")

clock = pygame.time.Clock()

WHITE=(255,255,255)
BLACK=(20,20,20)

PADDLE_W=160
PADDLE_H=18
paddle_x=WIDTH//2-PADDLE_W//2
paddle_y=HEIGHT-45
target_x=paddle_x
PADDLE_SPEED=12

BALL_R=18
NUM_BALLS=6

score=0
lives=5
high_score=0

font=pygame.font.SysFont(None,34)
big=pygame.font.SysFont(None,64)

balls=[]
particles=[]
texts=[]

def rand_color():
    return (random.randint(60,255),random.randint(60,255),random.randint(60,255))

def reset_ball(ball):
    ball["x"]=random.randint(BALL_R,WIDTH-BALL_R)
    ball["y"]=random.randint(-600,-50)
    ball["speed"]=random.randint(4,9)+score//15
    ball["color"]=rand_color()

for _ in range(NUM_BALLS):
    b={}
    reset_ball(b)
    balls.append(b)

bg=0
wave=0
running=True

while running:
    clock.tick(60)

    for e in pygame.event.get():
        if e.type==pygame.QUIT:
            running=False
        if e.type==pygame.KEYDOWN and e.key==pygame.K_r and lives<=0:
            score=0
            lives=5
            particles.clear()
            texts.clear()
            for b in balls:
                reset_ball(b)

    keys=pygame.key.get_pressed()
    if lives>0:
        if keys[pygame.K_LEFT]:
            target_x-=PADDLE_SPEED
        if keys[pygame.K_RIGHT]:
            target_x+=PADDLE_SPEED

    target_x=max(0,min(WIDTH-PADDLE_W,target_x))
    paddle_x+=(target_x-paddle_x)*0.25

    bg=(bg+1)%255
    wave+=0.05
    screen.fill((20,bg//2,180))

    for i in range(0,HEIGHT,40):
        pygame.draw.line(screen,(30,80+i//6,220),
                         (0,i+int(8*math.sin(wave+i/30))),
                         (WIDTH,i+int(8*math.sin(wave+i/30))),2)

    if lives>0:
        for ball in balls:
            ball["y"]+=ball["speed"]

            glow=BALL_R+8
            pygame.draw.circle(screen,(255,255,255),(int(ball["x"]),int(ball["y"])),glow)
            pygame.draw.circle(screen,ball["color"],(int(ball["x"]),int(ball["y"])),BALL_R)

            if (ball["y"]+BALL_R>=paddle_y and
                paddle_x<=ball["x"]<=paddle_x+PADDLE_W):

                score+=1
                high_score=max(high_score,score)

                texts.append([ball["x"],ball["y"],"+1",40])

                for _ in range(18):
                    particles.append({
                        "x":ball["x"],
                        "y":ball["y"],
                        "dx":random.uniform(-4,4),
                        "dy":random.uniform(-4,4),
                        "life":30,
                        "color":ball["color"]
                    })

                reset_ball(ball)

            elif ball["y"]>HEIGHT:
                lives-=1
                reset_ball(ball)

    shadow=pygame.Rect(int(paddle_x)+5,paddle_y+5,PADDLE_W,PADDLE_H)
    pygame.draw.rect(screen,(90,90,90),shadow,border_radius=10)
    pygame.draw.rect(screen,BLACK,(int(paddle_x),paddle_y,PADDLE_W,PADDLE_H),border_radius=10)

    for p in particles[:]:
        p["x"]+=p["dx"]
        p["y"]+=p["dy"]
        p["life"]-=1
        pygame.draw.circle(screen,p["color"],(int(p["x"]),int(p["y"])),3)
        if p["life"]<=0:
            particles.remove(p)

    for t in texts[:]:
        img=font.render(t[2],True,(0,255,0))
        screen.blit(img,(t[0],t[1]))
        t[1]-=2
        t[3]-=1
        if t[3]<=0:
            texts.remove(t)

    title=big.render("Catch The Balls!",True,(255,255,0))
    screen.blit(title,(180,10+int(5*math.sin(wave*2))))

    screen.blit(font.render(f"Score : {score}",True,WHITE),(20,20))
    screen.blit(font.render(f"Lives : {lives}",True,WHITE),(20,55))
    screen.blit(font.render(f"High Score : {high_score}",True,WHITE),(20,90))

    if lives<=0:
        over=big.render("GAME OVER",True,(255,60,60))
        msg=font.render("Press R to Restart",True,WHITE)
        screen.blit(over,(WIDTH//2-over.get_width()//2,HEIGHT//2-40))
        screen.blit(msg,(WIDTH//2-msg.get_width()//2,HEIGHT//2+30))

    pygame.display.flip()

pygame.quit()
''')

path="/mnt/data/catch_the_balls.py"
with open(path,"w") as f:
    f.write(code)

print(path)
