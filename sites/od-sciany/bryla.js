import {wysuw} from './mebel.js';
// Rysuje mebel z listy części (mebel.js) w WebGL2, bez bibliotek. Same prostopadłościany, ale z prawdziwym światłem:
// każdy przebieg ma inny kierunek światła, a suma przebiegów daje miękki cień i przyciemnione wnętrza.
const lin=h=>[1,3,5].map(i=>{const v=parseInt(h.slice(i,i+2),16)/255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4});
const WISI=.22;
const los=n=>{const x=Math.sin(n*127.1+11.7)*43758.5453;return x-Math.floor(x)};
const hal=(i,b)=>{let f=1,r=0;for(;i>0;i=Math.floor(i/b)){f/=b;r+=f*(i%b)}return r};
const VS=`#version 300 es
layout(location=0)in vec3 v;layout(location=1)in vec3 n;layout(location=2)in vec3 p;layout(location=3)in vec3 r;layout(location=4)in vec4 o;layout(location=5)in vec4 k;layout(location=6)in vec4 u;
uniform vec4 A,B;uniform vec2 J;uniform mat4 L1,L2;uniform float cien;
out vec3 P,N,Q;out vec2 U,F;flat out vec4 C;flat out vec3 I,R,Ax;out vec4 S1,S2;
void main(){vec3 vv=v,nn=n;if(u.w>4.5&&u.w<5.5){vv.x=.5+(v.x-.5)*mix(1.,.5,v.y);vv.z=.5+(v.z-.5)*mix(1.,.86,v.y);}if(u.w>5.5)nn=normalize(n/r);vec3 q=p+vv*r,d=q-vec3(o.x,0,o.y);float c=cos(o.z),s=sin(o.z);P=vec3(o.x+d.x*c-d.z*s,q.y,o.y+d.x*s+d.z*c);N=vec3(nn.x*c-nn.z*s,nn.y,nn.x*s+nn.z*c);
 // U.y idzie zawsze wzdłuż słojów
 vec3 t=q+vec3(u.x,u.y,0);U=u.z<.5?(abs(n.z)>.5?t.xy:abs(n.x)>.5?t.zy:t.xz):(abs(n.z)>.5?t.yx:abs(n.x)>.5?t.zy:t.zx);F=(v.xy-.5)*2.;C=k;I=vec3(u.w,abs(n.z)>.5?1.:0.,u.z);Q=v;R=r;Ax=vec3(c,s,o.w);
 vec4 e=vec4(P+N*.004,1);S1=L1*e;S2=L2*e;
 if(cien>.5){gl_Position=(cien<1.5?L1:L2)*vec4(P,1);return;}
 float w=(B.z-P.z)/B.z,h=B.z-P.z;vec2 g=vec2((A.y*w+P.x*A.x)/B.x*2.-w,w-2./B.y*(A.z*w-(A.w*w+P.y-A.w)*A.x));gl_Position=vec4(g+J*w,((B.w+.15)*h-2.*B.w*.15)/(B.w-.15)/B.z,w);}`;
const FS=`#version 300 es
precision highp float;precision highp sampler2DShadow;in vec3 P,N,Q;in vec2 U,F;flat in vec4 C;flat in vec3 I,R,Ax;in vec4 S1,S2;uniform sampler2D T;uniform sampler2DShadow Z1,Z2;uniform vec3 D1,D2,E,Sk;uniform vec4 Lr,Ll;uniform float cien,jest,px;out vec4 O;
float sh(sampler2DShadow z,vec4 s){vec3 c=s.xyz*.5+.5;if(any(greaterThan(abs(s.xyz),vec3(1))))return 1.;float a=0.;for(int i=0;i<4;i++)a+=texture(z,vec3(c.xy+(vec2(i&1,i>>1)-.5)*px,c.z-.0012));return a*.25;}
float h2(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*43758.5);}
float sz(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1)),f.x),f.y);}
// jaka część półkuli nad punktem podłogi to świecący spód mebla (dokładny wzór na prostokąt)
float rg(float a,float b){float p=sqrt(1.+a*a),q=sqrt(1.+b*b);return(a/p*atan(b/p)+b/q*atan(a/q))/6.2832;}
void main(){int t=int(I.x+.5);if(t==3&&I.y>.5&&dot(F,F)>1.)discard;if(cien>.5){O=vec4(1);return;}
 vec3 n=normalize(N),c=C.rgb;float r=C.a,drewno=0.;
 if(jest>.5&&t==1){float w=Sk.x*(I.z>.5?1.:1.55);vec3 x=texture(T,Sk.z>.5?vec2(U.y/w,U.x/Sk.y):vec2(U.x/Sk.y,U.y/w)).rgb;c*=x*Ax.z;drewno=1.;r+=.12*(dot(x,vec3(.33))-.55);}
 // ściana to jeden długi kawałek muru ze zdjęcia, 8,4 m bez powtórzenia
 if(jest>.5&&t==2)c*=texture(T,vec2((P.x-Lr.x+1.1)/8.4,1.-P.y/2.65)).rgb*(.92+.16*sz(P.xy*vec2(.5,.8)+3.));
 // tkanina: splot i miękkie fałdy; książka: zaokrąglony grzbiet, pasek tytułu, jasne kartki od góry
 if(t==9){float a=sz(P.xz*vec2(9.,14.)+C.r*30.)+.6*sz(P.xy*vec2(16.,30.));c*=.86+.10*a+.05*h2(floor(P.xy*900.));n=normalize(n+.22*vec3(sz(P.xy*vec2(11.,26.)+5.)-.5,sz(P.xz*vec2(8.,9.)+2.)-.5,0.));}
 if(t==10){if(n.y>.5)c=mix(c,vec3(.66,.60,.49),step(.12,Q.x)*step(Q.x,.88)*step(Q.z,.97));if(I.y>.5){float k=h2(C.rg*91.),y=Q.y;n=normalize(n+vec3(F.x*F.x*F.x*.9,0,0));float w=step(abs(F.x),.62);float p=step(.62+.2*k,y)*step(y,.66+.2*k)+step(.10,y)*step(y,.115)+step(.90,y)*step(y,.915);float nap=step(.24,y)*step(y,.24+.3*k+.08)*step(abs(F.x),.16+.14*k);c=mix(c,mix(vec3(.72,.62,.42),vec3(.05),step(.35,dot(c,vec3(.33)))),min(1.,p*w+nap*.8)*.62);}}
 if(t==7){float a=sz(P.xz*3.)*.5+sz(P.xz*14.)*.3+sz(P.xz*70.)*.2;c*=.94+.08*a;}
 
 // złamana krawędź 1,5 mm łapie światło
 if(t==1||t==0||t==8||t==10){vec3 g=min(Q,1.-Q)*R,s=sign(Q-.5)*(1.-smoothstep(0.,.0024,g))*step(.004,R);s=vec3(s.x*Ax.x-s.z*Ax.y,s.y,s.x*Ax.y+s.z*Ax.x);n=normalize(n+s*.55*(1.-abs(n)));}
 vec3 V=normalize(E-P);float zew=(t==2||t==7)?0.:1.;
 float a=max(dot(n,D1),0.)*sh(Z1,S1),b=max(dot(n,D2),0.)*sh(Z2,S2);
 // okno po prawej, ciemniejszy pokój nad głową, jasna podłoga od dołu
 vec3 okno=mix(vec3(.84,.74,.62),vec3(1.12,1.13,1.14),smoothstep(-2.2,2.0,P.x))*mix(1.,t==2?.42:.86,smoothstep(.9,2.9,P.y));
 float bok=smoothstep(.9,-.2,abs(P.x-(Lr.x+Lr.y)*.5)-(Lr.y-Lr.x)*.5);
 vec3 dol=vec3(1.72,1.50,1.26)*exp(-max(P.y-.12,0.)/Ll.z)*mix(.35,1.,bok)*Ll.w,gora=vec3(.40,.388,.37)*(t==2?mix(1.,.55,smoothstep(.8,2.8,P.y)):1.);
 vec3 e=vec3(.70,.685,.655)*a*(t==7?vec3(.95):okno)+mix(dol,gora,smoothstep(-.10,.10,D2.y))*b*1.25*(t==7?vec3(1):.35+.65*okno)+c*(.05+.12*c)*zew+vec3(.02,.018,.015);if(t==7)e*=2.15;
 if(Ll.y>0.){float h=max(Ll.x-P.y,.02);
  if(t==7){vec4 k=vec4(Lr.x-P.x,Lr.y-P.x,Lr.z-P.z,Lr.w-P.z)/h;e+=vec3(1.,.90,.74)*Ll.y*(rg(k.y,k.w)-rg(k.x,k.w)-rg(k.y,k.z)+rg(k.x,k.z));}
  if(t==2&&P.y<Ll.x){float x=smoothstep(-.25,.12,P.x-Lr.x)*smoothstep(-.25,.12,Lr.y-P.x);e+=vec3(1.,.82,.58)*Ll.y*.75*x*(1.-h/sqrt(h*h+.06));}}
 vec3 H=normalize(D1+V);float fr=pow(1.-max(dot(n,V),0.),5.),pol=1.-r;
 float sp=pow(max(dot(n,H),0.),mix(140.,7.,clamp(r,0.,1.)))*pol*pol*1.5*a*okno.g+fr*.16*pol*b;
 O=vec4(c*e+sp*vec3(1.,.96,.9),1);}`;
const VP=`#version 300 es
out vec2 q;void main(){q=vec2(gl_VertexID&1,gl_VertexID>>1)*2.;gl_Position=vec4(q*2.-1.,0,1);}`;
const FP=`#version 300 es
precision highp float;in vec2 q;uniform sampler2D T;uniform float n;out vec4 O;
float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
void main(){vec3 c=texture(T,q).rgb/n;float g=smoothstep(.35,1.,q.y);c*=1.-g*.30*dot((q-vec2(.56,.5))*vec2(1.5,1.),(q-vec2(.56,.5))*vec2(1.5,1.))*1.6;
 c=mix(c,.62+.38*(1.-exp(-(c-.62)/.38)),step(.62,c));vec3 s=mix(c*12.92,1.055*pow(max(c,0.),vec3(1./2.4))-.055,step(.0031,c));float l=dot(s,vec3(.3,.6,.1));
 s+=(h(gl_FragCoord.xy)+h(gl_FragCoord.yx+7.)-1.)*.020*smoothstep(1.,.55,l);O=vec4(s,1);}`;

const kontekst=(cv,zapis)=>cv.getContext('webgl2',{alpha:false,antialias:false,powerPreference:'default',preserveDrawingBuffer:!!zapis});
const programy=gl=>[[VS,FS],[VP,FP]].map(([v,f])=>{const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]]){const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);gl.attachShader(p,h)}gl.linkProgram(p);return p});
/** programy budują się w tle, strona w tym czasie reaguje */
export async function przygotuj(cv){const gl=kontekst(cv);if(!gl)return null;const x=gl.getExtension('KHR_parallel_shader_compile'),p=programy(gl);if(x)while(!gl.isContextLost()&&p.some(q=>!gl.getProgramParameter(q,x.COMPLETION_STATUS_KHR)))await new Promise(r=>setTimeout(r,16));return p}
export function bryla(cv,D,baza,opt={}){
 const gl=kontekst(cv,opt.zapis);if(!gl||!(gl.getExtension('EXT_color_buffer_float')||gl.getExtension('EXT_color_buffer_half_float')))return null;
 let G,Q;try{[G,Q]=(opt.prog||programy(gl)).map(p=>{if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(p)||'shader');const u={};for(let i=0;i<gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i++){const n=gl.getActiveUniform(p,i).name;u[n]=gl.getUniformLocation(p,n)}return{p,u}})}catch(e){console.warn(e.message);return null}
 gl.useProgram(G.p);gl.uniform1i(G.u.T,0);gl.uniform1i(G.u.Z1,1);gl.uniform1i(G.u.Z2,2);
 // sześcian jednostkowy
 const cube=[];for(let a=0;a<3;a++)for(const s of[0,1]){const b=(a+1)%3,c=(a+2)%3,q=[[0,0],[1,0],[1,1],[0,0],[1,1],[0,1]];for(const[x,y]of s?q:q.slice().reverse()){const v=[0,0,0],n=[0,0,0];v[a]=s;v[b]=x;v[c]=y;n[a]=s?1:-1;cube.push(...v,...n)}}
 const vao=gl.createVertexArray();gl.bindVertexArray(vao);gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(cube),gl.STATIC_DRAW);for(const i of[0,1]){gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,3,gl.FLOAT,false,24,i*12)}
 // wazon: profil obracany wokół osi, w sześcianie 1 x 1 x 1
 const waza=[];{const p=[[0,0],[.52,0],[.80,.05],[.96,.16],[1,.28],[.93,.40],[.74,.52],[.46,.62],[.28,.70],[.22,.80],[.22,.94],[.27,1],[.20,1],[.17,.9],[0,.86]],M=40;{const z=[];for(let i=0;i<p.length-1;i++)for(let j=0;j<4;j++){const u=j/4,q=k=>p[Math.max(0,Math.min(p.length-1,i+k))],f=n=>{const a=q(-1)[n],b=q(0)[n],c=q(1)[n],d=q(2)[n];return b+u*(c-a+u*(2*a-5*b+4*c-d+u*(3*(b-c)+d-a)))/2};z.push([Math.max(0,f(0)),f(1)])}z.push(p.at(-1));p.splice(0,99,...z)}for(let i=0;i<p.length-1;i++)for(let j=0;j<M;j++){const f=(a,b)=>{const[r,y]=p[a],w=b/M*2*Math.PI,P0=p[Math.max(0,a-1)],P1=p[Math.min(p.length-1,a+1)],dr=P1[0]-P0[0],dy=P1[1]-P0[1],l=Math.hypot(dr/2,dy)||1;return[.5+r*Math.cos(w)/2,y,.5+r*Math.sin(w)/2,dy/l*Math.cos(w)*.5,-dr/2/l*.5,dy/l*Math.sin(w)*.5]};for(const[a,b]of[[i,j],[i+1,j],[i+1,j+1],[i,j],[i+1,j+1],[i,j+1]])waza.push(...f(a,b))}}
 // złożona tkanina: cztery warstwy z zaokrąglonym zgięciem z przodu, w sześcianie 1 x 1 x 1
 const tkan=[];{const n=4,M=10,pr=(i,j)=>{const a=-Math.PI/2+j/M*Math.PI,r=.5/n*.97,cofn=.03*((i*37)%5)/5;return[(i+.5)/n+Math.sin(a)*r,1-cofn-.09+Math.cos(a)*.09,Math.sin(a),Math.cos(a)]};
  for(let i=0;i<n;i++){const K=[[i/n+.004,0,-1,0],...Array.from({length:M+1},(_,j)=>pr(i,j)),[(i+1)/n-.004,0,1,0]],x0=.012*((i*53)%4),x1=1-.012*((i*29)%4);
   for(let j=0;j<K.length-1;j++){const a=K[j],b=K[j+1];for(const[q,x]of[[a,x0],[b,x0],[b,x1],[a,x0],[b,x1],[a,x1]])tkan.push(x,q[0],q[1],0,q[2]*.25,q[3])}
   for(const[x,s]of[[x0,-1],[x1,1]])for(let j=1;j<K.length-1;j++)for(const q of[K[0],K[j],K[j+1]])tkan.push(x,q[0],q[1],s,0,0)}}
 const vb=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,vb);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([...cube,...waza,...tkan]),gl.STATIC_DRAW);for(const i of[0,1])gl.vertexAttribPointer(i,3,gl.FLOAT,false,24,i*12);const NW=waza.length/6,NT=tkan.length/6;
 const ib=gl.createBuffer(),ST=18*4,atr=off=>{gl.bindBuffer(gl.ARRAY_BUFFER,ib);let o=off*ST;[3,3,4,4,4].forEach((n,i)=>{gl.enableVertexAttribArray(2+i);gl.vertexAttribPointer(2+i,n,gl.FLOAT,false,ST,o);gl.vertexAttribDivisor(2+i,1);o+=n*4})};
 const SM=opt.zapis?2048:1280,mapa=()=>{const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texStorage2D(gl.TEXTURE_2D,1,gl.DEPTH_COMPONENT24,SM,SM);for(const[a,b]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_COMPARE_MODE,gl.COMPARE_REF_TO_TEXTURE],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,b);const f=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,f);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,t,0);gl.drawBuffers([gl.NONE]);return{t,f}};
 const m1=mapa(),m2=mapa();
 const biala=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,biala);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array([255,255,255,255]));
 const tex={};const wez=n=>{if(!tex[n]){const e=tex[n]={t:biala,ok:false};e.p=new Promise(done=>{const im=new Image;im.onload=()=>{e.t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,e.t);gl.texImage2D(gl.TEXTURE_2D,0,gl.SRGB8_ALPHA8,gl.RGBA,gl.UNSIGNED_BYTE,im);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);if(n==='sciana')for(const w of[gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,w,gl.MIRRORED_REPEAT);const a=gl.getExtension('EXT_texture_filter_anisotropic');if(a)gl.texParameterf(gl.TEXTURE_2D,a.TEXTURE_MAX_ANISOTROPY_EXT,8);e.ok=true;done();if(sc)ustaw(sc)};im.onerror=done;im.src=`${baza}tex/${n}-${opt.zapis||n==='sciana'?2048:1024}.webp`})}return tex[n]};
 let acc=null,sc=null,grupy=[],ileI=0,k=0,raf=0,krok=opt.krok||4,CEL=opt.cel||72,wolno=0,utrata=false;
 const bufor=(w,h)=>{if(acc&&acc.w===w&&acc.h===h)return;if(acc){gl.deleteTexture(acc.t);gl.deleteRenderbuffer(acc.d);gl.deleteFramebuffer(acc.f)}const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texStorage2D(gl.TEXTURE_2D,1,gl.RGBA16F,w,h);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.NEAREST);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.NEAREST);const f=gl.createFramebuffer(),d=gl.createRenderbuffer();gl.bindRenderbuffer(gl.RENDERBUFFER,d);gl.renderbufferStorage(gl.RENDERBUFFER,gl.DEPTH_COMPONENT24,w,h);gl.bindFramebuffer(gl.FRAMEBUFFER,f);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,t,0);gl.framebufferRenderbuffer(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.RENDERBUFFER,d);acc={t,f,d,w,h}};

 /** zamienia części na instancje */
 function instancje(s){
  const{b,c}=s,F=D.fronty.find(x=>x.id===c.f),K=D.korpusy.find(x=>x.id===c.k),W=c.w/1000,G=c.g/1000,I=[];
  const mat={front:[F.tekstura,lin(F.tekstura?F.ton||'#ffffff':F.kolor),F.rodzaj==='lakier'?.62:.5],korpus:[K.tekstura,lin(K.tekstura?K.ton||'#ffffff':K.kolor),.55],metal:[0,lin('#26282a'),.35],chrom:[0,lin('#33363a'),.3]};mat.hdf=[0,mat.korpus[1].map(x=>K.tekstura?x*.62:x*.94),.7];mat.plecyf=mat.front;const Fd=D.fronty.find(x=>x.id===c.d);if(Fd)mat.drzwi=[Fd.tekstura,lin(Fd.tekstura?Fd.ton||'#ffffff':Fd.kolor),Fd.rodzaj==='lakier'?.62:.5];if(K.tekstura)mat.hdf[0]=K.tekstura;
  const dod=(tx,kol,ro,x,y,z,dx,dy,dz,px=0,pz=0,a=0,ty=0,uo=0,vo=0,poz=0,od=1)=>I.push({tx:(ty===2||ty===7?'~':ty===6?'@':ty===9?'%':'')+(tx||''),f:[x,y,z,dx,dy,dz,px,pz,a,od,...kol,ro,uo,vo,poz,ty]});
  for(const[iu,s0]of(s.ustawienie||[0]).entries()){const x0=-W/2+s0;
  const kom=c.t==='komoda',wy=wysuw(b,c);
  b.cz.forEach((q,i)=>{const[tx,kol,ro]=mat[q.mat],M=q.m<0?0:b.X[q.m]/1000,otw=s.otwarte?s.otwarte(q.m,iu):0,a=q.os!=null?otw*Math.PI/2*q.kier:0,lico=q.rola==='front'||q.rola==='szuflada',
    poz=lico?+kom:!/Bok|boczna|Plecy/.test(q.n)&&q.dx>q.dy?1:0,wys=q.rola==='szuflada'&&wy.id.has(q.id)?otw*wy.mm/1000:0;
   const z=q.z/1000+wys,X=x0+q.x/1000,Y=q.y/1000,dx=q.dx/1000,dy=q.dy/1000;
   // fronty jednego mebla idą z tego samego arkusza forniru: słoje przechodzą przez szczeliny
   const uo=lico?.37:(q.m<0?0:los(q.m+3)*1.7)-(M+x0)+(poz?los(i)*.9:0),vo=lico?(kom?.18:los(q.m+9)*1.3):poz?los(i*3+1)*1.7:/Bok/.test(q.n)?los(i)*1.5:0;
   dod(tx,kol,ro,X,Y,z,dx,dy,q.dz/1000,q.os!=null?x0+q.os/1000:0,0,a,q.kolo?3:tx?1:q.mat==='front'||q.mat==='drzwi'?8:0,poz?vo:uo,poz?uo:vo,poz,q.n?.975+.05*los(i*5+2):1);
   if(lico&&q.n&&!a&&!wys)dod('',[.004,.004,.004],1,X-.003,Y-.003,q.z/1000+.0004,dx+.006,dy+.006,.001);
   if(wys&&q.n){const[t2,k2,r2]=mat.korpus,D1=Math.max(.05,Math.min(G-.06,.42)),h=Math.min(dy-.06,.2),p=(x,y,zz,a,b,d)=>dod(t2,k2,r2,x,y,zz,a,b,d,0,0,0,t2?1:0,los(i),los(i+4),1);p(X+.02,Y+.03,z-D1,.013,h,D1);p(X+dx-.033,Y+.03,z-D1,.013,h,D1);p(X+.033,Y+.03,z-D1,dx-.066,h,.013);p(X+.033,Y+.03,z-D1,dx-.066,.01,D1);
     if(D1>.3&&dx>.35)for(const j of[0,1])dod('',lin(TK[(i+j)%TK.length]),.95,X+.05+j*(dx-.1)/2,Y+.04,z-D1+.05,(dx-.14)/2,h*.6,D1-.1,0,0,0,9)}});
  if(s.rzeczy!==false)b.wn.forEach((q,m)=>rzeczy(q,m,x0,G,(x,y,z,dx,dy,dz,kol,ty=0,a=0)=>{dz=Math.min(dz,-z-.05);dod('',lin(kol),.9,x,y,z,dx,dy,dz,x+dx/2,z+dz/2,a,ty)},b.wn.length));
  if(kom&&s.ozdoby!==false)ozdoby(W,c.h/1000,x0,G,(x,y,z,dx,dy,dz,kol,ro=.9,ty=0,a=0)=>dod('',lin(kol),ro,x,y,z,dx,dy,dz,x+dx/2,z+dz/2,a,ty))}
  dod('sciana',[.50,.515,.56],1,-14,-.02,-G-.1,28,14,.1,0,0,0,2);dod('',lin(s.podloga||'#efeae0'),.9,-14,-.1,-G-.1,28,.1,9,0,0,0,7);
  return I}
 const TK=['#d9d0c0','#8f9284','#b9a78d','#5f5a53','#c9b8a2','#76808a'];
 const KS=['#d9cfbe','#3d463c','#b8a386','#2f3238','#8a5a45','#77806f','#e2dacb','#5a4a40','#a7b0ae','#94784f'];
 /** kilka książek: różne grubości i wysokości, ostatnia oparta albo dwie leżące obok */
 const ksiazki=(d,x,y,z0,gl,hs,ziarno,n)=>{const h=i=>los(ziarno*17+i*5+3);for(let i=0;i<n;i++){const g=.016+h(i)*.026,H=Math.min(hs-.03,.185+h(i+20)*.085),D=Math.min(gl-.05,.13+h(i+40)*.06);d(x,y,z0+h(i+9)*.012,g,H,D,KS[Math.floor(h(i+60)*KS.length)],10);x+=g+.0014}return x};
 // kilka rzeczy na blacie daje skalę; stoją zawsze w tych samych miejscach
 function ozdoby(W,H,x0,G,d){const X=x0+W*(W>1.6?.30:.2),z=-G*.62;let x=X;for(const[g,h,t,k]of[[.026,.235,.165,'#d9cfbd'],[.018,.21,.15,'#2d2b29'],[.034,.225,.16,'#8d7455'],[.022,.25,.17,'#e4dccd'],[.028,.205,.15,'#4a4a42'],[.016,.24,.165,'#b99f78']]){d(x,H,z-t/2,g,h,t,k,.9,10);x+=g+.0012}
  if(W>1.2){const w=x0+W*.66;d(w,H,z-.13,.26,.30,.26,'#22262a',.42,6);if(W>2)d(w+.34,H,z-.075,.15,.105,.15,'#cfc2ac',.6,6)}}
 // w środku mało rzeczy: na części półek złożone tkaniny albo kilka książek, w całym meblu jeden wazon
 function rzeczy(q,m,x0,G,d,b_n){if(!q.rzeczy)return;const[t,a,b,y0]=q.rzeczy,X=x0+q.x/1000,W=q.iw/1000,h=i=>los(m*31+i*7+5),T=.018,zl=Math.min(.34,G-.09);
  if(t==='ubrania'||t==='koszule'){const y=(t==='ubrania'?a+62+18:b)/1000,w=Math.min(.34,W-.1);d(X+.06,y,-G+.07,w,.13,zl,TK[m%TK.length],9);return}
  const s=b/1000,y=(y0||q.y)/1000;for(let i=0;i<=a;i++){const yy=y+i*(s+T),k=(i*2+m*3)%5,dol=t==='ksiazki';
   if(dol||q.mat==='front'&&q.hi<900){if(k===0||k===3)ksiazki(d,X+(k?W*.42:.03),yy,-G+.06,G-.06,s,m*7+i,4+Math.floor(h(i)*4));else if(k===1&&(i+m)%2)for(let j=0;j<2;j++)d(X+W*.3+j*.012,yy+j*.031,-G+.08,.26-j*.03,.03,Math.min(.19,G-.1),KS[(i+m+j*3)%KS.length],0)}
   else if(k===0||k===2||k===3){const w=Math.min(.36,(W-.12)/2);d(X+.05+(k===2?W*.45:0),yy,-G+.07,w,Math.min(.16,s-.05),zl,TK[(i+m)%TK.length],9);if(k===3&&W>.8)d(X+W-.06-w,yy,-G+.08,w*.94,Math.min(.11,s-.05),zl,TK[(i+m+2)%TK.length],9)}
   if(m===Math.max(0,b_n-1)&&i===Math.min(1,a)&&W>.35&&k!==0&&k!==3)d(X+W*.6,yy,-G+.09,.15,Math.min(.19,s-.05),.15,'#2a2d30',6)}}

 function ustaw(s){sc=s;const I=instancje(s).sort((a,b)=>a.tx<b.tx?-1:a.tx>b.tx?1:0),f=new Float32Array(I.length*18);grupy=[];I.forEach((q,i)=>{f.set(q.f,i*18);const g=grupy.at(-1);g&&g.tx===q.tx?g.n++:grupy.push({tx:q.tx,od:i,n:1})});ileI=I.length;
  gl.bindBuffer(gl.ARRAY_BUFFER,ib);gl.bufferData(gl.ARRAY_BUFFER,f,gl.DYNAMIC_DRAW);for(const g of grupy){g.tlo=g.tx[0]==='~';g.waza=g.tx[0]==='@';g.tkan=g.tx[0]==='%';g.tx=g.tx.replace(/^[~@%]/,'');if(g.tx)wez(g.tx)}k=0;if(!raf&&!opt.recznie)raf=requestAnimationFrame(petla)}
 function swiatlo(d,R,c){const l=Math.hypot(...d);d=d.map(x=>x/l);let r=[d[2],0,-d[0]],q=Math.hypot(...r)||1;r=r.map(x=>x/q);const u=[d[1]*r[2]-d[2]*r[1],d[2]*r[0]-d[0]*r[2],d[0]*r[1]-d[1]*r[0]],e=(a,s)=>-(a[0]*c[0]+a[1]*c[1]+a[2]*c[2])*s,s=1/R,z=-1/(R*1.6);return{d,m:new Float32Array([r[0]*s,u[0]*s,d[0]*z,0,r[1]*s,u[1]*s,d[1]*z,0,r[2]*s,u[2]*s,d[2]*z,0,e(r,s),e(u,s),e(d,z),1])}}
 const SKALA={dab:[1.5,1.12,1],brzoza:[1.7,1.45,1]};
 function maluj(cien){for(const g of grupy){if(cien&&g.tlo)continue;const t=g.tx?tex[g.tx]:null;gl.uniform3fv(G.u.Sk,SKALA[g.tx]||[1.83,1.83,0]);gl.uniform1f(G.u.jest,t&&t.ok?1:0);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,t?t.t:biala);atr(g.od);gl.drawArraysInstanced(gl.TRIANGLES,g.waza?36:g.tkan?36+NW:0,g.waza?NW:g.tkan?NT:36,g.n)}}
 function przebieg(){const{kadr:q,c}=sc,W=c.w/1000+(sc.szer||0),H=c.h/1000,g=c.g/1000,i=k+1,R=Math.hypot(W/2+.7,H/2+.4,g/2+.6),C=[0,H/2,-g/2+.25];
  const a=hal(i,2)-.5,b=hal(i,3)-.5,L1=swiatlo([.58+a*.9,.50+b*.7,.70],R,C);
  const y=hal(i,5)*1.5-.62,f=(hal(i,7)-.5)*Math.PI*.94,r=Math.sqrt(Math.max(.05,1-y*y)),L2=swiatlo([Math.sin(f)*r,y,Math.cos(f)*r+.04],R,C),led=c.t==='komoda';
  gl.useProgram(G.p);const u=G.u;gl.uniformMatrix4fv(u.L1,false,L1.m);gl.uniformMatrix4fv(u.L2,false,L2.m);gl.uniform4f(u.A,q.s,q.cx,q.base,q.yc);gl.uniform4f(u.B,q.w,q.h,q.d,q.d+3);gl.uniform3f(u.E,0,q.yc,q.d);gl.uniform4f(u.Lr,-W/2+.02,W/2-.02,-g,-.03);gl.uniform4f(u.Ll,led?WISI:.1,led?2.6:0,led?.62:1.5,led?1:.8);gl.uniform1f(u.px,1.5/SM);
  gl.bindVertexArray(vao);gl.enable(gl.DEPTH_TEST);gl.disable(gl.BLEND);gl.disable(gl.CULL_FACE);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,null);gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,null);
  gl.viewport(0,0,SM,SM);for(const[m,n]of[[m1,1],[m2,2]]){gl.bindFramebuffer(gl.FRAMEBUFFER,m.f);gl.clear(gl.DEPTH_BUFFER_BIT);gl.uniform1f(u.cien,n);maluj(1)}
  gl.uniform1f(u.cien,0);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,m1.t);gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,m2.t);gl.uniform3fv(u.D1,L1.d);gl.uniform3fv(u.D2,L2.d);gl.uniform2f(u.J,(hal(i,2)-.5)*2/cv.width*1.1,(hal(i,3)-.5)*2/cv.height*1.1);
  gl.bindFramebuffer(gl.FRAMEBUFFER,acc.f);gl.viewport(0,0,acc.w,acc.h);
  if(!k){gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT)}
  // sumowanie: najpierw sama głębia, potem kolor z dodawaniem tylko tam, gdzie głębia się zgadza
  gl.clear(gl.DEPTH_BUFFER_BIT);gl.colorMask(false,false,false,false);maluj();gl.colorMask(true,true,true,true);gl.depthFunc(gl.EQUAL);gl.depthMask(false);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE);maluj();gl.depthFunc(gl.LESS);gl.depthMask(true);gl.disable(gl.BLEND);k++}
 function wynik(){gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,cv.width,cv.height);gl.disable(gl.DEPTH_TEST);gl.useProgram(Q.p);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,acc.t);gl.uniform1i(Q.u.T,0);gl.uniform1f(Q.u.n,k);gl.bindVertexArray(null);gl.drawArrays(gl.TRIANGLES,0,3)}
 // karta graficzna sama zgłasza koniec klatki; słaba dostaje mniej próbek
 let plot=null,t0=0;function petla(){raf=0;if(!sc||utrata)return;const dalej=()=>raf=requestAnimationFrame(petla);
  if(plot){if(gl.getSyncParameter(plot,gl.SYNC_STATUS)!==gl.SIGNALED)return dalej();gl.deleteSync(plot);plot=null;const dt=performance.now()-t0;if(dt>50&&krok>2)krok--;else if(dt<20&&krok<8)krok++;if(dt>180&&++wolno>1)CEL=16}
  if(k>=CEL)return opt.gotowe?.();bufor(cv.width,cv.height);for(let i=0;i<krok&&k<CEL;i++)przebieg();wynik();plot=gl.fenceSync(gl.SYNC_GPU_COMMANDS_COMPLETE,0);t0=performance.now();gl.flush();dalej()}
 cv.addEventListener('webglcontextlost',e=>{e.preventDefault();utrata=true;opt.utrata?.()});
 return{ustaw,rozmiar(w,h,dpr){const m=Math.min(dpr,2,Math.sqrt(3.2e6/(w*h)));const a=Math.round(w*m),b=Math.round(h*m);if(cv.width!==a||cv.height!==b){cv.width=a;cv.height=b;k=0}},gotowaTekstura:()=>Promise.all(Object.values(tex).map(t=>t.p)),licz(n){bufor(cv.width,cv.height);k=0;for(let i=0;i<n;i++)przebieg();wynik()},/** gotowa klatka trafia do obrazka w tym samym zadaniu, zanim przeglądarka wyczyści bufor */zdjecie(x,y,w,h){wynik();const k=cv.width/cv.clientWidth,o=document.createElement('canvas');o.width=Math.min(1200,Math.round(w*k));o.height=Math.round(o.width*h/w);o.getContext('2d').drawImage(cv,x*k,y*k,w*k,h*k,0,0,o.width,o.height);return o.toDataURL('image/webp',.86)}}}

/** rzut punktu (w metrach, x od środka) na ekran; lico frontu jest zawsze w skali 1:1 */
export const rzut=(q,x,y,z=0)=>{const k=q.d/(q.d-z);return[q.cx+x*q.s*k,q.base-(q.yc+(y-q.yc)*k)*q.s]};
