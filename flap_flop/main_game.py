from settings import *
from dead import dead
from time import sleep

class Game :
    def __init__(self) -> None:
        pg.font.init()
        pg.init()

        self.font = pg.font.SysFont('Monocraft',9)
        '''
            a game about a bird that flies through pipes ( definetly no flapy bird clone )
        '''
        self.bg1 = load_image('img/new_bg2.png')
        self.p1 = pg.Vector2(0,-128)

        self.bg2 = load_image('img/new_bg2.png')
        self.p2 = pg.Vector2(0,0)
        
        self.bg3 = load_image('img/new_bg2.png')
        self.p3 = pg.Vector2(0,128)

        self.player = load_image('img/flop.png')
        self.player_rect_pos = self.player.get_rect()
        self.player_rect = pg.Rect(self.player_rect_pos.x + 1 ,self.player_rect_pos.y + 3, 10, 7)
        self.player_rect.center = ( screen.get_width()/2 , screen.get_height() - 14 )

        self.debug = False

        self.move = [False,False]
        self.collision = [False,False]
        self.score = 0

        self.pipe = Pipe()
        self.pipe.pos.y = -screen.get_height() / 2 + 10
        self.pipe2 = Pipe()
        self.pipe2.pos.y = -screen.get_height() 

        self.clock = pg.time.Clock()
        self.clock.tick(20)

        self.font_score = self.font.render(f'score:  {self.score}',False, 'black')

        self.increment = 10
        self.check = self.increment

        self.speed_up = .03

        pg.event.set_grab(True)
        pg.mouse.set_visible(False)

        self.bullet = BuletBudy()
        self.bullet.pos.y = -screen.get_height() // 2 - 25

        self.bullet2 = BuletBudy()
        self.bullet2.pos.y = -screen.get_height() - 35
        self.bullet2.flip = True

    def render(self)  -> None:
        screen.fill(0)
        pg.mouse.set_pos((100,100))

        # move bg
        screen.blit(self.bg3,self.p3)
        screen.blit(self.bg2,self.p2)
        screen.blit(self.bg1,self.p1)

        screen.blit(load_image('img/controlls.png'),(screen.get_width() / 2 - 16,screen.get_height() / 2 - 16))

        self.p1.y += 0.1
        self.p2.y += 0.1
        self.p3.y += 0.1

        if self.p1.y > screen.get_height() :
            self.p1.y = -128

        if self.p2.y > screen.get_height() :
            self.p2.y = -128

        if self.p3.y > screen.get_height() :
            self.p3.y = -128


        if self.move[0] :
            self.player_rect.x -= 1
            
        if self.move[1] :
            self.player_rect.x += 1

        if self.player_rect.x < -(self.player_rect.size[0] + 1) :
            self.player_rect.x = screen.get_width() 

        if self.player_rect.x > screen.get_width() + self.player_rect.size[0] :
            self.player_rect.x = -self.player_rect.size[0] 

        if self.player_rect.colliderect(self.pipe.collide_rect) :
            if not self.collision[0]:
                self.score += 1
                self.collision[0] = True
                if self.score >= self.check :
                    self.pipe.speed += self.speed_up
                    self.pipe2.speed += self.speed_up
                    self.bullet.speed += self.speed_up
                    self.bullet2.speed += self.speed_up
                    self.check += self.increment
        else :
            self.collision[0] = False


        if self.player_rect.colliderect(self.pipe2.collide_rect) :
            if not self.collision[1]:
                self.score += 1
                self.collision[1] = True
                if self.score >= self.check :
                    self.pipe.speed += self.speed_up
                    self.pipe2.speed += self.speed_up
                    self.bullet.speed += self.speed_up
                    self.bullet2.speed += self.speed_up
                    self.check += self.increment
        else :
            self.collision[1] = False



        if self.player_rect.colliderect(self.pipe2.death1_rect) or self.player_rect.colliderect(self.pipe2.death2_rect):
            app = dead(self.score)
            scores.append(self.score)
            sleep(0.5)
            app.run()



        if self.player_rect.colliderect(self.pipe.death1_rect) or self.player_rect.colliderect(self.pipe.death2_rect):
            app = dead(self.score)
            scores.append(self.score)
            sleep(0.5)
            app.run()


        if self.player_rect.colliderect(self.bullet.rect) or self.player_rect.colliderect(self.bullet2.rect):
            app = dead(self.score)
            scores.append(self.score)
            sleep(0.5)
            app.run()


        # player sprite
        screen.blit(self.player,(self.player_rect.left - 2,self.player_rect.top - 3))
        if self.debug :
            pg.draw.rect(screen,(0,0,255),self.player_rect,1)

        self.pipe.render()
        self.pipe2.render()

        self.bullet.render()
        self.bullet2.render()

        screen.blit(self.font_score, (screen.get_width()// 2 - self.font_score.get_width() // 2,0))


    def update(self)  -> None:
        pg.display.flip()
        self.pipe.update()
        self.pipe2.update()
        self.bullet.update()
        self.bullet2.update()
        self.font_score = self.font.render(f'score:  {self.score}',False, 'black')

        if self.debug :
            self.pipe.debug = True
            self.pipe2.debug = True
            self.bullet.debug = True
            self.bullet2.debug = True
        else :
            self.pipe.debug = False
            self.pipe2.debug = False
            self.bullet.debug = False
            self.bullet2.debug = False


    
    def events(self)  -> None:
        for e in pg.event.get() :
            if e.type == pg.QUIT or e.type == pg.KEYDOWN and e.key == pg.K_ESCAPE :
                os.system(command='python main.py')
                quit()
            if e.type == pg.KEYDOWN and (e.key == pg.K_a or e.key == pg.K_LEFT) :
                self.move[0] = True
                # self.move[1] = False
            if e.type == pg.KEYUP and (e.key == pg.K_a or e.key == pg.K_LEFT) :
                self.move[0] = False

            if e.type == pg.KEYDOWN and (e.key == pg.K_d or e.key == pg.K_RIGHT) :
                self.move[1] = True
                # self.move[0] = False
            if e.type == pg.KEYUP and (e.key == pg.K_d or e.key == pg.K_RIGHT) :
                self.move[1] = False
            
            if e.type == pg.KEYDOWN and e.key == pg.K_h :
                if not self.debug :
                    self.debug = True
                else:
                    self.debug = False

    def run(self)  -> None:
        while True :
            self.render()
            self.update()
            self.events()

if __name__ == '__main__' :
    App = Game()
    App.run()