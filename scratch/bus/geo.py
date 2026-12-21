import math
def b(ns,d,m,s,ew): 
    a=math.radians(d+m/60+s/3600); return (math.sin(a)*(1 if ew=='E' else -1), math.cos(a)*(1 if ns=='N' else -1))
def walk(courses):
    x=y=0;P=[(0,0)]
    for c in courses:
        if c[0]=='arc':
            _,ns,d,m,s,ew,chord,L,R,turn=c
            # approximate arc by chord + segment area
            ux,uy=b(ns,d,m,s,ew); x+=ux*chord;y+=uy*chord;P.append((x,y)); continue
        ns,d,m,s,ew,L=c; ux,uy=b(ns,d,m,s,ew); x+=ux*L;y+=uy*L;P.append((x,y))
    A=0.5*(sum(P[i][0]*P[i+1][1]-P[i+1][0]*P[i][1] for i in range(len(P)-1)))
    return (x,y),math.hypot(x,y),A,P
def seg(R,L): th=L/R; return R*R/2*(th-math.sin(th))
