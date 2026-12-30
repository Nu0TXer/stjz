"""External details of the two halls, aligned to upper._dining.

The names and dates associated with these views are in docs/食堂复核.md.
No separate building is inferred from the old food service numbers.
"""
from math import pi, sin, cos
from academy import WHITE, TRIM, SHADE, _panel, _window


def _waterside(m):
    # Broad roof, two end returns and the stairwell facing the descending
    # road. A projecting wall would hide windows set back at the eave line.
    with m.at(29.81,0,0,pi/2):
        with m.at(-4.89,0,2.121):
            _window(m,0,20.346,2.33,2.27,2,1)
            for k in range(4):
                m.box(0,1.465+4.71*k,.132,3.12,.093,.266,TRIM)
            m.box(.991,18.91,.295,1.166,.819,.521,'#DCDACF')
            _panel(m,.991,18.91,.569,.942,.567,'#758280')
            for y in (18.748,18.923,19.098):
                m.box(.991,y,.587,.884,.047,.024,'#B7C1B8')
        # The shallow eave above the right-hand light is higher than the
        # rail between the two stair returns in the waterside photograph.
        m.box(5.357,21.367,.304,3.883,2.872,.744,WHITE)
        m.box(5.357,22.835,.304,4.015,.175,.891,TRIM)
        for j in range(3):
            with m.at(0,4.71*j+.71,.858):
                m.box(.26,0,0,4.79,.103,.12,'#D8BDAD')
        with m.at(.42,16.0,1.003):
            m.box(0,0,0,1.14,.814,.638,WHITE)
            _panel(m,0,0,.33,.961,.553,'#7A8C8C')
    for x in (-25.15,25.06):
        # Rooftop returns visible from above the ball field.
        m.box(x,20.384,-.131,5.934,.392,13.193,'#B6BAB5')
        m.box(x,20.814,6.296,5.954,.581,.242,TRIM)
        m.box(x,20.814,-6.547,5.954,.581,.242,TRIM)
    m.box(-26.89,21.53,-.669,4.36,2.833,8.43,TRIM)
    m.box(-26.89,22.951,-.669,4.634,.195,8.811,WHITE)
    with m.at(-26.89,21.592,3.579):
        _window(m,0,0,2.62,1.389,3,2)
    # Thin outlines of the open pink roof braces.
    for j in range(-4,5):
        x=5.5*j
        m.beam((x,20.24,5.97),(x,20.24,3.09),.088,SHADE,4)
    # Screen the short wall at the hall end, which the school panorama
    # shows through the foreground trees. Leave the access road clear.
    with m.at(-29.79,0,0,-pi/2):
        for j in range(4):
            y=4.74*j+2.53
            for i in (-1,0,1):
                _window(m,i*4.13,y,3.297,2.685,3,i+j)
            m.box(0,y-1.593,.144,14.07,.208,.41,TRIM)


def _upper(m):
    # The existing gable is a solid panel. Place the tall lights on the
    # external face, beyond the depth of its reveals and across its bays.
    with m.at(.05,0,-6.46),m.scaled(1.394,1,1.53):
        with m.at(11.13,0,-4.72,pi/2):
            for k in range(4):
                y=4.71*k+2.47
                for j in (-1,1):
                    with m.at(j*2.039,y,.188):
                        _window(m,0,0,3.27,3.188,2,k+j)
                        m.box(0,-1.654,.098,3.46,.135,.277,WHITE)
            m.box(0,9.47,.23,.219,18.95,.277,TRIM)
        # Short return of the screened upper room facing the field.
        with m.at(-14.08,20.42,-3.91):
            for side in (-1,1):
                with m.at(0,0,side*2.942,pi if side<0 else 0):
                    _window(m,0,0,5.84,1.47,5,side)
                with m.at(side*3.382,0,0,side*pi/2):
                    _window(m,0,0,4.87,1.47,4,side)
    # Metal caps and narrow planted ledges on the curved return. Leave
    # sight lines open through the railing above each pale parapet.
    with m.at(19.62,0,12.42),m.scaled(1.04,1,1.15):
        for k in range(4):
            y=1.58+4.71*k
            def cap(j,h):
                t=j*pi/14
                return 8.195*sin(t),y+h,8.195*cos(t)
            for i in range(-7,8):
                if i%2:
                    m.beam(cap(i,-.035),cap(i,.399),.035,'#667672',4)
                if i<7:
                    m.beam(cap(i,.399),cap(i+1,.399),.043,'#667672',4)
            for i in (-5,-2,2,5):
                t=i*pi/14
                with m.at(7.69*sin(t),y,7.69*cos(t),t):
                    m.box(0,.004,0,1.133,.113,.571,'#A59983')
                    for j in (-1,0,1):
                        m.beam((.318*j,.131,.051),(.352*j,.376+.094*cos(k+j+i),.14),
                               .226,('#647A47','#7C9750','#557649')[j+1],5,.133)


def build(m,letters,blob):
    m.group('24 - Dining halls / waterside')
    with m.at(430,18,144,.793),m.scaled(1.045,1,1.26):
        _waterside(m)
    with m.at(411,22,89,-.805):
        _upper(m)
