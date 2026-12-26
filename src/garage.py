"""Track-side garage approach under the high footbridge.

Plan frame © OpenStreetMap contributors, ODbL 1.0. The branch point
comes from service way 527044174. The fall towards the bend is based on
the user's identification. Pier offsets, portal and grade are estimates.
"""
from math import sqrt, pi, ceil
from random import getstate, setstate, seed, uniform, choice
from relief import cross_sections

ROOT2=sqrt(2)
AXIS=651
HALF=4.37
PORTAL=297
WALL='#C5C2B5'
CREAM='#F1E9D3'
STEEL='#4A625E'
GOLD='#E5AB45'
ROAD='#797D7B'


def xy(t,u):
    # Along-track and across-track coordinates, in the same frame as courts._bank.
    return ((u+t)*.5,(u-t)*.5)


def cut(poly,i):
    """Include the open ramp cut as a second contour in the shelf triangulation."""
    # Splice the clockwise inner ring via a visible vertex, returning over the
    # same seam. Both seam faces are inside the fill, away from the opening.
    p=poly[i]
    ring=[xy(t,u) for t,u in [(324,657.5),(324,644.5),(243,644.5),
                             (243,657.5),(324,657.5)]]
    return poly[:i+1]+ring+[p]+poly[i+1:]


def _approach(m):
    # The first part of the turnout crosses the red roadside paving. Its
    # edge tapers into the divider at the beginning of the retaining wall.
    path=[(201,633,4.69),(205,641.7,4.67),(212,648,4.62),(219,650.45,4.53),
          (227,651,4.22),(235,651,3.74),(245,651,2.89),(256,651,1.93),
          (268,651,.94),(280,651,.12),(290,651,-.24),(297,651,-.32),
          (309,651,-.32),(322,651,-.32)]
    sections=cross_sections([(*xy(t,u),y) for t,u,y in path])
    def sample(i,d,h=0):
        x,y,z,nx,nz=sections[i]
        return (x+nx*d,y+h,z+nz*d)
    def along(i,f,d,h):
        return tuple(a+(b-a)*f for a,b in zip(sample(i,d,h),sample(i+1,d,h)))
    for i in range(len(path)-1):
        def strip(a,b,h,col,f=0,g=1):
            m.quad(along(i,f,a,h),along(i,g,a,h),along(i,g,b,h),along(i,f,b,h),col)
        strip(-HALF,HALF,0,ROAD if i<10 else ('#61676A','#424B51','#283943')[i-10])
        strip(-.062,.062,.032,GOLD)
        for side in [-1,1]:
            d=side*HALF
            strip(d*.896,d*.928,.035,CREAM)
            a,b=sample(i,d),sample(i+1,d)
            m.quad(a,b,(b[0],-1,b[2]),(a[0],-1,a[2]),'#807F77')
            if i==0:continue
            # The low kerb follows the grade. The retaining wall rises
            # relative to the dropping surface, with a level rail above.
            def top(j,delta,off=0):
                x,y,z=sample(j,side*(HALF+delta))
                return (x,max(3.31,y+.29)+off,z)
            A,B,C,D=top(i,0),top(i+1,0),top(i+1,.63),top(i,.63)
            m.quad(a,b,B,A,WALL if i<11 else '#465257')
            m.quad(A,B,C,D,CREAM)
            m.quad(C,D,(D[0],1.36,D[2]),(C[0],1.36,C[2]),'#A8A79B')
            if i==1:
                m.quad(A,D,(D[0],1.36,D[2]),(A[0],1.36,A[2]),WALL)
            if i>=11:continue
            for h in (.53,1.05):
                m.beam(top(i,.32,h),top(i+1,.32,h),.057,STEEL,4)
            n=ceil((path[i+1][0]-path[i][0])/4.6)
            for j in range(n):
                pt=[a+(b-a)*j/n for a,b in zip(top(i,.32,.51),top(i+1,.32,.51))]
                m.box(*pt,.122,1.14,.122,STEEL)
            if i>=6:
                # Amber reflectors on the inside faces above the kerb.
                for lo,hi in ((.13,.28),(.62,.77)):
                    v=side*(HALF-.027)
                    m.quad(along(i,lo,v,.21),along(i,hi,v,.21),
                           along(i,hi,v,.41),along(i,lo,v,.41),GOLD)
        if i in (4,8):
            for s in (-1,1):
                # Paired lane arrows face opposite directions.
                def point(f,w):
                    return along(i,f if s==1 else 1-f,s*2.12+w,.04)
                m.quad(point(.21,-.15),point(.6,-.15),point(.6,.15),point(.21,.15),CREAM)
                m.tri(point(.58,-.71),point(.84,0),point(.58,.71),CREAM)


def _portal(m):
    x,z=xy(PORTAL,AXIS)
    with m.at(x,0,z,pi/4):
        # Recess the throat beneath a planted lid, open under the lintel.
        width=2*(HALF+.65)
        m.box(8.94,3.26,0,18.6,.72,width,'#ACAFA5')
        m.box(9.06,3.61,0,17.25,.16,width-.38,'#86A557')
        # Ease the three exposed turf edges into the adjoining lawn.
        turf=[(.42,3.69,4.93),(17.72,3.69,4.93),(17.72,3.69,-4.93),(.42,3.69,-4.93)]
        toe=[(.42,2.96,7.67),(21.62,2.96,7.39),(21.62,2.96,-7.39),(.42,2.96,-7.67)]
        for j in range(3):
            m.quad(turf[j],toe[j],toe[j+1],turf[j+1],'#89AB59')
        for s in (-1,1):
            m.tri((.41,2.96,s*4.93),(.41,3.69,s*4.93),(.41,2.96,s*7.67),'#B9B4A0')
        m.box(-.04,3.63,0,1.04,1.39,width+.67,WALL)
        m.box(-.03,4.36,0,1.23,.16,width+.94,CREAM)
        m.box(17.58,1.25,0,.13,3.96,2*HALF,'#1E2D36')
        for s in (-1,1):
            m.box(-.04,1.36,4.84*s,1.16,4.07,1.02,WALL)
            m.box(-.64,1.19,4.79*s,.088,2.96,.76,'#38403F')
            for j in range(4):
                # Alternating bands wrap the face of each jamb.
                def stripe(u,h):
                    return (-.69,-.25+j*.68+h+u*.34,(4.45+u*.68)*s)
                m.quad(stripe(0,0),stripe(0,.31),stripe(1,.31),stripe(1,0),GOLD)
            for d in (1.31,5.4,10.23):
                m.box(d,2.84,s*2.21,.21,.13,1.63,'#F5E8BE')
        # A short linear drain at the foot of the incline.
        m.box(-1.06,-.265,0,.47,.049,8.43,'#465258')
        for k in range(-13,14):
            m.box(-1.06,-.237,k*.306,.44,.039,.049,'#9B9E92')
        # Simple parking symbol. Keep the number of entrances and height
        # restrictions unspecified, as neither can be read in the references.
        with m.at(-.69,3.70,0,-pi/2):
            m.box(0,0,0,1.77,1.79,.24,'#E3E2D5')
            m.box(0,0,.14,1.62,1.62,.12,'#23598A')
            for u,v,w,h in [(-.32,0,.2,1.18),(.04,.49,.73,.20),(.04,-.074,.73,.18),(.36,.20,.18,.54)]:
                m.box(u,v,.22,w,h,.061,'#FFF8E5')
        for s in (-1,1):
            m.box(-.60,3.65,s*2.14,.18,.54,1.6,'#354442')
            m.box(-.706,3.65,s*2.14,.10,.23,1.04,'#81C89B' if s==1 else '#DA795F')


def _plant(m,blob,tree):
    # Keep the portal sight line and the path along the track clear.
    state=getstate()
    seed(527044174)
    m.group('13 - Green terraces')
    for t,u,h in [(248,628,9.84),(289,629,10.1),(307,632,8.15),(315,665,8.88),
                  (325,637,7.48),(229,665,6.04)]:
        x,z=xy(t,u)
        tree(x,2.89,z,h)
    for a,b,u,y in ((225,257,661,3.14),(283,301,661,3.14),(296,318,641,3.22),
                    (261,280,631,3.04),(304,319,652,3.82),(316,324,661,3.11)):
        for i in range(a,b,2):
            x,z=xy(i+uniform(-.4,.4),u+uniform(-.62,.62))
            h=uniform(.82,1.57)
            blob(x,y+.26,z,h*1.16,h,h,choice(['#52824A','#5A8E4A','#739957','#81A94E']),6)
    setstate(state)
    m.group('01 - Terrain')


def build(m,plate,blob,tree):
    m.group('01 - Terrain')
    # Slope-side and track-side verges are separate solids. Keep the corridor
    # between them clear all the way into the recessed portal.
    def verge(poly,level=2.98):
        plate([xy(t,u) for t,u in poly],level,1.22,'#8BAE5E','#8A917A',shade_edges=0)
    verge([(206,618),(328,613),(328,644.6),(220,644.6),(213,641),(206,636)])
    verge([(216,667),(220,657.4),(328,657.4),(328,687),(216,687)])
    verge([(322,644.5),(328,644.5),(328,657.5),(322,657.5)])
    # Cross-wall downstream of the branch, joining the edge of the footpath.
    x,z=xy(215.9,663.27)
    with m.at(x,0,z,pi/4):
        m.box(0,2.17,0,1.31,2.15,10.86,'#A19A89')
        m.box(0,3.27,0,1.44,.25,11.05,CREAM)
        m.box(0,4.48,0,.1,.11,10.86,STEEL)
        for j in range(6):m.box(0,3.94,2.1*(j-2.5),.11,1.16,.11,STEEL)
    _approach(m)
    _portal(m)
    _plant(m,blob,tree)
