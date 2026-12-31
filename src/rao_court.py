"""Low forecourt at the library's round end, facing the approach.

The April 2026 school reading feature shows the gridded brickwork and
display cases. The older frontal photographs in 名家志 show the return
of the rail above them. The exact wall line and planting are estimates.
"""
from math import ceil, hypot, pi
import random


def _patch(m, x, z, right, front, height, color):
    """Trim paving and grass against the two perpendicular bank faces."""
    points = [(x,z), (x,front), (right,front), (right,z)]
    for sign, limit in ((-1,33.25), (1,53.62)):
        clipped = []
        for a, b in zip(points, points[1:]+points[:1]):
            u = a[0] + sign*a[1] - limit
            v = b[0] + sign*b[1] - limit
            if u <= 0:
                clipped.append(a)
            if u*v < 0:
                t = u/(u-v)
                clipped.append((a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1])))
        points = clipped
    face = [(u,height,v) for u,v in points]
    for j in range(2,len(face)):
        m.tri(face[0],face[j-1],face[j],color)


def _court(m, blob):
    # Continue the reading-room grid. The short row behind the edge runs
    # under the curved wall, which would otherwise leave a sliver of grass
    # between the tower and the brick paving of the garden.
    _patch(m,25.90,-.73,40.66,13.34,.037,'#EEE7D6')
    for i in range(3):
        u=26.005+i*3.69
        _patch(m,u,-.62,u+3.48,2.37,.058,('#AD8776','#C6A18D','#BB937F')[i])
    for i in range(4):
        for j in range(3):
            u,v = 26.005+i*3.69, 2.58+j*3.58
            _patch(m,u,v,u+3.48,v+3.38,.058,
                   ('#BE9782','#AB9185','#C6A18D','#AD8776')[(i+2*j)%4])
    # Outside the court a narrow grass bed carries the low tablets and
    # the rough-cut garden stone. Keep the view towards the figure open.
    _patch(m,18.51,13.34,40.28,21.25,.01,'#83A653')
    m.box(29.34,.014,13.31,21.66,.093,.13,'#D2C6AB')
    m.box(25.43,-.006,21.24,13.83,.069,.14,'#B2A689')
    m.box(18.51,-.006,17.31,.138,.069,7.88,'#B2A689')
    # The low dark planter beside the entrance has a flowering edge.
    m.box(22.97,.234,14.65,5.94,.47,1.72,'#655B52')
    m.box(22.97,.48,14.65,6.04,.085,1.81,'#8D7666')
    m.box(22.97,.526,14.65,5.82,.038,1.58,'#58473B')
    for j in range(10):
        u = 20.41+j*.57
        blob(u,.91,14.68,.6,.62,.72,('#568032','#436633','#637C39')[j%3],6)
        blob(u,.93+.15*(j%2),15.22,.19,.2,.19,
             ('#B64638','#DE5B41','#CA3937')[j%3],5)
    # A second wooden edge rises to the right of the seated figure.
    # Keep it beyond the plinth, tapering against the bank at the far end.
    for j in range(2):
        h=.258+.20*j
        m.box(38.42+.467*j,h/2,10.25,.47,h,5.54,'#929690')
        m.box(38.216+.467*j,h-.025,10.25,.096,.068,5.55,'#C9C7B8')
    m.box(39.84,.343,10.25,1.44,.62,5.54,'#744D3C')
    for i in range(5):
        m.box(39.265+i*.286,.628,10.25,.27,.092,5.54,
              ('#935F48','#9D6C53','#996950')[i%3])
    for i in range(7):
        blob(40.36,.899,12.54-i*.76,.37,.88,.43,
             ('#657F43','#52773B','#416937')[i%3],6)


def _case(m, width, count, brighter):
    """A timber-framed notice case with individually glazed sections."""
    frame = '#805646' if brighter else '#65483E'
    m.box(0,1.19,0,width,2.3,.29,frame)
    m.box(0,.15,0,width+.09,.23,.36,'#503D34')
    m.box(0,2.39,0,width+.2,.13,.53,'#5C3E36')
    m.box(0,2.47,0,width+.26,.057,.58,'#BDA994')
    span = (width-.22)/count
    for i in range(count):
        x = (i-(count-1)*.5)*span
        m.box(x,1.40,.16,span-.06,1.61,.061,'#CC7054' if brighter else '#A2B8B2')
        m.box(x,1.52,.20,.72*span,.74,.032,'#E3D6BB')
        m.box(x,1.8,.226,.56*span,.086,.029,'#944B42')
        m.box(x,.88,.20,.75*span,.35,.032,('#718992','#576E6E','#8CA8AC')[i%3])
        for j in range(3):
            m.box(x,1.62-.12*j,.224,span*(.52 if j<2 else .35),.036,.026,'#91765F')


def _wall(m, a, b):
    """Bank coping and open metal railing above the cases, in world space."""
    x,y,z = a
    dx,dy,dz = (v-u for u,v in zip(a,b))
    bays = ceil(hypot(dx,dz)/3.4)
    def p(t, h=0):
        return (x+dx*t,y+dy*t+h,z+dz*t)
    m.quad(a,b,(b[0],18.98,b[2]),(x,18.98,z),'#948F7F')
    m.beam(a,b,.154,'#D5CBBA',4)
    rail = '#728E90'
    for h in (.23,1.05,1.56):
        m.beam(p(0,h),p(1,h),.055,rail,5)
    for k in range(bays+1):
        m.beam(p(k/bays),p(k/bays,1.58),.069,rail,5)
    # Open diagonal wires keep light and the shaded bank visible behind.
    for j in range(6*bays):
        l,r = j/(6*bays),(j+1)/(6*bays)
        for u,v in ((l,r),(r,l)):
            m.beam(p(u,.23),p(v,1.05),.024,'#93AFAF',3)


def build(m, blob):
    # Infill between the two upper paths and the L-shaped retaining wall.
    # The end tapers down to the gate-side lawn where the roadway descends.
    rim = [(318.42,22.13,211.12),(320.55,22.19,212.64),
           (332.73,22.19,212.64),(333.94,21.95,214.08),
           (333.94,21.45,221),(333.94,20.94,228.16),(331,19.09,231.14)]
    road = [(319.06,22.13,207.2),(322,22.18,209.5),
            (332.15,22.16,209.29),(336.6,21.77,215.45),
            (337.72,21.39,221),(337.2,20.89,228.3),(334.6,20.48,232.8)]
    for j,(a,b) in enumerate(zip(rim,rim[1:])):
        m.quad(a,b,road[j+1],road[j],('#799858','#8BA458')[j%2])
        if j < 5:
            _wall(m,a,b)
        else:
            m.tri(a,b,(a[0],19.09,a[2]),'#94917F')
    state = random.getstate()
    try:
        random.seed(20170426)
        with m.at(295.5,19.12,236.5,pi/4):
            _court(m,blob)
            with m.at(34.21,0,2.31):
                _case(m,3.0,2,False)
            with m.at(37.37,0,4.1,-pi/4):
                _case(m,4.61,3,True)
    finally:
        random.setstate(state)
