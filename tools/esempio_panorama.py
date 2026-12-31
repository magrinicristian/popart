#!/usr/bin/env python3
"""Esempio di riferimento dello stile panorama (opera del 2026-12-31).
Uso: python3 tools/esempio_panorama.py uscita.svg
Riusare gli attrezzi (dots = retino sfumato, tower, cloud, glow, clip, grad),
MAI la composizione: ogni giorno scena, elementi ed edifici devono essere nuovi.
"""
import sys
import math,random
random.seed(31)
W,H=3240,1350
INK="#8CA3B5"
o=[];defs=[];n=[0]
def a(x):o.append(x)
def clip(shape):
    n[0]+=1;defs.append(f'<clipPath id="k{n[0]}">{shape}</clipPath>');return f'k{n[0]}'
def grad(c,x2=0,y2=1):
    n[0]+=1;st="".join(f'<stop offset="{k}" stop-color="{v}"/>' for k,v in c)
    defs.append(f'<linearGradient id="k{n[0]}" x1="0" y1="0" x2="{x2}" y2="{y2}">{st}</linearGradient>');return f'url(#k{n[0]})'
def dots(x0,y0,x1,y1,step,fn,col,cl=None,op=1):
    d=[];r=0;y=y0
    while y<=y1:
        x=x0+(step/2 if r%2 else 0)
        while x<=x1:
            q=fn((x-x0)/max(1,x1-x0),(y-y0)/max(1,y1-y0))*step*.5
            if q>.9:d.append(f'M{x-q:.1f} {y:.1f}a{q:.1f} {q:.1f} 0 1 0 {2*q:.1f} 0a{q:.1f} {q:.1f} 0 1 0 {-2*q:.1f} 0')
            x+=step
        y+=step*.86;r+=1
    c=f'<path d="{"".join(d)}" fill="{col}" opacity="{op}"/>'
    a(f'<g clip-path="url(#{cl})">{c}</g>' if cl else c)
def rect(x,y,w,h,f,r=0,ex=""):a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{f}" {ex}/>')
def circ(x,y,r,f,ex=""):a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {ex}/>')
def path(d,f="none",ex=""):a(f'<path d="{d}" fill="{f}" {ex}/>')
def line(d,c,w,ex=""):path(d,"none",f'stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {ex}')
def glow(d,c,w):
    line(d,c,w*4,'opacity=".18"');line(d,c,w*2.2,'opacity=".35"');line(d,c,w);line(d,"#FFFFFF",w*.35)
FAM=[("#9A4326","#6A2A19","#3E170F"),("#3C5468","#263A4C","#142331"),("#1F6573","#124450","#0A2A35"),("#A87B3B","#74512A","#45301B"),("#2D4F7C","#1B3558","#0F2039")]
LIT=["#FFC668","#FFE3AE","#4FD8E0","#FF8A3D"]
def tower(x,base,w,h,f,top="flat",d=None,win="grid",dim=1):
    c,s,k=FAM[f];d=d or w*.32;y=base-h
    rect(x,y,w,h,grad([(0,c),(1,"#101C2B" if dim else c)]))
    path(f'M{x+w} {y}l{d} {-d*.45}V{base}H{x+w}Z',s)
    path(f'M{x} {y}l{d} {-d*.45}h{w}l{-d} {d*.45}Z',"#7D97AB")
    cl=clip(f'<rect x="{x}" y="{y}" width="{w}" height="{h}"/>')
    dots(x,y,x+w,base,15,lambda u,v:max(0,.95*u-.25+.25*(1-v)),s,cl,.6)
    cs=clip(f'<path d="M{x+w} {y}l{d} {-d*.45}V{base}H{x+w}Z"/>')
    dots(x+w,y-d,x+w+d,base,13,lambda u,v:max(0,.9-v*1.1),k,cs,.7)
    if win=="grid":
        nx=max(2,int(w//38));gx=w/nx;yy=y+30
        while yy<base-40:
            for i in range(nx):
                if random.random()<.72:
                    rect(x+gx*i+gx*.24,yy,gx*.52,22,random.choice(LIT) if random.random()<.6 else k,5)
            yy+=42
    elif win=="arch":
        nx=max(1,int(w//62));gx=w/nx;yy=y+36
        while yy<base-70:
            for i in range(nx):
                q=gx*.27;cx=x+gx*(i+.5)
                path(f'M{cx-q} {yy+52}V{yy+q}a{q} {q} 0 0 1 {2*q} 0V{yy+52}Z',random.choice([k,INK,LIT[0],LIT[2]]))
            yy+=86
    elif win=="band":
        yy=y+34
        while yy<base-30:
            rect(x+w*.12,yy,w*.76,15,random.choice([k,LIT[0],LIT[2],LIT[3]]),7);yy+=40
    if top=="dome" and w>100:
        path(f'M{x} {y}V{y-w*.62}L{x+w} {y-w*.16}V{y}Z',c);path(f'M{x+w} {y}V{y-w*.16}l{d} {-d*.45}V{y-d*.45}Z',s);path(f'M{x} {y-w*.62}l{d} {-d*.45}L{x+w+d} {y-w*.16-d*.45}L{x+w} {y-w*.16}Z',"#7D97AB")
        line(f'M{x+w*.12} {y-w*.36}L{x+w*.88} {y-w*.02}',"#35D0DC",5);line(f'M{x+w*.3} {y-w*.55}v-110',INK,5);circ(x+w*.3,y-w*.55-112,7,"#FF5A36")
    elif top=="dome":
        r=w*.42;cx=x+w/2+d/2;cy=y-d*.22
        path(f'M{cx-r} {cy}a{r} {r} 0 0 1 {2*r} 0Z',c);cd=clip(f'<path d="M{cx-r} {cy}a{r} {r} 0 0 1 {2*r} 0Z"/>')
        dots(cx-r,cy-r,cx+r,cy,13,lambda u,v:max(0,u*1.1-.2),s,cd,.9);line(f'M{cx} {cy-r}v-60',INK,4);circ(cx,cy-r-64,9,"#FF7A2F")
    if top=="ant":
        cx=x+w/2+d/2;cy=y-d*.22;line(f'M{cx} {cy}v-120M{cx-18} {cy-50}h36M{cx-11} {cy-80}h22',INK,4);circ(cx,cy-126,8,"#35D0DC")
    if top=="cone":
        cx=x+w/2+d/2;cy=y-d*.2;path(f'M{x} {y}L{cx} {cy-w*1.2}L{x+w} {y}Z',s);path(f'M{x+w} {y}L{cx} {cy-w*1.2}L{x+w+d} {y-d*.45}Z',k)
def cloud(x,y,s,c="#22394E",sh="#3D6480",op=1):
    B=[(-150,0,70),(-70,-45,90),(40,-70,110),(140,-20,82),(215,10,56)]
    g="".join(f'<circle cx="{x+p*s:.1f}" cy="{y+q*s:.1f}" r="{r*s:.1f}"/>' for p,q,r in B)+f'<rect x="{x-220*s:.1f}" y="{y:.1f}" width="{490*s:.1f}" height="{70*s:.1f}" rx="{35*s:.1f}"/>'
    a(f'<g fill="{c}" opacity="{op}">{g}</g>');dots(x-230*s,y-180*s,x+280*s,y+72*s,14,lambda u,v:max(0,v*1.25-.55),sh,clip(g),op)
def car(x,y,s,c,dr=1):
    a(f'<g transform="translate({x} {y}) scale({s*dr} {s})">')
    rect(-230,-4,150,5,"#FF9A3C",0,'opacity=".55"');rect(-170,9,90,3,"#FFD9A0",0,'opacity=".7"')
    path("M-78 -12L-66 -26L-30 -24L-8 -44H34L62 -18L98 -6L84 14H-58L-78 4Z",c);path("M-78 4L98 -6L84 14H-58Z","#0A121D",'opacity=".45"')
    path("M-14 -24L0 -38H30L48 -20Z","#7FE3EA");rect(-84,-10,10,12,"#FFB347");line("M-44 20H58","#35D0DC",5);a('</g>')
# cielo
rect(0,0,W,H,grad([(0,"#070D18"),(.38,"#10243A"),(.68,"#1F4A5C"),(1,"#B5562A")]))
dots(0,0,W,820,26,lambda u,v:max(0,.62*(1-v)**1.4+.06*math.sin(u*18)),"#24496B",None,.55)
dots(0,560,W,H,26,lambda u,v:max(0,.55*v-.05),"#D9702F",None,.6)
for _ in range(46):
    x,y=random.uniform(20,W-20),random.uniform(20,520);r=random.choice([4,5,7,12]);path(f'M{x} {y-r}Q{x} {y} {x+r} {y}Q{x} {y} {x} {y+r}Q{x} {y} {x-r} {y}Q{x} {y} {x} {y-r}Z',"#B9D3E0")
# luna spaccata al centro con citta' dentro
mx,my,R=1640,560,440
circ(mx,my,R+70,"#D9702F",'opacity=".12"');circ(mx,my,R+32,"#D9702F",'opacity=".2"')
circ(mx,my,R,grad([(0,"#F0B35E"),(1,"#A63C1E")]))
cm=clip(f'<circle cx="{mx}" cy="{my}" r="{R}"/>')
dots(mx-R,my-R,mx+R,my+R,20,lambda u,v:max(0,math.hypot(u-.36,v-.32)*1.35-.32),"#6E2413",cm,.85)
for x,y,r in [(1390,390,52),(1440,740,38),(1880,350,60),(1935,640,40),(1600,230,34)]:
    circ(x,y,r,"#8C3318",'opacity=".7"');circ(x+7,y+7,r*.82,"#C9622E")
# skyline lontano
x=-40
while x<W:
    w=random.randint(50,120);h=random.randint(120,420)*(0.75+.35*math.sin(x/420))
    if not(1230<x<2010):
        rect(x,1120-h,w,h+300,random.choice(["#16293D","#1B3247","#122234"]),6,'opacity=".8"')
        for yy in range(int(1140-h),1090,30):
            if random.random()<.6:rect(x+w*.25,yy,w*.5,6,"#E09A45",3,'opacity=".8"')
    x+=w+random.randint(-8,26)
# portale nella luna
def arch(q,b,t):return f'M{mx-q} {b}V{t+q}a{q} {q} 0 0 1 {2*q} 0V{b}Z'
path(arch(238,1200,270),"#22384C");path(arch(212,1200,296),"#0A121D")
ca=clip(f'<path d="{arch(212,1200,296)}"/>')
a(f'<g clip-path="url(#{ca})">');rect(mx-212,296,424,904,grad([(0,"#050A13"),(.6,"#123045"),(1,"#2A7180")]))
circ(mx+60,470,74,"#FFC668");a('</g>')
dots(mx-212,296,mx+212,1200,18,lambda u,v:max(0,.7-v),"#2C5F78",ca,.6)
a(f'<g clip-path="url(#{ca})">')
tower(mx-190,1200,84,520,1,"ant");tower(mx-80,1200,96,640,2,"dome",win="band");tower(mx+50,1200,90,470,0,"cone",win="arch");a('</g>')
glow(arch(238,1200,270)[:-1],"#35D0DC",7)
# citta' capovolta che pende da una nuvola (tavola 3)
def inv(cx,cy,f):
    a(f'<g transform="translate({cx} {cy}) rotate(180)">');f();a('</g>')
def up():
    tower(-330,0,110,300,2,"ant",win="band");tower(210,0,110,260,3,"dome",win="arch")
    tower(-195,0,130,450,0,"cone",win="arch");tower(80,0,115,390,1,"ant");tower(-45,0,120,560,4,"dome",win="band")
inv(2700,215,up)
cloud(2520,170,1.15);cloud(2890,165,1.2);cloud(2700,130,1.35)
# scala verso una porta nel cielo (tavola 1)
sx,sy=130,960
for i in range(15):
    x=sx+i*42;y=sy-i*37
    path(f'M{x} {y}h84l26 -14h-84Z',"#A9BECD");rect(x,y,84,20,"#31495E");path(f'M{x+84} {y}l26 -14v20l-26 14Z',"#1D3043")
dx,dy=770,400
cloud(dx+75,dy+75,.75)
path(f'M{dx-22} {dy+28}V{dy-250}a92 92 0 0 1 184 0V{dy+28}Z',"#22384C")
path(f'M{dx} {dy+28}V{dy-246}a70 70 0 0 1 140 0V{dy+28}Z',grad([(0,"#050A13"),(1,"#D4572A")]))
cd=clip(f'<path d="M{dx} {dy+28}V{dy-246}a70 70 0 0 1 140 0V{dy+28}Z"/>');dots(dx,dy-316,dx+140,dy+28,14,lambda u,v:max(0,.85-v),"#2C5F78",cd,.7)
circ(dx+92,dy-215,24,"#FFC668")
path(f'M{dx} {dy+28}V{dy-246}q4 -50 40 -66l-86 -22q-34 30 -34 88V{dy+62}Z',"#1F6573");circ(dx-22,dy-105,8,"#FFC668")
glow(f'M{dx-22} {dy+28}V{dy-250}a92 92 0 0 1 184 0V{dy+28}',"#FF7A2F",6)
# nuvole basse dietro
for x,y,s in [(180,1130,1.1),(700,1150,1.2),(1150,1120,1.0),(2150,1120,1.1),(2620,1140,1.2),(3120,1120,1.1)]:cloud(x,y,s,"#16283A","#2F5169")
# torri vicine
tower(-30,1400,150,560,4,"dome",win="arch");tower(330,1400,130,460,3,"ant",win="grid");tower(520,1400,170,620,1,"dome",win="band");tower(790,1400,130,430,2,"cone",win="arch")
tower(985,1400,170,720,0,"ant",win="grid")
tower(2010,1400,165,640,2,"dome",win="grid");tower(2260,1400,130,420,0,"cone",win="arch");tower(2470,1400,140,360,1,"ant",win="band");tower(2790,1400,150,430,3,"dome",win="arch");tower(3040,1400,170,640,4,"ant",win="grid")
# insegne luminose astratte
for x,y,c,k in [(560,900,"#FF7A2F",0),(1040,840,"#35D0DC",1),(2055,930,"#FF7A2F",1),(3085,930,"#35D0DC",0)]:
    rect(x-14,y-14,98,178,"#0A121D",3)
    if k:glow(f'M{x+10} {y+38}a25 25 0 0 1 50 0M{x+22} {y+40}a13 13 0 0 1 26 0M{x+10} {y+66}l12 14l13 -14l13 14l12 -14M{x+35} {y+98}q26 22 0 46q-26 -24 0 -46Z',c,5)
    else:glow(f'M{x+10} {y+35}q12 -30 25 0t25 0M{x+10} {y+70}q12 -30 25 0t25 0M{x+35} {y+98}a20 20 0 1 0 .1 0',c,5)
# monorotaia continua
P="M-40 1040C300 940 520 1180 900 1090S1400 960 1640 1010S2150 1190 2480 1080S2980 960 3290 1060"
for x,y in [(240,1040),(700,1112),(1260,1022),(1790,1040),(2230,1112),(2700,1040),(3000,1010)]:
    rect(x-13,y,26,400,"#1D3043");rect(x-13,y,10,400,"#5F7C93")
line(P,"#050A13",40);line(P,"#4A6479",26);line(P,"#35D0DC",6)
def bz(t,p):return tuple((1-t)**3*p[0][i]+3*(1-t)**2*t*p[1][i]+3*(1-t)*t*t*p[2][i]+t**3*p[3][i] for i in(0,1))
def train(seg,ts,c):
    for j,t in enumerate(ts):
        x,y=bz(t,seg);x2,y2=bz(t+.01,seg);an=math.degrees(math.atan2(y2-y,x2-x))
        a(f'<g transform="translate({x:.1f} {y:.1f}) rotate({an:.1f})">');path("M-70 -10V-70L-54 -84H54L70 -70V-10Z",c);rect(-66,-38,132,12,"#FFFFFF",0)
        for q in(-46,-12,22):rect(q,-72,26,24,"#0A121D",2);rect(q+3,-69,20,10,"#FFC668",0)
        a('</g>')
train([(900,1090),(1280,1000),(1400,960),(1640,1010)],[.05,.26,.47],"#D4572A")
train([(2480,1080),(2810,970),(2980,960),(3290,1060)],[.2,.39],"#2F8391")
# auto volanti
car(300,300,1.0,"#D4572A");car(1150,250,.8,"#2F8391",-1);car(2190,420,1.1,"#C9963F");car(2280,650,.7,"#5F7C93",-1);car(200,620,.75,"#2F8391",-1);car(3040,800,.75,"#D4572A")
# nuvole in primo piano
for x,y,s in [(60,1310,1.0),(480,1330,1.15),(1000,1320,1.1),(1400,1290,1.15),(1830,1300,1.2),(2330,1330,1.1),(2760,1320,1.15),(3200,1310,1.0)]:cloud(x,y,s,"#0B1522","#1C3449")
open(sys.argv[1],"w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{"".join(defs)}</defs>{"".join(o)}</svg>')
