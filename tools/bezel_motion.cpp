// Bake two facing cabinet paintings into one synchronized 6 second film.
// cl /O2 /fp:fast /EHsc /openmp /std:c++17 tools\bezel_motion.cpp /Fo:build\bezel_motion.obj /Fe:build\bezel_motion.exe
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <io.h>
#include <fcntl.h>
using namespace std;
constexpr float tau=6.283185307f;
struct C {
 float r,g,b;
 C operator+(C a)const{return {r+a.r,g+a.g,b+a.b};}
 C operator*(float v)const{return {r*v,g*v,b*v};}
};
float sat(float v){return min(1.f,max(0.f,v));}
float sm(float v){v=sat(v);return v*v*(3-2*v);}
float sq(float v){return v*v;}
float noise[256][256];
float field(float a,float b){
 int x=int(floorf(a)),y=int(floorf(b));
 float u=sm(a-x),v=sm(b-y);
 auto f=[&](int i){return noise[i&255][x&255]*(1-u)+noise[i&255][(x+1)&255]*u;};
 return f(y)*(1-v)+f(y+1)*v;
}
int w,h;
vector<C> art,frame;
int at(int x,int y,int side){return y*w*2+(side?2*w-1-x:x);}
C sample(float u,float v,int side){
 float a=clamp(u*w,0.f,w-1.001f),b=clamp(v*h,0.f,h-1.001f);
 int x=int(a),y=int(b);
 auto f=[&](int j){return art[at(x,j,side)]*(1-(a-x))+art[at(x+1,j,side)]*(a-x);};
 return f(y)*(1-(b-y))+f(y+1)*(b-y);
}
void glow(float x,float y,float radius,C color,int side){
 int R=int(2*radius)+1;
 for(int j=max(0,int(y)-R);j<=min(h-1,int(y)+R);j++)
 for(int i=max(0,int(x)-R);i<=min(w-1,int(x)+R);i++){
  C& c=frame[at(i,j,side)];
  c=c+color*expf(-(sq(x-i)+sq(y-j))/sq(radius));
 }
}
void bolt(float x,float y,float X,float Y,int id,int side,float power,float t,bool fork){
 float dx=X-x,dy=Y-y,len=max(1.f,hypotf(dx,dy));
 float px=x,py=y;
 for(int i=1;i<=38;i++){
  float u=i/38.f;
  float jitter=(field(id,u*8+t)*.075f+field(id+5,u*32-t)*.042f)*sinf(u*tau*.5f);
  float qx=x+dx*u+dy*jitter,qy=y+dy*u-dx*jitter;
  int n=1+int(hypotf(qx-px,qy-py)/1.3f);
  float bright=power*(1-u*.86f);
  for(int j=0;j<n;j++){
   float a=px+(qx-px)*j/n,b=py+(qy-py)*j/n;
   glow(a,b,fork?2.3f:4.2f,C{6,14,35}*bright,side);
   glow(a,b,fork?.89f:1.55f,C{154,203,255}*bright,side);
  }
  if(!fork && (i==10||i==19||i==25)){
   float s=noise[id&255][i]*.33f;
   bolt(qx,qy,qx+.32f*dx+s*dy,qy+.32f*dy-s*dx,id+i,side,power*.75f,t,true);
  }
  px=qx;py=qy;
 }
}
void tesla(int i,int side){
 float x=w*(side?.655f:.70f),y=h*(side?.447f:.452f);
 for(int j=0;j<12;j++){
  int age=(i+144-(j*12+int(noise[side][j]*4)+144)%144)%144;
  if(age>14)continue;
  int id=j+side*24;
  float b=sm((age+1)/3.f)*sm((14-age)/10.f);
  float X=w*(.5f+.5f*noise[id][36]),Y=h*(.25f+.25f*noise[id][32]);
  if(j%3==0){X=-10;Y=h*(.5f+.31f*noise[id][84]);}
  bolt(x,y,X,Y,id,side,b*1.25f,age*.12f,false);
  glow(x,y,48,C{35,60,106}*b,side);
 }
}
C fire(int k,int side,float x,float y,float t){
 bool blue=k==1,red=k==2;
 float shoulder=red?.555f:blue?.62f:.755f;
 float hinge=red?.47f:blue?.44f:.48f;
 float reach=sat((shoulder-x)/shoulder);
 float tip=sm(reach*1.35f);
 float beat=2*t-.93f*reach;
 float flap=sinf(beat)+.14f*sinf(2*beat-.3f);
 // Project shoulder lift, wrist flexion, and a delayed fan of primaries.
 float wing=sm((y-(blue?-.04f:.04f))/.18f)*sm(((blue?.63f:.73f)-y)/.17f);
 float fan=sinf(beat-.8f+5*(y-hinge))*tip;
 float v=y-wing*(reach*.053f*flap+fan*.016f+(y-hinge)*tip*.095f*flap);
 float u=x+wing*tip*(.019f*flap+.009f*fan);
 float tail=sm((y-.58f)/.34f)*sm((.91f-x)/.26f);
 u+=tail*(.014f*sinf(2*t+8*y)+.012f*sinf(t+19*y));
 if(red||blue){
  float farwing=sm((x-(red?.765f:.86f))/.12f)*sm((.45f-y)/.08f)*sm((y-.14f)/.13f);
  v-=farwing*.023f*sinf(2*t-.6f);
 }
 C a=sample(u,v,side);
 float mask=blue?sm((a.b-a.r-30)/90)*sm((a.g-28)/112):
   sm((a.r-a.b-42)/108)*sm((a.r-100)/115);
 // Protect eyes, beak, torso and claws from the flame field.
 float head=red?.72f:blue?.77f:.82f;
 float zone=sm((sq((x-head)/.19f)+sq((y-.395f)/.097f)-.86f)*2);
 if(red)zone=sm((sq((x-.71f)/.17f)+sq((y-.44f)/.064f)-.85f)*2);
 if(blue)zone=sm((sq((x-.78f)/.22f)+sq((y-.385f)/.091f)-.82f)*2);
 float edge=red?sm((x-.83f)/.13f):blue?sm((.38f-y)/.21f)+tail:sm((.29f-y)/.14f)+sm((y-.61f)/.19f);
 float heat=sat(mask*.94f+edge*.49f)*zone;
 float p=t+side*2.35f;
 float curl=field(14*x+1.6f*sinf(13*y+3*p),11*y+3.1f*sinf(p)+side*30);
 float a1=field(25*x+curl,14*y+4*cosf(p)+side*32);
 float f=sinf(46*y+7*p+3*curl+x*4)+.48f*sinf(103*y+11*p+a1*3);
 float dist=heat*(.0038f*f+.007f*a1);
 C c=sample(u+dist,v+heat*(.006f*curl+.0038f*f),side);
 float emissive=heat*sat(.45f+.35f*f+.46f*curl+.18f*a1);
 C light=blue?C{25,98,152}:C{143,66,8};
 return c*(.985f+.125f*heat*f+.068f*wing*tip*flap)+light*(emissive*emissive*.85f);
}
void sparks(int k,int side,float t){
 for(int i=0;i<88;i++){
  int j=i+100*side;
  float age=fmodf(.5f+.5f*noise[j][9]+t*(i%3+1),1.f);
  float x=.5f+.5f*noise[j][6]+.044f*sinf(age*9+i);
  float y=(k==2?.59f:.99f)-age*(.49f+.29f*noise[j][3]);
  if(i%3==0)y-=.43f;
  if(k==2&&i%2)x=.9f+noise[j][5]*.09f;
  float power=sm(age*5)*sm((1-age)*3)*(.57f+.38f*noise[j][4]);
  C c=(k==1?C{83,207,255}:C{255,142,40})*power;
  glow(x*w,y*h,3.8f,c*.19f,side);
  glow(x*w,y*h,1.35f,c,side);
 }
}
int main(int argc,char**argv){
 _setmode(_fileno(stdin),_O_BINARY);_setmode(_fileno(stdout),_O_BINARY);
 mt19937 gen(231);
 for(auto &row:noise)for(float &v:row)v=gen()/2147483648.f-1;
 int k=atoi(argv[1]);w=atoi(argv[2]);h=atoi(argv[3]);
 int total=w*h*2;
 art.resize(total);frame.resize(total);
 vector<unsigned char> data(total*3);
 if(fread(data.data(),1,data.size(),stdin)!=data.size())return 2;
 for(int i=0;i<total;i++)art[i]={float(data[i*3]),float(data[i*3+1]),float(data[i*3+2])};
 for(int i=0;i<144;i++){
  float t=tau*i/144;
  #pragma omp parallel for num_threads(6) schedule(static,4096)
  for(int j=0;j<total;j++){
   int side=(j%(2*w))>=w;
   float x=(side?2*w-1-j%(2*w):j%(2*w))/float(w),y=(j/(2*w))/float(h);
   if(k==3){
    float m=sm((.76f-y)/.21f)*sm((art[j].b-24)/80.f);
    float surge=sinf(5*t-14*hypotf((x-.69f)*.39f,y-.45f)+side*2);
    frame[j]=art[j]*(1+m*(-.25f+.16f*surge+.1f*sinf(9*t+7*y)));
   }else frame[j]=fire(k,side,x,y,t);
  }
  for(int side=0;side<2;side++)if(k==3)tesla(i,side);else sparks(k,side,i/144.f);
  for(int j=0;j<total;j++){
   C c=frame[j];data[3*j]=clamp(c.r,0.f,255.f);data[3*j+1]=clamp(c.g,0.f,255.f);data[3*j+2]=clamp(c.b,0.f,255.f);
  }
  if(fwrite(data.data(),1,data.size(),stdout)!=data.size())return 3;
 }
}
