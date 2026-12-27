"""Portivo A1 • captive lead   •   mm, XY origin at PCB lower left, +Z toward lid.
Python 3.12 / build123d 0.15.
Run in a separate export folder. STL files are in print orientation.
"""
import build123d as b
from build123d import Pos
import re
W,H = 114.,70.
wall,gap,corner = 2.,.45,3.5
# Keep additional clearance at the square corners of the PCB.
inner_corner = .75
floor,bottom,board,roof,top = 2.0,5.8,1.6,23.,25.4
seam=5.55
# Openings in assembly coordinates (x, y, cutter length, cutter width, lip, lintel).
# J1 and J4 need relief below the split line for full plug insertion.
c_width, c_lip = 15.0, 4.6
openings={
    "J1": (-1,34.5,6,c_width,c_lip,13.6),
    "J2": (19,-1,17.5,6,seam,16.25),
    "J3": (42,-1,17.5,6,seam,16.25),
    "J4": (64,-1,c_width,6,c_lip,13.6),
    "J5": (W+1,34,6,29.8,seam,11.75),
    "J6": (-1,52.745,6,17.8,seam,22.1)
}
holes=[(4,4),(W-4,4),(4,H-4),(W-4,H-4)]
pilot=2.15
ink="#1b1e22"
def block(x,y,z,l,w,h):
    return Pos(x,y,z+h/2)*b.Box(l,w,h)
def cyl(x,y,z,r,h):
    return Pos(x,y,z+h/2)*b.Cylinder(r,h)
def shell(z,h,extra,r):
    s=block(W/2,H/2,z,W+2*extra,H+2*extra,h)
    return b.fillet(s.edges().filter_by(b.Axis.Z),r)
def slot(x,y,z,l,w,h):
    return Pos(x,y,z)*b.extrude(b.SlotOverall(l,w),amount=h)
# Grid lettering. Each stroke and counter is at least one printer cell.
glyph={
'A':"1111/1001/1001/1111/1001/1001/1001",
'P':"1111/1001/1001/1111/1000/1000/1000",
'C':"1111/1000/1000/1000/1000/1000/1111",
'L':"1000/1000/1000/1000/1000/1000/1111",
'N':"10001/11001/11101/10101/10111/10011/10001",
'S':"1111/1000/1000/1111/0001/0001/1111",
'D':"11110/10011/10001/10001/10001/10011/11110",
'1':"010/110/010/010/010/010/111",
'2':"1111/0001/0001/1111/1000/1000/1111",
}
def cutwords(s,t,x,y,size,angle=0):
    fonts=[glyph[c].split('/') for c in t]
    offset=-(sum(len(rows[0])+1 for rows in fonts)-1)*size/2
    for rows in fonts:
        strips=[]
        for row,bits in enumerate(rows):
            for m in re.finditer("1+",bits):
                strips.append(block(offset+size*(m.start()+m.end())/2,(3-row)*size,top-.6,(m.end()-m.start())*size,size,.9))
        cutter=strips[0].fuse(*strips[1:])
        s-=Pos(x,y)*b.Rot(Z=angle)*cutter
        offset+=size*(len(rows[0])+1)
    return s
# Split housing for the factory-terminated USB-C plug. Dimensions are
# a fit target in millimetres, not a measurement of a specific cable.
yc,zc=34.5,9.13
shoulder=19.65
length=shoulder+7.35
def carrier(cap):
    # Four-sided capture of the moulded grip, no radial squeeze on the wire.
    z,h=(zc,6.2) if cap else (0,zc)
    v=block((-length-2.25)/2,yc,z,length-2.25,18,h)
    v=b.fillet(v.edges().filter_by(b.Axis.Z),1.25)
    v-=block(-shoulder/2+.2,yc,zc-4.15,shoulder+.4,14.6,8.3)
    v-=Pos(-shoulder-3,yc,zc)*b.Rot(Y=90)*b.Cylinder(3.35,10)
    for y in (yc-5.95,yc+5.95):
        v-=cyl(-shoulder-3.65,y,z-.1 if cap else 1.6,1.16 if cap else .86,h+.2)
        if cap:v-=cyl(-shoulder-3.65,y,zc+4.4,2.15,2.2)
    if not cap:v-=block(-1.2,yc,seam-.15,4.2,22,8)
    if cap:
        # Clear the outer face of the main lid.
        v-=block(-1.2,yc,zc-.1,3.2,22,8)
    v.label='CableCap' if cap else 'Cradle'
    v.color=b.Color(ink)
    return v

def lead():
    # 150 mm nominal tip to tip, external cable envelope for fit checks.
    def rounded(x,l,w,h,r):
        q=block(x,yc,zc-h/2,l,w,h)
        return b.fillet(q.edges().filter_by(b.Axis.X),r)
    grip=rounded(-10.25,18,13.6,7.6,2)
    grip+=rounded(-128.15,18,13.6,7.6,2)
    grip+=Pos(-69.2,yc,zc)*b.Rot(Y=90)*b.Cylinder(1.85,100.1)
    for x in (-22.65,-115.75):
        grip+=Pos(x,yc,zc)*b.Rot(Y=90)*b.Cylinder(2.8,7)
    grip.color=b.Color('#232528');grip.label='Cable'
    tip=rounded(-140.45,6.8,8.25,2.4,1.18)-rounded(-141,6.5,7.65,1.8,.88)
    tip.color=b.Color('#bbbbbc');tip.label='PC plug'
    # Inner metal mating surfaces omitted for PCB clearance checks.
    return b.Compound(children=[grip,tip])

def make_base():
    s=shell(0,seam,wall+gap,corner)-shell(floor,seam,gap,inner_corner)
    for x,y in holes:
        s+=cyl(x,y,floor-.1,3.62,bottom-floor+.1)
        s-=cyl(x,y,-.2,1.46,bottom+1)
        s-=cyl(x,y,-.2,2.76,2.45)
    for x,y,l,w,lip,end in openings.values():
        if lip < seam:
            s-=block(x,y,lip,l,w,seam+.2-lip)
    # Vented under the controller and regulator.
    for i in range(8):
        s-=slot(38,17+i*3.8,-.5,19,1.6,3)
    s+=carrier(False)
    s.label="Base";s.color=b.Color(ink)
    return s
def make_cover():
    s=shell(seam,top-seam,wall+gap,corner)-shell(seam-.2,roof-seam+.2,gap,inner_corner)
    for x,y in holes:
        z=bottom+board+.15
        s+=cyl(x,y,z,3.2,roof-z+.1)
        s-=cyl(x,y,z-.1,pilot/2,12.1)
    for x,y,l,w,lip,end in openings.values():
        s-=block(x,y,seam-.2,l,w,end-seam+.2)
    for i in range(12):
        s-=Pos(19+3.7*i,54,roof-.5)*b.Rot(Z=65)*b.extrude(b.SlotOverall(12.5,1.65),amount=4)
    for t,x,y,a in [('A1',19,5,0),('A2',42,5,0),('C',64,5,0),('PC',4.5,34.5,90),('LAN',4.5,52,90),('SD',110,34,-90)]:
        s=cutwords(s,t,x,y,.9,a)
    s.label="Cover";s.color=b.Color(ink)
    return s

if __name__=='__main__':
    assert inner_corner - 2**.5*(inner_corner-gap) > .30
    assert floor < c_lip < seam < bottom
    # Nominal 14 x 8 mm Type-C overmould, not a universal plug envelope.
    c_axis = bottom + board + 1.73
    for key in ("J1", "J4"):
        *_,lip,end = openings[key]
        assert c_axis - 4 > lip and c_axis + 4 < end and c_width > 14
    base, cover = make_base(), make_cover()
    cap=carrier(True)
    for label,part in [('Base',base), ('Cover',cover), ('CableCap',cap)]:
        assert part.is_valid and len(part.solids())==1
        print(label, part.bounding_box(), flush=True)
        b.export_step(part,label+'.step')
        orient = b.Pos(0,H,top)*b.Rot(X=180) if label=='Cover' else b.Pos(0,0,0)
        if label=="CableCap":orient=b.Pos(0,H,zc+6.2)*b.Rot(X=180)
        b.export_stl(orient*part,label+'.stl',tolerance=.025,angular_tolerance=.12)
    assembly=b.Compound(children=[base,cover,cap])
    assembly.label='Enclosure'
    b.export_step(assembly,'Korpus.step')

    cable=lead()
    for i,p in enumerate([base,cover,cap,cable]):
        for q in [base,cover,cap,cable][:i]:
            meet=p & q
            assert not meet or meet.volume<1e-5,(i,meet.volume)
    b.export_step(b.Compound(children=[assembly,cable]),'Portivo.step')
    print('Nominal cable envelope, cap, cover, base: no solid overlap')
