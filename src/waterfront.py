"""Low crossing at the entrance and the outer edge of the creek.

The crossing is distinct from the high pedestrian bridge by Zhonghe Hall.
Map frame after OpenStreetMap contributors (ODbL 1.0), service ways
575215365/363/364, footways 654677737/748 and buildings 527044130/131.
Span, parapets, outer paths, bank levels and roof details are approximate.
"""
from math import atan2, hypot
from random import Random, seed, getstate, setstate
from relief import lane, cross_sections, slope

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
        roof(x,z,.76,l,w,2.73,1,'#DBD4C4',('#BEBBAA','#BBCBC8','#D6D2C3')[j%3])


def build(m,tree,blob,plate,way):
    state=getstate()
    seed(575215363)
    rng=Random(574)
    m.group('01 - Terrain')
    plate([(338.6,314),(346,307),(350.8,304.8),(356,292),(374,281),
           (392,281),(371.1,313.8),(360.9,323),(350.9,332),(341,338)],
          1.974,.33,'#418B84','#809381')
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
    lane(m,TRACK_LINK,3.82,'#D2C7AC',base=1.37,curb=False)
    lane(m,FAR_WALK,3.35,'#D7CBB2',base=1.29,curb=False)
    lane(m,LOWER,4.09,'#BDB8A9',base=1.78,curb=False)
    _houses(m,plate,way)
    m.group('13 - Green terraces')
    for x,z in [(301,389),(310,396),(319,384),(328,375),(341,364),
                (354,357),(361,343),(366,340),(372,351),(380,359),
                (385,333),(392,341),(405,344),(393,362),(413,359)]:
        tree(x,2.68,z,rng.uniform(10,16))
    for j in range(18):
        x,z=294+3.25*j,385-j*2.94
        blob(x,3.08,z,2.3,rng.uniform(.82,2.42),1.83,
             rng.choice(['#688F55','#6B964B','#4C804D']),5)
    for x,z in ((297,401),(309,403),(319,399),(329,390),(345,379)):
        blob(x,3.44,z,6.31,6.53,6.63,'#63904C',7)
    setstate(state)
