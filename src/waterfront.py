"""Low crossing at the entrance and the outer edge of the creek.

The crossing is distinct from the high pedestrian bridge by Zhonghe Hall.
Map frame after OpenStreetMap contributors (ODbL 1.0), service ways
575215365/363/364, footways 654677737/748 and buildings 527044130/131.
Span, parapets, outer paths, bank levels and roof details are approximate.
"""
from math import atan2, hypot, pi
from random import Random, random, seed, getstate, setstate
from relief import lane, cross_sections, slope
from trackside import xy, pt, lift, mix, _post_rail

CROSSING=[(324,298,4.584),(332,303.01,4.7),(340.6,308.4,5.14),
          (352.05,316.9,5.23),(363.5,325.4,4.98),(375.9,335.1,3.88)]
TRACK_LINK=[(375.9,335.1,3.88),(379.2,328.1,3.58),(374,316,3.12)]
FAR_WALK=[(366.7,327.9,4.70),(363.5,332,4.56),(357.4,335.8,3.6),(352.7,351.7,3.46),
          (329.4,367.7,3.33),(309.5,389.8,3.25),(304.5,392.7,3.24)]
LOWER=[(375.9,335.1,3.88),(384.7,347.1,3.76),(397.5,351.9,3.73),(407,353,3.7)]


def _crossing(m):
    # Shared end sections span the width of the deck. Under the two central
    # segments there is water and an open soffit, not a filled road embankment.
    prev=None
    for i,(x,y,z,nx,nz) in enumerate(cross_sections(CROSSING)):
        def pt(w,t):
            return x+w*nx,y+t,z+w*nz
        top=.14 if 2<=i<=4 else (.018 if i else -.022)
        row=[pt(-4.36,-.79),pt(-4.36,top),pt(-3.55,top),pt(-3.55,-.025),
             pt(0,0),pt(3.55,-.025),pt(3.55,top),pt(4.36,top),pt(4.36,-.79)]
        if prev:
            for k,color in enumerate(('#A39785','#E0DBC9','#C0B5A3','#A8A59C',
                                      '#A8A59C','#C0B5A3','#E0DBC9','#A39785')):
                m.quad(prev[k],row[k],row[k+1],prev[k+1],color)
            m.quad(prev[0],prev[-1],row[-1],row[0],'#7B7D70')
            def low(v):
                return (v[0],.71,v[2])
            if i in (1,2,5):
                for j in (0,-1):
                    m.quad(prev[j],low(prev[j]),low(row[j]),row[j],'#8E897A')
                if i in (2,5):
                    r=row if i==2 else prev
                    m.quad(r[0],r[-1],low(r[-1]),low(r[0]),'#837C6C')
            else:
                # Short white balustrades on both flanks of the low bridge.
                for j in (1,7):
                    a,b=prev[j],row[j]
                    for h,r in ((.32,.091),(.77,.067),(1.32,.116)):
                        m.beam((a[0],a[1]+h,a[2]),(b[0],b[1]+h,b[2]),r,'#F0EEE3',5)
                    for k in range(8+int(i==4)):
                        u,v,w=[l+(r-l)*k/8 for l,r in zip(a,b)]
                        post=.365 if k%4==0 else .133
                        m.box(u,v+.675,w,post,1.422,post,'#ECEBDD')
                        if k%4==0:
                            m.box(u,v+1.457,w,.455,.15,.455,'#F5F1E3')
        prev=row


def _houses(m,plate,way):
    """Low, pale blocks adapted to the narrow bank. No inferred shop names."""
    white='#EEE6D3'
    def roof(x,z,ang,width,depth,y,n,body,trim):
        with m.at(x,y,z,ang):
            h=n*3.95
            m.box(0,h*.5-.24,0,width,h+.48,depth,body)
            m.box(0,h,-.01,width+.57,.48,depth+.53,white)
            m.box(0,h+.24,0,width+.11,.13,depth+.06,trim)
            for sign in (-1,1):
                for j in range(n):
                    d=sign*(depth*.5+.07)
                    count=max(2,round(width/4.7))
                    for k in range(count):
                        a=width*((k+.5)/count-.5)
                        m.box(a,j*3.95+2.25,d,width*.63/count,1.81,.16,'#527179')
                        m.box(a,j*3.95+2.25,d+sign*.12,.09,1.84,.12,white)
                    m.box(0,j*3.95+.8,d,width+.37,.18,.34,white)
                m.box(sign*(width*.5-.5),h*.51,depth*.5,.31,h,.55,white)
            m.box(-width*.21,h+.89,-depth*.16,width*.27,1.28,depth*.33,'#D3CEBB')
    # The tunnel road keeps its full width. Set back the side of the longer
    # building facing the road; the historical outline predates this model.
    plate([(241,302),(258,283),(266,271),(275,278),(285,298),
           (277,306),(266,304),(258,315)],4.19,1.13,'#C8BCA4','#AA9375')
    roof(273,287.9,-1.017,23.4,10.33,4.19,4,'#E0D9BF','#B4B3A9')
    roof(256.4,300.2,-.712,15.6,13.45,4.19,3,'#DBA465','#C37548')
    with m.at(256.4,4.19,300.2,-.712):
        for j in range(3):
            m.box(0,j*3.95+.51,7.07,15.8,.29,1.75,'#F7E9CB')
            m.box(0,j*3.95+1.01,7.85,15.78,.79,.16,'#84A2A0')
        for u in (-7.71,0,7.71):
            m.box(u,6,7.77,.38,11.93,.38,'#E2AC67')
    way([(266.4,310.4),(276.4,304),(267.3,294.6),(263.5,287.4)],2.3,4.25)
    # Roofs observed opposite the entrance. Their subdivision and use are unknown.
    for j,(x,z,l,w) in enumerate([(311,376.2,9.1,6),(319,367.6,10.9,6.1),
                                  (328.6,359,11.25,6.15),(338.9,350.9,12.6,7.23),
                                  (347.7,341.9,10.4,7.48)]):
        roof(x,z,.76,l,w,2.73,1,'#E2DED3',('#D5CEBA','#CCD4CD','#D6D2C3')[j%3])
        # The tower view shows white decks with two small pitched roofs
        # projecting beyond the waterline, on the park side of the bridge.
        if j in (1,3):
            with m.at(x,2.73,z,.76):
                depth=-w*.5-1.98
                width=l*.83
                m.box(0,.02,depth,width,.39,4.39,'#E9E2D6')
                for a in (-.44*width,.44*width):
                    m.box(a,-.84,depth-1.72,.39,1.97,.43,'#878D82')
                    for b in (-1.49,1.49):
                        m.box(a,2.32,depth+b,.26,4.49,.26,white)
                    m.box(a,1.12,depth,.09,.098,4.05,'#715348')
                for k in (-1,1):
                    m.quad((-width/2-.21,4.56,depth+2.25*k),
                           (width/2+.21,4.56,depth+2.25*k),
                           (width/2-.68,5.56,depth),(-width/2+.68,5.56,depth),'#C18C73')
                    m.tri((k*(width/2+.21),4.56,depth+2.25),
                          (k*(width/2+.21),4.56,depth-2.25),
                          (k*(width/2-.68),5.56,depth),'#A77662')
                    m.box(0,4.56,depth+k*2.25,width+.56,.15,.19,white)
                m.box(0,5.56,depth,width-1.05,.17,.22,'#D9B39E')
                _post_rail(m,(-width*.49,.21,depth-2),(width*.49,.21,depth-2),
                           '#73594E',1,(.39,.99),.053,True)
        if j>=3:
            with m.at(x,6.94,z,.76):
                for k in (-1,1):
                    m.box(0,.25,k*w*.5,l,.51,.16,white)
                    m.box(k*l*.5,.25,0,.16,.51,w,white)
                _post_rail(m,(-l*.48,.46,-w*.5),(l*.48,.46,-w*.5),'#656762',
                           1.7,(.29,.68),.04,True)



def _forecourt(m,tree):
    """The outside square and scenic-area arch, across from the school gate.

    From the 2025-12 aerial at 04:23–04:28. The ornamental gate belongs
    to the surrounding park. Do not put the school's inscription on it.
    """
    # The public path passes through the high central opening. The low
    # hardscape meets both the bridge landing and the track-side fence.
    for k,(u,y0,y1) in enumerate([(699,3.45,3.14),(710,3.73,3.19),
             (728,3.69,3.25),(756,3.64,3.22),(779,3.49,3.18),(793,3.20,3.11)]):
        row=[pt(31,u,2.41),pt(31,u,y0),pt(51,u,y0),
             pt(85,u,y1),pt(91,u,y1-.05),pt(91,u,2.21)]
        if k:
            for j,c in enumerate(('#A79F8F','#C8BFA8','#D2C4A1','#B9B68B','#939369')):
                m.quad(last[j],last[j+1],row[j+1],row[j],c)
        if k in (0,5):
            for j in range(1,4):
                a,b=row[j],row[j+1]
                m.quad(a,b,lift(b,-1.6),lift(a,-1.6),'#A69F87')
        last=row
    # A modest three-bay stone gate. The tiered caps are recognisable
    # from the air, but the carved characters cannot be read at this scale.
    with m.at(*pt(39.5,721.5,3.72),pi/4):
        stone,trim,gray='#DCD8CA','#F4EDD5','#606561'
        for side in (-1,1):
            for w,h in ((4.69,12.95),(10.31,10.08)):
                a=side*w
                m.box(a,h/2-.4,0,1.08,h+.8,1.14,stone)
                for offset in (-.77,.77):
                    m.box(a,.59,offset,1.08,1.49,1.17,'#ABA893')
                    m.box(a,1.49,offset,1.07,.65,.71,'#C1BCA9')
                for y,width in ((.28,1.65),(h-.49,1.42),(h,1.19),(h+.36,.75)):
                    m.box(a,y,0,width,.35,width,trim)
        for x,w,h in ((0,9.5,11.35),(-7.48,5.5,8.67),(7.48,5.5,8.67)):
            m.box(x,h-2.60,0,w,.49,.89,stone)
            m.box(x,h-1.36,0,w,1.84,.73,'#D2CCB7')
            m.box(x,h-.33,0,w+.54,.36,1.42,trim)
            m.box(x,h+.83,0,w+.12,.22,.22,gray)
            for s in (-1,1):
                m.box(x,h-1.29,s*.397,w*.65,1.09,.09,'#B2B0A6')
                m.box(x,h-1.29,s*.449,w*.59,.85,.052,stone)
                m.quad((x-w/2-.36,h,s*1.31),(x+w/2+.36,h,s*1.31),
                       (x+w/2,h+.8,0),(x-w/2,h+.8,0),gray)
                m.box(x,h-.04,s*1.31,w+.76,.18,.21,'#777871')
                m.box(x+s*(w/2+.08),h+.97,0,.32,.35,.31,gray)
    # Raised tree surround at the water's edge.
    with m.at(*pt(71,679.54,3.15),pi/4):
        m.box(0,.13,0,4.39,.38,3.91,'#B5AA91')
        m.box(0,.33,0,4.49,.124,4.02,'#E9DCC5')
        m.box(0,.405,0,3.84,.078,3.41,'#84964B')
    # Short wall between the lowered outside water and the bridge apron.
    _post_rail(m,pt(41,685,3.16),pt(54,685,3.16),'#535F55',2.41,(.55,1.26),.071,True)
    # Low booth on the opposite bank and a broad tree outside the hard edge.
    with m.at(*pt(49.8,648.4,3.21),pi/4):
        m.box(0,-.86,0,6.24,2.27,5.35,'#ACA58F')
        m.box(0,1.41,0,5.7,3.24,3.82,'#EBE4CF')
        m.box(0,3.15,0,7.08,.33,5.21,'#DEDCD3')
        m.box(0,2.01,1.941,4.64,1.68,.103,'#48706A')
        for x in (-1.7,0,1.7):
            m.box(x,2.01,2.007,.11,1.72,.11,'#FFF0D8')
        m.box(0,1.19,2.2,5.12,.11,.57,'#DFD3B6')
    m.group('13 - Green terraces')
    x,z=xy(71,679.54)
    tree(x,3.15,z,17.82)
    m.group('01 - Terrain')


def _divider(m):
    """Separate the two sheets of water at the outside edge of the low bridge."""
    a,b=(337.18,2.31,313.02),(360.08,2.31,330.02)
    # Masonry return below the bridge and two fine conduits on its outer side.
    for off,top in ((0,0),(.43,-.31)):
        def point(p,h,d=0):
            return (p[0]-.596*(off+d),p[1]+top+h,p[2]+.803*(off+d))
        m.quad(point(a,0),point(b,0),point(b,0,.43),point(a,0,.43),'#ABA592')
        m.quad(point(a,0,.43),point(b,0,.43),point(b,-1.41,.43),
               point(a,-1.41,.43),'#827C69')
    for i in range(2):
        m.beam(lift(a,1.19+.33*i),lift(b,1.19+.33*i),.108,'#7A8988',6)
    for i in range(1,7):
        x,y,z=mix(a,b,i/7)
        m.box(x,y+1.21,z,.17,.97,.19,'#989685')
        m.beam((x,y+.75,z),(x+.917,y+2.38,z-1.24),.089,'#6D7C78',5)


def build(m,tree,blob,plate,way):
    state=getstate()
    seed(575215363)
    rng=Random(574)
    m.group('01 - Terrain')
    plate([(337.18,313.02),(341,309.1),(346,307),(350.8,304.8),(357.09,293.09),
           (369.8,305.8),(371.1,313.8),(360.9,323),(360.08,330.02)],
          1.974,.33,'#397C70','#809381')
    random()
    # Tie the plate to both bridgeheads. The long edges are shared with
    # the water polygon, with no exposed slice of the lower terrain.
    plate([(337.18,313.02),(341,309.1),(346,307),(350.8,304.8),
           (357.09,293.09),(353.5,287.5),(335.2,293.2),(332,301)],
          3.16,1.26,'#9DA97C','#938F77',shade_edges=0)
    plate([(369.8,305.8),(371.1,313.8),(360.9,323),(360.08,330.02),
           (363,334),(379,315),(379.2,308.1)],
          3.07,1.27,'#CBBF9E','#8E8F7D',shade_edges=0)
    # The two bridge abutments meet stone aprons at different elevations.
    plate([(324,297),(330,295),(347,306),(340.9,314.8),(330,311)],
          4.46,.94,'#BCB292','#999681')
    plate([(286,391),(313.2,365.9),(350.9,332),(360.9,323),(377,309),
           (390,321),(418,343),(427,369),(407,381),(387,369),(344,373),
           (319,404),(292,415)],2.73,-2.35,'#85A462','#928A74')
    slope(m,[(292,415,2.74),(319,404,2.74),(344,373,2.74),
             (387,369,2.74),(407,381,2.74),(427,369,2.74)],
            [(299,429,-1.32),(329,420,-1.32),(357,391,-1.32),
             (381,390,-1.32),(404,397,-1.32),(439,378,-1.32)])
    _crossing(m)
    _divider(m)
    lane(m,TRACK_LINK,3.82,'#D2C7AC',base=1.37,curb=False)
    lane(m,FAR_WALK,3.35,'#D7CBB2',base=1.29,curb=False)
    lane(m,LOWER,4.09,'#BDB8A9',base=1.78,curb=False)
    _houses(m,plate,way)
    _forecourt(m,tree)
    m.group('13 - Green terraces')
    for x,z in [(301,389),(310,396),(319,384),(328,375),(341,364),
                (354,357),(361,343),(366,340),(372,351),(380,359),
                (395,311),(400,312),(410,326),(395,378),(400,381)]:
        tree(x,2.68,z,rng.uniform(10,16))
    for j in range(18):
        x,z=294+3.25*j,385-j*2.94
        blob(x,3.08,z,2.3,rng.uniform(.82,2.42),1.83,
             rng.choice(['#688F55','#6B964B','#4C804D']),5)
    for x,z in ((297,401),(309,403),(319,399),(329,390),(345,379)):
        blob(x,3.44,z,6.31,6.53,6.63,'#63904C',7)
    setstate(state)
