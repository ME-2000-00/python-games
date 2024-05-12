import pygame as pg
from math import *
from random import randint
import os

screen: pg.surface.Surface = pg.display.set_mode((128*2,32*4),flags=pg.SCALED|pg.DOUBLEBUF|pg.NOFRAME|pg.FULLSCREEN)

def load_image(path: str) :
    return pg.image.load(path)


scores = []

class particle :
    def __init__(self,pos,flip) -> None:
        self.pos = [pos[0],pos[1]]
        self.lifetime = 0
        self.max_lifetime = randint(20,80)
        self.size = 1
        self.dead = False
        self.time = 0
        self.speed = 0.2
        self.speedx = randint(1,10) * 0.1 
        if flip :
            self.pos = [pos[0] + 8,pos[1]]
            self.dir = [-self.speedx,randint(-3,3) * 0.01]
        else :
            self.pos = [pos[0] - 8,pos[1]]
            self.dir = [self.speedx,randint(-3,3) * 0.01]
    
    def render(self) :
        pg.draw.circle(screen,(150,150,150),self.pos,self.size)
    
    def update(self) :
        self.time += 0.1
        self.lifetime += 1
        if self.lifetime % 2 == 0 :
            self.size += 0.3
            self.speedx -= 0.1

        if self.lifetime >= self.max_lifetime :
            self.dead = True
        
        self.pos[1] -= self.dir[1]
        self.pos[0] -= self.dir[0]

        self.pos[1] += self.speed


class Particle_sys :
    def __init__(self,pos,flip) -> None:
        self.pos_start = pos
        self.max_particles = 100
        self.particles = []
        self.num_of_p = 0
        self.flip = flip
        self.speed = 0.2
    
    def render(self) :
        for p in self.particles :
            p.render()

    def update(self) :
        for p in self.particles :
            p.update()
            p.speed = self.speed
            if p.dead :
                self.particles.remove(p)
        
        if self.num_of_p <= self.max_particles :
            self.particles.append(particle(self.pos_start,self.flip))



class Pipe :
    def __init__(self) -> None: 
        self.p1 = load_image('img/pipe.png')
        self.p1e = load_image('img/pipe_end.png')
        self.p2e = pg.transform.flip(self.p1e,True,False)


        self.pos = pg.Vector2(0,-17)
        self.gap = randint(3,13)
        self.collide_rect = pg.Rect((self.gap * 16) - 8 ,self.pos.y,32,8)

        self.death1_rect = pg.Rect(self.pos.x ,self.pos.y,self.collide_rect.x,13)
        self.death2_rect = pg.Rect(self.collide_rect.x + 32 ,self.pos.y,screen.get_width() - self.collide_rect.x + 32,13)
        
        self.speed = 0.2

        self.debug = False

    def render(self) -> None:
        for x in range(16) :
            if x == self.gap-1 :
                screen.blit(self.p1e,(self.pos.x + 16 * x, self.pos.y))
            elif x == self.gap+1 :
                screen.blit(self.p2e,((self.pos.x + 16 * x) + 8, self.pos.y))
            elif x == self.gap :
                if self.debug :
                    pg.draw.rect(screen,(0,255,0),self.collide_rect,1)
                pass
            else :
                screen.blit(self.p1,(self.pos.x + 16 * x, self.pos.y))

        if self.debug :
            pg.draw.rect(screen,(255,0,0),self.death1_rect,1)
            pg.draw.rect(screen,(255,0,0),self.death2_rect,1)


    def update(self) -> None:
        self.pos.y += self.speed
        self.collide_rect = pg.Rect((self.gap * 16) - 8 ,self.pos.y,32,8)
        self.death1_rect = pg.Rect(self.pos.x ,self.pos.y,self.collide_rect.x,13)
        self.death2_rect = pg.Rect(self.collide_rect.x + 32 ,self.pos.y,screen.get_width() - self.collide_rect.x + 32,13)


        if self.pos.y >= screen.get_height() + 1 :
            self.gap = randint(3,13)
            self.pos.y = -20



class BuletBudy :
    def __init__(self) -> None:

        self.I1 = load_image('img/bullet_budy.png')
        self.I2 = pg.transform.flip(self.I1,True,False)

        self.I1sup = load_image('img/bullet_budy_fast.png')
        self.I2sup = pg.transform.flip(self.I1sup,True,False)

        self.rect = self.I1.get_rect()
        self.rect_norm = pg.Rect(0,0,16,9)
        self.rect_sup = pg.Rect(0,0,14,7)

        self.pos = pg.Vector2(0,0)

        self.move = 0.6
        self.speed = 0.2
        self.sup_speed = 1.3

        self.sup_random = randint(0,5)
        # self.sup_random = 5
        if self.sup_random == 5 :
            self.rect = self.rect_sup
        else :
            self.rect = self.rect_norm

        self.random = randint(0,1)
        if self.random == 1 :
            self.flip = False
        else :
            self.flip = True

        self.particle = Particle_sys(self.pos,self.flip)


        self.debug = False

    def render(self) -> None:
        self.rect.topleft = self.pos
        if self.sup_random == 5 :
            if self.flip :
                self.particle.render()
                screen.blit(self.I2sup,(self.pos.x,self.pos.y))
            else :
                self.particle.render()
                screen.blit(self.I1sup,(self.pos.x,self.pos.y))
        else :
            if self.flip :
                self.particle.render()
                screen.blit(self.I2,(self.pos.x,self.pos.y))
            else :
                self.particle.render()
                screen.blit(self.I1,(self.pos.x,self.pos.y))
        if self.debug :
            pg.draw.rect(screen,(255,0,0),self.rect,1)
    
    def update(self) -> None:
        self.particle.update()
        self.particle.pos_start = self.rect.center
        self.pos.y += self.speed
        if self.sup_random == 5 :
            if self.flip :
                self.pos.x -= self.sup_speed
                self.rect = self.rect_sup
                self.particle.speed = self.speed
            else :
                self.pos.x += self.sup_speed
                self.rect = self.rect_sup
                self.particle.speed = self.speed
        else :
            if self.flip :
                self.pos.x -= self.move
                self.rect = self.rect_norm
                self.particle.speed = self.speed
            else :
                self.pos.x += self.move
                self.rect = self.rect_norm
                self.particle.speed = self.speed

        if self.pos.x <= -21 :
            self.pos.x = screen.get_width()

        if self.pos.x >= screen.get_width() + 21 :
            self.pos.x = -20
        
        if self.pos.y >= screen.get_height() + 1 :
            self.pos.y = - 20
            self.random = randint(0,1)
            self.sup_random = randint(0,5)
            if self.random == 1 :
                self.flip = False
            else :
                self.flip = True
            
            self.particle.flip = self.flip