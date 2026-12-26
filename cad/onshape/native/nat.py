import json,math
M=.001;F=[]
def en(p,e,v):return dict(btType='BTMParameterEnum-145',namespace='',enumName=e,value=v,parameterId=p)
def bo(p,v):return dict(btType='BTMParameterBoolean-144',value=v,parameterId=p)
def qu(p,x):return dict(btType='BTMParameterQuantity-147',isInteger=False,expression=x,parameterId=p)
def st(p,v):return dict(btType='BTMParameterString-149',value=v,parameterId=p)
def ql(p,*q):return dict(btType='BTMParameterQueryList-148',queries=list(q),parameterId=p)
def qs(s):return dict(btType='BTMIndividualQuery-138',queryStatement=None,queryString='query='+s+';')
def pick(fs):return {'PICK':fs}           # replaced with the picked entities when it runs
def region(n):return dict(btType='BTMIndividualSketchRegionQuery-140',queryStatement=None,filterInnerLoops=True,queryString='query=qSketchRegion(makeId("{{%s}}"), true);'%n,featureId='{{%s}}'%n,deterministicIds=[])
ORIGIN=qs('qCreatedBy(makeId("Origin"), EntityType.VERTEX)');TOP=qs('qCreatedBy(makeId("Top"), EntityType.FACE)');RIGHT=qs('qCreatedBy(makeId("Right"), EntityType.FACE)')
BODY='qBodyType(qEverything(EntityType.BODY), BodyType.SOLID)'
def feat(t,name,*p):F.append(dict(btType='BTMFeature-134',featureType=t,name=name,namespace='',parameters=list(p)))
def var(n,x,d=''):feat('assignVariable','###name = #value',en('mode','VariableMode','ASSIGNED'),en('variableType','VariableType','LENGTH'),st('name',n),qu('lengthValue',x),st('description',d))
class Sk:
    def __init__(s,name,plane=TOP):s.n=name;s.pl=plane;s.E=[];s.C=[];s.cw=False
    def line(s,i,a,b,con=False):
        L=math.dist(a,b);s.E.append(dict(btType='BTMSketchCurveSegment-155',entityId=i,startPointId=i+'.start',endPointId=i+'.end',startParam=0,endParam=L*M,isConstruction=con,geometry=dict(btType='BTCurveGeometryLine-117',pntX=a[0]*M,pntY=a[1]*M,dirX=(b[0]-a[0])/L,dirY=(b[1]-a[1])/L)))
    def arc(s,i,c,r,a0,a1):s.E.append(dict(btType='BTMSketchCurveSegment-155',entityId=i,startPointId=i+'.start',endPointId=i+'.end',centerId=i+'.center',startParam=math.radians(a0),endParam=math.radians(a1),isConstruction=False,geometry=dict(btType='BTCurveGeometryCircle-115',radius=r*M,xCenter=c[0]*M,yCenter=c[1]*M,xDir=1,yDir=0,clockwise=False)))
    def circ(s,i,c,d,con=False):s.E.append(dict(btType='BTMSketchCurve-4',entityId=i,centerId=i+'.center',isConstruction=con,geometry=dict(btType='BTCurveGeometryCircle-115',radius=d/2*M,xCenter=c[0]*M,yCenter=c[1]*M,xDir=1,yDir=0,clockwise=False)))
    def pt(s,i,c):s.E.append(dict(btType='BTMSketchPoint-158',entityId=i,x=c[0]*M,y=c[1]*M,isUserPoint=True,isConstruction=False))
    def con(s,t,a,b=None,*x):
        p=[st('localFirst',a)] if a else []
        if b is ORIGIN:p.append(ql('externalSecond',b))
        elif b:p.append(st('localSecond',b))
        if t in('RADIUS','DIAMETER'):p+=[qu('labelAngle','45 deg'),qu('labelDistance','12 mm')]
        if t=='ANGLE':p+=[bo('aligned',True),bo('clockwise',s.cw)]
        s.C.append(dict(btType='BTMSketchConstraint-2',constraintType=t,entityId=f'k{len(s.C)}',parameters=p+list(x)))
    def dist(s,a,b,x,d='MINIMUM'):s.con('DISTANCE',a,b,en('direction','DimensionDirection',d),qu('length',x))
    def done(s):F.append(dict(btType='BTMSketch-151',featureType='newSketch',name=s.n,namespace='',parameters=[ql('sketchPlane',s.pl)],entities=s.E,constraints=s.C))
def extrude(name,sk,op,depth,**k):
    p=[en('domain','OperationDomain','MODEL'),en('bodyType','ExtendedToolBodyType','SOLID'),en('operationType','NewBodyOperationType',op),ql('entities',region(sk)),en('endBound','BoundingType',k.get('end','BLIND')),qu('depth',depth),bo('oppositeDirection',k.get('opp',False))]
    if op!='NEW':p+=[bo('defaultScope',False),ql('booleanScope',pick(BODY))]
    feat('extrude',name,*p)
def hole(name,sk,size,pitch,drill,major,opp=True):
    feat('hole',name,bo('isV2',True),en('holeVersion','HoleVersion','V3'),en('threadStandard','ThreadStandard','ANSI'),bo('hasClearance',False),en('unitsSystem','UnitsSystem','INCH'),en('styleV2','HoleStyle','SIMPLE'),
     ql('locations',pick(f'qCreatedBy(makeId("{{{{{sk}}}}}"), EntityType.VERTEX)')),ql('scope',pick(BODY)),
     dict(btType='BTMParameterLookupTablePath-1419',lookupTablePath={'holeType':'Tapped','type':'Straight tap','size':size,'pitch':pitch,'fit':'None'},parameterId='ansiHoleTableEx'),
     bo('showThreadClassV2',False),bo('showTappedDepth',True),qu('holeDiameterV3',drill),en('startStyle','HoleStartStyle','PART'),en('endStyleV2','HoleEndStyleV2','THROUGH'),bo('oppositeDirection',opp),qu('majorDiameter',major),bo('isTappedThrough',True),bo('isMultiple',False))
# ---------------------------------------------------------------- the plate, origin at the 28 mm bore
var('thick','12.8 mm','Plate thickness, without the raised rib')
var('bodyHeight','4.7 in','Straight body, edge to rail')
var('endRadius','2.3 in','Round end, about the 28 mm bore')
var('tabStart','4 in','28 mm bore to the nearest tab hole')
var('tabPitch','2.4 in','Tab spacing')
var('gridStart','17 in','28 mm bore to the nearest ten-hole column')
var('gridPitch','1 in','Ten-hole spacing')
s=Sk('Plate outline');t=-65.51;b=t+119.38;R=58.42
A3=(R*.5,-R*math.sqrt(3)/2);A2=(A3[0]-(A3[1]-t)/math.tan(math.radians(30)),t);x4=-math.sqrt(R*R-b*b)
s.line('edge',(-491.95,t),A2);s.line('slant',A2,A3);s.arc('round',(0,0),R,-60,math.degrees(math.atan2(b,x4)))
s.line('rail',(x4,b),(-525.62,b));s.arc('corner1',(-525.62,b-37.45),37.45,90,180);s.line('end',(-563.07,b-37.45),(-563.07,5.61));s.arc('corner2',(-491.95,5.61),71.12,180,270)
ch=['edge','slant','round','rail','corner1','end','corner2']
for a,c in zip(ch,ch[1:]+ch[:1]):s.con('COINCIDENT',a+'.end',c+'.start')
s.con('COINCIDENT','round.center',ORIGIN)
for l in('edge','rail'):s.con('HORIZONTAL',l)
s.con('VERTICAL','end')
for a,c in(('slant','round'),('rail','corner1'),('corner1','end'),('end','corner2'),('corner2','edge')):s.con('TANGENT',a,c)
s.con('RADIUS','round',None,qu('length','#endRadius'));s.con('RADIUS','corner1',None,qu('length','37.45 mm'));s.con('RADIUS','corner2',None,qu('length','2.8 in'))
s.dist('edge','rail','#bodyHeight');s.dist('edge','round.center','65.51 mm');s.dist('end','round.center','563.07 mm')
s.con('ANGLE','edge','slant',qu('angle','30 deg'))
s.done();extrude('Plate',s.n,'NEW','#thick')
s=Sk('Tab');X=-101.6;h=9.48
s.line('base',(X+15.7,b),(X-15.7,b));s.line('left',(X-15.7,b),(X-5.1,b+h));s.line('tip',(X-5.1,b+h),(X+5.1,b+h));s.line('right',(X+5.1,b+h),(X+15.7,b));s.line('mid',(X,b),(X,b+h),True)
for a,c in(('base','left'),('left','tip'),('tip','right'),('right','base')):s.con('COINCIDENT',a+'.end',c+'.start')
s.con('HORIZONTAL','base');s.con('HORIZONTAL','tip');s.con('VERTICAL','mid');s.con('MIDPOINT',None,None,st('localMidpoint','mid.start'),st('localEntity1','base.start'),st('localEntity2','base.end'));s.con('MIDPOINT',None,None,st('localMidpoint','mid.end'),st('localEntity1','tip.start'),st('localEntity2','tip.end'))
s.dist('mid.start',ORIGIN,'#tabStart','HORIZONTAL');s.dist('mid.start',ORIGIN,'#bodyHeight - 65.51 mm','VERTICAL');s.dist('base','tip','9.48 mm');s.con('LENGTH','tip',None,qu('length','10.2 mm'));s.con('LENGTH','base',None,qu('length','31.4 mm'))
s.done();extrude('Tab body',s.n,'ADD','#thick')
feat('linearPattern','Six tabs',en('patternType','PatternType','FEATURE'),dict(btType='BTMParameterFeatureList-1749',featureIds=['{{Tab body}}'],parameterId='instanceFunction'),ql('directionOne',RIGHT),qu('distance','#tabPitch'),qu('instanceCount','6'),bo('oppositeDirection',True),bo('fullFeaturePattern',True))
feat('fillet','Tab roots',en('filletType','FilletType','EDGE'),ql('entities',pick('qSubtraction(qEdgeConvexityTypeFilter(qParallelEdges(qOwnedByBody(%s, EntityType.EDGE), vector(0, 0, 1)), EdgeConvexityType.CONCAVE), qContainsPoint(qEverything(EntityType.EDGE), vector(-22.6070, 53.87, 5)*millimeter))'%BODY)),bo('tangentPropagation',True),qu('radius','0.5 in'))
s=Sk('28 mm bore');s.circ('c',(0,0),27.85);s.con('COINCIDENT','c.center',ORIGIN);s.con('DIAMETER','c',None,qu('length','27.85 mm'));s.done();extrude('28 mm bore cut',s.n,'REMOVE','25 mm',end='THROUGH_ALL')
for nm,r,ang,d,rx in(('19 mm bore',1.147*25.4,15,19,'1.147 in'),('16 mm bore',1.985*25.4,164.1,16,'1.985 in')):
    s=Sk(nm);s.cw=ang>90;c=(r*math.cos(math.radians(ang)),r*math.sin(math.radians(ang)));sg=1 if ang<90 else -1
    s.line('level',(0,0),(sg*60,0),True);s.line('arm',(0,0),c,True);s.circ('c',c,d)
    s.con('COINCIDENT','level.start',ORIGIN);s.con('COINCIDENT','arm.start',ORIGIN);s.con('COINCIDENT','arm.end','c.center');s.con('HORIZONTAL','level')
    s.con('LENGTH','level',None,qu('length','60 mm'));s.con('LENGTH','arm',None,qu('length',rx));s.con('ANGLE','level','arm',qu('angle',f'{ang if ang<90 else round(180-ang,2):g} deg'));s.con('DIAMETER','c',None,qu('length',f'{d} mm'))
    s.done();extrude(nm+' cut',s.n,'REMOVE','25 mm',end='THROUGH_ALL')
s=Sk('Ten-hole grid')
for j in(0,1):
    for i in range(5):s.pt(f'p{j}{i}',(-431.8-25.4*i,-21.84-25.4*j))
s.dist('p00',ORIGIN,'#gridStart','HORIZONTAL');s.dist('p00',ORIGIN,'21.84 mm','VERTICAL')
for j in(0,1):
    for i in range(1,5):s.con('HORIZONTAL',f'p{j}{i-1}',f'p{j}{i}')
for i in range(5):s.con('VERTICAL',f'p0{i}',f'p1{i}')
for i in range(1,5):s.dist(f'p0{i-1}',f'p0{i}','#gridPitch','HORIZONTAL')
s.dist('p00','p10','#gridPitch','VERTICAL');s.done()
hole('Ten holes, 10-32 tapped',s.n,'#10','32 tpi (UNF)','0.159 in','0.19 in')
json.dump(F,open('part1.json','w'));print(len(F),[f['name'] for f in F],len(json.dumps(F)))
