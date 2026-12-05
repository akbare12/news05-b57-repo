from PIL import Image, ImageDraw, ImageFont
import math, os
W=1024; H=1024
FD='/usr/share/fonts/truetype/dejavu/'
def F(n,s): return ImageFont.truetype(FD+n,s)
SB=lambda s:F('DejaVuSans-Bold.ttf',s); S=lambda s:F('DejaVuSans.ttf',s)
SER=lambda s:F('DejaVuSerif-Bold.ttf',s); MONO=lambda s:F('DejaVuSansMono-Bold.ttf',s)
INK=(24,32,38); PAPER=(246,238,218); DARK=(13,42,58); TEAL=(18,105,110)
RED=(178,34,42); GOLD=(232,176,58); CREAM=(255,250,235); MUT=(92,98,96)
BLUE=(42,96,150); SKY=(168,205,226); SAND=(232,211,165)
img=Image.new('RGB',(W,H),PAPER); d=ImageDraw.Draw(img)
def rr(box,r,fill,outline=None,width=1): d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=width)
def wrap(text,font,maxw):
    words=text.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=font)<=maxw or not cur: cur=t
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def text(x,y,s,font,fill=INK,lh=None,maxw=None,maxlines=9):
    lines=wrap(s,font,maxw) if maxw else [s]
    lh=lh or int(font.size*1.18)
    for ln in lines[:maxlines]: d.text((x,y),ln,font=font,fill=fill); y+=lh
    return y
def pill(x,y,s,fill,fg=CREAM):
    f=SB(10); w=d.textlength(s,font=f)+14; rr([x,y,x+w,y+18],9,fill); d.text((x+7,y+3),s,font=f,fill=fg); return x+w
def num(x,y,n,fill=RED,r=15):
    d.ellipse([x-r,y-r,x+r,y+r],fill=fill,outline=CREAM,width=2)
    s=str(n); f=SB(13 if n<10 else 11); d.text((x-d.textlength(s,font=f)/2,y-8),s,font=f,fill=CREAM)
# ---- masthead: deep teal, giant serif date left, edition box right (b57 geometry)
d.rectangle([0,0,W,106],fill=DARK); d.rectangle([0,106,W,110],fill=GOLD)
text(18,8,'SATURDAY',SER(54),CREAM)
text(20,70,'5 DECEMBER 2026  •  THE WORLD IN ONE PAGE',SB(17),GOLD)
rr([742,14,1006,92],8,(22,62,80),GOLD,2)
text(758,20,'30 STORIES • 13 PICTURED',SB(16),CREAM)
text(758,46,'3 HEROES  •  MAP PINS = NUMBERS',SB(12),SKY)
text(758,66,'STATUS ON EVERY STORY',SB(12),SKY)
# ticker
d.rectangle([0,110,W,136],fill=RED)
text(16,115,'LIVE WIRE  •  GAMBIA VOTES  •  KYIV BARRAGE  •  HORMUZ F-16 CLAIM  •  BITCOIN BELOW $50K  •  FORT HOOD 1PM CST',SB(14),CREAM)
# KPI strip, shuffled order unique to this edition
kpis=[('1961','last US military\nexecution'),('123','drones over\nKyiv / Kaniv'),('1.15M','Gambia\nvoters'),('26','dead, Fujian\ntunnel fire'),('3rd','night over\nRiyadh'),('4','killed in\nbarrage'),('5 + ~30','Reko Diq dead\n+ hostages')]
x=12
for i,(v,l) in enumerate(kpis):
    w=136; rr([x,142,x+w,186],6,CREAM,(190,175,140),1)
    d.rectangle([x,142,x+5,186],fill=[RED,TEAL,GOLD,RED,BLUE,TEAL,RED][i])
    text(x+11,143,v,SB(19),INK); text(x+11,164,l.replace('\n',' '),S(9),MUT,lh=10,maxw=118,maxlines=2)
    x+=w+8
# ---- scene painter: simple iconic drawings, kind selects motif
def scene(box,kind,seed):
    x0,y0,x1,y1=box; w=x1-x0; h=y1-y0
    skies=[(30,52,82),(240,205,150),(150,190,220),(70,90,110),(245,190,130),(120,170,200),(40,60,90),(250,220,170),(90,110,140),(210,225,235)]
    d.rectangle(box,fill=skies[seed%len(skies)])
    d.ellipse([x1-42,y0+8,x1-14,y0+36],fill=(250,220,130))  # sun/moon
    d.rectangle([x0,y1-18,x1,y1],fill=(52,70,62))
    cx=(x0+x1)//2; cy=(y0+y1)//2
    if kind=='court':
        for i in range(5): d.rectangle([x0+18+i*30,y0+34,x0+28+i*30,y1-20],fill=CREAM)
        d.polygon([(x0+8,y0+34),(cx,y0+10),(x1-8,y0+34)],fill=(230,220,195))
        d.ellipse([cx-17,cy-6,cx+17,cy+28],fill=CREAM,outline=INK,width=2)
        d.line([cx,cy+11,cx,cy-2],fill=INK,width=3); d.line([cx,cy+11,cx+9,cy+11],fill=INK,width=3)
    elif kind=='ballot':
        rr([cx-42,cy-8,cx+42,y1-16],5,CREAM,INK,2); d.rectangle([cx-26,cy-2,cx+26,cy+4],fill=INK)
        for i,c in enumerate([RED,TEAL,GOLD,BLUE]): d.ellipse([x0+16+i*24,y0+14,x0+34+i*24,y0+32],fill=c,outline=CREAM,width=2)
        d.ellipse([cx-10,y0+16,cx+10,y0+36],fill=GOLD,outline=INK,width=2)
    elif kind=='drones':
        for i in range(7):
            px=x0+18+(i*37)%max(40,w-40); py=y0+16+(i*23)%max(24,h-60)
            d.line([px-11,py,px+11,py],fill=INK,width=3); d.line([px,py-8,px,py+8],fill=INK,width=3)
            d.ellipse([px-4,py-4,px+4,py+4],fill=RED)
        for i in range(4): d.rectangle([x0+12+i*38,y1-52-(i%2)*16,x0+34+i*38,y1-16],fill=(35,42,55))
    elif kind=='shield':
        d.polygon([(cx,y0+10),(x1-24,y0+26),(x1-30,y1-24),(cx,y1-10),(x0+30,y1-24),(x0+24,y0+26)],fill=(70,140,190),outline=CREAM)
        d.line([x0+22,y1-18,cx,cy],fill=GOLD,width=5); d.ellipse([cx-8,cy-8,cx+8,cy+8],fill=(255,150,60))
    elif kind=='jet':
        d.polygon([(x0+14,cy+16),(cx+8,cy-18),(x1-12,cy-24),(cx+24,cy+4),(x1-20,cy+22),(cx,cy+14)],fill=(225,232,238),outline=INK)
        d.ellipse([cx+18,cy-18,cx+42,cy-4],fill=BLUE)
        d.arc([x0+10,y1-44,x1-10,y1+6],0,180,fill=SKY,width=4)
    elif kind=='tunnel':
        d.pieslice([cx-58,y0+8,cx+58,y1+34],180,360,fill=(45,45,50))
        d.rectangle([cx-58,cy,cx+58,y1-14],fill=(45,45,50))
        for i in range(5): d.polygon([(cx-36+i*18,y1-16),(cx-26+i*18,y1-48-(i%3)*10),(cx-16+i*18,y1-16)],fill=(245,120,40) if i%2 else GOLD)
    elif kind=='mine':
        d.polygon([(x0+8,y1-16),(cx-20,y0+18),(cx+34,y1-16)],fill=(120,92,66))
        d.polygon([(cx-6,y1-16),(cx+44,y0+30),(x1-8,y1-16)],fill=(96,74,54))
        d.rectangle([cx-16,cy+8,cx+16,y1-16],fill=(30,26,22)); d.ellipse([x0+16,y0+12,x0+34,y0+30],fill=GOLD)
    elif kind=='coin':
        d.ellipse([cx-34,y0+10,cx+34,y0+78],fill=GOLD,outline=(170,120,20),width=4)
        text(cx-11,y0+24,'B',SB(38),(120,80,10))
        pts=[(x0+10,y1-26),(cx-30,y1-34),(cx,y1-20),(x1-12,y1-44)]
        d.line(pts,fill=RED,width=4)
    elif kind=='power':
        for px in (x0+34,x1-34):
            d.line([px,y0+16,px-18,y1-16],fill=INK,width=4); d.line([px,y0+16,px+18,y1-16],fill=INK,width=4)
            d.line([px-22,y0+24,px+22,y0+24],fill=INK,width=4)
        d.arc([x0+12,y0+18,x1-12,y0+62],10,170,fill=INK,width=3)
        d.polygon([(cx+4,cy-6),(cx-12,cy+24),(cx+2,cy+24),(cx-6,y1-12),(cx+18,cy+14),(cx+4,cy+14)],fill=GOLD)
    elif kind=='forum':
        rr([cx-58,cy+2,cx+58,y1-16],6,(30,70,100))
        for i in range(3):
            px=cx-34+i*34; d.ellipse([px-10,cy-24,px+10,cy-4],fill=(235,200,170)); d.pieslice([px-16,cy-6,px+16,cy+26],180,360,fill=[RED,TEAL,BLUE][i])
            d.line([px,cy+18,px+12,cy-2],fill=INK,width=3); d.ellipse([px+8,cy-8,px+18,cy+2],fill=INK)
    elif kind=='tanker':
        d.polygon([(x0+12,cy+18),(x1-14,cy+18),(x1-34,y1-20),(x0+32,y1-20)],fill=(60,70,84))
        d.rectangle([x0+30,cy-2,x1-44,cy+18],fill=(150,60,50)); d.rectangle([x1-58,cy-26,x1-34,cy+18],fill=CREAM)
        for i in range(3): d.polygon([(cx-30+i*26,cy-4),(cx-18+i*26,cy-36-(i%2)*12),(cx-6+i*26,cy-4)],fill=(245,120,40) if i%2 else GOLD)
    elif kind=='atom':
        d.ellipse([cx-9,cy-9,cx+9,cy+9],fill=GOLD,outline=INK,width=2)
        for a in (0,60,120):
            r=36; dx=r*math.cos(math.radians(a)); dy=r*0.45*math.sin(math.radians(a))
            d.ellipse([cx-r,cy-r*0.45,cx+r,cy+r*0.45],outline=CREAM,width=3)
        d.ellipse([cx-4,cy-4,cx+4,cy+4],fill=RED)
    elif kind=='podium':
        rr([cx-34,cy+4,cx+34,y1-14],5,(90,58,38)); d.rectangle([cx-42,cy-4,cx+42,cy+8],fill=(120,80,48))
        d.ellipse([cx-13,y0+12,cx+13,y0+38],fill=(235,200,170)); d.pieslice([cx-20,y0+32,cx+20,y0+66],180,360,fill=DARK)
        d.line([cx+24,cy-2,cx+38,y0+28],fill=INK,width=3)
    else:
        d.ellipse([cx-30,cy-30,cx+30,cy+30],fill=GOLD)
heroes=[
 (1,'USA • JUSTICE','Fort Hood: firing squad set for 1pm CST','First US military execution since 1961, scheduled today. Hasan killed 13 in 2009. Not yet carried out at press time.','WHY: a 65-year first, on a clock','CONFIRMED',RED,'court'),
 (2,'GAMBIA • ELECTION','Gambia votes as Barrow seeks a third term','1.15M voters, seven candidates, ballots cast with marbles.','WHY: marbles, 1.15M voters, term 3','CONFIRMED',TEAL,'ballot'),
 (3,'UKRAINE • WAR','123 drones, 25 cruise missiles overnight','Russian barrage hits Kyiv and Kaniv; four killed. Kaniv dam strike is claimed, traffic reported closed.','WHY: scale + a dam in the claim','CONFIRMED',BLUE,'drones'),
]
y=192
for n,kick,head,body,why,status,col,kind in heroes:
    rr([12,y,652,y+146],8,CREAM,(196,180,145),1); d.rectangle([12,y,18,y+146],fill=col)
    scene([470,y+10,642,y+112],kind,n); num(486,y+26,n,col)
    text(30,y+9,kick,SB(11),col); text(30,y+27,head,SB(23),INK,lh=26,maxw=428,maxlines=2)
    text(30,y+82,body,S(13),INK,lh=16,maxw=428,maxlines=3)
    pill(30,y+120,why,col); pill(470,y+120,status,INK)
    y+=154
# ---- map, top-right, pins match story numbers
rr([660,192,1012,402],8,(176,208,228),(120,150,175),1)
text(672,198,'WORLD MAP — PIN = STORY NUMBER',SB(12),DARK)
# stylised continents
cont=[[(676,250),(716,232),(752,244),(748,276),(724,292),(706,316),(690,300),(676,282)],
[(724,322),(748,318),(758,344),(744,380),(730,392),(720,356)],
[(792,238),(824,230),(838,252),(826,272),(800,276),(788,258)],
[(798,282),(832,282),(846,316),(830,356),(812,366),(798,326)],
[(838,232),(920,224),(972,240),(958,278),(912,292),(884,276),(850,262)],
[(918,330),(962,324),(982,346),(956,366),(924,358)]]
for poly in cont: d.polygon(poly,fill=SAND,outline=(150,130,95))
pins={1:(706,272),2:(788,306),3:(836,244),4:(878,300),5:(864,284),6:(934,278),7:(902,288),8:(760,262),9:(850,258),10:(866,314),11:(890,316),12:(910,238),13:(724,258)}
for n,(px,py) in pins.items(): num(px,py,n,RED if n<=3 else TEAL,11)
text(672,382,'Pins are approximate. 8 = Bitcoin, global market.',S(10),DARK)
# ---- ALSO detail briefs 14-27 (right panel, dark for contrast)
rr([660,410,1012,654],8,DARK)
text(674,418,'ALSO / DETAIL BRIEFS  14–27',SB(15),GOLD)
also=[('14','Hezbollah: Qassem protest campaign','REPORTED'),('15','Artex hack claim; China denies','CLAIM'),
('16','Gambia: marble voting explained','CONFIRMED'),('17','Gambia: seven candidates in race','CONFIRMED'),
('18','Farasan pier hit, limited damage','REPORTED'),('19','Kaniv dam: strike claim, road closed','CLAIM'),
('20','Hormuz F-16 cause disputed','CLAIM'),('21','Reko Diq hostages incl. foreigners','REPORTED'),
('22','Reko Diq: 950+ people secured','REPORTED'),('23','Doha: Araghchi, US–Iran stalemate','REPORTED'),
('24','Sarov blast: radiation normal','REPORTED'),('25','Bitcoin: quantum / AI fear cited','REPORTED'),
('26','Ukraine: all-day power cuts','CONFIRMED'),('27','Waltz to White House press role','REPORTED')]
yy=442
for n,t,st in also:
    text(674,yy,n,MONO(11),GOLD); text(702,yy,t,S(11.5) if False else S(12),CREAM)
    text(1012-74,yy,st,SB(8),SKY); yy+=15
# ---- 10 pictured cards 4-13, two rows of five
cards=[
 (4,'SAUDI • AIR DEFENCE','Missile downed over Riyadh','Houthi missile intercepted, 3rd night.','REPORTED','shield'),
 (5,'HORMUZ • US AIR','US F-16 down off Oman','Pilot ejected, rescued by drone boat. Cause disputed.','CLAIM','jet'),
 (6,'CHINA • DISASTER','Fujian tunnel fire kills 26','Truck fire in tunnel; toll confirmed.','CONFIRMED','tunnel'),
 (7,'PAKISTAN • MINE','Reko Diq attack: 5 dead','~24–30 hostages; 950+ secured.','REPORTED','mine'),
 (8,'MARKETS • CRYPTO','Bitcoin below $50k','~$41–45k intraday range reported.','REPORTED','coin'),
 (9,'UKRAINE • GRID','All-day power cuts','Grid strikes force nationwide cuts.','CONFIRMED','power'),
 (10,'QATAR • DIPLOMACY','Doha Forum opens','Iran–US stalemate in focus.','REPORTED','forum'),
 (11,'UAE • SHIPPING','Tankers hit off Fujairah','Fire reported near Hormuz route.','REPORTED','tanker'),
 (12,'RUSSIA • BLAST','Sarov explosion: 5 dead','Radiation reported normal.','REPORTED','atom'),
 (13,'USA • WHITE HOUSE','Waltz named press secretary','New face for the briefing room.','REPORTED','podium'),
]
for i,(n,kick,head,body,status,kind) in enumerate(cards):
    cx0=12+(i%5)*202; cy0=662+(i//5)*152
    rr([cx0,cy0,cx0+196,cy0+144],7,CREAM,(196,180,145),1)
    scene([cx0+6,cy0+6,cx0+190,cy0+58],kind,n+3); num(cx0+22,cy0+22,n,TEAL,12)
    text(cx0+8,cy0+62,kick,SB(9),RED)
    yy=text(cx0+8,cy0+75,head,SB(15),INK,lh=17,maxw=180,maxlines=2)
    text(cx0+8,max(yy,cy0+108),body,S(11),MUT,lh=13,maxw=180,maxlines=2)
    pw=d.textlength(status,font=SB(10))+14; pill(cx0+190-pw,cy0+36,status,INK)
# footer: DATE CHECK two lines + legend
d.rectangle([0,972,W,H],fill=DARK); d.rectangle([0,972,W,976],fill=GOLD)
text(16,980,'DATE CHECK: 28 Bolton 6 months (4 Dec)  •  29 US jobs -6,000 Nov (4 Dec)  •  30 Tunisia 23 dead (4 Dec) — not 5 Dec leads.',SB(12),CREAM)
text(16,1000,'Legend: CONFIRMED = verified  •  REPORTED = wire/agency reports  •  CLAIM = disputed, not proven.  Sources: wire + aggregator cross-check, 5 Dec 2026.',S(11),SKY)
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'entry.png')
img.save(out); print(out,img.size)
