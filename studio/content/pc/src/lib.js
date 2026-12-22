// Wspólne dla ekranów (ui-*.html) i nakładki (overlay.html): każda klatka to czysta funkcja czasu t.
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const E={out:x=>1-Math.pow(1-x,4),io:x=>x<.5?8*x**4:1-Math.pow(-2*x+2,4)/2,in:x=>x**3,back:x=>1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2),lin:x=>x};
const p=(t,a,d,e='out')=>E[e](cl((t-a)/d));          // postęp 0→1 od chwili a przez d sekund
const mix=(a,b,k)=>a+(b-a)*k;
const $=s=>document.querySelector(s);
const css=(el,o)=>Object.assign((typeof el==='string'?$(el):el).style,o);
const typed=(txt,t,a,cps)=>txt.slice(0,Math.floor(cl((t-a)*cps,0,txt.length)));
const box=(el,root)=>{let x=0,y=0,e=typeof el==='string'?$(el):el;const w=e.offsetWidth,h=e.offsetHeight;while(e&&e!==root){x+=e.offsetLeft;y+=e.offsetTop;e=e.offsetParent}return{x,y,w,h,cx:x+w/2,cy:y+h/2}};
