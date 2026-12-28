import conftest, pygame as p, numpy as np, random, math, subprocess, sys
from pathlib import Path
from functools import lru_cache
from game import Game
from math import sin, cos, pi, tau
out=Path(__file__).parent
colors=[(255,185,69),(21,232,255),(255,76,45)]
names=['VIGIE','SPECTRE','VERROUILLAGE']
desc=['Rotation lente et continue','Balayage lumineux décalé','Pointage rapide et double impulsion']
K=3
N=240
def smooth(x):
 x=min(1,max(0,x))
 return x*x*(3-2*x)
@lru_cache(None)
def model(j,i,pose=None):
 t=i/N
 a=t*tau
 amp=(1-cos(a))/2
 if pose is not None:amp=pose
 if j==2:amp=smooth((t-.10)/.22)-smooth((t-.61)/.34)
 pulse=sum(math.exp(-((t-k)/.031)**2) for k in (.37,.49)) if j==2 else .3+.15*cos(2*a)
 yaw=.47+amp*.91
 el=.69+.09*sin(a) if j==0 else .60+.19*amp
 n=np.array([-cos(el)*cos(yaw),-sin(el),cos(el)*sin(yaw)])
 u=np.array([sin(yaw),0,cos(yaw)])
 v=np.cross(n,u)
 s=p.Surface((112*K,112*K),p.SRCALPHA)
 def pt(q):return tuple(round(x*K) for x in q[:2])
 def ln(c,b,e,w=1):p.draw.line(s,c,pt(b),pt(e),round(w*K))
 def dot(c,b,r):p.draw.circle(s,c,pt(b),round(r*K))
 def ring(c,b,r,w):p.draw.circle(s,c,pt(b),round(r*K),round(w*K))
 dark=(5,10,26);silver=(172,204,241);blue=(55,75,116);hi=(241,252,255);col=colors[j]
 for y,w,c,h in [(94,18,dark,6),(94,16,blue,4),(92,15,silver,1),(89,12,dark,4),(88,10,blue,3),(86,10,silver,1),(82,8,dark,5),(81,7,blue,4)]:
  p.draw.rect(s,c,((75-w)*K,y*K,2*w*K,h*K))
 for x in (68,73,78):ln(col,(x,90),(x+2,90),1.2)
 center=np.array([56,56,0])+n*5
 hinge=(75,78)
 for w,c in [(8,dark),(5,blue),(2,silver)]:
  p.draw.lines(s,c,False,[pt(q) for q in [(77,84),(87,82),(92,75),(92,67)]],w*K)
 for y in (67,70,73,76):ln(dark,(89,y),(95,y),1.25)
 for x,c in [(62,dark),(65,blue),(67,silver),(72,blue),(78,dark),(82,blue),(85,dark)]:
  ln(c,(x,94),(x,98),2)
 for w,c in [(15,dark),(11,blue),(7,silver),(4,dark)]:ln(c,hinge,center,w)
 for r,c in [(10,dark),(8,silver),(6,blue),(4,dark),(2,col)]:dot(c,hinge,r)
 for z in range(6):
  angle=z*tau/6+yaw
  dot(dark,(75+7*cos(angle),78+7*sin(angle)),.83)
 R=38
 def point(theta,r=1):return center+R*r*(cos(theta)*u+sin(theta)*v)+n*8*r*r
 def arc(c,r,w,off=0,start=0,end=tau):
  p.draw.lines(s,c,False,[pt(point(z,r)+n*off) for z in np.linspace(start,end,1+round(16*(end-start)))],round(w*K))
 arc(dark,1,6,-3)
 arc(blue,1,3,-3)
 arc(silver,1,1,-2)
 sectors=[16,12,10][j]
 rr,th=np.meshgrid(np.linspace(0,1,17),np.linspace(0,tau,sectors*6+1),indexing='ij')
 d=np.cos(th)[...,None]*u+np.sin(th)[...,None]*v
 xy=np.rint((center+R*rr[...,None]*d+8*rr[...,None]**2*n)[...,:2]*K).astype(int).tolist()
 norm=n-.42*rr[...,None]*d
 norm/=np.linalg.norm(norm,axis=2,keepdims=True)
 lit=np.maximum(0,norm@[-.43,-.65,.62])
 gloss=np.maximum(0,norm@[-.4,-.54,.74])**45
 bright=(.23+.46*lit+.39*gloss+.10*np.sin(3*th+2*yaw)+.07*np.cos(7*th))*(.38+.62*np.sqrt(rr))
 if j==1:bright*=.48
 if j==2:bright*=.68
 rgb=bright[...,None]*[181,211,255]+gloss[...,None]*[45,38,32]
 if j==1 and pose is None:rgb+=np.exp(-((a*2-th)%tau)*2.6)[...,None]*[0,142,163]
 if j==2:rgb+=pulse*(1-rr[...,None])*[179,41,4]
 rgb=rgb.clip(0,255).astype(int).tolist()
 for k in range(16):
  for m in range(6*sectors):
   p.draw.polygon(s,rgb[k][m],[xy[k][m],xy[k+1][m],xy[k+1][m+1],xy[k][m+1]])
 for r in (.31,.63,.88):
  arc(dark,r,.45)
  if j==1:arc(col,r+.012,.55)
 for m in range(sectors):
  z=m*tau/sectors
  ln(dark,point(z,.17),point(z),1.3 if j==2 else .7)
  ln(silver if j!=1 else blue,point(z+.026,.4),point(z+.026),.42)
  dot(dark,point(z+.12,.935),1.1)
  dot(hi,point(z+.12,.935),.47)
 arc(dark,1,3.8)
 arc(silver,1,1.8)
 arc(dark,.2,3)
 arc(col,.18,1)
 for m in range(sectors):
  z=m*tau/sectors
  if j==2:
   arc(dark,1,5,0,z+.05,z+.55)
   arc((184,103,54),1,3,0,z+.06,z+.54)
  arc(col,1,1.45 if j else 1,0,z+.08,z+tau/sectors-.08)
 if j==1 and pose is None:ln(hi,point(a*2,.18),point(a*2),1)
 tip=center+n*43
 for z in (0,2.1,4.2):
  b=point(z,.81)
  ln(dark,b,tip,2.4);ln(silver,b,tip,1);dot(dark,b,2);dot(hi,b,1)
 for w,c in [(10,dark),(7,blue),(4,silver)]:ln(c,tip-n*8,tip,w)
 for r,c in [(6,dark),(4.5,col),(2,hi)]:dot(c,tip,r)
 if pulse>.02:
  glow=p.Surface(s.get_size())
  for r in range(16,0,-1):p.draw.circle(glow,[int(x*pulse*(1-r/17)**2) for x in col],pt(tip),K*r)
  s.blit(glow,(0,0),special_flags=p.BLEND_RGB_ADD)
  if pulse>.5:ln(hi,tip-[9*pulse,0,0],tip+[9*pulse,0,0],.85)
 return s

if 'atlas' in sys.argv:
 atlas=p.Surface((112*16,112*8),p.SRCALPHA)
 for i in range(128):
  img=p.transform.smoothscale(model(1,0,i/127),(112,112))
  atlas.blit(img,(112*(i%16),112*(i//16)))
 p.image.save(atlas,'assets/sprites/spectre.png')
 sys.exit()
random.seed(43)
g=Game()
g._intro_done=True
g.fade_phase=None
g.play_mode='solo'
g._begin_run()
g.stage=5
g._setup_stage(5)
g.stage_transition=None
g.player.set_ship('shield','red')
g.player.y=625
b=g.boss_saucer
ds=[d for d in b.decorations if d.kind=='dish']
for d in ds:d.draw=lambda surf:None
screen=g.screen.subsurface(((g.screen.get_width()-1280)//2,0,1280,720))
def tick():
 g.player.invulnerable=1.14
 g.dt=1/60
 g.update()
 g.draw()
for _ in range(12):tick()
def pos(d):return round(d.x)-56,round(d.y)-56
@lru_cache(None)
def font(size,f):return p.font.Font('assets/fonts/'+f+'.ttf',size)
def label(s,txt,size,x,y,c=(220,233,251),face='Play-Regular'):
 im=font(size,face).render(txt,True,c)
 s.blit(im,im.get_rect(center=(x,y)))
def scene(j,i):
 s=screen.copy()
 for k,d in enumerate(ds):
  im=model(j,(i+k*[34,72,21][j])%N)
  s.blit(p.transform.smoothscale(p.transform.flip(im,k,False),(112,112)),pos(d))
 label(s,names[j],25,640,434,colors[j],'Audiowide-Regular')
 label(s,desc[j],21,640,470)
 return s
def board(i):
 s=p.Surface((1280,720));s.fill((6,10,22))
 label(s,'PHENIX REBIRTH     /     STAGE 05',18,640,46,(108,165,208),'Play-Bold')
 label(s,'Paraboles de la soucoupe',36,640,98,(235,242,255),'Audiowide-Regular')
 for j in range(3):
  x=223+j*417
  p.draw.rect(s,(17,27,47),(x-198,163,396,481),border_radius=12)
  X,Y=pos(ds[0])
  im=p.transform.scale(screen.subsurface((X-10,Y-5,132,123)),(396,369))
  im.blit(model(j,i),(30,15))
  s.blit(im,(x-198,163))
  p.draw.line(s,colors[j],(x-198,532),(x+197,532),2)
  label(s,names[j],23,x,571,colors[j],'Audiowide-Regular')
  label(s,desc[j],20,x,608)
 return s
p.image.save(board(98),out/'Paraboles.png')
p.image.save(scene(0,42),out/'Vigie.png')
if 'film' in sys.argv:
 proc=subprocess.Popen(['bin/ffmpeg.exe','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-framerate','60','-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart',str(out/'Comparatif-60Hz.mp4')],stdin=subprocess.PIPE)
 for i in range(N):proc.stdin.write(p.image.tobytes(board(i),'RGB'))
 for j in range(3):
  for i in range(N):
   tick()
   proc.stdin.write(p.image.tobytes(scene(j,i),'RGB'))
 proc.stdin.close()
 assert proc.wait()==0
g.running=False
