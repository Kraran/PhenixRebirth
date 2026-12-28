"""Procedural half-shells, mirrored about the hangar. Units are game pixels."""
import math
import pygame as pg
import numpy as np
from math import sin, cos, pi, tau
K=3
DARK=(3,8,20)
WHITE=(207,238,255)
CYAN=(26,223,255)
METAL=(96,135,174)
RED=(255,75,49)
GOLD=(236,162,72)
def pt(q):
    r,y=q
    return (round((420-r)*K),round(y*K))
def path(s,col,points,w=1):
    pg.draw.lines(s,col,False,[pt(q) for q in points],max(1,round(w*K)))
def poly(s,col,points):
    pg.draw.polygon(s,col,[pt(q) for q in points])
def disc(s,col,r,y,rad):
    pg.draw.circle(s,col,pt((r,y)),round(rad*K))

class Shell:
    def __init__(self,j):
        self.j=j
        self.tracks=[]
        self.vents=[]
        self.face=pg.Surface((420*K,347*K))
        self.face.fill(DARK)
        self.structure()
        self.static=pg.transform.smoothscale(self.face,(840,694))
        # Lighting passes are in object space so glints never slide off the hull.
        u,v=np.indices(self.static.get_size(),dtype=np.float32)/2
        self.r=420-u
        self.y=v
        self.normal=pg.surfarray.array3d(self.static)[:,:,2].astype('f')/255
        self.phase=self.r+.53*self.y
        self.detail=pg.Surface(self.static.get_size())
        self.half=pg.Surface((420,347))
        self.frame=pg.Surface((840,347),pg.SRCALPHA)
        self.masks={}
    def panel(self,pts,brightness=1.,bolt=True,edge=1):
        j=self.j
        s=self.face
        coords=[pt(q) for q in pts]
        xs,ys=zip(*coords)
        x0,y0=min(xs),min(ys)
        w,h=max(xs)-x0+1,max(ys)-y0+1
        tile=pg.Surface((w,h))
        u,v=np.indices((w,h),dtype=np.float32)
        r=420-(u+x0)/K
        y=(v+y0)/K
        u/=w;v/=h
        spec=np.exp(-((r+.32*y-155)/49)**2)+.55*np.exp(-((r-.41*y-249)/24)**2)
        rng=np.random.default_rng(x0*128+y0)
        grain=.044*rng.normal(size=(w,h))+.019*rng.normal(size=(1,h))
        level=(.73+.24*cos(x0*.17)+.18*(1-v)+.35*spec+.13*np.cos(v*3.1)+grain)*brightness
        if j==0:
            level+=.21*np.exp(-((u-.24+.32*v)/.23)**2)
        if j==2:
            level+=.14*np.cos(5*v-2*u)
        rgb=level[...,None]*np.array([(81,109,145),(54,77,111),(26,48,87)][j])
        rgb+=spec[...,None]*[24,26,29]
        if j==2:
            # Fine recessed honeycomb on ceramic panels.
            yy=y%5; xx=(r+(y//5%2)*3)%6
            rgb[(abs(xx-3)>.95*3)|(abs(yy-2.5)+abs(xx-3)*.52>3.64)]*=.78
        pg.surfarray.blit_array(tile,np.clip(rgb,0,255).astype('uint8'))
        tile.set_colorkey((0,0,0))
        mask=pg.Surface((w,h))
        pg.draw.polygon(mask,(255,255,255),[(x-x0,y-y0) for x,y in coords])
        tile.blit(mask,(0,0),special_flags=pg.BLEND_RGB_MULT)
        s.blit(tile,(x0,y0))
        pg.draw.lines(s,DARK,True,coords,round(K*[2,3,1.35][j]*edge))
        # Inset chamfers, with a bright upper bevel and a shadow under the lip.
        cx=sum(xs)/len(xs);cy=sum(ys)/len(ys)
        inner=[(round(x+(cx-x)*min(.32,4*K/w)),round(y+(cy-y)*min(.35,4*K/h))) for x,y in coords]
        pg.draw.lines(s,(53,78,114),True,inner,2)
        pg.draw.line(s,[(202,229,249),(148,175,195),(68,119,164)][j],*inner[:2],3)
        pg.draw.line(s,(16,27,51),*inner[-2:],3)
        if bolt and j!=2 and w>24*K and h>10*K:
            for x,y in [inner[0],inner[1]]:
                x+=round((cx-x)*min(.25,7*K/w))
                y+=round((cy-y)*min(.35,6*K/h))
                pg.draw.circle(s,DARK,(x,y),5)
                pg.draw.circle(s,(164,187,209),(x,y-1),3)
                pg.draw.circle(s,shadow:=(19,32,55),(x,y),1)
    def track(self,pts,width=1.6,color=CYAN):
        s=self.face
        path(s,DARK,pts,width+3)
        path(s,(23,84,108) if color==CYAN else (114,39,25),pts,width+1.25)
        path(s,color,pts,width)
        self.tracks.append((pts,color))
    def grille(self,x,y,w,h,slant):
        s=self.face
        poly(s,DARK,[(x,y),(x+w,y),(x+w+slant,y+h),(x+slant,y+h)])
        path(s,METAL,[(x,y),(x+slant,y+h),(x+slant+w,y+h)],.9)
        self.vents.append((x,y,w,h,slant))
    def structure(self):
        j=self.j
        s=self.face
        # Crown and panoramic cockpit surround.
        for n in range(3):
            y1,y2=[(0,9),(9,19),(19,31)][n]
            r1,r2=[(14,80),(80,107),(107,130)][n]
            self.panel([(-3,y1),(r1,y1),(r2,y2),(-3,y2)],.8)
        self.panel([(-3,6),(26,6),(46,24),(82,24),(82,33),(-3,33)],1.2)
        self.panel([(72,29),(87,26),(109,160),(83,160)],1.1)
        self.panel([(0,152),(103,152),(113,164),(-4,164)],.95,False)
        for y in (53,96,132):
            r=79+.105*(y-30)
            path(s,DARK,[(r,y-8),(r+2,y+7)],6)
            path(s,CYAN if j!=1 else GOLD,[(r,y-7),(r+2,y+6)],1.5)
        for i in range(3):
            path(s,CYAN if j!=1 else GOLD,[(4+i*6,27),(8+i*6,22)],2)
        # Radial dome, landing shoulders and lower concentric armor courses.
        if j==0:
            rows=[(27,84,124),(52,89,158),(81,94,199),(98,97,253),(122,101,354),
                  (151,105,391),(181,108,421)]
            lower=[(228,-4,393),(247,-4,343),(270,-4,254),(287,-4,176),(299,-4,92)]
        elif j==1:
            rows=[(27,84,124),(63,91,170),(91,96,221),(109,99,303),(145,104,382),(181,112,421)]
            lower=[(228,-4,393),(263,-4,289),(285,-4,182),(299,-4,92)]
        else:
            rows=[(27,84,124),(58,90,165),(88,96,209),(115,99,332),(154,104,391),(181,108,421)]
            lower=[(228,-4,396),(254,-4,325),(283,-4,196),(299,-4,92)]
        for underneath,course in enumerate((rows,lower)):
            for k,((y,a,b),(z,c,d)) in enumerate(zip(course,course[1:])):
                count=max(1,round((b-a+d-c)/[104,139,195][j]))
                for i in range(count):
                    ra=a+(b-a)*i/count;rb=a+(b-a)*(i+1)/count
                    rc=c+(d-c)*i/count;rd=c+(d-c)*(i+1)/count
                    self.panel([(ra,y),(rb,y),(rd,z),(rc,z)],(.68 if underneath else .98)*(.9+.16*sin(4*i+1.6*k)))
        # Seat the dishes and ports on matched hardpoints.
        self.panel([(185,87),(260,87),(293,103),(205,103)],.74,False)
        self.panel([(287,113),(321,113),(358,132),(349,156),(301,149)],.7,False)
        for y,r in [(181,420),(227,397)]:
            for i in range(8):
                a=(r+4)*i/8-4;b=(r+4)*(i+1)/8-4
                self.panel([(a,y),(b,y),(b-5,y+11),(a-5,y+11)],.66,False)
                path(s,(196,42,38),[(a+7,y+9),(b-7,y+9)],.65)
                for q in (a+5,b-5):
                    disc(s,DARK,q,y+5,1.3);disc(s,METAL,q,y+4.7,.74)
        self.panel([(-4,162),(105,162),(128,182),(-4,182)],1.02)
        self.panel([(-3,161),(26,161),(38,181),(-3,181)],.68,False)
        # Keel, collar and tip.
        for i,(y,r,z,q) in enumerate([(279,101,297,73),(297,73,314,52),(314,52,329,32),(329,32,344,12)]):
            self.panel([(-4,y),(r,y),(q,z),(-4,z)],.72)
            self.panel([(-3,y),(r*.45,y),(q*.51,z),(-3,z)],1.03,False)
            path(s,CYAN if j!=1 else RED,[(r*.58,y+4),(q*.66,z-3)],1.6)
        self.panel([(-3,235),(51,235),(31,280),(-3,280)],.82)
        self.grille(0,244,31,26,-9)
        self.track([(45,243),(30,274),(11,274)],1.25)
        if j==0:
            self.track([(82,20),(112,32),(145,68),(162,68),(183,90)])
            self.track([(136,112),(185,112),(201,128),(249,128),(282,160),(381,160),(403,178)],1.65)
            self.track([(362,241),(284,241),(255,259),(188,259),(169,278),(124,278)],1.55)
            self.grille(161,157,48,19,15)
            self.grille(85,242,42,18,-12)
            self.grille(111,77,21,12,4)
        elif j==1:
            for r,y,w,h,z in [(109,65,41,23,9),(132,114,104,28,21),(56,242,73,19,-13),(177,245,65,15,-18)]:
                self.grille(r,y,w,h,z)
            self.panel([(113,145),(212,145),(259,181),(142,181)],1.35)
            self.panel([(221,145),(258,145),(297,181),(268,181)],1.15)
            self.track([(86,19),(114,33),(134,54),(152,54)],1.6)
            self.track([(117,99),(182,99),(204,118),(241,118),(269,143)],1.7)
            self.track([(128,151),(155,173),(241,173)],1.4,RED)
            self.track([(161,239),(138,264),(82,264)],1.8)
            for x in (167,183,199):
                path(s,GOLD,[(x,152),(x+13,165)],5)
            for x in range(56,95,9):
                path(s,GOLD,[(x,169),(x+5,176)],3)
        else:
            for k in range(3):
                self.track([(73+k*6,18),(93+k*6,27),(117+k*6,55),(125+k*6,80),(152+k*7,102),
                            (212+k*7,102),(237+k*7,128),(259+k*7,128),(290+k*7,162),(366+k*7,162),(389+k*7,178)],1.55 if k==1 else .7)
                self.track([(350-k*7,240),(306-k*7,250),(252-k*7,250),(222-k*7,269),(168-k*7,269),
                            (149-k*7,281),(89-k*7,281)],1.4 if k==0 else .7)
            self.track([(104,117),(148,145),(206,145),(236,175)],1.5)
            for r,y in [(150,145),(211,103),(170,269),(278,151)]:
                for size,col in [(7,DARK),(5,(37,147,189)),(4,DARK),(2.3,CYAN),(1,WHITE)]:
                    disc(s,col,r,y,size)
            self.grille(121,160,63,14,9)
        self.track([(36,170),(52,170),(58,176),(97,176)],.95)
        # Bevelled outline of the hangar.
        path(s,DARK,[(0,32),(74,32),(87,152),(0,152)],4)
        path(s,METAL,[(0,30),(74,30),(89,150)],.85)
        poly(s,(0,0,0),[(-2,33),(73,33),(85,151),(-2,151)])

    def render(self,base,t,load):
        j=self.j
        d=self.detail
        d.blit(self.static,(0,0))
        # Traveling specular lobe across curved metal.
        arr=pg.surfarray.pixels3d(d)
        phase=self.phase-(t*155%650-65)
        sheen=np.maximum(0,1-np.abs(phase)/[64,37,51][j])**2*self.normal*[75,57,79][j]
        for k,f in enumerate((.65,.91,1)):
            arr[:,:,k]=np.minimum(255,arr[:,:,k]+sheen*f)
        del arr
        def stroke(color,points,w):
            pg.draw.lines(d,color,False,[(round(840-2*r),round(2*y)) for r,y in points],w)
        for n,(x,y,w,h,slant) in enumerate(self.vents):
            lift=.22+.72*(.5+.5*cos(t*4.3+n*.72))**2 if j==1 else .28+.2*sin(t*3+n)**2
            lift=min(1.,lift+.44*load)
            col=(round(126+129*lift),round(26+48*lift),22) if j==1 else (9,round(75+145*lift),round(100+150*lift))
            for i in range(5):
                v=(i+.5)/5
                q=x+slant*v
                stroke(col,[(q+2,y+h*v),(q+w-2,y+h*v)],max(1,round(lift*h*.34)))
                edge=y+h*v-1.8*lift
                stroke((104,136,166),[(q+1,edge),(q+w-1,edge)],2)
                if j==1:
                    stroke((244,205,127),[(q+4,edge),(q+9,edge)],1)
        for n,(line,color) in enumerate(self.tracks):
            lengths=[math.dist(a,b) for a,b in zip(line,line[1:])]
            span=sum(lengths)
            u=((t*[99,79,157][j]+n*23)%(span+54))-18
            for (r,y),(q,z),length in zip(line,line[1:],lengths):
                a=max(0,u-22);b=min(length,u)
                if b>a:
                    stroke(WHITE,[(r+(q-r)*s/length,y+(z-y)*s/length) for s in (a,b)],3 if j==2 else 2)
                if j==2 and 0<u<=length:
                    x=r+(q-r)*u/length
                    yy=y+(z-y)*u/length
                    pg.draw.circle(d,WHITE,(round(840-2*x),round(2*yy)),5)
                    d.blit(glow,(round(840-2*x)-28,round(2*yy)-28),special_flags=pg.BLEND_RGB_ADD)
                u-=length
        for y in (186,231):
            for r in range(21,375,49):
                k=.5+.5*cos(r*.049+t*5)
                stroke((int(84+170*k),int(21+65*k),int(24+48*k)),[(r,y),(r+8,y)],3)
        pg.transform.smoothscale(d,(420,347),self.half)
        self.frame.blit(self.half,(0,0))
        self.frame.blit(pg.transform.flip(self.half,True,False),(420,0))
        pg.surfarray.pixels_alpha(self.frame)[:]=pg.surfarray.pixels_alpha(base)
        return self.frame
glow=pg.Surface((56,56))
for radius in range(28,0,-1):
    a=(1-radius/28)**2
    pg.draw.circle(glow,(int(22*a),int(187*a),int(244*a)),(28,28),radius)
