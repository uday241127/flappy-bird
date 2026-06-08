import pygame
import sys
import random

pygame.init()
screen=pygame.display.set_mode((800,720))
pygame.display.set_caption("flappy bird")
bg=pygame.image.load("flappy bird bg.jpg")
font=pygame.font.SysFont("Arial",40)

run=True
clock=pygame.time.Clock()

g=500
dt=1/50
radius=20

score=0
fin=False

class bird:
    def __init__(self,x,y,vy):
        self.x=x
        self.y=y
        self.vy=vy
    
    def update(self,g,dt):
        self.vy+=g*dt
        self.y+=self.vy*dt
    
    def collision(self,p,score):
        if self.y+radius>580 :
            self.vy=0
            self.y=580-radius
            game_over=font.render("GAME OVER",True,(0,0,0))
            screen.blit(game_over,(300,300))
            screen.blit(sc,(300,340))
            pygame.display.update()
            pygame.time.delay(2400)
            return False,score
        
        if self.y-radius<0 :
            self.vy=0
            self.y=radius
            game_over=font.render("GAME OVER",True,(0,0,0))
            screen.blit(game_over,(300,300))
            screen.blit(sc,(300,340))
            pygame.display.update()
            pygame.time.delay(2400)
            return False,score
        
        if self.x+radius==p.x and (self.y<p.y or self.y>p.y+p.gap):
            game_over=font.render("GAME OVER",True,(0,0,0))
            screen.blit(game_over,(300,300))
            screen.blit(sc,(300,340))
            pygame.display.update()
            pygame.time.delay(2400)
            return False,score
        
        if (self.y-radius<=p.y or self.y+radius>=p.y+p.gap) and (self.x-radius>=p.x and self.x-radius<=p.x+p.width):
            game_over=font.render("GAME OVER",True,(0,0,0))
            screen.blit(game_over,(300,300))
            screen.blit(sc,(300,340))
            pygame.display.update()
            pygame.time.delay(2400)
            return False,score
        
        if self.x>p.x+p.width:
            score+=1

        return True,score
    def jump(self):
        self.vy-=50
        self.y+=self.vy*dt
    
    def draw(self,screen):
        pygame.draw.circle(screen,(0,0,0),(self.x,self.y),radius)

class pipe:
    def __init__(self):
        self.x=800
        self.width=100
        self.y=200
        self.gap=150
        self.speed=5
    
    def move(self):
        self.x-=self.speed

    def draw(self):
        pygame.draw.rect(screen,(255,0,0),(self.x,0,self.width,self.y))
        pygame.draw.rect(screen,(0,255,0),(self.x,self.y+self.gap,self.width,720-self.y-self.gap))

    def reset(self):
        self.y=random.randint(120,400)
        self.x = max(pipe.x for pipe in pipes) + 400
    
b=bird(100,325,0)

pipes=[]

for i in range (3):
    p=pipe()
    p.x=800+400*i
    pipes.append(p)

while run:

    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
    screen.blit(bg,(0,0))
    sc=font.render(f"SCORE: {score}",True,(0,0,0))
    screen.blit(sc,(40,40))

    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE]:
        b.jump()
        
    for p in pipes:
        p.draw()
        p.move()

        if p.x+p.width<0:
            p.reset()

    b.update(g,dt)
    b.draw(screen)
     
    for p in pipes:
        result,score=b.collision(p,score)
        run=result and run
    
    pygame.display.update()
    

    

    clock.tick(60)
pygame.quit()    