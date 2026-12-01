from math import cos, sin, pi
from itertools import product
subtitle='The critical group'
title='A cycle of four triangles'
formula='Four cliques of order three'
alt='Each raised point belongs to one triangle. The lower edges form a single cycle. For this graph the integral factors are 3, 3 and 24, whose product is 216.'
notes=['Each raised point belongs to one triangle. The', 'lower edges form a single cycle. For this graph', 'the integral factors are 3, 3 and 24, whose', 'product is 216.']
lines=[]
dots=[]
labels=[]
r=4
core=[(0.85*cos(2*pi*i/r),0.85*sin(2*pi*i/r),-.35) for i in range(r)]
for i,a in enumerate(core):
    b=core[(i+1)%r]
    mid=((a[0]+b[0])*.88,(a[1]+b[1])*.88,.65)
    lines.extend([('curve',[a,b]),('tangent',[a,mid]),('tangent',[mid,b])])
    dots.extend([('focus',mid),('open',a)])
