# Дева 111. Восстановление только в отдельном фоновом процессе Blender.
# blender -b --factory-startup --python-exit-code 1 -P rebuild111.py -- INPUT_DIR NEW_FILE.blend
from pathlib import Path
import sys
import bpy
if not bpy.app.background:
    raise RuntimeError("Run from the command line in a separate background instance.")
import numpy as np
G=np.array([-0.074442, -0.069959, -0.065812, -0.061949, -0.058351, -0.054971, -0.051805, -0.048825, -0.046018, -0.043373, -0.040878, -0.038524, -0.036303, -0.034208, -0.032237, -0.030378, -0.02863, -0.026987, -0.025438, -0.023985, -0.022616, -0.021338, -0.020149, -0.01903, -0.017979, -0.016986, -0.016077, -0.015215, -0.0144, -0.013629, -0.012914, -0.012224, -0.011563, -0.010938, -0.010331, -0.009737, -0.009158, -0.008589, -0.008014, -0.00745, -0.006867, -0.006288, -0.00568, -0.005067, -0.004426, -0.003764, -0.003074, -0.002356, -0.001604, -0.00081, 0.0, 0.000882, 0.001784, 0.002736, 0.003739, 0.004783, 0.005874, 0.007021, 0.008219, 0.009458, 0.010773, 0.01212, 0.013537, 0.015007, 0.016533, 0.018112, 0.019761, 0.021461, 0.023217, 0.025047, 0.02693, 0.028874, 0.030885, 0.032965, 0.035102, 0.037307, 0.039586, 0.041935, 0.044352, 0.046841, 0.04941, 0.05206, 0.05479, 0.057605, 0.060509, 0.063507, 0.066606, 0.069807, 0.073123, 0.076562, 0.080122, 0.083824, 0.08768, 0.091705, 0.095912, 0.100315, 0.104955, 0.109835, 0.115029, 0.120571, 0.126619])
prof=np.array([-0.068986, -0.056751, -0.044456, -0.032128, -0.019792, -0.007475, 0.004799, 0.017003, 0.029111, 0.041083, 0.052886, 0.064472, 0.07577, 0.086712, 0.097203, 0.107105, 0.116296, 0.124642, 0.132023, 0.138476, 0.144146, 0.149288, 0.154235, 0.159244, 0.164455, 0.169852, 0.175303, 0.180549, 0.185232, 0.188862, 0.190734, 0.190146, 0.186414, 0.179017, 0.168115, 0.154185, 0.137891, 0.120049, 0.101283, 0.082117, 0.063065, 0.044654, 0.027567, 0.012517, 0.00028, -0.008328, -0.012955, -0.013521, -0.010231, -0.003829, 0.004922, 0.015268, 0.026407, 0.037648, 0.048276, 0.057616, 0.065049, 0.070042, 0.072521, 0.072689, 0.070963, 0.067962, 0.064184, 0.060016, 0.055761, 0.051647, 0.047906, 0.044762, 0.042454, 0.04123, 0.041179, 0.042251, 0.044199, 0.046498, 0.048502, 0.049475, 0.048859, 0.046319, 0.041742, 0.035376, 0.027537, 0.018567, 0.008876, -0.001165, -0.011157, -0.020678, -0.029295, -0.036526, -0.042037, -0.045589, -0.047073, -0.046712, -0.044833, -0.041829, -0.038147, -0.034074, -0.029709, -0.024959, -0.019551, -0.013088, -0.005246, 0.004217, 0.01543, 0.02822, 0.042289, 0.057203, 0.072354, 0.08704, 0.100332, 0.111228, 0.118696, 0.121815, 0.12048, 0.115101, 0.106471, 0.095717, 0.083733, 0.07121, 0.058666, 0.046446, 0.034841, 0.024072, 0.014371, 0.006019, -0.000804, -0.005954, -0.009378, -0.011341, -0.012301, -0.012964, -0.014202, -0.016834, -0.021545, -0.02854, -0.037696, -0.04864, -0.060703, -0.073186, -0.085266, -0.096038, -0.104533, -0.109698, -0.110933, -0.107986, -0.100971, -0.090606, -0.077627, -0.062719, -0.04658, -0.029716, -0.012539, 0.004574, 0.021284, 0.037194, 0.0519, 0.06491, 0.075592, 0.083467, 0.08815, 0.089463, 0.08782, 0.083859, 0.078375, 0.072256, 0.066205, 0.060788, 0.056346, 0.05305, 0.050903, 0.04963, 0.048807, 0.04787, 0.046268, 0.043606, 0.039686, 0.034656, 0.028846, 0.022749, 0.016974, 0.012152, 0.008968, 0.007933, 0.009435, 0.01373, 0.020654, 0.029913, 0.041092, 0.05357, 0.066753, 0.080006, 0.092639, 0.103881, 0.112763, 0.118456, 0.120311, 0.118009, 0.112015, 0.103026, 0.091802, 0.079132, 0.065554, 0.051451, 0.037134, 0.022836, 0.008787, -0.004784, -0.017609, -0.029309, -0.039481, -0.047615, -0.053066, -0.055417, -0.054405, -0.050003, -0.042735, -0.033235, -0.022151, -0.010118, 0.002453, 0.015298])

def dot3(a,b):
    return np.einsum('ij,ij->i',a,b)
def length(a):
    return np.sqrt(dot3(a,a))
def unit(a):
    return a/np.maximum(length(a)[:,None],1.e-16)
def fnor(p,f):
    return np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]])
def fade(a,b,x):
    r=np.clip((x-a)/(b-a),0,1)
    return r*r*(3.-2*r)
def setup(v,f,m,name):
    n=len(v)
    eligible=np.ones(n,bool);eligible[f[m==0]]=False
    danger=np.zeros(n,bool);danger[f[m>=2]]=True
    inside=np.zeros(n,bool);sw=np.zeros(n,'f');tex=sw.copy()
    if name=='k':
        x,y,z=v.T
        guide=np.interp(x,[-13,-12,-10,-9,-8,-7,-6,-5,-4,-3,-2,-1,0,1,2,3,4,5,6,7,8,9,10,12,13],[16.18,16.54,17.29,17.62,17.82,18.02,18.15,18.24,18.32,18.39,18.44,18.49,18.54,18.56,18.58,18.57,18.50,18.40,18.24,18.02,17.76,17.45,17.07,16.44,16.15])
        t=np.arctan2(y-guide+.4,6.1-z)*3.42
        sw=(fade(12.1,9.3,np.abs(x))*fade(-4.3,-2.8,t)*fade(.12,-.48,t)*fade(13.45,14.45,y)*fade(5.85,4.7,z)).astype('f')
        inside=(sw>.02)&eligible
        tex=np.interp(t+1.49-.0009*x*x,np.arange(len(prof))*.02-2.,prof).astype('f')
        danger|=inside
    # surface propagation, excluding any vertex shared with a protected face
    danger &=eligible
    flags=eligible[f].any(1)
    g=f[flags]
    src=g.ravel();dst=np.roll(g,-1,axis=1).ravel()
    take=eligible[src];src=src[take];dst=dst[take]
    del g,take
    w=np.zeros(n,'f')
    for s in range(0,len(src),500000):
        sl=slice(s,s+500000)
        t=length(v[src[sl]]-v[dst[sl]])
        w0=1/np.maximum(.022,t)
        if s==0:ew=np.empty(len(src),'f')
        ew[sl]=w0
    count=np.bincount(src,ew,minlength=n)
    ew/=np.maximum(count[src],1.e-5)
    def avg(a):
        return np.bincount(src,ew*a[dst],minlength=n).astype('f')
    base=danger.astype('f')
    base=.48*base+.52*avg(base)
    base=.37*base+.63*avg(base)
    base=.28*base+.72*avg(base)
    base=.34*base+.66*avg(base)
    influence=fade(.018,.268,base)
    influence=np.maximum(influence,.46*danger)*eligible
    # Start at unmodified adjacent vertices to fade the edges
    mix=avg(eligible.astype('f'))
    influence*=.37+.63*mix
    influence=np.maximum(influence,sw*eligible)
    influence[influence<.025]=0.
    return eligible,inside,influence,tex,sw,src,dst,ew
def solve(v,f,m,name):
    allowed,inside,weight,tex,sw,a,b,ew=setup(v,f,m,name)
    ids=np.flatnonzero(allowed).astype('i')
    n=len(v)
    def avg(x):
        return np.bincount(a,ew*x[b],minlength=n).astype('f')
    def repeat(x,count):
        y=x.copy()
        for i in range(count):
            z=avg(y)
            y[ids]=.29*y[ids]+.71*z[ids]
        return y
    def shell(p):
        fa=fnor(p,f)
        scale=np.maximum(length(fa),1.e-11)
        fa/=np.sqrt(scale[:,None])
        return unit(np.column_stack([np.bincount(f.ravel(),np.repeat(a,3),minlength=n).astype('f') for a in fa.T]))
    # use a local smooth normal field and the high frequency surface signal
    # across each groove to locate the crest of the replacement profile
    norm=shell(v)
    normal=unit(np.column_stack([repeat(x,6) for x in norm.T]))
    q=np.column_stack([repeat(x,3) for x in v.T])
    mid=np.column_stack([repeat(x,10) for x in q.T])
    high=dot3(v-mid,normal)
    ref=repeat(high,9)
    center=repeat(high,2)-ref
    amplitude=np.sqrt(np.maximum(repeat(center*center,8),0))
    phi=.5+.5*center/np.maximum(.019,1.52*amplitude)
    donor=np.interp(phi,np.arange(len(G))*.01,G).astype('f')
    donor=repeat(donor,2)
    donor-=repeat(donor,10)
    donor*=np.minimum(1.,amplitude/.027)
    # inside is directly wrapped around the old arc in the same coordinates
    diff=ref+donor*.82-high
    diff=diff*(1-sw)+sw*(ref*.28+tex*.48-high)
    tang=q-v
    orig=dot3(tang,normal)
    tang-=orig[:,None]*normal
    delta=normal*np.clip(diff,-.185,.14)[:,None]+.59*tang
    # Blend movements along the same surface
    delta=delta*weight[:,None]
    p=v+delta
    p[~allowed]=v[~allowed]
    def relax(p):
        for i in range(5):
            for j in range(3):
                x=p[:,j]
                x+=weight*.42*(avg(x)-x)
        return p
    p=relax(p)
    if name=='k':
        ix=np.where((sw>0)&(weight>0))[0]
        u=(sw[a]>0)
        aa=a[u];bb=b[u];ee=ew[u]
        weight2=sw[ix,None]
        # Fair the inner band continuously between the protected boundaries.
        y=v.copy()
        for i in range(32):
            for j in range(3):
                x=y[:,j]
                x[ix]+=.68*sw[ix]*(np.bincount(aa,ee*x[bb],minlength=n)[ix]-x[ix])
        nr=shell(y)
        y[ix]+=nr[ix]*tex[ix,None]*.60
        p[ix]+=(y[ix]-p[ix])*weight2
        for i in range(4):
            for j in range(3):
                x=p[:,j]
                x[ix]+=.51*sw[ix]*(np.bincount(aa,ee*x[bb],minlength=n)[ix]-x[ix])
        p[~allowed]=v[~allowed]
    return p,inside,weight

def limit(v,p,f,w):
    # Restore a positive signed area and orientation with local projections
    # onto the unmodified normal. Frozen vertices never receive corrections.
    free=(w>0)
    inv=np.flatnonzero(free[f].any(1))
    def bad_subset(ids,cut):
        ff=f[ids]
        x=fnor(v,ff);y=fnor(p,ff)
        return ids[dot3(x,y)<cut*np.maximum(dot3(x,x),length(x)*length(y))]
    rr=bad_subset(inv,.36)
    for it in range(5):
        if not len(rr):break
        affected=np.zeros(len(v),bool);affected[f[rr]]=1
        src=np.flatnonzero(affected[f].any(1))
        ff=f[src];raw=fnor(v,ff);A=length(raw)
        un=unit(raw)
        for k in range(10):
            y=fnor(p,ff)
            miss=.37*np.maximum(A,length(y))-dot3(y,un)
            use=np.flatnonzero(miss>0)
            if not len(use):break
            faces=ff[use]
            pt=p[faces]
            grad=np.cross(pt[:,[1,2,0]]-pt[:,[2,0,1]],un[use,None,:])
            grad*=free[faces][...,None]
            den=np.maximum(np.einsum('ijk,ijk->i',grad,grad),1.e-19)
            vec=grad*(miss[use]/den)[:,None,None]
            ids,i,count=np.unique(faces.ravel(),return_inverse=True,return_counts=True)
            disp=np.column_stack([np.bincount(i.ravel(),q.ravel()) for q in vec.reshape(-1,3).T])/count[:,None]
            p[ids]+=disp*np.minimum(1.03,.026/(1.e-9+length(disp)))[:,None]
        affected[ff]=1
        rr=bad_subset(np.flatnonzero(affected[f].any(1)),.22)
    # final fallback for vertices on slivers
    for k in range(26):
        if not len(rr):break
        affected=np.zeros(len(v),bool);affected[f[rr]]=1
        src=np.flatnonzero(affected[f].any(1))
        p[affected]=v[affected]+(.55 if k<6 else 0.)*(p[affected]-v[affected])
        rr=bad_subset(src,.08)
    if len(rr):raise ValueError(('unstable faces',len(rr)))
    return p

def disc(v):
    x,y,z=(v-np.array([5.30,-25.70,11.30],'f')).T
    r=np.hypot(.952*x+.305*y-.30,.013*x-.041*y+.999*z-.36)
    return 1-fade(7.43,7.99,r)*fade(-3.00,-2.36,.305*x-.951*y-.043*z)

def medallion(v):
    x,y,z=(v-np.array([5.30,-25.70,11.30],'f')).T
    r=np.hypot(.952*x+.305*y-.30,.013*x-.041*y+.999*z-.36)
    return 1-fade(7.96,7.46,r)*fade(-3.1,-2.36,.305*x-.951*y-.043*z)
def finale(v,p,f):
    w=medallion(v)
    im=w<1
    p[im]=v[im]+(p[im]-v[im])*w[im,None]
    g=f[im[f].any(1)]
    select=(w>0)&(w<1)&np.any(p!=v,1)
    g=g[select[g].any(1)]
    if len(g):
        p=limit(v,p,g,select.astype('f'))
    assert np.array_equal(p[w==0],v[w==0])
    return p

def sockets(v,p,f):
    x,y,z=(v-np.array([5.30,-25.70,11.30],'f')).T
    dx=abs(.952*x+.305*y+.24)
    dz=abs(.013*x-.041*y+.999*z-.64)
    depth=.305*x-.951*y-.043*z
    blend=1-fade(4.44,3.98,dx)*fade(2.42,1.98,dz)*fade(-5.65,-4.65,depth)
    a=blend<1
    p[a]=v[a]+(p[a]-v[a])*blend[a,None]
    g=f[a[f].any(1)]
    select=(blend>0)&(blend<1)&np.any(p!=v,1)
    g=g[select[g].any(1)]
    if len(g):
        p=limit(v,p,g,select.astype('f'))
    assert np.array_equal(p[blend==0],v[blend==0])
    print("socket vertices",int((blend==0).sum()))
    return p

import numpy as np, base64, lzma,hashlib
def hasharr(val):
    return hashlib.sha256(val.tobytes()).hexdigest()
def decode(raw):
    return lzma.decompress(base64.b64decode(raw))
def m109(data,m):
    r=np.unpackbits(np.frombuffer(decode(data),'B')).reshape(2,-1)
    first,second=[a[:len(m)].astype(bool) for a in r]
    return np.r_[m[second]*first[second],np.zeros(39756,'B')]
def patch(a,p):
    raw=decode(a)
    k=(len(p)+7)//8
    mask=np.unpackbits(np.frombuffer(raw[:k],'B'))[:len(p)].astype(bool)
    diff=np.frombuffer(raw[k:],'B').reshape(4,-1).T.copy().ravel().view('<u4').reshape(3,-1).T
    pos=np.cumsum(diff,axis=0,dtype='<u4').view('<f4')
    p[mask]=pos
    return p
def colors(v,f,p,c,inside):
    change=np.any(p!=v,1)
    faces=change[f].any(1)
    L=np.int32(c>0);L[faces]=2
    L[c==2]=2
    L[faces&inside[f].any(1)]=3
    return L
def checked(nm,v,f,m,c,p,inside):
    assert np.isfinite(p).all()
    active=(v!=p).any(1)
    assert not active[f[m==0]].any()
    assert length(p[active]-v[active]).max()<.5
    for j in range(0,len(f),180000):
        z=f[j:j+180000];u=z[active[z].any(1)]
        if len(u):
            a=fnor(v,u);b=fnor(p,u)
            assert np.all(dot3(a,b)>0)
    colors1=colors(v,f,p,c,inside)
    print(nm,active.sum(),np.bincount(colors1),hasharr(p)[:24],hasharr(np.rint(p*10000).astype('i'))[:20])
    return colors1

import bpy,mathutils,numpy as np,hashlib
SCENE='111 • Дева • Рельеф прядей'
def readobj(ob,meshonly=False):
    me=ob.data
    assert me.shape_keys is None and not ob.modifiers and ob.matrix_world.is_identity
    m=np.empty(len(me.polygons),'i');me.polygons.foreach_get('material_index',m)
    if meshonly:return m.astype('B')
    v=np.empty((len(me.vertices),3),'f');me.vertices.foreach_get('co',v.ravel())
    f=np.empty((len(m),3),'i');me.polygons.foreach_get('vertices',f.ravel())
    return v,f,m.astype('B')
def setview(sc1,live):
    for screen in ([bpy.context.screen] if live else bpy.data.screens):
        for a in screen.areas:
            if a.type!='VIEW_3D':continue
            sp=a.spaces.active;rv=sp.region_3d
            sp.overlay.show_overlays=False;sp.show_gizmo=True
            sp.clip_start=.025;sp.clip_end=1600;sp.lens=50
            rv.view_perspective='ORTHO'
            az,el=np.radians([17,32])
            sa,ca,se,ce=np.sin(az),np.cos(az),np.sin(el),np.cos(el)
            r=mathutils.Matrix([[ca,sa,0],[-se*sa,se*ca,ce],[ce*sa,-ce*ca,se]]).transposed()
            rv.view_location=(-2,-1.7,36.5)
            rv.view_rotation=r.to_quaternion()
            rv.view_distance=(85./1.44*max(1.0,a.width/max(a.height,1))) if live else 119.
            sh=sp.shading;sh.type='SOLID';sh.light='STUDIO';sh.color_type='VERTEX'
            sh.show_specular_highlight=False;sh.show_cavity=False
            sh.background_type='VIEWPORT';sh.background_color=(.014,.022,.035)
            a.tag_redraw()
def markpoints(p,f,v,c,inside):
    n=len(p)
    tag=(v!=p).any(1)
    hair=np.zeros(n,bool);hair[f[c==1]]=1
    old=np.zeros(n,bool);old[f[c==2]]=1
    # Shade moved vertices by amount of local change, while retaining a
    # polygon-level material flag even at the edge of a transition.
    rgb=np.zeros((n,4),'f');rgb[:]=[.426,.484,.559,1.]
    teal=np.array([.038,.329,.32],'f');ochre=np.array([1.,.303,.042],'f')
    rgb[hair,:3]=teal
    a=f.ravel();b=np.roll(f,-1,axis=1).ravel()
    deg=np.maximum(np.bincount(a,minlength=n),1)
    mix=tag.astype('f')
    for _ in range(3):mix=(.26*mix+.74*np.bincount(a,mix[b],minlength=n)/deg).astype('f')
    dense=(.27+.73*fade(.33,.9,mix[tag]))[:,None]
    rgb[tag,:3]=teal+(ochre-teal)*dense
    rgb[old,:3]=ochre
    rgb[inside&tag,:3]=[1.,.12,.33]
    return rgb
def create111(obs,live):
    existing=bpy.context.scene
    assert not bpy.data.scenes.get(SCENE)
    if live:assert existing.name=='109 • Новый рельеф косы' and bpy.context.mode=='OBJECT'
    sc1=bpy.data.scenes.new(SCENE) if live else existing
    sc1.name=SCENE
    sc1.unit_settings.system='METRIC';sc1.unit_settings.scale_length=.001
    sc1.unit_settings.length_unit='MILLIMETERS'
    sc1.view_settings.view_transform='Standard'
    mats=[]
    for name,color in [('Конструкция и лицо',(.426,.484,.559)),('Исходные пряди',(.038,.329,.32)),('Новый рельеф',(1.,.303,.042)),('Изнутри у педали',(1.,.12,.33))]:
        ma=bpy.data.materials.new('111 • '+name);ma.diffuse_color=(*color,1.);ma.roughness=.8
        mats.append(ma)
    for nm in ['h','k']:
        v,f,c,p,col,inside=obs[nm]
        label='111 • '+('Голова • Пряди' if nm=='h' else 'Коса • Внутренняя кромка')
        me=bpy.data.meshes.new(label)
        me.vertices.add(len(p));me.vertices.foreach_set('co',np.ascontiguousarray(p,'f').ravel())
        me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel())
        me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,3,dtype='i'))
        me.update(calc_edges=True)
        for ma in mats:me.materials.append(ma)
        me.polygons.foreach_set('material_index',col.astype('i'))
        me.polygons.foreach_set('use_smooth',np.ones(len(f),bool))
        rgba=markpoints(p,f,v,c,inside)
        att=me.color_attributes.new(name='Рельеф 111',type='BYTE_COLOR',domain='POINT')
        att.data.foreach_set('color',rgba.ravel());me.color_attributes.active_color=att
        me.update()
        ob=bpy.data.objects.new(label,me)
        sc1.collection.objects.link(ob)
        ob['Новые пряди']='Оранжевый. Яркость снижается на переходах к исходным прядям.'
        ob['Внутри']='Розовый. Внутренний край у педали.'
        ob['Проверка']='Оценка сетки. Нужна физическая проба.'
        if nm=='h':act=ob
    sc1.view_layers[0].objects.active=act
    if live:bpy.context.window.scene=sc1
    for ob in sc1.objects:ob.select_set(False)
    setview(sc1,live)
    print(sc1.name,len(sc1.objects))


def reconstruct():
    base,out=map(lambda s:Path(s).resolve(),sys.argv[sys.argv.index('--')+1:])
    assert not out.exists() and out.suffix=='.blend'
    original=base/'Deva-105-Hair-360.blend'
    accepted=base/'Deva-109-Relief.blend'
    assert original.is_file() and accepted.is_file()
    data=Path(__file__).with_name('relief111.b64').read_text().strip()
    assert hashlib.sha256(data.encode()).hexdigest()=='06260487da0c4cd891e3893045f4631793ab7b2a0bc7c33ea09d03230d01c259'
    bpy.ops.wm.read_factory_settings(use_empty=True)
    with bpy.data.libraries.load(str(original),link=False) as (src,dst):
        dst.objects=['105 • Волосы • Расчёт сечений','105 • Коса • Сверена с отпечатком']
    h,k=dst.objects
    with bpy.data.libraries.load(str(accepted),link=False) as (src,dst):
        dst.objects=['109 • Коса • Пряди по образцу']
    braid=dst.objects[0]
    parts={}
    for nm,ob in [('k',braid),('h',h)]:
        v,f,mat=readobj(ob)
        if nm=='k':
            assert hasharr(np.rint(v*10000).astype('i')).startswith('9ca5fe87d630033730a2')
            assert hasharr(f).startswith('2f2e5fc4e77f9d08949f') and hasharr(mat).startswith('c4ede27af21a977489d6')
            old=readobj(k,True)
            assert hasharr(old).startswith('f3707e1315da4a7e0d30')
            m=m109(data[259912:277536],old);c=mat
        else:
            assert hasharr(v).startswith('cf94b94a37f500e1a84d') and hasharr(f).startswith('2c1bc208b18b5597782b')
            assert hasharr(mat).startswith('54de4391cc5af79a5f0a')
            m=mat;c=np.uint8(m!=0)
        pp,inside,weight=solve(v,f,m,nm)
        nominal=limit(v,pp,f,weight).astype('f')
        if nm=='k':
            a=disc(v);st=a<1;nominal[st]=v[st]+(nominal[st]-v[st])*a[st,None]
        # Fixed seam guards and the precomputed dihedral-constrained vertex positions.
        p=patch(data[277536:] if nm=='k' else data[:259912],nominal)
        if nm=='k':p=sockets(v,finale(v,p,f),f)
        L=checked(nm,v,f,m,c,p,inside)
        expect='93ba56c8c3dda1bd5cbf' if nm=='k' else '0481933ce2a5b1caa9ad'
        assert hasharr(np.rint(p*10000).astype('i')).startswith(expect)
        parts[nm]=v,f,c,p,L,inside
    for ob in (h,k,braid):
        me=ob.data
        bpy.data.objects.remove(ob,do_unlink=True)
        if not me.users:bpy.data.meshes.remove(me)
    create111(parts,False)
    bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=True)
reconstruct()
