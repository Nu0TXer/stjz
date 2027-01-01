"""External details of the two halls, aligned to upper._dining.

The names and dates associated with these views are in docs/食堂复核.md.
No separate building is inferred from the old food service numbers.
"""
from math import pi, sin, cos
from academy import WHITE, TRIM, SHADE, DARK, _panel, _window
from relief import cross_sections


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
        with m.at(-12.10,20.42,-.42):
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


def _entry(m, width, height, landing, upper):
    """Two doors inferred at shared footway/outline nodes, not surveyed."""
    # The lower door fits under a balcony. The upper door replaces one
    # window bay, with sidelights and a shallow hood above the transom.
    clear=width-.48
    lintel=height-.16
    m.box(0,height/2,-.486,width,height,.972,TRIM)
    for side in (-1,1):
        m.box(side*(width/2-.115),height/2,.098,.23,height,.198,WHITE)
    m.box(0,lintel+.08,.132,width,.16,.266,WHITE)
    if upper:
        m.box(0,height+.068,.32,width+.32,.14,1.56,TRIM)
        m.box(0,height+.016,1.097,width+.28,.053,.04,SHADE)
    _panel(m,0,lintel/2,.025,clear,lintel,DARK)
    leaves=4 if upper else 2
    bay=clear/leaves
    top=lintel*(.791 if upper else .95)
    for j in range(leaves):
        cx=(j-(leaves-1)/2)*bay
        _panel(m,cx,(top+.165)/2,.044,bay-.095,top-.165,('#436572','#385862')[j%2])
        if upper:
            _panel(m,cx,(top+lintel)/2,.044,bay-.095,lintel-top-.18,'#597983')
        m.box(cx,.108,.053,bay-.051,.122,.034,'#687D7E')
    for sign in (-1,1):
        m.box(sign*.119,top*.455,.093,.044,.494,.057,'#D8D1B9')
    # Share all three cross-section vertices with the existing walk.
    # The end at the facade is flat and slightly wider than the walk.
    start=landing
    end=[(i*width/2,.011,.188) for i in (-1,0,1)]
    for i in (0,1):
        m.quad(start[i],start[i+1],end[i+1],end[i],'#D9CDB7')
    m.box(0,-.043,.081,width,.112,.216,'#DBD5C7')
    base=-.6 if upper else -1.52
    for i in (0,2):
        a,b=start[i],end[i]
        m.quad(a,b,(b[0],base,b[2]),(a[0],base,a[2]),'#ACA28D')
        m.beam(a,b,.068,'#E6DCC7',4)
    m.box(0,base/2-.05,.091,width,-base-.1,.193,'#B4A997')


def _approaches(m):
    # OpenStreetMap ways 579250234 and 527767738 reach two different
    # nodes on way 527044102 (5124393968 and 5130269746). Do not flatten
    # the paths together: the stair fork is below the exercise terrace.
    # Door dimensions and the round return are illustrative.
    for upper,road,index,half,cx,cz,turn,width,height in [
            (True, [(397.1,111.4,22.48),(408.1,99.9,22.47)],-1,1.95,5.0684,8.06,0,6.07,3.72),
            (False,[(409.4,120.8,19.44),(401,129.4,19.65)],0,-1.945,21.67,21.43,.258,3.98,2.54)]:
        x,h,z,nx,nz=cross_sections(road)[index]
        # Convert the world-space end section to the local frame of
        # each doorway, allowing for the tangent of the rounded wall.
        angle=-.805+turn
        ox=411+cx*cos(-.805)+cz*sin(-.805)
        oz=89-cx*sin(-.805)+cz*cos(-.805)
        landing=[]
        for d in (-half,0,half):
            u,v=x+d*nx-ox,z+d*nz-oz
            landing.append((u*cos(angle)-v*sin(angle),-.025 if d else 0,
                            u*sin(angle)+v*cos(angle)))
        with m.at(ox,h,oz,angle):
            _entry(m,width,height,landing,upper)


def build(m,letters,blob):
    m.group('24 - Dining halls / waterside')
    with m.at(430,18,144,.793),m.scaled(1.045,1,1.26):
        _waterside(m)
    with m.at(411,22,89,-.805):
        _upper(m)
    _approaches(m)
