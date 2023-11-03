import pygame
import random
pygame.init()
c=random.randint(0,230)
d=random.randint(0,1)
clock=pygame.time.Clock()

pygame.display.set_caption("never die")
icon=pygame.image.load(r'assets\dinosaur.png')
screen=pygame.display.set_mode((550,300))
bg=pygame.image.load(r'assets\background.jpg')
tree=pygame.image.load(r'assets/tree.png')
dino=pygame.image.load(r'assets/dinosaur.png')
running=True
bg_x,bg_Y=0,0
tree_x,tree_y=550,230
dino_x,dino_y=0,230
x=5
en=True
small=pygame.image.load('dinosa.png')
jump=False
game=True
score,hi=0,0
meteorite=pygame.image.load('anh.png')
def check():
    global dinoo
    global treee
    global hcn
    global en
    if dinoo.colliderect(treee) or dinoo.colliderect(hcn):
        while en :
          pygame.mixer.Sound.play(sound2)
          en=False
        return False
    return True
a=0
game_font=pygame.font.SysFont('Arial',20)
def view():

     if game:
        haha=game_font.render('score:'+str(score),True,(255,0,0))
        screen.blit(haha,(250,50))
        ha = game_font.render('high score:'+str(hi), True, (255,0,0))
        screen.blit(ha, (350, 50))
     else:
         pygame.draw.rect(screen,(255,255,255),(250,50,800,50))
         haha = game_font.render('score:' + str(score), True, (255, 0, 0))
         screen.blit(haha, (250, 50))
         ha = game_font.render('high score:' + str(hi), True, (255, 0, 0))
         screen.blit(ha, (350, 50))
         over= game_font.render('game over', True, (255, 0, 0))
         screen.blit(over,(200,100))
sound1=pygame.mixer.Sound(r'sound\tick.wav')
sound2=pygame.mixer.Sound(r'sound\te.wav')
meteoritex=1000
hcn = screen.blit(meteorite, (meteoritex, c))
treee = screen.blit(tree, (tree_x, tree_y))
while running:

    a+=0.01

    clock.tick(60+a)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_SPACE and game:
                if dino_y==230:
                    jump=True
                    pygame.mixer.Sound.play(sound1)
            if event.key==pygame.K_SPACE and game==False:
                game=True
                en=True
                a=0
                score=0
    if game:
       if tree_x == -600:
           tree_x = 550
           d = random.randint(0, 1)
       if meteoritex == -600:
           meteoritex= 550
           c = random.randint(0, 230)
           d = random.randint(0, 1)
       bg1 = screen.blit(bg, (bg_x, bg_Y))
       bg2 = screen.blit(bg, (bg_x + 600, bg_Y))
       if d==1:
         hcn=screen.blit(meteorite,(meteoritex,c))
       bg_x -= x
       if bg_x == -600:
           bg_x = 0
       if d==0:
         treee = screen.blit(tree, (tree_x, tree_y))


         tree_x -= x
       dinoo = screen.blit(dino, (dino_x, dino_y))

       meteoritex-=x
       score += 1
       if dino_y >= 80 and jump:
           dino_y -= 7
       else:
           jump = False
       if dino_y < 230 and jump == False:
           dino_y +=7
       if hi < score:
           hi = score
       game = check()
    else:
           meteoritex = 550
           tree_x, tree_y = 550, 230
           hcn = screen.blit(meteorite, (meteoritex, c))
           bg1 = screen.blit(bg, (bg_x, bg_Y))
           treee = screen.blit(tree, (tree_x, tree_y))
           dinoo = screen.blit(dino, (dino_x, dino_y))

    view()



    pygame.display.flip()