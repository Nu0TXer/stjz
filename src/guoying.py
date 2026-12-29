"""Guoying, the four-storey classroom wing across the square from Qiyi.

Local +Z faces the square. The large rooftop characters face the high
courts on the other side. See docs/建筑清单.md for the paired photographs.
"""
from math import pi

from academy import WHITE, TRIM, SHADE, _panel, _stairs, _window

CHALK = '#F2F1E9'
MELON = '#E59B68'
TILE = '#D78B55'
RED = '#C52530'
RAIL = '#5D7375'
FRAME = '#8C9996'
BASE = '#B48879'
GLASS = ('#495D66', '#364C59', '#4A5E65', '#506870')
PITCH = 4.92


def _rooftop(m, letters):
    # Pale support seen from the square, with the red faces out towards the bay.
    b = m.box
    with m.at(3.5, 21.28, -5.72, pi):
        for y in (.27, 4.62):
            b(0,y,0,26.3,.14,.19,'#7F7773')
        for i in range(-4,5):
            b(i*3.18,2.56,0,.15,5.21,.15,'#80766A')
            if not i%2:
                m.beam((i*3.18,4.6,0),(i*3.18,-.64,-3.46),.12,RAIL,4)
        if letters:
            # The reverse of the freestanding lettering is unpainted metal.
            letters('汕头金中',0,3.84,.101,5.83,'#938C7F',1.11)
            letters('汕头金中',0,3.84,.19,5.83,'#D8262F',1.11)


def _court_side(m, letters):
    b = m.box
    # Three courses of coral spandrels, a recessed window wall, six bays,
    # white posts and a slightly wider, solid panel above the entrance.
    motto = ('爱国敬业诚信友善','自由平等公正法治','富强民主文明和谐')
    for k in range(4):
        y = .85 + k*PITCH
        b(0,y-.17,5.88,38,.38,3.42,CHALK)
        b(0,y+4.48,6.22,38,.48,2.67,TRIM)
        for i in range(-3,4):
            b(i*5.93,y+2.42,7.05,.47,4.91,.64,CHALK)
            b(i*5.93,y+4.13,6.11,.47,.37,2.54,TRIM)
        with m.at(0,y,5.185):
            for i in range(6):
                x = (i-2.5)*5.93
                _window(m,x,2.48,5.39,3.23,4,k+i,FRAME,GLASS)
                b(x,3.28,.13,5.44,.1,.14,CHALK)
                b(x,.82,.11,5.47,.15,.3,SHADE)
            for sign in (-1,1):
                x = 15.56*sign
                _panel(m,x,1.85,.21,2.84,3.7,'#5D5C51')
                for j in (-1,1):
                    _panel(m,x+.67*j,1.84,.23,1.26,3.47,'#5A7274')
                    _panel(m,x+.67*j,1,.25,1.25,1.78,'#74604E')
        if k:
            b(0,y+.51,7.4,36.8,1.37,.28,MELON)
            b(0,y+1.22,7.4,36.9,.125,.39,WHITE)
            b(0,y-.25,7.23,37.4,.22,.72,WHITE)
            b(0,y+2.74,7.12,4.11,3.04,.45,CHALK)
            if letters:
                for j in range(4):
                    letters(motto[k-1][2*j:2*j+2],(j-1.5)*5.92,y+.5,7.59,
                            1.08,RED,1.51)
        else:
            for sign in (-1,1):
                b(12.59*sign,y+.25,7.37,11.97,.56,.34,BASE)
                b(12.59*sign,y+.56,7.39,11.98,.091,.41,CHALK)
            b(0,1.91,5.48,5.96,2.13,.49,CHALK)
            b(0,3.33,5.48,5.96,.89,.43,'#66918C')
    # The rounded end walls are solid drums. Both reach past the roof curb.
    for side in (-1,1):
        x = side*20.44
        m.beam((x,-.24,6.41),(x,21.69,6.41),2.82,CHALK,26)
        m.beam((x,21.69,6.41),(x,21.85,6.41),2.86,WHITE,26)
        m.beam((x,21.85,6.41),(x,21.87,6.41),2.63,'#B4BCB8',26)
        m.beam((x,-.14,6.41),(x,.56,6.41),2.88,SHADE,26)
        b(side*11.91,.16,8.58,10.79,.34,1.65,'#8CAC5C')
        b(side*11.91,.58,8.45,10.42,.65,1.12,'#648B41')
    b(-20.44,1.79,9.275,1.46,.82,.11,'#993F3A')
    b(0,.45,8.34,13.36,.9,1.86,TRIM)
    _stairs(m,9.23,13.47,.91,2.83,6)


def build(m, letters):
    m.group('30 - Guoying building')
    b = m.box
    with m.at(167.85,37.8,126.6,1.714),m.scaled(.88,1,1.13):
        # Short return at left joins the lower teaching block across the slope.
        b(-20,-8,0,13.5,16.2,12.94,'#ADA893')
        b(0,-.66,0,52.98,1.62,12.68,SHADE)
        b(0,10.29,0,52.77,20.51,10.37,CHALK)
        _court_side(m,letters)
        with m.at(0,0,-5.185,pi):
            for k in range(4):
                for j in range(-4,5):
                    _window(m,5.82*j,2.95+k*PITCH,4.73,3.21,3,k+j)
                b(0,.84+k*PITCH,.12,52.79,.75,.31,'#D5B7A0')
                b(0,4.64+k*PITCH,.16,52.81,.18,.39,TRIM)
            for j in range(10):
                b((j-4.5)*5.82,10.31,.165,.58,20.44,.48,WHITE)
        for side in (-1,1):
            with m.at(side*26.385,0,0,side*pi/2):
                for k in range(4):
                    _window(m,0,2.86+k*PITCH,7.77,3.13,4,k)
                    b(0,.87+k*PITCH,.08,10.5,.88,.26,'#D7BAA6')
            for k in range(4):
                with m.at(side*24.75,0,5.185):
                    _window(m,0,2.92+k*PITCH,2.64,3.18,2,k)
            b(26.26*side,20.99,1.03,.52,.96,12.22,TILE)
            for j in (-1,1):
                b(26.67*side,10.35,j*4.83,.64,20.93,.63,WHITE)
        b(0,20.52,.96,53.54,.51,13.49,WHITE)
        b(0,20.81,.96,52.95,.18,12.9,'#96A4A4')
        for z in (-5.48,7.41):
            b(0,20.97,z,53.38,1.04,.47,TILE)
        _rooftop(m,letters)
