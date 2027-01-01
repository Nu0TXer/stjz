"""Two hillside classroom studies, retaining walls and shared buildings.

Units are those of the old plan, not metres. Keep the tentative layout separate
from the local elevations so that a better plan only requires moving the frames.
See docs/教学楼.md for source views and unresolved identifications.
"""
from math import pi, sin, cos
from academy import WHITE, TRIM, STONE, SHADE, _panel, _window

PEACH = '#D7A993'
ROSE = '#DDB59D'
SLATE = '#758782'
TILE = '#BF7751'
BRASS = '#DFAD56'
MARBLE = '#ECE9E1'
STEP = '#A99E90'
RAIL = '#617574'


def _second(m, letters=None):
    """Offset wings and the external switchback seen behind the open gallery."""
    box = m.box
    H = 5.25
    # Stepped foundations follow the slope beneath each wing of the block.
    box(0, -2.1, 0, 80.8, 4.6, 12.43, SHADE)
    box(-34, -2.11, 14.4, 11.27, 4.63, 17.63, SHADE)
    box(3, -2.1, 17.87, 10.86, 4.64, 24.43, SHADE)
    box(-17, -2.19, 16.55, 24.76, 4.71, 21.51, '#D9D3BF')
    box(-17, .238, 18.47, 23.61, .14, 18.93, '#E6DECE')
    for side in (-1, 1):
        box(-17+side*8.44,.59,24,2.74,.66,6.59,SHADE)
        box(-17+side*8.44,1.01,24,2.37,.43,6.17,'#64884B')

    # Windows are set behind a walkable gallery slab. Warm panels stop at
    # the white posts and do not wrap onto the plain end wall.
    def run(width, depth, levels, bays, color, walk=True, stair=False):
        unit = width/bays
        height = levels*H
        box(0, height/2, 0, width, height, depth, TRIM)
        for side in (-1, 1):
            with m.at(0, 0, side*depth/2, pi if side < 0 else 0):
                for j in range(levels):
                    y = j*H
                    for i in range(bays):
                        _window(m, (i+.5)*unit-width/2, y+2.7, unit*.82, 3.15,
                                3, i+j, frame='#48656A')
                    if side == 1 and walk:
                        box(0, y+.21, 1.04, width, .46, 2.56, WHITE)
                        gap = 3.36 if stair and j == 1 else 0
                        box(gap/2,y+1.05,2.14,width-gap-.04,1.22,.26,color)
                        box(gap/2,y+1.71,2.14,width-gap,.113,.35,WHITE)
                    else:
                        _panel(m, 0, y+.47, .11, width, .92, color)
                        box(0, y+4.54, .15, width+.09, .21, .46, WHITE)
                if side == 1 and walk:
                    for i in range(bays+1):
                        box(i*unit-width/2, height/2, 2.12, .45, height,
                            .57, WHITE)
            box(width*side/2, height/2, 0, .68, height+.3, depth+.09, WHITE)
        box(0, height+.24, 1 if walk else 0, width+.79, .57,
            depth+(2.81 if walk else .88), WHITE)
        box(0, height+.58, .9 if walk else 0, width, .18,
            depth+(1.94 if walk else 0), '#A7B1AA')
        for side in (-1, 1):
            box(0, height+.97, side*depth/2+(2.1 if walk and side==1 else 0),
                width+.74, 1.02, .55, color)
        return height

    # Preserve a central recess in the rear bar for the exposed stair flights.
    with m.at(-30, 0, -.65):
        run(19, 9.7, 5, 3, PEACH)
    with m.at(18, 0, -.65):
        run(43, 9.7, 5, 7, PEACH)
    box(-12, 13.12, -2.22, 17, 26.22, 6.56, '#95A29D')
    for k in range(5):
        with m.at(-12, k*H, 1.06):
            for x in (-6.24, 0, 6.24):
                _window(m, x, 2.74, 3.65, 3.43, 3, k)
        y = k*H
        # A single rising diagonal in each opening. A recessed landing
        # connects the upper end of each flight to the next gallery.
        for i in range(14):
            box(-12+(i-6.5)*.77, y+(i+1)*H/14, 4.54, .79,.45,2.78,STONE)
        for side in (-1,1):
            box(-12+side*6.86, y, 3.98, 3.11, .42, 5.27, WHITE)
        box(-12,y,2.08,10.83,.44,1.89,STONE)
        end = min(y+H,25.0)
        m.quad((-17.4,y+.17,6.05), (-6.6,end+.17,6.05),
               (-6.6,end+1.37,6.05), (-17.4,y+1.37,6.05), WHITE)
        m.beam((-17.4,y+1.44,6.05),(-6.6,end+1.44,6.05),.085,RAIL,4)
        box(-12, y+1.03, 6.49, 16.68, 1.22, .33, PEACH)
        box(-12, y+.16, 6.52, 16.81, .41, .39, WHITE)
    for x in (-20.32,-14.77,-9.23,-3.68):
        box(x, 13.26, 6.67, .51, 26.52, .69, WHITE)
    box(-12, 26.42, .36, 17.4, .51, 12.24, WHITE)
    for x in (-21, -10, 1):
        box(x, 27.75, 5.46, .58, 2.6, .58, TRIM)
    box(-10, 29.08, .25, 23.25, .65, 11.77, '#E5A554')

    # Receding left return with peach end panels, and a projecting, shorter
    # right return with deeply shadowed openings and projecting parapets.
    with m.at(-34, 0, 15.04, pi/2):
        height = run(16.64, 9.9, 5, 3, PEACH)
    with m.at(-34, 0, 23.73):
        for j in range(5):
            _panel(m, 0, j*H+2.67, .04, 8.66, 4.36, ROSE)
        box(0, height+.92, -.14, 10.53, 1.1, .38, PEACH)
    with m.at(1.97, 0, 18.4, pi/2):
        run(22.45, 8.48, 4, 4, WHITE, stair=True)
        # Two terracotta lines follow the open balcony in the 2026
        # photographs. The pink wall behind it is set back from the rail.
        for k in range(1, 4):
            y = k*H
            gap = 3.36 if k == 1 else 0
            for dy in (.89,1.21):
                box(gap/2,y+dy,6.53,22.47-gap,.115,.08,'#C6846B')
            box(gap/2,y+1.92,6.4,22.47-gap,.08,.09,RAIL)
            for j in range(-2,3):
                box(j*5.57,y+1.82,6.4,.091,.32,.091,RAIL)
            box(0,y+4.69,4.34,22.44,.6,.17,ROSE)
            for j in range(-2,3):
                box(j*5.48,y+2.83,4.34,.42,3.18,.17,ROSE)
    with m.at(2.17, 0, 29.95):
        box(-.56, 11.02, .42, 7.84, 22.05, 1.09, TRIM)
        _panel(m,-.56,11.73,.984,6.71,17.72,'#FAF6EF')
        for side in (-1,1):
            box(-.56+3.76*side,11,.97,.25,21.72,.21,WHITE)
        # Column order and red paint from the 2026 chess tables. The
        # published school objective supplies the cropped ends (see docs).
        if letters is not None:
            for x, column in ((.74,'创一流业绩树一流品牌'),(-1.86,'建一流名校育一流人才')):
                for j,ch in enumerate(column):
                    letters(ch,x,19.42-1.42*j-(.72 if j>=5 else 0),1.043,
                            1.36,'#AB3337')
        box(-.52, 22.45, -2.08, 8.43, .51, 6.61, TILE)
        for k in range(4):
            box(4.58, .86+k*H, -.18, 3.03, 1.42, .64, WHITE)
            box(4.58, 1.66+k*H, -.04, 3.24, .21, .61, SHADE)
            # Stepping balcony bands project beyond the corner opening.
            box(4.97,k*H+.31,-.18,3.58,.43,1.44,WHITE)
            box(6.56,k*H+.31,-11.45,.87,.43,22.43,WHITE)
            # Keep a clear gap in the second-floor railing at the stair head.
            reach = 18.70 if k == 1 else 22.61
            box(6.59,k*H+1.59,-22.755+reach/2,.64,.21,reach,WHITE)
            for dy in (.89,1.21):
                box(4.58,k*H+dy,.18,3.03,.115,.07,'#C6846B')
            box(4.58,k*H+1.92,-.04,3.1,.08,.09,RAIL)
        box(4.4,8.33,-.41,2.32,3.05,.29,ROSE)
        with m.at(4.4,8.33,-.26):
            _window(m,0,0,1.89,1.97,2)
        box(6.43,10.37,.21,.63,20.8,.66,TRIM)
    # The outside stair climbs to the first gallery above the ground floor.
    # Stop at its edge instead of burying treads in the landing slab.
    foot, head = 17.11, 9.16
    base, top = .17, H+.544
    n = 13
    tread = (foot-head)/n
    for k in range(n):
        high = base + (top-base)*(k+1)/n
        x = foot - (k+.5)*tread
        box(x,high-.37,28.17,tread+.01,.56,3.22,STONE)
        box(x,high-.045,28.17,tread+.04,.09,3.27,'#ECE2C9')
    for z in (26.49,29.85):
        m.quad((foot,base,z),(head,top-.72,z),(head,top+1.43,z),(foot,2.05,z),WHITE)
        m.beam((foot,2.05,z),(head,top+1.43,z),.15,TRIM,4)
        box(foot,1.08,z,.58,2.14,.33,STONE)
    box(8.33,top-.225,28.17,1.64,.45,3.25,STONE)
    # Low planting and an entrance path connect the return to the square.
    box(19.45,.073,28.13,5.04,.19,4.19,'#DACBB2')
    box(21.57,.08,23.86,3.42,.18,11.73,'#DACBB2')
    box(10.83,.071,16.23,25.01,.15,3.71,'#DDCFB0')
    for i in range(3):
        box(10.94+3.08*i,.76,10.52,3.02,1.47,3.88,'#6E964F')
    for x in (-26.06,-7.67):
        # The paving is raised only .3 above the terrace.
        box(x,2.59,24.31,.21,4.91,.21,RAIL)
        box(x,.48,24.31,.53,.46,.53,RAIL)
        for j in (-1,0,1):
            hi = 5.86-abs(j)
            m.beam((x,4.08,24.31),(x+j*.88,hi,24.31),.095,RAIL,5)
            m.beam((x+j*.88,hi,24.31),(x+j*.88,hi+.73,24.31),
                   .47,'#FFF1C0',7)
    for x in (5, 32):
        box(x, 27.24, -1.65, 6.37, 2.43, 6.74, STONE)
        box(x, 28.62, -1.65, 6.85, .46, 7.12, TILE)


def _ring(m, radius, depth, y, h, color, span=.485, n=16, centre=26, opening=None):
    """Concentric ribbon with a soffit, cap and returns. Curvature in plan."""
    def point(i, r, v):
        a = span*(2*i/n-1)
        return (r*sin(a), v, centre-r*cos(a))
    for i in range(n):
        if opening and opening[0]<=i<opening[1]:continue
        r = radius+depth
        a,b,c,d = [point(k,l,y) for k,l in
                   ((i,radius),(i+1,radius),(i+1,r),(i,r))]
        e,f,g,j = [(x,y+h,z) for x,_,z in (a,b,c,d)]
        m.quad(a,b,f,e,color)
        m.quad(d,j,g,c,color)
        m.quad(e,f,g,j,color)
        m.quad(a,d,c,b,color)
        if i == 0 or (opening and i==opening[1]):
            m.quad(a,e,j,d,color)
        if i == n-1 or (opening and i+1==opening[0]):
            m.quad(b,c,g,f,color)


def _third_wings(m):
    """Short court wing, transverse link and long wing with a rounded rear."""
    box=m.box
    # The semicircular cap is visible from above in the school night view.
    for side,x,front,back,w,bays in [(-1,-26.6,-6.5,-16.3,14.05,2),
                                     (1,25.15,-4.5,-39.8,14.88,7)]:
        mid=(front+back)/2
        length=front-back
        box(x,-6.97,mid,w+.6,14,length+.32,'#ACAA9F')
        box(x,13.31,mid,w,26.62,length,MARBLE)
        for sign in (-1,1):
            if side < 0 and sign < 0:
                # One continuous stone elevation beside the pull-up bars.
                # The former side panes would sit behind the new window bays.
                continue
            with m.at(x+sign*w/2,0,mid,sign*pi/2):
                for k in range(4):
                    for i in range(bays):
                        _window(m,length*((i+.5)/bays-.5),3.36+6.14*k,
                                3.86,3.71,3,i+k)
                    box(0,.54+6.14*k,.13,length,.45,.4,TRIM)
                    box(0,5.54+6.14*k,.155,length,.22,.51,STONE)
                for y in (24.93,26.54):
                    box(0,y,.19,length+.26,.44,.76,WHITE)
        if side<0:
            with m.at(x,0,back,pi):
                for k in (2,3):
                    _window(m,0,3.15+k*6.16,w-2.32,3.31,6,k)
                # Way 527767800 approaches the back wall from the bend.
                # Its threshold and façade, unseen in the front view, are
                # inferred separately from the confirmed door onto the mat.
                _window(m,-2.31,9.31,6.67,3.31,4,1)
                box(4.15,8.85,.056,3.14,4.51,.16,'#425350')
                for u in (3.44,4.86):
                    box(u,8.88,.158,1.33,4.23,.092,'#8A9992')
                    box(u,9.19,.221,1.15,2.95,.054,'#42616B')
                box(4.15,11.27,.39,3.63,.24,.92,TRIM)
        # Grey roof deck, short seams and stone curb.
        box(x,26.94,mid,w+.92,.63,length+.14,WHITE)
        box(x,27.33,mid,w-.31,.23,length-.05,'#849091')
        for j in range(1,bays):
            box(x,27.48,front-length*j/bays,w-.31,.055,.139,'#9AA7A6')
        for sign in (-1,1):
            box(x+sign*w*.49,27.61,mid,.51,.76,length+.37,TRIM)
        if side>0:
            # The day panorama resolves a segmented dark rectangle at the
            # rear. Do not infer the equipment type from this view.
            for i in range(6):
                for j in range(3):
                    box(x+(j-1)*4.18,27.55,back+2.5+i*4.71,3.94,.15,4.46,
                        ('#687778','#707D7F')[(i+j)%2])
        with m.at(x+side*(w/2+.24),0,mid,side*pi/2):
            box(0,-6.63,-.22,length,13.36,.48,'#BFB7A6')
            for j in range(1,9):
                _panel(m,0,-1.5*j,.046,length,.097,'#A49986')
            for j in range(bays):
                u=length*((j+.5)/bays-.5)
                box(u,-6.57,.18,.47,13.31,.58,'#D4CEBD')
            box(0,-.1,.16,length+.12,.39,.74,TRIM)
    with m.at(25.15,0,-39.8):
        _ring(m,.08,7.39,-13.6,40.15,MARBLE,pi/2,16,0)
        for k in range(4):
            y=6.14*k
            _ring(m,7.48,.105,y+1.47,3.78,'#64828B',pi/2,16,0)
            _ring(m,7.48,.24,y+.33,.43,WHITE,pi/2,16,0)
            for j in range(-8,9):
                t=j*pi/16
                with m.at(7.59*sin(t),y,-7.59*cos(t),-t):
                    box(0,3.32,0,.38 if j%2==0 else .094,3.87,.26,TRIM)
        _ring(m,.04,7.86,26.52,.82,WHITE,pi/2,16,0)
        _ring(m,.04,7.21,27.31,.18,'#849091',pi/2,16,0)
        _ring(m,7.18,.49,27.4,.57,TRIM,pi/2,16,0)
    # Straight rear link keeps the centre of the building set back.
    box(-.4,-6.91,-18.58,38.08,13.9,10.46,'#BFB7A6')
    box(-.4,12.45,-18.58,38.08,24.94,10.46,MARBLE)
    with m.at(-.4,0,-23.81,pi):
        for k in range(4):
            for j in range(-3,4):
                _window(m,j*5.25,3.35+6.09*k,4.23,3.54,3,j+k)
            box(0,.55+6.09*k,.19,38.02,.67,.48,TRIM)
    box(-.4,25.14,-18.72,38.57,.49,10.64,'#A3AAA5')
    box(-.4,25.64,-23.93,38.63,.75,.38,WHITE)


def _second_floor(m):
    """Extend the lowest arc to a straight balcony, sharing the slab vertices."""
    y=5.7*1.17
    edge=5.0
    def arc(i):
        a=.485*(i/8-1)
        return (21.42*sin(a)*1.82, y, (26-21.42*cos(a))*1.31-7.67)
    def below(p):
        return (p[0],y-.45*1.17,p[2])
    # The passage opens across the middle twelve bays. The two outer pairs
    # receive short solid returns where the original radial balustrade ends.
    for i in range(2,14):
        a,b=arc(i),arc(i+1)
        c,d=(b[0],y,edge),(a[0],y,edge)
        m.quad(a,d,c,b,'#DED6C7')
        m.quad(*map(below,(a,b,c,d)),STONE)
        m.quad(d,below(d),below(c),c,TRIM)
        if i in (2,13):
            l,r=(a,d) if i==2 else (c,b)
            m.quad(l,below(l),below(r),r,TRIM)
    half=arc(14)[0]
    for side in (-1,1):
        # Two extra posts under the leading beam, aligned to the inner piers.
        x=side*21.98*sin(.226)*1.82
        m.box(x,3.08,3.95,1.02,6.16,1.08,STONE)
        m.box(x,5.96,3.95,1.44,.45,1.47,TRIM)
        m.box(x,.28,3.95,1.27,.48,1.32,'#9C9D95')
    m.box(0,6.01,4.0,2*half,.34,.92,SHADE)
    # Stone parapet and slender inset top rail, with unbroken end returns.
    def trim(length):
        m.box(0,y+.45,0,length,.90,.39,MARBLE)
        m.box(0,y+.91,0,length+.035,.13,.48,WHITE)
        m.box(0,y-.32,0,length,.14,.46,SHADE)
        m.box(0,y+1.34,0,length,.10,.11,RAIL)
        n=round(length/2.33)
        for j in range(n+1):
            m.box((length-.16)*(j/n-.5),y+1.12,0,.085,.48,.085,RAIL)
    with m.at(0,0,edge-.14):
        trim(2*half+.16)
    for side in (-1,1):
        back=arc(14)[2]-.13
        with m.at(side*(half-.12),0,(edge+back-.33)/2,pi/2):
            trim(edge-back-.33)


def _globe(m, x, y, z, r, color):
    for j in range(5):
        a,b=pi*(j/5-.5),pi*((j+1)/5-.5)
        m.beam((x,y+r*sin(a),z),(x,y+r*sin(b),z),
               r*cos(a),color,8,r*cos(b))


def _sail_pool(m):
    """Keep the old map centre. The curvature is fitted to two school photos."""
    # The visible light coping is bullnosed. The rear return and minor radius
    # are estimates. Local .075 is the paving, .34 indicates the blue lining.
    n=64
    def p(i,r,y):
        angle=2*pi*i/n
        return 4.68*r*cos(angle),y,4.23*r*sin(angle)
    profile=[(1.05,.076),(1.05,.106),(.991,.106),(.991,.35),
             (1,.44),(.993,.521),(.97,.5775),(.936,.5775),
             (.914,.53),(.901,.433),(.898,.341),(.886,.341),(.886,.16)]
    colors=('#AAA490','#D3CCBA','#999485','#BFB9AE','#D6CEBD',
            '#E4DECF','#EEE8D9','#DAD4C8','#A49E97','#A49F90','#78C0CC','#2D88AC')
    for i in range(n):
        m.tri((0,.34,0),p(i,.889,.34),p(i+1,.889,.34),'#398FB3')
        for j,((r,y),(R,Y)) in enumerate(zip(profile,profile[1:])):
            def face(u,v,col):
                m.quad(p(u,r,y),p(v,r,y),p(v,R,Y),p(u,R,Y),col)
            if i%4==0 and 2<=j<=9:
                face(i,i+.062,'#887F78')
                face(i+.062,i+1,colors[j])
            else:
                face(i,i+1,colors[j])
        if i%7 in (0,1,2,5):
            r=.72+.024*(i//7%3)
            m.quad(p(i,r,.352),p(i+.86,r,.352),p(i+.88,r+.012,.352),
                   p(i,r+.012,.352),'#84CDD9')
    # A blue mosaic floor visible in the side view. Clip each line to the wet edge.
    for a,b,along in ((4.13,3.73,True),(3.73,4.13,False)):
        for i in range(1,int(b/.19)+1):
            t=i*.19
            length=2*a*(1-(t/b)**2)**.5
            for v in (-t,t):
                if along:
                    m.quad((-length/2,.344,v),(length/2,.344,v),
                           (length/2,.344,v+.014),(-length/2,.344,v+.014),'#63B0C5')
                else:
                    m.quad((v,.346,-length/2),(v,.346,length/2),
                           (v+.014,.346,length/2),(v+.014,.346,-length/2),'#62AAC7')
    for y,w,d,h,col in ((.52,3.92,2.86,.82,'#8A4940'),(.99,4.03,2.97,.14,'#AD6A59'),
                        (1.12,3.46,2.47,.13,'#DDD7C5')):
        m.box(0,y,0,w,h,d,col)

    # A shorter inner fin, a tall swept blade and a folded silver ribbon.
    for side in (-1,1):
        def blade(t,u,v):
            half=.37-.33*t
            height=8.24 if side>0 else 5.96
            x=side*(.48+.48*sin(t*pi))-(.27 if side<0 else .82)*t*t
            return x+half*u,1.18+height*t,(.53-.45*t)*v
        for j in range(12):
            for k,col in enumerate(('#D7D0BD','#A5947B','#FAF2DE','#B5B3A4')):
                corners=((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))
                (u,v),(U,V)=corners[k:k+2]
                m.quad(blade(j/12,u,v),blade(j/12,U,V),blade((j+1)/12,U,V),
                       blade((j+1)/12,u,v),col)
    for i in range(36):
        def ribbon(j,r,dy):
            t=j*pi/18
            return (2.68*r*sin(t)-.39,4.04-1.32*sin(t)-.59*cos(t)+dy,1.42*r*cos(t))
        for r,R,y,Y,col in ((1,.93,.21,.21,'#FFF3D9'),(1,1,-.17,.21,'#E3DFCD'),
                            (.93,.93,.21,-.17,'#C2BAA6'),(.93,1,-.17,-.17,'#B8B2A2')):
            m.quad(ribbon(i,r,y),ribbon(i+1,r,y),ribbon(i+1,R,Y),ribbon(i,R,Y),col)
    for x,y,z,r in ((.35,8.84,0,.35),(-3.04,5.9,.24,.275)):
        _globe(m,x,y,z,r,'#EAB251')
        anchor=(-.19,8.67,0) if x>0 else (-3.04,5.42,0)
        m.beam((x,y,z),anchor,.056,'#BFA05D',5)


def _court_lamp(m):
    iron='#4C6261'
    m.beam((0,.07,0),(0,.6,0),.28,iron,8,.18)
    m.beam((0,.6,0),(0,4.36,0),.132,iron,8,.095)
    for j in range(4):
        with m.at(ang=j*pi/2):
            m.beam((0,3.34,0),(.64,3.7,0),.09,iron,5)
            m.beam((.64,3.7,0),(.99,3.57,0),.089,iron,5)
            m.beam((.99,3.57,0),(.99,3.4,0),.069,iron,5,.15)
            _globe(m,.99,3.08,0,.359,'#FFE8AA')
    _globe(m,0,4.61,0,.426,'#FFF2CA')



def _third(m, letters):
    """Set the courtyard axis at x=352, with the sail in the inner court."""
    box = m.box
    box(-.5,-7.12,-1.83,67.22,14.14,27.93,'#B2A995')
    box(-.5,-.08,-1.83,67.41,.31,27.88,'#D5CEC1')
    _third_wings(m)
    for s in (-1,1):
        box(s*21.73,-6.59,12.62,23.87,13.24,3.12,'#BCB2A3')
        box(s*21.73,-.08,12.62,23.87,.31,3.12,'#D5CEC1')
        with m.at(s*9.89,0,0),m.scaled(2.28,1,1),m.at(-s*10,0,0):
            # Low outer balustrades and coursed retaining stone break up the
            # otherwise blank edge of the platform at the head of the stair.
            box(s*15.13,-.16,14.17,10.43,.44,.69,TRIM)
            for k in range(11):
                _panel(m,s*15.11,-1.18-k,14.22,10.03,.091,'#9D9787')
                for j in range(3):
                    _panel(m,s*(11.64+k%2*1.24+2.82*j),-.69-k,14.23,
                           .069,.91,'#9D9787')
            if s<0:
                box(s*15.11,-11.92,14.63,9.55,1.89,1.72,'#648852')
                box(s*15.11,-13.08,14.63,9.97,.83,2.05,STONE)
            for k in range(5):
                box(s*(10.31+2.4*k),.88,14.27,.11,1.93,.11,RAIL)
            for y in (.72,1.27,1.8):
                box(s*15.1,y,14.27,9.77,.105,.105,RAIL)
            # Globes on the upper promenade in the school festival photographs.
            with m.at(16.54*s,0,13.69):
                box(0,2.06,0,.16,4.13,.16,RAIL)
                for j in (-1,0,1):
                    y=4.98-.68*abs(j)
                    m.beam((0,3.67,0),(.79*j,y,0),.085,RAIL,5)
                    m.beam((.79*j,y-.04,0),(.79*j,y+.57,0),.34,'#FFF4CA',7)
    # On the school panorama the upper arc rises above a tall columned
    # lobby. Recess the glazing behind the line of columns, at street level.
    with m.at(0,0,-7.67),m.scaled(1.82,1.17,1.31):
        # An open ground arcade. Recessed window wall sits behind three floors.
        _ring(m, 27.6, 6.71, .1, 5.22, '#84908C')
        for j in range(-3,4):
            t=j*.111
            with m.at(sin(t)*27.52,0,26-cos(t)*27.52,-t):
                _window(m,0,2.53,2.78,4.86,2,j,
                        glass=('#34555C','#39565B','#2F4F5B'))
                box(0,4.7,.13,2.93,.21,.32,STONE)
                box(0,.22,.06,3.01,.38,.38,'#A39380')
        _ring(m, 24.57, 9.71, 5.32, 15.62, MARBLE)
        for i in range(-4, 5):
            t = i*.113
            with m.at(sin(t)*21.98, 0, 26-cos(t)*21.98, -t):
                if i % 2 == 0:
                    box(0, 2.76, 0, .74, 5.52, .97, STONE)
                box(0, 12.97, 0, .4, 15.45, .52, MARBLE)
            for k in range(3):
                with m.at(sin(t)*24.49, 5.39+5.17*k, 26-cos(t)*24.49, -t):
                    _window(m, 0, 2.65, 2.58, 3.42, 2, i+k)
                    if (i+k)%4==0:
                        box(0, 1.78, .37, 1.23, .76, .62, '#BCC5C3')
                        _panel(m, 0, 1.78, .7, .74, .52, '#909E9A')
        for k in range(4):
            y = 5.25+5.17*k
            _ring(m, 21.42, 3.89, y, .45, MARBLE)
            ends=(2,14) if k==0 else None
            _ring(m, 21.32, .39, y+.47, 1.16, '#DFDCD5', opening=ends)
            _ring(m, 21.21, .55, y+1.63, .15, WHITE, opening=ends)
            _ring(m, 21.18, .61, y+.09, .17, SHADE, opening=ends)
        _ring(m, 21.38, 13.03, 21.24, .23, SLATE)
        _ring(m, 34.21, .37, 21.29, .89, STONE)
    _second_floor(m)
    with m.at(0,0,9.33):
        _sail_pool(m)
    for side in (-1,1):
        with m.at(side*8.73,0,13.12):
            _court_lamp(m)
    for s in (-1,1):
        # A blank central panel with a toothed ashlar border, using real
        # raised stones in the silhouette and small reveals in the frieze.
        with m.at(-26.6 if s<0 else 25.15,0,12.0 if s<0 else 14.0), m.scaled(1.43 if s<0 else 1.52,1.17,1):
            box(0,11.41,-9.33,9.79,22.82,18.66,MARBLE)
            # The May 2026 court view shows two broad glazed bays between
            # narrow lights below the blank gable. The tree hides part of the
            # far wing, so repeat the near wing's spacing there.
            box(0,13.615,.15,7.52,15.83,.44,'#E7E4DD')
            box(0,5.73,.22,10.54,.19,1.31,WHITE)
            box(0,5.55,.19,10.28,.17,.97,SHADE)
            if s < 0 and letters:
                letters('第三教学楼',3.06,4.29,.24,.49,'#463F39',1.07)
            box(0,.39,.045,9.82,.66,.25,'#C4BDB1')
            for sign in (-1,1):
                for j in range(5):
                    box(sign*4.29,.61+j,.025,1.23,.94,.26,STONE)
                for j in range(5,21):
                    box(sign*4.29,.61+j, .27, 1.23, .94, .66, STONE)
                x=sign*1.29
                _window(m,x,2.13,1.77,2.76,3,sign,frame='#484B4A',
                        glass=('#716767','#736F6B','#5E6262'))
                for jamb in (-1,1):
                    box(x+jamb*.945,2.13,.053,.14,2.82,.24,'#ABA9A1')
                box(x,3.57,.048,2.03,.13,.28,'#A8A69F')
                box(x,.78,.045,2.03,.13,.31,TRIM)
                _window(m,sign*2.91,2.13,.51,2.76,1,glass=('#535D5D',))
                box(sign*3.39,2.98,.041,.29,4.95,.27,TRIM)
            for y in (19.36,21.54,22.99):
                box(0,y,-9.35,10.53,.46,19.71,WHITE)
                box(0,y-.31,.45,10.63,.13,.67,SHADE)
            box(0,23.31,-9.3,10.67,.28,19.97,'#9DA6A4')
            for i in range(-5,6):
                _panel(m,.81*i,22.26,.14,.36,.45,'#66797C')
            with m.at(s*4.895,0,-9.33,s*pi/2):
                if s>0:
                    # Tall dark slots on the water-side stair core, visible
                    # through the gap between the two lower volumes.
                    for j in range(4):
                        x=-2.58+1.73*j
                        _panel(m,x,11.32,.056,1.22,19.77,'#31484B')
                        for k in range(4):
                            _panel(m,x,3.96+4.9*k,.097,1.04,4.62,
                                   ('#66898E','#79989B')[(j+k)%2])
                            for h in (-1.12,1.13):
                                _panel(m,x,3.96+4.9*k+h,.132,1.11,.092,RAIL)
                    for j in (-6.25,6.25):
                        for k in range(4):
                            _window(m,j,2.82+5.23*k,3.37,3.36,2,k)
            with m.at(-s*4.895,0,-9.33,-s*pi/2):
                for k in range(4):
                    for j in (-1,0,1):
                        _window(m,j*5.72,2.91+5.22*k,4.22,3.07,3,j-k)
                    box(0,k*5.22+.6,.14,18.74,.34,.33,TRIM)
                for j in range(4):
                    box((j-1.5)*5.72,10.44,.28,.36,20.88,.37,WHITE)
    # Side flight from the upper landing towards the back of Zhonghe Hall.
    # The mapped pedestrian branch is OSM way 527767731. Rise is estimated.
    for side in (-1,1):
        with m.at(-34.11 if side<0 else 33.11,0,3.91,side*pi/2):
            box(0,-6.61,-.35,17.56,13.22,.79,'#B7AF9E')
            for i in range(9):
                _panel(m,0,-.79-i*1.45,.074,17.41,.085,'#9F988A')
                for j in range(-2,3):
                    _panel(m,3.58*j+(i%2)*1.26,-1.48-i*1.45,.081,.07,1.31,'#9F988A')
            box(0,-.12,.1,17.66,.37,.73,STONE)

def _stair_knot(m):
    """Red diamond markers above the hedge. Small lettering is unresolved."""
    red = '#BD3031'
    m.box(0,.65,-.05,.085,1.4,.08,'#86352A')
    for x in (-.115,.115):
        m.box(x,.72,0,.108,.62,.036,red)
    ring = [(0,.8),(.57,1.37),(0,1.94),(-.57,1.37)]
    for i,(x,y) in enumerate(ring):
        u,v=ring[i-1]
        m.quad((u,v,-.02),(x,y,-.02),(x,y,.048),(u,v,.048),'#8C272B')
    m.quad(*[(x,y,.048) for x,y in ring],red)
    m.quad(*[(x,y,-.02) for x,y in reversed(ring)],red)
    m.quad((0,.965,.06),(.405,1.37,.06),(0,1.775,.06),(-.405,1.37,.06),'#F6CB69')


def _trimmed_ball(m, x, y, z, size, color):
    # Horizontal sections, slightly flattened at the crown and base.
    k=(.31,.86,1,.83,.32)
    for j in range(4):
        m.beam((x,y+size*(j-2)*.445,z),(x,y+size*(j-1)*.445,z),
               k[j]*size,color,9,r2=k[j+1]*size)


def _stair_border(m, side, sign, run, base, top, crest):
    """Gently pitched hedge with a granite return, seen from the court."""
    # The lower left bed is squeezed between the flag relief and the rail.
    narrow=not crest and sign<0
    scale=.27 if narrow else 1.
    x=side+(.271 if narrow else .535)*sign
    def section(f):
        z=-run*f
        h=base+(top-base)*f
        return [(x+d*sign*scale,h+dy,z) for d,dy in
                [(-.494,.08),(-.46,.44),(-.32,.56),(.34,.56),(.49,.44),(.49,.08)]]
    for j in range(12):
        a,b=section(j/12),section((j+1)/12)
        for u,colour in enumerate(('#557138','#739142','#809D4A','#608135','#54713C')):
            if u==2 and j%3==1:
                colour='#7A9644'
            m.quad(a[u],a[u+1],b[u+1],b[u],colour)
        for k in (0,-1):
            m.quad(a[k],b[k],(b[k][0],21.82,b[k][2]),(a[k][0],21.82,a[k][2]),'#B2A995')
    for f in (0.,1.):
        face=section(f)
        m.quad(face[0],face[1],face[4],face[5],'#53733D')
        m.quad(face[1],face[2],face[3],face[4],'#6D8D43')
        m.quad(face[0],face[5],(face[5][0],21.82,face[5][2]),
               (face[0][0],21.82,face[0][2]),'#B2A995')
    if not narrow:
        offsets=(.064,.315,.565,.815) if crest else (.135,.44,.755)
        for j,f in enumerate(offsets):
            h=base+(top-base)*f
            _trimmed_ball(m,x+.052*sign,h+.84,-run*f,.58 if j==1 else .55,
                          ('#446637','#50783B','#54773A','#50783B')[j])
    if crest:
        for i in (1,3,5,7):
            t=(i+.5)/8
            with m.at(side+.72*sign,base+(top-base)*t+.39,-run*t,-sign*.17):
                _stair_knot(m)
    elif not narrow:
        for j in range(4):
            u=x+sign*((j%2-.5)*.449)
            z=.27+(j//2)*.476
            m.beam((u,base,z),(u,base+.37,z),.145,'#904C36',7,r2=.218)
            _trimmed_ball(m,u,base+.47,z,.234,'#355D36')
            for i in range(3):
                _trimmed_ball(m,u+.12*cos(i*2.1),base+.63,z+.126*sin(i*2.1),
                              .117,('#D33733','#BC2733','#EE4532')[i])


def _east_corner(m, upper):
    """Garden beside the turning stair between the sail court and the hall."""
    # The silver twin lamp stands clear of both flights. Its arms are not
    # the four spherical lamps on the edge of the pool.
    x,z=360.69,150.86
    m.beam((x,upper,z),(x,upper+.47,z),.203,'#7F8780',8,r2=.165)
    m.beam((x,upper+.42,z),(x,upper+5.4,z),.086,'#CACECB',8,r2=.066)
    for sign in (-1,1):
        v=x+sign*.91
        m.beam((x,upper+5.09,z),(v,upper+5.68,z),.063,'#B1BAB8')
        m.beam((v,upper+5.68,z),(v+.25*sign,upper+5.68,z),.117,'#BDC4C4')
        m.box(v+.125*sign,upper+5.595,z,.301,.062,.177,'#FFF0AC')
    # The two stone walls frame a planted bank, stepped back at the
    # bottom so the approach to the side door stays open.
    rows=[(359.44,362.26,151.92,35.28,35.16),
          (359.44,364.05,154.84,33.26,32.08),
          (359.44,365.29,159.10,30.48,27.78),
          (359.44,365.37,163.35,28.29,22.26),
          (359.44,364.84,165.5,22.23,22.12)]
    prev=None
    for x0,x1,z,h0,h1 in rows:
        row=[(x0,h0,z),(x1,h1,z),(x1,21.73,z),(x0,21.73,z)]
        if prev:
            for k in (0,1,3):
                j=(k+1)%4
                m.quad(prev[k],prev[j],row[j],row[k],
                       ('#789953','#AAA089','#9B9584','#AAA089')[k])
        else:
            m.quad(*row,'#AAA089')
        prev=row
    m.quad(*prev,'#AAA089')
    for j in range(6):
        z=152.43+j*1.74
        _trimmed_ball(m,360.12,35.20-j*1.12,z,.67,('#44773B','#507842')[j%2])


def _forecourt(m, letters=None):
    """Upper walk, flag stair and two side branches, in plan coordinates.

    Old ways 527044139–143 and 527767731 locate the landings. Rise, number
    of risers and rail details remain inferred. Keep the sail at z=135.
    """
    box=m.box
    import relief
    upper,lower=relief.THIRD_BASE+.075,22.41
    def seat(x0,x1,z0,z1,y,foot=21.85):
        box((x0+x1)/2,(y+foot-.18)/2,(z0+z1)/2,x1-x0,y-foot-.18,z1-z0,'#B2AA9A')
        box((x0+x1)/2,y-.09,(z0+z1)/2,x1-x0,.18,z1-z0,'#E0D6C4')
    def rail(a,b):
        for h in (.42,.76,1.08,1.42):
            m.beam((a[0],upper+h,a[1]),(b[0],upper+h,b[1]),.08,RAIL,5)
        n=max(1,round((abs(a[0]-b[0])+abs(a[1]-b[1]))/2.4))
        for i in range(n+1):
            f=i/n
            box(a[0]*(1-f)+b[0]*f,upper+.73,a[1]*(1-f)+b[1]*f,.12,1.49,.12,RAIL)

    def flight(foot,head,width,n,base,top,angle=0,green=False):
        # +z looks down the flight. Set every riser from the common datum.
        x,z=foot
        run=((head[0]-x)**2+(head[1]-z)**2)**.5
        rise=(top-base)/n
        with m.at(x,0,z,angle):
            for i in range(n):
                h=base+(i+1)*rise
                dz=-(i+.5)*run/n
                box(0,(h+21.8-.094)/2,dz,width,h-21.8-.094,run/n+.012,'#BBAF9C')
                box(0,h-.047,dz,width+.035,.094,run/n+.015,
                    ('#E4D7BF','#D7C9B4')[i%2])
                box(0,h-.012,dz+.48*run/n,width,.031,.092,'#F1E7D2')
            for s in (-1,1):
                side=s*(width*.5+.09)
                for h,r,col in ((-.12,.27,STONE),(.87,.064,RAIL),(1.49,.086,RAIL)):
                    m.beam((side,base+.65*rise+h,0),(side,top+h,-run),r,col,5)
                posts=max(3,round(run/2.5))
                for i in range(posts+1):
                    f=i/posts
                    box(side,base+.83+(top-base)*f,-run*f,.12,1.64,.12,RAIL)
                if green:
                    _stair_border(m,side,s,run,base,top,top==upper)
    # Main landing extends past the gables. The former upper shoulder
    # coincided with the facade and omitted the entire cross walk.
    seat(342,362.25,138.1,151.97,upper)
    _east_corner(m,upper)
    seat(315.56,342,140.18,148.5,upper)
    rail((315.7,148.33),(342.12,148.33))
    rail((342.12,148.33),(342.12,151.8))
    rail((342.12,151.8),(346.45,151.8))
    rail((358.65,151.8),(362.12,151.8))
    rail((362.12,151.8),(362.12,149.32))
    rail((362.12,145.56),(362.12,140.52))
    rail((315.7,140.34),(328.19,140.34))
    # An intermediate landing divides the two groups of broad, pale treads.
    mid=(upper+lower)*.5
    seat(346.45,358.65,174.95,177.55,lower)
    flight((352.55,175),(352.55,164.44),11.75,23,lower,mid,green=True)
    seat(346.675,358.425,162.53,164.44,mid)
    for side in (-1,1):
        box(352.55+side*6.50,(mid+21.82)/2,163.485,.988,mid-21.82,1.91,'#B2A995')
        box(352.55+side*6.50,mid+.274,163.485,.984,.55,1.91,'#72904B')
        for dy in (.87,1.49):
            box(352.55+side*5.965,mid+dy,163.485,.13,.129,1.94,RAIL)
    flight((352.55,162.53),(352.55,151.97),11.75,22,mid,upper,green=True)
    flight((381.52,147.45),(362.25,147.45),3.74,30,22.40,upper,pi/2)
    # The hill stair lands on the cross walk, never on the bars terrace.
    # Follow the two legs of ways 527044142 and 527044143. The cross walk
    # meets the front of the third block flush, with a turn for the court.
    m.group('01 - Terrain')
    crest=relief.THIRD_CREST
    approach=[(294.2,121.17,crest),(298.15,125.03,crest),(298.15,126.32,crest)]
    relief.lane(m,approach,3.42,'#BFB7A5',base=21.8,side=.84,curb=False)
    # A short rest on the way down is distinct from the junction below.
    rest=(upper+crest)/2
    flight((298.15,140.18),(298.15,134.04),3.24,12,upper,rest)
    seat(296.53,299.77,132.43,134.04,rest)
    flight((298.15,132.43),(298.15,126.31),3.24,12,rest,crest)
    for x in (296.44,299.86):
        for h,r in ((.87,.064),(1.49,.086)):
            m.beam((x,rest+h,132.43),(x,rest+h,134.04),r,RAIL,5)
    seat(296.44,315.56,140.18,143.59,upper)
    rail((296.44,140.18),(296.44,143.5))
    rail((296.44,143.5),(315.55,143.5))
    rail((299.86,140.26),(315.71,140.26))
    # The angle of the main lane leaves the stair entrance clear.
    for sign in (-1,1):
        x=298.15+sign*1.71
        corner=125.03-sign*.72
        tail=(296.62+sign*1.2,123.535-sign*1.22)
        points=[(x,126.31),(x,corner),tail]
        for p,q in zip(points,points[1:]):
            for h,r in ((.87,.064),(1.49,.086)):
                m.beam((p[0],crest+h,p[1]),(q[0],crest+h,q[1]),r,RAIL,5)
            n=max(1,round(((p[0]-q[0])**2+(p[1]-q[1])**2)**.5/2.45))
            for i in range(1,n+1):
                box(p[0]+(q[0]-p[0])*i/n,crest+.69,p[1]+(q[1]-p[1])*i/n,
                    .12,1.65,.12,RAIL)
    # Narrow shadow courses on the retaining wall along the level return.
    for i in range(6):
        box(305.95,30.17+i*.89,143.605,18.98,.047,.055,'#A09989')
    # A short flat return between silver rails appears in the April
    # 2026 festival gallery, at the end of the painted court wall.
    pause=(29.59+upper)/2
    flight((302.23,145.35),(308.04,145.35),3.24,9,29.59,pause,-pi/2)
    seat(308.04,309.75,143.73,146.97,pause)
    for z in (143.64,147.06):
        for h,r in ((.87,.064),(1.49,.086)):
            m.beam((308.04,pause+h,z),(309.75,pause+h,z),r,RAIL,5)
    flight((309.75,145.35),(315.56,145.35),3.24,9,pause,upper,-pi/2)
    seat(299.5,302.23,143.69,148.31,29.59)
    # Wrap around the toe into the open court. The inside corner
    # clears the final handrail and has no intervening fence.
    seat(302.23,315.56,147.23,150.43,29.54,29.03)
    seat(301.04,302.23,148.31,149.59,29.54,29.03)
    seat(315.56,342,148.50,150.43,29.54,29.03)
    m.group('11 - Third teaching block')
    for a,b in [(316.9,327.1),(332,340.9)]:
        box((a+b)/2,upper+.15,140.91,b-a,.31,.82,'#C3B8A5')
        box((a+b)/2,upper+.52,140.91,b-a-.19,.52,.71,'#67904F')
    _court_wall(m, letters)
    for i in range(14):
        box(315.84+1.98*i,32.34,148.56,.054,5.64,.07,'#A49B8C')
    for j in range(6):
        box(328.77,30.04+j*.9,148.56,26.42,.046,.08,'#9F968B')


def _paint(m, letters, text, y, z, size, color, spacing):
    """Merge adjacent scan strips on long strokes before scaling to the wall."""
    if not letters:
        return
    strips,ends=[],{}
    def key(a,b):
        return round(a[1],5),round(a[0],2),round(b[0],2)
    def collect(a,b,c,d,_):
        strip=ends.pop(key(a,b),None)
        if strip:
            p,q,r,s=strip
            t=(a[1]-p[1])/(d[1]-p[1])
            if max(abs(p[0]+t*(d[0]-p[0])-s[0]),
                   abs(q[0]+t*(c[0]-q[0])-r[0])) < .008:
                strip[2:]=c,d
                ends[key(d,c)]=strip
                return
        strip=[a,b,c,d]
        strips.append(strip)
        ends[key(d,c)]=strip
    letters(text,0,0,0,1,color,step=spacing,emit=collect)
    for strip in strips:
        m.quad(*[(x*size,y+v*size,z) for x,v,_ in strip],color)


def _court_wall(m, letters=None):
    # Seen from the courts in both school galleries. Only the lasting
    # inscriptions belong here, not the changing slogans on the building.
    # https://mp.weixin.qq.com/s/bZ3r8hjYoD-xw9dqpO-sZg (June 2025)
    # https://mp.weixin.qq.com/s/ZbXhWfmxjHr13SdWnaKzBw (May 2026)
    with m.at(328.78,30.11,148.68):
        m.box(0,2.16,0,25.84,4.35,.11,'#EAE7D6')
        def face(points,z,c):
            m.quad(*[(x,y,z) for x,y in points],c)
        # Original painted silhouettes and stepped colour blocks frame the
        # lettering. All strokes lie in the wall plane, facing the court (+Z).
        face([(-12.88,0),(12.88,0),(12.25,4.25),(-11.85,4.25)],.07,'#6ABDC4')
        face([(-10.1,0),(11.2,0),(7.7,4.25),(-8.1,4.25)],.081,'#AFE1DB')
        face([(-6.2,.26),(4.91,.26),(6.2,4.05),(-4.91,4.05)],.09,'#54B6C1')
        for sign in (-1,1):
            for i,c in enumerate(('#DE5742','#F18C42','#3EA78C')):
                x=sign*(4.73+.81*i)
                h=(.23+i*.42) if sign>0 else (3.73-i*.42)
                face([(x-1.28,h),(x+1.56,h),(x+1.71,h+.36),(x-1.13,h+.36)],.10,c)
        def dot(x,y,r,z,color):
            for i in range(12):
                a,b=i*pi/6,(i+1)*pi/6
                m.tri((x,y,z),(x+r*cos(a),y+r*sin(a),z),(x+r*cos(b),y+r*sin(b),z),color)
        for sign,c in ((-1,'#235E86'),(1,'#FFCB50')):
            with m.at(sign*10.76,.33,.12):
                dot(.16,2.79,.245,0,c)
                for i,(a,b,r) in enumerate((
                    ((-.23,1.15),(.16,2.42),.22),((.09,2.22),(-.65,2.53),.107),
                    ((-.65,2.53),(-1,3.22),.095),((.09,2.22),(.72,2.54),.107),
                    ((.72,2.54),(1.21,3.39 if sign>0 else 2.13),.092),
                    ((-.23,1.2),(.58,.91),.151),((.58,.91),(1.13,.18),.105),
                    ((-.23,1.2),(-.81,.52),.136),((-.81,.52),(-1.49,.86),.102))):
                    dx,dy=b[0]-a[0],b[1]-a[1]
                    k=r/(dx*dx+dy*dy)**.5
                    face([(x+dy*k*s,y-dx*k*s) for (x,y),s in
                          ((a,1),(b,1),(b,-1),(a,-1))],.002*i,c)
        dot(8.23,3.43,.42,.125,'#268993')
        dot(8.12,3.55,.15,.138,'#CEEAE4')
        for sign in (-1,1):
            face([(8,1.61),(8+sign*.8,1.89),(8+sign*.8,2.49),(8,2.21)],.127,
                 '#416EAC' if sign<0 else '#FDF4DA')
        _paint(m,letters,'一起向未来',2.15,.14,1.69,'#FFD047',1.12)
        # Red fascia on the existing guardrail, outside the walking surface.
        m.box(0,5.96,-.12,23.87,1.24,.14,'#BC3542')
        _paint(m,letters,'富强民主文明和谐自由平等公正法治爱国敬业诚信友善',
               5.96,-.031,.747,'#FFFAE9',1.235)


def _dining(m):
    """Long roadside block and a rounded neighbouring volume. Uses inferred."""
    box = m.box
    with m.at(430,18,144,.793),m.scaled(1.045,1,1.26):
        box(0,.49,0,59.51,11.05,14.48,'#B2B4A6')
        box(0,12.45,0,59.53,13.23,14.51,STONE)
        for k in range(4):
            y = 4.74*k
            for side in (-1,1):
                with m.at(0,y,7.255*side,pi if side<0 else 0):
                    for i in range(-5,6):
                        _window(m,5.19*i,2.51,4.74,2.9,4,i+k)
                    box(0,.5,.1,59.69,.66,.44,WHITE)
                    if side==1:
                        # Continuous spandrel courses are most legible on
                        # the long facade in the school panorama.
                        box(0,4.13,.16,58.95,.28,.47,'#E5C1AC')
                        box(0,3.84,.23,58.96,.12,.56,TRIM)
                        for j in range(-5,6,2):
                            box(j*5.19-2.595,2.45,.24,.48,4.83,.55,ROSE)
                        if k==3:
                            for j in range(-5,6):
                                box(5.19*j,4.52,.15,4.9,.44,.34,ROSE)
                                if j%2==0:
                                    box(5.19*j,1,.45,1.47,.89,.92,STONE)
                                    _panel(m,5.19*j,1,.94,1.08,.62,'#829297')
        # Water-side end. A projecting white stair enclosure and inset
        # peach panels interrupt the gable, with narrow horizontal lights.
        with m.at(29.81,0,0,pi/2):
            box(0,10.3,.27,14.68,21.68,.76,TRIM)
            box(-4.89,10.46,1.22,4.74,23.27,1.76,WHITE)
            box(3.38,10.17,.75,.39,19.56,.51,WHITE)
            for k in range(4):
                with m.at(-4.9,4.71*k+2.08,2.12):
                    _window(m,0,0,2.97,1.11,3,k)
                if k<3:
                    with m.at(.26,k*4.71+2.55,.7):
                        _panel(m,0,-.73,.14,4.81,3.05,ROSE)
                        _window(m,0,1.37,4.94,1.02,5,k)
                else:
                    with m.at(.42,17.72,.69):
                        _window(m,0,0,2.42,2.41,2,k)
                with m.at(5.24,k*4.71+3.12,.69):
                    _window(m,0,0,2.38,2.36,2,k)
            box(-4.89,22.11,1.22,4.97,.32,2.07,WHITE)
            for j in range(4):
                box(-2+j*3.05,21.83,.58,.11,1.47,.13,RAIL)
            for y in (21.55,22.49):
                box(2.55,y,.58,9.28,.11,.12,RAIL)
        for x in (-26.03,25.95):
            box(x,10.33,7.51,1.41,20.71,1.53,WHITE)
        box(0,19.52,0,60.05,.94,15.53,TRIM)
        box(0,20.06,0,58.74,.28,14.27,'#999F9A')
        # The pink top edge runs above open slots, not an opaque roof box.
        for j in range(-4,5):
            x=5.5*j
            m.beam((x,20.13,5.96),(x,23.55,3.12),.22,ROSE,4)
            box(x,21.79,3.09,.52,3.57,.57,WHITE)
        box(0,21.58,-2.23,44.52,3.02,7.92,'#D8BDAA')
        box(0,23.27,-1.34,44.65,.44,9.49,TRIM)
        for x in (-22.18,22.18):
            box(x,23.65,-1.34,.24,.52,9.46,TRIM)
        for z in (-5.97,3.29):
            box(0,23.65,z,44.52,.52,.23,TRIM)
        for k in range(-3,4):
            box(k*6.29,23.517,-1.34,.127,.071,9.14,'#BDB8A9')
        box(0,23.38,3.23,44.66,.67,.71,ROSE)
    # A second, independent hall runs across the slope on the opposite
    # diagonal. The rounded bays at the road end are a visual inference.
    with m.at(411,22,89,-.805),m.at(.05,0,-6.46),m.scaled(1.394,1,1.53):
        box(-6,-9.37,0,34.36,18.91,18.14,'#B3AD9C')
        box(-6,9.42,0,34.24,18.87,18.04,STONE)
        for side in (-1,1):
            with m.at(-6,0,9.02*side,pi if side<0 else 0):
                for k in range(4):
                    y=k*4.71
                    for j in range(-3,4):
                        _window(m,j*4.8,y+2.49,4.12,3.02,3,k+j)
                    box(0,y+.47,.14,34.58,.71,.48,WHITE)
                for j in range(8):
                    box((j-3.5)*4.8,9.46,.16,.46,18.93,.42,TRIM)
                box(0,19.51,.14,34.67,.72,.42,TRIM)
        with m.at(-23.12,0,0,-pi/2):
            for k in range(4):
                for j in (-1,0,1):
                    _window(m,j*5.53,2.53+4.71*k,4.77,3.16,4,k-j)
        # Stepped corner and vertically grouped openings at the exposed
        # outer end. Keep the rail clear of the near circular return.
        with m.at(11.13,0,-4.72,pi/2):
            box(0,9.52,.04,8.78,19.04,.28,WHITE)
            for k in range(4):
                y=k*4.71
                for j in (-1,1):
                    _window(m,j*2.04,y+2.55,3.4,3.14,3,j+k)
                box(0,y+.59,.21,8.7,.63,.49,TRIM)
                box(0,y+4.24,.26,8.69,.18,.52,SHADE)
            for j in (-1,0,1):
                box(j*4.05,9.47,.18,.35,18.92,.51,TRIM)
        box(-6,19.11,0,34.85,.57,18.91,SHADE)
        box(-6,19.43,0,34.12,.12,17.79,'#ABAAA3')
        box(-12.10,20.36,-.42,6.73,1.98,5.84,STONE)
        box(-12.10,21.47,-.42,7.18,.32,6.15,TRIM)
        for z in (-3.39,2.55):
            box(-12.10,21.75,z,7.14,.28,.18,TRIM)
        for x in (-15.6,-8.6):
            box(x,21.75,-.42,.18,.28,5.88,TRIM)
        for j in (-1,1):
            box(-6,19.75,j*8.83,34.65,.64,.33,TRIM)
            box(-6+j*16.93,19.75,0,.34,.64,17.92,TRIM)
    with m.at(411,22,89,-.805),m.at(19.62,0,12.42),m.scaled(1.04,1,1.15):
        # The mapped lower end turns across the axis of the upper hall.
        box(0,9.41,-10.88,16.12,18.81,3.82,TRIM)
        box(0,-9.4,-10.88,16.07,18.89,3.82,'#A6A190')
        box(0,19.03,-10.88,16.33,.52,3.84,SHADE)
        for side in (-1,1):
            with m.at(side*8.07,0,-10.9,side*pi/2):
                for k in range(4):
                    _window(m,0,2.45+4.71*k,2.95,3.06,2,k)
        # Convex rounded end facing the road. Recessed bands of glazing
        # wrap around it behind several cantilevered half-ring parapets.
        box(0,7.37,-4.46,16.08,23.01,9.12,STONE)
        box(0,-11.42,-4.46,16.11,14.66,9.14,'#A6A190')
        with m.at(0,0,0,pi):
            _ring(m,.04,7.88,-18.75,18.83,'#B6B4A5',pi/2,14,0)
            for k in range(4):
                _ring(m,.04,8.37,4.71*k,.51,TRIM,pi/2,14,0)
                _ring(m,8.02,.31,4.71*k+.51,.96,STONE,pi/2,14,0)
                _ring(m,8,.38,4.71*k+1.45,.13,'#9FA9A6',pi/2,14,0)
                _ring(m,6.15,.29,4.71*k+.49,4.22,'#547079',pi/2,14,0)
                for i in (-5,-2,2,5):
                    t=i*pi/14
                    with m.at(7.69*sin(t),4.71*k+1.58,-7.69*cos(t),-t):
                        box(0,.13,0,.97,.32,.52,'#628550')
            _ring(m,.04,8.37,18.84,.54,WHITE,pi/2,14,0)
            _ring(m,8.02,.24,19.38,.56,SHADE,pi/2,14,0)
            for i in range(-7,8):
                t=i*pi/14
                box(6.62*sin(t),9.7,-6.62*cos(t),.36,19.4,.36,TRIM)
        for side in (-1,1):
            with m.at(side*8.04,0,-4.54,side*pi/2):
                for j in range(4):
                    _window(m,0,2.51+j*4.71,6.77,2.97,4,j)
                    box(0,.95+j*4.71,.18,8.91,.35,.44,TRIM)
        box(0,19.11,-4.46,16.31,.55,9.46,SHADE)


def build(m, block, tree, steps, letters=None):
    m.group('10 - Second teaching block')
    with m.at(179.5, 22, 155, -.009):
        _second(m, letters)
    import guoying
    guoying.build(m,letters)
    m.group('11 - Third teaching block')
    from relief import THIRD_BASE
    with m.at(352, THIRD_BASE, 126):
        _third(m, letters)
    _forecourt(m, letters)
    m.group('24 - Dining halls / waterside')
    _dining(m)
