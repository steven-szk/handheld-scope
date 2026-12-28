# Handheld scope layout v6, mm. x right, y up, z toward the user. Case outer 108 x 66 x 24.
# LCD numbers from the ER-TFT035IPS-6 datasheet drawing; other parts partly estimated.
from itertools import combinations
LX,LY=2.6,4.3                       # LCD module corner; ribbon side on the left
AA=(LX+83.0-2.5-73.44, LY+2.77, LX+83.0-2.5, LY+2.77+48.96)
W=(AA[0]-.4,AA[1]-.4,AA[2]+.4,AA[3]+.4)
LIP=0.8                              # case rim over the glass edge; the screen sits this far below the surface
LT=24-LIP; LB=LT-2.35
Q=(LX-.3,LY-.3,LX+83.3,LY+54.8)       # pocket for the LCD in the back of the front wall
P={
 'front_wall_top':(0,Q[3],22,88,66,24),'front_wall_bottom':(0,0,22,88,Q[1],24),
 'front_wall_left':(0,Q[1],22,Q[0],Q[3],24),'front_wall_mid':(Q[2],Q[1],22,88,Q[3],24),
 'lip_wall_top':(Q[0],W[3],LT,Q[2],Q[3],24),'lip_wall_bottom':(Q[0],Q[1],LT,Q[2],W[1],24),
 'lip_wall_left':(Q[0],W[1],LT,W[0],W[3],24),'lip_wall_right':(W[2],W[1],LT,Q[2],W[3],24),
 'front_wall_keys':(88,0,22,108,38,24),
 'back_wall_left':(0,0,0,88,66,2),'back_wall_right':(88,0,0,108,38,2),
 'left_wall':(0,0,2,2,66,22),'right_wall':(106,0,2,108,38,22),
 'top_wall':(0,64,2,88,66,22),'bottom_wall':(0,0,2,108,2,22),
 'notch_wall_x':(86.2,36,2,88,64,22),'notch_wall_y':(88,36,2,106,38,22),
 'lcd':(LX,LY,LB,LX+83.0,LY+54.5,LT),
 'pcb_left':(4,3,16.9,73.4,63,18.5),'pcb_right':(73.4,3,16.9,104,35.5,18.5),'pcb_tab':(73.4,35.5,16.9,75.9,43,18.5),
 'encoder_board':(75.9,36,4.5,77.5,61,18.5),'encoder_pins':(73.9,43.75,7,75.9,60.25,17.6),'encoder_body':(77.5,45,6,85,59,18),
 'knob':(90,39.5,-0.5,105,64.5,24.5),
 'battery':(5,5,2.5,65,45,8.5),
 'bnc_ch1':(9.2,48,2.4,22.8,64,16.9),'bnc_ch2':(31.2,48,2.4,44.8,64,16.9),'bnc_gen':(53.2,48,2.4,66.8,64,16.9),
 'usb_data':(2.5,27.4,13.7,10.5,36.6,16.9),'usb_uart':(2.5,10.4,13.7,10.5,19.6,16.9),'boot_button':(3,21.2,13.4,6.9,25.8,16.9),
 'micro_sd':(90,12.5,14.9,105,27.5,16.9),
 'fpc_connector':(26,16.3,14.9,31.4,46.8,16.9),'fpc_tail':(3.6,18.8,18.9,24,44.3,19.3),
 'mcu':(36,28,15.7,46,38,16.9),'adc1':(50,30,15.9,55,35,16.9),'adc2':(50,22,15.9,55,27,16.9),
}
for r,cy in enumerate((10,20.5,31)):
    for c,cx in enumerate((91.4,101)): P[f'key{r}{c}_switch']=(cx-2.25,cy-2.25,18.5,cx+2.25,cy+2.25,22)
eps=1e-6
OPEN={frozenset(p) for p in [('top_wall','bnc_ch1'),('top_wall','bnc_ch2'),('top_wall','bnc_gen')]}
def ov(a,b): return [min(a[i+3],b[i+3])-max(a[i],b[i]) for i in range(3)]
def hits(P): return [(n,m,[round(v,2) for v in ov(a,b)]) for (n,a),(m,b) in combinations(P.items(),2) if all(v>eps for v in ov(a,b)) and frozenset((n,m)) not in OPEN and not ('wall' in n and 'wall' in m)]  # case walls are one solid
def gap(n,m): return round(max(-v for v in ov(P[n],P[m])),2)
print('parts',len(P),'overlaps:',hits(P) or 'none')
for n,m in [('lcd','notch_wall_x'),('lcd','left_wall'),('lcd','key00_switch'),('lcd','encoder_board'),('lcd','pcb_left'),('lcd','fpc_tail'),('fpc_tail','pcb_left'),('encoder_body','notch_wall_x'),('knob','notch_wall_x'),('knob','notch_wall_y'),('fpc_connector','battery'),('fpc_connector','bnc_ch2'),('fpc_connector','mcu'),('usb_data','left_wall'),('micro_sd','right_wall'),('bnc_gen','encoder_pins')]:
    print(f'gap {n} / {m}: {gap(n,m)}')
for t in (1.0,1.5):
    q=dict(P); k=P['knob']; q['knob']=(k[0]-t,)+k[1:]; q['knob']=(k[0]-t,k[1],k[2],k[3]-t,k[4],k[5])
    print(f'knob pressed {t} mm: gap to notch wall {round(k[0]-t-88,2)} mm, hits {hits(q) or "none"}')
print('knob sunk below right side',108-105,'mm, below top',66-64.5,'mm; shaft inside knob',77.5+20-90,'mm')
print('active area',[round(v,2) for v in AA],'centre',round((AA[0]+AA[2])/2,2),round((AA[1]+AA[3])/2,2),'window',[round(v,2) for v in W])
print('pcb size',104-4,'x',63-3)
print('screen below case surface',round(24-P['lcd'][5],2),'mm; room behind LCD for the ribbon fold',round(LB-18.5,2),'mm')
# Alternative: Waveshare 3.5inch Capacitive Touch LCD (glass 92.44 x 61.00, stack 10.31 incl. connector)
print('Waveshare variant, case about',round(108+(2+.5+92.44+.5+1.8)-88,1),'x',round(61+1+4,1),'x',round(18.5+.3+10.31+LIP,1))
