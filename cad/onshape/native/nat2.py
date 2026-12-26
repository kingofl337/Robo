import json,math,numpy as np
src=open('nat.py').read();exec(src[:src.index('# -------------')])
D=json.load(open('/home/claude/fs3/def.json'));SH={s['key']:s for s in D['S']};HO={h[0]:h for h in D['H']}
OX,OY=563.07,65.51
def num(v):
    v=round(v,3);return f'{v:g}' if abs(v)<1000 else str(v)
mm=lambda v:f'{round(abs(v),3):.3f}'.rstrip('0').rstrip('.')+' mm'
def planeq(n):return qs('qCreatedBy(makeId("{{%s}}"), EntityType.FACE)'%n)
def cplane(name,base,off,opp=False):feat('cPlane',name,ql('entities',base),en('cplaneType','CPlaneType','OFFSET'),qu('offset',off),bo('oppositeDirection',opp),qu('width','150 mm'),qu('height','150 mm'))
stats={}
def arc3(a,m,b):
    (x1,y1),(x2,y2),(x3,y3)=a,m,b
    d=2*(x1*(y2-y3)+x2*(y3-y1)+x3*(y1-y2))
    if abs(d)<1e-9:return None
    s=lambda p:p[0]**2+p[1]**2
    ux=(s(a)*(y2-y3)+s(m)*(y3-y1)+s(b)*(y1-y2))/d;uy=(s(a)*(x3-x2)+s(m)*(x1-x3)+s(b)*(x2-x1))/d
    r=math.dist((ux,uy),a);A=[math.atan2(p[1]-uy,p[0]-ux) for p in(a,m,b)]
    ccw=(A[1]-A[0])%(2*math.pi)<(A[2]-A[0])%(2*math.pi)
    return (ux,uy),r,(A[0],A[2]) if ccw else (A[2],A[0]),ccw
class Loop:
    """one closed outline; picks constraints until it is exactly fully defined"""
    def __init__(L,sk,pre,pts,eqr):
        L.s=sk;L.p=pre;L.E=[];L.v=[];n=len(pts);L.eqr=eqr
        for i,a in enumerate(pts):
            b=pts[(i+1)%n]
            if math.dist(a[:2],b[:2])<.004:continue
            g=arc3(a[:2],a[2:],b[:2]) if len(a)==4 else None
            k=len(L.v)
            if g and g[1]<3000:
                c,r,(t0,t1),ccw=g
                if t1<t0:t1+=2*math.pi
                L.E.append(('A',f'{pre}{i}',k,ccw));L.v+=[*c,r,t0,t1]
            else:L.E.append(('L',f'{pre}{i}',k,True));L.v+=[*a[:2],*b[:2]]
        L.J=[];L.K=[];L.n=len(L.v);L.tol=.02
    def pt(L,v,e,w):  # w 0 = where the loop enters, 1 = where it leaves
        t,_,k,f=e
        if t=='L':return v[k+2*w],v[k+2*w+1]
        th=v[k+3+(w if f else 1-w)];return v[k]+v[k+2]*math.cos(th),v[k+1]+v[k+2]*math.sin(th)
    def pn(L,e,w):return e[1]+('.end' if (w if e[3] else 1-w) else '.start')
    def tan(L,v,e,w):
        t,_,k,f=e
        if t=='L':dx,dy=v[k+2]-v[k],v[k+3]-v[k+1]
        else:
            th=v[k+3+(w if f else 1-w)];q=1 if f else -1;dx,dy=-math.sin(th)*q,math.cos(th)*q
        h=math.hypot(dx,dy);return dx/h,dy/h
    def try_(L,fn,zero=False,tg=None):
        v0=np.array(L.v);f0=np.array(fn(L.v),float);J=np.zeros((len(f0),L.n));
        for j in range(L.n):
            v=list(L.v);v[j]+=1e-5;J[:,j]=(np.array(fn(v),float)-f0)/1e-5
        rows=[]
        for r in J:
            r=r.copy()
            q0=np.linalg.norm(r)
            if q0<1e-6:return False
            r/=q0
            for _ in(0,1):
                for b in L.J+rows:r-=b*(r@b)
            q=np.linalg.norm(r)
            if q<2e-3:return False
            rows.append(r/q)
        L.J+=rows;L.K.append((fn,np.zeros(len(f0)) if zero else np.array(tg) if tg is not None else np.round(f0,3)));return True
    def solve(L):
        x=np.array(L.v,float);F_=lambda q:np.concatenate([np.array(f(list(q)),float)-t for f,t in L.K])
        for _ in range(40):
            r=F_(x)
            if np.abs(r).max()<1e-9:break
            J=np.array([(F_(x+np.eye(L.n)[j]*1e-6)-r)/1e-6 for j in range(L.n)]).T
            x=x-np.linalg.lstsq(J,r,rcond=None)[0]
        else:return 99,99
        mv=max(math.dist(L.pt(list(x),e,w),L.pt(L.v,e,w)) for e in L.E for w in(0,1))
        J=np.array([(F_(x+np.eye(L.n)[j]*1e-6)-F_(x))/1e-6 for j in range(L.n)]).T
        return mv,np.linalg.cond(J)
    free=property(lambda L:L.n-len(L.J))
    def build(L,fixed=False):
        s=L.s;v=L.v;E=L.E;n=len(E)
        for t,i,k,f in E:
            if t=='L':s.line(i,(v[k],v[k+1]),(v[k+2],v[k+3]))
            else:s.arc(i,(v[k],v[k+1]),v[k+2],math.degrees(v[k+3]),math.degrees(v[k+4]))
        for i in range(n):
            a,b=E[i],E[(i+1)%n]
            if L.try_(lambda q,a=a,b=b:np.subtract(L.pt(q,a,1),L.pt(q,b,0)),True):s.con('COINCIDENT',L.pn(a,1),L.pn(b,0))
        arcs=[e for e in E if e[0]=='A'];lines=[e for e in E if e[0]=='L']
        for e in arcs:
            k=e[2]
            if math.hypot(v[k],v[k+1])<.02 and L.try_(lambda q,k=k:q[k:k+2],True):s.con('COINCIDENT',e[1]+'.center',ORIGIN)
        L.H=[];L.V=[]
        for e in lines:
            k=e[2]
            if abs(v[k+1]-v[k+3])<.003 and L.try_(lambda q,k=k:[q[k+1]-q[k+3]],True):s.con('HORIZONTAL',e[1]);L.H.append(e)
            elif abs(v[k]-v[k+2])<.003 and L.try_(lambda q,k=k:[q[k]-q[k+2]],True):s.con('VERTICAL',e[1]);L.V.append(e)
        for i in range(n):
            a,b=E[i],E[(i+1)%n]
            if a[0]=='L'==b[0]:continue
            ta,tb=L.tan(v,a,1),L.tan(v,b,0);cr=lambda q,a=a,b=b:[(lambda p,r:p[0]*r[1]-p[1]*r[0])(L.tan(q,a,1),L.tan(q,b,0))]
            if abs(cr(v)[0])<L.tol and L.try_(cr,True):s.con('TANGENT',a[1],b[1])
        # straight sides: one side from the bore center, the rest from that side
        for G,k0,dr in((L.H,1,'y'),(L.V,0,'x')):
            G.sort(key=lambda e:abs(v[e[2]+k0]));ref=None
            for e in G:
                k=e[2]+k0
                if ref is None or v[k]*v[ref[2]+k0]<0 and False:
                    if L.try_(lambda q,k=k:[q[k]]):
                        if abs(v[k])<.002:s.con('COINCIDENT',e[1]+'.start',ORIGIN) if False else s.dist(e[1],ORIGIN,mm(v[k]))
                        else:s.dist(e[1],ORIGIN,mm(v[k]))
                        ref=e
                else:
                    r=ref[2]+k0
                    if abs(v[k]-v[r])<.003:
                        if L.try_(lambda q,k=k,r=r:[q[k]-q[r]],True):s.con('HORIZONTAL' if dr=='y' else 'VERTICAL',ref[1]+'.start',e[1]+'.start')
                    elif L.try_(lambda q,k=k,r=r:[q[k]-q[r]]):s.dist(ref[1],e[1],mm(v[k]-v[r]))
        for e in sorted(arcs,key=lambda e:-v[e[2]+2]):
            k=e[2]+2;r=v[k]
            hit=next((x for x in L.eqr if abs(x[1]-r)<.002),None)
            if L.try_(lambda q,k=k:[q[k]],False,[round(hit[1] if hit else r,3)]):
                if hit:s.con('EQUAL',hit[0],e[1])
                else:s.con('RADIUS',e[1],None,qu('length',mm(r)));L.eqr.append((e[1],r))
        nd=0
        for w in('c','p'):
            for e in(arcs if w=='c' else E):
                for ax,dn in((0,'HORIZONTAL'),(1,'VERTICAL')):
                    if L.free==0:break
                    if w=='c':fn=lambda q,e=e,ax=ax:[q[e[2]+ax]];nm=e[1]+'.center'
                    else:fn=lambda q,e=e,ax=ax:[L.pt(q,e,1)[ax]];nm=L.pn(e,1)
                    if L.try_(fn):nd+=1;s.dist(nm,ORIGIN,mm(fn(v)[0]),dn) if abs(fn(v)[0])>.002 else s.con('VERTICAL' if ax==0 else 'HORIZONTAL',nm,ORIGIN)
        return L.free,nd
def ents(P):
    n=len(P);E=[]
    for i,a in enumerate(P):
        b=P[(i+1)%n]
        if math.dist(a[:2],b[:2])<.004:continue
        g=arc3(a[:2],a[2:],b[:2]) if len(a)==4 else None
        E.append(dict(t='A',c=g[0],r=g[1],ccw=g[3],a=a[:2],b=b[:2],m=a[2:]) if g and g[1]<3000 else dict(t='L',a=a[:2],b=b[:2]))
    return E
_ents=ents
def pts_(E):
    out=[]
    for e in E:
        if e['t']=='L':out.append(list(e['a']));continue
        t0,t1=(math.atan2(p[1]-e['c'][1],p[0]-e['c'][0]) for p in(e['a'],e['b']))
        sw=(t1-t0)%(2*math.pi) if e['ccw'] else -((t0-t1)%(2*math.pi));t=t0+sw/2
        e['m']=[e['c'][0]+e['r']*math.cos(t),e['c'][1]+e['r']*math.sin(t)];out.append([*e['a'],*e['m']])
    return out
def ents(P):
    E=_ents(P);i=0
    while len(E)>3 and i<len(E):
        e,f=E[i],E[(i+1)%len(E)]
        if e['t']==f['t']=='A' and e['ccw']==f['ccw'] and math.dist(e['c'],f['c'])<.02 and abs(e['r']-f['r'])<.02:
            e['b']=f['b'];pts_([e]);E.remove(f)
        else:i+=1
    return E
def tang(e,w):
    if e['t']=='L':d=(e['b'][0]-e['a'][0],e['b'][1]-e['a'][1])
    else:
        p=e['b'] if w else e['a'];q=1 if e['ccw'] else -1;d=(-(p[1]-e['c'][1])*q,(p[0]-e['c'][0])*q)
    h=math.hypot(*d);return d[0]/h,d[1]/h
def meet(e,f,near):
    """where two sides cross once the round between them is gone"""
    if e['t']=='A' and f['t']=='L':return meet(f,e,near)
    if e['t']==f['t']=='L':
        d,g=tang(e,1),tang(f,0);q=d[0]*g[1]-d[1]*g[0]
        if abs(q)<.03:return None
        w=(f['a'][0]-e['a'][0],f['a'][1]-e['a'][1]);u=(w[0]*g[1]-w[1]*g[0])/q;return (e['a'][0]+u*d[0],e['a'][1]+u*d[1])
    if e['t']=='L':
        d=tang(e,1);w=(e['a'][0]-f['c'][0],e['a'][1]-f['c'][1]);b=w[0]*d[0]+w[1]*d[1];q=b*b-(w[0]**2+w[1]**2-f['r']**2)
        if q<0:return None
        C=[(e['a'][0]+u*d[0],e['a'][1]+u*d[1]) for u in(-b-q**.5,-b+q**.5)]
    else:
        D=math.dist(e['c'],f['c'])
        if D<1e-6 or D>e['r']+f['r'] or D<abs(e['r']-f['r']):return None
        a=(e['r']**2-f['r']**2+D*D)/2/D;h=max(e['r']**2-a*a,0)**.5;u=((f['c'][0]-e['c'][0])/D,(f['c'][1]-e['c'][1])/D)
        C=[(e['c'][0]+a*u[0]-k*h*u[1],e['c'][1]+a*u[1]+k*h*u[0]) for k in(-1,1)]
    return min(C,key=lambda p:math.dist(p,near))
KEEP=[(506,70),(512.6,70)]  # squaring these would break through a thin wall
def square(P):
    """take the rounds out of an outline; returns the square outline and the corners to fillet"""
    E=ents(P);n=len(E);keep=set();rm={}
    for i in sorted((i for i in range(n) if E[i]['t']=='A'),key=lambda i:E[i]['r']):
        e,p,q=E[i],E[i-1],E[(i+1)%n]
        if i in keep or n<4 or e['r']>9 or (i-1)%n in rm or (i+1)%n in rm:continue
        cr=lambda a,b:abs(a[0]*b[1]-a[1]*b[0])
        if cr(tang(p,1),tang(e,0))>.02 or cr(tang(e,1),tang(q,0))>.02:continue
        if any(x['t']=='A' and x['r']<=e['r']*1.02 for x in(p,q)):continue
        c=meet(p,q,e['m'])
        if c is not None and any(math.dist(c,k)<1.2 for k in KEEP):continue
        if c is None or math.dist(c,e['m'])>max(6*e['r'],1) or math.dist(c,e['m'])>12:continue
        rm[i]=c;keep|={(i-1)%n,(i+1)%n}
    for i,c in rm.items():E[i-1]['b']=list(c);E[(i+1)%n]['a']=list(c)
    out=[]
    for i,e in enumerate(E):
        if i in rm:continue
        if e['t']=='L':out.append(list(e['a']));continue
        t0,t1=(math.atan2(p[1]-e['c'][1],p[0]-e['c'][0]) for p in(e['a'],e['b']))
        sw=(t1-t0)%(2*math.pi) if e['ccw'] else -((t0-t1)%(2*math.pi));t=t0+sw/2
        out.append([*e['a'],e['c'][0]+e['r']*math.cos(t),e['c'][1]+e['r']*math.sin(t)])
    return out,[(c[0],c[1],E[i]['r']) for i,c in rm.items()]
def corners(name,ex,C,z):
    G=[]
    for x,y,r in sorted(C,key=lambda c:c[2]):
        if G and r-G[-1][0]<.012:G[-1][1].append((x,y))
        else:G.append([r,[(x,y)]])
    print('  corners',name,[(round(r,3),len(p)) for r,p in G])
    for r,p in G:
        x='#cornerRadius' if abs(r-3.175)<.012 else mm(r)
        q='qUnion(['+', '.join(f'qContainsPoint(E, vector({a-OX:.4f}, {b-OY:.4f}, {z:g})*millimeter)' for a,b in p)+'])'
        feat('fillet',name+(f' corners R{mm(r)[:-3]}'),en('filletType','FilletType','EDGE'),ql('entities',pick(q.replace('(E,','(qOwnedByBody(%s, EntityType.EDGE),'%BODY))),bo('tangentPropagation',True),qu('radius',x));F[-1]['optional']=True
def outline(sk,loops,circles=(),shift=True):
    eq=[];odd=0;fr=0
    for j,P in enumerate(loops):
        Q=[[c-((OX,OY)[i%2] if shift else 0) for i,c in enumerate(p)] for p in P]
        best=None
        for tol in(.02,.005,.0015,.0003,0):
            m=(len(sk.E),len(sk.C),len(eq));L=Loop(sk,f'a{j}_',Q,eq);L.tol=tol;a,b=L.build();mv,cd=L.solve();sc=(mv>.03)*1e9+cd
            if best is None or sc<best[0]*.3:best=(sc,tol,mv,cd,a,b,sk.E[m[0]:],sk.C[m[1]:],eq[m[2]:])
            del sk.E[m[0]:],sk.C[m[1]:],eq[m[2]:]
            if mv<.01 and cd<2e3:break
        sk.E+=best[6];sk.C+=best[7];eq+=best[8];fr+=best[4];odd+=best[5]
        if best[2]>.01 or best[3]>5e3 or best[1]!=.02:print('   ',sk.n,j,'tol %g moved %.4f cond %.0f'%best[1:4])
    seen={}
    for j,(x,y,d) in enumerate(circles):
        x-=OX;y-=OY;i=f'c{j}';sk.circ(i,(x,y),d)
        same=next((k for k,(X,Y,_) in enumerate(circles[:j]) if math.dist((X-OX,Y-OY),(x,y))<.001),None)
        if same is not None:sk.con('COINCIDENT',f'c{same}.center',i+'.center')
        else:grid(sk,[(i+'.center',x,y)],seen)
        e=next((k for k in range(j) if circles[k][2]==d),None)
        sk.con('EQUAL',f'c{e}',i) if e is not None else sk.con('DIAMETER',i,None,qu('length',mm(d)))
    stats[sk.n]=(len(sk.E),len(sk.C),odd,fr)
def grid(sk,pts,seen):
    """points: line up with an earlier one where they share a line, otherwise dimension from the bore center"""
    for nm,x,y in pts:
        for ax,val,dn,cn in((0,x,'HORIZONTAL','VERTICAL'),(1,y,'VERTICAL','HORIZONTAL')):
            h=next((q for (a,c),q in seen.items() if a==ax and abs(c-val)<.0015),None)
            if h:sk.con(cn,h,nm)
            elif abs(val)<.002:sk.con(cn,nm,ORIGIN);seen[(ax,val)]=nm
            else:sk.dist(nm,ORIGIN,mm(val),dn);seen[(ax,val)]=nm
def cut(name,sk,depth,op='REMOVE',up=False,both=False):
    extrude(name,sk,op,depth,opp=not up)
    if both:F[-1]['parameters']+=[bo('hasSecondDirection',True),en('secondDirectionBound','BoundingType','THROUGH_ALL')]
def fil(name,ex):feat('fillet',name,en('filletType','FilletType','EDGE'),ql('entities',pick('qEdgeConvexityTypeFilter(qAdjacent(qParallelPlanes(qCreatedBy(makeId("{{%s}}"), EntityType.FACE), vector(0, 0, 1), true), AdjacencyType.EDGE, EntityType.EDGE), EdgeConvexityType.CONCAVE)'%ex)),bo('tangentPropagation',True),qu('radius','#floorRadius'))
def avar(n,x,d=''):feat('assignVariable','###name = #value',en('mode','VariableMode','ASSIGNED'),en('variableType','VariableType','ANGLE'),st('name',n),qu('angleValue',x),st('description',d))
var('pocketDepth','11.5 mm','Main pockets, from the ribbed face');var('floorRadius','0.03125 in','Corner radius at pocket floors')
var('cornerRadius','0.125 in','Usual corner radius in the pockets')
var('middleFloor','8 mm','Middle area height above the cover face');var('bayTop','5.25 mm','Tall standoff tops above the cover face');var('bayFloor','2 mm','Electronics bay floor above the cover face')
var('grooveDepth','1.6 mm','Seal groove depth');var('coverCircle','4.35 in','Gearbox cover screw circle');var('coverCircle2','4.815 in','Circle for the two outer cover screws');avar('coverTurn','0.8 deg','Turn of the cover screw pattern')
RIB='Ribbed face';cplane(RIB,TOP,'#thick');cplane('Middle floor',TOP,'#middleFloor');cplane('Standoff tops',TOP,'#bayTop');cplane('Bay floor',TOP,'#bayFloor');cplane('Six-hole pocket floor',TOP,'4 mm');cplane('Square seat floor',TOP,'11.3 mm')
cplane('Tab slope start',RIGHT,'63.07 mm',True)
def shape(key,name,plane,depth,split=False,fillet=False,sq=False,**k):
    h=SH[key];P=h['P'];sets=[(name,P)]
    if split:
        rect=[p for p in P if len(p)==8 and sum(len(q)==4 for q in p)==4 and all(min(abs(p[i][0]-p[(i+1)%8][0]),abs(p[i][1]-p[(i+1)%8][1]))<.003 for i in range(8) if len(p[i])==2)]
        rest=[p for p in P if p not in rect];sets=[(name+', rectangular',rect),(name+', shaped',rest)] if rect and rest else sets
    for nm,L in sets:
        C=[];L=[pts_(ents(p)) for p in L]
        if sq:R_=[square(p) for p in L];L=[a for a,_ in R_];C=[c for _,b in R_ for c in b]
        s=Sk(nm,planeq(plane) if isinstance(plane,str) else plane);outline(s,L,h['C']);s.done();cut(nm+(' cut' if k.get('op','REMOVE')=='REMOVE' else ' body'),nm,depth,**k)
        zc=h['z']-h['depth']+.4 if h['key'] not in('SMALL_WINDOW','LARGE_WINDOW') else 1.0
        if key=='GEARBOX':
            for (_,b),w in zip(R_,('outer','hub')):corners(nm+' '+w,'',b,zc)
        elif C:corners(nm,'',C,zc)
        if fillet:fil(nm+' floor radius',nm+' cut')
shape('TAB_STEP','Tab step',RIB,'1.3 mm')
s=Sk('Tab slope',planeq('Tab slope start'));outline(s,[[[p[0]-OY,p[1]] for p in SH['TAB_SLOPE']['P'][0]]],shift=False);s.done();cut('Tab slope cut',s.n,'480 mm')
shape('TAB_NOTCH','Tab notches',TOP,'6.5 mm',up=True)
shape('SUNK','Middle area',RIB,'#thick - #middleFloor',sq=True)
shape('DEEP','Main pockets',RIB,'#pocketDepth',split=True,fillet=True,sq=True)
shape('COVER_POCKETS','Small cover pockets',RIB,'9.2 mm',split=True,fillet=True,sq=True)
shape('BAY','Electronics bay',RIB,'#thick - #bayTop',sq=True)
shape('BAY_FLOOR','Electronics bay floor','Standoff tops','#bayTop - #bayFloor',fillet=True,sq=True)
shape('STANDOFFS','Tall standoffs','Bay floor','#bayTop - #bayFloor',op='ADD',up=True)
shape('LOW_STANDOFFS','Low standoffs','Bay floor','2.25 mm',op='ADD',up=True)
shape('SIX_POCKETS','Six-hole pockets','Middle floor','4 mm',split=True,fillet=True,sq=True)
shape('PLAIN_POCKETS','Plain pockets','Middle floor','5.85 mm',fillet=True,sq=True)
shape('END_POCKETS','End pockets',RIB,'10.5 mm',split=True,fillet=True,sq=True)
shape('GEARBOX','Gearbox recess',RIB,'9.6 mm',fillet=True,sq=True)
shape('HOLE_SEATS','Six-hole seats','Six-hole pocket floor','0.5 mm')
shape('SQUARE_SEAT','Square seat',RIB,'1.5 mm',sq=True)
shape('SEAT_GROOVE','Square seat ring groove','Square seat floor','#grooveDepth')
shape('RIM_GROOVE','Gearbox rim groove',RIB,'#grooveDepth')
shape('LONG_GROOVE','Long cover groove',TOP,'#grooveDepth',up=True)
shape('LONG_RIB','Long cover rib',TOP,'1.2 mm',op='ADD')
s=Sk('Small cover groove')
for j,L_ in enumerate(json.load(open('/home/claude/fs3/loops.json'))['small_seal']):
    fine=[]                                     # dense points round the loop
    for a_,b_,m_ in L_:
        g=arc3(a_[:2],m_[:2],b_[:2])
        if not g:fine+=[a_[:2],m_[:2]];continue
        c,r,(t0,t1),ccw=g;t1=t0+(t1-t0)%(2*math.pi);T=[t0+(t1-t0)*k/6 for k in range(6)] if ccw else [t1-(t1-t0)*k/6 for k in range(6)]
        fine+=[[c[0]+r*math.cos(t),c[1]+r*math.sin(t)] for t in T]
    n=len(fine);P=[];i=0
    while i<n:
        k=6;best=6
        while i+k<=n:
            q=[fine[(i+h)%n] for h in range(k+1)];g=arc3(q[0],q[k//2],q[-1])
            if g and g[1]<3000 and max(abs(math.dist(p,g[0])-g[1]) for p in q)<.03:best=k
            elif g and k>best+12:break
            k+=2
        best=min(best,n-i);P.append([*fine[i],*fine[i+best//2]]);i+=best
    print('   wave',j,len(P),'arcs')
    L=Loop(s,f'w{j}_',[[v-(OX,OY)[h%2] for h,v in enumerate(p)] for p in P],[]);k0=len(s.C);L.build();s.C[k0:]=[c for c in s.C[k0:] if c['constraintType']=='COINCIDENT']
    for e in L.E:s.con('FIX',e[1])
s.done();cut('Small cover groove cut',s.n,'#grooveDepth',up=True)
shape('POST','Small cover post',TOP,'1.5 mm',op='ADD');shape('SMALL_RIB','Small cover rib',TOP,'1.3 mm',op='ADD')
shape('SMALL_WINDOW','Small connector window',TOP,'6.25 mm',up=True,both=True,sq=True);shape('LARGE_WINDOW','Large connector window',TOP,'6.25 mm',up=True,both=True,sq=True)
# ------------------------------------------------------------ holes
HO['SIX'][6]='T6_32'  # six holes set to 6-32 in the Onshape script
TH={'T6_32':('#6','32 tpi (UNC)',32,.1065,.138),'T4_40':('#4','40 tpi (UNC)',40,.089,.112),'T8_32':('#8','32 tpi (UNC)',32,.136,.164),'T10_32':('#10','32 tpi (UNF)',32,.159,.19),'T3_8_16':('3/8','16 tpi (UNC)',16,.3125,.375)}
def tapped(key,name,custom=None):
    _,lab,P,face,thru,depth,th=HO[key];s=Sk(name+' points',planeq(RIB) if face=='rib' else TOP)
    if custom:custom(s,P)
    else:
        seen={}
        for i,(x,y) in enumerate(P):s.pt(f'p{i}',(x-OX,y-OY));grid(s,[(f'p{i}',x-OX,y-OY)],seen)
    s.done();h=dict(HOLE=True,name=name,sk=s.n,thru=bool(thru),depth=depth,opp=face!='rib',n=len(P))
    if th:h.update(zip(('size','pitch','tpi','drill','major'),TH[th]))
    F.append(h)
def tabs(s,P):
    P=sorted(P,key=lambda p:-p[0])
    for i,(x,y) in enumerate(P):s.pt(f'p{i}',(x-OX,y-OY))
    s.dist('p0',ORIGIN,'#tabStart','HORIZONTAL');s.dist('p0',ORIGIN,mm(P[0][1]-OY),'VERTICAL')
    for i in range(1,6):s.dist(f'p{i-1}',f'p{i}','#tabPitch','HORIZONTAL');s.con('HORIZONTAL',f'p{i-1}',f'p{i}')
def spokes(s,c0,P,groups,start):
    """points on dimensioned circles, at dimensioned angles from a level line"""
    for g,(var_,idx) in enumerate(groups):
        r=math.dist(P[idx[0]],c0);s.circ(f'pc{g}',(c0[0]-OX,c0[1]-OY),2*r,True);s.con('COINCIDENT',f'pc{g}.center',start[0]);s.con('DIAMETER',f'pc{g}',None,qu('length',var_))
        for i in idx:
            q=(P[i][0]-OX,P[i][1]-OY);s.pt(f'p{i}',q);s.line(f's{i}',(c0[0]-OX,c0[1]-OY),q,True);s.con('COINCIDENT',f's{i}.start',start[0]);s.con('COINCIDENT',f's{i}.end',f'p{i}');s.con('COINCIDENT',f'p{i}',f'pc{g}')
def angle(s,a,b,x,A,B):
    s.cw=((B-A)%360)>180;s.con('ANGLE',a,b,qu('angle',x))
def rim(s,P):
    s.line('level',(0,0),(70,0),True);s.con('COINCIDENT','level.start',ORIGIN);s.con('HORIZONTAL','level');s.con('LENGTH','level',None,qu('length','70 mm'))
    A=[math.degrees(math.atan2(y-OY,x-OX))%360 for x,y in P]
    spokes(s,(OX,OY),P,[('#coverCircle',list(range(10))),('#coverCircle2',[10,11])],(ORIGIN,))
    o=sorted(range(12),key=lambda i:A[i]);print('rim angles',[round(A[i],2) for i in o])
    f=min(range(12),key=lambda i:min(A[i],360-A[i]));angle(s,'level',f's{f}','#coverTurn',0,A[f])
    k=o.index(f);o=o[k:]+o[:k]
    for a,b in zip(o,o[1:]):angle(s,f's{a}',f's{b}',f'{round((A[b]-A[a])%360,2):g} deg',A[a],A[b])
def bore4(s,P):
    c=(591.211-OX,73.05-OY);s.line('level',(0,0),(60,0),True);s.line('arm',(0,0),c,True);s.con('COINCIDENT','level.start',ORIGIN);s.con('HORIZONTAL','level');s.con('LENGTH','level',None,qu('length','60 mm'))
    s.con('COINCIDENT','arm.start',ORIGIN);s.con('LENGTH','arm',None,qu('length','1.147 in'));angle(s,'level','arm','15 deg',0,15)
    spokes(s,(591.211,73.05),P,[('1.465 in',[0,1,2,3])],('arm.end',))
    for i,(x,y) in enumerate(P):
        a=math.degrees(math.atan2(y-73.05,x-591.211));d=(a-15+180)%360-180;print('bore screw',round(a,2),round(d,2));angle(s,'arm',f's{i}',f'{abs(round(d,1)):g} deg',15,a)
tapped('TABS','Tab holes, 5 mm bored',tabs);tapped('RAIL','Rail holes, 10-32 tapped');tapped('EDGE','Edge holes, 10-32 tapped');tapped('SIX','Six holes, 6-32 tapped')
tapped('PADS','Pad holes, 10-32 tapped');tapped('BLIND_PAD','Blind pad hole, 10-32 tapped');tapped('SEAT','Square seat hole, 3-8-16 tapped');tapped('BORE_SCREWS','Bore screws, 8-32 tapped',bore4)
tapped('ANTENNA','Antenna hole, 10-32 tapped');tapped('RIM','Gearbox cover screws, 4-40 tapped',rim);tapped('LONG_COVER','Long cover screws, 4-40 tapped');tapped('LONG_THROUGH','Long cover through screws, 4-40 tapped')
tapped('SHORT','Short cover screws, 4-40 tapped');tapped('SMALL_COVER','Small cover screws, 4-40 tapped');tapped('STANDOFF','Standoff screws, 4-40 tapped');tapped('CORNER','Corner holes, 4-40 tapped');tapped('ANTENNA_SCREWS','Antenna screws, 4-40 tapped')
json.dump(F,open('part2.json','w'));print(len(F),'features')
for k,v in stats.items():print(k,'entities %d constraints %d point-dims %d free %d'%v)
import sys
if len(sys.argv)>1:
    L=[p for p in SH['COVER_POCKETS']['P'] if not(len(p)==8 and sum(len(q)==4 for q in p)==4 and all(min(abs(p[i][0]-p[(i+1)%8][0]),abs(p[i][1]-p[(i+1)%8][1]))<.003 for i in range(8) if len(p[i])==2))]
    q,c=square(L[1]);print('was',L[1]);print('now',[[round(v,3) for v in p] for p in q]);print(c)
    s=Sk('t');l=Loop(s,'a',[[v-(OX,OY)[i%2] for i,v in enumerate(p)] for p in q],[]);print(l.build(),l.solve())
    for c in s.C:print(c['constraintType'],[p.get('value') or p.get('expression') or 'O' for p in c['parameters']])
