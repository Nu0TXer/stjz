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
    railing(m,(-8.91,top,2.92),(-4.95,top,2.92))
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


def build(m,plate,blob):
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
