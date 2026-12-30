/* Czarny lakier pod lampą. WebGL2, bez bibliotek. Na stronie działa w osobnym wątku (koniec pliku), w tools/stills.mjs jako zwykły skrypt.
   Rysy: tekstura z kierunkiem (cos2t, sin2t), siłą i klasą. Rysa świeci tylko wtedy, gdy jest
   prostopadła do składowej półwektora w płaszczyźnie lakieru, stąd łuki wokół lampy. Równe pierścienie
   rozbijają: falowanie lakieru, kępy o wspólnym kierunku, starte plamy i długie rysy, które widać w całości. */
(() => {
  const VS = `#version 300 es
precision highp float;
uniform vec2 uRes,uLamp;uniform vec3 uCam,uTgt;uniform float uFov;
flat out vec3 lampP;flat out vec3 lampO;
//GEO
void main(){
  vec2 q=vec2(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.);
  vec3 p=hit(uCam,ray(uLamp));vec3 n=nrm(p,2e-3);
  vec3 r=reflect(normalize(p-uCam),n);
  lampO=p;lampP=p+r*.34;
  gl_Position=vec4(q,0.,1.);
}`;
  const GEO = `
#define sq(a) ((a)*(a))
float crease(float x){return .070+.075*x-.035*x*x;}
float belt(float x){return .285+.045*x-.03*x*x;}
float S(vec2 p){
  float u=p.y-crease(p.x);
  float z=.125*u-.195*(u+sqrt(u*u+7e-5))-.40*u*u-.05*p.x*p.x;
  z+=.050*exp(-sq((p.x-.98)/.42)-sq((p.y+.04)/.34));
  float v=p.y+.355+.05*p.x; z+=.016*exp(-sq(v/.06));
  return z;
}
float gap(vec2 p){return p.x-.40-.06*(p.y-.05)-.16*sq(p.y-.02);}
// klamka licowana z drzwiami
float han(vec2 p){
  vec2 c=vec2(.225,.158);p-=c;p=vec2(p.x+.062*p.y,p.y-.062*p.x);
  vec2 q=abs(p)-vec2(.098,.0165)+.0155;return length(max(q,0.))+min(max(q.x,q.y),0.)-.0155;
}
float SG(vec2 p){
  float b=p.y-belt(p.x);
  float z=S(p)-.0045*(1.-smoothstep(.0008,.0056,abs(gap(p))))*step(b,.02);
  z+=.0026*smoothstep(-.001,-.017,han(p));
  z-=.010*smoothstep(-.004,.002,b);                       // uszczelka
  z-=.22*max(b-.012,0.)-.10*sq(max(b-.012,0.));            // szyba pochylona
  return z;
}
vec3 ray(vec2 px){
  vec2 u=(px*2.-uRes)/uRes.y;vec3 f=normalize(uTgt-uCam),r=normalize(cross(f,vec3(0,1,0))),t=cross(r,f);
  return normalize(f+uFov*(u.x*r+u.y*t));
}
vec3 hit(vec3 o,vec3 d){float t=-o.z/d.z;for(int i=0;i<6;i++){vec3 p=o+d*t;t=(S(p.xy)-o.z)/d.z;}return o+d*t;}
vec3 nrm(vec3 p,float e){return normalize(vec3(SG(p.xy-vec2(e,0))-SG(p.xy+vec2(e,0)),SG(p.xy-vec2(0,e))-SG(p.xy+vec2(0,e)),2.*e));}
`;
  const FS = `#version 300 es
precision highp float;
uniform vec2 uRes,uLamp;uniform vec3 uCam,uTgt;uniform float uFov,uFront,uLampOn;
uniform vec3 uDef; // drobne kółka, głębokie rysy, mgła
uniform sampler2D uScr;
flat in vec3 lampP;flat in vec3 lampO;out vec4 o;
//GEO
float h21(vec2 p){vec3 a=fract(vec3(p.xyx)*.1031);a+=dot(a,a.yzx+33.33);return fract((a.x+a.y)*a.z);}
vec2 nd(vec2 p){ // gradient szumu wartości
  vec2 i=floor(p),f=p-i,u=f*f*f*(f*(f*6.-15.)+10.),d=30.*f*f*(f*(f-2.)+1.);
  float a=h21(i),b=h21(i+vec2(1,0)),c=h21(i+vec2(0,1)),e=h21(i+1.);
  return d*(vec2(b-a,c-a)+(a-b-c+e)*u.yx);
}
const vec3 COLD=vec3(.86,.95,1.),WARM=vec3(1.,.80,.56);
const float CE=1.95,WZ=3.3,FL=-.82;
// pomieszczenie studia widziane w odbiciu
vec3 room(vec3 p,vec3 r,float blur,out float tube){
  float tc=r.y>1e-4?(CE-p.y)/r.y:1e3,tf=r.y<-1e-4?(FL-p.y)/r.y:1e3,tw=r.z>1e-4?(WZ-p.z)/r.z:1e3;
  vec3 c;tube=0.;
  float t=min(tc,min(tf,tw));vec3 q=p+r*t;float fog=exp(-max(t-2.5,0.)*.16);
  if(t==tc){
    c=vec3(.040,.046,.051)*mix(1.,1.9,smoothstep(1.4,WZ,q.z));
    c*=1.-.16*smoothstep(.02+blur,.0,abs(fract(q.x/.6)-.5));
  }else if(t==tw){
    float y=q.y;c=mix(vec3(.046,.053,.059),vec3(.150,.172,.190),smoothstep(-.55,.75,y));
    c=mix(c,vec3(.076,.087,.097),smoothstep(.75,CE,y));
    float g=max(abs(q.x-1.55)-.75,y-1.0);c*=1.-.55*smoothstep(.26,-.20,g)*smoothstep(FL,-.1,y);   // brama
    c*=1.-.45*smoothstep(.20,-.14,max(abs(q.x+1.9)-.5,abs(y-.30)-.34));       // regał
    c*=1.-.25*smoothstep(.02+blur,.0,abs(y+.30));
  }else{
    c=vec3(.050,.057,.063)*smoothstep(-.5,2.1,q.z);             // cień auta na posadzce
    c+=vec3(.125,.146,.160)*exp(-sq((q.z-1.75)/.60))*(.75+.25*sin(q.x*3.3)); // świetlówki w posadzce
    c=mix(c,vec3(.046,.053,.059),smoothstep(2.4,WZ,q.z));
    c*=1.-.20*smoothstep(.02+blur*2.,.0,abs(fract(q.x/1.2)-.5));
  }
  c*=fog;
  // świetlówki na suficie: trzy rzędy wzdłuż auta
  if(tc<1e2){
    vec3 k=p+r*tc;
    for(int i=0;i<3;i++){
      float z=.62+float(i)*.92;float x=k.x+float(i)*.55;float s=x-1.9*floor(x/1.9)-.95;
      float d=length(vec2(max(abs(s)-.78,0.),abs(k.z-z)-.036));float f=fwidth(d);f=min(f,.4);
      float w=blur*tc+f*.75+.004;
      float a=smoothstep(.017+w,.017-w,d)*min(1.,.045/(w+.017));
      tube+=a*38.+.85*exp(-d*13.)*.5+.16*exp(-d*3.6);
    }
  }
  return c;
}
vec2 slope(vec3 l,vec3 v,vec3 t,vec3 b,vec3 n){vec3 h=normalize(normalize(l)+v);return vec2(dot(h,t),dot(h,b))/max(dot(h,n),.05);}
// jedna warstwa rys: x zimne (świetlówki), y ciepłe (lampa); kl: czy warstwa ma też głębokie rysy
vec2 scr(vec2 uv,mat2 m,float kl,vec2 hl,float fall,vec2 a0,vec2 au,vec2 b0,vec2 bu,vec2 lvl,out float haz){
  vec4 s=texture(uScr,m*uv);vec2 cs=s.rg*2.-1.;float L=length(cs);haz=s.b*lvl.x;
  if(L<.04||s.b<.004)return vec2(0.);cs/=L;
  vec2 t=vec2(sqrt(max(.5+.5*cs.x,0.)),sqrt(max(.5-.5*cs.x,0.))*(cs.y<0.?-1.:1.));t=normalize(t*m); // t*m to m^-1 dla obrotu
  float dp=kl*smoothstep(.62,.78,s.b),str=s.b*min(1.,L*1.4)*mix(lvl.x,lvl.y,dp);
  float hlen=length(hl),dl=dot(t,hl);
  // sam środek zlewa się w poświatę, dalej zostają pojedyncze, coraz słabsze iskry
  float lamp=exp(-sq(dl/(.010+.034*s.b)))*(3.6*exp(-hlen/.10)+2.5*exp(-hlen/.40))*fall;
  // głęboka rysa rozprasza światło w każdą stronę, dlatego widać ją w całości, a nie tylko w błysku
  lamp+=(.16*smoothstep(.24,.60,s.b)+1.3*dp)*exp(-hlen/.34)*fall;
  lamp*=smoothstep(.012,.085,hlen);
  float tb=0.;
  {float du=dot(t,au);float k=clamp(-dot(t,a0)/(abs(du)<1e-3?1e-3:du),-4.,4.);vec2 h=a0+k*au;tb+=exp(-sq(dot(t,h)/.03))*exp(-length(h)/.040)/(1.+40.*abs(du));}
  {float du=dot(t,bu);float k=clamp(-dot(t,b0)/(abs(du)<1e-3?1e-3:du),-4.,4.);vec2 h=b0+k*bu;tb+=exp(-sq(dot(t,h)/.03))*exp(-length(h)/.040)/(1.+40.*abs(du));}
  return vec2(tb,lamp)*str;
}
void main(){
  vec2 px=gl_FragCoord.xy;vec3 d=ray(px);vec3 p=hit(uCam,d);
  float gp=gap(p.xy);
  float dist=length(p-uCam),pix=dist*2.*uFov/uRes.y;
  vec3 n0=nrm(p,max(6e-4,.62*pix)),v=-d;
  float foc=length(lampO-uCam);
  float dof=abs(1./dist-1./1.36)*.05;
  float def=smoothstep(uFront-.04,uFront+.04,p.x);
  // skórka pomarańczy: fala kilku milimetrów, zostaje także po korekcie
  vec2 op=nd(p.xy*96.)*.0009+nd(p.xy*41.+7.)*.0014+nd(p.xy*11.)*.0024;
  op*=mix(.42,.95,def);
  vec3 n=normalize(n0+vec3(op,0.));
  vec3 r=reflect(d,n);
  float nv=max(dot(n,v),0.);float F=.043+.957*pow(1.-nv,5.);
  float bl=.0022+dof+def*uDef.z*.006,tube;
  vec3 env=room(p,r,bl,tube);
  // lampa inspekcyjna: tarcza LED w ciemnej obudowie
  vec3 lp=lampP-p;float ld=length(lp);vec3 ln=lp/ld;
  float ang=length(cross(ln,r));ang=(dot(ln,r)>0.?ang:2.-ang)*ld;
  float w=fwidth(ang)*.8+.0012+bl*.3;
  env*=1.-uLampOn*.8*smoothstep(.036+w*3.,.030-w,ang);
  tube*=1.-uLampOn*.92*smoothstep(.034+w,.030-w,ang);
  float disc=smoothstep(.019+w,.019-w,ang);
  vec3 c=(env*6.2+tube*COLD)*F;
  c+=uLampOn*WARM*F*(disc*60.+3.2*exp(-ang*42.)+.55*exp(-ang*11.));
  // rysy
  vec3 T=normalize(vec3(1.,0.,-n0.x/n0.z)),B=cross(n0,T);
  vec2 hl=slope(lampP-p,v,T,B,n0);
  float fall=uLampOn*min(1.6,sq(.36/ld));
  vec3 rr=reflect(d,n0);float tc=rr.y>.02?(CE-p.y)/rr.y:8.;vec3 k=p+rr*min(tc,8.);
  vec3 c0=vec3(k.x,CE,.62),c1=vec3(k.x,CE,1.54);
  vec2 a0=slope(c0-p,v,T,B,n0),au=slope(c0+vec3(.4,0,0)-p,v,T,B,n0)-a0,b0=slope(c1-p,v,T,B,n0),bu=slope(c1+vec3(.4,0,0)-p,v,T,B,n0)-b0;
  vec2 lvl=mix(vec2(.02,.10),uDef.xy,def);
  float A=.82,h1,h2,h3;mat2 m1=mat2(1.,0.,0.,1.)*1.25,m2=mat2(cos(A),sin(A),-sin(A),cos(A))*2.3,m3=mat2(cos(2.2),sin(2.2),-sin(2.2),cos(2.2))*3.7;
  // gdzie rys jest gęsto, a gdzie prawie nic: gąbka nie dociska wszędzie tak samo
  float gest=nd(p.xy*4.3+2.7).x+.7*nd(p.xy*9.+17.).x+.35*nd(p.xy*23.+9.).y,rwa=.06+1.85*pow(smoothstep(-.9,1.3,gest),1.5);
  float zatarte=smoothstep(.15,1.3,nd(p.xy*vec2(3.1,4.7)+31.).y+.30*nd(p.xy*11.+5.).x); // starte, matowe plamy
  vec2 hf=hl+nd(p.xy*8.)*.022+nd(p.xy*31.+4.)*.030+nd(p.xy*83.+1.)*.012;                    // falowanie lakieru przesuwa błyski
  vec2 g=scr(p.xy,m1,1.,hf,fall,a0,au,b0,bu,lvl,h1)+.95*scr(p.xy+.31,m2,0.,hf,fall,a0,au,b0,bu,lvl,h2)+scr(p.xy+.77,m3,0.,hf,fall,a0,au,b0,bu,lvl,h3);
  g*=mix(1.,rwa,def);
  float hr=length(hl),hb=texture(uScr,p.xy*1.7,3.5).b;                // hb: rozmyta gęstość rys
  // cienka rysa rozszczepia światło: z dala od lampy iskry są lekko barwne
  vec3 ten=1.+.42*smoothstep(.05,.22,hr)*cos(6.2832*(vec3(0.,.36,.68)+hr*5.+7.*(h1+h2+h3)));
  vec3 gl=g.x*COLD*2.+g.y*mix(WARM,vec3(1.,.95,.88),.6)*ten*1.15;
  // mgła: suma rys za drobnych, żeby je rozdzielić
  float hz=uLampOn*(.085*exp(-hr/.045)+.030*exp(-hr/.13)+.011*exp(-hr/.42))*fall;
  gl+=mix(.05,1.,def)*uDef.z*(hz*WARM*(.10+.22*rwa+2.6*hb+.5*(h1+h2+h3)+zatarte*(.25+4.*hb))+.010*COLD*(exp(-length(vec2(a0.y,0.))/.05)+exp(-length(vec2(b0.y,0.))/.05)));
  c+=gl*(1.-smoothstep(-.004,.0,p.y-belt(p.x)));
  // szyba i uszczelka nad linią okna
  float bt=p.y-belt(p.x),gls=smoothstep(.010,.013,bt),rub=smoothstep(-.0035,-.0015,bt)*(1.-gls);
  c=mix(c,c*.42+vec3(.004,.005,.006),gls);c=mix(c,vec3(.006,.0065,.007)+c*.03,rub);
  c+=.22*COLD*F*exp(-sq((bt+.0050)/max(.0016,pix*1.1)))*3.; // chrom listwy
  float hn=han(p.xy);c*=1.-.96*smoothstep(.0011+max(.0009,pix*.8),.0011,abs(hn));
  c+=COLD*.030*exp(-sq((hn-.0030)/max(.0009,pix)))*smoothstep(-.004,.012,.158+.062*(p.x-.225)-p.y);
  // szczelina drzwi
  float gm=smoothstep(.0046,.0022,abs(gp))*(1.-gls);
  c+=COLD*.022*exp(-sq((gp-.0060)/max(.0011,pix)))*(1.-gls)*smoothstep(-.45,.1,p.y);c*=1.-.97*gm;
  c*=1.-.35*exp(-abs(gp)*160.)*(1.-gm);
  // ekspozycja, krzywa, ziarno
  vec2 uv=px/uRes;c*=1.-.32*dot(uv-.5,uv-.5);
  c*=1.12;c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);
  c=pow(clamp(c,0.,1.),vec3(1./2.2));
  c+=(h21(px+.5)-.5)*.014;
  o=vec4(c,1.);
}`;
  // rysy jako instancje łuków
  const SV = `#version 300 es
precision highp float;
layout(location=0) in vec4 a;layout(location=1) in vec4 b;uniform vec2 uOff;uniform float uTex;out vec2 vd;out float vs,ac;out vec2 wz;
void main(){ // a: x,y,promień,kąt  b: rozpiętość,szerokość,siła,ziarno
  int s=gl_VertexID/2;float e=float(gl_VertexID%2)*2.-1.;float f=float(s)/14.;
  float an=a.w+(f-.5)*b.x;vec2 c=vec2(cos(an),sin(an)),mid=vec2(cos(a.w),sin(a.w));
  float hw=b.y+1.3/uTex;vec2 p=a.xy+(c-mid)*a.z+c*e*hw;
  vec2 t=vec2(-c.y,c.x);vd=vec2(t.x*t.x-t.y*t.y,2.*t.x*t.y);
  ac=e*hw/b.y;vs=b.z*smoothstep(0.,.12,f)*smoothstep(1.,.88,f);
  wz=vec2(f*b.x*a.z*150.,b.w);
  gl_Position=vec4((p+uOff)*2.-1.,0.,1.);
}`;
  const SF = `#version 300 es
precision highp float;in vec2 vd;in float vs,ac;in vec2 wz;out vec4 o;
void main(){ // rysa nie jest równą kreską: raz płytsza, raz głębsza
  float k=1.-smoothstep(.1,1.,abs(ac)),v=vs*(.62+.38*sin(wz.x+wz.y)*sin(wz.x*.37+wz.y*1.7));o=vec4(vd*.5+.5,v,k*min(1.,v*1.6+.2));}`;

  function prog(gl, v, f) {
    const p = gl.createProgram();
    [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]].forEach(([t, s]) => {
      const h = gl.createShader(t); gl.shaderSource(h, s.replace('//GEO', GEO)); gl.compileShader(h); gl.attachShader(p, h);
    });
    gl.linkProgram(p); p.u = (n) => gl.getUniformLocation(p, n);
    return p;
  }
  // karta składa shader w tle; pytanie o wynik za wcześnie zatrzymałoby całą stronę
  async function gotowe(gl, ps) {
    const k = gl.getExtension('KHR_parallel_shader_compile');
    if (k) for (let i = 0; i < 400 && !ps.every((p) => gl.getProgramParameter(p, k.COMPLETION_STATUS_KHR)); i++) await new Promise((r) => setTimeout(r, 25));
    return ps.every((p) => gl.getProgramParameter(p, gl.LINK_STATUS) || console.warn(gl.getProgramInfoLog(p)));
  }

  function scratches(gl, N, p) {
    let s = 7; const R = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
    const n = 13000, D = new Float32Array(n * 8), G = () => (R() + R() + R() - 1.5) / 1.5;
    // szczotka i gąbka zostawiają kępy rys o podobnym kierunku, reszta leży przypadkowo
    const kepy = Array.from({ length: 60 }, () => [R(), R(), .12 + R() * .20, R() * 6.2832]);
    for (let i = 0; i < n; i++) {
      const dl = i > n - 11, deep = i > n - 23, k = i % 5 < 4 && !deep ? kepy[i % 60] : 0;
      const len = dl ? .16 + R() * .34 : deep ? .03 + R() * .08 : .02 + R() ** 2 * .17, rad = dl ? .8 + R() * 4 : deep ? .35 + R() * 1.6 : .10 + R() * .9;
      D.set([k ? k[0] + G() * k[2] : R(), k ? k[1] + G() * k[2] : R(), rad, k ? k[3] + G() * .34 : R() * 6.2832, len / rad, deep ? .0006 + R() * .0004 : .00022 + R() * R() * .0004, deep ? .8 + R() * .2 : .16 + .52 * R() ** 4, R() * 40], i * 8);
    }
    const tex = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, tex);
    const lv = Math.log2(N) + 1; gl.texStorage2D(gl.TEXTURE_2D, lv, gl.RGBA8, N, N);
    const fb = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, fb);
    gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, tex, 0);
    const va = gl.createVertexArray(); gl.bindVertexArray(va);
    const bf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, bf); gl.bufferData(gl.ARRAY_BUFFER, D, gl.STATIC_DRAW);
    [0, 1].forEach((i) => { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, 4, gl.FLOAT, false, 32, i * 16); gl.vertexAttribDivisor(i, 1); });
    gl.viewport(0, 0, N, N); gl.clearColor(.5, .5, 0, 1); gl.clear(gl.COLOR_BUFFER_BIT);
    gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
    gl.useProgram(p); gl.uniform1f(p.u('uTex'), N);
    for (let x = -1; x < 2; x++) for (let y = -1; y < 2; y++) { gl.uniform2f(p.u('uOff'), x, y); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 30, n); }
    gl.disable(gl.BLEND); gl.bindVertexArray(null); gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    gl.generateMipmap(gl.TEXTURE_2D);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
    const an = gl.getExtension('EXT_texture_filter_anisotropic'); if (an) gl.texParameterf(gl.TEXTURE_2D, an.TEXTURE_MAX_ANISOTROPY_EXT, 8);
    return tex;
  }

  const VIEWS = {
    wide: { cam: [-.46, .19, 1.30], tgt: [.03, -.012, 0], fov: .30, def: [2.3, 2.6, 6.5] },
    tall: { cam: [-.34, .18, 1.30], tgt: [.10, -.045, 0], fov: .27, def: [2.1, 1.9, 7] },
  };

  self.Paint = async function (cv, opt = {}) {
    const gl = cv.getContext('webgl2', { alpha: false, antialias: false, powerPreference: 'low-power', failIfMajorPerformanceCaveat: !opt.force, preserveDrawingBuffer: !!opt.keep });
    if (!gl) return null;
    const p = prog(gl, VS, FS), ps = prog(gl, SV, SF); if (!await gotowe(gl, [p, ps])) return null;
    const tex = scratches(gl, opt.tex || 2048, ps);
    const va = gl.createVertexArray();
    const u = {}; ['uRes', 'uCam', 'uTgt', 'uFov', 'uLamp', 'uFront', 'uDef', 'uLampOn', 'uScr'].forEach((n) => { u[n] = p.u(n); });
    return {
      gl,
      draw({ lamp, front, view, def, on = 1 }) {
        const w = cv.width, h = cv.height, V = view || (w / h > .9 ? VIEWS.wide : VIEWS.tall);
        gl.viewport(0, 0, w, h); gl.useProgram(p); gl.bindVertexArray(va); gl.bindTexture(gl.TEXTURE_2D, tex);
        gl.uniform2f(u.uRes, w, h); gl.uniform3fv(u.uCam, V.cam); gl.uniform3fv(u.uTgt, V.tgt); gl.uniform1f(u.uFov, V.fov);
        gl.uniform2f(u.uLamp, lamp[0] * w, (1 - lamp[1]) * h); gl.uniform1f(u.uFront, front);
        gl.uniform3fv(u.uDef, def || V.def); gl.uniform1f(u.uLampOn, on);
        gl.drawArrays(gl.TRIANGLES, 0, 3);
      },
    };
  };

  // w wątku: strona oddaje płótno, potem przysyła położenie lampy; odpowiedź po każdej klatce mówi, czy karta nadąża
  if (!self.document) {
    let cv, P;
    self.onmessage = async ({ data: d }) => {
      if (d.cv) {
        cv = d.cv; cv.addEventListener('webglcontextlost', () => postMessage('stop'));
        P = self.lakier = await self.Paint(cv); if (P) postMessage({ views: VIEWS }); return;
      }
      if (cv.width !== d.w || cv.height !== d.h) { cv.width = d.w; cv.height = d.h; }
      P.draw(d); P.gl.readPixels(0, 0, 1, 1, P.gl.RGBA, P.gl.UNSIGNED_BYTE, new Uint8Array(4)); postMessage('klatka');
    };
  }
})();
