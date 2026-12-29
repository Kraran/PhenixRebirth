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
// Selenite, Magma, Givre. Arguments: width, frame count, mesh resolution, family, shape.
int family,shape;
struct Vertex{V p,n;float tone,ore;};
float fissure(V p){
 V q=p*2.7f+V{4,5,8};
 float a=noise(q*3.1f),b=noise(q*7.7f);
 float d=fabsf(noise(q)+.15f*a+.049f*b);
 float vein=expf(-22*d)*sat(.82f+noise(p*4.f));
 return vein+.53f*expf(-32*fabsf(a+.14f*b))*sat(.5f+noise(q));
}
struct Face{int a,b,c;};
struct Mesh{float extent=0;vector<Vertex> v;vector<Face> f;};
float radius(V p,float &tone){
 V q=p+V{shape*6.4f+family*3+2.27f,8.52f,15.2f};
 float l=noise(q*2.7f),m=noise(q*6.4f),d=noise(q*14.1f),g=noise(q*42.7f),f=noise(q*108.f);
 // Uneven shoulders, a broad ridge and intersecting fracture planes.
 float r=1+.088f*l+.043f*m+.015f*d+.006f*g+.0027f*f;
 r+=.038f*(.5f-abs(noise(q*5.f)));
 r+=.041f*p.x*(p.x*p.x-3*p.y*p.y)+.034f*p.y*(p.y*p.y-3*p.x*p.x);
 r+=.044f*expf(-48*powf(p.y+.3f*p.x+.1f*m,2));
 r-=.033f*expf(-120*powf(p.x-.62f*p.y+.11f*l+.025f*d,2));
 tone=.81f+.12f*m+.09f*d+.12f*g+.12f*f+.08f*noise(q*220.f);
 for(const auto &pit:pits){
  V v=p-pit.center;
  float dd=dot(v,v);
  if(dd>pit.r*pit.r*2.2f)continue;
  float k=sqrtf(dd)/pit.r+.068f*d+.026f*g+.035f*m;
  float rim=expf(-34*(k-.935f)*(k-.935f)),bowl=smooth(sat((1-k)*1.46f));
  float terrace=expf(-230*(k-.68f)*(k-.68f));
  r+=pit.r*(.085f*rim-.425f*bowl+.028f*terrace+.035f*expf(-40*k*k));
  tone+=.08f*rim-.245f*bowl+.05f*terrace;
 }
 if(family==1){
   r=1+.17f*l+.075f*m+.025f*d+.008f*g-.062f*fissure(p);
   tone=.59f+.18f*l+.22f*d+.09f*g;
 }else if(family==2){
   float plane=.1f;
   for(int i=1;i<=29;i++)plane=max(plane,dot(p,unit({noiseSeed(i,32,1),noiseSeed(i,2,3),noiseSeed(i,5,9)})));
   r=min(1.13f,.885f/plane)+.068f*l+.03f*m+.006f*d+.004f*g;
   tone=.78f+.16f*l+.07f*g+.11f*d;
 }else r+=.052f*m+.062f*l;
 return r;
}
Mesh rock(int n){
 Mesh mesh;
 // Large basins and secondary impacts.
 pits={{unit({-.415f,-.21f,.9f}),.353f},{unit({.08f,.32f,.92f}),.292f},
 {unit({.59f,-.42f,.68f}),.191f},{unit({.77f,.18f,.6f}),.102f},
 {unit({-.38f,.51f,.74f}),.16f},{unit({.11f,-.715f,.7f}),.07f},
 {unit({-.94f,.03f,-.24f}),.30f},{unit({.63f,.55f,-.56f}),.245f},
 {unit({.73f,-.31f,-.69f}),.34f},{unit({-.23f,-.33f,-.76f}),.26f},
 {unit({-.275f,.28f,-.9f}),.144f},{unit({-.71f,-.55f,-.29f}),.183f}};
 if(shape)for(auto &pit:pits)pit.center=spin(pit.center,unit({.7f,.2f,.45f}),2.3f*shape);
 for(int i=1;i<=112;i++){
  V p=unit({noiseSeed(i,8,2),noiseSeed(i,1,3),noiseSeed(i,5,4)});
  float r=.019f+.115f*powf(.5f+.5f*noiseSeed(i,12,8),4.f);
  pits.push_back({p,r});
 }
 for(int face=0;face<6;face++){
  V a={float(face%3==0),float(face%3==1),float(face%3==2)};
  if(face>=3)a=a*(-1);
  V b={a.z,a.x,a.y},c=cross(a,b);
  for(int j=0;j<=n;j++)for(int i=0;i<=n;i++){
   V p=unit(a+b*(2.f*i/n-1)+c*(2.f*j/n-1));
   float tone,unused;
   auto pos=[&](V u,float &t){float r=radius(u,t);
    if(shape==1){
     r+=.085f*u.y-.09f*expf(-19*u.x*u.x);
     return V{1.13f*u.x,.81f*u.y,.84f*u.z}*r;
    }
    if(shape==2){
     r+=.09f*(u.x*u.x-u.z*u.y)-.055f*abs(u.y);
     return V{.88f*u.x,1.1f*u.y,.89f*u.z}*r;
    }
    return V{u.x*(family==1?1.09f:1.04f),u.y*(family==1?.72f:.97f),u.z*.92f}*r;};
   V v=pos(p,tone);mesh.extent=max(mesh.extent,sqrtf(dot(v,v)));
   float h=.005f;
   V dx=pos(unit(p+b*h),unused)-pos(unit(p-b*h),unused);
   V dy=pos(unit(p+c*h),unused)-pos(unit(p-c*h),unused);
   V normal=unit(cross(dx,dy));
   int k=(int)mesh.v.size();
   mesh.v.push_back({v,normal,tone,fissure(p)});
   if(i&&j){mesh.f.push_back({k-n-2,k-n-1,k});mesh.f.push_back({k-n-2,k,k-1});}
  }
 }
 return mesh;
}
const V sun=unit({-.39f,-.81f,.46f}),bX=unit(cross({0,1,0},sun)),bY=cross(sun,bX);
const V rim=unit({.91f,.41f,-.34f});
V tosun(V p){return {dot(p,bX),dot(p,bY),dot(p,sun)};}
V lighting(V n,float albedo){
 float mu=max(0.f,dot(n,sun)),view=sat(n.z);
 float key=(.78f*mu+.22f*mu/(mu+view+.035f))*albedo;
 return V{1.f,.96f,.905f}*key;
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
 const int sw=420;
 float scale=.474f*w/rocks[0].extent,ss=.47f*sw/rocks[0].extent;
 vector<Pixel> screen(w*w,{-9999}),depth(sw*sw,{-9999});
 float t=phase*tau;
 {
  const auto &mesh=rocks[0];
  vector<Item> camera(mesh.v.size()),light(mesh.v.size());
  V pole=shape==1?unit({.48f,.69f,-.52f}):shape==2?unit({-.85f,.24f,.45f}):unit({.36f,-.91f,.21f});
  float a=-t;
  V ex=spin({1,0,0},pole,a),ey=spin({0,1,0},pole,a),ez=spin({0,0,1},pole,a);
  auto turn=[&](V p){return spin(ex*p.x+ey*p.y+ez*p.z,{0,0,1},family==1?-.61f:.17f);};
  for(size_t k=0;k<mesh.v.size();k++){
   auto &v=mesh.v[k];
   V p=turn(v.p),n=turn(v.n);
   float glint=powf(sat(dot(n,unit(sun+V{0,0,1}))),29);
   float l=lighting(n,v.tone).x;
   V base,glow;
   if(family==0){
    base=V{1.08f,1.04f,.93f}*l+V{.4f,.55f,.69f}*glint;
    glow=bounce(n,v.tone)*1.32f+V{.025f,.033f,.045f};
   }else if(family==1){
    base=V{1.02f,.86f,.77f}*l+V{.54f,.43f,.41f}*glint;
    glow=bounce(n,v.tone)*.85f+V{.021f,.017f,.029f}+V{1.86f,.24f,.018f}*(v.ore*(.95f+.24f*sinf(t*3+v.p.y*3)))+V{.4f,.65f,.14f}*powf(v.ore,3);
   }else{
    base=V{.46f,.92f,1.14f}*l+V{.9f,.99f,1.f}*glint;
    base=base+V{1.7f,2.4f,2.6f}*powf(glint,4)*sat((v.ore-.1f)*3);
    glow=bounce(n,v.tone)*1.22f+V{.068f,.048f,.175f}+V{.14f,.58f,.91f}*v.ore+V{.36f,.18f,.65f}*powf(1-sat(n.z),3);
   }
   camera[k]={p,base,glow};
   light[k].p=tosun(p);
  }
  raster<true>(light,mesh.f,sw,ss,depth);
  raster<false>(camera,mesh.f,w,scale,screen);
  // Tiny four-point reflections attached to exposed ice facets, occluded on the far side.
  if(family==2){
   for(int i=0;i<24;i++){
    const auto &v=camera[(1231+i*16937)%camera.size()];
    float strength=powf(sat(cosf(t*3+i*2.4f)),30)*sat(v.light.z*2);
    if(strength<.02f)continue;
    int cx=int(w*.5f+v.p.x*scale+.5f),cy=int(w*.5f+v.p.y*scale+.5f);
    if(screen[cy*w+cx].z-v.p.z*scale>2.f)continue;
    int radius=int(w*.065f);
    for(int y=max(0,cy-radius);y<=min(w-1,cy+radius);y++)
     for(int x=max(0,cx-radius);x<=min(w-1,cx+radius);x++){
      float dx=abs(x-cx),dy=abs(y-cy);
      float flare=expf(-.12f*(dx+dy)-.14f*dx*dy);
      auto &pixel=screen[y*w+x];
      pixel.ambient=pixel.ambient+V{2.6f,3.4f,3.8f}*(strength*flare);
     }
   }
  }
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
 family=atoi(argv[4]);shape=atoi(argv[5]);rocks.push_back(rock(n));
 for(int i=0;i<frames;i++){
  auto rgba=render(w,float(i)/frames);
  if(fwrite(rgba.data(),1,rgba.size(),stdout)!=rgba.size())return 2;
 }
}
