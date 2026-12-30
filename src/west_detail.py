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


def old_wing(m,width,depth,bays,*,entrance=None,return_wing=False):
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
                m.box(0,y+.22,z+side*.11,width+.23,.38,.65,CREAM)
                m.box(0,y+4.59,z+side*.13,width+.13,.16,.41,'#C58B69')
                for j in range(bays):
                    x=width*((j+.5)/bays-.5)
                    door=side==1 and entrance==j and k==0
                    span=width/bays-.86
                    m.box(x,y+(1.97 if door else 2.78),z+side*.06,span,
                          3.74 if door else 2.84,.141,shade)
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
            old_wing(m,48.02,11.71,12,entrance=4)
        with m.at(14,0,-2.04):
            old_wing(m,19.63,8.27,5,return_wing=True)
        m.box(.15,.089,14.95,48.13,.253,2.43,'#D3C7AD')
        m.box(-5.86,.16,17.41,2.85,.21,3.02,'#D3C7AD')
        for x in (-21,-18,-15,-12,-9,-3,0,3,6,9,12,15,18,21):
            m.box(x,.45,16.35,3.03,.95,.66,'#77934C')


def court_walk(way):
    # Join the entry steps to the open end of the upper court. Keep the
    # walk within the masonry line, clear of the projecting short bay.
    way([(72.3,481),(68.76,482.86),(59.1,486.61),(53.54,484.85),
         (51.08,477.71),(45.01,458.95),(43.72,454.96)],2.58,11.897,'#D9CBB3')


def court(m):
    # Recess and canopy in the return wall. Use the same frame as the wings.
    m.box(10.92,2.47,0,.26,4.09,5.27,'#304C52')
    m.box(10.76,2.52,0,.14,3.89,.13,'#B4C0BA')
    m.box(9.81,4.61,0,2.96,.31,6.95,CREAM)
    for z in (-3.2,3.2):
        m.box(8.74,2.41,z,.34,4.35,.34,CREAM)
        m.box(-6,.46,z*1.82,22,.42,1.57,'#C3BBA3')
        m.box(-6,.95,z*1.82,21.64,.68,1.26,'#76934C')
    for i in range(1,6):
        m.box(11.03,5.15*i+.29,0,.59,.3,14.74,CREAM)
        for z in (-5.13,-2.52,0,2.52,5.13):
            m.box(10.92,5.15*i+2.56,z,.23,3.54,.18,CREAM)
