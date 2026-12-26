"""Two-by-two ball courts and a separate stepped footbridge. Y is up."""
from math import sin, cos, pi, hypot, atan2, ceil, sqrt
from random import Random
from relief import CREEK, cross_sections


def build(m):
    m.group('06 - Basketball courts')
    # Raised courts beside the sail sculpture. Their retaining wall is
    # visible above the approach to the hall in the school photographs.
    with m.at(323.6, 29.35, 169.8):
        m.box(0,-3.74,-.24,43.35,7.52,39.74,'#BFB5A6')
        for sign in (-1,1):
            with m.at(sign*21.67,0,-.24,sign*pi/2):
                for j in range(6):
                    m.box(0,-.64-j*1.17,.032,39.73,.09,.075,'#A69E95')
                for j in range(9):
                    m.box((j-4)*4.79,-3.6,.15,.52,7.25,.4,'#B7AEA2')
                m.box(0,-.16,.12,39.96,.38,.44,'#E2D9CB')
        m.box(0,-.16,19.72,43.56,.4,.33,'#E1DCD1')
        # Court margins are set back from the surrounding roads.
        m.box(0, .068, 0, 42.60, .136, 38.80, '#A35648')
        m.box(0, .146, 0, 42.43, .052, 38.62, '#C4544A')
        for x in (-10.45, 10.45):
            for z in (-9.46, 9.46):
                with m.at(x, 0, z):
                    _court(m)
        # Open, visually light wire fence. Keep a pedestrian gap on both sides.
        for sign in (-1, 1):
            with m.at(0, 0, sign * 19.16):
                _fence(m, 42.1, 10)
            with m.at(sign * 21.05, 0, 0, pi/2):
                for dz in (-10.4, 10.4):
                    with m.at(dz, 0, 0):
                        _fence(m, 17.25, 4, 1 if dz < 0 else -1)
    # Lower playing surfaces facing the curved library. The two pitches
    # on the community map do not have the same dimensions.
    for x,width in ((242,1.24),(277,1.59)):
        with m.at(x,22.4,177):
            with m.scaled(width,1.4,1.31):
                m.box(0,-.08,0,21.73,.442,18.55,'#BB5B4C')
                _court(m)
    # The separate court belongs to the approach to the first teaching block.
    m.group('03 - First teaching block')
    with m.at(5.5,18,154.4,-2.93):
        with m.at(0,0,36.9):
            with m.scaled(1.8,1.56,1.52):
                m.box(0,.061,0,21.8,.14,18.6,'#C4544A')
                _court(m)
                for side in (-1,1):
                    with m.at(10.81*side,0,0,pi/2):
                        _fence(m,18.38,6)
    m.group('07 - Footbridge')
    _bridge(m)
    m.group('01 - Terrain')
    _road(m)
    _bank(m)


def _court(m):
    ivory = '#FFF8DF'
    line_width = .088

    def patch(x, z, w, d, h=.26, color=ivory):
        l, r, a, b = x-w/2, x+w/2, z-d/2, z+d/2
        m.quad((l,h,a), (l,h,b), (r,h,b), (r,h,a), color)

    def arc(x, radius, start, end, segments, color=ivory, y=.268, width=line_width):
        def point(i, r):
            angle = start + (end-start) * i / segments
            return (x + r*cos(angle), y, r*sin(angle))
        for i in range(segments):
            m.quad(point(i, radius), point(i, radius-width),
                   point(i+1, radius-width), point(i+1, radius), color)

    patch(0, 0, 19.1, 16.14, .191, '#358F7A')
    patch(0, 0, 17.86, 12.28, .210, '#43A58B')
    patch(0, 0, line_width, 12.24)
    arc(0, 1.20, 0, 2*pi, 20)
    for s in (-1, 1):
        patch(0, s*6.12, 17.9, line_width)
        # Work in a local frame extending toward the right-hand basket.
        with m.at(0, 0, 0, 0 if s > 0 else pi):
            patch(8.93, 0, line_width, 12.16)
            patch(7.09, 0, 3.68, 3.45, .235, '#C95747')
            patch(5.25, 0, line_width, 3.52)
            for k in (-1, 1):
                patch(7.09, k*1.715, 3.60, line_width)
                patch(8.39, k*4.35, 1.00, line_width)
            arc(5.25, 1.18, 0, 2*pi, 16)
            arc(7.88, 4.39, pi/2, 3*pi/2, 20)
            # White cantilever, translucent-looking board and burnt-orange hoop.
            m.box(9.71, .326, 0, .62, .30, .77, '#305857')
            m.box(9.77, 1.30, 0, .139, 1.89, .145, ivory)
            m.beam((9.77, 1.63, 0), (8.42, 2.54, 0), .069, ivory, 4)
            m.box(9.00, 2.49, 0, 1.63, .115, .125, ivory)
            m.box(8.21, 2.62, 0, .097, .83, 1.29, '#FEF8E6')
            m.box(8.143, 2.56, 0, .047, .40, .54, '#CE6E47')
            m.box(8.114, 2.56, 0, .021, .294, .445, ivory)
            arc(7.91, .256, 0, 2*pi, 10, '#CE5337', 2.392, .065)


def _fence(m, length, parts, end=0):
    for i in range(1,parts):
        m.box((i/parts-.5)*length, 1.55, 0, .095, 2.79, .092, '#346C58')
    if end:
        m.box(end * length/2, 1.55, 0,
              .104, 2.79, .104, '#366D5A')
    else:
        for s in (-1,1):
            m.box(s*length/2, 1.55, 0, .108, 2.79, .106, '#336750')
    for y in (.36, 1.50, 2.91):
        m.box(0, y, 0, length, .064, .058, '#498571')


def _bridge(m):
    """A dogleg stone-faced crossing, from the hall platform to the track apron.

    The lane runs perpendicular to local Z. All course edges share vertices at
    the bends. The first pier clears both lanes and the public road marking.
    """
    rng=Random(3453)
    colors=('#79746C','#888277','#817F78','#969084','#76756C','#716F66')
    pale, dark, metal = '#CBC2AE', '#635E53', '#83908E'
    # Cross the traffic lanes on a level span, turn at the far bank,
    # then descend towards the track. Horizontal units follow the campus map.
    path=[(410.8,204,24.6,0),(424,203.3,24.6,0),(432,202.5,24.6,0),
          (440.8,200.3,19.49,13),(444.6,199,19.49,0),
          (453.8,190.55,14.41,13),(458,189.8,14.41,0),
          (461.4,191.7,14.41,0),(466.9,198.1,8.47,15),
          (469.6,201.1,8.47,0),(475.2,207.9,3.57,13),(476.6,209.33,3.57,0)]
    sections3=cross_sections(path)
    hwidth=2.5
    for k,(start,end) in enumerate(zip(path,path[1:])):
        x0,z0,y0,_=start
        x1,z1,y1,count=end
        nx,nz=sections3[k][3:]
        ux,uz=sections3[k+1][3:]
        def at(t,dx=0,dy=0):
            return (x0+(x1-x0)*t+dx*(nx+(ux-nx)*t),
                    y0+(y1-y0)*t+dy,
                    z0+(z1-z0)*t+dx*(nz+(uz-nz)*t))
        # Stair tread and vertical riser, on a continuous dark soffit.
        sections=max(count,1)
        rise=(y0-y1)/sections
        for i in range(sections):
            t,u=i/sections,(i+1)/sections
            a,b=at(t,-hwidth),at(t,hwidth)
            c,d=at(u,hwidth,rise),at(u,-hwidth,rise)
            m.quad(a,d,c,b,pale if i%2==0 else '#D8CFB9')
            if count:
                m.quad(c,d,at(u,-hwidth),at(u,hwidth),'#8A8377')
        m.quad(at(0,-hwidth,-1.54),at(0,hwidth,-1.54),
               at(1,hwidth,-1.54),at(1,-hwidth,-1.54),dark)
        for s in (-1,1):
            # Rough rocky cladding along the open sides, with fine grey rails.
            width=s*hwidth
            m.quad(at(0,width,-1.54),at(1,width,-1.54),
                   at(1,width,.69),at(0,width,.69),dark)
            segs=ceil(hypot(z1-z0,x1-x0)/1.81)
            a=at(0,width,-1.54)
            b=at(0,width+.24*s,-.44)
            c=at(0,width,.69)
            for j in range(1,segs+1):
                t=j/segs
                d=at(t,width,-1.54)
                e=at(t,width+s*(.24 if j==segs else rng.uniform(.15,.54)),
                     -.44 if j==segs else rng.uniform(-.95,-.06))
                f=at(t,width,.69)
                for p,q,r in ((a,d,b),(b,d,e),(b,e,f),(c,b,f)):
                    m.tri(p,q,r,rng.choice(colors))
                a,b,c=d,e,f
            x=width-.26*s
            m.quad(at(0,x,.69),at(1,x,.69),at(1,width,.69),at(0,width,.69),'#A19C8C')
            m.quad(at(0,x,.69),at(1,x,.69),at(1,x,-.18),at(0,x,-.18),'#948D7E')
            for h in (1.01,1.53):
                m.beam(at(0,x,h),at(1,x,h),.055,metal,4)
            for j in range(segs+int(end==path[-1])):
                m.box(*at(j/segs,x,1.10),.104,.88,.104,metal)

    # A short unrailed landing meets the low outside kerb of the oval.
    with m.at(476.6,3.57,209.33,pi/4):
        m.box(0,-.31,1.77,5.03,.62,3.54,pale)

    # Tapered stone supports with flared caps on the creek side.
    for x,z,h,_ in (path[2],path[4],path[6],path[9],path[-2]):
        # Offset the two inner shafts beside the garage ramp. Cantilevered
        # caps catch the original stair landings without narrowing the lane.
        if (x,z) in ((444.6,199),(458,189.8)):
            d=(x+z-639.3)/2
            with m.at(x-d/2,h-2.02,z-d/2,pi/4):
                m.box(0,0,0,4.08,1.24,d*sqrt(2)+3.32,colors[1])
            x-=d
            z-=d
        prev=None
        for y,w,d in ((.6,2.60,1.18),(h*.55,2.17,1.03),
                      (h-2.72,2.33,1.22),(h-.75,2.47,1.76)):
            if h<5:  # Last tread lands on the apron.
                m.box(x,1.7,z,4.90,2.12,1.5,colors[1])
                break
            strip=[(x+u*w,y,z+v*d) for u,v in
                   ((-1,-.75),(-.8,-1),(.8,-1),(1,-.75),(1,.75),(.8,1),(-.8,1),(-1,.75))]
            if prev:
                for i,p in enumerate(strip):
                    m.quad(prev[i-1],prev[i],p,strip[i-1],rng.choice(colors))
            prev=strip


def _road(m):
    """Red walkway and warm lane lines seen under the bridge in DSC_3453."""
    points=CREEK
    for idx,((x,z),(u,v)) in enumerate(zip(points,points[1:])):
        with m.at((u+x)/2,0,(v+z)/2,atan2(z-v,u-x)):
            l=hypot(u-x,v-z)
            # Some original road edges are suspended above the recessed water.
            m.box(0,2.60,0,l+.4,3.34,12.9,'#999482')
            m.box(0,4.21,6.01,l,.75,1.50,'#BC7961')
            for offset in (-4.75,0,4.75):
                m.quad((-l/2,4.67,offset-.09),(-l/2,4.67,offset+.09),
                       (l/2,4.67,offset+.09),(l/2,4.67,offset-.09),'#D0B373')
            if idx<4 or idx>8:
                continue
            # Gap in the rail at the service road junction, both sides of the bend.
            start=-l/2+(12.5 if idx==7 else 0)
            end=l/2-(5.2 if idx==6 else 0)
            for y in (5.12,5.96):
                m.box((start+end)/2,y,6.49,end-start+.12,.11,.115,'#DCD7C5')
            posts=ceil((end-start)/4.5)
            for i in range(posts+int(idx in (6,8))):
                m.box(start+(end-start)*i/posts,5.27,6.49,.18,1.48,.17,'#D1CBBA')


def _bank(m):
    """Taper the creek at the retaining wall next to the service junction."""
    profile=[(50,657,670),(68,645,674),(91,636,675),(119,636,673),
             (150,647,667),(178,644,664),(198,647,666),(216,657,667)]
    prev=None
    for t,near,far in profile:
        def point(u,h):
            return ((u+t)*.5,h,(u-t)*.5)
        edge=[point(near,1.24),point(near,2.085),point(near+4,2.085),
              point(far,2.085),point(far+1.55,2.60),point(far+2.70,2.60),
              point(687,2.19),point(687,1.24)]
        if prev:
            for i,c in enumerate(('#437D77','#377F7B','#41968D','#899683',
                                   '#C2B999','#91B669','#A3A088')):
                m.quad(prev[i],prev[i+1],edge[i+1],edge[i],c)
        if t in (50,216):
            for i in range(1,len(edge)-2):
                a,b=edge[i],edge[i+1]
                m.quad(a,b,(b[0],1.24,b[2]),(a[0],1.24,a[2]),'#70917B')
        prev=edge
