"""The inner entrance seen from the stair landing in the school's 2026 Q&A.
Also checked against the April dismissal clip and September welcome image.
Pillar proportions, planting distances and the grade are illustrative.
Only the legible lower plaques are inscribed.
"""
from math import cos, sin, pi, hypot, atan2
from random import getstate, setstate, seed


def _globe(m,x,y,z,r,color):
    for j in range(4):
        def p(i,k):
            a=i*pi/4
            b=(k-2)*pi/4
            return x+r*sin(a)*cos(b),y+r*sin(b),z+r*cos(a)*cos(b)
        for i in range(8):
            if j:
                m.tri(p(i,j),p(i+1,j),p(i+1,j+1),color)
            if j!=3:
                m.tri(p(i,j),p(i+1,j+1),p(i,j+1),color)


def _tiles(m):
    """Four swept faces, curved terminal tiles and a glazed ball finial."""
    cap='#FFB742'
    tip=(0,5.44,0)
    for side in range(4):
        with m.at(0,0,0,side*pi/2):
            w,d=(2.14,1.67) if side%2==0 else (1.67,2.14)
            def eave(t):
                return t*w,4.38+.39*t**4,d
            def mid(t):
                return t*w*.56,4.75+.26*t**4,d*.56
            for j in range(10):
                a,b=(j-5)/5,(j-4)/5
                tile=('#E89231','#E89C3C')[j%2]
                m.tri(tip,mid(a),mid(b),tile)
                m.quad(mid(a),eave(a),eave(b),mid(b),tile)
                m.beam(mid(a),eave(a),.088,cap,5)
                m.beam(eave(a),eave(b),.09,cap,4)
                x,y,z=eave(a)
                m.beam((x,y,z-.07),(x,y-.02,z+.072),.106,'#F2B559',6)
                m.tri((0,4.18,0),eave(b),eave(a),'#EDD9B3')
            m.beam(tip,mid(1),.082,cap,4)
            m.beam(eave(1),(w+.065,5.01,d+.05),.092,cap,4,r2=.041)
    m.beam((0,5.32,0),(0,5.62,0),.19,'#C6832E',8,r2=.14)
    _globe(m,0,5.74,0,.19,cap)


def _post(m,sign,letters):
    b=m.box
    stone='#D9B19B'
    trim='#E1C4AC'
    bronze='#60554D'
    b(0,2.04,0,1.98,4.16,1.64,stone)
    b(0,.16,0,2.06,.35,1.74,trim)
    b(0,4.13,0,2.37,.28,2.06,trim)
    b(0,4.33,0,2.81,.15,2.37,'#CEB595')
    # Bronze frames, wall-mounted twin lamp sockets and spherical glass.
    b(0,3.965,0,2.21,.108,1.9,'#B38C73')
    for y,h in ((2.66,.69),(1.84,.83)):
        b(0,y,.856,1.18,h,.09,bronze)
        tint=('#75563D' if sign<0 else '#594B41') if y>2 else ('#A7A694' if sign<0 else '#D3B697')
        b(0,y,.912,1.114,h-.066,.03,tint)
        for x in (-.51,.51):
            for side in (-1,1):
                b(x,y+side*(h*.5-.076),.933,.035,.035,.018,'#DFC190')
    if sign<0:
        for row,y in [('广东省国家级',1.99),('示范性普通高中',1.78)]:
            letters(row,0,y,.938,.144,'#3B332B',1.01,band=21)
    else:
        letters('全国文明校园',0,1.895,.938,.169,'#AC2923',1.02,band=20)
    b(0,3.125,1,.78,.075,.105,'#AF9060')
    b(0,3.185,.935,.139,.274,.25,bronze)
    for x in (-.32,.32):
        m.beam((x,3.11,1.035),(x,3.30,1.035),.12,bronze,7,r2=.167)
        _globe(m,x,3.518,1.035,.278,'#FFF2D9')
    _tiles(m)
    # Suspended pink stone flower boxes, dark soil and flowering shrubs.
    mid=sign*.25
    b(mid,.405,1.08,1.85,.55,.73,stone)
    b(mid,.687,1.08,1.69,.033,.59,'#674836')
    for k in range(5):
        x,z=mid+(k-2)*.337,1.09+.08*(k%2)
        h=(1.03,1.23,1.11,1.26,1.075)[k]
        m.beam((x,.697,z),(x,h,z),.066,'#506032',4)
        m.beam((x,h-.24,z),(x,h,z),.23,('#355D38','#476C37')[k%2],5,r2=.152)
        if k!=2:
            m.beam((x,h-.084,z+.093),(x-.044,h+.078,z+.131),.103,'#B73339',5,r2=.058)
    # Compressed lattice, operator housing and small rollers at both edges.
    with m.at(-sign*1.03,.074,.666):
        for k in range(4):
            x=-sign*k*.145
            b(x,.99,0,.057,1.75,.23,'#ACA99E')
            for y in (.49,1.27):
                for s in (-1,1):
                    m.beam((x,y-.36*s,.165),(x-sign*.145,y+.36*s,.165),.032,'#D6CDB8',3)
        b(-sign*.651,.939,0,.29,1.57,.42,'#84847D')
        b(-sign*.69,1.23,.235,.203,.19,.05,'#AC5842')
        for k in (0,2,4):
            m.beam((-sign*.16*k,.124,0),(-sign*.16*k,.124,.2),.103,'#473C32',6)


def _screen(m,a,b,bays,low=4.64):
    """Short stepped bays on the uphill side of the curving vehicle lane."""
    x,z,y=a
    dx,dz,dy=(v-u for u,v in zip(a,b))
    w=hypot(dx,dz)/bays
    for k in range(bays):
        t=(k+.5)/bays
        floor=y+t*dy
        with m.at(x+t*dx,floor,z+t*dz,-atan2(dz,dx)):
            m.box(0,(low-floor)/2,0,w+.01,floor-low,.72,'#ADA18E')
            m.box(0,.325,0,w+.012,.655,.416,'#A3583B')
            for h in (.199,.432,.658):
                m.box(0,h,0,w,.021,.423,'#CB9172')
            m.box(0,.72,0,w+.028,.113,.493,'#E4CDAC')
            for j in range(7):
                m.box((j-3)*w/8,1.482,0,.132,1.43,.154,('#94512E','#A95B2B')[j%2])
            for side in (-1,1):
                m.box(side*(w/2-.082),1.165,0,.19,2.35,.44,'#E1D3BA')
            m.box(0,2.182,0,w,.161,.459,'#F1DABE')
            m.box(0,2.31,0,w+.079,.134,.87,'#9E572B')
            for side in (-1,1):
                m.quad((-w*.5,2.34,.476*side),(w*.5,2.34,.476*side),
                       (w*.5,2.598,0),(-w*.5,2.598,0),'#CE7B2D')
                # The lower outer bays read as a continuous glazed ridge.
                if side==1 or floor>=14:
                    for j in range(10):
                        u=(j-4.5)*w/10
                        m.beam((u,2.598,0),(u,2.343,.486*side),.072,'#EB9F3D',4)
            m.box(0,2.607,0,w+.07,.113,.17,'#EEAA45')


def boundary(m):
    # The return behind the inscription is obscured by the banyan. Follow
    # the inner edge of the driveway, allowing for the full width of its bend.
    # Turn back along the library bank, leaving the tunnel street clear.
    line=[(286.58,277,9.23),(300.86,277,9.23),(302.7,272.83,9.93),
          (312.87,267.52,11.69),(319.43,264.26,13.12),(324.4,264.70,14.02)]
    _screen(m,(280.65,269,9.23),line[0],3,low=3.98)
    for a,b,n in zip(line,line[1:],(5,2,4,3,2)):
        _screen(m,a,b,n,low=3.98 if a==line[0] else 4.64)
    _screen(m,(324.4,264.7,14.02),(324.4,265.37,14.02),1,low=8.08)
    _screen(m,(346.2,277,9.23),(355.8,277,9.23),3)


def entrance(m,letters):
    for sign in (-1,1):
        with m.at(335+sign*4.93,14.02,265.55):
            _post(m,sign,letters)
        _screen(m,(335+sign*5.93,265.37,14.02),
                (335+sign*10.60,265.37,14.02),2,low=8.08)
    b=m.box
    # The May 2026 view shows two fine lines set into a continuous granite
    # sill. Raise the rail heads just to the lowest point of the rollers.
    b(335,14.045,266.44,7.91,.091,.83,'#CAC3B7')
    for z in (266.233,266.399):
        b(335,14.093,z,7.93,.014,.086,'#534943')
        b(335,14.106,z,7.93,.022,.036,'#998477')
    for i in range(-3,4):
        b(335+i*1.11,14.091,266.623,.014,.004,.338,'#AEA896')
    # Paved triangular return behind the left pier, dipping away from the
    # road. The sloping cap follows the mitre of the next cross section.
    from relief import GATE,cross_sections
    left=[]
    for x,y,z,nx,nz in cross_sections(GATE)[1:3]:
        left.append((x-3.44*nx,y-.025,z-3.44*nz))
    a,c=left
    d=(328.31,14.11,263.11)
    e=(328.31,14.03,264.69)
    f=(330.73,14.03,265.19)
    # Use triangles so the kerb and splayed pavement meet at one edge.
    for t in [(a,c,f),(f,c,d),(f,d,e)]:
        m.tri(*t,'#C3BCAA')
    for start,end in ((c,d),(d,e),(e,f),(f,a)):
        x,h,z=start
        u,v,w=end
        m.quad(start,end,(u,12.5,w),(x,12.5,z),'#AB9D89')
    for start,end in ((c,d),(d,e)):
        m.beam(start,end,.083,'#DAD1BD',4)
    # Retain the narrow bank between the tiled wall and the grove.
    b(322.75,8.65,264.16,3.36,9.64,1.56,'#819954')
    for i in range(3):
        b(328.74,14.192+.226*i,263.04,1.34,.226,.231,'#A39B86')
    b(328.74,14.806,263.04,1.42,.109,.32,'#D4CAB6')
    # The side building (527767803) is behind the tiled screen.
    # Keep both its sill and the narrow roof clear of the road and gate.
    b(327.2,10.91,262.4,5.93,6.2,5.21,'#B1A38D')
    b(344,10.12,262.93,7.3,7.78,4.98,'#B9AC96')
    with m.at(344.4,14.02,262.88):
        b(0,1.965,0,5.77,3.95,4.62,'#E3DCCA')
        for sign in (-1,1):
            b(0,1.871,sign*2.316,4.813,1.72,.087,'#465F5F')
            b(sign*2.887,1.871,0,.08,1.72,3.44,'#465F5F')
            for j in (-1,0,1):
                b(j*1.214,1.871,sign*2.366,.09,1.807,.08,'#DDD5C4')
                b(sign*2.94,1.871,j*.889,.074,1.813,.095,'#DDD5C4')
        b(-.175,3.911,0,6.97,.24,5.191,'#DED8C5')
        b(-.175,4.08,0,6.86,.146,5.05,'#8D9189')
    # Shallow lean-to, gutter and two thin supports beside the right pier.
    for x in (339.71,341.52):
        y=17.18+(x-339.57)*.201
        m.beam((x,13.937,264.24),(x,y,264.24),.066,'#586365',5)
    for z in (262.27,264.746):
        m.beam((339.51,17.125,z),(341.72,17.658,z),.093,'#DFE0D2',4)
    m.quad((339.51,17.164,262.19),(339.51,17.164,264.779),
           (341.72,17.695,264.779),(341.72,17.695,262.19),'#76868B')
    b(339.54,17.115,263.47,.13,.188,2.67,'#BBC6C5')
    b(340.88,13.93,263.65,3.51,.17,3.19,'#C9BFB0')


def _lamps(m,x,y,z):
    body='#E0D4B2'
    m.beam((x,y-.25,z),(x,y+4.92,z),.147,body,6,r2=.088)
    m.beam((x,y-.12,z),(x,y+.67,z),.253,'#C1AE88',6,r2=.166)
    for j in range(4):
        u,v=x+.62*cos(j*pi/2),z+.62*sin(j*pi/2)
        m.beam((x,y+3.77,z),(u,y+4.297,v),.062,body,4)
        _globe(m,u,y+4.497,v,.24,'#FFF4D9')
    _globe(m,x,y+5.097,z,.31,'#FFF4D9')

def grade(m,gate,palm,blob):
    from relief import cross_sections
    sections=cross_sections(gate)
    # Six separate dashes. Clip each end to its local road plane at the
    # two mitres so the paint follows the pitch all the way to the crest.
    total=sum(hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(gate[1:4],gate[2:5]))
    along=0
    for a,b in zip(gate[1:4],gate[2:5]):
        x,z,y=a
        dx,dz,dy=(v-u for u,v in zip(a,b))
        length=hypot(dx,dz)
        def p(t,r):
            return x+dx*t-r*dz/length,y+dy*t+.044,z+dz*t+r*dx/length
        for i in range(6):
            lo=max(0,((i+.254)*total/6-along)/length)
            hi=min(1,((i+.817)*total/6-along)/length)
            if lo<hi:
                m.quad(p(lo,-.073),p(hi,-.073),p(hi,.073),p(lo,.073),'#F3C04A')
        along+=length
    # Two green shoulders fitted to the same road sections. The end of
    # the left shoulder stops just short of the turn to the library.
    for sign,coords in [(-1,sections[2:5]),(1,sections[2:8])]:
        previous=None
        for i,(x,y,z,nx,nz) in enumerate(coords):
            def pt(r,h):
                u,v=x+nx*sign*r,z+nz*sign*r
                if sign==1 and i==0:
                    # The apron under the lean-to is paved, not grass.
                    v-=max(0,r-3.44)*.64
                    h-=max(0,r-3.44)*.53
                return u,h,v
            row=[pt(3.439,y-.041),pt(5.75,y-.18),pt(8.48,y-.386),
                 pt(11.9,y-(5.91 if sign==1 else 1.89))]
            if previous:
                for j,c in enumerate(('#90B653','#93B95E','#789459')):
                    m.quad(previous[j],previous[j+1],row[j+1],row[j],c)
            previous=row
    state=getstate()
    seed(29041)
    try:
        # Whitewashed staggered palm trunks and massed shrubs. The
        # intervals are illustrative, not a tree inventory.
        for x,y,z,h in [
                (342.31,17.73,259.39,15.7),(345.16,17.31,260.21,16.68),
                (343.48,19.12,256.11,18.3),(346.55,18.84,256.37,16.29),
                (345.00,19.41,252.88,17.25),(348.24,19.17,252.32,16.12),
                (346.19,19.74,249.11,16.78),(347.82,20.12,245.12,16.2),
                (349.41,20.42,240.18,16.42),(351.52,20.71,235.13,15.91)]:
            palm(x,y-.64,z,h)
            m.beam((x,y-.51,z),(x+.089,y+2.11,z),h*.0358,'#ECE7D6',7,r2=h*.03375)
        for i,(x,y,z,h) in enumerate([
                (330.94,15.65,261.34,9.69),(331.18,17.48,258.41,10.5),
                (332.69,19.12,255.93,9.54),(328.27,16.65,259.09,9.57),
                (332.6,19.32,248.55,9.31),(335.91,19.62,245.01,10.56)]):
            m.beam((x,y-1.52,z),(x+.13,y+h*.72,z),.236,'#8E704A',6,r2=.116)
            for k in (-1,1):
                m.beam((x+.1,y+h*.44,z),(x+.98*k,y+h*.696,z-.25*k),.141,'#775C3D',5,r2=.068)
            blob(x,y+h*.736,z,2.756,h*.32,2.71,('#41803D','#5E913C')[i%2],8,.135,.69)
            blob(x+1.213,y+h*.645,z-.231,1.985,h*.23,1.86,'#568539',7,.14,.66)
        for x,y,z,w in [(342.94,17.52,259.64,1.72),(345.3,17.64,259.57,1.76),
                        (328.48,15.01,261.02,1.935)]:
            blob(x,y,z,w,1.487,1.489,'#867561',8,.218,.79)
        for i in range(7):
            blob(340.84+i*.592,16.83+i*.153,261.35-i*.324,
                 .734,.721,.73,('#527F3C','#396F38')[i%2],6,.145)
        for i in range(10):
            blob(325.46+i*.371,14.91+.124*i,263.68-i*.203,
                 .86,.767,.708,('#79A045','#4C843B')[i%2],6,.124)
        _lamps(m,343.47,19.31,254.45)
        _lamps(m,337.03,19.71,247.73)
    finally:
        setstate(state)
