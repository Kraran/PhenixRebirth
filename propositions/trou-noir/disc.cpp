// Standalone Schwarzschild disc preview. Radii in Schwarzschild units.
// Build with cl /O2 /fp:fast /std:c++17 /EHsc /openmp
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <cmath>
#include <vector>
#include <random>
using namespace std;
constexpr int W=720,H=440,N=4096;
constexpr float pi=3.14159265f,crit=2.5980762f;
float sat(float x){return min(1.f,max(0.f,x));}
float sm(float x){x=sat(x);return x*x*(3-2*x);}
float ga(float x){return expf(-x*x);}
float grid[256][256];
float noise(float x,float y){
 int i=int(floorf(x)),j=int(floorf(y));
 float a=sm(x-i),b=sm(y-j);
 auto line=[&](int k){return grid[k&255][i&255]*(1-a)+grid[k&255][(i+1)&255]*a;};
 return line(j)*(1-b)+line(j+1)*b;
}
struct C{
 float r,g,b;
 C operator+(C a)const{return {r+a.r,g+a.g,b+a.b};}
 C operator*(float v)const{return {r*v,g*v,b*v};}
};
struct Hit{float angle,r,weight,speed;};
struct Pixel{C glow; float opacity,fade;int count;Hit hit[3];};
struct Set{float size,tilt,inc,outer;C deep,body,hot;};
Set styles[]={
 {81,-.24f,.105f,10.6f,{1,.19f,.04f},{1,.57f,.23f},{1,.9f,.71f}},
 {66,.35f,.48f,12.4f,{.15f,.14f,1},{.12f,.64f,1},{.61f,1,.97f}},
 {76,-.34f,.23f,10.8f,{.49f,.035f,.96f},{1,.12f,.39f},{1,.76f,.27f}}
};
// Tabulate u=1/r along the ray, u'' = 3u^2/2 - u. Stop on escape or capture.
constexpr int L=1600;
float path[N+1][L];
void rays(){
 for(int i=1;i<=N;i++){
  double u=0,v=N/(i*crit*6.),ds=pi/512;
  for(int j=1;j<L;j++){
   v+=ds*.5*u*(1.5*u-1);u+=ds*v;v+=ds*.5*u*(1.5*u-1);
   if(u<0)break;
   if(u>=1){fill(path[i]+j,path[i]+L,1.f);break;}
   path[i][j]=(float)u;
  }
 }
}
Pixel setup(const Set& s,float X,float Y,int k){
 float x=(X*cosf(s.tilt)+Y*sinf(s.tilt))/s.size;
 float y=(Y*cosf(s.tilt)-X*sinf(s.tilt))/s.size;
 float b=max(.00001f,hypotf(x,y));
 float f=atan2f(sinf(s.inc),cosf(s.inc)*y/b);
 float transmission=1;
 Pixel p={};
 p.fade=sm((360-abs(X))/49)*sm((220-abs(Y))/39);
 p.opacity=sm((1.05f-b)*23);
 float side=.76f-.36f*x/b;
 float ring=ga((b-1.011f)*s.size/1.1f)*1.6f+ga((b-1.03f)*24)*.39f;
 float glow=(.29f*ga((b-1.12f)*3.1f)+.13f*ga((b-1.26f)*1.27f))*sm((b-.75f)*4);
 p.glow=s.hot*(ring*side)+s.deep*(glow*side+.15f*ga(y*2.7f)*ga(x*.49f)*sm((b-.94f)*8));
 if(b>=5.99f)return p;
 for(int j=0;j<3;j++,f+=pi){
  if(j>0 && b<1.f)break;
  float t=f*512/pi,scale=b*N/6;
  int i=int(scale),a=int(t);
  float q=t-a;
  auto sample=[&](int id){return (1-q)*path[id][a]+q*path[id][a+1];};
  float u=sample(i)*(1-(scale-i))+sample(i+1)*(scale-i);
  if(u<=0)continue;
  float r=1/u;
  if(r<2.83f||r>s.outer)continue;
  float angle=atan2f(cosf(f)/cosf(s.inc),x/b*sinf(f));
  float density=sm((r-2.83f)/.46f)*sm((s.outer-r)/(s.outer*.52f));
  float beam=1-.48f*cosf(angle)*cosf(s.inc);
  float energy=powf(3.55f/r,1.66f)*beam*beam;
  p.hit[p.count++]={angle,r,density*energy*transmission,1.52f*powf(3.5f/r,1.5f)};
  transmission*=1-.88f*density;
  if(j==0)p.opacity=max(p.opacity,.68f*density);
  p.glow=p.glow+s.deep*(.12f*density*energy);
 }
 return p;
}
C shade(const Set &s,Hit h,float time,int k){
 float r=h.r;
 float a=h.angle-time*h.speed-r*1.38f;
 float x=cosf(a),y=sinf(a);
 float eddy=noise(2*x+r*.6f,2*y+r*2);
 float v=r+.094f*eddy+.038f*noise(x*6+r*8,y*6+r);
 float cloud=noise(x*4+v*1.25f,y*4+v*5.7f);
 float fil=noise(v*9+x*2,y*2+v*4);
 float fine=noise(v*21+y*5,x*6+v*1.4f);
 float power=.95f+.5f*cloud+.33f*fil+.16f*fine+.27f*eddy;
 float plume=sm((noise(2.4f*x+r,2.4f*y+r*.4f)-.15f)*1.35f);
 float hot=sm((5.9f-r)/2.8f+.41f*fil+.15f*cloud);
 C c=s.deep*1.12f;
 float mix=sm((s.outer*.85f-r)/4+.17f*cloud);
 c=c*(1-mix)+s.body*mix;
 c=c*(1-hot)+s.hot*hot;
 float intensity=h.weight*max(.015f,power*power)*(.94f+.68f*plume);
 if(k==2)intensity*=.68f+plume*1.52f;
 return c*intensity;
}
int main(int argc,char**argv){
 mt19937 gen(781);
 for(auto &row:grid)for(float &v:row)v=gen()/2147483648.f-1;
 rays();
 int frames=atoi(argv[1]);
 for(int k=0;k<3;k++){
  const auto &s=styles[k];
  vector<Pixel> map(W*H);
  for(int y=0;y<H;y++)for(int x=0;x<W;x++)map[y*W+x]=setup(s,x-359.5f,y-219.5f,k);
  vector<unsigned char> data(W*H*4);
  char name[100];sprintf(name,"build/hole%d.rgba",k);
  FILE *out=fopen(name,"wb");if(!out)return 2;
  for(int n=0;n<frames;n++){
   float t=n/30.f;
   #pragma omp parallel for num_threads(6) schedule(static,1024)
   for(int i=0;i<W*H;i++){
    auto &p=map[i]; C c=p.glow;
    for(int j=0;j<p.count;j++)c=c+shade(s,p.hit[j],t,k);
    auto tone=[](float v){return 1-expf(-1.32f*v);};
    float R=tone(c.r),G=tone(c.g),B=tone(c.b);
    float alpha=max({.0001f,p.opacity,R,G,B});
    auto dest=&data[i*4];
    dest[0]=255*R/alpha;dest[1]=255*G/alpha;dest[2]=255*B/alpha;dest[3]=255*alpha*p.fade+.5f;
   }
   if(fwrite(data.data(),1,data.size(),out)!=data.size())return 3;
  }
  fclose(out);
 }
}
