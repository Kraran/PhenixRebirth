// Standalone procedural comet sprites. Run from an x64 Developer Prompt.
// cl /O2 /fp:fast /std:c++17 /Fo:build\comet.obj /Fe:build\comet.exe propositions\comete\comet.cpp
#include <cmath>
#include <cstdio>
#include <algorithm>
#include <random>
using namespace std;
constexpr float tau=6.2831853f;
float clamp1(float a){return clamp(a,0.f,1.f);}
float smooth(float x){x=clamp1(x);return x*x*(3-2*x);}
float sq(float a){return a*a;}
float g(float a){return expf(-a*a);}
float grid[256][256];
float noise(float x,float y){
 int i=int(floorf(x)),j=int(floorf(y));
 float a=smooth(x-i),b=smooth(y-j);
 auto line=[&](int k){return grid[k&255][i&255]*(1-a)+grid[k&255][(i+1)&255]*a;};
 return line(j)*(1-b)+line(j+1)*b;
}
struct C{
 float r,g,b;
 C operator+(C v)const{return {r+v.r,g+v.g,b+v.b};}
 C operator*(float f)const{return {r*f,g*f,b*f};}
};
unsigned char pixels[270][480][4];
void draw(int k,float t){
 C cold={.12f,.55f,1},ice={.36f,1,.97f},gold={1,.45f,.08f},hot={1,.14f,.025f},white={1,1,1};
 C tint=k==4?C{.18f,.89f,1}:k==1?ice:k==2?cold:gold;
 for(int y=0;y<270;y++)for(int x=0;x<480;x++){
 float X=x-350.f,Y=y-185.f,u=-.905f*X-.4255f*Y,v=-.4255f*X+.905f*Y;
 float r=sqrtf(u*u+v*v),s=max(0.f,u),h=s/365,theta=t*tau;
 float m=noise(u*.037f+2*cosf(theta),v*.16f+2*sinf(theta));
 float f=noise(u*.095f+3*cosf(theta),v*.53f+3*sinf(theta));
 float q=sinf(u*.057f-theta*3+m*.4f)+.55f*sinf(u*.12f-theta*5);
 float w=8+s*.086f;
 float z=v-q*w*.10f;
 float fall=smooth((366-s)/195)*smooth((u+20)/32)*expf(-s*.0038f);
 C col={0,0,0};
 if(k==1||k==4){
 // Broad turquoise coma, separated blue ion tail and curved dust veil.
 col=cold*(.62f*g((z-46*h*h)/(w*.47f))+.3f*g(z/w));
 col=col+ice*(.47f*g((z+49*h*h)/(w*1.17f))*(1+.31f*m));
 }else if(k==2){
 col=cold*(.72f*g(z/(1.35f*w))*(1+.43f*m+.19f*f));
 col=col+C{.65f,.7f,1}*(.42f*g((z+w*.65f)/(.55f*w)));
 }else{
 col=hot*(1.15f*g(z/w)*(1+.4f*m+.27f*f));
 col=col+gold*(1.25f*g((z+w*.18f)/(.46f*w)));
 }
 for(int j=0;j<16;j++){
 float a=grid[j][4],d=grid[j][5];
 float edge=(k==1||k==4)?(j%2?46:-49)*h*h:0;
 float path=a*(9+s*(k==2?.115f:.073f))+edge+(2+5*h)*sinf(.024f*s-theta*(j%3+1)+j*3.1f)+m*.8f;
 float streak=g((v-path)/(.72f+(j%4)*.43f+h*1.2f))*(.54f+.27f*sinf(s*.071f-theta*4+j)+.17f*f);
 col=col+(j%3?tint:white)*((k==3?.78f:.47f)*streak*smooth((340+35*d-s)/125));
 }
 col=col*fall;
 float pulse=1+.06f*sinf(theta*3);
 col=col+tint*((.27f*g(r/46)+.9f*g(r/23))*pulse);
 float alpha=0;
 if(k==2||k==4){
 float a=atan2f(v,u)+theta;
 float rad=16+1.6f*sinf(3*a)+1.2f*cosf(5*a)+.7f*cosf(11*a);
 float depth=sqrtf(max(0.f,rad*rad-r*r));
 float xx=(u*cosf(theta)+depth*sinf(theta)),zz=depth*cosf(theta)-u*sinf(theta);
 float n=noise(xx*.23f+v*.1f,zz*.27f+v*.21f)+.6f*noise(xx*.65f,v*.72f+zz*.24f);
 float rim=g((r-rad)/2.6f);
 float lit=clamp1(.41f-u*.032f-v*.034f+.4f*n);
 C rock=C{.04f,.09f,.18f}+C{.69f,.87f,1}*(lit*lit)+ice*(rim*.63f);
 alpha=smooth(rad-r+1);
 col=col*(1-alpha)+rock*alpha+ice*(.62f*g((r-rad-2)/4));
 }else{
 float core=k==1?10:16;
 col=col+white*(3.4f*g(r/core))+tint*(1.8f*g(r/(core*1.6f)));
 if(k==3)col=col+gold*(2.5f*g((r-23-.8f*m)/1.9f)*smooth((14-u)/20));
 else col=col+ice*(.61f*g(Y/1.1f)*g(X/38)+.42f*g(X/.98f)*g(Y/25));
 }
 float fade=smooth(min(min(x,479-x),min(y,269-y))/16.f);
 auto tone=[&](float a){return 1-expf(-a*1.28f);};
 float R=tone(col.r),G=tone(col.g),B=tone(col.b);
 float A=max({alpha,R,G,B,.00001f});
 auto p=pixels[y][x];p[0]=255*R/A;p[1]=255*G/A;p[2]=255*B/A;p[3]=255*A*fade;
 }
 // Suspended icy dust or incandescent fragments moving away from the head.
 for(int i=0;i<230;i++){
 float h=fmodf(.5f+.5f*grid[i][1]+t*(i%2+1),1.f),u=13+312*h;
 float v=grid[i][2]*(14+56*h)+sinf(h*8+i)*4;
 float cx=350-.905f*u-.4255f*v,cy=185-.4255f*u+.905f*v;
 float len=(k==3?5:k==4?4:1.6f)*(1.12f+grid[i][6]);
 for(int y=max(0,int(cy)-8);y<min(270,int(cy)+9);y++)for(int x=max(0,int(cx)-14);x<min(480,int(cx)+15);x++){
 float X=x-cx,Y=y-cy;
 float lum=g((.905f*X+.4255f*Y)/len)*g((-.4255f*X+.905f*Y)/(.72f+.4f*grid[i][7]))*smooth(h*10)*smooth(1-h)*(.76f+.45f*grid[i][3]);
 auto p=pixels[y][x];float a=p[3]/255.f;
 C spark=k==4?C{.22f,.62f,1}:tint;
 C c=(i%3?spark:white)*lum+C{p[0]/255.f,p[1]/255.f,p[2]/255.f}*a;
 float b=min(1.f,max({a,c.r,c.g,c.b,.0001f}));
 p[0]=255*clamp1(c.r/b);p[1]=255*clamp1(c.g/b);p[2]=255*clamp1(c.b/b);p[3]=255*b+.5f;
 }}
}
int main(int argc,char**){
 mt19937 gen(428);
 for(auto &row:grid)for(float &v:row)v=gen()/2147483648.f-1;
 bool game=argc>1;
 FILE *out=fopen(game?"build/comet-game.rgba":"build/comet.rgba","wb");
 if(!out)return 1;
 for(int i=0;i<120;i++)for(int k=game?3:1;k<=(game?4:3);k++){
 draw(k,i/120.f);fwrite(pixels,1,sizeof pixels,out);
 }
 fclose(out);
}
