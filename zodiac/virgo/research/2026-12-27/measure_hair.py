"""Дева 105. Расчёт цветовой разметки волос на голове.
Рядом с предварительно собранной hair_geometry.so запустить
python measure_hair.py /путь/к/h.npz
Программа пишет результаты в новую папку hair текущего каталога.
v — float32, f — int32, m — индексы материалов исходной головы. Размеры в мм.
"""
import numpy as np
import sys, csv, hashlib, ctypes as c, time
from pathlib import Path
from scipy import ndimage as ndi
from scipy.spatial import cKDTree as Tree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
lib=c.CDLL(str(Path(__file__).with_name("hair_geometry.so").resolve()))
lib.draw.argtypes=[c.c_void_p,c.c_void_p,c.c_int,c.c_int,c.c_int,c.c_void_p,c.c_void_p]
lib.draw.restype=None
def draw(q,f,W,H):
 q=np.ascontiguousarray(q,'f');f=np.ascontiguousarray(f,'i')
 idx=np.full((H,W),-1,'i');z=np.full((H,W),-1e4,'f');lib.draw(q.ctypes.data,f.ctypes.data,len(f),W,H,z.ctypes.data,idx.ctypes.data)
 return idx,z
def normals(v,f):
 cr=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
 area=np.linalg.norm(cr,axis=1)*.5
 return cr/np.maximum(area[:,None]*2,1.e-12),area
def layers(v,f,name,base):
 t0=time.time()
 fun=lib.get_layers
 fun.argtypes=[c.c_void_p,c.c_void_p,c.c_int,c.c_double,c.c_double,c.c_int,c.c_char_p]
 tri=np.ascontiguousarray(f,'i');xyz=np.ascontiguousarray(v,'f')
 n=int(np.ceil((v[:,2].max()-base)/.06))
 fn='hair/'+name+'.dat'
 assert fun(xyz.ctypes.data,tri.ctypes.data,len(f),base,.06,n,fn.encode())==0
 count=np.fromfile(fn,'i',count=n); pts=np.memmap(fn,'f','r',offset=4*n).reshape(-1,3)
 print(name,base,n,len(pts),np.sum(count),time.time()-t0,flush=True)
 slices=np.split(pts,np.cumsum(count)[:-1])
 pairs=[]
 for j in range(1,len(slices)):
  a=slices[j-1];b=slices[j]
  if not len(a) or not len(b):continue
  for s,q in [(a,b),(b,a)]:
   ds,ii=Tree(q[:,:2]).query(s[:,:2],distance_upper_bound=.70)
   keep=(ds>=.22)&(ds<=.70)
   if keep.any():pairs.append(np.c_[s[keep],q[ii[keep]],ds[keep]].astype('f'))
 A=np.vstack(pairs);del pairs
 print('pairs',name,len(A),time.time()-t0,flush=True)
 C=(v[f[:,0]]+v[f[:,1]]+v[f[:,2]])/3
 nn,area=normals(v,f);id0=np.where(abs(nn[:,2])>np.cos(np.radians(30)))[0]
 shadow=np.vstack([u*A[:,0:3]+(1-u)*A[:,3:6] for u in [.25,.5,.75]])
 tree=Tree(shadow)
 dist,ix=tree.query(C[id0],distance_upper_bound=.17,workers=4)
 gap=np.zeros(len(f),'f')
 valid=np.isfinite(dist)
 gap[id0[valid]]=A[ix[valid]%len(A),6]
 print('found',name,len(id0),valid.sum(),time.time()-t0,flush=True)
 np.save('hair/'+name+'jump.npy',gap)

def sharp(v,f,m):

    nn,area=normals(v,f)
    a=f.ravel();b=np.roll(f,-1,axis=1).ravel()
    keys=np.minimum(a,b).astype('int64')*len(v)+np.maximum(a,b)
    seq=keys.argsort()
    ss=keys[seq]
    i=np.where(ss[1:]==ss[:-1])[0]
    print('pairs',len(i),len(a)/2,'nonmanifold',np.sum(np.diff(i)==1))
    print('orientation mismatch',np.sum(a[seq[i]]!=b[seq[i+1]]))
    edges=np.zeros(len(f),'f'); es=[]
    for j in range(0,len(i),500000):
     u=i[j:j+500000]
     e1,e2=seq[u],seq[u+1]
     f1=e1//3;f2=e2//3
     ok=(a[e1]==b[e2])&(np.sum(nn[f1]*nn[f2],axis=1)<=np.cos(np.radians(55)))&(area[f1]>1.e-7)&(area[f2]>1.e-7)
     e1=e1[ok];f1=f1[ok];f2=f2[ok]
     vec=v[b[e1]]-v[a[e1]];length=np.linalg.norm(vec,axis=1)
     sel=(length>=.05)&((np.cross(nn[f1],nn[f2])*vec).sum(1)>0)
     bend=np.degrees(np.arccos(np.clip(np.sum(nn[f1]*nn[f2],1),-1,1)))
     for aa in [f1,f2]:np.maximum.at(edges,aa[sel],bend[sel])
     es.append(np.c_[f1[sel],f2[sel],length[sel],bend[sel],a[e1][sel],b[e1][sel]])
    np.save('hair/hedge.npy',edges)
    np.save('hair/hedges.npy',np.vstack(es))
    print('sharp faces',np.bincount(m[edges>0]),'sharp edges',len(np.vstack(es)))

def component(v,f):
    G=coo_matrix((np.ones(f.size,'B'),(f.ravel(),np.roll(f,-1,axis=1).ravel())),shape=(len(v),len(v)))
    num,j=connected_components(G,directed=False)
    w=np.bincount(j)
    np.save('hair/domain.npy',j[f[:,0]]==w.argmax())

def classify(v,f,m):

    c=(v[f[:,0]]+v[f[:,1]]+v[f[:,2]])/3
    x,y,z=c.T
    r=np.hypot(x,y)
    nx,area=normals(v,f)
    def ramp(steps):return np.interp(z,*np.array(steps).T)
    left=ramp([(10,-19),(13,-19),(15,-17.5),(17,-17.9),(19,-19),(21,-19.8),(22,-21.5),(23,-23.9),(25,-24.4),(27,-24.4),(28,-23.5),(30,-24.0),(31,-24.5),(34,-26.4),(35.5,-26.8),(37,-26),(39,-25.5),(43,-24),(47,-22),(49,-21.2),(51.2,-19.5),(51.7,-18.4),(52,-18.1),(52.2,-17.9)])
    right=ramp([(10,-6),(13,-2),(17,.7),(20,2.4),(21,2.7),(24,2.9),(27,3.8),(30,4.35),(34,4.7),(38,5.1),(40,5.2),(44,6.6),(45,5.2),(46,1.8),(47,-5.1),(48,-8.2),(49,-11.6),(50,-14.5),(51,-16.2),(52,-18.1)])
    face=(x>left)&(x<right)&(y<ramp([(11,-15),(16,-14),(19,-12.1),(24,-11),(29,-12),(35,-16.3),(41,-18.5),(52,-20)]))&(z<52.2)
    face|=(x>-24.1)&(x<-16.6)&(y<-15.6)&(y>-22)&(z<35.5)&(z>23.7)
    # Behind the lock on the side without a clip, the orbit and jaw extend under the lock.
    lim=ramp([(13,-15.3),(15.6,-16.8),(17,-17.2),(18.3,-18),(19,-19.8),(21,-21.6),(23,-22.2),(26,-23.6),(29,-23.4),(32,-23.4),(34,-23.9),(36,-25.1),(40,-23.5),(45,-21)])
    face|=(x>lim)&(x<-3)&(y<-7.5)&(z<37.5)&(y>-22.5)
    face|=(x>-20.8)&(x<-12)&(z>17.15)&(z<24.7)&(y<-4)&(y>-14.5)&(r<22.5)
    face|=(x>left)&(x<right)&(y<-14)&(z<40)
    face|=(x>-15.7)&(x<-.7)&(z<19.3)&(y<-12.1)
    face|=(x>-25.2)&(x<-16)&(z>=33)&(z<=36.5)&(y<-9.4)&(y>-15.4)
    face|=(x>-21.1)&(x<-12)&(z>17.15)&(z<24.7)&(y<-2.9)&(y>-10.5)
    face|=(x>-18.8)&(x<-12.5)&(z>14.1)&(z<18)&(y<-17.4)
    # Socket for the hair clip
    cl=((x+.32)**2*.90+(z-43.7)**2 < 5.94**2)&(y< -20.6)
    # eyelet and interior
    loop=(z>=69.62)|((x>=-9.83)&(x<=-2.0)&(y>=-1.42)&(y<=2)&(z>=68.0))
    box=((np.maximum(abs(x),abs(y))<13.59)&(z<59.31))|((r<19.55)&(z<17.15))
    # find top envelope near perforations, no assumption that head interior is part of ornament
    top=(abs(x)<13.8)&(abs(y)<13.8)&(z>=59.3)&~loop
    projected=v.copy()
    projected[:,:2]=projected[:,:2]*[70,-70]+1000
    q,dep=draw(projected,f,2000,2000)
    zbuf=ndi.maximum_filter(dep,5)
    ix=np.where(top)[0];diff=zbuf[np.rint(1000-y[ix]*70).astype(int),np.rint(1000+x[ix]*70).astype(int)]-z[ix]
    holes=np.zeros(len(f),bool)
    holes[ix]=((diff>.23)&((nx[ix,2]<.15)|(diff>.5)) | (diff<-1) | (nx[ix,2]<-.35)) & ~((y[ix]>-2.2)&(y[ix]<2.65)&(x[ix]>-10.1)&(x[ix]<-1.6)&(z[ix]>66.1))
    holes[ix]|=(abs(nx[ix,2])<.001)&(np.hypot(x[ix]-.8,y[ix]-3.2)<10.3)
    keep=((m==0)&~(face|cl|loop|box|holes))|(m==1)
    keep &= np.load('hair/domain.npy')
    np.save('hair/keep.npy',keep)
    shallow=abs(nx[:,2])>np.cos(np.radians(15))
    jump=np.load('hair/hjump.npy')>0
    step=keep & (jump|shallow)
    ridge=keep & (np.load('hair/hedge.npy')>=55)
    mark=np.zeros(len(f),'u1')
    mark[keep]=1
    mark[step]=2
    mark[ridge]=3
    mark[step & shallow & jump]=4
    mark[step & ridge]=5
    np.save('hair/hmark.npy',mark)

def report_areas(v,f):

    labels=np.load('hair/hmark.npy')
    keep=labels>0;edges=np.load('hair/hedges.npy')
    p=(v[f[:,0]]+v[f[:,1]]+v[f[:,2]])/3
    nn,area=normals(v,f);x,y,z=p.T
    names=['Макушка','Верх у пробора','Верх над заколкой','Верх затылка','Бок без заколки','Бок с заколкой','Затылок','Низ без заколки','Низ с заколкой','Низ затылка']
    s=np.where(z>=62,0,np.where(z>=50,1,np.where(z>=29,4,7))+np.where(y>=8,2,np.where(x<np.where(z>=50,-12,0),0,1)))
    np.save('hair/regions.npy',s.astype('B'))
    ff,gg=edges[:,:2].T.astype(int)
    a=np.where(keep[ff],ff,gg)
    assert np.all((labels[a[keep[a]]]==3)|(labels[a[keep[a]]]==5))
    def report(i):
     sel=(s==i)&keep if i>=0 else keep
     b=np.bincount(labels[sel],weights=area[sel],minlength=6);tot=b.sum()
     ste=b[2]+b[4]+b[5];ed=b[3]+b[5]
     u=sel[a]
     return [names[i] if i>=0 else 'Всего']+[str(sel.sum())]+['%.3f'%n for n in (tot,b[4],b[2],b[3],b[5],ste,ed,ste/tot*100,ed/tot*100)]+[str(u.sum()),'%.3f'%edges[u,2].sum()]
    with open('hair/hair-sectors.csv','w',encoding='utf-8') as fp:
     wr=csv.writer(fp,lineterminator='\n');wr.writerow(['Зона','Граней','Площадь_мм2','Красный_мм2','Оранжевый_мм2','Голубой_мм2','Фиолетовый_мм2','Ступени_мм2','Грани_у_рёбер_мм2','Ступени_проц','Рёбра_проц','Рёбер_шт','Длина_рёбер_мм'])
     for i in list(range(len(names)))+[-1]:
      wr.writerow(report(i))

if __name__=='__main__':
    data=np.load(sys.argv[1])
    v,f,m=data['v'],data['f'],data['m']
    assert hashlib.sha256(f.tobytes()).hexdigest().startswith('2c1bc208b18b5597782b')
    assert hashlib.sha256(np.rint(v*10000).astype('i').tobytes()).hexdigest().startswith('7c7bc6bca624592d1b05')
    assert hashlib.sha256(m.astype('B').tobytes()).hexdigest().startswith('3b1cffcfad1d22')
    Path('hair').mkdir()
    layers(v,f,'h',float(v[:,2].min())+.13)
    sharp(v,f,m)
    component(v,f)
    classify(v,f,m)
    report_areas(v,f)
    print(hashlib.sha256(np.load('hair/hmark.npy').tobytes()).hexdigest())
