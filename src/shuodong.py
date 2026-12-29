"""The rockery and spreading tree beside the second teaching block.

See docs/硕洞与克伦科教楼.md. Local +Z faces the lower courts. The rock
outline follows the public side view, not a measured cross-section.
"""
from math import sin, cos, pi
from random import Random, getstate, setstate


def _inscription(m, letters, rng):
    # Left shoulder lower than the right. An uneven, sloping band
    # between the face and the back prevents a rectangular plaque silhouette.
    outline=[(-5.94,.04),(-6.1,2.56),(-5.63,5.01),(-4.25,6.76),
             (-2.34,7.36),(1.41,7.97),(4.21,8.57),(5.48,7.78),
             (6.16,6.08),(5.84,3.51),(5.26,1.32),(3.82,-.28),(-2.87,-.34)]
    stone=('#857363','#8B7869','#796D63','#8C8276','#928272','#988874')
    centre=(0,4.1,1.24)
    face=[(x*.77,y*.79+.71,1.24) for x,y in outline]
    shoulder=[(x*.91,y*.91+.34,rng.uniform(.95,1.22)) for x,y in outline]
    rim=[(x,y,rng.uniform(.28,.91)) for x,y in outline]
    back=[(x*.92-.23,y*.93-.17,rng.uniform(-3.68,-2.93)) for x,y in outline]
    for i,a in enumerate(rim):
        m.tri(centre,face[i],face[i-1],'#89786C')
        m.quad(shoulder[i],face[i],face[i-1],shoulder[i-1],rng.choice(stone))
        m.quad(a,shoulder[i],shoulder[i-1],rim[i-1],
               rng.choice(stone) if i not in (3,4,5,6,7) else '#BC9C76')
        m.quad(rim[i-1],back[i-1],back[i],a,rng.choice(stone))
        m.tri(back[i],back[i-1],(-.7,3.75,-4.18),'#7E7362')
    # Traditional forms read from the right. Represent only tonal bands in
    # the weathered lower inscription. No invented names or poem.
    letters('洞碩',-.21,5.57,1.267,1.29,'#FA5247',1.18)
    for x,y,w,h in [(-2.91,3.21,1.15,2.04),(-.64,3.21,3.10,2.04),(1.58,2.86,1.09,1.34)]:
        m.box(x,y,1.246,w,h,.009,'#AB9081')
        for j in range(int(w/.147)):
            m.box(x-w/2+.092+.146*j,y+.016,1.255,.069,h*rng.uniform(.57,.97),.009,
                  rng.choice(('#B19086','#BE9086','#B28A81')))
    for i in range(15):
        x=5.07+.24*sin(i*.41)
        m.beam((x,7.22-i*.32,.93),(5.07+.24*sin((i+1)*.41),6.9-i*.32,.93),
               .043,'#617537',4)


def _tree(m, blob, rng):
    # Multiple buttresses meet the same trunk just behind the stone.
    def limb(points, color):
        for a,b in zip(points,points[1:]):
            m.beam(a[:3],b[:3],a[3],color,7,b[3])
    with m.at(-5.36,0,-4.62):
        bark=('#574434','#806042','#6E5137','#5C4531')
        limb([(0,-.42,0,2.06),(-.6,5.65,.22,1.61),(-2.3,9.47,-.1,1.27),
              (-1.25,14.54,-1,.86),(-3.46,19.8,-1.85,.46)],bark[0])
        for j in range(12):
            a=2*pi*j/12
            r=rng.uniform(2.9,5.27)
            limb([(-.60+.89*sin(a),7.64,.16+cos(a),.42),
                  (-.54+1.48*sin(a),3.39,.1+1.17*cos(a),.57),
                  (2.23*sin(a),.85,1.97*cos(a),.59),
                  (r*sin(a),.05,r*.62*cos(a),.15)],rng.choice(bark))
        leaf=('#345E40','#477943','#678D43','#4A8549','#58823D','#38734B')
        for j in range(5):
            limb([(-1.3+j*.21,10.7,-.3,.32),(-2.2+j*.24,7.63,.24,.25),
                  (-1.8+j*.18,5.23,1.19,.24),(-3.8+j*.63,1.5,1.5,.17),
                  (-4+j*.44,.24,2.8,.081)],bark[j%4])
        for j in range(10):
            a=j*2*pi/10+.24
            x,z=sin(a),cos(a)
            h=rng.uniform(13.8,18.45)
            r=rng.uniform(7.76,11.64)
            limb([(-.49,5.49,.32,1.05),(-1.15+3.3*x,9.4+1.75*(j%2),3.2*z,.76),
                  (6.68*x,h-2.94,5.86*z,.48),(x*r,h,z*r*.78,.23)],rng.choice(bark))
            if j in (0,2,5,8,9):
                for dx in (-.36,.04,.27):
                    top=(6.68*x+dx,h-2.94,5.86*z)
                    tip=(top[0]+.19,top[1]-rng.uniform(1.15,4.46),top[2]+.22)
                    m.beam(top,tip,.058,'#72523C',4,.016)
            blob(x*r,h+1.17,z*r*.78,5.18,4.02,4.83,leaf[j%6],7,.22,.66)
            blob(x*r*1.18,h+.18,z*r*.99,3.42,2.69,3.02,rng.choice(leaf),6,.17,.65)
            blob(x*r*.61,h+4.71,z*r*.58,5.83,4.43,4.9,rng.choice(leaf),7,.20,.73)
        blob(-.69,22.22,.16,8.15,4.81,7.27,'#638E43',8,.16,.74)


def build(m, letters, blob):
    m.group('36 - Shuodong / inscribed rock garden')
    # Reuse the original three backing rocks, preserving the colour and
    # planting sequence elsewhere in the scene.
    for x,z,r,h in ((210.8,189.2,4.6,5.5),(207.7,184.6,3.84,4.4),(212,183.21,2.73,3.6)):
        blob(x,22+h*.51,z,r,h*.79,r*.88,'#A4957E',8,.18)
    state=getstate()
    rng=Random(1877)
    with m.at(216.10,22.37,190.08,1.72):
        # Low grass bed merges into the silver sculpture's planting strip.
        def edge(i,h):
            a=i*pi/14
            return -1.05+10.45*cos(a),h,-4.24+8.18*sin(a)
        for i in range(28):
            m.tri((-1,.028,-4),edge(i,.028),edge(i+1,.028),'#8BA44F')
            m.quad(edge(i,.028),edge(i,-.57),edge(i+1,-.57),edge(i+1,.028),'#AC9D78')
        _inscription(m,letters,rng)
        _tree(m,blob,rng)
        for x,z,w,h,d in [(-6.16,-.45,2.06,2.44,1.79),(-4.94,1.02,1.47,1.28,1.33),
                          (5.05,1.04,1.63,1.37,1.25),(6.8,-1.13,1.97,3.29,1.82),
                          (7.27,.42,1.36,1.30,1.05),(-1.26,1.32,1.52,.70,.77)]:
            blob(x,h*.44,z,w,h*.71,d,rng.choice(('#A4947B','#877967','#B89F7A')),7,.19)
        # Shrubs along the sunny edge and a small flowering pocket near the moon.
        for x,z in ((-7.9,-2.65),(-7.67,-.9),(-6.91,.85),(-5.52,1.56),
                    (5.45,.6),(5.83,-.1),(6.5,-2.08),(7.94,-1.81)):
            blob(x,.82,z,1.24,1.18,1.18,rng.choice(('#648644','#719337','#55803C')),6,.20)
        for i in range(14):
            x,y,z=5.46+rng.uniform(-.91,.93),rng.uniform(1.15,2.43),rng.uniform(.58,1.46)
            blob(x,y,z,.33,.3,.3,rng.choice(('#B74857','#D95868','#A6384F')),5,.21)
        for i in range(12):
            blob(5.07+.25*sin(i*.51),7.26-i*.39,1.14,.19,.28,.17,
                 rng.choice(('#728841','#4F7633','#688F43')),5)
    m.group('09 - Square and Sun and Moon')
    # Flowering border below the silver sculpture in the school's view rg16.
    with m.at(214.5,22.48,173,1.02):
        for j in range(21):
            x=-8.60+.86*j
            blob(x,.42,4.82,.64,.51,.58,rng.choice(('#568342','#71934A')),5)
            for k in range(2):
                blob(x+rng.uniform(-.41,.41),rng.uniform(.63,.92),4.99,.29,.25,.24,
                     rng.choice(('#BD3456','#DC4353','#D96857')),4)
    setstate(state)
