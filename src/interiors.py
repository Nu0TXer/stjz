"""Isolated architectural sections. Relative layout only, see docs/室内场馆.md."""
from math import pi, cos, sin, sqrt

IVORY = '#F8F2DE'
STEEL = '#334F5E'
GOLD = '#FFE187'


def stripe(m,x,y,z,w,d,color):
    m.quad((x-w/2,y,z+d/2),(x+w/2,y,z+d/2),
           (x+w/2,y,z-d/2),(x-w/2,y,z-d/2),color)


def shell(m,upper):
    """Use the exterior's 52 bays. Cut down the wall towards the visitor."""
    floor = '#387F67' if upper else '#D3DED4'
    height = 8.81 if upper else 4.06
    def edge(i,y,r=1):
        a=2*pi*i/52
        return 28.92*r*cos(a),y,17.02*r*sin(a)
    for i in range(52):
        def band(y,t,c,r=1,R=None):
            if R is None:R=r
            m.quad(edge(i,y,r),edge(i+1,y,r),edge(i+1,t,R),edge(i,t,R),c)
        m.tri((0,0,0),edge(i+1,0),edge(i,0),floor)
        m.tri((0,-.74,0),edge(i,-.74),edge(i+1,-.74),'#53676A')
        band(-.74,-.57,STEEL)
        band(-.57,0,'#C7C5B6')
        if i in range(9,17) and upper:continue
        if i<26:
            band(0,.39,'#819FA2',.985)
            band(0,.39,'#E7DED0')
            band(.39,.39,IVORY,.985,1)
            continue
        h=height*min(1,.52+.20*min(i-26,51-i))
        band(0,h,'#F0E9D7')
        band(.05,.84,'#AD8266' if upper else '#4C99AA',.991)
        band(.86,.94,'#DFC89F' if upper else IVORY,.989)
        sill=2.68 if upper else 1.04
        if h>sill+.85:
            band(sill,h-.52,('#8CACB2','#91B8BF','#98B6B9')[i%3],.99)
            band(h-.5,h-.4,IVORY,.986)
            band(sill-.14,sill,IVORY,.983)
            band(.7*h,.7*h+.11,IVORY,.982)
            m.beam(edge(i+.5,sill,.985),edge(i+.5,h-.48,.985),.055,IVORY,4)
        m.beam(edge(i,0,.986),edge(i,h,.986),.28 if i%2==0 else .14,IVORY,6)
        band(h,h+.17,'#ACC5C0')
        band(h+.17,h+.17,IVORY,.973,1)
        band(h,h+.17,'#CBD7CC',.973)
        if upper and 29<=i<=48:
            # Two rows of glazing with a pale mullion and pleated grey blinds.
            band(.92,2.33,('#93AFB1','#ADC6CB')[i%2],.989)
            band(2.3,2.48,IVORY,.98)
            m.beam(edge(i+.5,.94,.983),edge(i+.5,2.36,.983),.052,IVORY,4)
            if i%4 in (0,1):
                for j in range(7):
                    f=i+(j+.5)/7
                    m.beam(edge(f,2.75,.963),edge(f,h-.36,.963),
                           .25,('#ABA89C','#C0BBAD')[j%2],5)
    m.beam(edge(0,0,.986),edge(0,height*.52,.986),.24,IVORY,6)


def pool(m):
    shell(m,False)
    box,rod=m.box,m.beam
    # Grouted tile surround, with grilles and contrasting pool edge.
    for x in range(-28,29):
        d=16.86*sqrt(1-(x/28.8)**2)
        stripe(m,x,.007,0,.028,2*d,'#B2C2BC')
    for z in range(-16,17):
        w=28.7*sqrt(1-(z/16.97)**2)
        stripe(m,0,.009,z,2*w,.026,'#B2C2BC')
    for y,w,d,c in [(.015,37,19.05,'#8AABAE'),(.023,36.54,18.58,IVORY),
                    (.035,35.8,17.84,'#1E86A7'),(.045,35.35,17.46,'#46C6C9')]:
        stripe(m,0,y,0,w,d,c)
    # Inlaid T ends below the float strings, subtle deeper bands.
    for i in range(6):
        z=(i-2.5)*2.88
        if i%2:stripe(m,0,.054,z,35.23,2.86,'#42BEC8')
        stripe(m,0,.062,z,31,.24,'#197397')
        for s in (-1,1):
            stripe(m,s*15.46,.063,z,.26,1.11,'#197397')
        box(-18.49,.29,z,.85,.53,.82,'#F1F2E1')
        box(-18.42,.6,z,1.02,.14,1.02,'#297CAC')
        rod((-18.02,.48,z-.27),(-18.02,.48,z+.27),.056,STEEL)
    for j in range(7):
        z=(j-3)*2.88
        for k in range(24):
            c=IVORY if k%2 else ('#ED5E40' if k<4 or k>=20 else '#1479AE' if j%2 else '#FED872')
            rod(((k-12)*1.49,.151,z),((k-11)*1.49,.151,z),.111,c,6)
    for s in (-1,1):
        for x in (-12,12):
            for a in (x-.46,x+.46):
                pts=[(a,.04,9.67*s),(a,.84,9.67*s),(a,1.01,9.46*s),(a,1.01,8.85*s),
                     (a,.84,8.61*s),(a,.05,8.61*s)]
                for p,q in zip(pts,pts[1:]):rod(p,q,.075,'#E7F3F8')
            for j in range(3):box(x,.11,s*(9.1+j*.17),1.17,.05,.08,STEEL)
        for x in (-9,0,9):
            for u in (-2.6,2.6):box(x+u,.25,s*13.05,.3,.52,.86,STEEL)
            for j in range(3):box(x,.57,s*(12.7+j*.35),6.6,.14,.31,'#BA8158')
    for j in range(5):
        box(22.74,.93,(j-2)*1.58,1.3,1.86,1.54,('#588A97','#71A1A9')[j%2])
        box(22.07,1.25,(j-2)*1.58,.06,.2,.38,IVORY)
    rod((0,2.32,-16.86),(0,2.32,-16.19),1.32,STEEL,32)
    rod((0,2.32,-16.19),(0,2.32,-16.13),1.16,IVORY,32)
    for x,y in [(-.63,2.67),(.53,3.12)]:rod((0,2.32,-16.08),(x,y,-16.08),.072,STEEL)



def _basketball(m):
    box,rod=m.box,m.beam
    def line(x,z,w,d,c=IVORY):
        stripe(m,x,.065,z,w,d,c)
    def arc(x,r,start=0,stop=2*pi):
        def pt(a,R):return (x+R*cos(a),.067,R*sin(a))
        for j in range(48):
            a=start+(stop-start)*j/48
            b=a+(stop-start)/48
            m.quad(pt(a,r-.056),pt(b,r-.056),pt(b,r+.056),pt(a,r+.056),IVORY)
    # The 2023 court photos show a red centre disc surrounded by green.
    stripe(m,0,.03,0,30.8,15.84,'#41886A')
    def rim(j):return (1.83*cos(j*pi/24),.044,1.83*sin(j*pi/24))
    for i in range(48):
        m.tri((0,.044,0),rim(i+1),rim(i),'#C64D39')
    line(0,0,.115,14.8)
    arc(0,1.83)
    for s in (-1,1):
        stripe(m,s*11.1,.049,0,5.82,4.91,'#BE4833')
        line(s*14,0,.107,14.8)
        line(0,s*7.4,28,.11)
        line(s*8.2,0,.11,4.9)
        for z in (-1,1):
            line(s*11.1,2.45*z,5.8,.11)
            line(s*13.65,6.49*z,.7,.11)
        arc(8.2*s,1.75)
        arc(12.44*s,6.6,(pi if s==1 else 0)-1.744,(pi if s==1 else 0)+1.744)
        box(s*16.29,.37,0,2.06,.73,1.82,'#1A5265')
        rod((s*16.36,.53,0),(s*15.3,3.29,0),.22,'#407955')
        rod((s*15.3,3.29,0),(s*12.97,3.45,0),.153,'#458455')
        # Open centres approximate clear boards. Leave the shot clocks blank.
        for y in (2.76,4.1):box(s*12.93,y,0,.13,.107,2.23,IVORY)
        for z in (-1.071,1.071):box(s*12.93,3.43,z,.127,1.44,.095,IVORY)
        for y in (3.2,3.78):box(s*12.86,y,0,.07,.069,.844,IVORY)
        for z in (-.397,.397):box(s*12.86,3.49,z,.07,.61,.07,IVORY)
        box(s*12.93,4.47,0,.22,.57,.94,'#1D2B31')
        box(s*12.93,2.76,0,.18,.16,2.25,'#193958')
        box(s*15.95,1.1,0,.51,1.37,1.31,'#226AB0')
        for j in range(14):
            def hoop(i,y,r):return s*12.45+cos(i*pi/7)*r,y,sin(i*pi/7)*r
            rod(hoop(j,3.14,.35),hoop(j+1,3.14,.35),.056,'#F24D21',4)
            if j%2:rod(hoop(j,3.1,.35),hoop(j,2.74,.218),.022,IVORY,4)


def _badminton(m):
    """One court with a full-width net. The long axis runs away from the doors."""
    b=m.box
    stripe(m,0,.025,0,6.97,14.21,'#237C65')
    for side in (-1,1):
        for z in (2.02,5.8,6.58):stripe(m,0,.064,side*z,5.89,.093,GOLD)
        for x in (2.51,2.91):stripe(m,side*x,.065,0,.091,13.25,GOLD)
        stripe(m,0,.066,4.3*side,.095,4.58,GOLD)
        x=3.15*side
        b(x,.141,0,.42,.24,.71,'#89362B')
        m.beam((x,.2,0),(x,1.72,0),.069,'#CC452C')
    for j in range(6):b(0,.85+j*.145,0,6.3,.028,.041,STEEL)
    for j in range(-15,16):b(.2*j,1.21,0,.021,.78,.03,STEEL)
    b(0,1.645,0,6.39,.118,.089,IVORY)


def _landing(m):
    """Cut through the three bays and top four treads of gym_court.entrance."""
    from gym_court import STEP_RISE, STEP_RUN
    b=m.box
    # The straight sill joins a curved floor. Follow the same eight bays as shell.
    def rim(i):
        a=2*pi*i/52
        return 28.92*cos(a),0,17.02*sin(a)
    def sill(i):
        return rim(i)[0],0,18.5
    for i in range(9,17):
        m.quad(rim(i),rim(i+1),sill(i+1),sill(i),'#BFBC9F')
    end=rim(9)[0]
    for s in (-1,1):
        m.tri((s*end,0,rim(9)[2]),(s*end,0,18.5),(s*14.43,0,18.5),'#BFBC9F')
        m.quad((s*end,0,rim(9)[2]),(s*end,-.55,rim(9)[2]),
               (s*14.43,-.55,18.5),(s*14.43,0,18.5),'#9C9986')
    b(0,-.275,19.41,28.86,.55,1.82,'#DCD3B6')
    for x in (-14.28,-4.74,4.74,14.28):
        b(x,1.42,18.18,.79,2.84,1.09,'#EDE5CE')
        b(x,2.82,18.18,.89,.109,1.16,IVORY)
    for center in (-9.56,0,9.56):
        for s in (-1,1):
            x=center+s*3.31
            b(x,.66,18.465,2.12,1.33,.091,'#709092')
            for j in (-1,0,1):b(x+j*1.04,.67,18.46,.084,1.36,.17,STEEL)
            b(x,1.34,18.47,2.19,.092,.16,STEEL)
    for i in range(4):
        y=-i*STEP_RISE
        z=20.32+(i+.5)*STEP_RUN
        b(0,y-.30,z,27.22,.60,STEP_RUN+.004,'#C8BDAE')
        b(0,y-.037,z+STEP_RUN/2,27.22,.075,.02,IVORY)
        for side in (-1,1):
            b(side*13.82,y+.06,z,.46,.96,STEP_RUN+.004,'#CCBEAA')
    for side in (-1,1):
        x=side*13.82
        m.beam((x,.66,20.32),(x,.66-4*STEP_RISE,20.32+4*STEP_RUN),.206,IVORY,4)


def gym(m,letters):
    shell(m,True)
    box,rod=m.box,m.beam
    # Local +z is the entrance. Turn the entire court, including both boards,
    # so that its centre line crosses the axis from the middle doorway.
    with m.at(0,0,0,pi/2),m.scaled(.91,1,.976):
        _basketball(m)
    # Seen on arrival both courts are to the right, beyond the sideline.
    for x in (12.64,20.65):
        with m.at(x,0,0):
            _badminton(m)
    _landing(m)
    # From the broad steps (+z), left is local -x. Curtain opening faces in.
    with m.at(-22.76,0,0,pi/2):
        box(0,.47,0,14.6,.94,5.8,'#95553A')
        for j in range(14):box(0,.978,(j-6.5)*.41,14.6,.1,.402,('#DDA36D','#D79C63')[j%2])
        box(0,3.65,-2.22,13.6,5.28,.47,'#32252B')
        for j in range(-20,21):
            box(j*.307,3.61,-1.965,.196,5.16,.11,'#392B2F')
        for x,y,w in ((-.96,4.86,.9),(.06,5.33,1.23),(.72,4.69,1.14)):
            m.tri((x-w,4.04,-1.83),(x,y,-1.83),(x+w,4.04,-1.83),'#CCA04D')
        letters('金山中学',0,3.02,-1.822,.76,'#DBB765',1.19)
        for j in range(31):
            x=(j-15)*.47
            box(x,6.46,.18,.49,1.22,1.04,('#782632','#922733','#641D2A')[j%3])
            if abs(x)>4.81:
                rod((x,1.03,.42),(x,6.11,.42),.33,('#892532','#621E2B')[j%2],7)
        box(0,5.91,.729,14.65,.12,.12,'#E6B86B')
        for s in (-1,1):
            for j in range(4):
                h=(4-j)*.206
                box(s*(7.5+j*.4),h/2,1.67,.4,h,2.4,'#99563C')
            box(s*7.27,3.57,-.98,.48,7.14,4.46,'#EBDDC3')
            # Short suspended speaker arrays flank the stage opening.
            rod((s*6.94,6.65,1.69),(s*6.05,6.65,1.69),.077,STEEL)
            for j in range(5):
                box(s*6.13,6.38-.37*j,1.68-.047*j*j,.703,.348,.624,'#233039')
    # Low sideline benches clear of the side courts and stage steps.
    for s in (-1,1):
        with m.at(-12,0,s*10.02,-s*.23):
            for x in (-2.66,0,2.66):box(x,.24,0,.29,.49,.77,STEEL)
            for j in range(3):box(0,.555,.31*(j-1),6.82,.124,.271,'#D7AA7D')


def lecture(m,letters):
    """An interpretive presentation layout, independent of the storey count."""
    b=m.box
    b(0,-.29,0,21,.58,17.6,'#6A5146')
    b(0,-.06,0,21,.24,17.6,'#DAC9B0')
    b(0,3.12,-8.62,21,6.24,.36,'#E8DCC3')
    b(0,.43,-6.42,20.9,.86,4.25,'#8D4C36')
    b(0,.89,-6.43,21,.073,4.38,'#BD4142')
    for s in (-1,1):
        for i in range(4):
            h=.72-i*.163
            b(s*8.64,h/2,-4.09+i*.38,2.46,h,.39,'#AD3937')
        b(s*6.29,3.56,-8.26,2.79,5.21,.45,'#B8875E')
        for i in range(16):
            b(s*(4.98+.173*i),3.56,-8.016,.148,5.21,.079,'#CE9A6A')
        for i in range(8):
            b(s*9.08,1.29+i*.64,-8.392,2.61,.027,.11,'#C6B08B')
        b(s*9.81,4.06,-7.96,.69,1.4,.71,'#343438')
        b(s*10.32,3.11,-6.18,.36,6.22,4.82,'#DBBA8E')
        for i in range(5):
            z=-2.55+i*2.5
            h=5.99-.39*i
            b(s*10.31,h/2,z,.33,h,2.5,'#DDD0BC')
            b(s*10.11,(h+1.81)/2,z,.14,h-2.11,2.31,'#96B7C3')
            for side in (-1,1):
                b(s*10, (h+1.79)/2,z+1.13*side,.22,h-1.81,.28,IVORY)
                for j in range(3):
                    b(s*(9.85+.068*(j%2)),(h+1.65)/2,z+(.96-.135*j)*side,
                      .19,h-1.65,.138,('#E4C6A5','#F1D7BC')[j%2])
    b(0,6.13,-8.26,21.09,.31,1.02,IVORY)
    b(0,6,-7.72,21,.08,.099,GOLD)
    b(0,3.59,-8.05,9.38,4.49,.18,'#29313B')
    b(0,3.59,-7.93,9.14,4.24,.09,'#F4F6EB')
    # Original graphic projected on screen. No reenacted school event.
    for j in range(3):
        for i in range(36):
            def p(k,y):return (k*.25-4.5,y,-7.864+.012*j)
            def hill(k):return 2.1-.158*j+.12*cos(k/2+j)+.16*sin(.38*k-j)
            m.quad(p(i,1.53),p(i+1,1.53),p(i+1,hill(i+1)),p(i,hill(i)),
                   ('#ACCCBD','#619D92','#3D7F7B')[j])
    letters('廣東金中',0,3.46,-7.8,1.16,'#22524B',1.29)
    for dx in (-.96,.96):
        b(6.59+dx,1.31,-6.64,.14,.77,.19,'#27252B')
    b(6.59,1.68,-7.18,2.31,1.51,.79,'#2D262D')
    b(6.59,1.79,-6.61,2.32,.18,.44,'#252633')
    b(6.59,1.91,-6.55,2.12,.084,.31,IVORY)
    for j in range(27):
        if j%7 not in (2,6):b(5.58+j*.077,1.98,-6.61,.048,.071,.24,'#24212B')
    b(-5.32,1.56,-5.55,1.09,1.32,.76,'#714437')
    b(-5.32,2.21,-5.55,1.29,.14,.91,'#AB7143')
    b(-5.32,1.72,-5.15,.62,.072,.066,GOLD)
    m.beam((-5.6,2.22,-5.35),(-5.6,2.62,-5.53),.036,STEEL)
    for i in range(9):
        z=-1.64+1.22*i
        y=.132+i*.19
        b(0,y/2,z,20.48,y,1.22,'#C6B9A5')
        for x in (-4.41,4.41):
            b(x,y+.015,z,1.3,.032,1.22,'#A24439')
            b(x,y+.037,z-.56,1.28,.018,.036,GOLD)
        for dx,n in ((-7.31,6),(0,10),(7.31,6)):
            for j in range(n):
                x=dx+(j-(n-1)/2)*.724
                b(x,y+.206,z,.28,.43,.25,'#493832')
                b(x,y+.46,z,.65,.17,.58,'#AE3D36')
                b(x,y+.8,z+.26,.66,.822,.186,'#903432')
                b(x,y+1.15,z+.25,.613,.199,.23,'#BF5043')
                b(x-.334,y+.649,z,.089,.091,.56,'#683A2C')


def build(m,letters):
    for name,y,draw in (('40 - Swimming hall',.04,pool),('41 - Sports deck',4.50,lambda m:gym(m,letters))):
        m.group(name)
        with m.at(12,17+y,59,-.22),m.scaled(1.055,1,1.14):
            draw(m)
    m.group('42 - Library auditorium')
    with m.at(286.3,31.46,206.4,pi):
        lecture(m,letters)
