"""The continuous slope behind the third teaching block.

Plan conventions and (x,z,height) coordinates as in relief.py. Historical
ways constrain the bends, not the levels. The public photos constrain the
order of the terraces. Neither the grades nor the stair counts are a survey.
"""
from relief import (DECEMBER, THIRD_LEVEL, UPPER, cross_sections,
                    lane, slope)


def _shoulder(m, start, sign, toes):
    """Follow the same mitres as the lane, including the hairpin at the wing."""
    edge = [(x+2.45*nx*sign,z+2.45*nz*sign,h-.24)
            for x,h,z,nx,nz in cross_sections(UPPER)[start:start+len(toes)]]
    slope(m, edge, toes)


def terrain(m, plate):
    # A terrace below the dormitory, with both ends graded back to the hill.
    # Leave the eastern walk on the falling shoulder, clear of the flat top.
    plate([(295,46),(313,31),(351,31),(355,43),(349,72),(344,83.5),
           (315,82.77),(299,88),(292,69)], DECEMBER,32,'#98AF65','#8A8E68',shade_edges=0)
    slope(m,[(299,88,48),(292,69,48),(295,46,48),(313,31,48),(351,31,48),
             (355,43,48),(349,72,48),(344,83.5,48)],
            [(277,87,37.9),(266,68,35),(274,44,34.8),(310,25,34.8),(353,23,35),
             (370,39,35),(359,71,40.5),(352,86,42.9)])
    _shoulder(m,1,-1,[(232,132,32.7),(264,127,37.9),(280,121,38),
                      (280,111,38),(278,99,38),(279,86,38),(298,87,46.4),
                      (315,83,47.1),(324,83,45.8),(345,83,43),(352,83,41.8),
                      (359,69,39.9),(370,53,38.3),(393,39,38)])
    # Extend the wooded corner between the July building and the high bend.
    slope(m,[(279,86,38),(298,87,46.4),(315,83,47.1),(324,83,45.8)],
            [(277,76,35),(300,81,47.8),(316,78,47.8),(332,79,47.8)])
    _shoulder(m,1,1,[(232,151,27.27),(263,149,27.2),(288,146,26.8),
                     (296.56,142.7,27.7),(297.1,139.9,33.7),
                     (306.94,109.67,41.15),(310,109.53,41.06),(316,109.92,41.22),
                     (323,110,39.73),(355,102.36,35),(362,107,34.8),
                     (373,96,22),(394,73,21.9),(418,62,21.78)])
    # The rise outside the stair and the planted wedge inside the turn.
    # Keep the toe below each tread. At the bottom the soil meets the
    # flat cross walk, not the surface of the basketball court.
    slope(m,[(296.59,125.4,43.1),(296.59,132.4,39.1),(296.59,134,38.9),
             (296.59,140.2,35.2),(296.59,142.62,28.39)],
            [(291.5,129.8,40.1),(288,135,35.8),(287,139,32),
             (288,141.6,27.8),(291.25,142.03,28.2)])
    slope(m,[(299.69,121.1,43.25),(299.69,126.31,43.2),(299.69,132.43,39.12),
             (299.69,134.04,39.1),(299.69,140.24,35.12)],
            [(304,116.2,42.7),(304,126.31,42.5),(304,132.43,40.5),
             (304,134.04,39.2),(304,140.24,35.18)])
    # Close the entire inner curve under the verges. This was an open
    # trough at lower-campus elevation under an elevated strip of road.
    slope(m,[(299.7,120.6,43.45),(304,115.5,43.31),(306.68,109.78,41.89),
             (310.51,105.34,43.11),(318.17,104.03,43.93)],
            [(299.7,126,42.8),(303.76,126,42.1),(304,118,42.1),
             (307.38,109.75,41.47),(318.17,110,41.75)])
    # Substrate and return below the two trees, behind the front parapet.
    m.box(309.4,32.36,136.46,18.48,5.71,8.09,'#899B60')
    m.box(310.6,28.65,137.8,14.99,12.88,5,'#9E9B84')
    slope(m,[(303.59,135.61,41.85),(307.45,135.61,41.47),(307.45,138.46,35.72)],
            [(302.3,139.95,35.23),(307.33,140.28,35.22),(307.5,140.28,35.19)])
    # The uphill face of the service lane returns to the new north walk.
    slope(m,[(309.5,83.9,47.55),(340.7,88.5,44.71),(351,86.2,42.83),
             (354.5,79.6,41.79),(358.7,69.9,40.27),(366.8,58,38.9)],
            [(309.6,98.2,44.39),(340.7,95.8,40.25),(351.6,96.5,38.52),
             (360.5,91,37.2),(363,78,35),(369,71,34)])


def walks(m, steps, edge):
    # Rising at the dormitory end, falling gradually towards the pavilion.
    lane(m,[(311.1,78,48.19),(309.6,84.4,48.26),(340.7,88.5,45.2),
            (351,86.2,43.26),(354.5,79.6,42.21),(358.7,69.9,40.91),
            (366.8,58,39.23)],3.31,base=33)
    with m.at(366.32,36.61,58.56,-.886):
        m.box(0,0,0,4.31,5.27,2.02,'#D3C5AC')
    lane(m,[(357.5,97.4,38.14),(356.8,96.47,38.16)],3.66,base=32)
    with m.at(354.45,35.06,92.31,.514):
        m.box(0,0,0,3.48,6.14,9.57,'#A79C8D')
    steps(356.8,96.47,38.16,352.1,88.15,43.22,3.51)
    lane(m,[(352.1,88.15,43.26),(351,86.2,43.26)],3.59,base=36,curb=False)
    lane(m,[(305.69,105.42,44.55),(305.57,101.68,44.56)],3.92,base=36,curb=False)
    steps(305.57,101.68,44.56,302.8,89,48.15,3.8)
    lane(m,[(302.8,89,48.19),(301,80,48.19)],4,base=39,curb=False)
    # Short spur at the back of the wing (way 527767800). Its turn is
    # separated from the rubber tiles by both the corner and the rail.
    # Leave a landing in front of the wall, with no exit through the mat.
    lane(m,[(321.48,101.89,43.91),(321.42,103.56,44.0)],3.27,base=37,curb=False)
    steps(321.25,108.1,THIRD_LEVEL-.04,321.42,103.56,43.96,3.22)
    m.box(321.25,38.4,109.01,3.31,2*(THIRD_LEVEL-38.4),1.91,'#BEB39C')
    edge((309.55,44.47,104.91),(315.9,44.47,104.45),1.28,'#536957')
    edge((315.9,44.47,104.45),(319.66,44.09,103.73),1.28,'#536957')
    edge((323.16,43.75,103.04),(354.92,38.31,101.7),1.28,'#536957')
