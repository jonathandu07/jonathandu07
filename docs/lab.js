'use strict';
const $=id=>document.getElementById(id),L=$('lang'),t=s=>s.split('|')[L.selectedIndex]||s,P=Math.PI,T=2*P,{cos,sin,sqrt}=Math;
L.value=(new URLSearchParams(location.search).get('lang')||'fr').toUpperCase();
if(L.selectedIndex<0)L.selectedIndex=0;
document.documentElement.lang=L.value.toLowerCase();
L.onchange=()=>location.search='?lang='+L.value.toLowerCase();
$('title').textContent=t('Atelier de mécanique|Mechanical lab|Taller de mecánica');
$('intro').textContent=t('Modifie les cotes, observe le mouvement et exporte ton dessin.|Change dimensions, explore motion and export your drawing.|Modifica las cotas, observa el movimiento y exporta el dibujo.');
const angle=['Angle|Angle|Ángulo',0,360,60],speed=['tr/min|rpm|rpm',1,120,12];
const modes=[
['Bielle|Slider–crank|Biela',[angle,['Rayon|Radius|Radio',20,85,60],['Bielle|Rod|Biela',100,260,210],speed],'Cotes en mm. La courbe représente la course sur un tour.|Lengths in mm. The curve shows travel over one turn.|Cotas en mm. La curva muestra el recorrido en una vuelta.'],
['Engrenages|Gears|Engranajes',[angle,['Z₁',12,40,24],['Z₂',12,40,16],speed],'Rapport exact, dents schématiques.|Exact ratio, schematic teeth.|Relación exacta, dientes esquemáticos.'],
['3D',[angle,['Inclinaison|Tilt|Inclinación',-80,80,28],['Longueur|Length|Longitud',40,200,140]],'Projection orthographique d’une pièce en fil de fer.|Orthographic wireframe projection.|Proyección ortográfica de una pieza alámbrica.'],
['Gaz|Gas|Gas',[['V₂ (L)',1,20,5],['P₁ (kPa)',10,300,100],['V₁ (L)',1,20,10]],'Gaz parfait à température constante. P₁V₁ = P₂V₂.|Isothermal ideal gas. P₁V₁ = P₂V₂.|Gas ideal isotérmico. P₁V₁ = P₂V₂.'],
['Couple|Torque|Par motor',[['F (N)',1,500,120],['r (mm)',10,300,180],angle],'Moment signé autour du pivot. M = r F sin θ.|Signed torque about the pivot. M = r F sin θ.|Momento con signo. M = r F sin θ.'],
['Rosace|Rosette|Roseta',[['N',2,18,7],['R',30,160,130],['r',4,60,24]],'Géométrie paramétrique exportable.|Exportable parametric geometry.|Geometría paramétrica exportable.'],
['Tri|Sort|Ordenar',[['Étape|Step|Paso',0,28,0]],'Tri à bulles. Une comparaison par étape.|Bubble sort. One comparison per step.|Ordenamiento de burbuja. Una comparación por paso.'],
['Python',[],'Python dans le navigateur. Pyodide chargé via jsDelivr au premier lancement.|Browser Python. Pyodide loads from jsDelivr on first run.|Python en el navegador. Pyodide se carga desde jsDelivr al ejecutar.']];
let mode=0,timer=0,values=[],last=0;
const gold='#ffcd75',mint='#7fe0cd',grey='#7394ae';
const line=(x,y,u,v,c=grey,w=2)=>'<path d="M'+x+' '+y+'L'+u+' '+v+'" stroke="'+c+'" stroke-width="'+w+'" stroke-linecap="round"/>';
const circle=(x,y,r,c=mint,f='none')=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" stroke="'+c+'" fill="'+f+'" stroke-width="3"/>';
const poly=(pts,c=mint)=>'<polyline points="'+pts.join(' ')+'" fill="none" stroke="'+c+'" stroke-width="3"/>';
const seq=(n,fn)=>Array.from({length:n},(_,k)=>fn(k));
const txt=(x,y,s)=>'<text x="'+x+'" y="'+y+'" fill="'+gold+'" font-family="monospace" font-size="18">'+s+'</text>';
function travel(a,r,l){return r+l-r*cos(a)-sqrt(l*l-(r*sin(a))**2)}
function gear(x,z,a,k,c){
 const points=[];
 for(let j=0;j<z;j++)for(const [q,d] of [[0,-.8],[.18,.8],[.48,.8],[.66,-.8]]){
 const u=a+T*(j+q)/z,r=k*(z+d);points.push([x+r*cos(u),190+r*sin(u)])}
 return poly([...points,points[0]],c)+circle(x,190,14,c)+seq(6,j=>line(x,190,x+k*(z-3)*cos(a+j*T/6),190+k*(z-3)*sin(a+j*T/6),c,5)).join('')
}
function draw(){
 const [a,b,c,d]=values,u=a*P/180;
 let s='',out='';
 if(mode===0){
 const x=travel(u,b,c),y=140-b*sin(u),z=125+b*cos(u),q=125+b+c-x;
 s=line(20,140,740,140)+circle(125,140,b,grey)+line(125,140,z,y,gold,12)+line(z,y,q,140,mint,9)+circle(z,y,9,gold,'#081426')+'<rect x="'+(q-28)+'" y="108" width="56" height="64" fill="#26445d" stroke="'+mint+'"/>'+circle(q,140,7,gold)+line(40,350,700,350)+poly(seq(361,j=>[40+j*660/360,350-90*travel(j*P/180,b,c)/(2*b)]))+circle(40+a*660/360,350-90*x/(2*b),6,gold,gold);
 const h=.0001,w=T*d/60,f=k=>travel(u+k*h,b,c);
 out='x = '+x.toFixed(2)+' mm · v = '+((f(1)-f(-1))*w/(2*h)).toFixed(1)+' mm/s · a = '+((f(1)+f(-1)-2*x)*w*w/h**2).toFixed(1)+' mm/s²'
 }else if(mode===1){
 const k=158/Math.max(b,c),x=380-(b+c)*k/2;
 s=gear(x,b,u,k,gold)+gear(x+(b+c)*k,c,-u*b/c-.16*T/c,k,mint);
 out='ω₂ / ω₁ = '+(-b/c).toFixed(3)+' · '+(-d*b/c).toFixed(1)+' rpm'
 }else if(mode===2){
 const v=b*P/180;
 const points=seq(8,j=>{let x=(j&1?1:-1)*c/2,y=(j&2?1:-1)*44,z=(j&4?1:-1)*32;return [380+1.55*(x*cos(u)-z*sin(u)),190+1.55*(y*cos(v)+(x*sin(u)+z*cos(u))*sin(v))]});
 points.forEach((p,j)=>{for(const n of [1,2,4])if(!(j&n))s+=line(...p,...points[j+n],n===1?gold:mint,4)});
 out=c+' × 88 × 64 mm'
 }else if(mode===3){
 s=line(60,30,60,340)+line(60,340,715,340)+txt(20,26,'P')+txt(712,365,'V')+poly(seq(191,j=>[60+32*(1+j/10),340-300/(1+j/10)]))+circle(60+32*c,340-300/c,9,grey)+circle(60+32*a,340-300/a,6,gold,gold);
 out='P₂ = '+(b*c/a).toFixed(2)+' kPa'
 }else if(mode===4){
 const v=c*P/180,x=210+b,y=190,r=40+a*.2;
 s=line(210,y,x,y,mint,10)+circle(210,y,12)+line(x,y,x+r*cos(v),y-r*sin(v),gold,5)+circle(x+r*cos(v),y-r*sin(v),6,gold,gold)+txt(x,y+34,'F');
 out='M = '+(a*b*sin(v)/1000).toFixed(2)+' N·m'
 }else if(mode===5){
 s=poly(seq(1441,j=>{const v=j*T/1440,r=b*cos(a*v)+c*.4;return [380+r*cos(v),190+r*sin(v)]}));out='ρ = '+b+' cos('+a+'θ) + '+(c*.4).toFixed(1)
 }else if(mode===6){
 let ar=[7,2,8,1,6,3,5,4],n=0,k=-1;
 for(let j=7;j>0;j--)for(let h=0;h<j;h++)if(n++<a){k=h;if(ar[h]>ar[h+1])[ar[h],ar[h+1]]=[ar[h+1],ar[h]]}
 ar.forEach((v,j)=>s+=line(100+j*80,330,100+j*80,330-v*32,a&&[k,k+1].includes(j)?gold:mint,36)+txt(94+j*80,370,v));out=ar.join(' · ')
 }else s=txt(70,180,'Python  /  01')+txt(70,220,'x = r + L − r cos θ − √(L² − r² sin² θ)');
 $('scene').innerHTML='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 390" role="img" aria-label="'+t(modes[mode][0])+'"><rect width="760" height="390" fill="#081426" opacity=".7"/>'+s+'</svg>';
 $('result').textContent=out;
}
function stop(){cancelAnimationFrame(timer);timer=0;$('play').textContent='▶'}
function frame(now){
 const dt=Math.min(.1,(now-last)/1000);last=now;
 values[0]=(values[0]+dt*6*(values[3]||8))%360;
 $('i0').value=Math.round(values[0]);$('v0').textContent=Math.round(values[0]);draw();timer=requestAnimationFrame(frame)
}
function choose(j){
 stop();mode=j;
 const [name,fields,note]=modes[j];
 $('tabs').innerHTML=modes.map(([n],k)=>'<button class="'+(k===j?'active':'')+'">'+t(n)+'</button>').join('');
 Array.from($('tabs').children).forEach((el,k)=>el.onclick=()=>choose(k));
 $('py').hidden=j!==7;$('play').hidden=j>2;$('play').setAttribute('aria-label',t('Lecture ou pause|Play or pause|Reproducir o pausar'));
 $('save').hidden=j===7;$('note').textContent=t(note);$('number').textContent='0'+(j+1)+' / 08　'+t(name);
 values=fields.map(f=>f[3]);
 $('inputs').innerHTML=fields.map(([n,min,max,v],k)=>'<label>'+t(n)+'　<code id="v'+k+'">'+v+'</code><input type="range" min="'+min+'" max="'+max+'" value="'+v+'" id="i'+k+'"></label>').join('');
 fields.forEach((f,k)=>$('i'+k).oninput=e=>{if(!k)stop();$('v'+k).textContent=e.target.value;values[k]=+e.target.value;draw()});
 draw()
}
$('play').onclick=()=>{if(timer)return stop();last=performance.now();timer=requestAnimationFrame(frame);$('play').textContent='Ⅱ'};
$('save').onclick=()=>{
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([$('scene').innerHTML],{type:'image/svg+xml'}));a.download='Jonathan-0'+(mode+1)+'.svg';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),2000)
};
let worker;
$('run').onclick=()=>{
 if(worker){worker.terminate();worker=null;$('run').textContent='▶ Python';$('log').textContent='■';return}
 $('log').textContent='Pyodide…';$('run').textContent='■ Stop';
 const url=URL.createObjectURL(new Blob([`onmessage=async e=>{try{
 const base='https://cdn.jsdelivr.net/pyodide/v314.0.8/full/';
 importScripts(base+'pyodide.js');
 const py=await loadPyodide({indexURL:base,stdout:s=>postMessage(String(s))});
 const x=await py.runPythonAsync(e.data);if(x!==undefined)postMessage(String(x))
 }catch(err){postMessage(String(err))}finally{postMessage(null)}}`],{type:'text/javascript'}));
 worker=new Worker(url); URL.revokeObjectURL(url);
 const finish=()=>{worker.terminate();worker=null;$('run').textContent='▶ Python'};
 worker.onerror=()=>{$('log').textContent=t('Chargement impossible|Unable to load|Error de carga');finish()};
 worker.onmessage=e=>{if(e.data===null)return finish();if($('log').textContent==='Pyodide…')$('log').textContent='';if($('log').textContent.length<20000)$('log').textContent+=e.data+'\n'};
 worker.postMessage($('code').value)
};
choose(0);
const {repos,date}=window.PUBLIC;
$('portfolio').textContent=t('Dépôts publics|Public repositories|Repositorios públicos')+' · '+date;
for(const r of repos){
 const box=document.createElement('section'),a=document.createElement('a');a.href='https://github.com/jonathandu07/'+r.name;a.textContent=r.name+' ↗';box.append(a);
 if(r.days)for(const text of ['★ '+r.stars+'　⑂ '+r.forks+'　'+r.created+' → '+r.updated,Object.keys(r.lines).join(' · '),r.tech.join(' · ')]){
 const p=document.createElement('p');p.textContent=text;box.append(p)}
 $('list').append(box)
}
if(repos[0]?.days){
 let days=seq(365,j=>repos.reduce((n,r)=>n+(r.days[j]||0),0)),hours=seq(168,j=>repos.reduce((n,r)=>n+(r.hours[j]||0),0));
 let totals=Array(12).fill(0);
 days.forEach((v,j)=>totals[11-Math.floor(j*12/365)]+=v);
 let s=txt(30,34,'365 d / 12')+txt(420,34,'UTC · 00 → 23');
 totals.forEach((v,j)=>{let x=40+j*28,y=234-155*v/Math.max(1,...totals);s+=line(x,235,x,y,mint,13)+txt(x-9,y-14,v)});
 hours.forEach((v,j)=>{let x=422+j%24*19,y=66+Math.floor(j/24)*26;s+='<rect x="'+x+'" y="'+y+'" width="16" height="21" rx="3" fill="'+gold+'" opacity="'+(.1+.9*v/Math.max(1,...hours))+'"><title>'+j%24+' UTC · '+v+'</title></rect>'});
 $('charts').innerHTML='<svg viewBox="0 0 910 265">'+s+'</svg><p>'+t('12 périodes de 30 ou 31 jours · Lundi à dimanche · Tous auteurs|12 periods of 30 or 31 days · Monday to Sunday · All authors|12 períodos de 30 o 31 días · Lunes a domingo · Todos los autores')+'</p>'
}
if(repos[0]?.days){
 const ds=seq(365,j=>repos.reduce((n,r)=>n+(r.days[j]||0),0)),peak=Math.max(1,...ds);
 const monthly={};
 let iso='<svg viewBox="0 0 960 300" role="img" aria-label="365 days"><style>@keyframes rise{from{transform:scaleY(0)}to{transform:scaleY(1)}}@media(prefers-reduced-motion:no-preference){.bar{animation:rise .75s both;transform-box:fill-box;transform-origin:bottom}}</style>';
 for(let k=0;k<365;k++){
  const n=ds[364-k],day=new Date(Date.parse(date)-(364-k)*86400000).toISOString().slice(0,10),m=day.slice(0,7);
  monthly[m]=(monthly[m]||0)+n;
  const col=Math.floor(k/7),row=k%7,x=86+col*15-row*10,y=98+col*2.35+row*8,h=3+78*Math.sqrt(n/peak);
  iso+='<g class="bar" style="animation-delay:'+col*13+'ms"><title>'+day+' · '+n+'</title><path fill="#285870" d="M'+x+' '+y+'l14 3v-'+h+'l-14 -3Z"/><path fill="#49798d" d="M'+(x+14)+' '+(y+3)+'l9 -7v-'+h+'l-9 7Z"/><path fill="'+(n? n===peak?gold:mint:'#3e5976')+'" d="M'+x+' '+(y-h)+'l14 3 9 -7 -14 -3Z"/></g>'
 }
 const box=document.createElement('section');
 box.innerHTML=iso+'</svg><p>'+Object.entries(monthly).map(([m,n])=>m+'　'+n).join('　·　')+'</p>';
 $('charts').append(box)
}
