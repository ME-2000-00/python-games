from settings import *

class dead :
    def __init__(self,score) -> None:
        print(score)
        pg.font.init()
        self.font = pg.font.SysFont('Monocraft',9*3)
        self.font2 = pg.font.SysFont('Monocraft',9)
        self.font_score = self.font.render('u dead',False, 'black')
        self.score = self.font2.render(f'score: {score}',False, 'black')
        self.font_score2 = self.font2.render('press ESC to quit ',False, 'black')
        self.font_score3 = self.font2.render('or P to try again',False, 'black')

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
        pg.mouse.set_pos(100,100)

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

        screen.blit(self.font_score, (screen.get_width()// 2 - self.font_score.get_width() // 2,screen.get_height() // 2 - 5))
        screen.blit(self.font_score2, (screen.get_width()// 2 - self.font_score2.get_width() // 2,screen.get_height() // 2 + 9 * 4))
        screen.blit(self.font_score3, (screen.get_width()// 2 - self.font_score3.get_width() // 2,screen.get_height() // 2 + 9 * 5))
        screen.blit(self.score, (screen.get_width()// 2 - self.score.get_width() // 2,5))


    def update(self) -> None:
        pg.display.flip()


    def events(self)  -> None:
        for e in pg.event.get() :
            if e.type == pg.QUIT or e.type == pg.KEYDOWN and e.key == pg.K_ESCAPE :
                print(scores)
                quit()
            if e.type == pg.KEYDOWN and e.key == pg.K_p :
                os.system('py -m main_game')
                quit()

    def run(self) -> None:
        while True :
            self.render()
            self.update()
            self.events()

if __name__ == '__main__' :
    App = dead('u here? huh')
    App.run()