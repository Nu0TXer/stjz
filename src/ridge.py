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
    with m.at(12, 17, 59, -.22), m.scaled(1.055,1,1.14):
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
    with m.at(75,39.6,102,.99):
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
    with m.at(86,18,180,.19), m.scaled(1.055,1,1.04):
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
    # Separate rounded lecture room beside the laboratory. Roof inferred.
    with m.at(84,18,174):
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
           (229,250),(220,240)],17.14,3.82,'#BAB3A4','#998977')
    way([(238,248),(246,248),(253,253)],4.25,17.25)
    steps(238,248,17.19,238,232,22.46,5.25)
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


def _upper_stair(m,steps,blob):
    """The segmented stair beside the red court. Intermediate landing to lab."""
    b = m.box
    for x,z,y,X,Z,Y in [(47,152,18.2,56,150,22.52),(59,149.4,22.52,69,147.3,27.52),
                        (73,146.4,27.52,84,143.8,33.24)]:
        steps(x,z,y,X,Z,Y,8.32)
    for x,z,y,w in ((57.5,149.7,22.52,3.4),(71,146.85,27.52,4.6),(85.8,143.4,33.24,4.1)):
        with m.at(x,y,z,.22):
            b(0,(18-y)/2,0,w,y-18,8.44,'#ADA294')
            b(0,.04,0,w,.15,8.33,'#D8CAB6')
            for sign in (-1,1):
                u=4.25*sign
                m.beam((0,0,u),(0,4.55,u),.088,'#42645A')
                for j in (-1,0,1):
                    m.beam((0,4.3,u),(j*.55,4.83+.52*(j==0),u),.067,'#49655C')
                    blob(j*.55,5.16+.52*(j==0),u,.35,.37,.35,'#FFF6DF',7,.008)
    steps(73,164,18.16,71.6,151,27.51,3.63)
    # A narrow return follows the contour between the retaining walls.
    for j in range(7):
        u=87+j*3.25
        b(u,29.8,146.68,3.29,6.28,1.24,'#938E7E')
        b(u,32.91,146.69,3.32,.26,1.51,'#BCB6A3')
        for k in range(3):
            b(u,28.22+k*1.64,147.33,3.27,.077,.14,'#6D7066')
    b(99.5,33.12,118.9,14.5,.22,9.37,'#CD806C')
    for j in range(7):
        m.beam((87.5+3.25*j,33.08,146.4),(87.5+3.25*j,34.74,146.4),.075,IRON)
    for y in (33.77,34.72):
        m.beam((87.5,y,146.4),(107,y,146.4),.088,IRON)
    # Paved overlook, granite outcrops and the small round tables under the trees.
    b(97,33.09,134.55,28,.18,22.48,'#CA7767')
    for x,z in ((88,134),(95,138),(102,136),(92,128)):
        m.beam((x,33,z),(x,34.43,z),.29,'#B7A699')
        m.beam((x,34.43,z),(x,34.68,z),1.27,'#E5D3BD',12)
        for j in range(4):
            a=j*pi/2
            u,v=x+1.85*cos(a),z+1.85*sin(a)
            m.beam((u,33.21,v),(u,34.04,v),.46,'#B5ABA2',8)
            m.beam((u,34.04,v),(u,34.14,v),.51,'#E4D4BD',8)


def build(m,plate,tree,blob,way,steps):
    m.group('01 - Terrain')
    plate([(-37,101),(8,92),(38,100),(51,132),(59,155),(54,181),
           (21,197),(-26,197),(-36,158)],18,-3,'#91AA69','#918F78')
    plate([(37,143),(71,136),(121,142),(138,169),(133,205),(92,209),
           (62,199),(45,181)],18.02,-1,'#9AAE6D','#8A9373')
    way([(32,115),(34,130),(40,154),(47,152)],4.26,18.16)
    way([(29,170),(56,164),(73,164)],3.68,18.18)
    way([(-18,194),(31,185),(52,185),(68,192),(101,204),(125,202)],3.6,18.16)
    way([(114,151),(123,160),(128,175),(126,191)],3.7,18.17)
    _upper_stair(m,steps,blob)
    way([(85,144),(105,144),(113,144),(129,146)],4.4,33.19,'#CD7D6D')
    way([(86,143),(93,139),(93,129),(98,121),(104,113)],3.53,33.21,'#CA7767')
    for x,y,z,h in [(52,18,159,9),(53,18,134,8),(108,33,129,9),
                    (100,33,125,8),(123,18,163,8),(122,18,180,9)]:
        tree(x,y,z,h)
    plate([(181,204),(205,199),(223,217),(219,233),(197,235),(184,224)],
          22.01,3.8,'#8DAB63','#99947A')
    _sports_hall(m,plate)
    _lab(m)
    m.group('01 - Terrain')
    plate([(56,96),(66,83),(85,82),(92,94),(91,109),(86,114),(79,121),(61,113)],
          39.49,10,'#82A462','#948F78')
    way([(92,121),(97,120),(113,121)],3.5,33.16)
    steps(94,122,33.24,86.6,113.8,39.63,4.1)
    plate([(9,83),(53,82),(74,103),(86,124),(68,148),(42,137),(22,99)],
          16.88,0,'#8AAB61','#8C8F78')
    # Main approach skirts the separate court and heads to the foot of
    # the long stair. The map does not show a second flight up the cliff.
    plate([(-34,52),(-20,30),(14,25),(37,36),(48,78),(42,115),
           (-26,110),(-34,82)],16.93,-3,'#819D5A','#849074')
    way([(15,31),(-5,31),(-19,37),(-26,51),(-24,74),(-10,89),(18,94)],4.22,17.22)
    steps(18,94,17.25,24,103.2,18.17,4.23,False)
    way([(24,103.2),(32,115)],4.23,18.17)
    steps(-10,89,17.18,-7,102,18.17,3.74,False)
    way([(-7,102),(-6,107),(-23,111),(-20,131),(-31,134)],3.67,18.19)
    # Broken granite shoulder, below the lookout and above the table area.
    for j in range(18):
        a=j*pi/17
        x,z=76-16*sin(a),106+26*cos(a)
        blob(x,20,z,7,12,8,'#87945F',8,.15,.75)
        blob(x-2,28,z,4.4,6.4,5,('#91897B','#ABA08C','#8E8D76')[j%3],8,.12)
    for j in range(24):
        a=j*2.41
        x,z=63+9*cos(a),111+25*sin(a)
        blob(x,32.3+3.57*cos(j),z,6,5,5.4,('#638D4E','#598445','#6B9648')[j%3],7,.19,.75)
    for x,y,z,h in [(-27,0,92,24),(-29,18,123,10),(31,17,107,13),
                    (38,17,114,16),(42,17,106,14),(42,17,122,16),
                    (57,17,129,16),(58,17,131,12),(58,17,102,13),
                    (73,33,122,9),(111,33,115,6),(152,33,137,9)]:
        tree(x,y,z,h)
    # Upper wooded brow and granite shoulder flanking the long stair.
    for x,y,z,h in [(73,33,127,10),(82,33,121,11),(118,33,146,15),
                    (125,32.9,146,14),(113,33,145,11),(86,33,113,7),
                    (78,29,133,8),(114,33,101,10),(146,33,103,13)]:
        tree(x,y,z,h)
    for i in range(18):
        a=i*2.4
        blob(64+12*cos(a),20+3*sin(i),116+12*sin(a),6.4,9.6,5.8,
             ('#5F9148','#608549','#6D9C43')[i%3],7,.21,.77)
    _lookout(m,plate,blob,tree)
    with m.at(-32,0,6):
        _pavilion(m,plate,way,steps,blob)
    m.group('13 - Green terraces')
    for x,y,z,h in [(-22,-1,78,22),(-21,-1,91,21),(36,17,98,12),
                    (34,17,102,9),(-14,17,81,11),(53,17,92,8),
                    (66,17,83,17),(62,17,87,14),(61,21,112,16),
                    (69,25,114,10),(112,33,97,12),(151,33,104,12)]:
        tree(x,y,z,h)
    for i in range(14):
        a=pi*i/13
        blob(12-41*cos(a),8.4,75+35*sin(a),6.6,7.9,7.4,
             ('#5C8B4D','#648F50','#75934C')[i%3],7,.16,.73)
