import pygame, random, sys
pygame.init()
CELL=30; COLS,ROWS=10,20
W,H=COLS*CELL,ROWS*CELL
scr=pygame.display.set_mode((W,H)); pygame.display.set_caption("Tetris")
clock=pygame.time.Clock(); fall_timer=0; fall_delay=500

# Bentuk (rotasi) pakai matriks 4x4
SHAPES={
'I':[['0000','1111','0000','0000'],['0010','0010','0010','0010']],
'O':[['0110','0110','0000','0000']],
'T':[['0100','1110','0000','0000'],['0100','0110','0100','0000'],['0000','1110','0100','0000'],['0100','1100','0100','0000']],
'S':[['0110','1100','0000','0000'],['0100','0110','0010','0000']],
'Z':[['1100','0110','0000','0000'],['0010','0110','0100','0000']],
'J':[['1000','1110','0000','0000'],['0110','0100','0100','0000'],['0000','1110','0010','0000'],['0100','0100','1100','0000']],
'L':[['0010','1110','0000','0000'],['0100','0100','0110','0000'],['0000','1110','1000','0000'],['1100','0100','0100','0000']]
}
COLORS={'I':(0,255,255),'O':(255,255,0),'T':(160,0,240),'S':(0,255,0),'Z':(255,0,0),'J':(0,0,255),'L':(255,165,0)}
grid=[[None for _ in range(COLS)] for _ in range(ROWS)]

class Piece:
    def __init__(self,kind):
        self.k=kind; self.r=0; self.x=3; self.y=0
    def cells(self,rx=None,ry=None,rr=None):
        x=self.x if rx is None else rx; y=self.y if ry is None else ry; r=self.r if rr is None else rr
        pat=SHAPES[self.k][r%len(SHAPES[self.k])]
        out=[]
        for i,row in enumerate(pat):
            for j,ch in enumerate(row):
                if ch=='1': out.append((x+j,y+i))
        return out
    def valid(self,rx=None,ry=None,rr=None):
        for cx,cy in self.cells(rx,ry,rr):
            if cx<0 or cx>=COLS or cy>=ROWS: return False
            if cy>=0 and grid[cy][cx] is not None: return False
        return True
    def lock(self):
        for cx,cy in self.cells():
            if cy<0: game_over()
            grid[cy][cx]=COLORS[self.k]

def new_piece(): return Piece(random.choice(list(SHAPES.keys())))
def clear_lines():
    global grid
    new=[row for row in grid if any(cell is None for cell in row)]
    cleared=ROWS-len(new)
    grid=[[None for _ in range(COLS)] for _ in range(cleared)]+new
def game_over():
    pygame.time.delay(600); pygame.quit(); sys.exit()

cur=new_piece()

while True:
    dt=clock.tick(60); fall_timer+=dt
    for e in pygame.event.get():
        if e.type==pygame.QUIT: pygame.quit(); sys.exit()
        if e.type==pygame.KEYDOWN:
            if e.key==pygame.K_LEFT and cur.valid(cur.x-1,cur.y): cur.x-=1
            if e.key==pygame.K_RIGHT and cur.valid(cur.x+1,cur.y): cur.x+=1
            if e.key==pygame.K_UP and cur.valid(cur.x,cur.y,cur.r+1): cur.r=(cur.r+1)%4
            if e.key==pygame.K_DOWN:
                if cur.valid(cur.x,cur.y+1): cur.y+=1
            if e.key==pygame.K_SPACE:
                while cur.valid(cur.x,cur.y+1): cur.y+=1

    if fall_timer>=fall_delay:
        fall_timer=0
        if cur.valid(cur.x,cur.y+1): cur.y+=1
        else:
            cur.lock(); clear_lines(); cur=new_piece()

    scr.fill((25,25,30))
    # draw locked blocks
    for y in range(ROWS):
        for x in range(COLS):
            c=grid[y][x]
            if c: pygame.draw.rect(scr,c,(x*CELL,y*CELL,CELL-1,CELL-1))
    # draw current
    for cx,cy in cur.cells():
        if cy>=0:
            pygame.draw.rect(scr,COLORS[cur.k],(cx*CELL,cy*CELL,CELL-1,CELL-1))
    # grid lines (light)
    for x in range(COLS): pygame.draw.line(scr,(50,50,60),(x*CELL,0),(x*CELL,H))
    for y in range(ROWS): pygame.draw.line(scr,(50,50,60),(0,y*CELL),(W,y*CELL))
    pygame.display.flip()
