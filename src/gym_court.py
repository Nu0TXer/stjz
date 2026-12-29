"""The brick walk between the gym and the first teaching block.

Map sources © OpenStreetMap contributors, ODbL 1.0. See docs/一教与体艺馆.md.
Local +x is to the right looking from the gym towards the classroom wings.
The old pitch (527044108) fixes an envelope, not the present game markings.
"""
from math import pi, sin, cos
from random import getstate, setstate
from relief import lane

FLOOR = '#B47763'
JOINT = '#D1BDA8'


def patch(m,x,z,w,d,y,col):
    m.quad((x-w/2,y,z-d/2),(x+w/2,y,z-d/2),
           (x+w/2,y,z+d/2),(x-w/2,y,z+d/2),col)


def games(m,basketball,volleyball,letters):
    # Set both coloured surfaces above the apron and beneath the lines.
    with m.at(5.5,18,154.4,-2.93):
        m.box(-3.64,.066,36.37,35.64,.32,21.80,'#BD5749')
        with m.at(-3.64,0,36.37),m.scaled(1.643,1.29,1.265):
            basketball(m,arched=True)
        m.box(13.87,.068,61.0,13.34,.314,23.56,'#BF574C')
        with m.at(13.87,0,61.0),m.scaled(1.015,1.23,.956):
            volleyball(m)
        # The board faces the court from the tree line. Keep the broad
        # red-brick walk behind the hoop unobstructed.
        with m.at(21.84,.199,39.18,-pi/2):
            noticeboard(m,letters)


def noticeboard(m,letters):
    """Sheltered metal noticeboard in the 2025 training photographs."""
    b=m.box
    edge,frame,shade='#D8D6C7','#918F86','#6F7876'
    # The posts stand just across the edge of the paved strip.
    b(0,-.155,.11,16.44,.304,1.41,'#BB7861')
    for i in range(6):
        x=(i-2.5)*3.14
        b(x,.035,0,.494,.19,.502,'#9C9480')
        b(x,1.77,0,.172,3.49,.188,shade)
        b(x,2.04,.117,.093,1.79,.082,edge)
        # Slim curved canopy brackets above the display.
        for a,c in zip(((.11,2.98),(.49,3.41),(.87,3.57)),
                       ((.49,3.41),(.87,3.57),(1.24,3.61))):
            m.beam((x,a[1],a[0]),(x,c[1],c[0]),.043,frame,6)
    for i in range(5):
        x=(i-2)*3.14
        b(x,2.04,0,3.07,1.74,.14,frame)
        b(x,2.04,.088,2.96,1.53,.059,('#AFB7B1','#B7BEB6','#C5C6B7')[i%3])
        for z in (-.112,.13):
            b(x,2.05,z,.048,1.56,.028,edge)
        # Small pin heads, no invented notices or class names.
        for dx in (-1.29,1.29):
            for y in (1.45,2.63):
                b(x+dx,y,.133,.048,.048,.036,shade)
    b(0,1.21,.37,15.93,.12,1.03,frame)
    b(0,1.25,.891,15.96,.10,.048,edge)
    b(0,2.94,0,15.96,.164,.387,edge)
    b(0,3.28,0,15.77,.43,.126,'#C5BEAB')
    letters('创一流业绩',0,3.28,.082,.291,'#98352B',step=1.48)
    # Rolled sheet, rising slightly over the front lip.
    profile=[(-.44,3.49),(.12,3.61),(.61,3.68),(1.01,3.69),(1.34,3.65)]
    for (u,y),(v,h) in zip(profile,profile[1:]):
        for offset,col in ((0,edge),(-.072,frame)):
            m.quad((-8.06,y+offset,u),(8.06,y+offset,u),
                   (8.06,h+offset,v),(-8.06,h+offset,v),col)
        for x in (-8.06,8.06):
            m.quad((x,y,u),(x,h,v),(x,h-.072,v),(x,y-.072,u),edge)
    for z,y in (profile[0],profile[-1]):
        b(0,y-.04,z,16.17,.107,.068,edge)


def hoop(m,arc):
    # White bent stanchion, open backboard frame, braces and hanging net.
    ivory='#F3F1DE'
    m.box(9.75,.28,0,.63,.17,.77,'#727871')
    path=[(9.76,.32,0),(9.76,1.91,0),(9.64,2.48,0),
          (9.34,2.88,0),(8.94,3.08,0),(8.32,3.14,0)]
    for a,b in zip(path,path[1:]):
        m.beam(a,b,.136,ivory,8)
    for side in (-1,1):
        m.beam((8.32,3.11,0),(8.26,3.54,side*.83),.043,ivory,5)
        m.box(8.25,3.47,side*.964,.092,1.27,.066,'#497170')
        m.box(8.25,3.47+.603*side,0,.094,.073,1.96,'#497170')
        m.box(8.197,3.28,side*.337,.023,.48,.044,'#E8E6CE')
        m.box(8.197,3.28+.21*side,0,.023,.051,.68,'#E8E6CE')
    m.box(8.13,3.04,0,.28,.13,.21,'#B74E3C')
    arc(7.86,.29,0,2*pi,14,'#BD523C',3.035,.046)
    for j in range(9):
        t=j*2*pi/9
        for k in (-1,1):
            a=t+k*.49
            m.quad((7.86+.25*cos(t),3,.25*sin(t)),(7.88+.25*cos(t),3,.25*sin(t)),
                   (7.88+.17*cos(a),2.61,.17*sin(a)),(7.86+.17*cos(a),2.61,.17*sin(a)),ivory)


def wall(m,tree,blob):
    # The lower return stops before the lane to the dorms. Taper the upper
    # shelf back to the wooded slope rather than blocking the junction.
    b=m.box
    b(22.12,2.21,40.8,1.09,4.72,22.8,'#908675')
    for j in range(10):
        for i in range(15):
            z=29.4+(i-.5*(j%2))*1.64
            left,right=max(29.4,z),min(52.2,z+1.64)
            if right-left>.04:
                b(21.543,.35+j*.334,(left+right)/2,.109,.308,right-left-.035,
                  ('#A39681','#988B79','#B9AB93','#B3A38B')[(i*3+j+i//3)%4])
    b(21.5,4.15,40.8,.42,1.28,22.84,'#EBE6D7')
    b(21.54,4.86,40.8,.73,.18,22.93,'#FAF6E8')
    for h in (5.18,5.92):
        b(21.49,h,40.8,.087,.073,22.82,'#D2D8D1')
    for j in range(59):
        b(21.49,5.49,29.46+.39*j,.087,1.29,.074,'#D8D9CF')
    for z in (29.4,52.2):
        b(22.15,2.31,z,1.24,4.76,.28,'#C0B59F')
    # Surface closes right up to the cap. The high ground is inferred.
    # Form a continuous bank behind the stonework. At the outer corners
    # the top recedes to join the lower slope rather than spanning the air.
    for i,(x,y,u,v) in enumerate([(22.44,4.61,29.4,52.2),(26,4.66,30.5,51.4),
                                 (30,4.04,31.9,50.2),(35,2.1,35,49),
                                 (41,-6,35.8,48),(48,-20,36.8,47)]):
        row=[(x,min(y-.3,.09),28.42),(x,y,u),(x,y,v),(x,min(y-.3,-1.21),55)]
        if i:
            for j,col in enumerate(('#869759','#88A165','#7D9058')):
                m.quad(last[j],last[j+1],row[j+1],row[j],col)
            for j in (0,3):
                a,c=last[j],row[j]
                m.quad(a,c,(c[0],-21,c[2]),(a[0],-21,a[2]),'#78865B')
        last=row
    for i in range(15):
        blob(23.14,4.81,30.65+1.42*i,.83,.7,1.11,'#5D8548',6)
    for i in range(4):
        tree(25.69,4.61,31+5.78*i,9.6+i*.47)
    tree(25.62,.01,22.72,10.2)
    tree(24.6,.01,12.52,12.1)


def approach(m,tree,blob):
    state=getstate()
    with m.at(5.5,18,154.4,-2.93):
        # Paving beneath the low entrance beam and along the two courts.
        m.box(-2.14,-.801,34.94,47.14,2,28.14,FLOOR)
        m.box(-27.06,.017,34.25,4.53,.377,25.5,'#B9836B')
        m.box(-30.52,.013,32.65,2.62,.369,21.34,'#BC876F')
        for x in (-29.6,-22.02,14.56,16.49,17.8):
            patch(m,x,34.14,.186,25.13,.213,JOINT)
        for z in (21.83,24.95,47.61,48.74):
            patch(m,-4.26,z,50.42,.14,.212,JOINT)
        # A narrow grated drain and two circular covers by the volleyball end.
        patch(m,-3.4,47.91,45,.37,.215,'#655F55')
        for j in range(172):
            patch(m,-25.73+j*.26,47.91,.084,.36,.222,'#A19D8C')
        for x in (12.2,16.21):
            m.beam((x,.177,48.73),(x,.228,48.73),.687,'#BEBAA9',16)
            m.beam((x,.228,48.73),(x,.242,48.73),.551,'#968E7E',16)
        # Equal bricks laid at right angles in a repeating herringbone.
        for x0,z0,nx,nz in [(-25,48.08,113,2),(-23.6,21.86,103,7),(-28,23,8,57)]:
            for i in range(nx):
                for j in range(nz):
                    d=(i-j)%4
                    if d not in (0,3):
                        continue
                    a,b=min(nx-i,2 if d==0 else 1),min(nz-j,2 if d==3 else 1)
                    patch(m,x0+(i+.5*a)*.4,z0+(j+.5*b)*.4,a*.4-.033,b*.4-.033,.21,
                          ('#BD785F','#AE6953','#BE8068','#B7705C')[(i*5+2*j)%4])
        # The brick forecourt falls gently onto the gym loop. Reconstruct
        # the complete section across the plaza rather than two isolated
        # little flights over a bare scarp. The ring stays at y=17.23.
        # Build the joints as shared edges of the paving. A floating line
        # would sink into one of the two triangles of the tapered apron.
        xs=(-28.95,-25.37,-21,-15,-9,-3,1.31,4.19)
        for i,x in enumerate(xs):
            end=66.24+.395*x
            section=[(x,.207,46.96)]
            colours=[FLOOR]
            run=end-1.95-49.03
            for v in (0,1/3,2/3,1):
                for t in (v,v+.105/run):
                    section.append((x,.208-.976*t,49.03+t*run))
                colours.extend((JOINT,FLOOR))
            section.append((x,-.798,end))
            colours[-1]='#BDA792'
            if i:
                for k,col in enumerate(colours):
                    m.quad(prev[k],section[k],section[k+1],prev[k+1],col)
            if i in (0,len(xs)-1):
                for a,c in zip(section,section[1:]):
                    m.quad(a,c,(x,-20,c[2]),(x,-20,a[2]),'#A1927D')
            prev=section
        # The shorter pitch lies nearer the gym, beyond the near corner
        # of the basketball court. Stop before the bend in the gym loop.
        # Chamfer the corner parallel to the bend in the ring, keeping
        # a walking strip on both sides of the red playing surround.
        for i,(left,z) in enumerate([(4.19,48.98),(4.19,66.9),(9.96,77.05)]):
            row=[(left,.198,z),(21.42,.198,z)]
            if i:
                m.quad(prev[0],prev[1],row[1],row[0],FLOOR)
                for a,c in zip(prev,row):
                    m.quad(a,c,(c[0],-20,c[2]),(a[0],-20,a[2]),'#AD9B81')
            if i==2:
                a,c=row
                m.quad(a,c,(c[0],-20,c[2]),(a[0],-20,a[2]),'#A39681')
            prev=row
        for i in range(5):
            patch(m,14.68,73.48+i*.71,11.25,.068,.223,JOINT)
        for x in (11.68,15.69):
            m.beam((x,.18,74.19),(x,.22,74.19),.59,'#BEBAA9',16)
            m.beam((x,.22,74.19),(x,.23,74.19),.46,'#A49580',16)
        with m.at(0,0,22.6):
            wall(m,tree,blob)
    # The two older paths meet below the upper stone retaining wall.
    lane(m,[(-5.59,106.9,18.223),(-22.99,111.18,18.224),(-19.51,130.77,18.23),
            (-31.1,133.5,18.244)],3.59,'#B98067',base=16.38,curb=False)
    lane(m,[(23.99,103.28,18.203),(31.7,114.6,18.24)],4.29,'#BC8A71',
         base=16.42,curb=False)
    setstate(state)


def entrance(m,letters):
    """Gym's curved frieze and stairs, in the ellipse's local frame."""
    b=m.box
    stone,cream,iron='#D4C7B6','#EAE2D5','#586A71'
    # The sunshades pass in front of three recessed door bays. The two
    # main piers interrupt them and rise to the fascia below the lettering.
    def face(x):
        return 20.87-.0114*x*x

    def fascia(y,h,d,depth,colour):
        for j in range(22):
            a=-18.92+1.72*j
            def v(i,u,t):
                x=a+1.72*i
                return x,y+t*h,face(x)+d-u*depth
            m.quad(v(0,0,0),v(1,0,0),v(1,0,1),v(0,0,1),colour)
            for t in (0,1):
                m.quad(v(0,0,t),v(1,0,t),v(1,1,t),v(0,1,t),
                       '#AA9D91' if t==0 else cream)
    fascia(10.56,3.58,0,3.72,stone)
    fascia(14.13,.23,.09,3.76,cream)
    for h in (11.14,12.09,13.04):
        fascia(h,.023,.028,.07,'#C3B7AB')
    for i in range(21):
        x=(i-10)*1.72
        b(x,12.32,face(x)+.05,.027,3.47,.036,'#B9AC9E')
    for j in range(4):
        fascia(8.71+j*.471,.178,.126,1.23,'#F2EDE0')
    for i,ch in enumerate('强健体魄报效祖国'):
        x=3.34*(i-3.5)+(.71 if i>=4 else -.71)
        with m.at(x,12.38,face(x)+.105,.0228*x):
            letters(ch,0,0,0,1.94,'#596761')
    # A full-width slab spans the glass doors, set back from the stair head.
    b(0,2.25,18.78,28.75,4.49,3.09,'#9A958A')
    b(0,4.42,18.69,28.86,.16,3.29,'#B6AFA0')
    for x in (-9.56,0,9.56):
        b(x,7.35,17.63,9.19,5.77,1.51,'#31474C')
        for j in range(-3,4):
            b(x+1.34*j,6.78,18.42,.09,4.63,.131,iron)
        for h in (4.57,8.33,8.88):
            b(x,h,18.41,8.65,.116,.124,'#809298')
        b(x,6.37,18.466,4.53,3.61,.043,'#273638')
        b(x,6.4,18.518,.089,3.69,.077,iron)
        for side in (-1,1):
            b(x+side*.18,6.04,18.6,.078,1.05,.087,cream)
            b(x+side*1.13,6.22,18.575,2.18,.097,.086,'#9C4F41')
    for x in (-14.28,-4.74,4.74,14.28):
        # Set the two inner door piers on the landing, clear of the last tread.
        d=face(x)-(.62 if abs(x)<6 else 0)
        b(x,7.51,d-1.32,1.46,6.23,3.02,cream)
        for j in range(7):
            b(x,5.04+.76*j,d+.203,1.45,.028,.045,'#B6B1A6')
    for j,ch in enumerate('体艺馆'):
        letters(ch,-14.28,9.22-1.09*j,face(-14.28)+.26,.93,'#3E4741')
    # The flight is much wider than the doors and ends on a level sill.
    for j in range(15):
        length=6.72/15
        z=27.04-(j+.5)*length
        h=.112+(4.50-.112)*(j+1)/15
        b(0,h/2,z,27.19,h,length+.007,'#978E84')
        b(0,h-.043,z+.016,27.22,.086,length+.019,
          ('#BEB6AB','#C6BBAD','#C3B8AA')[j%3])
        for x in (-8.82,-2.97,2.97,8.82):
            b(x,h+.005,z,.036,.011,length-.02,'#938E88')
    for sign in (-1,1):
        x=sign*13.82
        m.beam((x,.8,27.05),(x,5.16,20.31),.28,cream,4)
        for j in range(7):
            h=.88+j*.665
            b(x,h/2,26.49-j*.957,.46,h,.97,stone)
            b(x+sign*.625,h-.12,26.42-j*.957,.85,1.13,1.05,'#628043')
    m.quad((-13.75,.101,27.04),(13.75,.101,27.04),
           (13.75,.225,31.21),(-13.75,.225,30.31),'#BB836C')
