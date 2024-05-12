from settings import *
from main_game import Game

class MAIN_SCREEN :
    def __init__(self) -> None:
        pg.font.init()
        self.dev_score = 43
        self.font = pg.font.SysFont('Monocraft',9*3)
        self.font_2 = pg.font.SysFont('Monocraft',9)
        self.title = self.font.render('FLAP FLOP',False, 'black')
        self.start = self.font_2.render('press P to start or ESC to leave',False, 'black')
        self.record = self.font_2.render(f'try beat my record of {self.dev_score}',False, 'black')

        self.bg1 = load_image('img/new_bg2.png')
        self.p1 = pg.Vector2(0,-128)

        self.bg2 = load_image('img/new_bg2.png')
        self.p2 = pg.Vector2(0,0)
        
        self.bg3 = load_image('img/new_bg2.png')
        self.p3 = pg.Vector2(0,128)

        self.clock = pg.time.Clock()
        self.clock.tick(20)

        pg.event.set_grab(True)
        pg.mouse.set_visible(False)
    def render(self) -> None:
        screen.fill(0)
        pg.mouse.set_pos((100,100))

        screen.blit(self.bg3,self.p3)
        screen.blit(self.bg2,self.p2)
        screen.blit(self.bg1,self.p1)

        self.p1.y += 0.1
        self.p2.y += 0.1
        self.p3.y += 0.1

        if self.p1.y > screen.get_height() :
            self.p1.y = -128

        if self.p2.y > screen.get_height() :
            self.p2.y = -128

        if self.p3.y > screen.get_height() :
            self.p3.y = -128

        screen.blit(self.title, (screen.get_width()// 2 - self.title.get_width() // 2,12))
        screen.blit(self.start, (screen.get_width()// 2 - self.start.get_width() // 2,screen.get_height() // 2 - 15))
        screen.blit(self.record, (screen.get_width()// 2 - self.record.get_width() // 2,screen.get_height()  - 15))


    def update(self) -> None:
        pg.display.flip()


    def events(self)  -> None:
        for e in pg.event.get() :
            if e.type == pg.QUIT or e.type == pg.KEYDOWN and e.key == pg.K_ESCAPE :
                print(scores)
                quit()
            if e.type == pg.KEYDOWN and e.key == pg.K_p :
                App = Game()
                App.run()
    
    def run(self) :
        while True :
            self.render()
            self.update()
            self.events()

if __name__ == '__main__' :
    App = MAIN_SCREEN()
    App.run()

