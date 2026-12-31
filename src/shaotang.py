"""Shaotang staff housing. The parallel rear wings and the arcade have
different axes. See docs/西校区与山海.md for the cross-check and limits.
"""
from math import sin, cos, pi, atan2, hypot

CHALK = '#F1EADB'
LINTEL = '#F8F4E9'
TILE = '#C56A46'
GLASS = '#42636E'


def _facade(m,x,y,z,w,h,color):
    m.quad((x-w/2,y,z),(x+w/2,y,z),(x+w/2,y+h,z),(x-w/2,y+h,z),color)


def _rear(m,w,d,balconies):
    """Straight residential return with a flat end and a red perimeter eave."""
    box=m.box
    box(0,10,0,w,19.48,d,CHALK)
    box(0,.2,0,w+.34,.42,d+.33,'#BEB6A4')
    for i in range(4):
        y=.3+i*4.86
        for sign in (-1,1):
            z=(d/2+.06)*sign
            for j in (-1,0,1):
                box(j*w*.295,y+2.66,z,w*.20,2.46,.16,GLASS)
            box(0,y+4.27,z,w+.31,.19,.35,LINTEL)
            x=sign*(w/2+.075)
            for j in range(5):
                a=d*(.419-j*.205)
                box(x,y+2.62,a,.19,2.76,d*.139,GLASS)
                box(x+sign*.119,y+2.62,a,.078,2.75,.094,'#A0ADA9')
                if sign==1 and balconies:
                    box(x+1.01,y+.13,a,2.36,.28,3.83,LINTEL)
                    box(x+2.1,y+.72,a,.18,1.1,3.81,CHALK)
                    for s in (-1,1):
                        box(x+1.03,y+.72,a+1.82*s,2.09,1.1,.16,CHALK)
                    box(x+2.1,y+1.32,a,.24,.13,3.91,LINTEL)
                    box(x+.47,y+2.96,a-2.22,.91,.81,1.17,'#C2C5BF')
            box(x,y+4.27,0,.29,.16,d+.24,LINTEL)
    box(0,19.61,0,w+.49,.4,d+.47,LINTEL)
    box(0,19.9,0,w-.85,.31,d-.89,'#BBC0AE')
    for s in (-1,1):
        a,b=w/2+.33,d/2+.33
        m.quad((s*a,19.81,-b),(s*a,19.81,b),(s*(a-1.64),20.84,b-1.64),
               (s*(a-1.64),20.84,-b+1.64),TILE)
        m.quad((-a,19.81,b*s),(a,19.81,b*s),(a-1.64,20.84,s*(b-1.64)),
               (-a+1.64,20.84,s*(b-1.64)),TILE)
        box(0,20.44,s*(b-1.64),w-2.48,.93,.18,LINTEL)
        box(s*(a-1.64),20.44,0,.18,.93,d-2.47,LINTEL)


def build(m,plate,way):
    # This short spur is inferred from the opening and the mapped fork.
    way([(121,257),(116.14,263.92),(113.43,271.1),(110.18,279.63)],3.88,17.24,'#D3C9B2')
    with m.at(117,17.04,299,.53),m.scaled(1,1.08,1):
        plate([(-21.89,26.97),(-21.89,-9.1),(-12.8,-23),(12,-14.8),
               (26.97,-5.4),(26.97,24.6),(12.84,24.6),(11.62,5.76),
               (-5.83,4.92),(-5.83,26.97)],.28,-4,'#CDC4AE','#A9A28C',shade_edges=6)
        for x,z,w,d,visible in [(-13.75,9.24,14.43,34.09,False),(20.24,12.71,12.39,21.77,True)]:
            with m.at(x,0,z):
                _rear(m,w,d,visible)
        # The slot between the rear wings stays open to the wooded bank.
        m.box(2.98,.28,.51,17.74,.11,8.38,'#C7BDAA')
        m.box(2.84,.16,10.16,3.81,.15,12.19,'#C5BDA8')
        m.box(2.84,.14,16.26,16.46,.15,2.79,'#C5BDA8')
    # +z here points toward the photographer, east-southeast. The small
    # round roof, two curved ends and rear wing tips constrain this turn.
    with m.at(107.2,17.04,287.5,2.78),m.scaled(1,1.08,1):
        # Keep the diagonal link behind the arc. The courtyards open along
        # different axes, so using a single rectangular spine cuts the loggias.
        plate([(4.9,-19.3),(12.6,-16.8),(25.24,-4.8),(25.24,.68),
               (12.8,.68),(10.21,-6.88),(-10.21,-6.88),(-12.8,.68),
               (-22.08,.79),(-23.3,-1.2),
               (-15.42,-3.91),(-7.84,-9.8),(-1.88,-14.05)],
              19.65,.19,'#C5C4B3',CHALK,shade_edges=0)
        plate([(-23.3,-1.2),(-22.4,3.2),(-25.1,10.8),(-30.68,10.43)],
              19.63,.19,'#C5C4B3',CHALK,shade_edges=0)
        for x,z,X,Z in [(-23.3,-1.2,-15.42,-3.91),(-15.42,-3.91,-7.84,-9.8),
                        (-7.84,-9.8,-1.88,-14.05),(12.6,-16.8,25.24,-4.8)]:
            span=hypot(X-x,Z-z)
            with m.at((x+X)/2,0,(z+Z)/2,atan2(z-Z,X-x)):
                n=round(span/4.15)
                for i in range(4):
                    y=.31+4.86*i
                    m.box(0,y+.41,-.11,span+.13,.24,.35,LINTEL)
                    for j in range(n):
                        u=span*((j+.5)/n-.5)
                        m.box(u,y+2.62,-.06,span/n*.64,2.67,.18,GLASS)
                        m.box(u,y+2.62,-.16,.13,2.67,.072,'#9EB5AD')
                m.box(0,19.77,-.12,span+.15,.47,.54,TILE)
        plate([(-25.5,-3.7),(25.5,-4.4),(25.5,17.06),(22.4,21.31),
               (10.6,21.31),(5,23.89),(-7.2,23.89),(-22.5,21.29),(-25.51,17.07)],
              .28,-.42,'#D5C9B0','#BAAF99',shade_edges=0)
        for j in range(6):
            m.box(0,.298,9.7+j*2.42,9.17,.022,.077,'#ADAA96')
        with m.at(-3.34,0,-4.32):
            _front(m)


def _front(m):
    box=m.box
    def drum(x,z,low,high,radius,color):
        m.beam((x,low,z),(x,high,z),radius,color,24)
    # Inner court in the photograph captioned 「金中绍唐楼」. The terrace
    # above the low front bay meets the bottom of the glazed stair drum.
    with m.at(0,0,6.21):
        box(3.34,2.36,-2.68,25.65,4.71,13.81,CHALK)
        box(3.34,4.91,.07,25.69,.43,8.74,LINTEL)
        box(3.34,5.15,.07,25.45,.06,8.55,'#93A1A0')
        box(3.34,4.96,-6.13,20.67,.38,4.17,LINTEL)
        box(3.34,2.73,4.26,20.03,3.76,.14,'#47737B')
        for i in range(-4,5):
            box(3.34+2.47*i,2.78,4.34,.14,3.87,.07,'#99B2AB')
            box(3.34+2.47*i,5.237,.06,.073,.031,8.6,CHALK)
        box(3.34,3.83,4.34,20,.081,.07,'#AAC6BF')
        box(3.34,.54,4.81,5.56,.42,1.28,'#BCB39F')
        box(3.34,.38,5.46,6.28,.23,1.11,'#CDC6B2')

        # Distinguish the three open galleries and the square openings at
        # roof level. Only the thin floor plates span the full walking width.
        for level in range(1,5):
            y=.32+4.86*level
            for i in range(14):
                def point(j,r,h):
                    a=(j-7)*.103
                    return 3.34+r*sin(a),y+h,11.62-r*cos(a)
                for h in (-.38,0):
                    m.quad(point(i,16,h),point(i+1,16,h),
                           point(i+1,20,h),point(i,20,h),LINTEL)
                for r in (16,20):
                    m.quad(point(i,r,-.38),point(i+1,r,-.38),
                           point(i+1,r,0),point(i,r,0),CHALK)
                for lo,hi,r,col in ((0,1.07,16,CHALK),(.97,1.13,15.95,'#D1C4A9'),
                                    (0,1.07,16.35,LINTEL)):
                    m.quad(point(i,r,lo),point(i+1,r,lo),
                           point(i+1,r,hi),point(i,r,hi),col)
                m.quad(point(i,15.95,1.13),point(i+1,15.95,1.13),
                       point(i+1,16.35,1.13),point(i,16.35,1.13),CHALK)
                if level==4:
                    m.quad(point(i,16,2.45),point(i+1,16,2.45),
                           point(i+1,17.44,2.45),point(i,17.44,2.45),CHALK)
                    m.quad(point(i,16,2.24),point(i+1,16,2.24),
                           point(i+1,17.44,2.24),point(i,17.44,2.24),LINTEL)
                    # Leave the parapet windows open to the sky.
                    m.quad(point(i,16,2.24),point(i+1,16,2.24),
                           point(i+1,16,2.45),point(i,16,2.45),CHALK)
                if i%2==0:
                    x,_,z=point(i,16.63,0)
                    h=2.36 if level==4 else 4.86
                    box(x,y+h/2,z,.72,h,.84,CHALK)
                # Deep glazing follows the outside of each arc. Preserve
                # the open slit behind the roof parapet on the top level.
                if level<4:
                    for lo,hi,colour in [(0,1.04,CHALK),(1.04,3.73,GLASS),(3.73,4.86,LINTEL)]:
                        m.quad(point(i,19.82,lo),point(i+1,19.82,lo),
                               point(i+1,19.82,hi),point(i,19.82,hi),colour)
                    m.quad(point(i,19.75,.94),point(i+.12,19.75,.94),
                           point(i+.12,19.75,3.79),point(i,19.75,3.79),CHALK)
                    m.quad(point(i,19.74,3.11),point(i+1,19.74,3.11),
                           point(i+1,19.74,3.21),point(i,19.74,3.21),'#97B3B3')
        box(3.34,19.67,-10.42,20.67,.255,5.24,'#C6B7A1')
        # Recessed green-blue glass blocks behind the central white uprights.
        with m.at(3.34,-.257,0),m.scaled(.856,1.05,.86):
            drum(0,-2.2,5.17,22.5,4.86,CHALK)
            drum(0,-2.2,22.42,22.94,5.14,LINTEL)
            drum(0,-2.2,22.88,23.26,5.65,CHALK)
            drum(0,-2.2,23.24,23.49,5.81,TILE)
            drum(0,-2.2,19.49,19.78,5.01,LINTEL)
            for i in range(14):
                with m.at(0,0,-2.2,i*pi/7):
                    box(0,22.18,4.82,.44,.87,.45,LINTEL)
            m.beam((0,21.14,2.56),(0,21.14,2.71),.78,'#CFC6B2',16)
            for i in range(5):
                for j in range(15):
                    x,z=(i-2)*.738,2.795-.055*(i-2)**2
                    _facade(m,x,5.42+.916*j,z,.745,.928,
                            ('#599CA9','#468A99','#75B6C1','#498394')[(i*3+j+j//3)%4])
            for i in range(6):
                box((i-2.5)*.738,12.3,2.78-.045*(i-2.5)**2,.076,13.95,.185,'#C1D6CC')
            for i in range(16):
                box(0,5.42+i*.916,2.827,3.75,.054,.052,'#C1D6CC')
            for s in (-1,1):
                box(s*1.957,12.3,2.54,.21,14.23,.66,CHALK)
        for s in (-1,1):
            box(3.34+s*2.26,5.69,4.15,.14,1.08,.14,'#7B8983')
            box(3.34+s*10.06,5.69,4.15,.14,1.08,.14,'#7B8983')
        box(3.34,6.19,4.15,20.32,.117,.127,'#738883')
    # The forecourt is screened by low planting in the photograph.
    # Keep the strip between the central steps and the apron open.
    for side in (-1,1):
        x=3.34+side*7.75
        box(x,.572,16.41,4.24,.59,6.57,'#B4A38C')
        box(x,.864,16.41,4.41,.13,6.71,'#D7C7AF')
        box(x,.914,16.41,4.07,.13,6.41,'#79934B')
        for i in range(4):
            for j in (-1,1):
                z=14.08+i*1.54
                u=x+j*.91
                h=1.689+.377*cos(i*2.1+j+side)
                m.beam((u,.91,z),(u,h,z),.86,'#4D7947',7,.98)
                m.beam((u,h,z),(u,h+.47,z),.98,'#77A154',7,.525)
    # Round glazed bays project from the straight residential wings.
    for x,width,rear,front in [(-15.64,12.8,3.76,24.07),(22.32,12.8,3.76,24.07)]:
        length=front-rear-3.67
        with m.at(x,.31,rear+length/2):
            end=length/2
            box(0,9.72,0,width,19.44,length,CHALK)
            drum(0,end-.95,0,19.48,4.61,CHALK)
            for k in range(4):
                y=4.86*k
                drum(0,end-.95,y+1.52,y+4.14,4.77,GLASS)
                for a in (-1.13,-.44,.44,1.13):
                    box(sin(a)*4.8,y+2.8,end-.95+cos(a)*4.8,.54,2.71,.59,CHALK)
                _facade(m,0,y+1.26,end+.09,width-.96,2.39,GLASS)
                for side in (-1,1):
                    box(side*3.62,y+1.3,end+2.05,.29,.18,.42,LINTEL)
                    box(side*5.22,y+2.79,end+.16,.14,2.88,.16,'#B1BDB1')
                    box(side*5.22,y+1.33,end+.22,2.22,.17,.35,LINTEL)
                for side in (-1,1):
                    u=(width/2+.09)*side
                    for j in range(3):
                        box(u,y+2.75,(j-1)*length/3,.23,2.64,length*.23,GLASS)
                    box(u,y+.95,0,.61,.36,length-.29,LINTEL)
            # A shallow red strip runs around the flat roof and turns the
            # corners above the rounded bays. Thin bands shade each storey.
            box(0,19.57,0,width+.42,.53,length+.65,LINTEL)
            box(0,19.91,0,width-.88,.45,length-.48,'#C6B7A1')
            for s in (-1,1):
                u=s*(width*.5+.31)
                v=s*(end+.43)
                m.quad((u,19.81,-end-.43),(u,19.81,end+.43),
                       (u-s*1.58,20.87,end-1.15),(u-s*1.58,20.87,-end+1.15),TILE)
                m.quad((-width*.5-.31,19.81,v),(width*.5+.31,19.81,v),
                       (width*.5-1.27,20.87,v-s*1.58),(-width*.5+1.27,20.87,v-s*1.58),TILE)
                box(u-s*1.58,20.49,0,.123,.84,length-2.24,CHALK)
                box(0,20.49,v-s*1.58,width-2.52,.84,.123,CHALK)
            drum(0,end-.95,19.43,19.82,5.019,LINTEL)
            for i in range(12):
                def radial(t,r,y):
                    a=(t-6)*pi/12
                    return sin(a)*r,y,end-.95+cos(a)*r
                m.quad(radial(i,5.055,19.82),radial(i+1,5.055,19.82),
                       radial(i+1,3.45,20.872),radial(i,3.45,20.872),TILE)
                for k in range(4):
                    y=4.86*k
                    for h,col in ((1.45,CHALK),(4.12,LINTEL)):
                        m.quad(radial(i,4.83,y+h),radial(i+1,4.83,y+h),
                               radial(i+1,4.83,y+h+.14),radial(i,4.83,y+h+.14),col)
            drum(0,end-.95,19.76,20.86,3.46,'#CFC8B6')
            # Small vents align along the otherwise open roof terraces.
            for f in (-.31,.31):
                z=length*f
                u=width*.297
                m.beam((u,20,z),(u,22.61,z),.098,CHALK,6)
                m.beam((u,22.61,z),(u+.42,22.61,z),.098,CHALK,6)
                m.beam((u+.42,22.61,z),(u+.42,22.31,z),.098,CHALK,6)
            if x<0:
                # Staggered balconies are visible only on this outer wall.
                for i in range(2):
                    z=end-3.73-i*5.69
                    u=-width*.5
                    for k in range(4):
                        y=k*4.86+.24
                        box(u-.93,y,z,2.1,.26,3.54,LINTEL)
                        box(u-1.91,y+.58,z,.21,1.06,3.54,CHALK)
                        for s in (-1,1):
                            box(u-.93,y+.58,z+s*1.677,2.1,1.06,.18,CHALK)
                        box(u-1.913,y+1.15,z,.245,.097,3.55,'#AE9C8A')
                        box(u-.35,y+2.74,z-1.995,.98,.82,1.22,'#DADED9')
                        box(u-.854,y+2.74,z-1.995,.062,.625,.82,'#8C9A96')
