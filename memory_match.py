import pygame, random, sys, time
pygame.init()
COLS,ROWS=4,4
W,H=640,640; MARGIN=10
CARD_W=(W - (COLS+1)*MARGIN)//COLS
CARD_H=(H - (ROWS+1)*MARGIN)//ROWS
scr=pygame.display.set_mode((W,H)); pygame.display.set_caption("Memory Match")
clock=pygame.time.Clock(); font=pygame.font.SysFont(None,64)

values=list(range(1,(COLS*ROWS)//2+1))*2
random.shuffle(values)
cards=[]
for r in range(ROWS):
    for c in range(COLS):
        x=MARGIN+c*(CARD_W+MARGIN)
        y=MARGIN+r*(CARD_H+MARGIN)
        cards.append({"rect":pygame.Rect(x,y,CARD_W,CARD_H),"val":values.pop(),"open":False,"done":False})

first=None; lock=False; pairs=0

def draw():
    scr.fill((25,25,35))
    for crd in cards:
        col=(70,70,90) if not crd["open"] and not crd["done"] else (200,200,230)
        pygame.draw.rect(scr,col,crd["rect"],border_radius=12)
        if crd["open"] or crd["done"]:
            txt=font.render(str(crd["val"]),True,(30,30,50))
            scr.blit(txt,txt.get_rect(center=crd["rect"].center))
    pygame.display.flip()

while True:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: pygame.quit(); sys.exit()
        if e.type==pygame.MOUSEBUTTONDOWN and e.button==1 and not lock:
            pos=e.pos
            for crd in cards:
                if crd["rect"].collidepoint(pos) and not crd["open"] and not crd["done"]:
                    crd["open"]=True
                    if first is None:
                        first=crd
                    else:
                        lock=True
                        pygame.display.flip()
                        pygame.time.delay(600)
                        if crd["val"]==first["val"]:
                            crd["done"]=first["done"]=True; pairs+=1
                        else:
                            crd["open"]=first["open"]=False
                        first=None; lock=False

    draw(); clock.tick(60)
    if pairs==(COLS*ROWS)//2:
        pygame.display.set_caption("Memory Match - Completed!")
