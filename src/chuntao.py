"""Granite group beside the lower study terrace. See docs/山路与高差.md.
The plaque inscription and the small seals have not been transcribed.
"""
from math import cos, sin, pi
from random import Random


def build(m, letters, blob):
    m.group('32 - Chuntao Garden')
    rng=Random(325)
    stone=['#908576','#A79C87','#A39581','#92826E','#A5947B','#817463']
    # A rock face with a flattened panel for the three vertical characters.
    with m.at(80.83,28.13,130.37,1.18):
        outline=[(-2.39,-.46),(-2.32,1.64),(-1.72,3.05),(-1.96,4.48),
                 (-1.42,6.3),(-.32,7.22),(.89,7.57),(1.88,6.97),
                 (2.24,5.54),(2.2,4.03),(2.66,2.1),(2.11,-.39)]
        outer=[(x,y,rng.uniform(.34,.93)) for x,y in outline]
        back=[(x*.82-.24,y*.91-.25,-1.99) for x,y in outline]
        inner=[(max(-1.12,min(1.13,x)),max(.24,min(6.82,y)),1.19) for x,y in outline]
        for i,a in enumerate(outer):
            m.quad(a,outer[i-1],back[i-1],back[i],rng.choice(stone))
            m.quad(a,inner[i],inner[i-1],outer[i-1],rng.choice(stone))
            m.tri(inner[i],(0,3.53,1.19),inner[i-1],'#AB9D87')
            m.tri(back[i],back[i-1],(0,3.12,-2.65),'#837865')
        for k,c in enumerate('春濤園'):
            letters(c,.05,6.04-k*1.86,1.208,1.55,'#103E36')
        for y in (1.19,1.53):
            m.box(-.26,y,1.213,.31,.286,.023,'#A14831')
        # Each adjoining outcrop is made from slightly offset polygonal courses.
        for cx,z,w,d,H in ((-3.12,-.36,1.82,1.63,5.11),(-5.3,-.37,1.44,1,4.45),
                          (2.46,-.6,1.7,1.2,5.03),(4.26,-.68,1.31,1.49,6.14),
                          (5.7,-1.02,1.12,1.63,5.54),(-6.62,-.41,.99,1.03,3.86)):
            last=None
            for k,(h,r) in enumerate(((-.56,1.03),(.28*H,.94),(.79*H,.81),(H,.57))):
                cur=[]
                for j in range(8):
                    a=j*pi/4
                    cur.append((cx+w*r*cos(a)+rng.uniform(-.19,.19),h+rng.uniform(-.2,.22),
                                z+d*r*sin(a)+rng.uniform(-.21,.21)))
                if last:
                    for j in range(8):
                        m.quad(last[j],cur[j],cur[j-1],last[j-1],rng.choice(stone))
                last=cur
            for i in range(8):m.tri(last[i],last[i-1],(cx,H+.17,z),'#AE9E86')
        m.box(-3.52,2.33,1.28,1.52,2.01,.13,'#A97A56')
        m.box(-3.52,2.33,1.36,1.37,1.87,.05,'#C29F75')
        for i in range(5):
            m.box(-4.01+i*.23,2.36,1.39,.049,1.41-.08*(i%2),.03,'#866951')
        m.box(-4.28,.14,1.02,4.39,.36,1.14,'#8F897F')
    # Staggered courses of the wall between the walk and the upper drive.
    for i in range(7):
        for j in range(5):
            x=83.33+j*1.91+.84*(i%2)
            m.box(x,28.54+.684*i,124.13,1.88,.671,1.12,rng.choice(stone))
    m.box(87.6,33.05,124.13,10.41,.23,1.35,'#BEB7A8')
    for h in (33.83,34.46):
        m.beam((82.4,h,124.52),(92.81,h,124.52),.071,'#55656A',5)
    for j in range(6):
        m.beam((82.46+j*2.06,33,124.52),(82.46+j*2.06,34.5,124.52),.084,'#4E5F63',5)
    for x,y,z in [(81,34,128.8),(78.8,32.7,133.4),(86,33.25,123.71),(77.5,33.9,125.9)]:
        for i in range(4):
            blob(x+rng.uniform(-1,1),y,z+rng.uniform(-.5,.5),.75,.57,.86,
                 rng.choice(['#7D994A','#739044','#6D8037']),5,.18)
