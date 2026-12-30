"""Memorial gardens on the walk from the library to Zhonghe Hall.

Front is local +z. Small faceted studies of the two static stone works.
See docs/两座纪念园.md for the references and site constraints.
"""
from math import pi, sin, cos

STONE = '#F2EDE2'
LIGHT = '#FFF9EE'
FOLD = '#DDD8CA'
RIM = '#968F80'
GOLD = '#FFE29A'
WOOD = '#98583D'


def _loft(m, sections, color=STONE, n=12, rough=0):
    """Horizontal sections of an irregular block or carved surface, y up."""
    def ring(y, x, z, rx, rz):
        def pt(i):
            a = i*2*pi/n
            scale = 1 + rough*sin(i*4.3 + y*2.1)
            return (x+rx*sin(a)*scale, y, z+rz*cos(a)*scale)
        return [pt(i) for i in range(n)]
    rings = [ring(*section) for section in sections]
    for j,(a,b) in enumerate(zip(rings,rings[1:])):
        for i in range(n):
            col = color if isinstance(color,str) else color[(j*3+i) % len(color)]
            m.quad(a[i-1],a[i],b[i],b[i-1],col)
    for r in (rings[0],rings[-1]):
        for i in range(2,n):
            m.tri(r[0],r[i-1],r[i],color if isinstance(color,str) else color[0])


def _slab(m, y, w, d, h, W, D, color):
    def ring(y,w,d):
        return [(u*w/2,y,v*d/2) for u,v in ((-1,1),(1,1),(1,-1),(-1,-1))]
    a,b = ring(y,w,d),ring(y+h,W,D)
    m.quad(*a,color)
    m.quad(*b,color)
    for i in range(4):
        m.quad(a[i-1],a[i],b[i],b[i-1],color)


def _head(m, scholar):
    # Jaw, cheekbones, brow and temples. The reader inclines his head.
    with m.at(0,0,.024 if scholar else 0):
        _loft(m,[(0,0,.116,.088,.106),(.057,0,.084,.162,.158),
                 (.17,0,.022,.206,.212),(.244,0,.008,.229,.231),
                 (.312,0,-.003,.227,.22),(.365,0,-.009,.232,.246),
                 (.494,0,-.039,.225,.252),(.562,0,-.04,.191,.22),
                 (.626,0,-.042,.105,.14),(.639,0,-.035,.04,.057)],STONE,16)
        _loft(m,[(.307,0,-.132,.219,.16),(.444,0,-.085,.243,.232),
                 (.536,0,-.055,.229,.242 if scholar else .224),
                 (.612,-.017,-.054,.165,.194),(.651,-.015,-.046,.081,.117),
                 (.658,0,-.049,.034,.052)],FOLD,16)
        _loft(m,[(.191,0,.225,.032,.023),(.218,0,.25,.048,.042),
                 (.242,0,.248,.034,.055),(.349,0,.223,.023,.021)],LIGHT,8)
        m.beam((-.064,.137,.237),(0,.129,.249),.01,RIM,5)
        m.beam((0,.129,.249),(.064,.137,.237),.01,RIM,5)
        m.beam((-.041,.113,.241),(.041,.113,.241),.012,LIGHT,6)
        for s in (-1,1):
            _loft(m,[(.18,s*.22,0,.018,.024),(.245,s*.229,0,.038,.046),
                     (.309,s*.228,-.012,.039,.043),(.334,s*.223,-.013,.018,.02)],FOLD,7)
            m.beam((s*.046,.355,.236),(s*.16,.362,.171),.016,FOLD,5,.011)
            m.beam((s*.06,.299,.212),(s*.136,.297,.175),.009,RIM,5)
            def lens(i):
                a = i*pi/6
                return (s*(.111+.092*cos(a)),.3+.062*sin(a),.245-.027*cos(a))
            for i in range(12):
                m.beam(lens(i),lens(i+1),.009,RIM,4)
            m.beam(lens(0),(s*.239,.307,-.027),.009,RIM,4)
        m.beam((-.028,.316,.27),(.028,.316,.27),.009,RIM,4)


def _rao(m, letters):
    # A low bevelled granite plinth. The inscription follows the sloped face.
    m.box(0,.077,0,6.6,.17,3.78,'#818188')
    _slab(m,.16,6.52,3.72,.88,6.18,3.32,'#9C9DA1')
    m.box(0,1.078,0,6.23,.09,3.37,'#C0BFBD')
    def engrave(a,b,c,d,col):
        def pt(x,y,z):return x,y,1.871-(y-.16)*.2/.88
        m.quad(*(pt(*p) for p in (a,b,c,d)),col)
    letters('国学大师饶宗颐校友',0,.616,0,.393,GOLD,1.09,emit=engrave)
    # The left edge dissolves into steps, the back rises behind the reader.
    _loft(m,[(1.115,.02,0,2.65,1.38),(1.67,.07,-.06,2.61,1.29),
             (2.17,.41,-.2,2.11,1.12),(2.71,.77,-.54,1.51,.84),
             (3.19,.92,-.73,.83,.57),(3.46,.61,-.77,.46,.32)],
          ['#D4CFC4','#CAC2B5','#DDD9CC','#D6D1C4'],14,.107)
    for j in range(5):
        x,y,z = -1.96+j*.193,1.63+.157*j,-.035-j*.089
        m.box(x,y,z,1.04,.28,1.07,FOLD)
        m.box(x,y+.135,z,1.095,.04,1.12,STONE)
    with m.at(-.18,0,.09,-.57):
        _loft(m,[(2.27,0,.01,.67,.56),(2.83,0,0,.595,.425),
                 (3.22,0,.033,.603,.396),(3.54,0,.07,.672,.364),
                 (3.69,0,.085,.57,.321),(3.825,0,.084,.28,.226)],STONE)
        m.beam((0,3.65,.102),(0,4.022,.139),.216,FOLD,10,.168)
        for s in (-1,1):
            m.quad((0,3.19,.458),(s*.428,3.642,.363),
                   (s*.224,3.801,.237),(s*.155,3.619,.399),FOLD)
            m.tri((s*.209,3.798,.275),(s*.264,3.563,.445),(0,3.632,.447),LIGHT)
            m.beam((s*.565,3.518,.085),(s*.698,2.892,.381),.217,FOLD,9,.187)
            m.beam((s*.698,2.89,.356),(s*.485,3.11,1.01),.192,STONE,9,.136)
            m.beam((s*.49,3.101,.98),(s*.376,3.196,1.212),.112,LIGHT,8,.078)
        with m.at(0,3.83,.157,-.06),m.scaled(1.19,1.17,1.19):
            _head(m,True)
        # One leg crosses the other, a shoe resting on unfinished stone.
        for s,foot,knee in ((-1,(-.595,1.677,1.53),(-.255,2.62,1.04)),
                            (1,(.128,2.003,1.826),(-.069,2.837,1.196))):
            m.beam((s*.33,2.43,0),knee,.328,STONE,9,.222)
            m.beam(knee,foot,.241,STONE,9,.151)
            x,y,z=foot
            m.beam((x,y,z-.07),(x,y-.041,z+.414),.168,FOLD,8,.132)
            m.beam((x,y-.117,z-.079),(x,y-.13,z+.442),.081,'#B3A99C',6,.079)
            # Rising open pages, a shallow spine and a thicker cover.
            for j,col in enumerate(('#BCB3A2',LIGHT,STONE)):
                h=3.068+j*.025
                w=.595-.039*j
                m.quad((0,h,.72),(s*w,h+.108,.76),
                       (s*w,h+.363,1.31),(0,h+.211,1.37),col)
            m.beam((s*.45,3.168,1.176),(s*.403,3.319,1.231),.078,STONE,6,.057)


def _cai(m, letters):
    m.box(0,.06,0,2.49,.14,1.97,'#AC8279')
    _slab(m,.124,2.405,1.889,1.258,2.264,1.73,'#E3BFB4')
    m.box(0,1.448,0,2.32,.138,1.814,'#F1D0BF')
    m.box(0,2.013,0,2.078,1.058,1.64,'#B5968B')
    m.box(0,2.057,.827,1.814,.983,.051,'#3F3836')
    for s in (-1,1):
        m.box(s*.845,2.057,.857,.016,.897,.011,GOLD)
        m.box(0,2.057+s*.435,.857,1.705,.016,.011,GOLD)
    letters('蔡翘校友简介',0,2.307,.86,.179,GOLD)
    for i in range(5):
        m.box(0,2.139-i*.099,.857,1.46 if i!=4 else .936,.02,.013,'#BC9E69')
    m.box(0,2.585,0,2.37,.147,1.92,'#D5A395')
    m.box(0,2.682,0,2.34,.061,1.861,'#F8DCC9')
    _loft(m,[(2.7,0,0,.964,.465),(3.017,0,0,.931,.459),
             (3.184,0,-.03,.776,.423),(3.331,0,-.022,.39,.329),
             (3.376,0,-.036,.294,.296)],LIGHT,16)
    m.beam((0,3.277,0),(0,3.724,0),.294,FOLD,12,.231)
    m.box(0,2.965,.457,.062,.47,.028,FOLD)
    for i in range(3):
        m.beam((0,2.798+i*.161,.47),(0,2.798+i*.161,.51),.028,STONE,7)
    for s in (-1,1):
        m.quad((s*.016,3.409,.328),(s*.292,3.435,.129),
               (s*.347,3.247,.341),(s*.032,3.166,.425),FOLD)
        m.beam((s*.44,3.039,.408),(s*.794,3.022,.253),.026,STONE,5)
    with m.at(0,3.452,.018,.129),m.scaled(1.41,1.34,1.41):
        _head(m,False)


def _marker(m,letters,rao):
    # Flat lettering face, chipped corners and a rising stone cap.
    pts = [(-2.16,-.13),(-2.01,.77),(-1.7,1.095),(-.55,1.188),(.61,1.32),
           (1.88,1.408),(2.07,1.032),(2.23,-.13)]
    colors = (['#B1AE9F','#939887','#B3A893','#C3BDAA'] if rao else
              ['#74716B','#595D61','#858079','#838584'])
    front = [(x*.934,.094+.819*y,.528) for x,y in pts]
    mid = [(x,y,.071) for x,y in pts]
    back = [(x*.925,y*.869,-.588) for x,y in pts]
    for i in range(len(pts)):
        m.tri((.025,.55,.528),front[i-1],front[i],colors[0])
        m.tri((.025,.55,-.588),back[i-1],back[i],colors[1])
        m.quad(front[i-1],front[i],mid[i],mid[i-1],colors[2+i%2])
        m.quad(mid[i-1],mid[i],back[i],back[i-1],colors[i%4])
    letters('饒園' if rao else '翘苑',0,.582,.548,.844,GOLD,1.88)


def _tablet(m,letters,scroll):
    m.box(0,.081,0,3,.207,2.14,'#444340')
    m.box(0,.194,0,2.76,.056,1.91,'#85683E' if scroll else '#232828')
    for side in (-1,1):
        x = side*1.33
        if scroll:
            m.beam((x,.232,-1.01),(x,.232,1.01),.079,'#473923',8)
        else:
            m.box(x,.234,0,.018,.02,1.84,GOLD)
            m.box(0,.234,side*.912,2.66,.02,.018,GOLD)
    def face(a,b,c,d,col):
        m.quad(*[(x,.239,-y) for x,y,z in (a,b,c,d)],col)
    letters('教被東南' if scroll else '饒園記',0,.587,0,.3,GOLD,emit=face)
    for i in range(-7,8):
        m.box(i*.157,.228,-.198,.027,.018,1.109 if i!=-7 else .732,'#C9AB73')


def _screen(m):
    # A true through-opening. Each quadrant meets one corner of the screen.
    def pt(i,edge,z):
        a=i*pi/24
        u,v=sin(a),cos(a)
        r = 2.49/max(abs(u),abs(v)) if edge else 1.722
        return r*u,2.54+v*r,z
    for i in range(48):
        for z in (0,-.332):
            m.quad(pt(i,0,z),pt(i,1,z),pt(i+1,1,z),pt(i+1,0,z),WOOD)
        for edge in (0,1):
            m.quad(pt(i,edge,0),pt(i+1,edge,0),pt(i+1,edge,-.332),
                   pt(i,edge,-.332),'#673C24')
    for s in (-1,1):
        m.box(2.52*s,2.54,-.166,.109,5.08,.422,'#613926')
        m.box(0,2.54+2.49*s,-.166,5.08,.11,.422,'#79432A')
    for i in range(-8,9):
        y=i*.273
        off=max(0,1.73**2-y*y)**.5
        for s in (-1,1):
            m.box(s*(off+2.48)*.5,2.54+y,.004,2.48-off,.015,.009,'#7B482F')


def _booth(m,letters):
    charcoal='#343D42'
    m.box(0,1.938,0,2.54,3.88,2.305,charcoal)
    m.box(0,1.978,1.164,1.932,3.438,.053,'#4E6365')
    m.box(.376,1.956,1.203,.073,3.477,.073,charcoal)
    m.box(.196,1.86,1.267,.057,.452,.076,'#CDB990')
    m.box(0,3.946,0,2.937,.183,2.741,charcoal)
    m.box(0,4.061,0,3.138,.068,2.873,'#585654')
    m.box(1.279,1.924,0,.044,3.334,1.993,'#84979B')
    for i in range(5):
        m.box(1.306,1.017+.375*i,0,.032,.114,1.351,'#CEDCCF')
    m.box(.826,2.606,1.203,.567,1.867,.062,'#F1E9D6')
    for j,c in enumerate('朗读亭'):
        letters(c,.826,3.093-.51*j,1.244,.401,'#704630')


def _lamp(m):
    metal='#849598'
    m.beam((0,-.23,0),(0,4.91,0),.159,metal,10,.086)
    m.beam((0,-.15,0),(0,.844,0),.259,'#3B555C',9,.189)
    for x,z in ((0,0),(0,1),(0,-1),(-1,0),(1,0)):
        h = 5.265 if not (x or z) else 4.372
        if x or z:
            p=(.51*x,3.506,.51*z)
            m.beam((0,3.75,0),p,.051,metal,6)
            m.beam(p,(x,3.75,z),.051,metal,6)
        m.beam((x,h-.689,z),(x,h-.328,z),.097,metal,7,.183)
        _loft(m,[(h+.411*sin(a*pi/6),x,z,.364*cos(a*pi/6),.364*cos(a*pi/6))
                 for a in (-2.8,-2,-1,0,1,2,2.8)],'#FFF3C5',10)


def _deck(m,letters,tree,palm):
    # Looking from the hall, the booth is on the left. The road meets
    # the full front of the deck, only the little back stage is raised.
    m.box(383,24.118,222.95,23.2,.618,7.1,'#75432F')
    for j in range(22):
        m.box(383,24.456,219.582+.32*j,23.2,.095,.302,
              ('#AD7150','#AF7853','#B97F5F','#A96F52')[j%4])
    for x in (371.71,377,382.4,388,394.22):
        m.box(x,17.36,226,.542,13,.547,'#887C69')
        m.box(x,20.36,222.51,.542,7,.547,'#887C69')
    m.box(383,23.548,225.993,23.2,.557,.672,'#685347')
    with m.at(375.02,24.5,223.293,pi):
        _cai(m,letters)
        with m.at(0,0,-1.698):
            _screen(m)
    with m.at(392.367,24.5,223.703,pi-.165):
        _booth(m,letters)
    for i in range(3):
        m.box(386.38,24.608+i*.223,224.786+i*.338,6.83,.235,3.35-i*.676,
              ['#966242','#AD7C58','#BB8864'][i])
    m.box(386.38,25.637,226.237,6.82,.94,.314,WOOD)
    for a,b in ((371.51,382.94),(389.82,394.47)):
        for j in range(3):
            m.box((a+b)/2,24.79+j*.419,226.254,b-a,.248,.174,WOOD)
        for x in (a,(a+b)*.5,b):
            m.box(x,25.157,226.248,.16,1.35,.25,'#6C4533')
    for x in (371.505,394.475):
        for j in range(3):
            m.box(x,24.79+j*.419,223.448,.163,.248,5.66,WOOD)
        for z in (220.67,223.492):
            m.box(x,25.142,z,.166,1.292,.245,'#6C4533')
    m.box(380.58,24.655,225.076,3.212,.384,2.26,'#7E513D')
    m.box(380.58,24.851,225.076,2.944,.066,2.034,'#69793D')
    tree(380.58,24.84,225.078,11.658)
    # Grass beside the deck rises with the hall road. Trim the uphill face
    # to the existing curb and return the downhill edge into the wooded bank.
    top=[(362.11,23.168,219.53),(366.041,23.575,219.53),
         (371.408,24.315,219.6),(371.408,24.21,226.38),
         (367.43,23.488,225.73),(362.11,22.19,224.238)]
    foot=[(x,18.401 if i<3 else 16.6,z) for i,(x,_,z) in enumerate(top)]
    for i,p in enumerate(top):
        m.tri((367.236,23.889,221.707),top[i-1],p,'#99B85F' if i%2 else '#93B158')
        m.quad(foot[i-1],foot[i],p,top[i-1],'#857E66')
    with m.at(367.389,23.846,220.736,pi):
        _marker(m,letters,False)
    with m.at(365.306,23.441,221.239):
        _lamp(m)
    for x,z,y,h in ((370.662,222.365,23.66,12.3),(368.813,224.43,23.07,14.47),
                     (365.323,223.52,22.163,12.7),(370.81,225.64,23.256,10.867),
                     (373.264,226.836,16.5,20.22),(376.881,227.303,16.124,20.7),
                     (379.518,227.875,13.781,18.868)):
        palm(x,y,z,h)


def build(m,letters,blob,palm,tree):
    import rao_court
    m.group('38 - Rao Garden')
    rao_court.build(m,blob)
    with m.at(295.5,19.12,236.5,pi/4):
        with m.at(34.5,.058,8.3):
            _rao(m,letters)
        with m.at(30.2,.01,18.5):
            _marker(m,letters,True)
        for x in (21.5,25.2):
            with m.at(x,.01,18.5):
                _tablet(m,letters,x>23)
        for x in (19.98,27.52):
            for y,r,col in ((0,.129,'#50655F'),(.88,.137,'#FFF6D8'),(1.078,.175,'#485B50')):
                m.beam((x,y,14.37),(x,.889 if not y else y+.21 if y<1 else y+.051,14.37),r,col,8)
    m.group('39 - Qiao Garden')
    _deck(m,letters,tree,palm)
