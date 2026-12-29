"""Second-storey exercise terrace on the short wing facing December Ninth.

The wall, mats, stays and the court-side rail follow the supplied photograph.
The continuation behind the camera and the retaining structure are
estimates. Coordinates are in the campus drawing, not surveyed dimensions.
"""
from math import pi, sin, cos
from random import Random

from academy import _panel

from relief import THIRD_LEVEL as LEVEL, THIRD_BASE
RAIL = '#506274'
POST = '#343A3B'
SOCKET = '#995D46'


def _bars(m):
    """Local floor at zero. The stays fan out *across* the line of grips."""
    tube = m.beam
    for i in range(5):
        z = 114 + 5*i
        x, h = 312.3, 4.12
        for end in (-1, 1):
            v = z + end*1.56
            tube((x,.05,v), (x,.12,v), .18, SOCKET, 10)
            tube((x,.12,v), (x,h,v), .059, POST, 8)
            tube((x,.12,v), (x,.25,v), .088, '#774C39', 8)
            tube((x,h-.12,v), (x,h+.048,v), .086, '#674239', 8)
            for side in (-1, 1):
                anchor = x + side*2.85
                tube((anchor,.055,v), (anchor,.106,v), .109, '#687271', 6)
                tube((anchor,.106,v), (x,h-.058,v), .015, '#93978E', 4)
                tube((anchor,.106,v), (anchor-side*.21,.4,v), .028, '#A8B1AC', 5)
        tube((x,h,z-1.57), (x,h,z+1.57), .052, '#CFCDC1', 8)


def _surface(m):
    # A dark backing shows between the tiles. Just the upper faces vary,
    # avoiding thousands of internal triangles and overlapping top surfaces.
    m.box(312.3,.017,124,8,.04,25,'#293337')
    rng = Random(129)
    tones = ('#495556','#49585A','#4C595B','#515D5E','#465254','#495658')
    for i in range(8):
        for j in range(25):
            x, z, y = 308.315+i, 111.515+j, .055
            m.quad((x,y,z),(x,y,z+.97),(x+.97,y,z+.97),(x+.97,y,z),rng.choice(tones))
    m.box(307.46,.045,122.65,.28,.19,26.0,'#B8AC96')
    # A few fallen leaves, concentrated by the verge.
    for i in range(33):
        x,z = rng.uniform(308.47,310.92),rng.uniform(112,135.96)
        with m.at(x,.058,z,rng.uniform(0,pi)):
            m.quad((-.124,0,0),(.01,.018,.049),(.129,.024,0),(.014,.012,-.048),
                   rng.choice(('#A08850','#B99A5F','#B2A16D')))
    for z in (111.41,136.59):
        m.box(312.29,.004,z,8.18,.014,.12,'#B6AC98')


def _wall(m):
    """In wall-local coordinates X goes along the bars towards the court."""
    box = m.box
    # Narrow recessed windows with a horizontal fanlight and lower grilles.
    box(0,6.37,-.107,28.38,13.34,.31,'#E6E1D7')
    box(2.8,.39,.107,22.82,.84,.26,'#B4AFA2')
    box(-13.175,.39,.107,2.07,.84,.26,'#B4AFA2')
    for row in range(3):
        y = row*6.15
        box(0,y+5.64,.124,28.53,.46,.50,'#EFEADD')
        box(0,y+5.36,.119,28.51,.098,.29,'#C9C8BE')
        for i in range(5):
            x = 5.18*(i-2)
            if row == 0 and i == 0:
                # Direct level access from the building. The end bay and
                # the door design are inferred, outside the main view.
                _panel(m,x,2.38,.259,3.29,4.79,'#43514E')
                for side in (-1,1):
                    box(x+1.74*side,2.43,.167,.19,4.86,.35,'#F5EDDA')
                    u=x+.759*side
                    _panel(m,u,2.29,.272,1.435,4.47,'#8D9D96')
                    _panel(m,u,2.82,.284,1.246,2.98,'#476972')
                    _panel(m,u,.727,.287,1.246,.989,'#70837C')
                    box(x+side*.185,1.87,.34,.065,.824,.109,'#DED8C6')
                box(x,4.904,.175,3.79,.253,.43,'#EDE5D7')
                continue
            # Shallow reveals, individual casements and the projecting sill.
            _panel(m,x,y+2.99,.058,2.89,3.69,'#889997')
            _panel(m,x,y+2.99,.065,2.66,3.46,('#638487','#789795','#648A8F')[(i+row)%3])
            for side in (-1,1):
                box(x+1.55*side,y+2.98,.109,.29,3.95,.28,'#F4EEE0')
            box(x,y+1.10,.17,3.37,.23,.46,'#EAE5D8')
            box(x,y+4.88,.134,3.36,.26,.35,'#EBE5D9')
            box(x,y+3.95,.109,2.88,.105,.09,'#C4C9BF')
            box(x,y+2.97,.106,.095,3.58,.077,'#D3D8CE')
            if row == 0:
                for j in range(-4,5):
                    box(x+.30*j,2.57,.185,.043,2.81,.039,'#68797B')
                box(x,2.04,.181,2.84,.066,.04,'#909D97')
        for j in range(-2,2):
            x = (j+.5)*5.18
            box(x,y+3.09,.096,.35,5.43,.19,'#F5EFE3')
            if not row:
                box(x,5.06,.286,.41,.17,.34,'#57564C')
                box(x,5.012,.47,.29,.078,.032,'#ECE4C9')
    # Staggered corner stones and a thin drain run along the concrete plinth.
    rng = Random(41)
    for side in (-1,1):
        for k in range(23):
            w = 1.53 + .20*(k%2)
            x, y = side*(14.17-w*.5), .42+.866*k
            box(x,y,.145,w,.837,.52,'#CCC9BC')
            # Rock-faced ashlar, with a drafted margin around each block.
            for j in (-1,1):
                face = []
                for u,v in ((-1,-1),(1,-1),(1,1),(-1,1)):
                    a,b = x+j*w*.25+u*(w*.25-.024),y+v*.384
                    face.append(((a,b,.402),(a-u*rng.uniform(.07,.125),
                                 b-v*rng.uniform(.068,.123),rng.uniform(.49,.625))))
                for n,(p,q) in enumerate(face):
                    r,s = face[n-1]
                    m.quad(r,p,q,s,'#D1CDBF')
                m.quad(*(q for p,q in face),rng.choice(('#D4CFC2','#DFDBD0','#DAD7CC')))
        u = side*12.34
        m.beam((u,.275,.345),(u,18.12,.345),.079,'#FFF6DE',7)
        for k in range(5):
            box(u,.6+3.8*k,.344,.21,.103,.2,'#B1AC9D')
    # Stop the plinth and pipe on either jamb of the door.
    m.beam((-8.57,.275,.345),(12.34,.275,.345),.064,'#FFF6DE',6)


def _rail(m, a, b, count):
    """Three horizontal tubes and upright posts along the edge of the terrace."""
    for h,r in ((.48,.042),(1.01,.042),(1.59,.063)):
        m.beam((a[0],a[1]+h,a[2]),(b[0],b[1]+h,b[2]),r,RAIL,6)
    for i in range(count+1):
        x,y,z = (u+(v-u)*i/count for u,v in zip(a,b))
        m.beam((x,y-.05,z),(x,y+1.59,z),.059,RAIL,6)


def _retaining(m):
    # A solid seat all the way to the bend. The former void and the
    # implied passage under the bars have no support in the site views.
    foot = THIRD_BASE-.48
    m.box(312.95,(LEVEL+foot-.64)/2,124.1,11.04,LEVEL-foot-.64,28.8,'#B2AA99')
    m.box(312.95,LEVEL-.32,124.1,11.1,.64,28.8,'#C2BBAE')
    for i in range(7):
        y = LEVEL-.76-i*.82
        m.box(313,y,138.52,10.96,.043,.065,'#9C988A')
        for j in range(6):
            m.box(308.16+(i%2)*.84+j*1.8,y-.41,138.52,.047,.82,.065,'#9D998C')
    m.box(313,LEVEL-.6,138.52,11.06,.19,.21,'#EAE5D5')
    # Dark round-headed recess visible beside the gable. Treat it as
    # surface detail only; the photograph does not establish a throughway.
    x = 317.03
    m.box(x,THIRD_BASE+1.8,138.59,1.92,3.45,.11,'#627479')
    for i in range(14):
        def arc(j,r):
            t=pi*j/14
            return (x+r*cos(t),THIRD_BASE+3.52+r*sin(t),138.65)
        m.tri((x,THIRD_BASE+3.52,138.65),arc(i,.96),arc(i+1,.96),'#3C494C')
        m.quad(arc(i,.96),arc(i,1.13),arc(i+1,1.13),arc(i+1,.96),'#D3CDBB')


def _bank(m, blob):
    # The upper soil strip runs almost flush with the curb. The lower
    # road and its independent landing run outside the retaining wall.
    rng = Random(123)
    z0, z1 = 109.7, 135.67
    m.box(305.42,LEVEL-.59,(z0+z1)/2,4.02,1.16,z1-z0,'#ACA692')
    m.box(305.46,37.95,122.7,4.1,6.0,26,'#ACA692')
    m.group('13 - Green terraces')
    for x, z, height in ((305.52,134,12.2),(304.85,128.88,12.9)):
        # The bases are whitewashed. The crowns stay above the sight line
        # from the upper bank towards the railing by the basketball court.
        m.beam((x,LEVEL+.38,z),(x+.39,LEVEL+height*.81,z-.35),.36,
               '#72604D',7,.21)
        for i in range(4):
            a = i*pi*.5 + .49
            p = (x+.28,LEVEL+4+.52*i,z-.2)
            q = (x+1.89*sin(a),LEVEL+height*.68,z+1.78*cos(a))
            m.beam(p,q,.188,'#655944',6,.093)
            blob(*q,2.24,2.25,2.13,('#54804A','#678F46','#557644','#719C4F')[i],7,.158)
        blob(x+.16,LEVEL+height*.86,z,3.09,2.67,3.14,'#69904A',7,.151)
        m.beam((x-.022,LEVEL+.24,z+.016),(x+.136,LEVEL+2.65,z-.113),.383,
               '#DBD9C9',7,.37)
    m.group('11 - Third teaching block')
    last = None
    for i in range(17):
        z = z0 + (z1-z0)*i/16
        row = [(307.42,LEVEL+.04,z),(305.88,LEVEL+rng.uniform(.24,.42),z),
               (303.61,LEVEL+rng.uniform(.78,.96),z)]
        if last:
            for j in range(2):
                m.quad(last[j],last[j+1],row[j+1],row[j],
                       rng.choice(('#91A35A','#94A760','#94A45F','#97A866')))
            m.quad(last[-1],row[-1],(303.61,LEVEL-.6,z),
                   (303.61,LEVEL-.6,last[-1][2]),'#928D71')
        if i in (0,16):
            for a,b in zip(row,row[1:]):
                m.quad(a,b,(b[0],LEVEL-.5,z),(a[0],LEVEL-.5,z),'#A9A48B')
        last = row
    # Only the short exposed end shows the coursed wall above the soil.
    for j in range(6):
        m.box(303.414,35.95+j,130.54,.08,.054,10.15,'#969684')
        for k in range(2):
            m.box(303.416,36.45+j,126.23+1.8*(j%2)+5*k,.079,.99,.047,'#969684')
    # The high bend curves around the upper corner of the lawn.
    _rail(m,(303.77,LEVEL+.74,114.52),(303.77,LEVEL+.74,135.58),6)
    _rail(m,(303.77,LEVEL+.74,114.52),(307.5,LEVEL,109.8),2)
    _rail(m,(303.77,LEVEL+.74,135.58),(307.5,LEVEL,135.58),1)


def _edge(m):
    """Keep the bars fenced off from the lower junction on the court side."""
    _rail(m,(307.51,LEVEL,135.58),(307.51,LEVEL,138.36),1)
    _rail(m,(307.51,LEVEL,138.36),(318.15,LEVEL,138.36),4)
    _rail(m,(307.5,LEVEL,109.8),(318.15,LEVEL,109.8),4)


def build(m, blob):
    _retaining(m)
    _bank(m, blob)
    _edge(m)
    with m.at(y=LEVEL):
        _surface(m)
        _bars(m)
        with m.at(318.35,0,123.86,-pi/2):
            _wall(m)
