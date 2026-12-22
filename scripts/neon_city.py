"""Original low-resolution skyline and animated street sprites, built locally."""
from PIL import Image,ImageDraw
from math import sin,pi
from pathlib import Path
import random
A=Path(__file__).resolve().parents[1]/'assets'
K='#080720'; M='#ff4bba'; C='#51f9ff'; W='#fff4ec'; P='#9156ff'; Y='#ffdc69'
letters={'R':['111110','110011','110011','111110','111100','110110','110011'],
'O':['011110','110011','110011','110011','110011','110011','011110'],
'Y':['110011','110011','110011','011110','001100','001100','001100']}
def draw_frame(f):
    rng=random.Random(73)
    im=Image.new('RGB',(320,116),K)
    d=ImageDraw.Draw(im)
    def box(x,y,w,h,c):d.rectangle((x,y,x+w-1,y+h-1),fill=c)
    def line(x,y,X,F,c,w=1):d.line((x,y,X,F),fill=c,width=w)
    def spark(x,y,c,r):
        line(x-r,y,x+r,y,c);line(x,y-r,x,y+r,c)
        if r>1:box(x-1,y-1,3,3,c);box(x,y,1,1,W)
    for i,c in enumerate(['#110c38','#19114e','#251664','#362080','#562593','#8735ad','#d74eae']):
        box(0,i*12,320,12,c)
    for i in range(110):
        x,y=rng.randrange(320),rng.randrange(66)
        spark(x,y,rng.choice([C,P,W,M]),max(0,2-abs((f+i*11)%32-15)) if i%4==0 else 0)
    for j in range(3):
        x=(f*4+j*107)%420-40;y=56-x//5+j*4
        line(x,y,x+13,y-3,P);line(x,y,x+5,y-1,W)
    for layer in range(2):
        x=-3
        while x<320:
            w=rng.randint(8,22)
            h=rng.randint(8,33)+int(abs(x-160)/6)
            y=85-h+layer*7
            col=('#362479','#161440')[layer]
            box(x,y,w,h,col);box(x+3,y-3,w-7,3,col)
            line(x+5,y-10,x+5,y,col);box(x+5,y-10,1,1,M)
            box(x,y,1,h,('#7030ba','#5f37b5')[layer])
            for xx in range(x+3,x+w-2,4):
                for yy in range(y+3,84,5):
                    if rng.random()<.56:box(xx,yy,2,2,rng.choice([P,'#5242ba','#475ad6',M,C]))
            x+=w+1
    for x,c in [(4,M),(46,C),(267,M),(301,C)]:
        y=9+x%19
        box(x,y,15,44,K);box(x+1,y+1,13,42,c);box(x+2,y+2,11,40,K)
        for j in range(3):
            v=y+7+j*12
            if x<30 or x>290:
                line(x+5,v,x+9,v+3,c,2);line(x+9,v+3,x+5,v+6,c,2)
            else:spark(x+7,v+3,c,3)
    # Elevated transit line
    box(0,72,320,5,K);box(0,73,320,1,C)
    for j in range(5):
        x=((f*8-42*j)%512)-120
        box(x,63,40,9,'#211a59');box(x+2,62,36,1,P);box(x,70,40,1,M)
        for q in range(6):box(x+3+q*6,65,4,3, C if q%3 else W)
    box(0,85,320,31,'#100e30')
    for x in range(-80,430,16):
        line(x,85,160+(x-160)*2,116,'#3a2168')
    for y in (87,91,98,109):box(0,y,320,1,'#45237d')
    for i in range(94):
        box(rng.randrange(320),rng.randrange(89,116),rng.randint(2,9),1,rng.choice(['#124270','#7c236a','#453080']))
    box(0,84,320,2,M);box(0,83,320,1,W)
    # Marquee with prismatic offset shadows
    for dx,dy,c in [(0,5,K),(-2,2,M),(2,0,C),(0,0,W)]:
        for i,char in enumerate('ROY'):
            for j,row in enumerate(letters[char]):
                for k,ch in enumerate(row):
                    if ch=='1':box(100+42*i+k*6+dx,12+j*6+dy,6,6,c)
    for i in range(2):
        spark(86+i*147,33,(Y,C)[i],3+int(sin(pi*f/16+i*3)*2))
    # Street-level silhouette, lit shop windows
    for x,w,h in [(0,39,30),(42,26,20),(268,52,28)]:
        y=86-h;box(x,y,w,h,K);box(x,y,w,2,P)
        for j in range(x+3,x+w-6,7):box(j,y+5,5,h-9,'#472783');box(j,y+6,5,2,M)
    # Pixel traveller and two small buskers
    def sprite(x,y,rows,main):
        colors={'#':K,'a':main,'w':W,'y':Y,'p':P,'m':M}
        for j,row in enumerate(rows):
            for k,v in enumerate(row):
                if v in colors:box(x+k,y+j,1,1,colors[v])
    for i,x in enumerate([239,258]):
        y=72+(f//4+i)%2
        sprite(x,y,['.#.......#.','.#a#####a#.','.#aaaaaaa#.','#aa#####aa#','#a#ww#ww#a#','#a##w#w##a#','.#######a#.','..#aa#aa#..','.#aa#y#aa#.','.#a#####a#.','..#ppppp#..','..##...##..','..#w#.#w#..'],[M,C][i])
        if i:
            box(x-2,80,17,4,K)
            for j in range(7):box(x-1+2*j,81,1,2,W if (j+f//2)%4 else Y)
            line(x,84,x+11,89,C);line(x+11,84,x,89,C)
        else:
            box(x+1,81,6,5,Y);line(x+4,83,x+13,78+f//4%2,'#ff9865',2);box(x+3,82,2,2,K)
    for x in [229,278]:
        box(x-2,76,10,14,K)
        for j in (77,83):d.ellipse((x,j,x+5,j+5),outline=P)
    for j in range(3):
        z=(f+j*10)%32
        x=238+13*j+int(2*sin(z*pi/16)); y=69-z//2
        box(x,y,3,2,Y);box(x+2,y-4,1,5,Y);box(x+3,y-4,2,1,Y)
    # Original hooded courier, headphones and wind-blown scarf
    x=72;y=67+f//8%2
    d.ellipse((56,102,99,106),fill=K)
    for j in range(24):
        box(x+3-j,y+21+int(2*sin(j*.3+f*pi/16)),1,4-j//10,M)
    spr=['....######....','...#aaaaaa#...','..#aawwaaaa#..','.#aappppppaa#.','.#ap######pa#.','#ya##ww#w##ay#','#ya##ww#w##ay#','#ya########ay#','.##pppppppp##.','..#mmmmmmmm#..','..#aammmaaa#..','.#aaappppa#a#.','.#yaappppa#y#.','..#aaapppaa#..','..##########..','...#pp##pp#...','...#ww##ww#...','..####..####..']
    for j,row in enumerate(spr):
        for k,ch in enumerate(row):
            if ch!='.':box(x+k*2,y+2*j,2,2,dict(zip('#awpym',[K,C,W,'#5342b5',Y,M]))[ch] if not(j in (5,6) and ch=='w' and f%32==17) else K)
    for x in (0,296):
        for j in range(5):
            h=3+int(6*(1+sin(f*pi/8+j)))
            box(x+5*j,114-h,3,h,(C,M)[j%2])
    return im.resize((960,348),Image.Resampling.NEAREST)
if __name__=='__main__':
    frames=[draw_frame(f) for f in range(64)]
    frames[0].save(A/'neon-still.png')
    frames[0].save(A/'neon-city.gif',save_all=True,append_images=frames[1:],duration=100,loop=0,disposal=1)
