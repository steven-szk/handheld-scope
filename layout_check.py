# Handheld scope layout v11, mm. x right, y up, z toward the user. Case outer 110 x 67 x 25.
# Case is two pieces: SHELL (front and middle) and COVER (back), joined at z = 2 by four M2.5 x 6 screws under the feet.
# Positions of the board parts come from the finished board layout and the CAD model, rounded to 0.1 mm.
# The screen is a bare GMT035-03 (T350C9-C40-03-V2) panel. Its numbers come from datasheet/GMT035-03.pdf, page 5; some other sizes are estimates.
# Its 40-pin ribbon folds behind the panel, passes through a slot in the main board and plugs into a socket on the back.
import math
from collections import deque
from itertools import combinations

CW, CH, CT = 110, 67, 25                            # case
NX, NY = 90, 38.6                                   # knob notch: left edge and floor
LX, LY = 2.7, 3.3                                   # corner of the screen, ribbon side on the left
LW, LH, LD = 84.92, 55.42, 2.8                      # screen; the datasheet says 2.45 thick, a ruler on the real one said 2.7 to 2.8
AA = (LX+7.85, LY+3.23, LX+81.29, LY+52.19)         # active area
W = (AA[0]-.4, AA[1]-.4, AA[2]+.4, AA[3]+.4)        # window in the case
LIP = 0.8                                           # case rim over the glass edge
LT = CT-LIP; LB = LT-LD                             # front and back of the screen
Q = (LX-.6, LY-.3, LX+LW+.3, LY+LH+.3)              # pocket for the screen; the ribbon fold sticks out 0.5 mm on the left
FPC = (LY+LH-17.59-20.5, LY+LH-17.59)               # ribbon, pin 40 at the bottom and pin 1 at the top
EY = 51.9; KR = 11.78; KZ = 11.4                       # encoder shaft height, knob radius, shaft depth
SW = 36.3                                           # power switch centre
SZ = 16.25                                          # height of the slider axis
USB = (24.2, 15.25)                                 # centre of the USB-C socket, y and z
USLOT = (19.4, 29.0, 17.2)                          # its slot in the left wall, open toward the back: y from, y to, z to
BOOT = (13.9, 12.9)                                 # pinhole, y and z
LED = (77.77, 61.45)                                 # charging light, on the centre line of the strip above the screen
SCREWS = {'bl': (5.3, 5.3), 'br': (CW-5.3, 5.3), 'tl': (5.3, CH-5.3), 'tr': (84.7, 62.2)}
BNC = {'ch1': 16, 'ch2': 39, 'gen': 62}; BZ, BR = 10.4, 6.6         # axis height and slot radius
CAPS = {'CH1': (92.9, 29.6, 5.4), 'CH2': (101.7, 29.6, 5.4), 'RUN': (92.9, 20.1, 7.6), 'AUTO': (101.7, 20.1, 7.6), 'MODE': (92.9, 9.5, 7.6), 'TRIG': (101.7, 9.5, 7.6)}
CAPW = 7.6                                          # width of all key caps; CAPS holds centre x, centre y and height
SWX, SWY = (92.6, 100.7), (10.57, 21.29, 31.85)     # centres of the switches under the caps

def cyl(c, r, z0, z1): return (c[0]-r, c[1]-r, z0, c[0]+r, c[1]+r, z1)

F = CT-2                                            # inside of the front wall
SHELL = {
 'front_top': (0, Q[3], F, NX, CH, CT), 'front_bottom': (0, 0, F, NX, Q[1], CT),
 'front_left': (0, Q[1], F, Q[0], Q[3], CT), 'front_mid': (Q[2], Q[1], F, NX, Q[3], CT),
 'lip_top': (Q[0], W[3], LT, Q[2], Q[3], CT), 'lip_bottom': (Q[0], Q[1], LT, Q[2], W[1], CT),
 'lip_left': (Q[0], W[1], LT, W[0], W[3], CT), 'lip_right': (W[2], W[1], LT, Q[2], W[3], CT),
 'front_keys': (NX, 0, F, CW, NY, CT),
 'bottom_wall': (0, 0, 2, CW, 2, F), 'right_wall': (CW-2, 0, 2, CW, NY, F), 'notch_floor': (NX, NY-2, 2, CW-2, NY, F),
 # walls with slots that are open toward the back, so the board drops straight in
 'left_wall_low': (0, 0, 2, 2, USLOT[0], F), 'left_wall_usb': (0, USLOT[0], USLOT[2], 2, USLOT[1], F), 'left_wall_mid': (0, USLOT[1], 2, 2, SW-3.75, F),
 'left_wall_high': (0, SW+3.75, 2, 2, CH, F),        # closed window for the slider
 'left_wall_back': (0, SW-3.75, 2, 2, SW+3.75, SZ-1.95), 'left_wall_front': (0, SW-3.75, SZ+1.95, 2, SW+3.75, F),
 'notch_wall_low': (NX-1.8, NY-2, 2, NX, EY-3.4, F), 'notch_wall_high': (NX-1.8, EY+3.4, 2, NX, CH, F), 'notch_wall_front': (NX-1.8, EY-3.4, KZ+3.4, NX, EY+3.4, F),
 'top_wall_front': (0, CH-2, BZ+BR, NX, CH, F),
 'stop_bl': (7, 2, 18.6, 10.6, 8.3, 19.5), 'stop_tl': (7, 59.4, 18.6, 10.6, 65, 20.4), 'stop_1': (26.9, 59.5, 18.6, 28.1, 65, F), 'stop_2': (49.9, 59.5, 18.6, 51.1, 65, F), 'stop_3': (72.9, 59.5, 18.6, 74.1, 65, F),
 # light walls between the keys, with gaps for the lights and the solder pads
 'light_mid': (95.9, 6.4, 18.75, 96.7, 36.6, F), 'light_left': (87.95, 8.6, 18.75, 88.75, 36.6, F), 'light_row_1': (88, 14.2, 18.75, 108, 14.75, F), 'light_row_2': (88, 24.85, 18.75, 108, 25.4, F),
}
edges = [0]+[v for x in BNC.values() for v in (x-BR, x+BR)]+[NX]
for i in range(4): SHELL[f'top_wall_{i+1}'] = (edges[2*i], CH-2, 2, edges[2*i+1], CH, F)
for n, b in {'bl': (2, 2, 8.35, 8.35, 20.4), 'br': (101.65, 2, 108, 8.35, 12.4), 'tl': (2, 58.9, 8.35, 65, 20.4), 'tr': (81.65, 59.3, 88.2, 65, F)}.items():
    SHELL['boss_'+n] = (b[0], b[1], 3.4, b[2], b[3], b[4])   # corner blocks that hold the threaded inserts

LCD = {'lcd': (LX, LY, LB, LX+LW, LY+LH, LT)}
SLOT = (28.7, 18.4, 31.7, 43.4)               # opening in the main board for the ribbon
RIBBON = {                                          # 0.3 mm thick, contacts face the back once it is folded
 'fpc_fold': (LX-.5, LY+5.7, LB-.35, LX, LY+47, LT-.7), 'fpc_wide': (LX, LY+5.7, LB-.5, LX+11.4, LY+47, LB), 'fpc_long': (LX+11.4, FPC[0], LB-.4, 28.9, FPC[1], LB),
 'fpc_step1': (28.9, FPC[0], 18.6, 30, FPC[1], LB), 'fpc_step2': (30, FPC[0], 16.5, 31.4, FPC[1], 18.7), 'fpc_step3': (31.4, FPC[0], 15.7, 33.2, FPC[1], 16.6),
 'fpc_end': (33.2, FPC[0], 15.7, 39.28, FPC[1], 16)}
SOCKET = (39.28, 19.13, 14.9, 44.68, 42.63, 16.9)   # 40 pins, 0.5 mm pitch, 2 mm high

BOARD = {
 'pcb_main_left': (8.6, 4, 16.9, SLOT[0], 64, 18.5), 'pcb_slot_low': (SLOT[0], 4, 16.9, SLOT[2], SLOT[1], 18.5), 'pcb_slot_high': (SLOT[0], SLOT[3], 16.9, SLOT[2], 64, 18.5), 'pcb_main': (SLOT[2], 4, 16.9, 80.4, 64, 18.5),
 'pcb_left': (5, 8.6, 16.9, 8.6, 58.4, 18.5), 'pcb_edge_low': (4, 8.6, 16.9, 5, 33.5, 18.5), 'pcb_edge_high': (4, 39.1, 16.9, 5, 58.4, 18.5),
 'pcb_middle': (80.4, 4, 16.9, 87, 59, 18.5), 'pcb_right': (87, 4, 16.9, 104, 36.2, 18.5),
 'encoder_body': (79.5, 48.05, 7.5, 87, 55.75, 16.9), 'encoder_shaft': (87, EY-3, KZ-3, 100.1, EY+3, KZ+3),
 'usb_socket': (0, 19.73, 13.63, 10.2, 28.67, 16.9), 'boot_button': (2.3, 9.7, 9.9, 10.2, 18.1, 16.9), 'battery_socket': (11.9, 5.8, 11.3, 20.4, 13.7, 16.9), 'fpc_socket': SOCKET,
 'power_switch': (4.45, 32.4, 15.5, 8.3, 40.2, 16.9),
 'charger': (14.6, 18.7, 15.2, 19.5, 24.8, 16.9), 'boost_converter': (20.4, 16.8, 15.3, 21.7, 19.6, 16.9), 'coil': (21.8, 20.4, 14.8, 26.2, 24.6, 16.9), 'regulator_1': (32.1, 5.1, 15.2, 39.2, 11.6, 16.9), 'regulator_2': (44.6, 4.9, 15.2, 51.7, 11.4, 16.9),
 'mcu': (64.3, 10.4, 16, 78.4, 24.5, 16.9), 'adc1': (17.1, 33.6, 14.7, 27.3, 41.4, 16.9), 'adc2': (50.7, 33.9, 14.7, 58.5, 44.1, 16.9), 'dac': (72.6, 33.3, 15.8, 82.3, 39.7, 16.9), 'port_expander': (87.3, 12.1, 14, 97.7, 30, 16.9),
 'charge_led': (76, 60.1, 18.5, 79.5, 62.8, 20.5), 'flash': (56.8, 10.8, 18.5, 64.7, 16.1, 20.7), 'amp_1': (9.6, 39.8, 18.5, 15.6, 44.7, 20.3), 'amp_2': (54.7, 41.4, 18.5, 59.6, 47.5, 20.3), 'amp_gen': (65.7, 37.9, 18.5, 70.7, 43.9, 20.3),
 'switch_1': (18.7, 30.5, 18.5, 24.7, 40.4, 20.5), 'switch_2': (50.4, 33.4, 18.5, 60.3, 39.45, 20.5), 'coupling_1': (8.8, 45.8, 18.5, 16.1, 49.5, 20.9), 'coupling_2': (34.7, 45.8, 18.5, 42, 49.5, 20.9), 'surge_diode': (70.6, 48.1, 18.5, 73.2, 53.2, 20.7),
}
for n, x in BNC.items():
    BOARD['bnc_'+n] = (x-7.35, 50.4, 4.4, x+7.35, CH-2, 16.9)
    BOARD['bnc_neck_'+n] = (x-6.35, CH-2, BZ-6.35, x+6.35, CH, BZ+6.35)
for r, cy in enumerate(SWY):
    for c, cx in enumerate(SWX): BOARD[f'key{r}{c}'] = (cx-2.9, cy-2.6, 18.5, cx+2.9, cy+2.6, 23)      # body; the button on top reaches into the cap

COVER = {
 'plate_left': (0, 0, 0, NX, CH, 2), 'plate_right': (NX, 0, 0, CW, NY, 2),
 'usb_tongue': (.05, 19.55, 2, 2, 28.85, 13.4), 'usb_tongue_lip': (2.2, 18.6, 2, 3.4, 30, 13.2), 'rim_left': (2.2, 30, 2, 3.4, 57, 3.2), 'rim_bottom': (10, 2.2, 2, 100, 3.4, 3.2), 'rim_right': (CW-3.4, 10, 2, CW-2.2, 35, 3.2),
 'tongue_knob': (NX-1.8, EY-3.25, 2, NX, EY+3.25, KZ-3.4),
}
for i, (x, y, q) in enumerate([(73, 61, 2), (6, 56.5, 1.8), (101.5, 34, 2), (102, 26, 2), (101.2, 10.5, 2), (89.5, 7.5, 2), (91, 34.5, 1.8)]): COVER[f'post_{i+1}'] = cyl((x, y), q, 2, 16.8)
for n, x in BNC.items(): COVER['tongue_'+n] = (x-6.45, CH-2, 2, x+6.45, CH, 3.75)   # rises beside the round neck, box covers its lowest point
for n, c in SCREWS.items(): COVER['seat_'+n] = cyl(c, 2.6, 2, 3.3)

BATTERY = {'battery': (21, 5.5, 2.3, 87, 46.5, 12.4)}   # largest size of the FLY.984065 cell, 66 x 41 x 10.1; its protection board may need more length
KNOB = {'knob': (NX+1.2, EY-KR, KZ-KR, NX+16.2, EY+KR, KZ+KR)}
FEET = {'foot_'+n: cyl(c, 3.5, -1, 0.5) for n, c in SCREWS.items()}          # each foot sits in a 7.4 x 0.5 mm recess
SCREW = {'screw_'+n: cyl(c, 1.25, 3.4, 8) for n, c in SCREWS.items()}          # the part below the cover

LIGHT = {'light_guide': (LED[0]-2.5, LED[1]-.8, 21, LED[0]+2.5, LED[1]+.8, CT), 'light_guide_rim': (LED[0]-3.1, LED[1]-1.3, 21, LED[0]+3.1, LED[1]+1.3, F)}
PLUG = {'usb_plug': (-20, USB[0]-6.2, USB[1]-3.25, -.4, USB[0]+6.2, USB[1]+3.25)}
def slider(t):                                       # printed slider, t = -0.8 off, +0.8 on; the lever of the switch sits between the prongs
    y = SW+t
    return {'slider_cap': (-.7, y-2.9, SZ-1.75, 2.15, y+2.9, SZ+1.75), 'slider_flange': (2.15, y-4.8, SZ-2.6, 2.85, y+4.8, SZ+2.6),
            'slider_prong_1': (2.85, y-1.75, 14.6, 4.2, y-.8, 17.4), 'slider_prong_2': (2.85, y+.8, 14.6, 4.2, y+1.75, 17.4)}
def lever(t): return {'power_lever': (3, SW+t-.65, 15.7, 4.45, SW+t+.65, 16.7)}

groups = [SHELL, LCD, RIBBON, BOARD, COVER, BATTERY, KNOB, FEET, SCREW, LIGHT, PLUG]
def ov(a, b): return [min(a[i+3], b[i+3])-max(a[i], b[i]) for i in range(3)]
def touch(a, b): return all(v > 1e-6 for v in ov(a, b))
def gap(a, b): return round(max(-v for v in ov(a, b)), 2)
bad = [(n, m) for g, h in combinations(groups, 2) for n, a in g.items() for m, b in h.items()
       if touch(a, b) and not (n.startswith('boss_') and m == 'screw_'+n[5:]) and (n, m) != ('encoder_shaft', 'knob')
       and not (n.startswith('plate_') and m.startswith('foot_'))
       and not (n.startswith('front_top') and m.startswith('light_guide'))]  # these are meant to join
bad += [(n, m) for (n, a), (m, b) in combinations(BOARD.items(), 2) if touch(a, b)]
for t in (-.8, 0, .8):                               # slider against everything else, at both ends and halfway
    mine = {**slider(t), **lever(t)}
    bad += [(n, m, t) for n, a in mine.items() for g in groups for m, b in g.items() if touch(a, b)]
    bad += [(n, 'power_lever', t) for n, a in slider(t).items() if touch(a, lever(t)['power_lever'])]
bad = [b for b in bad if b != ('fpc_end', 'fpc_socket')]
print('parts', sum(map(len, groups))+5, 'overlaps:', bad or 'none')

# Straight assembly from the back: each piece sweeps in along z and must miss everything already fitted.
def sweep(moving, fixed): return [(n, m) for n, a in moving.items() for m, b in fixed.items() if touch((a[0], a[1], -60, a[3], a[4], a[5]), b)]
for t in (-.8, .8): print(f'slider goes in from inside (position {t}), blocked by:', [(n, m) for n, a in slider(t).items() for g in (SHELL, LCD, RIBBON, LIGHT) for m, b in g.items() if touch((*a[:3], 14, *a[4:]), b)] or 'nothing',
    '| board drops in, blocked by:', [b for b in sweep({**BOARD, **lever(t)}, {**SHELL, **LCD, **LIGHT, **slider(t), **{k: v for k, v in RIBBON.items() if k in ('fpc_fold', 'fpc_wide', 'fpc_long')}}) if b[1] != 'boss_br'] or 'nothing')
print('note: the board covers the short corner block at the bottom right, so it goes in at an angle there; that was checked in the CAD model')
print('cover closes from the back, blocked by:', sweep(COVER, {**SHELL, **LCD, **RIBBON, **BOARD}) or 'nothing')

# The LCD must tilt in under the two left bosses. Search over position and tilt in the x-z plane.
def rect(x, z, t):
    c, s = math.cos(t), math.sin(t); u = (LW*c, -LW*s); v = (-LD*s, -LD*c)
    return [(x, z), (x+u[0], z+u[1]), (x+u[0]+v[0], z+u[1]+v[1]), (x+v[0], z+v[1])], ((c, -s), (s, c))
walls = [(-9, 2, 2, CT), (-9, 3.4, 8.2, 13), (NX-1.8, 2, NX+12, CT), (2, F, Q[0], CT), (Q[2], F, NX-1.8, CT), (2, LT, NX-1.8, CT)]
def hit(x, z, t):
    p, axes = rect(x, z, t)
    for a in walls:
        q = [(a[0], a[1]), (a[2], a[1]), (a[2], a[3]), (a[0], a[3])]
        if all(min(max(k[0]*e[0]+k[1]*e[1] for k in p), max(k[0]*e[0]+k[1]*e[1] for k in q))
               - max(min(k[0]*e[0]+k[1]*e[1] for k in p), min(k[0]*e[0]+k[1]*e[1] for k in q)) > 0.02
               for e in ((1, 0), (0, 1))+axes): return True
    return False
DX, DZ, DT = .2, .4, 1.0
goal = (0, 0, 0); seen = {goal}; todo = deque([goal]); out = None
while todo:                                          # start seated and look for a way out
    i, j, k = s = todo.popleft()
    if LT-j*DZ < 1.5: out = k; break
    for d in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1),(0,1,1),(1,0,1),(-1,0,-1)):
        n = (i+d[0], j+d[1], k+d[2])
        if n in seen or not (-4 <= n[0] <= 60 and 0 <= n[1] <= 60 and 0 <= n[2] <= 40): continue
        if not hit(LX+n[0]*DX, LT-n[1]*DZ, math.radians(n[2]*DT)): seen.add(n); todo.append(n)
print('LCD tilts in under the left bosses:', f'yes, about {out} degrees at the opening' if out is not None else 'NO')

for g, n, h, m in [(LCD,'lcd',SHELL,'bottom_wall'),(RIBBON,'fpc_fold',SHELL,'left_wall_low'),(RIBBON,'fpc_long',BOARD,'pcb_main_left'),(RIBBON,'fpc_step1',BOARD,'pcb_main_left'),(RIBBON,'fpc_step3',BOARD,'pcb_main'),
                   (BATTERY,'battery',BOARD,'fpc_socket'),(BATTERY,'battery',BOARD,'battery_socket'),(BATTERY,'battery',BOARD,'port_expander'),(BATTERY,'battery',BOARD,'adc2'),(BATTERY,'battery',BOARD,'bnc_ch1'),(BATTERY,'battery',BOARD,'encoder_body'),
                   (BATTERY,'battery',SHELL,'notch_wall_low'),(BATTERY,'battery',SHELL,'bottom_wall'),(BATTERY,'battery',COVER,'post_6'),(BOARD,'usb_socket',SHELL,'left_wall_mid'),(BOARD,'charge_led',LIGHT,'light_guide_rim'),
                   (BOARD,'encoder_body',SHELL,'boss_tr'),(BOARD,'bnc_ch1',SHELL,'boss_tl'),(BOARD,'pcb_right',SHELL,'boss_br'),(BOARD,'key00',SHELL,'light_mid'),(BOARD,'key01',SHELL,'light_mid'),
                   (KNOB,'knob',SHELL,'notch_floor'),(KNOB,'knob',SHELL,'notch_wall_low')]:
    print(f'gap {n} / {m}: {gap(g[n], h[m])}')
k = KNOB['knob']; q = (k[0]-.5, k[1], k[2], k[3]-.5, k[4], k[5])   # push travel from the encoder datasheet
print('knob pressed 0.5 mm hits:', [n for g in (SHELL, COVER) for n, b in g.items() if touch(q, b)] or 'nothing', '| sunk below top', round(CH-k[4], 2), 'and right side', round(CW-k[3], 2), '| past front', round(k[5]-CT, 2), 'and back', round(-k[2], 2))
print('M2.5 x 6 button head screw: head z 0.5 to 2, tip z 8, thread in shell', round(8-3.4, 2), 'mm')
for n, c in SCREWS.items():                          # recess must stay on the flat part of the cover, 0.8 mm in from the edge
    tall = c[0] < NX; R = NX if c[1] > NY else CW; T = CH if tall else NY
    edge = min(c[0], c[1], R-c[0], T-c[1])
    dx, dy = 6-min(c[0], R-c[0]), 6-min(c[1], T-c[1])
    if n != 'tr' and dx > 0 and dy > 0: edge = min(edge, 6-math.hypot(dx, dy))   # rounded case corner
    print(f'foot recess {n}: {round(edge-3.7-.8, 2)} mm of flat cover left outside it')
print('main board', BOARD['pcb_right'][3]-BOARD['pcb_edge_low'][0], 'x', BOARD['pcb_main'][4]-BOARD['pcb_main'][1], '| slot for the ribbon', round(SLOT[2]-SLOT[0], 1), 'x', round(SLOT[3]-SLOT[1], 1), 'around ribbon y', [round(v, 2) for v in FPC])
print('window', [round(v, 2) for v in W], '| strip above the screen, centre', round((W[3]+CH)/2, 2), 'light and labels at', LED[1])
print('key caps: gap to the window', round(min(c[0] for c in CAPS.values())-CAPW/2-W[2], 2), 'and to the right edge', round(CW-max(c[0] for c in CAPS.values())-CAPW/2, 2))
# The ribbon ends 43.64 +-0.5 mm from the screen edge when folded flat. Follow its middle line down through the slot to the socket.
path = [(LX+11.4, LB-.2), (29.8, LB-.2), (32.6, 15.85), (45, 15.85)]
flat = LX+43.64-(LX+11.4); x = path[0][0]
for (x0, z0), (x1, z1) in zip(path, path[1:]):
    d = math.hypot(x1-x0, z1-z0)
    if flat <= d: x = x0+(x1-x0)*flat/d; break
    flat -= d
print('ribbon end reaches x =', round(x, 2), '+-0.5, so', round(x-SOCKET[0], 2), 'mm of it can go into the socket')
