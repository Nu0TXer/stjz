"""West campus. Roof runs from the 2025 imagery and old footprint rings.

These are exterior studies. The letter names are not displayed. The image
does not resolve the height or use of the smaller rear return. All dimensions
are in the drawing frame. References in docs/西校区与山海.md.
"""
from random import choice

CREAM='#F3EBDD'
PLASTER='#DFD3BE'
GLASS='#42606A'


def tiled(m,w,d,y,rise,tile='#C56042'):
    """Shallow four-sided tile roof with a clay cap and a pale fascia."""
    a,b=w/2+.38,d/2+.32
    t=a-b*.66
    m.box(0,y,0,2*a,.35,2*b,CREAM)
    y+=.18
    for s in (-1,1):
        m.quad((-a,y,s*b),(a,y,s*b),(t,y+rise,0),(-t,y+rise,0),tile)
        m.tri((a*s,y,-b),(a*s,y,b),(s*t,y+rise,0),'#AD533D')
        m.box(0,y,s*b,2*a,.21,.22,'#BC5B3E')
        for k in (-1,1):
            m.beam((a*k,y,s*b),(t*k,y+rise,0),.13,'#D87755',4)
    m.box(0,y+rise,0,2*t+.36,.21,.28,'#DC7854')


def old_wing(m,width,depth,bays,*,entrance=None,return_wing=False,split_roof=False):
    # Keep the same two colour draws per storey as the former generic
    # blocks. Subsequent trees elsewhere on the hill must remain fixed.
    h=5.15
    H=4*h
    m.box(0,H/2,0,width,H,depth,PLASTER)
    m.box(0,.38,0,width+.08,.76,depth+.09,'#B0A894')
    for side in (-1,1):
        z=side*depth/2
        for k in range(4):
            shade=choice(('#3D626A','#486D74','#445E68'))
            y=k*h
            if not (return_wing and side==1):
                # Do not continue a window sill across the lakeside door.
                if entrance is not None and side==1 and k==0:
                    centre=width*((entrance+.5)/bays-.5)
                    edges=width/2+.115
                    for left,right in ((-edges,centre-1.67),(centre+1.67,edges)):
                        m.box((left+right)/2,.22,z+.11,right-left,.38,.65,CREAM)
                else:
                    m.box(0,y+.22,z+side*.11,width+.23,.38,.65,CREAM)
                m.box(0,y+4.59,z+side*.13,width+.13,.16,.41,'#C58B69')
                for j in range(bays):
                    x=width*((j+.5)/bays-.5)
                    door=side==1 and entrance==j and k==0
                    span=width/bays-.86
                    m.box(x,y+(1.97 if door else 2.78),z+side*.06,span,
                          3.74 if door else 2.84,.141,shade)
                    if door:
                        m.box(x,.165,z+.23,3.34,.126,.53,'#DED3BD')
                        for s in (-1,1):
                            m.box(x+s*1.56,1.9,z+.185,.105,3.45,.15,CREAM)
                            m.box(x+s*.18,1.85,z+.22,.054,1.07,.089,'#CAB892')
                        m.box(x,1.85,z+.156,.073,3.32,.07,'#90A5A5')
                        m.box(x,3.54,z+.17,3.1,.12,.14,CREAM)
                    else:
                        m.box(x,y+2.71,z+side*.14,.102,3.04,.085,'#9AACA7')
                m.box(0,y+3.58,z+side*.128,width,.097,.12,'#A1ADA4')
                if side==1 and k:
                    m.box(0,y+1.12,z+.38,width,.72,.26,'#CEB598')
                    m.box(0,y+1.53,z+.38,width,.115,.29,CREAM)
            for s in (-1,1):
                m.box(s*width/2,y+2.72,side*depth*.217,.17,2.83,depth*.214,GLASS)
                if side==1:
                    m.box(s*width/2,y+.18,0,.32,.27,depth+.31,CREAM)
        if not (return_wing and side==1):
            for i in range(bays+1):
                x=(i/bays-.5)*width
                m.box(x,H/2,z,.49,H,.88,CREAM)
    if entrance is not None:
        x=width*((entrance+.5)/bays-.5)
        m.box(x,4.19,depth/2+.94,5.29,.27,2.31,CREAM)
        m.box(x,4.34,depth/2+.97,5.36,.13,2.34,'#B8664A')
    if split_roof:
        # Two red ridges with a pale flat section at the narrow waist.
        m.box(-2.04,H+.07,0,9.22,.48,depth+.61,CREAM)
        m.box(-2.04,H+.36,0,8.88,.15,depth-.25,'#AAA692')
        for x,w in [(-15.7,16.89),(13.6,21.2)]:
            with m.at(x,0,0):
                tiled(m,w,depth+.51,H,1.48)
    else:
        tiled(m,width+.35,depth+.51,H,1.48)


def older_blocks(m):
    # The southern building on the upper terrace (historical I). A smaller
    # L-shaped red roof appears on the hill side in the June imagery.
    with m.at(104,11.72,461.2,.45):
        old_wing(m,35,11.4,8)
        with m.at(7.95,0,-19.65):
            m.box(0,2.46,0,15.43,4.92,9.38,'#DACEB4')
            for x in (-5.2,-1.6,2,5.6):
                m.box(x,2.66,-4.72,2.67,2.49,.14,GLASS)
            for s in (-1,1):
                m.box(7.72*s,2.66,0,.19,2.49,6.1,GLASS)
            tiled(m,15.43,9.38,4.91,1.32,'#CD7151')
        with m.at(3.57,0,-10.69):
            m.box(0,2.34,0,6.41,4.68,9.92,'#CABC9F')
            m.box(-3.21,2.4,0,.17,2.84,7.52,GLASS)
            m.box(0,4.66,0,6.89,.27,10.06,'#B45A43')
    # Lower site. Follow the old J outline towards the lake and retain
    # an uphill return, rather than a second cabin straddling a long roof.
    # Set back the end near the turn from the public footpath.
    with m.at(152,4.34,433,.43):
        with m.at(.15,0,7.86):
            old_wing(m,48.02,11.71,12,entrance=4,split_roof=True)
        with m.at(14,0,-2.04):
            old_wing(m,19.63,8.27,5,return_wing=True)
        # Meet the lane rounding the retaining wall. The red roof and tree
        # strip are visible in the 2025 view, but not the exact paving joints.
        m.box(-.43,.089,14.95,49.29,.253,2.43,'#D3C7AD')
        for x in range(-23,24,2):
            if -8<x<-4:continue
            m.box(x,.216,15.22,.038,.011,1.89,'#BAAD98')
        # A flush crossing slopes gently over the verge to the road crown.
        with m.at(-5.86,0,0):
            m.box(0,.165,15.22,3.03,.117,2.02,'#DDD1BA')
            for a,b,c,d in [(16.21,.223,17.21,.277),(17.21,.277,17.77,.277)]:
                m.quad((-1.51,b,a),(1.51,b,a),(1.51,d,c),(-1.51,d,c),'#DDD1BA')
                for x in (-1.51,1.51):
                    m.quad((x,.04,a),(x,b,a),(x,d,c),(x,.04,c),'#B1A493')
        # Keep the existing trees in the planting strip, clear of the walk.
        for a,b in [(-22.5,-10.93),(-9.11,-7.49),(-4.23,15.56),(17.64,22.5)]:
            m.box((a+b)/2,.172,16.56,b-a,.25,.87,'#ADA68B')
            count=max(1,round((b-a)/1.5))
            for i in range(count):
                m.box(a+(i+.5)*(b-a)/count,.577,16.56,(b-a)/count+.008,
                      .68+.025*(i%3),.73,('#77934C','#809B53','#708D4B')[i%3])
        for x in (-10.02,16.61):
            m.box(x,.176,16.62,1.81,.24,1.06,'#C7BDA6')
            m.box(x,.296,16.62,1.52,.022,.78,'#796849')


def court_walk(way):
    # Join the entry steps to the open end of the upper court. Keep the
    # walk within the masonry line, clear of the projecting short bay.
    way([(72.3,481),(68.76,482.86),(59.1,486.61),(53.54,484.85),
         (51.08,477.71),(45.01,458.95),(43.72,454.96)],2.58,11.897,'#D9CBB3')


def court(m):
    # The lower apron meets the rounded end of court_walk under the canopy.
    # All dimensions here are local to the scaled new wings. Door and paving
    # joints are schematic; the aerial view resolves only the open courtyard.
    m.box(8.91,.176,0,4.18,.29,7.05,'#D8CBB8')
    for z in (-2.37,-1.19,0,1.19,2.37):
        m.box(8.66,.322,z,3.61,.009,.029,'#B9AF9E')
    m.box(10.72,.334,0,.61,.07,5.47,CREAM)
    m.box(10.92,2.39,0,.26,4.11,5.27,'#304C52')
    for z in (-2.63,-1.58,0,1.58,2.63):
        m.box(10.76,2.39,z,.14,4.11,.097,'#B4C0BA')
    for s in (-1,1):
        m.box(10.66,1.98,s*.19,.089,1.19,.061,'#CEBB96')
        for y in (1.46,2.5):
            m.box(10.73,y,s*.19,.16,.065,.056,'#B8ADA0')
        for z in (4.28,5.78):
            m.box(10.92,2.62,z*s,.16,3.14,.12,'#B1B8AE')
    m.box(10.76,3.68,0,.14,.117,5.29,'#B4C0BA')
    m.box(9.81,4.61,0,2.96,.31,6.95,CREAM)
    m.box(9.78,4.82,0,3.06,.12,7.05,'#AF6D5A')
    for z in (-3.2,3.2):
        m.box(8.74,2.41,z,.34,4.35,.34,CREAM)
        m.box(-6,.46,z*1.82,22,.42,1.57,'#C3BBA3')
        m.box(-6,.95,z*1.82,21.64,.68,1.26,'#76934C')
    for i in range(1,6):
        m.box(11.03,5.15*i+.29,0,.59,.3,14.74,CREAM)
        for z in (-5.13,-2.52,0,2.52,5.13):
            m.box(10.92,5.15*i+2.56,z,.23,3.54,.18,CREAM)


def lakeside_return(m):
    """Darker elbow at the lake end of the north arm. K is a hypothesis.
    The roof edge is readable, the floor count and facade rhythm are not.
    """
    box=m.box
    h=4.79
    H=4*h
    stone='#D2C6B2'
    rim='#F1E6CF'
    box(-28.31,.11,-12.82,9.68,.24,19.76,'#C7BFAA')
    box(-19.5,.213,-2.54,3.12,.124,5.6,'#D9CBB3')
    box(-17.82,H/2,-13.04,16.68,H,13.53,stone)
    box(-28.51,H/2,-12.91,7.18,H,17.57,'#DACDB6')
    # The long elevation faces the gap between the two parallel wings.
    for i in range(4):
        y=i*h
        for j in range(4):
            x=-23.47+3.98*j
            if i or j!=1:
                box(x,y+2.26,-6.22,3.45,3.74,.17,'#3A5658')
                box(x+.496,y+2.14,-6.097,.11,3.56,.12,'#93A29B')
                box(x,y+.84,-4.61,3.91,1.08,.26,'#D0B08F')
                box(x,y+1.43,-4.61,4.02,.13,.37,CREAM)
                box(x,y+.23,-4.26,4.02,.25,.19,'#AD7255')
            else:
                # Continue the court surface through the gap in the rail;
                # the previous low facing strip crossed this entrance.
                box(x,.202,-5.17,3.18,.174,2.17,'#DDD3BE')
                box(x,2.21,-6.22,3.45,3.84,.17,'#364F57')
                for dx in (-1.69,0,1.69):
                    box(x+dx,2.21,-6.097,.096,3.84,.12,'#A9ADA1')
                box(x,3.54,-6.095,3.47,.092,.12,'#A9ADA1')
                for dx in (-.186,.186):
                    box(x+dx,1.91,-6.073,.062,1.08,.129,'#CBB797')
            box(x,y+2.63,-19.86,2.81,2.42,.18,GLASS)
            box(x,y+2.62,-19.98,.096,2.42,.11,CREAM)
            box(x,y+.23,-20,4.02,.25,.19,'#AD7255')
        box(-17.33,y+.13,-5.46,16.47,.28,2.4,CREAM)
        box(-17.33,y+4.31,-20.13,16.47,.22,.88,rim)
        for x in (-25.46,-21.48,-17.5,-13.52,-9.54):
            box(x,y+h/2,-4.76,.32,h,.66,rim)
        for z in (-18.45,-14.6,-10.75,-6.9):
            box(-32.12,y+2.58,z,.18,2.64,2.65,GLASS)
            box(-32.26,y+2.58,z,.13,2.67,.12,CREAM)
        box(-32.12,y+.39,-12.91,.49,.28,17.82,CREAM)
        box(-28.55,y+2.53,-4.05,4.8,2.85,.19,GLASS)
        for dx in (-1.17,0,1.17):
            box(-28.55+dx,y+2.53,-3.938,.14,2.86,.14,CREAM)
        box(-28.55,y+4.06,-3.83,5.23,.2,.89,rim)
    # Low parapet around a flat grey roof, with a short offset toward
    # the water. Leave a visible height break against the new pale roof.
    for x,z,w,d,y in [(-17.21,-12.35,16.22,16.44,H),(-28.49,-12.79,7.69,18.21,H+.57)]:
        box(x,y+.24,z,w+.26,.55,d+.36,rim)
        box(x,y+.54,z,w,.115,d,'#93948A')
        for s in (-1,1):
            box(x,y+.835,z+s*d*.5,w+.25,.72,.26,stone)
            box(x,y+1.216,z+s*d*.5,w+.33,.106,.33,CREAM)
            box(x+s*w*.5,y+.835,z,.26,.72,d+.25,stone)
            box(x+s*w*.5,y+1.216,z,.32,.106,d+.3,CREAM)
    box(-19.49,4.34,-4.23,4.17,.205,2.56,rim)
    box(-19.49,4.48,-4.23,4.33,.11,2.63,'#B8785B')
