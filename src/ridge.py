"""The upper courts and sea-facing ridge. Heights use the illustrated map frame.

Deliberately independent of the hall's lower apron.  Geometry is drawn from
public views, not surveyed footprints. See docs/实拍复核.md for uncertainties.
"""
from math import sin, cos, pi, hypot
from academy import _window, _panel, WHITE, STONE, TRIM, SHADE

IRON = '#536466'
TILE = '#BE6250'


def _sports_hall(m, plate):
    """Pale vaulted roof with a rounded perimeter, ribs and a recessed arcade."""
    m.group('20 - Sports and arts hall / estimated')
    box, beam = m.box, m.beam
    with m.at(23, 17, 63, -.22):
        plate([(-35,-19),(28,-22),(36,-14),(36,23),(27,32),(-30,32),
               (-37,15)],0,-20,'#B8BEAF','#898F7C')
        # Entrance apron and low planted verge. Paving seams are illustrative.
        box(0,.016,25.85,23,.06,11.2,'#D5D0C2')
        for i in range(-5,6):box(i*2.25,.06,25.85,.056,.025,11.25,'#BAB7AB')
        for i in range(5):box(0,.059,22.65+i*2.14,23,.024,.063,'#B6B5AA')
        for s in (-1,1):
            for x,z,w,d in [(23,21,19,2.7),(33,9,2.3,16),(23,29,14,2.43)]:
                box(s*x,.32,z,w,.73,d,'#989C8D')
                box(s*x,.97,z,w-.27,.92,d-.27,'#718B52')
        n=52
        def point(i, y, factor=1):
            a=i*2*pi/n
            return 31*factor*cos(a),y,18.3*factor*sin(a)
        def ring(y,top,r,c):
            for i in range(n):
                m.quad(point(i,y,r),point(i+1,y,r),point(i+1,top,r),point(i,top,r),c)
        ring(0,15,.943,'#DDDCD2')
        for y in (1.95,8.43):
            ring(y,y+4.68,.949,'#62828C')
            ring(y+3.15,y+3.37,.953,TRIM)
            ring(y+4.71,y+5.2,.99,WHITE)
        for i in range(n):
            beam(point(i,0,.958),point(i,14.6,.958),.46 if i%2==0 else .16,TRIM,5)
        ring(14.3,15.46,1.014,'#E9EAE5')
        ring(14.08,14.35,1.016,'#727E80')
        def shell(i,k):
            t=k*pi/20
            return point(i,15.44+6.2*sin(t),1.015*cos(t))
        for i in range(n):
            for k in range(10):
                m.quad(shell(i,k),shell(i+1,k),shell(i+1,k+1),shell(i,k+1),
                       ('#F2F3EF','#E9EDEB','#F6F5EF')[i%3])
        # Longitudinal seams track the curvature instead of flat roof decals.
        for t in (-.73,-.35,0,.35,.73):
            r=(1-t*t)**.5
            def rib(k):
                a=pi*k/20
                return 31.47*r*cos(a),15.52+6.21*r*sin(a),18.57*t
            for i in range(20):
                beam(rib(i),rib(i+1),.113,'#9EAFB5',4)
        box(0,2.69,16.5,16,5.4,3.3,'#486975')
        box(0,5.59,18.8,18,.57,6.2,WHITE)
        for i in (-8,-4,0,4,8):box(i,2.68,18.2,.48,5.4,.59,WHITE)
        for i in range(4):box(0,.16+i*.32,22-i,17-i,.32,1.1,STONE)


def _lattice(m):
    """An original double-line 金中 motif. No facsimile of the artwork or texture."""
    red, dark, bright='#E93123','#9C261F','#FF5544'
    paths=[
        [(-.32,3.65),(-.44,3.66),(-.68,4.81),(-1.85,5.87),(-2.75,6.64),
         (-3.26,6.92),(-3.8,6.13),(-4.71,4.99),(-5.71,4.12),(-6.51,3.71)],
        [(-4.69,4.75),(-3.47,4.86),(-1.96,4.97)],
        [(-5.23,3.54),(-3.8,3.63),(-1.5,3.78)],
        [(-3.1,4.72),(-3.26,2.86),(-3.2,1.11)],
        [(-4.88,2.74),(-4.47,2.41),(-4.15,1.85)],
        [(-1.6,2.97),(-2.33,1.85)],
        [(-5.8,1.03),(-3.3,1.4),(-.71,1.45)],
        [(1,5.17),(1.1,3.29)],[(1,5.17),(3.37,5.3),(6.01,5.46),(5.36,3.59)],
        [(1.08,3.31),(3.75,3.56),(5.49,3.59)],
        [(3.43,7.17),(3.49,4.12),(3.44,1.3),(3.61,.71)]]
    for z in (-.15,.15):
        for idx,line in enumerate(paths):
            w=.32 if idx in (0,6,10) else .26
            for (x,y),(u,v) in zip(line,line[1:]):
                l=hypot(u-x,v-y)
                dx,dy=w*(y-v)/l,w*(u-x)/l
                for side in (-1,1):
                    m.beam((x+side*dx,y+side*dy,z),(u+side*dx,v+side*dy,z),.104,red,5)
                steps=max(2,round(l/.31))
                def pt(k):
                    s=(-1)**k
                    return (x+(u-x)*k/steps+s*dx,y+(v-y)*k/steps+s*dy,z)
                for j in range(steps):
                    m.beam(pt(j),pt(j+1),.063,bright if z>0 else dark,4)
                m.beam((x-dx,y-dy,z),(x+dx,y+dy,z),.091,red,5)
                m.beam((u-dx,v-dy,z),(u+dx,v+dy,z),.091,red,5)
            for x,y in line:
                m.beam((x,y,-.23),(x,y,.23),.106,red,5)
    for x,h in [(-5,1),(-3.2,1.3),(-1.2,1.33),(3.5,.69)]:
        m.beam((x,0,0),(x,h,0),.081,IRON,6)


def _lookout(m, plate, blob, tree):
    m.group('21 - Sea terrace / red lattice')
    box, beam = m.box, m.beam
    # The camera looks out across the hall roof with the bay beyond.
    with m.at(83,39.6,100,1.14):
        def rim(i):
            a=-1.56+3.12*i/24
            return 17*sin(a),5-16*cos(a)
        outline=[rim(i) for i in range(25)]+[(14,14),(-12,14)]
        plate(outline,0,-10,'#DBA490','#ABA298')
        for k in range(24):
            x,z=rim(k);u,v=rim(k+1)
            beam((x,.12,z),(u,.12,v),.24,'#E2D3C0',4)
            if k%2==0:beam((x,0,z),(x,2.95,z),.107,IRON,6)
            for y in (.71,1.43,2.14,2.89):
                beam((x,y,z),(u,y,v),.112 if y>2.8 else .066,IRON,5)
        # Rows of flush, alternating hexagonal pavers in the central area.
        for r in range(-6,8):
            for c in range(-9,10):
                x=1.51*c+.755*(r%2);z=2+r*1.31
                if x*x+(z-5)**2>219:continue
                def p(i):
                    t=i*pi/3
                    return x+.845*sin(t),.028,z+.845*cos(t)
                for k in range(4):
                    m.tri(p(0),p(k+1),p(k+2),('#D9AC99','#DFB4A3','#D4978B','#D1A99A')[(r*r+c*3)%4])
        for x in (-15.3,15.1):
            tree(x,0,3.32,13.7 if x<0 else 12.34)
            for j in range(3):
                t=j*pi*2/3
                beam((x+1.7*cos(t),0,3.32+1.7*sin(t)),(x,4.72,3.32),.114,'#81634B',5)
            for j in range(9):
                t=j*pi/5
                blob(x+2.3*sin(t),.45,3.32+2.38*cos(t),.81,.66,.8,'#94826F',6)
        box(0,.66,-4.8,13.5,1.31,2.2,'#BB9781')
        box(0,1.42,-4.8,13.77,.25,2.48,'#E3CBBD')
        box(0,.74,-3.67,3.43,.92,.09,'#68757D')
        with m.at(0,1.52,-4.8):_lattice(m)


def _lab(m):
    """Indicative long pavilion. Do not print a building name on inferred facades."""
    m.group('22 - Laboratory / indicative')
    b=m.box
    with m.at(93,18,175,.19):
        b(0,11.72,0,33,24.5,12.23,'#D8D5CC')
        for j in range(5):
            y=j*4.75
            for sign in (1,-1):
                with m.at(0,y,6.12*sign,pi if sign<0 else 0):
                    for i in range(-3,4):
                        _window(m,i*4.4,2.54,4.02,2.94,4,i+j)
                    b(0,.46,.12,33.57,.91,.73,TRIM)
                    b(0,4.03,.42,33.4,.26,.97,WHITE)
            for s in (-1,1):
                with m.at(s*16.51,y,0,s*pi/2):
                    _window(m,.64,2.45,7.3,2.4,5,j)
                    b(0,.46,.14,12.65,.91,.57,TRIM)
        b(-10.2,12.62,6.8,5.5,25.37,2.8,STONE)
        for j in range(5):_panel(m,-10.2,2.85+4.63*j,8.23,3.54,2.51,'#58737F')
        b(0,24.04,0,33.86,.52,13.58,WHITE)
        b(0,24.39,0,33.99,.26,13.73,'#C48958')
        b(0,24.6,0,32.77,.24,12.66,'#AEB6B4')
        b(-10,25.48,2,6.3,2.26,7.84,WHITE)
        b(-10,26.79,2,6.8,.43,8.34,'#C48958')
        # Short staggered returns, across from the first block. No room labels.
        for x,z in [(-20.6,-4.1),(20.6,5.4)]:
            with m.at(x,0,z,pi/2 if x>0 else -pi/2):
                b(0,12.08,0,23.8,24.75,9.74,'#D4D7CC')
                for k in range(5):
                    y=k*4.8
                    for side in (-1,1):
                        with m.at(side*11.93,y,0,side*pi/2):
                            _window(m,0,2.76,7.54,2.72,5,k)
                            b(0,.5,.13,10,.83,.6,TRIM)
                    with m.at(0,y,4.91):
                        for j in range(-2,3):
                            _window(m,j*4.46,2.61,4.1,2.7,4,j+k)
                        b(0,.48,.21,24.24,.88,.75,TRIM)
                b(0,24.5,0,24.26,.51,10.26,'#C48958')
                b(0,24.8,0,23.64,.19,9.66,'#A8B4AE')
        # Rounded lecture room footprint beside the laboratory. Roof inferred.
        m.beam((0,-1,-17),(0,10,-17),8.45,'#CCCBC3',18)
        m.beam((0,6.1,-17),(0,8.6,-17),8.55,'#66818B',18)
        for a in range(18):
            t=pi*a/9
            u,v=8.5*sin(t),8.5*cos(t)-17
            m.beam((u,.25,v),(u,9.9,v),.22,WHITE,5)
        m.beam((0,9.95,-17),(0,10.47,-17),8.96,WHITE,18)
        m.beam((0,10.48,-17),(0,12.7,-17),8.45,'#9BAAAE',18,r2=3.47)


def _pavilion(m,plate,way,steps,blob):
    """Return stair and polygonal upturned eaves next to the library."""
    m.group('23 - Pavilion and stone steps')
    b=m.box
    plate([(229,229),(241,230),(244,239),(253,245),(254,254),(246,254),
           (229,250),(220,240)],13.86,3.82,'#BAB3A4','#998977')
    way([(238,248),(246,248),(253,253)],4.25,13.95)
    steps(238,248,13.9,238,232,22.46,5.25)
    plate([(230,224),(241,225),(241,233),(231,233)],22.42,13.8,'#CABB9F','#998875')
    way([(236,228),(235,222),(232,217),(226,207)],4,22.47)
    with m.at(228,22.4,226,.1):
        m.beam((0,-18,0),(0,0,0),6.91,'#A59682',16)
        m.beam((0,0,0),(0,.47,0),7,'#D6C7AC',16)
        for k in range(6):
            for i in range(9):
                a=(i+.5*(k%2))*pi/9
                with m.at(6.9*cos(a),-.72-k*1.41,6.9*sin(a),pi/2-a):
                    b(0,0,0,2.41,1.34,.32,('#AF9780','#B09C86','#B5A38F')[(3*i+k+i//3)%3])
        for i in range(6):
            a=pi*i/3
            m.beam((4*cos(a),.46,4*sin(a)),(4*cos(a),7.64,4*sin(a)),.49,WHITE,10)
            m.beam((4*cos(a),6.86,4*sin(a)),(4*cos(a+pi/3),6.86,4*sin(a+pi/3)),.7,TRIM,4)
            def point(j,r,h):
                t=a+j*pi/24
                return r*cos(t),h,r*sin(t)
            for j in range(8):
                def e(k):return point(k,6.11+.94*((k-4)/4)**2,7.58+1.4*((k-4)/4)**4)
                m.tri((0,11.41,0),e(j),e(j+1),('#C16542','#D67A49')[j%2])
                m.beam(e(j),e(j+1),.154,'#933E31',5)
            m.beam((0,11.48,0),e(0),.23,TILE,6)
        m.beam((0,11.39,0),(0,12.66,0),.45,'#924C39',6,r2=.04)
        for i in range(16):
            a=pi*i/16
            def pos(t,y):return 6.9*cos(t),y,6.9*sin(t)
            m.beam(pos(a,.4),pos(a,2.75),.091,IRON,4)
            for y in (1.1,2.74):m.beam(pos(a,y),pos(a+pi/16,y),.111,IRON,5)
        for x in (-7.64,7.64):
            m.beam((x,-1,0),(x,4.44,0),.105,IRON)
            for off in (-1,0,1):
                m.beam((x,3.8,0),(x+off,4.75+int(not off),0),.098,IRON)
                blob(x+off,5.05+int(not off),0,.51,.59,.51,'#FFF8DE',9,.01)


def build(m,plate,tree,blob,way,steps):
    m.group('01 - Terrain')
    plate([(-25,111),(6,93),(38,100),(51,132),(59,155),(54,181),
           (21,191),(-16,185),(-26,158)],18,-3,'#91AA69','#918F78')
    plate([(43,146),(71,136),(121,142),(138,169),(133,198),(92,204),
           (67,198),(50,180)],18.02,-1,'#9AAE6D','#8A9373')
    way([(46,124),(51,135),(58,145),(61,168),(62,193),(86,197),(131,191)],4.24,18.18)
    way([(104,153),(125,157),(128,175),(126,191)],3.7,18.17)
    # Long straight flight seen beside the first block in the daytime
    # panorama. Do not equate it to the separately photographed rock stair.
    steps(52,152,18.15,74,145,33.1,6.5)
    way([(74,145),(87,143),(102,149),(118,147)],4.65,33.12,'#C7826D')
    way([(94,145),(101,125),(103,112)],3.7,33.11,'#C7826D')
    for x,y,z,h in [(58,18,159,9),(61,18,138,10),(87,33,140,7),
                    (99,33,133,8),(124,18,166,8),(125,18,180,9)]:
        tree(x,y,z,h)
    plate([(181,204),(205,199),(223,217),(219,233),(197,231),(184,224)],
          22.01,3.8,'#8DAB63','#99947A')
    _sports_hall(m,plate)
    _lab(m)
    m.group('01 - Terrain')
    plate([(63,86),(73,80),(96,84),(100,94),(95,114),(74,114),(67,108)],
          39.49,10,'#82A462','#948F78')
    way([(110,103),(117,101),(144,101)],3.7,33.19)
    steps(111,103,33.27,97,103,39.63,5)
    plate([(24,83),(53,82),(74,103),(86,124),(68,148),(42,137),(25,103)],
          16.88,0,'#8AAB61','#8C8F78')
    way([(17,88),(31,91),(45,94),(51,97)],4.7,17.11)
    steps(51,97,17.13,76,125,33.16,5.2)
    way([(76,125),(83,125),(104,125)],4.4,33.13)
    for x,y,z,h in [(-18,-1,101,24),(-19,18,119,11),(36,17,107,13),
                    (39,17,114,16),(47,17,107,14),(52,17,116,18),
                    (55,17,126,21),(66,17,137,23),(63,17,100,16),
                    (78,33,119,9),(97,33,113,12),(144,33,142,9)]:
        tree(x,y,z,h)
    _lookout(m,plate,blob,tree)
    with m.at(-25,0,1):
        _pavilion(m,plate,way,steps,blob)
    m.group('13 - Green terraces')
    # Finish the exposed edges where the old contour terraces meet the new hall.
    for x,y,z,h in [(-12,-1,78,22),(-9,-1,91,25),(38,17,98,13),
                    (39,17,103,9),(-4,17,81,11),(56,17,94,8),
                    (69,17,91,17),(65,17,90,14),(73,21,110,17),
                    (74,25,116,10),(101,33,95,12),(139,33,103,12)]:
        tree(x,y,z,h)
    for i in range(14):
        a=pi*i/13
        blob(26-39*cos(a),8.4,75+35*sin(a),6.6,7.9,7.4,
             ('#5C8B4D','#648F50','#75934C')[i%3],7,.16,.73)
