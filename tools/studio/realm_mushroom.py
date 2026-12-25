"""Mushroom forest: the starter outfit and the costumes to unlock"""
from bean import *
def on(R,Hh,cy,a,t,k=.96,cz=-.01):   # a point on a mushroom cap and which way it faces
    x,z=np.cos(a)*np.sin(t*np.pi/2)*R,np.sin(a)*np.sin(t*np.pi/2)*R*k;y=np.cos(t*np.pi/2)*Hh;n=V(x/R**2,y/Hh**2,z/(R*k)**2);return V(x,cy+y,z+cz),n/np.linalg.norm(n)
def spot(b,c,n,s,slot='Spots',th=.013,w=None):
    f=lambda p:np.sqrt(((p-c)-((p-c)@n)[...,None]*n).__pow__(2).sum(-1)/s**2+((p-c)@n)**2/th**2+1e-9)*th-th;m=s+.01;b.add(f,c-m,c+m,slot,min(.0056,s*.16),w,.35)
def leaves(b,slot,n=9,L=.085,out=1.30,y=NK,wid=.050,ph=.17):
    r0=fr(0,y)
    def f(p):
        d=9
        for i in range(n):a=i*2*np.pi/n+ph;s,c=np.sin(a),np.cos(a);rx=np.interp(abs(s),(0,1),(r0,TR[0]*.98));d=np.minimum(d,cone(p,(s*rx*.97,y-.002,c*r0*1.02),(s*rx*out,y-L,c*r0*(out+.02)),wid,.006))
        return d+.004
    b.add(f,(-.36,y-L-.03,-.32),(.36,y+.06,.32),slot,.0070,None,.2)
def tiny(b,x,y,z,r,cap='Caps',stem='Stems',lean=(0,1,0),w=None,dots=True):   # a small mushroom
    n=V(*lean)/np.linalg.norm(lean);c=V(x,y,z);t=c+n*r*1.5
    b.add(lambda p:cone(p,c,t,r*.42,r*.34),np.minimum(c,t)-r*.5,np.maximum(c,t)+r*.5,stem,r*.13,w,.25)
    def cp(p):q=p-t;h=q@n;s=np.linalg.norm(q-h[...,None]*n,axis=-1);k=np.sqrt((s/r)**2+(h/(r*.86))**2+1e-9);return np.maximum((k-1)*r*.8,-h)
    b.add(cp,t-r*1.1,t+r*1.1,cap,r*.11,w,.25)
    if dots:
        u=np.cross(n,V(.3,.1,1));u/=np.linalg.norm(u);v=np.cross(n,u)
        for a,k in((.5,.75),(2.6,.62),(4.4,.8),(3.5,.12)):d=n*np.cos(k*1.4)*.86+(u*np.cos(a)+v*np.sin(a))*np.sin(k*1.4);b.ball(t+d*r,(r*.20,)*3,'Spots',d,np.pi*.5,10,w)
def starter():
    b=Bag();pants(b,'Pants');shoes(b,'Boots',cuff='Leaves');shirt(b,'Tunic',puff=.012,sleeve=.02,wave=lambda p:.010*np.sin(np.arctan2(p[...,0],p[...,2])*9)-.018);cuffs(b,'Leaves',1.24,.022);belt(b,HEM+.055,'Belt',gem='Gem');leaves(b,'Leaves')
    # shoulder caps
    for s in(-1,1):
        c=V(s*(SX+.026),SY+.012,0);n=V(s*.55,.83,0);n/=np.linalg.norm(n);r=.088
        def cp(p):q=p-c;h=q@n;t=np.linalg.norm(q-h[...,None]*n,axis=-1);k=np.sqrt((t/r)**2+(h/.070)**2+1e-9);return cut((k-1)*.070,h,.006)
        b.add(cp,c-.11,c+.11,'Caps',.0060,.35,.2);u=V(0,0,1);v=np.cross(n,u)
        for a,k in((.4,.62),(1.9,.70),(3.4,.60),(5.0,.72),(0,.0)):d=n*np.cos(k*1.45)*.070+(u*np.cos(a)+v*np.sin(a))*np.sin(k*1.45)*r;b.ball(c+d,(.0165,)*3,'Spots',d,np.pi*.5,10,.35)
    # pouch on the belt
    px,py,pz=.150,HEM+.018,fr(.150,HEM+.03)+.022;b.add(lambda p:boxy(p,(px,py,pz),(.046,.044,.030),2.6),(px-.06,py-.06,pz-.05),(px+.06,py+.06,pz+.05),'Belt',.0056,None,.2);b.add(lambda p:both(boxy(p,(px,py,pz),(.050,.048,.034),2.6),-(p[...,1]-py-.006+abs(p[...,0]-px)*.25),.005),(px-.06,py-.06,pz-.05),(px+.06,py+.06,pz+.05),'Straps',.0056,None,.2);b.ball((px,py+.004,pz+.034),(.009,.009,.006),'Buckle',m=10)
    # basket of mushrooms on the back, because that is what you see while playing
    z=bk(0,TC[1]+.02)-.060;y=TC[1]+.005
    weave=lambda p:.0030*np.sin(np.arctan2(p[...,0],p[...,2]-z)*10)*np.sign(np.sin(p[...,1]*130))
    b.add(lambda p:cut(boxy(np.stack([p[...,0]/(1+(p[...,1]-y)*1.3),p[...,1],p[...,2]],-1),(0,y-.01,z),(.128,.108,.078),2.8)+weave(p),-(p[...,1]-y-.062),.004),(-.16,y-.13,z-.10),(.16,y+.08,z+.09),'Basket',.0060,None,.5);b.add(lambda p:np.sqrt((boxy(p*V(1,0,1)+V(0,y,0),(0,y,z),(.138,.1,.082),2.6))**2+(p[...,1]-y-.066)**2)-.013,(-.17,y+.045,z-.11),(.17,y+.09,z+.10),'Straps',.0060,None,.25)
    tiny(b,-.055,y+.045,z-.01,.066,lean=(-.35,1,-.15));tiny(b,.060,y+.040,z-.018,.054,lean=(.45,1,-.2));tiny(b,.010,y+.040,z-.040,.040,'Caps2',lean=(.05,1,-.6));tiny(b,.012,y+.055,z+.020,.044,'Caps2',lean=(.1,1,.1))
    for s in(-1,1):b.add(lambda p:both(np.minimum(core(p),torso(p))-.026,np.maximum(abs(p[...,0]-s*(.115+.20*np.clip(p[...,1]-.36,0,.2)))-.014,p[...,1]-(NK-.006-p[...,2]*.10)),.006),(min(s*.08,s*.18)-.01,HEM+.045,-.24),(max(s*.08,s*.18)+.01,NK+.04,.25),'Straps',.0062,None,.25)
    return b
def redcap():
    b=Bag();pants(b,'Pants');shoes(b,'Boots',cuff='Trim');shirt(b,'Tunic',wave=lambda p:-.02);cuffs(b,'Trim');belt(b,HEM+.045,'Belt',gem='Gem')
    b.add(lambda p:both(sm(.03,core(ax(p))-.034,cone(ax(p),(0,SY+.012,0),(SX*.95,SY+.004,0),A0*1.32,A0*1.26)),abs(p[...,1]-NK+.030+.018*np.sin(np.arctan2(p[...,0],p[...,2])*8))-.044,.02),(-.32,NK-.12,-.28),(.32,NK+.05,.30),'Trim',.0070,None,.2)   # frilled ring, like on a stem
    cy=HC[1]+HR[1]*.40;R,Hh=.375,.300
    b.add(lambda p:cut(ell(p,(0,cy,-.01),(R,Hh,R*.96)),p[...,1]-cy,.045)+np.sin(np.arctan2(p[...,2],p[...,0])*5)*.004,(-R-.02,cy-.03,-R-.02),(R+.02,cy+Hh+.03,R+.02),'Cap',.0095,None,.12)
    b.add(lambda p:both(ell(p,(0,cy+.006,-.01),(R*.95,.050,R*.91)),p[...,1]-cy-.012,.01)+.0055*np.sin(np.arctan2(p[...,0],p[...,2])*36)*np.clip(np.hypot(p[...,0],p[...,2])/R-.35,0,1),(-R,cy-.06,-R),(R,cy+.02,R),'Gills',.0072,None,.4)
    for a,t,s in((1.35,.42,.068),(.45,.64,.050),(2.35,.68,.056),(-.6,.45,.060),(-1.7,.5,.070),(3.5,.36,.056),(1.75,.88,.036),(.0,.90,.040),(1.05,.90,.030),(-2.5,.82,.046),(-1.2,.86,.040)):c,n=on(R,Hh,cy,a,t);spot(b,c,n,s)
    for x,y,r,l in((-.10,TC[1]+.05,.060,(-.5,.45,-1)),(.06,TC[1]+.10,.048,(.3,.5,-1)),(.10,TC[1]-.03,.054,(.5,.35,-1)),(-.03,TC[1]-.05,.040,(-.1,.35,-1))):tiny(b,x,y,bk(abs(x),y)-.004,r,'Cap','Gills',l)
    return b
def knight():
    b=Bag();pants(b,'Bark');shoes(b,'Boots',cuff='Moss');shirt(b,'Bark',g=.008);hands(b,'Gloves',.004)
    grain=lambda p:.0036*np.sin(p[...,0]*120+np.sin(p[...,1]*30)*2.2)
    b.add(lambda p:np.maximum(np.maximum(core(ax(p))-.028+grain(p),HEM+.050-p[...,1]),p[...,1]-(NK-.004-p[...,2]*.10)),(-.28,HEM+.03,-.27),(.28,NK+.05,.28),'Armor',.0066,None,.2)
    b.add(lambda p:both(np.minimum(torso(ax(p)),core(ax(p)))-.036,abs(p[...,1]-HEM-.050)-.017,.008),(-.29,HEM+.02,-.28),(.29,HEM+.08,.28),'Trim',.0064,None,.2)
    z=fr(0,TC[1]+.03,lambda p:core(p)-.028);b.add(lambda p:both(sm(.004,ell(p,(0,TC[1]+.055,z),(.052,.040,.020)),cone(p,(0,TC[1]+.045,z),(0,TC[1]-.005,z+.002),.020,.016)),p[...,2]*0-1,.003),(-.07,TC[1]-.04,z-.03),(.07,TC[1]+.11,z+.03),'Trim',.0048,None,.3)
    tuft=lambda p:.010*np.sin(p[...,0]*58)*np.sin(p[...,1]*58+1)*np.sin(p[...,2]*58)
    b.add(lambda p:(lambda q0:su(ell(q0,(SX+.028,SY+.008,0),(.098,.074,.098)),ell(q0,(SX+.075,SY-.040,.01),(.052,.040,.066)),.03))(ax(p))+tuft(p),(-.36,SY-.10,-.13),(.36,SY+.11,.13),'Moss',.0070,.4,.25)
    b.add(lambda p:both(core(ax(p))-.040,abs(p[...,1]-NK+.002)-.030,.02)+tuft(p),(-.30,NK-.05,-.27),(.30,NK+.05,.29),'Moss',.0070,None,.25);cuffs(b,'Moss',1.34,.018,.022)
    # acorn helmet
    cy=HC[1]+HR[1]*.33
    def cup(p):a=np.arctan2(p[...,0],p[...,2]);h=(p[...,1]-cy)/.05;return cut(ell(p,(0,cy-.01,-.008),(HR[0]*1.20,TOP-cy+.050,HR[2]*1.21)),p[...,1]-cy,.02)-.0075*(np.cos(a*13+np.pi*np.floor(h))*np.sin((h%1)*np.pi))
    b.add(cup,(-.28,cy-.03,-.27),(.28,TOP+.07,.27),'Acorn',.0062,None,.3);b.add(lambda p:cone(p,(0,TOP+.02,-.01),(.035,TOP+.115,-.03),.030,.022),(-.05,TOP-.01,-.07),(.08,TOP+.15,.04),'Bark',.0056,None,.25)
    b.add(lambda p:both(ell(p,(0,cy-.01,-.008),(HR[0]*1.23,TOP-cy+.06,HR[2]*1.24)),abs(p[...,1]-cy-.012)-.020,.010),(-.29,cy-.02,-.28),(.29,cy+.05,.28),'Trim',.0064,None,.2);nz=fr(0,EY+.03)
    b.add(lambda p:np.minimum(cone(p*V(1,1,1),(0,cy+.01,nz+.030),(0,EY-.018,nz+.030),.020,.015),(lambda q0:cone(q0,(HR[0]*.99,cy+.01,.055),(HR[0]*1.02,EY-.10,.055),.036,.024))(ax(p))),(-.26,EY-.14,-.0),(.26,cy+.05,.26),'Trim',.0058,None,.25)
    # leaf cape
    def cape(p):
        z=bk(0,.42)-.030;u=np.clip((NK+.02-p[...,1])/.42,0,1);w=.215*np.sin(np.clip(u*.96+.10,0,1)*np.pi)**.55+.004;c=z-.070*u+1.10*p[...,0]**2-.012*np.exp(-(p[...,0]/.012)**2)-.006*np.cos((abs(p[...,0])*1.0+p[...,1]*.8)*95)*(abs(p[...,0])<w);return np.maximum(np.maximum(abs(p[...,2]-c)-.010,abs(p[...,0])-w),abs(p[...,1]-(NK+.02-.21))-.21)*.7
    b.add(cape,(-.23,NK-.41,-.36),(.23,NK+.03,-.10),'Cape',.0060,None,.3);return b
def wizard():
    b=Bag();shoes(b,'Boots');hands(b,'Skin');shirt(b,'Robe',puff=0,sleeve=.0)
    def robe(p):z=ax(p);k=np.clip((HEM+.09-p[...,1])/.27,0,1);r=1+.10*k;return np.maximum(np.maximum(boxy(np.stack([p[...,0]/r,p[...,1]*0+TC[1],p[...,2]/r/1.08],-1),TC,(TR[0]+.006,.2,TR[2]+.006),2.2),p[...,1]-(HEM+.11)),.052-p[...,1])+.0045*np.sin(np.arctan2(p[...,0],p[...,2])*12)*k
    b.add(robe,(-.28,.04,-.27),(.28,HEM+.12,.27),'Robe',.0074,None,.18);b.add(lambda p:both(robe(p)-.007,abs(p[...,1]-.070)-.020,.008),(-.29,.04,-.28),(.29,.10,.28),'Trim',.0066,None,.2)
    b.add(lambda p:(lambda q0:both(cone(q0,(EX2,EY2,-.012),(WX+U[0]*.025,WY+U[1]*.025,.024),A1*.95,A1*1.62),along(q0)-.012,.008))(ax(p)),(-.45,WY-.09,-.12),(.45,EY2+.05,.16),'Robe',.0064,armw,.2);cuffs(b,'Trim',1.62,-.008,.014)
    b.add(lambda p:both(sm(.03,core(ax(p))-.032,cone(ax(p),(0,SY+.012,0),(SX,SY+.002,0),A0*1.36,A0*1.30)),np.maximum(p[...,1]-NK-.012+p[...,2]*.10,(NK-.085-.05*np.cos(np.arctan2(p[...,0],p[...,2])*7))-p[...,1]),.01),(-.33,NK-.16,-.28),(.33,NK+.06,.30),'Trim',.0068,None,.2);z=fr(0,NK-.035,lambda p:core(p)-.032);b.ball((0,NK-.040,z),(.032,.032,.020),'Glow',end=np.pi*.6)
    for x,y,s in((.12,.17,.022),(-.09,.145,.028),(.02,.205,.016),(-.17,.20,.018),(.19,.13,.016)):zz=fr(abs(x),y,robe);spot(b,V(x,y,zz),V(x*3,0,1)/np.hypot(x*3,1),s,'Glow',.008)
    for x,y,s in((0,.17,.034),(.12,.22,.022),(-.13,.15,.024),(-.08,.27,.020),(.06,.31,.024)):zz=-fr(abs(x),y,robe);spot(b,V(x,y,zz),V(x*3,0,-1)/np.hypot(x*3,1),s,'Glow',.008)
    # tall bent mushroom hat
    cy=HC[1]+HR[1]*.42;R=.345
    P=[(0,cy+.02,-.01,.255),(0,cy+.17,-.018,.205),(.012,cy+.30,-.045,.130),(.050,cy+.415,-.075,.072),(.120,cy+.470,-.085,.044),(.180,cy+.440,-.080,.030)]
    def hat(p):
        d=ell(p,(0,cy,-.01),(R,.095,R*.95))
        for a,c in zip(P[:-1],P[1:]):d=su(d,cone(p,a[:3],c[:3],a[3],c[3]),.06)
        return cut(d,p[...,1]-cy,.02)+.004*np.sin(np.arctan2(p[...,2],p[...,0])*5)
    b.add(hat,(-R-.02,cy-.02,-R-.02),(R+.02,cy+.55,R+.02),'Hat',.0092,None,.14);b.ball((.196,cy+.418,-.078),(.042,)*3,'Glow')
    b.add(lambda p:both(ell(p,(0,cy+.004,-.01),(R*.95,.045,R*.90)),p[...,1]-cy-.010,.01)+.0055*np.sin(np.arctan2(p[...,0],p[...,2])*34)*np.clip(np.hypot(p[...,0],p[...,2])/R-.35,0,1),(-R,cy-.06,-R),(R,cy+.02,R),'Gills',.0070,None,.4)
    b.add(lambda p:both(hat(p)-.008,abs(p[...,1]-cy-.108)-.022,.008),(-.27,cy+.07,-.28),(.27,cy+.15,.26),'Trim',.0066,None,.2)
    g=lambda x,y,s:(lambda z:(z,(lambda e:V(hat(V(x+e,y,z))-hat(V(x-e,y,z)),hat(V(x,y+e,z))-hat(V(x,y-e,z)),hat(V(x,y,z+e))-hat(V(x,y,z-e))))(.003)))(s*fr(0,0,lambda p:hat(np.stack([p[...,0]*0+x,p[...,1]*0+y,p[...,2]*s],-1))))
    for x,y,s,r in((-.09,cy+.185,1,.034),(.08,cy+.225,1,.026),(-.02,cy+.290,1,.022),(.15,cy+.05,1,.030),(-.19,cy+.05,1,.026),(.05,cy+.19,-1,.036),(-.08,cy+.24,-1,.026),(.02,cy+.31,-1,.022),(-.14,cy+.05,-1,.030),(.17,cy+.05,-1,.026)):zz,n=g(x,y,s);spot(b,V(x,y,zz),n/np.linalg.norm(n),r,'Glow',.010)
    return b
def snail():
    b=Bag();S='Suit';op=lambda p:ell(p,(0,HC[1]-.020,.24),(HR[0]*.86,HR[1]*.66,.26));shirt(b,S,g=.012);pants(b,S,.006,.05);hands(b,S,.004);shoes(b,S,g=.004)
    b.add(lambda p:cut(su(ell(p,(0,HC[1]+.012,-.012),(HR[0]*1.15,HR[1]*1.10,HR[2]*1.16)),both(core(ax(p))-.026,abs(p[...,1]-NK)-.07,.02),.04),op(p),.016),(-.27,NK-.09,-.27),(.27,TOP+.05,.30),S,.0074,None,.16)
    b.add(lambda p:np.sqrt((op(p)*1.0)**2+(ell(p,(0,HC[1]+.012,-.012),(HR[0]*1.15,HR[1]*1.10,HR[2]*1.16)))**2)-.016,(-.24,HC[1]-.24,.0),(.24,HC[1]+.22,.30),'Trim',.0062,None,.25)
    def st(p):z=ax(p);return sm(.02,cone(z,(.085,TOP-.02,.045),(.120,TOP+.110,.075),.034,.024),cone(z,(.120,TOP+.110,.075),(.150,TOP+.170,.090),.024,.026))
    b.add(st,(-.20,TOP-.06,.0),(.20,TOP+.21,.13),S,.0060,None,.25)
    for s in(-1,1):
        c=V(s*.155,TOP+.195,.095);b.ball(c,(.056,)*3,'Eyeballs',m=22);d=V(s*.12,.05,1);d/=np.linalg.norm(d);b.ball(c+d*.034,(.030,.036,.030),'Eyes',d,np.pi*.62,18);b.ball(c+d*.060+V(.010,.014,0),(.009,.010,.005),'Shine',m=10)
    b.add(lambda p:(lambda z:cone(z,(.050,NK+.055,fr(.05,NK+.055)+.030),(.075,NK+.020,fr(.05,NK+.055)+.075),.017,.013))(ax(p)),(-.10,NK-.0,.10),(.10,NK+.09,.36),S,.0056,None,.25)
    z0=fr(0,TC[1],lambda p:core(p)-.012);b.add(lambda p:both(core(ax(p))-.0185-.0035*np.cos(p[...,1]*150),ell(p,(0,TC[1]-.015,z0),(TR[0]*.66,TR[1]*.66,.10)),.008),(-.2,.17,.03),(.2,NK,.27),'Belly',.0062,None,.25)
    # the shell: one tube that winds in on itself
    c=V(0,TC[1]+.110,bk(0,TC[1]+.06)-.105);T=np.linspace(0,1,64);pts=[];R0=.205
    for t in T:a=t*np.pi*2*2.15+2.2;r=R0*(1-t)**1.0*.72+.004;pts.append((c+V(np.cos(a)*r,np.sin(a)*r,-.055*t*1.35),.100*(1-t)**.80+.020))
    def shell(p):
        d=9
        for (a,ra),(e,rb) in zip(pts[:-1],pts[1:]):d=np.minimum(d,cone(p,a,e,ra,rb))
        return d
    b.add(shell,c-V(.29,.29,.15),c+V(.29,.29,.13),'Shell',.0066,None,.16)
    def band(p):
        d=9
        for (a,ra),(e,rb) in zip(pts[:-1],pts[1:]):o=V(0,0,-1);d=np.minimum(d,cone(p,a+o*ra*.80,e+o*rb*.80,ra*.30,rb*.30))
        return d
    b.add(band,c-V(.29,.29,.20),c+V(.29,.29,.08),'Swirl',.0058,None,.2);b.add(lambda p:cut(ell(p,(0,HEM-.005,-TR[2]*.95),(.085,.060,.17)),-(p[...,2]+TR[2]*.5),.01),(-.1,HEM-.08,-.37),(.1,HEM+.07,-.08),S,.0064,None,.2);return b
FIT=[dict(id='starter',name='Forager',tier='Starter',how='Everyone in this realm begins with this one.',hat=0,make=starter,colors=dict(Tunic='#f1e2c2',Leaves='#5f8a45',Pants='#7a5a3a',Boots='#6d8f3f',Soles='#3d4a26',Caps='#d63a2c',Caps2='#e2933a',Spots='#fff5e4',Belt='#6b4226',Straps='#8a5a34',Basket='#c99a5b',Stems='#f3e6cb',Buckle='#d9a441',Gem='#8a4fc0')),
 dict(id='redcap',name='Big Red Cap',tier='Common',how='Idea: buy it with credits.',hat=1,make=redcap,colors=dict(Cap='#d63a2c',Spots='#fff5e4',Gills='#f7e6c8',Tunic='#f1e2c2',Trim='#fbf3df',Pants='#a5764a',Boots='#c8432f',Soles='#5a241a',Belt='#6b4226',Buckle='#d9a441',Gem='#5f8a45')),
 dict(id='knight',name='Moss Knight',tier='Rare',how='Idea: beat ten crab brutes.',hat=1,make=knight,colors=dict(Armor='#9a6a3c',Trim='#d9a441',Moss='#6f9a3a',Bark='#5a3d26',Acorn='#8a5a30',Cape='#4f8a3a',Gloves='#7a4f2e',Boots='#6b4630',Soles='#33221a')),
 dict(id='wizard',name='Glowcap Wizard',tier='Epic',how='Idea: build the Elder mushroom to level 3.',hat=1,make=wizard,colors=dict(Hat='#6a3fb0',Robe='#4b2f86',Trim='#c9a6ff',Glow='#58f0dc',Gills='#e9d8ff',Boots='#3a2560',Soles='#1f1436')),
 dict(id='snail',name='Snail Suit',tier='Legendary',how='Idea: help beat the Leviathan.',hat=2,make=snail,colors=dict(Suit='#e8c86a',Belly='#fbeec2',Trim='#fbeec2',Shell='#d8623f',Swirl='#ffc27a',Eyeballs='#ffffff',Soles='#c79f45'))]
if __name__=='__main__':
    import sys;o=[]
    for f in FIT:d=f['make']().save();o.append({**{k:v for k,v in f.items() if k!='make'},'mesh':d});print(f['id'],d['t'],[s for s in d['slots'] if s not in f['colors']])
    json.dump(o,open('beans/mushroom.json','w'));print(os.path.getsize('beans/mushroom.json')//1024,'KB')
