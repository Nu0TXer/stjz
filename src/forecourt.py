"""Court-side levels at Shousu Pavilion. See docs/球场到守素亭.md.

The local x-axis runs along the facade toward the Kelun entrance. The origin
is the pavilion axis, at the paving level. Dimensions are illustrative.
"""
from math import sin, cos, pi, hypot
from random import getstate, setstate

METAL='#57686E'
CAP='#D5CBBC'
PAVING='#BDB3A2'


def railing(m,a,b):
    length=hypot(a[0]-b[0],a[2]-b[2])
    n=max(1,round(length/.72))
    for i in range(n+1):
        x,y,z=[u+(v-u)*i/n for u,v in zip(a,b)]
        m.beam((x,y-.17,z),(x,y+1.76,z),.081 if i%4==0 else .044,METAL,5)
    for h,r in ((.31,.05),(1.35,.056),(1.76,.098)):
        m.beam((a[0],a[1]+h,a[2]),(b[0],b[1]+h,b[2]),r,METAL,6)


def garden_rail(m,y):
    """The straight rail on the left repeats the pavilion's open metalwork."""
    x0,x1,z=-8.91,-4.95,2.92
    metal='#849393'
    for h,r in ((.31,.044),(1.35,.047),(1.76,.068)):
        m.beam((x0,y+h,z),(x1,y+h,z),r,metal,6)
    for x in (x0,(x0+x1)/2,x1):
        m.beam((x,y-.09,z),(x,y+1.78,z),.066,metal,6)

    # Open straps in the plane of the rail. The centre tie runs from each
    # rounded end to a horizontal bar, leaving a clear view through the loops.
    def loop(x,h,r,straight):
        def rim(w):
            return [(x+w*cos(j*pi/5),y+h+side*straight+w*sin(j*pi/5),z)
                    for side,start in ((1,0),(-1,5))
                    for j in range(start,start+(6 if straight else 5))]
        outer,inner=rim(r),rim(r-.037)
        for i in range(len(outer)):
            m.quad(outer[i-1],outer[i],inner[i],inner[i-1],metal)
    for i in range(6):
        x=x0+(x1-x0)*(i+.5)/6
        loop(x,.83,.161,.18)
        loop(x,1.55,.174,0)
        for lo,hi in ((.31,.51),(1.15,1.35)):
            m.box(x,y+(lo+hi)/2,z,.045,hi-lo,.048,metal)


def motto_stone(m,letters):
    """Low freestanding stone, separate from the letters on the upper bank.

    The April 2026 school festival photos (riddle society and prize desk)
    show red 朴 and the ending 奋进取. Occluded characters follow the school's
    published motto at https://www.stjszx.net/Column/Details/1/11.
    """
    # The gently broken crest and the pale stone veins are illustrative.
    # Keep the lettering register flat so no stroke passes into the bevel.
    xs=(-2.06,-1.9,-1.57,-1.25,-.89,-.48,-.13,.23,.65,1.03,1.43,1.85,2.03)
    crest=(1.48,1.65,1.67,1.84,1.8,1.93,1.96,1.86,1.9,1.78,1.74,1.63,1.44)
    front=.205
    def row(h,depth,scale=1,wave=0):
        return [(x*scale,(h[i] if isinstance(h,tuple) else h)+wave*sin(4*x),depth)
                for i,x in enumerate(xs)]
    bands=[row(-.21,-.19),row(crest,-.19,.979),row(crest,.074,.979),
           row(tuple(h-.096 for h in crest),front),row(1.24,front,wave=.046),
           row(1.19,front,wave=.046),row(.57,front,wave=.031),
           row(.53,front,wave=.031),row(.18,front,wave=.023),row(-.21,front)]
    shades=('#D0C4A9','#FBF3DB','#F3EAD1','#F7EFD9','#E6D8BF','#F7EED7',
            '#E7DCC3','#F3E9D0','#E1D5BA')
    for a,b,col in zip(bands,bands[1:],shades):
        for i in range(1,len(xs)):
            m.quad(a[i-1],a[i],b[i],b[i-1],col)
    for i in (0,-1):
        for j in range(1,len(bands)-1):
            m.tri(bands[0][i],bands[j][i],bands[j+1][i],'#D4C6AD')
    letters('严谨朴实勤奋进取',0,.89,front+.012,.377,'#B13730',1.17,band=16)


def garden(m,blob,letters):
    # The lower return stair comes up on the left. Let the lawn follow the
    # diagonal edge of the walk, tapering to paving at its court-facing toe.
    edge=[(-8.96,3.07),(-8.96,3.96),(-8.67,4.40),(-7.37,5.38),
          (-5.6,6.72),(-5.06,6.91),(-4.39,6.77),(-3.91,5.16),(-4.33,3.07)]
    centre=(-6.57,.61,4.14)
    for i,(x,z) in enumerate(edge):
        u,v=edge[i-1]
        a,b=(u,.33,v),(x,.33,z)
        m.tri(centre,a,b,('#8CA254','#94A857','#92A75A')[i%3])
        m.quad(a,b,(x,.13,z),(u,.13,v),'#777F4F')
    with m.at(-6.87,.55,4.16,-.209):
        motto_stone(m,letters)

    # Trailing greenery on the retaining wall, above and behind the stone.
    for i in range(12):
        x=-8.72+.345*i
        drop=2.21+.26*cos(i*2.3)
        m.box(x,4.12-drop/2,3.22,.349,drop,.25,'#54703C')
        for j in range(5):
            y=4.06-drop*j/4
            blob(x,y,3.31,.28,.43,.21,('#638B48','#73914D','#5B7A39')[(i+j)%3],5)


def terrace(m,blob):
    """Stone facing, stair between the wall and the classroom wing, and a
    landing into the unrailed rear of the pavilion. Keep the old path below.
    """
    b=m.box
    top=4.70
    # Back ledge and the short retaining wall to the left of the curved base.
    b(.75,1.16,-2.51,19.45,6.68,5.63,'#958F7E')
    b(.75,4.58,-2.51,19.47,.24,5.64,CAP)
    b(-6.21,1.15,1.45,5.53,6.70,3.23,'#887D6F')
    b(-6.21,4.6,1.45,5.57,.2,3.39,CAP)
    for i in range(6):
        for j in range(4):
            left=max(-8.97,-8.97+1.75*(j-.5*(i%2)))
            right=min(-4.15,-8.97+1.75*(j+1-.5*(i%2)))
            if right>left:
                b((left+right)/2,.36+i*.75,3.087,right-left-.026,.723,.09,
                  ('#ACA08D','#AC9780','#B7A78C')[(i+j)%3])
    garden_rail(m,top)
    railing(m,(-8.91,top,2.92),(-8.91,top,-5.21))
    railing(m,(-8.91,top,-5.21),(10.29,top,-5.21))
    # One flight, seen immediately to the right of the pavilion in the
    # school's 2025 exam and 2026 festival photographs. No inferred doorway.
    n=14
    depth=9.66/n
    for j in range(n):
        h=top*(j+1)/n
        z=9.96-(j+.5)*depth
        b(8.27,h/2-.02,z,4.41,h+.04,depth+.016,'#928774')
        b(8.27,h-.06,z+.02,4.45,.12,depth+.02,('#BCB19C','#C5BAA6')[j%2])
    for x in (6.22,10.30):
        railing(m,(x,top/n,9.85),(x,top,.27))
        railing(m,(x,top,.27),(x,top,-5.21) if x>7 else (x-.82,top,.27))
    # Light notice board on the front and a low arc of clipped shrubs.
    b(-.75,2.34,5.75,2.44,1.43,.14,'#8B7755')
    b(-.75,2.34,5.83,2.27,1.27,.06,'#E4D9AA')
    for j in range(5):
        b(-.74,2.77-.18*j,5.872,1.2 if not j else 1.94,.045,.016,'#967D5B')
    for i in range(14):
        angle=(i-6.5)*.119
        with m.at(6.13*sin(angle),0,6.13*cos(angle),angle):
            b(0,.26,0,.76,.54,.78,'#AD9C84')
            blob(0,.74,0,.58,.48,.52,('#517B39','#608942','#759846')[i%3],6)
    for i in range(7):
        blob(-8.47+i*.57,5.06,2.24,.54,.58,.46,'#538037',6)


def shade_tree(m,blob):
    """Whitewashed trunk lower down, several leaders above the forecourt."""
    trunk='#685442'
    for i in range(8):
        t=i*pi/4
        def p(r,h):
            return r*cos(t),h,r*sin(t)
        m.beam(p(.95,.04),p(.48,2.42),.31,'#E2DFCD',6,r2=.27)
        m.beam(p(.48,2.42),p(.21,6.57),.28,trunk,6,r2=.24)
        h=9.24+(i%3)
        a=p(2.16,h)
        end=p(4.35,h+3.54)
        m.beam((0,4.59,0),a,.46,trunk,7,r2=.31)
        m.beam(a,end,.34,trunk,6,r2=.16)
        m.beam(a,p(5.22,h+1.89),.21,'#715A43',6,r2=.1)
        if i%2:
            for j in range(3):
                m.beam(p(2.22+.16*j,h),p(2.33+.15*j,h-2.4-j*.74),.048,'#71553D',4)
        blob(*end,3.65,3.12,3.29,('#4A713C','#527F44','#608944','#658D49')[i%4],8,.21)
    m.beam((0,-.23,0),(0,2.45,0),.98,'#E8E5D8',9,r2=.73)
    m.beam((0,2.45,0),(0,6.72,0),.73,trunk,9,r2=.54)
    blob(0,15.38,0,5.2,3.73,5.1,'#557E3E',9,.21)


def build(m,plate,blob,letters):
    state=getstate()
    # Origin is on the historical pavilion footprint. +z faces the courts.
    with m.at(196,22.17,232,.655+pi/2):
        plate([(-9.3,-5.55),(26.91,-5.55),(26.91,6.13),(20.8,10.11),
               (15.41,14.01),(8.22,17.50),(1.53,19.86),(-9.41,18.06)],
              -.012,-5.14,PAVING,'#AE9F88')
        terrace(m,blob)
        for i in range(1,6):
            m.box(4.2,-.003,3.1*i,26.98,.014,.039,'#968D80')
        for i in range(6):
            m.box(-7.6+4.04*i,-.004,9.2,.037,.015,12.8,'#968D80')
        m.group('13 - Green terraces')
        with m.at(13.76,0,4.81):
            m.beam((0,-.034,0),(0,.029,0),1.76,'#94836F',16)
            m.beam((0,.031,0),(0,.052,0),1.62,'#77774F',16)
            shade_tree(m,blob)
        m.group('23 - Pavilion and stone steps')
        garden(m,blob,letters)
    # Feather the .26 lip between the foot of the lawn and the lower walk.
    # Follow the slanted edge of the landing in ridge._pavilion and meet the
    # west edge of its 4.05-wide lane at the same two cross sections.
    a=(201.66,22.42,230+3.66/11)
    b=(203.975,22.42,230+5.975/11)
    c=(203.975,22.386,230)
    d=(203.975,22.215,226)
    e=(201.48,22.15,228.27)
    m.quad(a,b,c,e,PAVING)
    m.tri(c,d,e,PAVING)
    m.tri(d,(203.975,22.15,225.8),e,PAVING)
    m.tri(a,e,(201.66,22.15,a[2]),'#AE9F85')
    setstate(state)


def approaches(m,plate):
    """Walks from the two outside stairs to the main lane and the courts."""
    from relief import lane
    # The gallery landing, the pavilion and the road are three distinct
    # levels. Run the paving to the *skewed* edge of the road, then under it.
    with m.at(196,22.17,232,.655+pi/2):
        def row(x):
            d=24.12-.586*x
            y=.379-.00262*x
            return [(x,-.017,9.93),(x,-.009,11.16),
                    (x,y-.024,d-3.16),(x,y-.060,d)]
        for left,right in [(-7,5),(5,15.35)]:
            a,b=row(left),row(right)
            for j in range(3):
                m.quad(a[j],b[j],b[j+1],a[j+1],PAVING)
                for pts in (a,b):
                    u,v=pts[j:j+2]
                    m.quad(u,v,(v[0],-4,v[2]),(u[0],-4,u[2]),'#AE9F85')
    # A gentle crossfall continues past the old tree to the lower courts.
    # The lane is unobstructed even on the outside of the turn to block II.
    plate([(192.1,199.4),(195.1,186.2),(204.7,186.2),(205.2,197.4),
           (211.5,201.9),(223.2,201.9),(224.6,211.3),(212,211.5),(198.7,205.9)],
          22.205,21.81,'#C4B9A8','#AE9F85',shade_edges=0)
    lane(m,[(190.9,208.03,22.46),(196.8,203.2,22.43),(200.6,199.94,22.4),
            (200.75,190.1,22.3),(200.75,183.42,22.181)],4.58,'#CCBFA9',
         base=21.63,curb=False)
    lane(m,[(197.1,202.98,22.425),(202,203.6,22.39),(209,204.12,22.38),
            (219,204.8,22.391),(225.71,204.72,22.47)],4.13,'#CCBFA9',
         base=21.6,curb=False)
    # Keep a low lip at the coloured playing surface. A shallow perimeter
    # bevel replaces the tall vertical drop on all four approaches.
    for x,half in ((242,13.473),(277,17.275)):
        with m.at(x,0,177):
            def ring(r,y):
                return [(i*(half+r),y,j*(12.15+r)) for i,j in
                        ((-1,-1),(1,-1),(1,1),(-1,1))]
            low=ring(2.49,22.178)
            if x==242:
                for i in (0,3):
                    low[i]=(low[i][0],22.43,low[i][2])
            high=ring(-.006,22.518)
            middle=ring(.335,22.497)
            for a,b,color in ((low,middle,'#C5B6A4'),(middle,high,'#A29487')):
                for i in range(4):
                    m.quad(a[i-1],a[i],b[i],b[i-1],color)
            for i in range(4):
                m.quad(low[i-1],low[i],(low[i][0],21.93,low[i][2]),
                       (low[i-1][0],21.93,low[i-1][2]),'#AC9982')
