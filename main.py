# Caught Red-Pawed: a guilty dog beside a ruined Christmas dinner.
# Pure standard library rasteriser; deterministic byte-identical output.
import zlib, struct, math, os
W = H = 1024
CFG = dict(wall="f3dfba", wall2="e2c491", floor="8a5a33", floor2="6f4525",
           dog="c98d5e", dog_dark="7a4a28", cream="fff1d6", cx=385, tx=795,
           tree_x=118, trees=[118], look=1, hat=-1, caption="IT WAS THE CAT.",
           mode="speech", scale=1.0, rug="a63d40", cloth="fff8ea")
FONT = {
 "I":["11111","00100","00100","00100","00100","00100","11111"],
 "T":["11111","00100","00100","00100","00100","00100","00100"],
 "W":["10001","10001","10001","10101","10101","11011","10001"],
 "A":["01110","10001","10001","11111","10001","10001","10001"],
 "S":["01111","10000","10000","01110","00001","00001","11110"],
 "H":["10001","10001","10001","11111","10001","10001","10001"],
 "E":["11111","10000","10000","11110","10000","10000","11111"],
 "C":["01110","10001","10000","10000","10000","10001","01110"],
 "N":["10001","11001","10101","10011","10001","10001","10001"],
 "O":["01110","10001","10001","10001","10001","10001","01110"],
 "M":["10001","11011","10101","10101","10001","10001","10001"],
 ".":["00000","00000","00000","00000","00000","01100","01100"],
 " ":["00000"]*7}
def render():
    px = bytearray(W * H * 3)
    def C(h): return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
    def rect(x0, y0, x1, y1, c):
        x0, y0, x1, y1 = max(0,int(x0)), max(0,int(y0)), min(W,int(x1)), min(H,int(y1))
        if x1 <= x0 or y1 <= y0: return
        row = bytes(c) * (x1 - x0)
        for y in range(y0, y1):
            i = (y * W + x0) * 3; px[i:i+len(row)] = row
    def ell(cx, cy, rx, ry, c):
        cx,cy,rx,ry=int(cx),int(cy),int(rx),int(ry)
        for y in range(cy-ry, cy+ry+1):
            t=(y-cy)/ry if ry else 0
            dx=int(rx*math.sqrt(max(0,1-t*t)))
            rect(cx-dx,y,cx+dx+1,y+1,c)
    def circ(cx,cy,r,c): ell(cx,cy,r,r,c)
    def poly(pts,c):
        minx,maxx=min(p[0] for p in pts),max(p[0] for p in pts)
        miny,maxy=min(p[1] for p in pts),max(p[1] for p in pts)
        n=len(pts)
        for y in range(int(miny),int(maxy)+1):
            nodes=[]
            for i in range(n):
                x1,y1=pts[i]; x2,y2=pts[(i+1)%n]
                if (y1<=y<y2) or (y2<=y<y1):
                    nodes.append(x1+(y-y1)*(x2-x1)/(y2-y1))
            nodes.sort()
            for i in range(0,len(nodes)-1,2):
                rect(nodes[i],y,nodes[i+1]+1,y+1,c)
    def tri(a,b,c,col): poly([a,b,c],col)
    def line(x1,y1,x2,y2,w,c):
        steps=max(2,int(math.hypot(x2-x1,y2-y1)/3))
        for i in range(steps+1):
            t=i/steps; circ(x1+(x2-x1)*t,y1+(y2-y1)*t,w//2,c)
    def text(s,cx,cy,scale,c):
        tw=len(s)*6*scale-scale; x=cx-tw//2; y=cy-7*scale//2
        for ch in s:
            g=FONT[ch]
            for r,row in enumerate(g):
                for col,v in enumerate(row):
                    if v=="1": rect(x+col*scale,y+r*scale,x+(col+1)*scale,y+(r+1)*scale,c)
            x+=6*scale
    def bone(x,y,ang,c):
        dx,dy=math.cos(ang)*34,math.sin(ang)*34
        line(x-dx,y-dy,x+dx,y+dy,15,c)
        for sx,sy in [(-dx,-dy),(dx,dy)]:
            circ(x+sx-dy*0.35,y+sy+dx*0.35,13,c); circ(x+sx+dy*0.35,y+sy-dx*0.35,13,c)
    def paw(x,y,s,c):
        ell(x,y,20*s,15*s,c)
        for dx,dy in [(-24,-16),(-8,-24),(9,-24),(24,-15)]:
            ell(x+dx*s,y+dy*s,8*s,11*s,c)
    wall,wall2,floor,floor2=C(CFG["wall"]),C(CFG["wall2"]),C(CFG["floor"]),C(CFG["floor2"])
    dog,dark,cream=C(CFG["dog"]),C(CFG["dog_dark"]),C(CFG["cream"])
    red,green,gold,ink=C("c0392b"),C("2e7d4f"),C("f4c542"),C("2b2118")
    gravy,turkey,turkey2=C("6b3a1e"),C("a55a2a"),C("7c3f1d")
    cx,tx=CFG["cx"],CFG["tx"]; s=CFG["scale"]; look=CFG["look"]
    # room
    rect(0,0,W,735,wall); rect(0,640,W,735,wall2); rect(0,735,W,H,floor)
    for y in range(770,H,58): rect(0,y,W,y+5,floor2)
    for x in range(60,W,190): rect(x,735,x+5,H,floor2)
    ell(512,945,470,92,C(CFG["rug"])); ell(512,945,405,68,C("7d2e35") if CFG["mode"]!="sign" else C("24584f"))
    # garland + lights
    for x in range(0,W,7):
        y=int(42+24*math.sin(x/135.0)); circ(x,y,14,green)
    for i,x in enumerate(range(45,W,86)):
        y=int(42+24*math.sin(x/135.0)); circ(x,y+16,11,[red,gold,C("4aa3df")][i%3]); circ(x-3,y+12,3,C("ffffff"))
    # wreath opposite the tree
    wx=905 if CFG["tree_x"]<512 else 118
    circ(wx,215,72,green); circ(wx,215,43,wall)
    for i in range(10):
        a=i*math.pi/5; circ(wx+58*math.cos(a),215+58*math.sin(a),10,red if i%2 else gold)
    tri((wx,278),(wx-34,318),(wx+2,310),red); tri((wx,278),(wx+34,318),(wx-2,310),red); circ(wx,282,13,gold)
    # Christmas tree(s)
    for gx in CFG["trees"]:
        rect(gx-24,625,gx+24,700,C("6f4525"))
        tri((gx,105),(gx-105,390),(gx+105,390),green)
        tri((gx,245),(gx-132,565),(gx+132,565),C("256b43"))
        tri((gx,390),(gx-150,700),(gx+150,700),green)
        for i,(ox,oy) in enumerate([(-38,300),(42,335),(-70,470),(25,455),(78,520),(-35,590),(55,630),(-95,620)]):
            circ(gx+ox,oy,15,[red,gold,C("4aa3df"),C("e56b8c")][i%4]); circ(gx+ox-4,oy-4,4,C("ffffff"))
        for dx,dy in [(0,-34),(10,-8),(34,-8),(15,8),(24,32),(0,16),(-24,32),(-15,8),(-34,-8),(-10,-8)]:
            pass
        circ(gx,88,24,gold); tri((gx,42),(gx-13,92),(gx+13,92),gold)
        tri((gx-46,78),(gx+46,78),(gx,96),gold)
    # ruined dinner table (drawn before dog so dog stands beside/in front)
    cloth=C(CFG["cloth"])
    poly([(tx-205,565),(tx+205,565),(tx+172,842),(tx-172,842)],cloth)
    poly([(tx-222,538),(tx+222,538),(tx+205,592),(tx-205,592)],C("ffffff"))
    poly([(tx-58,592),(tx+58,592),(tx+46,842),(tx-46,842)],C("2e7d4f"))
    line(tx-58,592,tx-46,842,5,gold); line(tx+58,592,tx+46,842,5,gold)
    for fx in range(-150,171,60): line(tx+fx,600,tx+fx-12,828,7,C("e3d5bd"))
    for hx in range(-160,161,40): circ(tx+hx,842,20,cloth)
    rect(tx-185,842,tx-150,920,C("5b3a22")); rect(tx+150,842,tx+185,920,C("5b3a22"))
    # gravy dripping down the cloth
    ell(tx-95,585,72,24,gravy); ell(tx+118,592,58,20,gravy)
    for gx,gl in [(tx-128,120),(tx-72,72),(tx+132,96)]:
        rect(gx-11,585,gx+11,585+gl,gravy); circ(gx,590+gl,14,gravy)
    # toppled turkey on a platter
    ell(tx+18,548,150,34,C("cfd6da")); ell(tx+18,540,132,27,C("eef2f3"))
    ell(tx+8,488,118,72,turkey); ell(tx-28,468,82,50,C("bd6c33")); ell(tx+58,512,70,38,turkey2)
    ell(tx-88,470,26,17,turkey2)  # gnawed patch
    bone(tx+112,438,-0.7,cream); bone(tx-96,520,0.5,cream)
    for i in range(11):  # peas & carrot bits flung about
        circ(tx-165+(i*61)%330,540+(i*37)%48,7,green if i%2 else C("e8913a"))
    # tipped gravy boat + fallen candle + bottle on the table
    ell(tx-158,530,48,27,C("eef2f3")); tri((tx-200,518),(tx-230,496),(tx-192,544),C("eef2f3"))
    ell(tx-158,524,34,17,gravy); ell(tx-208,552,40,13,gravy)
    poly([(tx+92,556),(tx+168,542),(tx+172,562),(tx+96,576)],C("fff3e0"))
    ell(tx+186,550,19,11,C("f39c2c")); ell(tx+186,550,9,6,gold)
    ell(tx+150,500,46,17,C("eef2f3")); ell(tx+150,496,34,12,C("cfd6da"))  # plate askew
    # floor chaos: spills, fallen plate, bones, candle
    ell(tx-40,902,150,34,gravy); ell(tx+110,952,105,26,gravy); ell(cx+150*look,968,80,20,gravy)
    ell(tx-178,888,72,24,C("eef2f3")); ell(tx-178,884,54,17,C("cfd6da"))
    line(tx-218,884,tx-150,896,4,C("8b979e")); line(tx-178,872,tx-170,900,4,C("8b979e"))
    tri((tx+168,884),(tx+222,910),(tx+158,922),C("eef2f3")); tri((tx+205,850),(tx+244,872),(tx+196,884),C("dfe6e9"))
    bone(tx-90,958,0.35,cream); bone(tx+70,866,-0.45,cream); bone(cx-210,930,0.9,cream)
    poly([(tx-235,940),(tx-150,922),(tx-146,944),(tx-231,962)],C("fff3e0"))
    ell(tx-248,936,18,10,C("f39c2c"))
    for i in range(18):
        circ(90+(i*83)%850,862+(i*37)%120,7,green if i%2 else C("e8913a"))
    # gravy paw-print trail from table to dog
    for i in range(4):
        t=i/3.0; x=(tx-120*look)+(cx+195*s*look-(tx-120*look))*t
        y=930-20*math.sin(t*math.pi)+(12 if i%2 else -8)
        paw(x,y,0.9,C("96603a"))
    # ---- THE DOG ----
    # tail wagging behind
    line(cx+145*s*look,875,cx+252*s*look,905,34*s,dog); line(cx+252*s*look,905,cx+298*s*look,852,26*s,dog)
    circ(cx+300*s*look,846,17*s,dog)
    # raised "not me!" paw on the side away from the table
    rx=cx-225*s*look
    line(cx-130*s*look,690,rx,565,58*s,dog)
    ell(rx,535,52*s,62*s,dog); ell(rx,548,34*s,40*s,cream)
    for dx in (-30,0,30): circ(rx+dx*s,492,17*s,dog)
    ell(rx+12*s,560,24*s,17*s,gravy); circ(rx-18*s,522,11*s,gravy)
    # body, belly, front legs and saucy paws
    ell(cx,775,178*s,185*s,dog); ell(cx,805,112*s,138*s,cream)
    for dx in (-88,88):
        ell(cx+dx*s,905,52*s,82*s,dog)
        ell(cx+dx*s,968,66*s,34*s,dog)
        for txo in (-28,0,28): line(cx+(dx+txo)*s,946,cx+(dx+txo)*s,976,5,ink)
    ell(cx-88*s,958,40*s,20*s,gravy); ell(cx+96*s,972,34*s,16*s,gravy)
    circ(cx-140*s,930,13,gravy); circ(cx+150*s,940,11,gravy)
    # floppy ears, then head
    ell(cx-158*s,430,64*s,158*s,dark); ell(cx+158*s,430,64*s,158*s,dark)
    ell(cx-166*s,455,34*s,112*s,C("96603a")); ell(cx+166*s,455,34*s,112*s,C("96603a"))
    circ(cx,415,168*s,dog)
    ell(cx-78*s,360,66*s,72*s,dark)  # eye patch spot
    # wide innocent eyes, pupils slid sideways away from the table
    for dx in (-72,72):
        ell(cx+dx*s,382,44*s,54*s,C("ffffff"))
        circ(cx+(dx+20*look)*s,368,19*s,ink); circ(cx+(dx+26*look)*s,360,6,cream)
    line(cx-118*s,300,cx-34*s,280,11,ink)   # raised brows
    line(cx+118*s,300,cx+34*s,280,11,ink)
    # muzzle with gravy all over it
    ell(cx,498,100*s,70*s,cream)
    ell(cx+38*s,528,52*s,30*s,gravy); ell(cx-58*s,470,30*s,20*s,gravy)
    circ(cx+82*s,498,15,gravy); circ(cx-88*s,522,12,gravy); circ(cx+18*s,562,13,gravy)
    ell(cx,468,40*s,27*s,ink); ell(cx-13*s,458,13*s,8*s,C("6b5a4a"))
    # guilty grin: clenched teeth
    poly([(cx-52*s,528),(cx+52*s,528),(cx+42*s,566),(cx-42*s,566)],C("ffffff"))
    for dx in (-26,0,26): line(cx+dx*s,530,cx+dx*s,564,4,C("b9a98f"))
    line(cx-52*s,528,cx+52*s,528,6,ink)
    ell(cx+72*s,548,24*s,34*s,C("e56b8c"))  # tongue lolling out the side
    # collar + tag
    poly([(cx-106*s,562),(cx+106*s,562),(cx+90*s,600),(cx-90*s,600)],red)
    circ(cx,612,25*s,gold); circ(cx,612,15*s,C("d9a51f"))
    # Santa hat, knocked askew
    h=CFG["hat"]
    tri((cx-138*s,300),(cx+118*s*h,182),(cx+128*s,262),red)
    tri((cx-138*s,300),(cx+30*s,205),(cx+128*s,262),C("a93226"))
    line(cx-146*s,302,cx+140*s,258,46*s,C("ffffff"))
    circ(cx+110*s*h,190,37*s,C("ffffff")); circ(cx+100*s*h,176,21*s,C("f2f2f2"))
    # caption
    if CFG["mode"]=="speech":
        bx,by=718,142
        tri((bx-190,by+52),(cx+95,345),(bx-95,by+58),C("ffffff"))
        ell(bx,by,272,72,C("ffffff")); ell(bx,by,272,72,C("ffffff"))
        rect(bx-272,by-58,bx+272,by+58,C("ffffff"))
        ell(bx-272,by,26,58,C("ffffff")); ell(bx+272,by,26,58,C("ffffff"))
        text(CFG["caption"],bx,by,5,ink)
    elif CFG["mode"]=="sign":
        rect(88,884,420,986,C("7a4a28")); rect(100,896,408,974,C("96603a"))
        rect(232,986,262,1024,C("5b3a22"))
        text(CFG["caption"],254,935,6,cream)
    raw=b"".join(b"\x00"+bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
    def chunk(t,data):
        c=struct.pack(">I",len(data))+t+data
        return c+struct.pack(">I",zlib.crc32(t+data)&0xffffffff)
    png=b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",W,H,8,2,0,0,0))
    return png+chunk(b"IDAT",zlib.compress(raw,9))+chunk(b"IEND",b"")
def main():
    out_dir=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
    os.makedirs(out_dir,exist_ok=True)
    with open(os.path.join(out_dir,"entry.png"),"wb") as f:
        f.write(render())
if __name__=="__main__":
    main()
