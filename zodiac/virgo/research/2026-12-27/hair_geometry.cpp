#include <algorithm>
#include <vector>
#include <cmath>
#include <cstdio>
struct vec{float x,y,z;};
extern "C" int get_layers(const vec *v,const int *f,int nf,double zbase,double step,int nz,const char *path){
 std::vector<std::vector<vec>> a(nz);
 for(int i=0;i<nf;i++){
  const vec t[]={v[f[i*3]],v[f[i*3+1]],v[f[i*3+2]]};
  double lo=std::min({t[0].z,t[1].z,t[2].z}), hi=std::max({t[0].z,t[1].z,t[2].z});
  for(int j=std::max(0,(int)ceil((lo-zbase)/step));j<nz && zbase+j*step<hi;j++){
    double z=zbase+j*step;
    vec b[2];int count=0;
    for(int k=0;k<3;k++){
      auto p=t[k],q=t[(k+1)%3];if((p.z<=z)==(q.z<=z))continue;
      double r=(z-p.z)/(q.z-p.z);
      b[count++]={float(p.x+r*(q.x-p.x)),float(p.y+r*(q.y-p.y)),float(z)};
    }
    if(count!=2)continue;
    int n=std::max(1,(int)ceil(hypot(b[1].x-b[0].x,b[1].y-b[0].y)/.04));
    for(int k=0;k<n;k++){
     double r=(k+.5)/n;
     a[j].push_back({float(b[0].x+r*(b[1].x-b[0].x)),float(b[0].y+r*(b[1].y-b[0].y)),float(z)});
    }
  }
 }
 FILE* fp=fopen(path,"wb");if(!fp)return -1;
 for(auto& c:a){int n=c.size();fwrite(&n,4,1,fp);}
 for(auto& c:a)fwrite(c.data(),sizeof(vec),c.size(),fp);
 fclose(fp);return 0;
}
#include <cmath>
#include <algorithm>
using namespace std;
struct P {float x,y,z;};
extern "C" void draw(P *v,int *f,int nf,int w,int h,float *depth,int *idx) {
 for(int i=0;i<nf;i++){
 auto p=v[f[3*i]],q=v[f[3*i+1]],r=v[f[3*i+2]];
 float dx=q.x-p.x,dy=q.y-p.y,ex=r.x-p.x,ey=r.y-p.y;
 float det=dx*ey-dy*ex;
 if(det==0)continue;
 int x0=max(0,(int)ceil(min({p.x,q.x,r.x}))),x1=min(w-1,(int)floor(max({p.x,q.x,r.x})));
 int y0=max(0,(int)ceil(min({p.y,q.y,r.y}))),y1=min(h-1,(int)floor(max({p.y,q.y,r.y})));
 for(int y=y0;y<=y1;y++) for(int x=x0;x<=x1;x++){
 float u=((x-p.x)*ey-(y-p.y)*ex)/det;
 float v1=((y-p.y)*dx-(x-p.x)*dy)/det;
 if(u>=0&&v1>=0&&u+v1<=1){
 float z=p.z+u*(q.z-p.z)+v1*(r.z-p.z);
 int s=y*w+x;
 if(depth[s]<z){depth[s]=z;idx[s]=i;}
 }
 }
 }
}
