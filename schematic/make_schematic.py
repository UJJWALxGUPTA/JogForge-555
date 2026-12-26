#!/usr/bin/env python3
"""Generate JogForge-555 schematic PNG/PDF/SVG from Ujjwal's handwritten diagram."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch,Circle,Polygon
import math,os
BASE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(BASE,'jogforge-555-schematic')
INK='#111827';BLUE='#0757b8';RED='#b42318';GREY='#5b6774'
fig,ax=plt.subplots(figsize=(32,21.3),dpi=130);fig.subplots_adjust(left=.004,right=.996,top=.996,bottom=.004)
ax.set_xlim(0,2400);ax.set_ylim(1600,0);ax.set_aspect('equal');ax.axis('off');fig.patch.set_facecolor('white')
def line(pts,color=INK,lw=2.8):ax.plot([p[0] for p in pts],[p[1] for p in pts],color=color,lw=lw,solid_capstyle='round',solid_joinstyle='round',zorder=2)
def text(x,y,s,size=22,color=INK,weight='normal',ha='left'):ax.text(x,y,s,fontsize=size,color=color,fontweight=weight,ha=ha,va='center',zorder=9,family='DejaVu Sans')
def dot(x,y,r=6,color=INK):ax.add_patch(Circle((x,y),r,facecolor=color,edgecolor=color,zorder=8))
def ground(x,y):
 line([(x,y),(x,y+16)])
 for i,w in enumerate((36,26,15)):line([(x-w/2,y+16+i*9),(x+w/2,y+16+i*9)],lw=2.8)
 text(x+26,y+24,'GND',17,GREY)
def plus12(x,y):
 line([(x,y),(x,y-28)],RED);line([(x-20,y-28),(x+20,y-28)],RED,3.2);text(x,y-54,'+12V',20,RED,'bold','center')
def resistor_h(x1,x2,y,label):
 line([(x1,y),(x1+14,y)]);line([(x2-14,y),(x2,y)]);pts=[]
 for i in range(7):
  xx=x1+14+(x2-x1-28)*i/6;pts.append((xx,y if i in(0,6)else y+(14 if i%2 else-14)))
 line(pts);text((x1+x2)/2,y-34,label,20,INK,'normal','center')
def resistor_v(x,y1,y2,label):
 line([(x,y1),(x,y1+14)]);line([(x,y2-14),(x,y2)]);pts=[]
 for i in range(7):
  yy=y1+14+(y2-y1-28)*i/6;pts.append((x if i in(0,6)else x+(14 if i%2 else-14),yy))
 line(pts);text(x+24,(y1+y2)/2,label,19)
def cap_v(x,y1,y2,label):
 line([(x,y1),(x,(y1+y2)/2-8)]);line([(x-24,(y1+y2)/2-8),(x+24,(y1+y2)/2-8)],lw=3.2);line([(x-24,(y1+y2)/2+8),(x+24,(y1+y2)/2+8)],lw=3.2);line([(x,(y1+y2)/2+8),(x,y2)]);text(x+32,(y1+y2)/2,label,19)
def diode(x,y,label):
 line([(x-65,y),(x-16,y)]);ax.add_patch(Polygon([(x-16,y-22),(x-16,y+22),(x+18,y)],closed=True,facecolor='white',edgecolor=INK,lw=2.8,zorder=5));line([(x+18,y-22),(x+18,y+22)],lw=3.2);line([(x+18,y),(x+75,y)]);text(x,y-42,label,19,GREY,'normal','center')
def transistor(cx,cy,label,sub=''):
 bx=cx-28;line([(cx-78,cy),(bx,cy)]);line([(bx,cy-40),(bx,cy+40)],lw=4.2)
 line([(bx,cy-26),(cx+28,cy-58)]);line([(cx+28,cy-58),(cx+28,cy-104)])
 line([(bx,cy+26),(cx+28,cy+58)]);line([(cx+28,cy+58),(cx+28,cy+104)])
 ang=math.atan2(32,56);tip=(cx+22,cy+54)
 for da in(2.65,-2.65):line([tip,(tip[0]+20*math.cos(ang+da),tip[1]+20*math.sin(ang+da))])
 text(bx-12,cy-48,'B',16,GREY,'normal','right');text(cx+42,cy-78,'C',16,GREY);text(cx+42,cy+82,'E',16,GREY)
 text(cx+2,cy,label,24,BLUE,'bold','center')
 if sub:text(cx+2,cy+142,sub,18,GREY,'normal','center')
 return(cx-78,cy),(cx+28,cy-104),(cx+28,cy+104)

text(1200,48,'JogForge-555 — final schematic as built',40,INK,'bold','center')
text(1200,94,'Discrete transistor/diode jog logic • NE555 pulses • DM542 driver • 12V logic',24,GREY,'normal','center')
ax.add_patch(FancyBboxPatch((30,130),2340,1180,boxstyle='round,pad=0,rounding_size=22',facecolor='#f4f7fb',edgecolor='#9fb3c8',lw=2,zorder=0))
# Channels: B top y300, F bottom y630
for sensor,btn,node,y,dlabel in [
 ('Backward sensor','B switch','B_NODE',300,'D_B'),
 ('Forward sensor A','F switch','F_NODE',630,'D_F')]:
 ax.add_patch(FancyBboxPatch((60,y-70),300,140,boxstyle='round,pad=0,rounding_size=14',facecolor='white',edgecolor=INK,lw=3,zorder=3))
 text(210,y-26,sensor,24,INK,'bold','center');text(210,y+16,'brown +12V • blue GND',19,GREY,'normal','center');text(210,y+50,'black output',19,GREY,'normal','center')
 line([(360,y),(450,y)]);text(405,y-34,'black',19,INK,'normal','center')
 text(560,y-66,btn,21,BLUE,'bold','center');dot(450,y,6);line([(450,y),(620,y-42)]);dot(650,y,6)
 line([(650,y),(720,y)]);resistor_h(720,900,y,'10k');line([(900,y),(1010,y)]);dot(1010,y,7,BLUE);text(1010,y-42,node,22,BLUE,'bold','center')
 line([(1010,y),(1090,y)]);diode(1155,y,dlabel);line([(1230,y),(1300,y)])
line([(1300,300),(1300,630)]);dot(1300,465,7,BLUE);text(1300,425,'RUN_OR',22,BLUE,'bold','center')
# DIR Q5 from B_NODE
text(1010,175,'Direction',24,BLUE,'bold','center')
line([(1010,300),(1010,250),(1240,250)]);resistor_h(1240,1372,250,'4.7k')
b,c,e=transistor(1450,250,'Q5','DIR');ground(e[0],e[1])
line([(1372,250),(1372,340)]);resistor_v(1372,340,450,'10k');ground(1372,450)
line([c,(1478,250),(1580,250)]);dot(1580,250,7,BLUE);text(1580,208,'DIR-',22,BLUE,'bold','center')
resistor_v(1580,150,250,'4.7k');plus12(1580,150)
# Cross inhibit Q1/Q2
text(850,825,'Mutual exclusion',24,BLUE,'bold','center')
# Q1 collector F_NODE, base from B_NODE
text(560,965,'base from B_NODE',20,BLUE,'bold','right');resistor_h(580,682,1010,'2.2k')
b,c,e=transistor(760,1010,'Q1');ground(e[0],e[1])
line([(682,1010),(682,1120)]);resistor_v(682,1120,1230,'15k');ground(682,1230)
line([c,(788,880)]);text(788,855,'collector to F_NODE',20,BLUE,'bold','center')
# Q2 collector B_NODE, base from F_NODE
text(990,940,'base from F_NODE',20,BLUE,'bold','center');resistor_h(940,1042,1010,'2.2k')
b,c,e=transistor(1120,1010,'Q2');ground(e[0],e[1])
line([(1042,1010),(1042,1120)]);resistor_v(1042,1120,1230,'15k');ground(1042,1230)
line([c,(1148,880)]);text(1148,855,'collector to B_NODE',20,BLUE,'bold','center')
# Q3/Q4 reset
text(1740,175,'Pulse enable / RESET logic',24,BLUE,'bold','center')
line([(1300,465),(1360,465)]);resistor_h(1360,1542,465,'10k')
b,c,e=transistor(1620,465,'Q3');ground(e[0],e[1])
line([(1542,465),(1542,575)]);resistor_v(1542,575,685,'15k');ground(1542,685)
line([c,(1648,355)]);dot(1648,355,7,BLUE);text(1648,318,'/RUN',21,BLUE,'bold','center')
resistor_v(1648,245,355,'4.7k');plus12(1648,245)
line([(1648,355),(1720,355),(1720,465)]);resistor_h(1720,1812,465,'10k')
b,c,e=transistor(1890,465,'Q4');ground(e[0],e[1])
line([(1812,465),(1812,575)]);resistor_v(1812,575,685,'15k');ground(1812,685)
line([c,(1918,355)]);dot(1918,355,7,BLUE);text(1918,318,'RESET',21,BLUE,'bold','center')
resistor_v(1918,245,355,'4.7k');plus12(1918,245)
# NE555
ax.add_patch(FancyBboxPatch((2070,235),270,390,boxstyle='round,pad=0,rounding_size=14',facecolor='white',edgecolor=INK,lw=3,zorder=3))
text(2205,285,'NE555',30,INK,'bold','center')
for yy,s in [(315,'8 VCC +12V'),(375,'4 RESET'),(435,'2 TRIG'),(495,'6 THRES'),(555,'3 OUT → PUL+'),(600,'1 GND')]:text(2100,yy,s,20)
text(2205,650,'7 DISCH = no connect',19,GREY,'normal','center')
line([(2070,315),(2010,315),(2010,273)]);dot(2010,315,6,RED)
line([(1918,355),(2030,355),(2030,375),(2070,375)])
line([(2070,435),(2010,435),(2010,495),(2070,495)]);dot(2010,465,7,BLUE);text(2010,425,'TIMING',19,BLUE,'bold','center')
resistor_v(2010,300,465,'100k');plus12(2010,300)
line([(2010,465),(2010,700)]);resistor_v(2010,700,820,'');ground(2010,820);text(2010,880,'47k pot',19,INK,'normal','center')
text(1880,725,'wiper tied to one end',18,GREY,'normal','right')
line([(2010,465),(1960,465),(1960,700)]);cap_v(1960,700,820,'');ground(1960,820);text(1935,760,'10nF',19,INK,'normal','right')
text(2205,700,'5 CTRL → 100nF → GND',19,GREY,'normal','center')
text(2205,745,'+12V → 100nF + 10µF → GND',19,GREY,'normal','center')
# DM542 box
ax.add_patch(FancyBboxPatch((2070,800),270,390,boxstyle='round,pad=0,rounding_size=14',facecolor='white',edgecolor=INK,lw=3,zorder=3))
text(2205,850,'DM542',30,INK,'bold','center')
for yy,s in [(910,'PUL+  NE555 pin 3'),(970,'PUL−  GND'),(1030,'DIR+  +12V'),(1090,'DIR−  Q5 collector'),(1150,'ENA  no connect')]:text(2100,yy,s,19)
text(2205,1235,'Motor + supply separate',19,GREY,'normal','center')
text(1740,900,'DM542 wiring',24,BLUE,'bold','center')
text(1740,955,'PUL+ ← NE555 pin 3',21,INK,'normal','center')
text(1740,1010,'PUL− → GND',21,INK,'normal','center')
text(1740,1065,'DIR+ → +12V',21,INK,'normal','center')
text(1740,1120,'DIR− ← Q5 collector',21,INK,'normal','center')
# notes
ax.add_patch(FancyBboxPatch((30,1340),2340,225,boxstyle='round,pad=0,rounding_size=20',facecolor='#fff8e6',edgecolor='#d3a72c',lw=2,zorder=0))
text(70,1382,'Bench checks',27,BLUE,'bold')
text(70,1432,'•  Sensor black: about 12.5V clear, 0.7V metal detected. Hold F clear: F_NODE ≈2.6V, RUN_OR ≈1.9V, RESET ≈12V.',22)
text(70,1482,'•  B pressed: DIR- LOW. F pressed: DIR- HIGH. Both buttons or limit detected: RESET LOW, no pulses.',22)
text(70,1532,'•  Common GND: sensor blue wires, transistor emitters, NE555 pin 1 and DM542 PUL-.',22)
for ext in('png','pdf','svg'):fig.savefig(f'{OUT}.{ext}',facecolor='white')
print('saved',OUT)
