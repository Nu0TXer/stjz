"""The terraced bank seen across the courts in the 2026 festival photos."""
from math import atan2, hypot
from relief import UPPER, cross_sections, slope


def build(m, letters):
    # Use the exact road mitres, including the turn above the east stair.
    border=[(x+2.62*nx,z+2.62*nz,y-.065)
            for x,y,z,nx,nz in cross_sections(UPPER)[1:4]]

    def rim(x):
        a,b=border[:2] if x<border[1][0] else border[1:]
        t=(x-a[0])/(b[0]-a[0])
        return x,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t

    def lip(x):
        return x,151.6-.054*(x-232),30.9+.025*(x-232)

    xs=[231.2,239,248.2,256.4,border[1][0],270.8,277.83,283.14]
    foot=[(x,154.41-.034*(x-232),27.39) for x in xs]
    crest=[rim(x) for x in xs]
    slope(m,crest,[lip(x) for x in xs],('#90AD5F','#98B263','#9CBA69','#86A456'))
    slope(m,[(x,z,27.46) for x,z,_ in map(lip,xs)],foot,('#829C54','#789950'))
    # Wrap the uphill end back along the diagonal path. The low apron
    # stays below the lane crown, including the inside of its sharp bend.
    slope(m,[crest[-1],(283.07,143,35.61),lip(xs[-1])],
            [(288.65,133.68,40.85),(288.64,140.6,33.52),(288.3,144.27,27.55)])
    slope(m,[(282.9,144,30.32),(287.5,142.75,28.14),(291,139.7,29.52)],
            [(282.9,152.23,27.29),(287.5,148,27.43),(291,144.02,27.6)])
    slope(m,[crest[0],lip(xs[0])],[(230,141.45,38.09),(230.66,151.78,30.38)])
    for i,(x,X) in enumerate(zip(xs,xs[1:])):
        _,z,h=lip(x)
        _,Z,H=lip(X)
        d=hypot(X-x,Z-z)
        with m.at(x,h,z,atan2(z-Z,X-x)):
            m.quad((0,-6,0),(d,-6,0),(d,H-h,0),(0,0,0),'#968F7B')
            m.beam((0,0,0),(d,H-h,0),.206,'#D1C6A9',4)
            for j in range(1,5):
                m.beam((0,-.84*j,0),(d,H-h-.84*j,0),.034,'#7D7A6A',4)
            n=round(d/1.47)
            for k in range(n):
                t=(k+.5)/n
                m.box(t*d,.48+(H-h)*t,-.26,d/n+.05,.87+.18*(k%2),.86,
                      ('#729246','#648440','#72994F')[(k+i)%3])
                for j in range(4):
                    m.box((k+.25+.47*(j%2))*d/n,(H-h)*t-.42-.84*j,.016,
                          .049,.81,.043,'#777664')
        _,z,h=crest[i]
        _,Z,H=crest[i+1]
        for r in (.38,.82,1.29):
            m.beam((x,h+r,z),(X,H+r,Z),.066,'#E0DEC9',5)
        n=round((X-x)/2.6)
        for k in range(n+(i==len(xs)-2)):
            u,v,y=[p+(q-p)*k/n for p,q in zip(crest[i],crest[i+1])]
            m.beam((u,y-.63,v),(u,y+1.34,v),.083,'#D9D8C3',5)

    # Four pairs of individual red characters, clear of the vegetation.
    for i,ch in enumerate('严谨朴实勤奋进取'):
        x=238.09+12.18*(i//2)+4.42*(i%2)
        _,z,h=rim(x)
        _,Z,H=lip(x)
        v=z+.68*(Z-z)
        y=h+.68*(H-h)+2.33
        with m.at(x,y,v,.10 if x<263 else .17):
            for t in (-.83,.83):
                m.box(t,-1.94,-.16,.085,3.49,.11,'#545641')
            m.box(0,-1.4,-.14,2.59,.077,.1,'#585546')
            letters(ch,0,0,0,3.37,'#D64531',emit=m.quad)
