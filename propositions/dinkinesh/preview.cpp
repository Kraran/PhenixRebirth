// Standalone preview renderer. Orthographic camera, +Z towards observer, +Y down.
#include <algorithm>
#include <cmath>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <io.h>
#include <fcntl.h>
using namespace std;
constexpr float tau=6.28318530718f;
struct V{
 float x,y,z;
 V operator+(V b)const{return{x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return{x-b.x,y-b.y,z-b.z};}
 V operator*(float f)const{return{x*f,y*f,z*f};}
};
float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
V cross(V a,V b){return {a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
V unit(V a){return a*(1/sqrtf(dot(a,a)));}
float sat(float x){return min(1.f,max(0.f,x));}
float smooth(float x){return x*x*(3-2*x);}
float mix(float a,float b,float t){return a+(b-a)*t;}
V spin(V p,V axis,float a){return p*cosf(a)+cross(axis,p)*sinf(a)+axis*(dot(p,axis)*(1-cosf(a)));}
float noiseSeed(int x,int y,int z){
 uint32_t v=x*1597334677u+y*3812015801u+z*2798796415u;
 v=(v^(v>>16))*0x7feb352du;v=(v^(v>>15))*0x846ca68bu;v^=v>>16;
 return (v&65535)/32767.5f-1;
}
float noise(V p){
 int x=int(floorf(p.x)),y=int(floorf(p.y)),z=int(floorf(p.z));
 float a=smooth(p.x-x),b=smooth(p.y-y),c=smooth(p.z-z);
 auto row=[&](int j,int k){return mix(noiseSeed(x,j,k),noiseSeed(x+1,j,k),a);};
 return mix(mix(row(y,z),row(y+1,z),b),mix(row(y,z+1),row(y+1,z+1),b),c);
}
struct Pit{V center;float r;};
vector<Pit> pits;
struct Vertex{V p,n;float tone;};
struct Face{int a,b,c;};
struct Mesh{vector<Vertex> v;vector<Face> f;};
float radius(V p,int moon,float &tone){
 V q=p+V{12.2f,3.8f+moon*3.1f,2.1f};
 float l=noise(q*2.35f),m=noise(q*5.7f),d=noise(q*15.3f),g=noise(q*42.7f),f=noise(q*105.f);
 float r=1+.092f*l+.043f*m+.012f*d+.0055f*g+.0028f*f;
 r+=.026f*(.5f-abs(noise(q*8.f)));
 if(!moon){
  r+=.155f*p.x*(p.x*p.x-3*p.y*p.y)*.7f+.082f*(1-abs(p.y)*2);
  r-=.062f*abs(p.x+.24f*p.y);
 }else r+=.067f*noise(q*3.2f);
 tone=.86f+.12f*m+.09f*d+.12f*g+.14f*f+.08f*noise(q*220.f);
 for(const auto &pit:pits){
  V v=p-pit.center;
  float dd=dot(v,v);
  if(dd>pit.r*pit.r*1.95f) continue;
  float k=sqrtf(dd)/pit.r+.045f*d+.022f*g;
  float rim=expf(-45*(k-.93f)*(k-.93f)),bowl=sat(1-k*k);
  r+=pit.r*(.09f*rim-.37f*bowl);
  tone+=.07f*rim-.28f*bowl;
 }
 return r;
}
Mesh rock(int n,int moon){
 Mesh mesh;
 pits={{{.59f,.27f,.76f},.307f},{unit({-.31f,-.37f,.89f}),.222f},{unit({-.64f,.35f,.7f}),.105f},
 {unit({.67f,-.52f,-.52f}),.24f},{unit({-.93f,-.2f,-.35f}),.28f}};
 for(int i=1;i<=180;i++){
  V p=unit({noiseSeed(i,8,7),noiseSeed(i,1,7),noiseSeed(i,5,7)});
  float r=.022f+.113f*powf(.5f+.5f*noiseSeed(i,12,8),4.f);
  pits.push_back({p,r});
 }
 for(int face=0;face<6;face++){
  V a={float(face%3==0),float(face%3==1),float(face%3==2)};
  if(face>=3)a=a*(-1);
  V b={a.z,a.x,a.y},c=cross(a,b);
  for(int j=0;j<=n;j++)for(int i=0;i<=n;i++){
   V p=unit(a+b*(2.f*i/n-1)+c*(2.f*j/n-1));
   float tone,unused;
   auto pos=[&](V u,float &t){float r=radius(u,moon,t);return V{u.x*(moon?1.07f:1.04f),u.y*(moon?.94f:.945f),u.z*.95f}*r;};
   V v=pos(p,tone);
   float h=.005f;
   V dx=pos(unit(p+b*h),unused)-pos(unit(p-b*h),unused);
   V dy=pos(unit(p+c*h),unused)-pos(unit(p-c*h),unused);
   V normal=unit(cross(dx,dy));
   int k=(int)mesh.v.size();
   mesh.v.push_back({v,normal,tone});
   if(i&&j){mesh.f.push_back({k-n-2,k-n-1,k});mesh.f.push_back({k-n-2,k,k-1});}
  }
 }
 return mesh;
}
const V sun=unit({.74f,-.49f,.57f}),bX=unit(cross({0,1,0},sun)),bY=cross(sun,bX);
const V rim=unit({-.95f,.24f,-.35f});
V tosun(V p){return {dot(p,bX),dot(p,bY),dot(p,sun)};}
V lighting(V n,float albedo){
 float mu=max(0.f,dot(n,sun)),view=sat(n.z);
 float key=(.78f*mu+.22f*mu/(mu+view+.035f))*albedo;
 return V{1.f,.94f,.875f}*key;
}
V bounce(V n,float albedo){
 float cool=powf(sat(dot(n,rim)),1.6f)*(.62f+.55f*(1-sat(n.z)));
 float ambient=.052f+.06f*sat(.5f+n.y*.5f);
 return (V{.32f,.46f,.74f}*ambient+V{.18f,.53f,.97f}*cool)*albedo;
}
struct Item{V p,light,ambient;};
struct Pixel{float z;V light,ambient;};
template<bool shadow> void raster(const vector<Item> &vertices,const vector<Face> &faces,int w,float scale,vector<Pixel> &pix){
 for(auto f:faces){
  const Item &a=vertices[f.a],&b=vertices[f.b],&c=vertices[f.c];
  V p=a.p*scale+V{w*.5f,w*.5f,0},u=(b.p-a.p)*scale,v=(c.p-a.p)*scale;
  float det=u.x*v.y-u.y*v.x;
  if(det<=1.e-7f)continue;
  int x0=max(0,(int)ceilf(p.x+min(0.f,min(u.x,v.x)))),x1=min(w-1,(int)floorf(p.x+max(0.f,max(u.x,v.x))));
  int y0=max(0,(int)ceilf(p.y+min(0.f,min(u.y,v.y)))),y1=min(w-1,(int)floorf(p.y+max(0.f,max(u.y,v.y))));
  for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){
   float m=((x-p.x)*v.y-(y-p.y)*v.x)/det,n=(u.x*(y-p.y)-u.y*(x-p.x))/det;
   if(m<-.0002f||n<-.0002f||m+n>1.0002f)continue;
   Pixel &out=pix[y*w+x];float z=p.z+m*u.z+n*v.z;
   if(out.z>=z)continue;
   out.z=z;
   if(!shadow){
    out.light=a.light*(1-m-n)+b.light*m+c.light*n;
    out.ambient=a.ambient*(1-m-n)+b.ambient*m+c.ambient*n;
   }
  }
 }
}
vector<Mesh> rocks;
vector<unsigned char> render(int w,float phase){
 const int sw=960;
 float scale=w/4.66f,ss=sw/5.15f;
 vector<Pixel> screen(w*w,{-9999}),depth(sw*sw,{-9999});
 float t=phase*tau;
 V X=unit({.91f,-.414f,0}),Y=unit({.064f,.141f,.988f});
 V axis=unit(cross(X,Y));
 V radial=X*(-cosf(t))+Y*sinf(t);
 V moonAxis=unit(radial+axis*.86f);
 V center=radial*(-.024f);
 for(int j=0;j<3;j++){
  const auto &mesh=rocks[j];
  vector<Item> camera(mesh.v.size()),light(mesh.v.size());
  V origin=center;
  float size=1;
  if(j){origin=origin+radial*1.83f+moonAxis*(j==1?-.118f:.154f);size=j==1?.186f:.145f;}
  V pole=j?axis:unit({-.22f,-.961f,.16f});
  float a=-t;
  V ex=spin({1,0,0},pole,a),ey=spin({0,1,0},pole,a),ez=spin({0,0,1},pole,a);
  auto turn=[&](V p){return ex*p.x+ey*p.y+ez*p.z;};
  for(size_t k=0;k<mesh.v.size();k++){
   auto &v=mesh.v[k];
   V p=origin+turn(v.p)*size,n=turn(v.n);
   camera[k]={p,lighting(n,v.tone),bounce(n,v.tone)};
   if(j){
    V &key=camera[k].light;
    key={key.x*.78f,key.y*.59f,key.z*.43f};
    float edge=powf(1-sat(n.z),3.f)*sat(-dot(n,radial));
    camera[k].ambient=camera[k].ambient+V{.44f,.56f,.76f}*edge;
   }
   light[k].p=tosun(p);
  }
  raster<true>(light,mesh.f,sw,ss,depth);
  raster<false>(camera,mesh.f,w,scale,screen);
 }
 vector<unsigned char> buf(w*w*4);
 for(int y=0;y<w;y++)for(int x=0;x<w;x++){
  int i=y*w+x;auto &frag=screen[i];if(frag.z<-9000)continue;
  V q=tosun(V{x-w*.5f,y-w*.5f,frag.z}*(ss/scale))+V{sw*.5f,sw*.5f,0};
  float shadow=0;
  int sx=int(q.x+.5f),sy=int(q.y+.5f);
  for(int dy=-1;dy<=1;dy++)for(int dx=-1;dx<=1;dx++)
   shadow+=sat((depth[(sy+dy)*sw+sx+dx].z-q.z-1.6f)*.65f);
  V color=frag.light*(1-shadow/9)+frag.ambient;
  auto film=[](float v){return (unsigned char)(255*sat(powf(v, .8f)*1.09f));};
  buf[4*i]=film(color.x);buf[4*i+1]=film(color.y);buf[4*i+2]=film(color.z);buf[4*i+3]=255;
 }
 return buf;
}
int main(int argc,char **argv){
 _setmode(_fileno(stdout),_O_BINARY);
 int w=atoi(argv[1]),frames=atoi(argv[2]),n=atoi(argv[3]);
 for(int j=0;j<3;j++)rocks.push_back(rock(j?max(25,n/3):n,j));
 for(int i=0;i<frames;i++){
  auto rgba=render(w,float(i)/frames);
  if(fwrite(rgba.data(),1,rgba.size(),stdout)!=rgba.size())return 2;
 }
}

