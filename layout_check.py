# Handheld scope layout v10, mm. x right, y up, z toward the user. Case outer 110 x 67 x 24.
# Case is two pieces: SHELL (front and middle) and COVER (back), joined at z = 2 by four M2.5 x 6 screws under the feet.
# The screen is a bare GMT035-03 (T350C9-C40-03-V2) panel. Its numbers come from datasheet/GMT035-03.pdf, page 5; some other sizes are estimates.
# Its 40-pin ribbon folds behind the panel, passes through a slot in the main board and plugs into a socket on the back.
import math
from collections import deque
from itertools import combinations

CW, CH, CT = 110, 67, 24                            # case
NX, NY = 90, 38.6                                   # knob notch: left edge and floor
LX, LY = 2.7, 3.3                                   # corner of the screen, ribbon side on the left
LW, LH, LD = 84.92, 55.42, 2.8                      # screen; the datasheet says 2.45 thick, a ruler on the real one said 2.7 to 2.8
AA = (LX+7.85, LY+3.23, LX+81.29, LY+52.19)         # active area
W = (AA[0]-.4, AA[1]-.4, AA[2]+.4, AA[3]+.4)        # window in the case
LIP = 0.8                                           # case rim over the glass edge
LT = CT-LIP; LB = LT-LD                             # front and back of the screen
Q = (LX-.6, LY-.3, LX+LW+.3, LY+LH+.3)              # pocket for the screen; the ribbon fold sticks out 0.5 mm on the left
FPC = (LY+LH-17.59-20.5, LY+LH-17.59)               # ribbon, pin 40 at the bottom and pin 1 at the top
EY = 51.9; KR = 12.5; KZ = 12                       # encoder shaft height, knob radius, shaft depth
SW = 44.5                                           # power switch centre
SZ = 15.3                                           # centre line of the slider and the USB ports
DATA, BOOT, UART = 32, 23.5, 15                     # centres on the left side
LED = (78.3, 61.45)                                 # charging light, on the centre line of the strip above the screen
SCREWS = {'bl': (5.3, 5.3), 'br': (CW-5.3, 5.3), 'tl': (5.3, CH-5.3), 'tr': (84.7, 62.2)}
BNC = {'ch1': 16, 'ch2': 39, 'gen': 62}
KEYX, KEYY = (92.6, 101.8), (11.3, 21.5, 31.7)      # key caps; the switches of the right column sit 0.6 mm further left to stay on the board
SD = 20.5                                           # microSD centre

def cyl(c, r, z0, z1): return (c[0]-r, c[1]-r, z0, c[0]+r, c[1]+r, z1)

F = CT-2                                            # inside of the front wall
SHELL = {
 'front_top': (0, Q[3], F, NX, CH, CT), 'front_bottom': (0, 0, F, NX, Q[1], CT),
 'front_left': (0, Q[1], F, Q[0], Q[3], CT), 'front_mid': (Q[2], Q[1], F, NX, Q[3], CT),
 'lip_top': (Q[0], W[3], LT, Q[2], Q[3], CT), 'lip_bottom': (Q[0], Q[1], LT, Q[2], W[1], CT),
 'lip_left': (Q[0], W[1], LT, W[0], W[3], CT), 'lip_right': (W[2], W[1], LT, Q[2], W[3], CT),
 'front_keys': (NX, 0, F, CW, NY, CT),
 'bottom_wall': (0, 0, 2, CW, 2, F), 'right_wall': (CW-2, 0, 2, CW, NY, F), 'notch_floor': (NX, NY-2, 2, CW-2, NY, F),
 'sd_pad': (CW-4, SD-10, 11.4, CW-2, SD+10, F),      # thicker wall behind the 2 mm deep finger recess at the microSD slot
 # walls with slots that are open toward the back, so the board drops straight in
 'left_wall_low': (0, 0, 2, 2, SW-5.05, F), 'left_wall_high': (0, SW+5.05, 2, 2, CH, F),       # closed window for the slider
 'left_wall_back': (0, SW-5.05, 2, 2, SW+5.05, SZ-1.9), 'left_wall_front': (0, SW-5.05, SZ+1.9, 2, SW+5.05, F),
 'notch_wall_low': (NX-1.8, NY-2, 2, NX, EY-3.8, F), 'notch_wall_high': (NX-1.8, EY+3.8, 2, NX, CH, F), 'notch_wall_front': (NX-1.8, EY-3.8, KZ+4.05, NX, EY+3.8, F),
 'top_wall_front': (0, CH-2, 16.05, NX, CH, F),
 'standoff_1': cyl((97.2, 16.4), 2, 18.5, F), 'standoff_2': cyl((97.2, 26.6), 2, 18.5, F),
}
edges = [0]+[v for x in BNC.values() for v in (x-6.4, x+6.4)]+[NX]
for i in range(4): SHELL[f'top_wall_{i+1}'] = (edges[2*i], CH-2, 2, edges[2*i+1], CH, F)
for n, c in SCREWS.items(): SHELL['boss_'+n] = cyl(c, 2.9, 3.4, 13)

LCD = {'lcd': (LX, LY, LB, LX+LW, LY+LH, LT)}
SLOT = (28.5, FPC[0]-1, 34, FPC[1]+1)               # opening in the main board for the ribbon
RIBBON = {                                          # 0.3 mm thick, contacts face the back once it is folded
 'fpc_fold': (LX-.5, LY+5.7, LB-.35, LX, LY+47, LT-.7), 'fpc_wide': (LX, LY+5.7, LB-.5, LX+11.4, LY+47, LB), 'fpc_long': (LX+11.4, FPC[0], LB-.4, 29.6, FPC[1], LB),
 'fpc_step1': (29.6, FPC[0], 18.6, 30.6, FPC[1], LB), 'fpc_step2': (30.6, FPC[0], 16.5, 31.8, FPC[1], 18.7), 'fpc_step3': (31.8, FPC[0], 15.7, 33.2, FPC[1], 16.6),
 'fpc_end': (33.2, FPC[0], 15.7, 39.6, FPC[1], 16)}
SOCKET = (39.6, (FPC[0]+FPC[1])/2-13.3, 14.9, 45.6, (FPC[0]+FPC[1])/2+13.3, 16.9)   # 40 pins, 0.5 mm pitch, 2 mm high

BOARD = {
 'pcb_main_left': (9, 4, 16.9, SLOT[0], 64, 18.5), 'pcb_slot_low': (SLOT[0], 4, 16.9, SLOT[2], SLOT[1], 18.5), 'pcb_slot_high': (SLOT[0], SLOT[3], 16.9, SLOT[2], 64, 18.5), 'pcb_main': (SLOT[2], 4, 16.9, 75.4, 64, 18.5),
 'pcb_left': (5, 9, 16.9, 9, 58, 18.5), 'pcb_edge_low': (4, 9, 16.9, 5, SW-2.8, 18.5), 'pcb_edge_high': (4, SW+2.8, 16.9, 5, 58, 18.5),
 'pcb_tab': (75.4, 36.2, 16.9, 77.9, 43.4, 18.5), 'pcb_right': (75.4, 8.6, 16.9, 104, 36.2, 18.5), 'pcb_low': (75.4, 4, 16.9, 101.4, 8.6, 18.5),
 'pcb_tongue': (75.4, 61, 16.9, 80.4, 64, 18.5), 'encoder_board': (77.9, EY-14.9, KZ-7.5, 79.5, EY+8.7, 18.5), 'encoder_pins': (75.9, EY-8.25, KZ-5, 77.9, EY+8.25, 16.8),
 'encoder_body': (79.5, EY-7, KZ-6, 87, EY+7, KZ+6), 'encoder_shaft': (87, EY-3.5, KZ-3.5, 99.5, EY+3.5, KZ+3.5),
 'usb_data': (2.5, DATA-4.6, 13.7, 10.5, DATA+4.6, 16.9), 'usb_uart': (2.5, UART-4.6, 13.7, 10.5, UART+4.6, 16.9), 'boot_button': (3, BOOT-2.3, 13.4, 6.9, BOOT+2.3, 16.9),
 'micro_sd': (90, SD-7.5, 14.9, 105, SD+7.5, 16.9), 'fpc_socket': SOCKET,
 'mcu': (50, 27, 15.7, 60, 37, 16.9), 'adc1': (64, 33, 15.9, 69, 38, 16.9), 'adc2': (64, 25, 15.9, 69, 30, 16.9),
 'power_switch': (4.45, SW-4.2, 15.5, 7.3, SW+4.2, 16.9), 'power_switch_pins': (7.3, SW-2.55, 16.5, 8.9, SW+2.55, 16.9),   # MSK12C02 datasheet
 'charge_led': (LED[0]-.8, LED[1]-.15, 18.5, LED[0]+.8, LED[1]+1.35, 19.1),
}
for n, x in BNC.items():
    BOARD['bnc_'+n] = (x-6.8, CH-18, 2.4, x+6.8, CH-2, 16.9)
    BOARD['bnc_neck_'+n] = (x-6.2, CH-2, 3.45, x+6.2, CH, 15.85)
for r, cy in enumerate(KEYY):
    for c, cx in enumerate((KEYX[0], KEYX[1]-.6)): BOARD[f'key{r}{c}'] = (cx-2.25, cy-2.25, 18.5, cx+2.25, cy+2.25, 22)

COVER = {
 'plate_left': (0, 0, 0, NX, CH, 2), 'plate_right': (NX, 0, 0, CW, NY, 2),
 'rim_left': (2.2, 10, 2, 3.4, 57, 3.4), 'rim_bottom': (10, 2.2, 2, 100, 3.4, 3.4), 'rim_right': (CW-3.4, 10, 2, CW-2.2, 35, 3.4),
 'tongue_knob': (NX-1.8, EY-3.6, 2, NX, EY+3.6, KZ-3.8),
 'post_1': cyl((27.5, 51.5), 2, 2, 16.9), 'post_2': cyl((50.5, 51.5), 2, 2, 16.9), 'post_3': cyl((82, 20.5), 2, 2, 16.9), 'post_4': cyl((6.4, 54.5), 1.7, 2, 16.9),
}
for n, x in BNC.items(): COVER['tongue_'+n] = (x-6.25, CH-2, 2, x+6.25, CH, 3.4)   # rises beside the round neck, box covers its lowest point
for n, c in SCREWS.items(): COVER['seat_'+n] = cyl(c, 2.6, 2, 3.4)

BATTERY = {'battery': (9.4, 5, 2.5, 69.4, 45, 8.5)}
KNOB = {'knob': (NX+2, EY-KR, KZ-KR, NX+17, EY+KR, KZ+KR)}
FEET = {'foot_'+n: cyl(c, 3.5, -1, 0.5) for n, c in SCREWS.items()}          # each foot sits in a 7.4 x 0.5 mm recess
SCREW = {'screw_'+n: cyl(c, 1.25, 3.4, 8) for n, c in SCREWS.items()}          # the part below the cover

LIGHT = {'light_guide': (LED[0]-2.5, LED[1]-.8, 19.6, LED[0]+2.5, LED[1]+.8, CT+.1), 'light_guide_rim': (LED[0]-3, LED[1]-1.35, 19.6, LED[0]+3, LED[1]+1.35, F)}
PLUG = {f'usb_plug_{n}': (-20, y-6.2, SZ-3.25, -.4, y+6.2, SZ+3.25) for n, y in (('data', DATA), ('uart', UART))}
def slider(t):                                       # printed slider, t = -0.8 off, +0.8 on; the lever of the switch sits between the prongs
    y = SW+t
    return {'slider_cap': (-.6, y-4, SZ-1.7, 2.15, y+4, SZ+1.7), 'slider_flange': (2.15, y-6.25, SZ-2.8, 2.85, y+6.25, SZ+2.8),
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
    '| board drops in, blocked by:', sweep({**BOARD, **lever(t)}, {**SHELL, **LCD, **LIGHT, **slider(t), **{k: v for k, v in RIBBON.items() if k in ('fpc_fold', 'fpc_wide', 'fpc_long')}}) or 'nothing')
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

for g, n, h, m in [(LCD,'lcd',SHELL,'bottom_wall'),(RIBBON,'fpc_fold',SHELL,'left_wall_low'),(RIBBON,'fpc_long',BOARD,'pcb_main_left'),(RIBBON,'fpc_step2',BOARD,'pcb_slot_low'),(RIBBON,'fpc_step1',BOARD,'pcb_main_left'),(RIBBON,'fpc_step3',BOARD,'pcb_main'),(BATTERY,'battery',BOARD,'fpc_socket'),(BOARD,'fpc_socket',BOARD,'mcu'),(BOARD,'fpc_socket',BOARD,'bnc_ch2'),(BOARD,'micro_sd',SHELL,'sd_pad'),(BOARD,'micro_sd',COVER,'post_3'),(LCD,'lcd',SHELL,'boss_tr'),(LCD,'lcd',SHELL,'notch_wall_low'),(BOARD,'power_switch',BOARD,'bnc_ch1'),(BOARD,'power_switch_pins',BOARD,'bnc_ch1'),(BOARD,'power_switch',BOARD,'usb_data'),(LIGHT,'light_guide_rim',LCD,'lcd'),(BOARD,'charge_led',LIGHT,'light_guide_rim'),(BOARD,'pcb_tongue',BOARD,'encoder_board'),(slider(-.8),'slider_flange',BOARD,'usb_data'),(slider(-.8),'slider_cap',PLUG,'usb_plug_data'),
                   (BOARD,'encoder_body',SHELL,'boss_tr'),(BOARD,'bnc_ch1',SHELL,'boss_tl'),(BATTERY,'battery',SHELL,'boss_bl'),(BOARD,'key01',SHELL,'boss_br'),
                   (BOARD,'pcb_low',SHELL,'boss_br'),(BOARD,'pcb_right',SHELL,'boss_br'),(KNOB,'knob',SHELL,'notch_floor'),(KNOB,'knob',SHELL,'notch_wall_low'),(BATTERY,'battery',COVER,'post_1')]:
    print(f'gap {n} / {m}: {gap(g[n], h[m])}')
k = KNOB['knob']; q = (k[0]-1.5, k[1], k[2], k[3]-1.5, k[4], k[5])
print('knob pressed 1.5 mm hits:', [n for g in (SHELL, COVER) for n, b in g.items() if touch(q, b)] or 'nothing', '| sunk below top', round(CH-k[4], 2), 'and right side', CW-k[3], '| past front', round(k[5]-CT, 2), 'and back', round(-k[2], 2))
print('M2.5 x 6 button head screw: head z 0.5 to 2, tip z 8, thread in shell', round(8-3.4, 2), 'mm')
for n, c in SCREWS.items():                          # recess must stay on the flat part of the cover, 0.8 mm in from the edge
    tall = c[0] < NX; R = NX if c[1] > NY else CW; T = CH if tall else NY
    edge = min(c[0], c[1], R-c[0], T-c[1])
    dx, dy = 6-min(c[0], R-c[0]), 6-min(c[1], T-c[1])
    if n != 'tr' and dx > 0 and dy > 0: edge = min(edge, 6-math.hypot(dx, dy))   # rounded case corner
    print(f'foot recess {n}: {round(edge-3.7-.8, 2)} mm of flat cover left outside it')
print('main board', BOARD['pcb_right'][3]-BOARD['pcb_edge_low'][0], 'x', BOARD['pcb_main'][4]-BOARD['pcb_main'][1], '| slot for the ribbon', round(SLOT[2]-SLOT[0], 1), 'x', round(SLOT[3]-SLOT[1], 1), 'around ribbon y', [round(v, 2) for v in FPC])
print('window', [round(v, 2) for v in W], '| strip above the screen, centre', round((W[3]+CH)/2, 2), 'light and labels at', LED[1])
print('key caps: gap to the window', round(KEYX[0]-3.7-W[2], 2), 'and to the right edge', round(CW-KEYX[1]-3.7, 2))
# The ribbon ends 43.64 +-0.5 mm from the screen edge when folded flat. Follow its middle line down through the slot to the socket.
path = [(LX+11.4, LB-.2), (29.8, LB-.2), (32.6, 15.85), (45, 15.85)]
flat = LX+43.64-(LX+11.4); x = path[0][0]
for (x0, z0), (x1, z1) in zip(path, path[1:]):
    d = math.hypot(x1-x0, z1-z0)
    if flat <= d: x = x0+(x1-x0)*flat/d; break
    flat -= d
print('ribbon end reaches x =', round(x, 2), '+-0.5, so', round(x-SOCKET[0], 2), 'mm of it can go into the socket')
