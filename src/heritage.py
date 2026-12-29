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
    b = m.box
    b(0,5.87,0,16.4,11.74,13.65,'#ECE8DA')
    for y,dh,o,c in ((.39,.79,.37,'#AAA79E'),(11.42,.16,.32,'#ABA89E'),
                     (11.7,.38,.7,SILL),(11.98,.17,1.14,'#928F85')):
        b(0,y,0,16.4+o,dh,13.65+o,c)
    _hip(m,0,12.11,0,17.51,14.76,2.07,'#B75E43')
    for i in range(4):
        w, d = (16.4,13.65) if i%2==0 else (13.65,16.4)
        with m.at(ang=i*pi/2), m.at(z=d/2):
            for j in range(1,15):
                _panel(m,0,.75*j,.01,w,.036,'#C3BDB3')
                for s in (-1,1):
                    _panel(m,s*(w/2-.29),.75*j+.37,.02,.51 if j%2 else .82,.71,'#BDC5C4')
            for j in range(-1,2):
                x = j*w*.304
                for k,y in enumerate((3.12,8.63)):
                    if i in (0,3) and j==0 and not k:
                        _porch(m)
                        continue
                    _window(m,x,y,2.82,3.75,3,i+j+k,'#868D87',GLASS)
                    for r in range(-4,5):
                        _panel(m,x+.3*r,y,.16,.052,3.72,'#BBC0B8')
                    b(x,y-1.9,.11,3.16,.18,.41,SILL)
                    _panel(m,x,y-.74,.17,2.82,.067,'#BBC0B8')


def _december(m):
    b=m.box
    b(0,8.31,0,23.74,16.62,41.3,'#D1BDA3')
    b(0,.61,0,24,1.22,41.58,'#A0907D')
    for y,w,h,c in ((16.21,.41,.35,'#B4A492'),(16.56,.87,.33,SILL),
                    (16.98,1.09,.51,'#E2D6C3'),(17.32,1.41,.19,'#ADA89B')):
        b(0,y,0,23.74+w,h,41.3+w,c)
    b(0,17.48,0,22.78,.18,40.7,'#969994')
    for i in range(4):
        w,d,n = (41.3,23.74,9) if i%2 else (23.74,41.3,5)
        with m.at(ang=i*pi/2), m.at(z=d/2):
            for s in (-1,1):
                for k in range(18):
                    width=1.41 if k%2 else 2.04
                    b(s*(w-width)/2,.61+.89*k,.076,width,.84,.2,'#DFCFB6')
            for k in range(3):
                y=3.11+5.04*k
                _panel(m,0,y+2.39,.022,w,.082,'#B19B86')
                for j in range(n):
                    x=(j-(n-1)/2)*(w-2.25)/n
                    if i==1 and j==4 and not k:
                        _panel(m,x,2.53,.1,3.14,4.95,'#685444')
                        b(x,5.18,1.31,4.52,.5,2.92,'#B0A190')
                        for s in (-1,1):
                            b(1.92*s,2.49,2.29,.42,4.98,.54,SILL)
                        continue
                    _window(m,x,y,2.02,3.29,2,k+j,'#694F42',GLASS)
                    b(x,y-1.71,.19,2.52,.21,.62,'#AB9681')
                    b(x,y+1.76,.13,2.41,.24,.34,'#DFCDB4')
                    if j%3==1 and k:
                        b(x,y-1.23,.72,1.2,.88,.6,'#E4DCCA')
                        _panel(m,x,y-1.22,1.03,.95,.55,'#918E80')
            for j in range(1,n):
                _panel(m,(j-n/2)*(w-2.25)/n,8.42,.012,.072,15.47,'#AF9C86')


def build(m):
    m.group('25 - May First building')
    with m.at(104,33.17,106,-.035):
        _may(m)
    m.group('26 - December Ninth building')
    from relief import DECEMBER
    with m.at(332,DECEMBER+.08,60.4,-.118):
        _december(m)
