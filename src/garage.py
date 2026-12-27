"""Track-side garage approach under the high footbridge.

Plan frame © OpenStreetMap contributors, ODbL 1.0. The branch point
comes from service way 527044174. The fall towards the bend is based on
the user's identification. Pier offsets, portal and grade are estimates.
"""
from math import pi
from random import getstate, setstate, seed, uniform, choice
from relief import cross_sections

from trackside import xy, mix, lift, _post_rail

AXIS=651
HALF=4.37
PORTAL=302
WALL='#C5C2B5'
CREAM='#F1E9D3'
STEEL='#4A625E'
GOLD='#E5AB45'
ROAD='#797D7B'


APPROACH=[
    (201,634,4.69),(204.6,640.7,4.66),(211.5,645.8,4.59),
    (219,647.4,4.49),(228,648.2,4.17),(240,649.7,3.45),(252,AXIS,2.55),
    (268,AXIS,1.31),(282,AXIS,.34),(294,AXIS,-.18),(PORTAL,AXIS,-.32),
    (314,AXIS,-.32),(324,AXIS,-.32),
]


def cut(poly,i):
    """Inset only the part where the ramp falls through the grass stratum."""
    p=poly[i]
    ring=[xy(t,u) for t,u in [(325,657.5),(325,644.5),(253,644.5),
                             (253,657.5),(325,657.5)]]
    return poly[:i+1]+ring+[p]+poly[i+1:]


def _approach(m):
    # Taper the deflection before running parallel to the line of the track.
    frames=cross_sections([(*xy(t,u),y) for t,u,y in APPROACH])
    door=next(i for i,row in enumerate(APPROACH) if row[0]==PORTAL)
    for i in range(len(frames)-1):
        def along(f,d,h=0):
            def apex(idx):
                x,y,z,nx,nz=frames[idx]
                return x+nx*d,y+h,z+nz*d
            return mix(apex(i),apex(i+1),f)

        def strip(a,b,h,col,f=0,g=1):
            m.quad(along(f,a,h),along(g,a,h),along(g,b,h),along(f,b,h),col)

        strip(-HALF,HALF,0,ROAD if i<door-1 else
              ('#696C6A','#50595C','#303D44')[i-door+1])
        strip(-.062,.062,.032,GOLD,.56 if i==0 else 0)
        for s in (-1,1):
            d=s*HALF
            a,b=along(0,d),along(1,d)
            m.quad(a,b,(b[0],-1,b[2]),(a[0],-1,a[2]),'#807F77')
            if i==0 and s==-1:
                continue
            # Each kerb starts where its own edge leaves the main road.
            first=0 if s==1 else 1
            f=(.49 if s==1 else .82) if i==first else 0
            strip(d*.896,d*.928,.035,CREAM,f)
            def top(j,delta,off=0):
                def corner(k):
                    x,y,z=along(k,d+s*delta)
                    return (x,max(3.52,y+.30)+off,z)
                return mix(corner(0),corner(1),j)
            A,B,C,D=top(f,0),top(1,0),top(1,.66),top(f,.66)
            a=along(f,d)
            m.quad(a,b,B,A,WALL if i<door else '#465257')
            m.quad(A,B,C,D,CREAM)
            m.quad(C,D,(D[0],1.27,D[2]),(C[0],1.27,C[2]),'#9D9A87')
            if i==first:
                m.quad(A,D,(D[0],1.27,D[2]),(A[0],1.27,A[2]),WALL)
            if i>=door:
                continue
            _post_rail(m,top(f,.32),top(1,.32),STEEL,2.86,(.55,1.14),.052,i==door-1)
            if i>=6:
                # Brushed concrete panels, reflectors and a low kerb
                # make the changing height of the wall readable.
                v=s*(HALF-.033)
                m.quad(along(0,v,.02),along(1,v,.02),
                       along(1,v,.165),along(0,v,.165),'#8C8F85')
                for lo,hi in ((.13,.245),(.62,.735)):
                    m.quad(along(lo,v,.24),along(hi,v,.24),
                           along(hi,v,.415),along(lo,v,.415),GOLD)
                for j in (0,.5):
                    m.beam(along(j,v,.18),top(j,-.033,-.08),.022,'#989886',4)
        if i in (4,8):
            # Opposing arrows, with the right-hand lane entering the garage.
            for s in (-1,1):
                def arrow(f,w):
                    return along(f if s==1 else 1-f,s*2.12+w,.04)
                m.quad(arrow(.21,-.15),arrow(.6,-.15),arrow(.6,.15),arrow(.21,.15),CREAM)
                m.tri(arrow(.58,-.71),arrow(.84,0),arrow(.58,.71),CREAM)
        if 5<=i<8:
            for j in range(4):
                f=(j+.5)/4
                for d in (-1,1):
                    strip(d*.25,d*3.76,.022,'#939893',f-.009,f+.009)


def _cover(m):
    # A pale-edged curved cover behind the mouth follows the light outline
    # in the overhead view. Stop at the bend, without inventing a car park.
    spans=[(301.85,651),(309,651),(317.8,651),(322.3,651.6),(326.4,653.4),
           (329.5,656.7),(331.2,661.1),(331.3,667.1)]
    frames=cross_sections([(*xy(t,u),3.65) for t,u in spans])
    prev=None
    for i,(x,y,z,nx,nz) in enumerate(frames):
        def at(d,h):
            return x+nx*d,y+h,z+nz*d
        # Below the bend a backing wall closes the undercroft in shadow.
        row=[at(-5.13,-.75),at(-5.13,.27),at(-4.68,.27),at(-4.68,-.02),
             at(0,.83),at(4.68,-.02),at(4.68,.27),at(5.13,.27),at(5.13,-.75)]
        if prev:
            for j,col in enumerate(('#BABAAE','#F2F0E3','#ABAAA0','#845346',
                                    '#6F453B','#ABA698','#EAE8DC','#C7C7BB')):
                m.quad(prev[j],row[j],row[j+1],prev[j+1],col)
            # Sheet-metal battens cross the ridged cover. The short upstands
            # on either side and end trim keep it distinct from the ramp.
            for end in (3,5):
                for j in range(4):
                    a=mix(prev[4],row[4],j/4)
                    b=mix(prev[end],row[end],j/4)
                    m.beam(lift(a,.024),lift(b,.024),.049,'#6D4A40',4)
                if i==len(frames)-1:
                    m.beam(lift(row[end],.071),lift(row[4],.071),.132,'#E5E1CF',5)
            m.beam(lift(prev[4],.044),lift(row[4],.044),.093,'#AD725F',5)
            if i>=4:
                for side in (0,-1):
                    m.quad(prev[side],row[side],lift(row[side],-1.12),lift(prev[side],-1.12),WALL)
        if i in (0,len(frames)-1):
            x0,y0,z0=row[0]
            for a,b in zip(row[1:7],row[2:8]):
                if a[0]!=b[0] or a[2]!=b[2]:
                    m.quad(a,b,(b[0],y0-.2,b[2]),(a[0],y0-.2,a[2]),WALL)
        prev=row


def _portal(m):
    _cover(m)
    x,z=xy(PORTAL,AXIS)
    with m.at(x,0,z,pi/4):
        width=2*(HALF+.65)
        # This flat soffit is the actual ceiling. The canopy rises above it.
        m.box(7.76,3.21,0,16.08,.62,width,'#ACAFA5')
        m.box(-.04,3.63,0,1.04,1.39,width+.67,WALL)
        m.box(-.03,4.36,0,1.23,.16,width+.94,CREAM)
        m.box(15.37,1.25,0,.13,3.96,2*HALF,'#1E2D36')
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
    for t,u,h in [(245.5,637.32,8.76),(284,630,12.7),(307,631,9.8),
                  (300,668,12.35),(317,672.1,8.3),(289,664,10.6),
                  (248.2,664,9.7),(262,666.5,6.5)]:
        x,z=xy(t,u)
        tree(x,2.9,z,h)
    for a,b,u,y in ((241,257,661,3.01),(284,321,660.7,3.10),(296,321,641,3.16),
                    (261,280,633,3.04),(317,323,667,3.25),(324,338,668.9,3.13),(246,253,672,3.11)):
        for i in range(a,b,2):
            x,z=xy(i+uniform(-.38,.38),u+uniform(-.36,.36))
            h=uniform(.82,1.47)
            blob(x,y+.26,z,h*1.16,h,h,choice(['#52824A','#5A8E4A','#739957','#81A94E']),6)
    setstate(state)
    m.group('01 - Terrain')


def build(m,plate,blob,tree):
    m.group('01 - Terrain')
    # Split the turf along the ramp. The sides sit within the wall
    # thickness, leaving neither a green shelf in the road nor a slit.
    def verge(poly,level=2.98):
        plate([xy(t,u) for t,u in poly],level,1.22,'#8BAE5E','#8A917A',shade_edges=0)
    verge([(210,617),(289,610),(328,614),(328,644.46),(252,644.46),
           (240.8,643.05),(228,641.61),(219,640.69),(212,639.02)])
    verge([(237.5,656.23),(252,657.52),(327.5,657.52),(327.5,680),
           (313,690),(237.5,690)])
    verge([(324,643.92),(327.98,643.92),(327.98,657.95),(324,657.95)])
    _approach(m)
    _portal(m)
    _plant(m,blob,tree)
