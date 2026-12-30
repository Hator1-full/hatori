// Prosty rysunek frontu z szerokością i wysokością: podgląd mebla obok formularza. Jednostka = 1 mm.
import {buduj,cm,wezId} from './mebel.js';
/** same prostokąty frontu, w kolorze wykończenia */
export function front(c,D){const H=c.h,b=buduj(c,D);let g='';
 for(const q of b.cz){if(!q.n&&q.mat!=='metal'||q.rola==='plecy'||q.rola==='wszuflada'||q.m>=0&&q.rola!=='front'&&q.rola!=='szuflada'&&q.n&&b.K[q.m]!=='o'&&c.t!=='regal')continue;g+=`<rect x="${q.x|0}" y="${H-q.y-q.dy|0}" width="${Math.round(q.dx)}" height="${Math.round(q.dy)}"${q.mat==='drzwi'?` fill="${wezId(D.fronty,c.d).kolor}"`:''}/>`}
 return`<g fill="${wezId(D.fronty,c.f).kolor}">${g}</g>`}
export function rysunek(c,D){const{w:W,h:H}=c,u=Math.max(W/42,H/30);
 const l=(a,z,p)=>`M${a}L${z}`+[a,z].map(([x,y])=>p?`M${x} ${y-u*.4}v${u*.8}`:`M${x-u*.4} ${y}h${u*.8}`).join('');
 return`<svg xmlns="http://www.w3.org/2000/svg" class="rys" viewBox="${-3.8*u} ${-u} ${W+7.6*u} ${H+4.9*u}" role="img" aria-label="Front mebla: ${cm(W)} na ${cm(H)} cm">${front(c,D)}<path d="M${-u} ${H}H${W+u}${l([0,H+1.6*u],[W,H+1.6*u],1)}${l([-1.4*u,0],[-1.4*u,H],0)}"/><text x="${W/2}" y="${H+3.6*u}" font-size="${1.8*u}">${cm(W)}</text><text transform="translate(${-2.1*u} ${H/2}) rotate(-90)" font-size="${1.8*u}">${cm(H)}</text></svg>`}
