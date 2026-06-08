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
class bird:
    def __init__(self,x,y,vy):
        self.x=x
        self.y=y
        self.vy=vy
    
    def update(self,g,dt):
        self.vy+=g*dt
        self.y+=self.vy*dt
    
    def collision(self,p):
        if self.y+radius>580 :
                self.vy=0
                self.y=580-radius
                game_over=font.render("GAME OVER",True,(0,0,0))
                screen.blit(game_over,(300,300))
                pygame.display.update()
                pygame.time.delay(2400)
                return False
        
        if self.y-radius<0 :
                self.vy=0
                self.y=radius
                game_over=font.render("GAME OVER",True,(0,0,0))
                screen.blit(game_over,(300,300))
                pygame.display.update()
                pygame.time.delay(2400)
                return False
        
        if self.x+radius-5==p.x and (self.y<p.y or self.y>p.y+p.gap):
            game_over=font.render("GAME OVER",True,(0,0,0))
            screen.blit(game_over,(300,300))
            pygame.display.update()
            pygame.time.delay(2400)
            return False
        
        if (self.y-radius<=p.y or self.y+radius>=p.y+p.gap) and (self.x-radius-5>=p.x and self.x-radius-5 <=p.x+p.width):
            game_over=font.render("GAME OVER",True,(0,0,0))
            screen.blit(game_over,(300,300))
            pygame.display.update()
            pygame.time.delay(2400)
            return False
        
        return True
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
        self.x=800
    
b=bird(100,325,0)
p=pipe()
while run:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE]:
        b.jump()
        
    
    p.draw()
    p.move()

    if p.x+p.width<0:
        p.reset()

    b.update(g,dt)
    b.draw(screen)
    run=b.collision(p)
    
    
    pygame.display.update()
    screen.blit(bg,(0,0))

    clock.tick(60)
pygame.quit()    