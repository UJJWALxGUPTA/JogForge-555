#!/usr/bin/env python3
"""Generate Falstad/CircuitJS text for JogForge-555 as built."""
import os
els=[]
def add(s): els.append(s); return len(els)-1
def w(x1,y1,x2,y2): return add(f"w {x1} {y1} {x2} {y2} 0")
def r(x1,y1,x2,y2,val): return add(f"r {x1} {y1} {x2} {y2} 0 {val}")
def c(x1,y1,x2,y2,val): return add(f"c {x1} {y1} {x2} {y2} 0 {val} 0")
def g(x,y): return add(f"g {x} {y} {x} {y+32} 0")
def rail(x,y,v=12): return add(f"R {x} {y} {x} {y-32} 0 0 40 {v} 0 0 0.5")
def sw(x1,y1,x2,y2,pos,mom,label): return add(f"s {x1} {y1} {x2} {y2} 4 {pos} {mom} {label}")
def diode(x1,y1,x2,y2): return add(f"d {x1} {y1} {x2} {y2} 0")
def npn(bx,by,x2,y2): return add(f"t {bx} {by} {x2} {y2} 0 1 -4.295 0.705 100")
def text(x,y,s,size=14): return add(f"x {x} {y} {x+16} {y} 4 {size} {s.replace(' ',chr(92)+'s')}")
def probe(x,y,x2,y2): return add(f"O {x} {y} {x2} {y2} 0")

text(64,32,"JogForge-555 - discrete stepper jog controller",20)
text(64,64,"LIM switches start closed = sensor clear, black 12.5V. Click open = metal, black 0.7V.",14)
text(64,96,"Click F/B momentary jog switches. DIR- low = backward, high = forward.",14)

def channel(y,lim_label,btn_label,node_label):
    rail(64,y,12.5)
    sw(64,y,128,y,1,"false",lim_label)
    r(128,y,128,y+64,100)
    add(f"R 128 {y+64} 128 {y+96} 0 0 40 0.7 0 0 0.5")
    text(96,y-16,"black",12)
    sw(128,y,192,y,0,"true",btn_label)
    r(192,y,320,y,10000)
    w(320,y,384,y); text(320,y-16,node_label,14)
    diode(384,y,448,y); w(448,y,512,y)

channel(160,"LIM_B_CLEAR","B","B_NODE")
channel(320,"LIM_F_CLEAR","F","F_NODE")
w(512,160,512,320); text(496,144,"RUN_OR",14)

# Q1: base from B_NODE, collector shunts F_NODE
w(320,160,320,240); r(208,240,352,240,2200); w(352,240,352,208)
r(352,240,352,304,15000); g(352,304)
npn(352,208,416,208); w(416,192,416,320); g(416,224)
text(304,192,"Q1_shunt_F",14)
# Q2: base from F_NODE, collector shunts B_NODE
w(320,320,320,432); r(208,432,352,432,2200); w(352,432,352,400)
r(352,432,352,496,15000); g(352,496)
npn(352,400,416,400); w(416,384,416,160); g(416,416)
text(304,384,"Q2_shunt_B",14)

# Q5 DIR from B_NODE; DIR opto modelled as 470R from +12V to DIR-
w(320,160,320,96); w(320,96,576,96); r(576,96,640,96,4700); w(640,96,640,112)
r(640,112,640,176,10000); g(640,176)
npn(640,112,704,112); g(704,128)
dir_load=r(704,16,704,96,470); rail(704,16,12)
text(608,80,"Q5_DIR",14); text(720,64,"DIR_opto_470R_sim_only",14)
text(720,96,"DIR-",14); probe(704,96,768,96)

# Q3/Q4 RESET logic, 12V pull-ups
w(512,192,576,192); r(576,192,640,192,10000)
r(640,192,640,256,15000); g(640,256)
npn(640,192,704,192); g(704,208)
r(704,80,704,176,4700); rail(704,80,12)
w(704,176,736,176); text(672,160,"/RUN",14)
r(736,176,800,176,10000); w(800,176,800,192); w(800,192,832,192)
r(832,192,832,256,15000); g(832,256)
npn(832,192,896,192); g(896,208)
r(896,80,896,176,4700); rail(896,80,12)
text(624,224,"Q3",14); text(816,224,"Q4",14)
w(896,176,912,176); w(912,176,912,80); w(912,80,1152,80); w(1152,80,1152,224)
text(912,64,"RESET",14); probe(928,80,928,48)

# NE555: dis1024,224 trig1024,288 thres1024,320 Vin1088,160 ctl1088,384 out1152,256 rst1152,224
add("165 1024 192 1040 192 2 0")
w(1088,160,1056,160); rail(1056,160,12)
rail(976,128,12); r(976,128,976,352,100000)
w(976,352,1024,352); w(1024,352,1024,288)
rb_idx=r(976,352,976,448,10000); g(976,448)
w(912,352,976,352); cap_idx=c(912,352,912,416,"1e-8"); g(912,416)
text(880,176,"RA_100k",14); text(880,304,"RB_47k_pot",14); text(848,384,"C_10nF",14)
text(928,224,"DISCH_NC",12)
w(1088,384,1104,384); c(1104,384,1104,448,"1e-7"); g(1104,448); text(1120,416,"100nF",12)

# PUL opto modelled as 470R load from NE555 OUT to GND (PUL+ / PUL-)
w(1152,256,1216,256); pul_load=r(1216,256,1216,352,470); g(1216,352)
text(1168,240,"PUL+",14); text(1232,304,"DM542_PUL_opto_470R_sim_only",14)
probe(1216,256,1280,256)

text(64,576,"F clear: F_NODE about 2.6V, RUN_OR about 1.9V, RESET about 12V, DIR- high.",14)
text(64,608,"B clear: DIR- low. Limit open or both buttons: RESET low, no pulses.",14)
text(64,640,"470R PUL/DIR loads are simulation only. Real DM542: PUL+ = NE555 pin 3, PUL- = GND, DIR+ = +12V.",14)

header="$ 1 0.000005 20 50 5 50"
scopes=[f"o {pul_load} 64 0 3 12 0.0125 0",
        f"o {dir_load} 64 0 3 12 0.0125 1",
        f"o {cap_idx} 64 0 3 12 0.0125 2"]
slider=f"38 {rb_idx} F0 0 100 47100 RB_pot_ohms 0"
out="\n".join([header]+els+scopes+[slider])+"\n"
path=os.path.join(os.path.dirname(os.path.abspath(__file__)),"jogforge-555-falstad.txt")
open(path,"w").write(out)
print("saved",path,"elements",len(els))
