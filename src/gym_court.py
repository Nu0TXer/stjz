"""The brick walk between the gym and the first teaching block.

Map sources © OpenStreetMap contributors, ODbL 1.0. See docs/一教与体艺馆.md.
Local +x is to the right looking from the gym towards the classroom wings.
The old pitch (527044108) fixes an envelope, not the present game markings.
"""
from math import pi, sin, cos
from random import getstate, setstate
from relief import lane

STEP_COUNT = 19
STEP_RUN = 6.72/STEP_COUNT
STAIR_BASE = .244
STEP_RISE = (4.50-STAIR_BASE)/STEP_COUNT

FLOOR = '#B47763'
JOINT = '#D1BDA8'
COURT_EDGE = [(7.2,49.22),(7.2,71.54),(7.93,72.78)]


def patch(m,x,z,w,d,y,col):
    m.quad((x-w/2,y,z-d/2),(x+w/2,y,z-d/2),
           (x+w/2,y,z+d/2),(x-w/2,y,z+d/2),col)


def games(m,basketball,volleyball,letters):
    # Set both coloured surfaces above the apron and beneath the lines.
    with m.at(5.5,18,154.4,-2.93):
        m.box(-3.64,.066,36.37,35.64,.32,21.80,'#BD5749')
        with m.at(-3.64,0,36.37),m.scaled(1.643,1.29,1.265):
            basketball(m,arched=True)
        # Turn only the red border at the bend, keeping the court lines,
        # net and green playing surface in place above the brick terrace.
        for (left,z),(end,u) in zip(COURT_EDGE,COURT_EDGE[1:]):
            m.quad((left,.225,z),(20.54,.225,z),(20.54,.225,u),(end,.225,u),'#BF574C')
        rim=COURT_EDGE+[(20.54,72.78),(20.54,49.22)]
        for (x,z),(end,u) in zip(rim,rim[1:]+rim[:1]):
            m.quad((x,.225,z),(end,.225,u),(end,.19,u),(x,.19,z),'#A24839')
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
    # Exposed rubble beneath the white wall, as seen across the net.
    # Stagger and taper the courses without disturbing the tree RNG.
    levels=(.18,.56,1.03,1.35,1.91,2.28,2.76,3.15,3.54)
    palette=('#978D7D','#9F978A','#ACA392','#B6AC99','#8E887E')
    for j,(low,high) in enumerate(zip(levels,levels[1:])):
        z=29.4
        for i in range(32):
            r=(13*i+7*j+i*j)%19
            end=min(52.2,z+.74+.058*r)
            if end>51.75:
                end=52.2
            x=21.52-.015*(r%5)
            a,bottom=z+.02,low+.018
            c,top=end-.02,high-.016
            cut=.05+.018*(r%4)
            rim=[(a,bottom+cut),(a+cut,bottom),(c-.07,bottom),(c,bottom+.08),
                 (c,top-cut),(c-cut,top),(a+.08,top),(a,top-.07)]
            for (u,y),(v,h) in zip(rim,rim[1:]+rim[:1]):
                m.tri((x-.028,(low+high)/2,(z+end)/2),(x,y,u),(x,h,v),palette[r%5])
                m.quad((x,y,u),(x,h,v),(21.59,h,v),(21.59,y,u),'#817A6D')
            z=end
            if z>=52.2:
                break
    b(21.5,4.15,40.8,.42,1.28,22.84,'#EBE6D7')
    b(21.54,4.86,40.8,.73,.18,22.93,'#FAF6E8')
    for h in (5.18,5.92):
        b(21.49,h,40.8,.087,.073,22.82,'#D2D8D1')
    for j in range(61):
        z=29.4+.38*j
        if j%12==0:
            b(21.38,4.15,z,.63,1.37,.37,'#FAF6E8')
            b(21.49,5.48,z,.15,1.28,.15,'#B7BDB4')
        else:
            b(21.49,5.49,z,.069,1.25,.067,'#E4E5DE')
        m.beam((21.49,6.10,z),(21.49,6.29,z),.088,'#E0DED3',4,.009)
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


def paving(m,x0,z0,nx,nz):
    """The red brick courses alternate directions in the training photos."""
    for i in range(nx):
        for j in range(nz):
            d=(i-j)%4
            if d not in (0,3):
                continue
            a,b=min(nx-i,2 if d==0 else 1),min(nz-j,2 if d==3 else 1)
            patch(m,x0+(i+.5*a)*.4,z0+(j+.5*b)*.4,a*.4-.033,b*.4-.033,.21,
                  ('#BD785F','#AE6953','#BE8068','#B7705C')[(i*5+2*j+i//5+j//7)%4])


def court_return(m,apron):
    """Join the falling apron to the level walk, then follow the gym bend.

    The sloped shoulder and curb widths interpolate the observed surfaces.
    Only the outside edge of the ring is covered, leaving the lane clear.
    """
    sections=[(3,.207,4.84,.198,48.98)]
    # Share the apron joints up to the point where they meet the ring.
    for x,y,z in apron[1:-1]:
        sections.append((x,y,4.84,.198,z))
    # At the bend the road falls away from the court. The shoulder narrows
    # by the red corner and continues to the bars in exercise.lower_slope.
    for edge,height,z in [(4.84,.198,66.22),(4.84,.198,67.06),
                          (6.99,.198,71.54),(7.72,.198,72.78),
                          (10.03,.198,77.04),(13,-.769,82.45)]:
        sections.append((3+.574*(z-66.22),-.787,edge,height,z))
    for i,(x,y,u,h,z) in enumerate(sections):
        def pt(t):
            return x+(u-x)*t,y+(h-y)*t,z
        # Pitched brick gives way to a short stone batter at the bend.
        row=[pt(0),pt(.18),pt(.82),pt(1), (21.42,h,z)]
        if i:
            cols = ('#C2977D','#B67A64','#D1A78C') if z<=66.22 else (
                '#C4B49A','#A18E77','#D7CBB2')
            for j,color in enumerate(cols):
                m.quad(prev[j],row[j],row[j+1],prev[j+1],color)
            if z<=77.04:
                m.quad(prev[3],row[3],row[4],prev[4],FLOOR)
                a,c=prev[4],row[4]
                m.quad(a,c,(c[0],-20,z),(a[0],-20,a[2]),'#AD9B81')
        prev=row
    # Narrow grass strip and pale kerb at the foot of the stone wall.
    m.box(20.695,.198,63.4,.19,.05,22.52,'#DDCFB8')
    m.box(21.19,.05,63.4,.8,.338,22.52,'#83A055')
    for j in range(22):
        x=21.01+.17*(j%3)
        z=52.51+.995*j
        m.tri((x-.14,.219,z),(x+.07,.32,z+.16),(x+.09,.219,z+.36),'#65894D')
        m.tri((x,.219,z+.12),(x-.11,.365,z+.23),(x+.09,.219,z+.31),'#98AD57')


def approach(m,tree,blob):
    state=getstate()
    with m.at(5.5,18,154.4,-2.93):
        # Paving beneath the low entrance beam and along the two courts.
        m.box(-2.14,-.801,34.94,47.14,2,28.14,FLOOR)
        m.box(-27.06,.017,34.25,4.53,.377,25.5,'#B9836B')
        m.box(-30.52,.013,32.65,2.62,.369,21.34,'#BC876F')
        # Carry the narrow side walk around the corner. The diagonal lane
        # ends here, leaving the two pale stripes overhanging the old scarp.
        m.box(-30.52,.009,45.14,2.62,.38,3.68,FLOOR)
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
        for field in [(-25,48.08,113,2),(-23.6,21.86,103,7),(-28,23,8,57),
                      (14.26,25.27,17,55),(4.86,49.15,5,44),(10.08,72.88,28,10)]:
            paving(m,*field)
        # The brick forecourt falls gently onto the gym loop. Reconstruct
        # the complete section across the plaza rather than two isolated
        # little flights over a bare scarp. The ring stays at y=17.23.
        # Build the joints as shared edges of the paving. A floating line
        # would sink into one of the two triangles of the tapered apron.
        xs=(-31.83,-28.95,-25.37,-21,-15,-9,-3,1.31,3)
        for i,x in enumerate(xs):
            end=56.22-.142*(x+25.37) if x<-25.37 else 66.24+.395*x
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
            if not i:
                for a,c in zip(section,section[1:]):
                    m.quad(a,c,(x,-20,c[2]),(x,-20,a[2]),'#A1927D')
            prev=section
        court_return(m,section)
        for i in range(5):
            z=73.48+i*.71
            left=7.83+(z-72.78)*2.31/4.26
            patch(m,(left+20.31)/2,z,20.31-left,.068,.223,JOINT)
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
    # September 2025 training photos: upper glass ribbon, inscription,
    # four pale blades interrupted by the two intermediate piers.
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
    fascia(14.36,.91,-.52,2.94,'#607C80')
    for j in range(-10,11):
        x=j*1.72
        b(x,14.81,face(x)-.49,.084,.91,.099,'#B9C3BD')
    fascia(15.26,.18,-.34,3.17,cream)
    # Shorter curved runs between the piers leave the outer name strip clear.
    for left,right in [(-18.92,-15.01),(-13.55,-5.47),(-4.01,4.01),
                       (5.47,13.55),(15.01,18.92)]:
        for j in range(5):
            x0=left+(right-left)*j/5
            x1=left+(right-left)*(j+1)/5
            for i in range(4):
                y=8.94+.433*i
                z0,z1=face(x0)-.98,face(x1)-.98
                m.quad((x0,y,z0),(x1,y,z1),(x1,y+.148,z1),(x0,y+.148,z0),cream)
                for h in (y,y+.148):
                    m.quad((x0,h,z0),(x1,h,z1),(x1,h,z1-.95),(x0,h,z0-.95),
                           '#D6D2C5' if h==y else '#F5F1E4')
            if j in (1,4):
                b(x0,9.76,face(x0)-1.29,.082,1.65,.13,'#ABB2A7')
    for i,ch in enumerate('强健体魄报效祖国'):
        x=3.34*(i-3.5)+(.71 if i>=4 else -.71)
        with m.at(x,12.38,face(x)+.105,.0228*x):
            letters(ch,0,0,0,1.94,'#596761')
    # A full-width slab spans the glass doors, set back from the stair head.
    b(0,2.19,18.78,28.75,4.38,3.09,'#9A958A')
    b(0,4.42,18.68,28.86,.16,3.28,'#B6AFA0')
    # Deep tiled reveal around three sets of glazed doors. The silver return
    # marks the central doors. Keep the landing continuous across the facade.
    b(0,7.51,16.37,28.52,6.04,2.69,'#BDB6A9')
    b(0,9.65,17.82,27.06,1.78,.32,'#B4A99A')
    for y in (9.22,10.01):
        b(0,y,17.99,26.85,.035,.046,'#928F86')
    for j in range(-7,8):
        b(1.72*j,9.65,18,.035,1.72,.036,'#928F86')
    for x in (-8.61,0,8.61):
        w=7.82 if x==0 else 6.25
        b(x,6.66,18.06,w,4.32,.66,'#344C50')
        for i in range(7):
            b(x+w*(i/6-.5),8.23,18.42,.075,1.17,.105,iron)
        for h in (4.54,7.65,8.81):
            b(x,h,18.42,w+.11,.093,.117,'#687D7C')
        b(x,6.07,18.435,4.46,3.09,.05,'#24383B')
        metal='#D2CFC1' if x==0 else '#728482'
        b(x,7.65,18.55,4.73,.205,.29,metal)
        b(x,6.07,18.485,.066,3.13,.077,iron)
        for side in (-1,1):
            b(x+side*2.29,6.06,18.54,.144,3.13,.286,metal)
            b(x+side*w/2,6.07,18.437,.082,3.14,.103,iron)
            b(x+side*.18,5.87,18.621,.066,1.05,.075,cream)
            b(x+side*1.13,5.96,18.524,2.18,.081,.06,'#AC5947')
    for x in (-14.28,-4.74,4.74,14.28):
        d=19.67 if abs(x)<6 else 18.59
        b(x,7.51,d-1.17,1.46,6.23,2.34,cream)
        for j in range(8):
            b(x,5.04+.76*j,d+.012,1.45,.028,.034,'#B6B1A6')
    # Side guards only turn along the landing. No rails across the stairs.
    for sign in (-1,1):
        x=sign*13.98
        for y in (4.69,5.61):
            b(x,y,19.427,.082,.073,1.795,iron)
        for j in range(8):
            b(x,5.05,18.62+j*.237,.056,1.11,.054,iron)
    for j,ch in enumerate('体艺馆'):
        letters(ch,-14.28,9.22-1.09*j,18.653,.93,'#3E4741')
    # Approximate count from the unobstructed right margin of the side view.
    # Keep the existing rise and run between the gym loop and upper deck.
    length=STEP_RUN
    for j in range(STEP_COUNT):
        z=27.04-(j+.5)*length
        h=STAIR_BASE+STEP_RISE*(j+1)
        # Recess each riser below its lighter granite cap. Overlapping
        # coplanar faces formerly produced diagonal streaks in oblique views.
        b(0,(h-.07)/2,z,27.19,h-.07,length+.007,'#978E84')
        b(0,h-.043,z+.011,27.22,.086,length+.022,
          ('#BEB6AB','#C6BBAD','#C3B8AA')[j%3])
        for x in (-8.82,-2.97,2.97,8.82):
            b(x,h+.005,z,.036,.011,length-.02,'#938E88')
    _stair_garden(m)


def _globes(m,x,y,z):
    """One high globe and two lower ones on curved metal arms."""
    metal='#34474A'
    def shaft(a,b,r,s):
        m.beam((x,y+a,z),(x,y+b,z),r,metal,8,s)
    shaft(0,.12,.275,.25)
    shaft(.12,.69,.177,.118)
    shaft(.69,3.15,.092,.077)
    for h in (.71,2.31,2.53):
        shaft(h-.04,h+.04,.126,.13)
    for side in (-1,0,1):
        u=x+.65*side
        h=y+(3.15 if side==0 else 2.57)
        if side:
            points=[(x,y+2.29,z),(x+side*.47,y+2.34,z),(u,h-.12,z),(u,h,z)]
            for a,b in zip(points,points[1:]):
                m.beam(a,b,.048,metal)
        m.beam((u,h-.05,z),(u,h+.09,z),.085,metal,8,.188)
        profile=((.07,.13),(.16,.243),(.31,.28),(.47,.231),(.57,.127),(.60,.018))
        for (a,r),(b,s) in zip(profile,profile[1:]):
            m.beam((u,h+a,z),(u,h+b,z),r,'#FFF6DB',9,s)


def _stair_garden(m):
    # Bed the whole stair foot on paving just above the oblique ring.
    # The previous tapered sheet fell below the road at one end.
    m.box(0,.11,28.22,32.44,.268,2.4,'#AD6957')
    with m.at(0,.041,0):
        paving(m,-16,27.02,80,6)
    for z in (27.68,29.27):
        patch(m,0,z,32.38,.078,.259,JOINT)
    patch(m,0,27.38,27.24,.263,.262,'#645C54')
    for j in range(128):
        patch(m,(j-63.5)*.212,27.38,.062,.26,.269,'#ACA597')
    # Keep the casting and both arms out of the bend's clear width.
    m.box(-15.61,.108,26.18,1.17,.272,1.69,'#B39279')
    _globes(m,-15.69,STAIR_BASE,26.07)
    # Sloping granite cheeks with a separate continuous clipped hedge.
    # Sweep the cross section to keep both the bank and its end faces closed.
    for side in (-1,1):
        def point(t,x,h):
            return side*x,h,27.04-6.72*t
        for i in range(25):
            t=i/24
            h=.82+4.34*t
            crown=h+.42+.022*sin(i*2.1)
            profile=[(13.6,0),(13.6,h-.12),(13.55,h-.12),(13.55,h),
                     (14.08,h),(14.08,h-.24),(14.16,crown-.11),
                     (14.29,crown),(14.91,crown-.016),(15.04,crown-.18),
                     (15.04,h-.29),(15.01,h-.29),(15.01,0)]
            green=('#75984D','#72934B','#7A9B4C','#729349')[i%4]
            colors=('#BBAE9C','#A89F90','#D9D3C4','#EAE1D1','#AFA48F',
                    '#567B3A','#688E41',green,'#698546','#50703E',
                    '#958F79','#BDB19C','#9A957F')
            row=[point(t,x,y) for x,y in profile]
            if i:
                for k,col in enumerate(colors):
                    j=(k+1)%len(row)
                    m.quad(prev[k],prev[j],row[j],row[k],col)
            if i in (0,24):
                for k in (0,5):
                    u,a=(13.6,h) if k==0 else (14.08,h-.24)
                    v=14.08 if k==0 else 15.01
                    m.quad(point(t,u,0),point(t,v,0),point(t,v,a),point(t,u,a),'#C9BDAB')
                for k in range(5,10):
                    m.tri(row[k],row[k+1],point(t,14.58,h-.27),'#60823F')
                m.tri(row[10],row[5],point(t,14.58,h-.27),'#60823F')
            if i%2==1:
                m.quad(point(t,13.55,h+.008),point(t,14.08,h+.008),
                       point(t+.005,14.08,h+.03),point(t+.005,13.55,h+.03),'#BDB5A8')
            prev=row
