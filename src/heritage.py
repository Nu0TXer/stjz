"""Two small landmarks on the high terraces. See docs/空间复核.md."""
from math import pi
from academy import _window, _panel, _hip, _stairs

SILL = '#D6CEBD'
GLASS = ('#405156', '#526163', '#3D525C', '#647478')


def _porch(m):
    b = m.box
    _panel(m, 0, 2.54, .08, 3.54, 4.45, '#443E39')
    for s in (-1, 1):
        _panel(m, s*.79, 2.43, .12, 1.47, 3.89, '#784F3C')
        _panel(m, s*.79, 3.17, .14, 1.25, 1.92, '#394E51')
        x = 2.43*s
        b(x, 2.85, 2.31, .76, 5.24, .72, '#F4F0E5')
        for y, w, h in ((.57,1.07,.81),(5.19,1.03,.3),(5.48,1.21,.33)):
            b(x, y, 2.31, w, h, w, SILL if y>1 else '#999687')
        b(x, 6.15, 1.46, .42, 1.34, 2.43, SILL)
        for i in range(5):
            b(s*(.29+.52*i), 6.48, 2.41, .17, 1.03, .22, '#A9A495')
        m.beam((s*3.22,5.97,2.98),(0,7.81,2.98),.17,'#9B9A90',4)
        m.beam((s*3.06,5.9,2.9),(0,7.61,2.9),.13,'#F4F3EA',4)
    b(0, .17, 1.36, 6.14, .34, 2.72, '#A69F93')
    b(0, 5.69, 1.46, 6.36, .44, 3, '#EFE8D6')
    b(0, 7, 2.41, 5.6, .26, .4, '#A19D92')
    m.tri((-3,5.86,2.95),(3,5.86,2.95),(0,7.72,2.95),'#E0D8C8')
    _stairs(m,2.73,4.2,.31,.74,2)


def _may(m):
    """Low terrace roof seen from the lookout. Tile pitch and tint are estimates."""
    b = m.box
    b(0,5.55,0,16.4,11.1,13.65,'#F0EDE2')
    for y,dh,o,c in ((.32,.65,.37,'#999990'),(11.18,.16,.32,'#BCB8AC'),
                     (11.43,.34,.78,'#FAF4E6'),(11.68,.16,1.14,'#A17C6C')):
        b(0,y,0,16.4+o,dh,13.65+o,c)

    # A thin weathered coping runs around the red-brown surface. Keep
    # the seams in the top plane so there is no ridge above the eaves.
    tones = ('#D29A80','#CC9076','#DCA88E','#D6997D','#CE9580')
    for s in (-1,1):
        b(0,11.81,s*7.2,17.54,.22,.39,'#827A70')
        b(s*8.575,11.81,0,.39,.22,14.01,'#827A70')
    for ix in range(16):
        x = (ix-8)*16.76/16
        for iz in range(14):
            z = iz-7
            tone = tones[(ix*ix+3*iz+ix*iz) % len(tones)]
            m.quad((x,11.79,z),(x,11.79,z+.955),
                   (x+1,11.79,z+.955),(x+1,11.79,z),tone)

    for i in range(4):
        w, d = (16.4,13.65) if i%2==0 else (13.65,16.4)
        with m.at(ang=i*pi/2), m.at(z=d/2):
            for j in range(1,15):
                _panel(m,0,.75*j,.01,w,.032,'#CDCBC2')
                for s in (-1,1):
                    width = .51 if j%2 else .82
                    _panel(m,s*(w-width)/2,.75*j+.37,.02,width,.71,'#BEC6C7')
            for j in range(-1,2):
                x = j*w*.304
                for k,y in enumerate((3.12,8.47)):
                    if i in (0,3) and j==0:
                        if not k:
                            _porch(m)
                        else:
                            # The balcony door reaches the portico deck.
                            _window(m,0,8.09,2.36,4.34,2,i,'#ADA99C',GLASS)
                            _panel(m,0,7.04,.13,2.16,2.18,'#E3DED1')
                        continue
                    _window(m,x,y,2.82,3.75,3,i+j+k,'#868D87',GLASS)
                    if not k:
                        for r in range(-4,5):
                            _panel(m,x+.3*r,y,.16,.052,3.72,'#BBC0B8')
                        _panel(m,x,y-.74,.17,2.82,.067,'#BBC0B8')
                    b(x,y-1.9,.11,3.16,.18,.41,SILL)


def _december(m):
    """Three wings of the December Ninth building, opening downhill to +X.

    The night aerial resolves the court missing from the old outline. Its
    width, internal elevations and entrances remain approximate. The five
    bays on the short front face the teaching block, towards local +Z.
    """
    box=m.box
    X,Z=11.87,20.65
    inner=-1.61
    gap=10.57
    arm=Z-gap

    # Three contiguous rectangles share their inner seams, even at the
    # projecting cornices. No roof or tall foundation crosses the court.
    def course(y,h,out,color):
        for side in (-1,1):
            box(0,y,side*(Z+gap)/2,2*(X+out),h,arm+2*out,color)
        box((inner-X)/2,y,0,X+inner+2*out,h,2*(gap-out),color)
    course(8.31,16.62,0,'#D1BDA3')
    course(.61,1.22,.135,'#A0907D')
    for y,out,h,c in ((16.21,.205,.35,'#B4A492'),(16.56,.435,.33,SILL),
                      (16.98,.545,.51,'#E2D6C3'),(17.32,.705,.19,'#ADA89B')):
        course(y,h,out,c)
    course(17.48,.18,-.36,'#969994')

    def entrance(x):
        _panel(m,x,2.51,.145,3.14,4.86,'#685444')
        for s in (-1,1):
            _panel(m,x+s*.73,2.42,.173,1.37,4.62,'#896B51')
            _panel(m,x+s*.73,2.99,.201,1.16,2.97,'#45575C')
            box(x+s*1.94,2.5,2.31,.42,4.98,.54,SILL)
        box(x,5.18,1.31,4.52,.5,2.92,'#B0A190')
        box(x,.04,1.38,4.41,.08,2.76,'#CEC4B4')

    def facade(width,n,kind):
        if kind!='court':
            for s in (-1,1):
                for k in range(18):
                    w=1.41 if k%2 else 2.04
                    box(s*(width-w)/2,.61+.89*k,.067,w,.84,.194,'#DFCFB6')
        pitch=(width-2.25)/n
        for k in range(3):
            y=3.11+5.04*k
            _panel(m,0,y+2.39,.022,width,.082,'#B19B86')
            for j in range(n):
                x=(j-(n-1)/2)*pitch
                if j==n//2 and kind in ('long','inside') and not k:
                    entrance(x)
                    continue
                if j==n//2 and kind=='front':
                    # The central loggia and its projecting pale rails
                    # stand out directly above the third block's gable.
                    _window(m,x,y-.38,3.54,4.18,3,k,'#684F3E',GLASS)
                    box(0,y-2.48,.65,4.21,.31,1.61,'#DED1B9')
                    box(0,y-1.62,1.38,4.21,.93,.17,SILL)
                    box(0,y-1.09,1.38,4.29,.14,.23,'#F3EDDA')
                    for side in (-1,1):
                        box(side*2,y-.19,.63,.24,4.58,1.27,'#E7D8BF')
                    continue
                _window(m,x,y,2.02,3.29,2,k+j,'#694F42',GLASS)
                box(x,y-1.71,.19,2.52,.21,.62,'#AB9681')
                box(x,y+1.76,.13,2.41,.24,.34,'#DFCDB4')
                if j%3==1 and k and kind in ('long','back','court'):
                    box(x,y-1.23,.72,1.2,.88,.6,'#E4DCCA')
                    _panel(m,x,y-1.22,1.03,.95,.55,'#918E80')
        for j in range(1,n):
            _panel(m,(j-n/2)*pitch,8.42,.012,.072,15.47,'#AF9C86')

    with m.at(-X,0,0,-pi/2):
        facade(2*Z,9,'long')
    with m.at(inner,0,0,pi/2):
        facade(2*gap,5,'inside')
    for side in (-1,1):
        with m.at(0,0,side*Z,0 if side>0 else pi):
            facade(2*X,5,'front' if side>0 else 'back')
        with m.at(X,0,side*(Z+gap)/2,pi/2):
            facade(arm,2,'end')
        with m.at((X+inner)/2,0,side*gap,pi if side>0 else 0):
            facade(X-inner,3,'court')
        # The low courtyard wall stops on both sides of the gate.
        span=gap-2.47
        z=side*(gap-span/2)
        box(X-.22,.76,z,.39,1.42,span,'#B7A78F')
        box(X-.22,1.51,z,.57,.16,span,'#EBDFCA')
        box(X-.22,1.05,2.47*side,.63,2.02,.62,'#D8C7B0')
    box((X+inner)/2,-.035,0,X-inner,.188,2*gap,'#D6C9B5')
    for j in (-2,-1,0,1,2):
        m.quad((inner,.062,4*j),(X,.062,4*j),(X,.062,4*j+.044),
               (inner,.062,4*j+.044),'#B4AB9B')


def build(m):
    m.group('25 - May First building')
    with m.at(104,33.17,106,-.035):
        _may(m)
    m.group('26 - December Ninth building')
    from relief import DECEMBER
    with m.at(332,DECEMBER+.08,56.85,-.118):
        _december(m)
