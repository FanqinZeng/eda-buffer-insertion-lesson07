import {teacher,scan,tolerance} from './engine.mjs';
import {initLessonPlayer} from './player.mjs';
const $=id=>document.getElementById(id);
const key='buffer07-language';
let lang='zh';
try{lang=localStorage.getItem(key)||lang;}catch{}
lang=new URLSearchParams(location.search).get('lang')||lang;
const tr=(zh,en)=>lang==='en'?en:zh;
const fmt=x=>Number(x.toPrecision(14)).toString();
let net=teacher(), step=1, interval=null, scale={};
function preset(name){
 const d=teacher();
 if(name==='equal')d.limit=99;
 if(name==='challenge')d.limit=96;
 if(name==='heavy')d.nodes[2].load=3;
 return d;
}
function route(d,trace,index,hero=false){
 const xs=d.nodes.map(p=>p.x),ys=d.nodes.map(p=>p.y);
 const loX=Math.min(...xs),loY=Math.min(...ys),hiX=Math.max(...xs),hiY=Math.max(...ys);
 const k=Math.min(344/Math.max(hiX-loX,1),170/Math.max(hiY-loY,1));
 const x=v=>220+(v-loX-(hiX-loX)/2)*k,y=v=>124-(v-loY-(hiY-loY)/2)*k;
 if(!hero)scale={k};
 const pins=new Map(d.nodes.map(p=>[p.id,p]));
 const steps=trace.steps;
 const path=s=>{const a=pins.get(s.a),b=pins.get(s.b);return `M${x(a.x)},${y(a.y)} H${x(b.x)} V${y(b.y)}`};
 let svg='<svg viewBox="0 0 440 268" role="img" aria-label="'+tr('三条原始边和缓冲器位置','Three original edges and buffer positions')+'"><g fill="none" stroke="#395661" stroke-width="3">';
 for(const s of steps)svg+=`<path d="${path(s)}"/>`;
 svg+='</g>';
 if(index>0)svg+=`<path d="${path(steps[index-1])}" fill="none" stroke="#76cbb5" stroke-width="5"/>`;
 const groups=new Map();
 for(const s of steps.slice(0,index).filter(s=>s.insert)){
  const key=s.mid.join(',');if(!groups.has(key))groups.set(key,[]);groups.get(key).push(s.id);
 }
 for(const [pos,edges] of groups){
  const [a,b]=pos.split(',').map(Number),px=x(a),py=y(b);
  svg+=`<g transform="translate(${px} ${py})"><path d="M-8 -10 L10 0 L-8 10Z" fill="#dfbd78"/><text y="-17" fill="#dfbd78" text-anchor="middle">${edges.join(' + ')}</text></g>`;
 }
 for(const p of d.nodes){
  svg+=`<g data-pin="${p.id}" transform="translate(${x(p.x)} ${y(p.y)})"><circle r="8" fill="#eeeadd" stroke="#0b232c" stroke-width="3"/><circle r="17" fill="transparent"/><text y="27" text-anchor="middle" fill="#eeeadd">${p.id}</text></g>`;
 }
 return svg+'</svg>';
}
function bars(result){
 const max=Math.max(net.limit,...result.steps.map(s=>s.slew),1),bar=v=>260*(v/max);
 const x=62+bar(net.limit);
 let svg=`<svg viewBox="0 0 440 268" role="img" aria-label="${tr('各边的转换时间','Transition time per edge')}"><text x="8" y="26" fill="#dfbd78">${tr('阈值','Limit')} ${fmt(net.limit)}</text>`;
 for(const [i,s] of result.steps.entries()){
  const y=60+i*70;
  svg+=`<text x="8" y="${y+17}" fill="#eeeadd">${s.id}</text><rect x="62" y="${y}" width="${bar(s.slew)}" height="19" fill="${s.insert?'#dfbd78':'#76cbb5'}"/><text x="62" y="${y+43}" fill="#eeeadd">${fmt(s.slew)} · ${s.insert?tr('超限','over'):tr('通过','pass')}</text>`;
 }
 return svg+`<path stroke="#fff" stroke-width="2" stroke-dasharray="5 5" d="M${x} 40V246"/></svg>`;
}
function stop(){clearInterval(interval);interval=null;}
function render(){
 const result=scan(net),s=result.steps[step-1];
 $('net').innerHTML=route(net,result,step);
 $('bars').innerHTML=bars(result);
 const previous=$('prev'),next=$('next'),focused=document.activeElement;
 previous.disabled=step===0;
 next.disabled=step===result.steps.length;
 if(focused===previous && previous.disabled)next.focus({preventScroll:true});
 if(focused===next && next.disabled)previous.focus({preventScroll:true});
 $('auto').textContent=interval?tr('暂停','Pause'):tr('自动扫描','Auto scan');
 const total=result.steps.slice(0,step).filter(s=>s.insert).length;
 $('trace').textContent=tr(`已扫描 ${step}/3 条边 · 已插入 ${total} 个。`,`Scanned ${step}/3 edges · ${total} inserted. `)+(s?` ${s.id} · ${s.a} → ${s.b} · `+(s.insert?`BUF_X1 @ (${s.mid.map(fmt).join(', ')})`:tr('通过','Pass')):tr(' 从 D 开始。',' Start at D.'));
 $('log').innerHTML=result.steps.map(st=>`<article class="edge-row"><strong>${st.id} · ${st.a} → ${st.b}</strong><span>${st.insert?tr('插入','Insert'):tr('通过','Pass')}</span><p>L = ${fmt(st.L)}　 R = ${fmt(st.R)}　 C = ${fmt(st.C)}</p><p>2.2 × ${fmt(st.R)} × (${fmt(st.C)} + ${fmt(st.load)}) = <b>${fmt(st.slew)}</b></p><p class="decision">${st.slew} ${st.insert?'&gt;':'≤'} ${net.limit+tolerance}</p><small>${tr('右侧为浮点计算结果','Right side evaluated in floating point')}: ${net.limit} + 10⁻⁹</small></article>`).join('');
 const invalid=document.querySelector('[aria-invalid="true"]');
 $('error').textContent=invalid?tr('当前输入无效。请填写有限数字；负载、阈值和单位 RC 须非负。图中保留上次有效结果。','Invalid input. Enter finite numbers and nonnegative loads, limit and unit RC. Charts retain the last valid values.'):'';
}
function sync(){
 for(const k of ['r','c','limit'])$(k).value=net[k];
 for(const input of $('pins').querySelectorAll('input'))input.value=net.nodes[+input.dataset.i][input.dataset.field];
 for(const input of document.querySelectorAll('[aria-invalid]'))input.removeAttribute('aria-invalid');
}
$('pins').innerHTML=net.nodes.map((p,i)=>'<tr><th>'+p.id+'</th>'+['x','y','load'].map(k=>i===0&&k==='load'?'<td>—</td>':`<td><input aria-label="${p.id} ${k}" data-i="${i}" data-field="${k}" type="number" step="any" ${k==='load'?'min="0"':''}></td>`).join('')+'</tr>').join('');
document.addEventListener('input',e=>{
 const input=e.target,k=input.dataset.field;
 if(!k)return;
 const d=structuredClone(net),obj=input.dataset.i!==undefined?d.nodes[+input.dataset.i]:d;
 obj[k]=input.valueAsNumber;
 try{scan(d);net=d;input.removeAttribute('aria-invalid');}
 catch{input.setAttribute('aria-invalid','true');}
 stop();render();
});
let drag;
$('net').addEventListener('pointerdown',e=>{
 const pin=e.target.closest('[data-pin]');if(!pin||document.querySelector('[aria-invalid="true"]'))return;
 const p=net.nodes.find(p=>p.id===pin.dataset.pin);
 const ratio=440/$('net').querySelector('svg').getBoundingClientRect().width/scale.k;
 drag={index:net.nodes.indexOf(p),x:p.x,y:p.y,sx:e.clientX,sy:e.clientY,ratio};
 $('net').setPointerCapture(e.pointerId);stop();
});
$('net').addEventListener('pointermove',e=>{
 if(!drag)return;
 const {index,x,y,sx,sy,ratio}=drag;
 const p=net.nodes[index];
 p.x=x+Math.round((e.clientX-sx)*ratio*10)/10;p.y=y-Math.round((e.clientY-sy)*ratio*10)/10;
 sync();render();
});
for(const ev of ['pointerup','pointercancel','lostpointercapture'])$('net').addEventListener(ev,()=>drag=null);
function reset(){stop();net=preset($('preset').value);step=1;sync();render();}
$('reset').onclick=reset;$('preset').onchange=reset;
$('prev').onclick=()=>{stop();step=Math.max(0,step-1);render()};
$('next').onclick=()=>{stop();step=Math.min(3,step+1);render()};
$('auto').onclick=()=>{if(interval){stop();render();return;}if(step>=3)step=0;interval=setInterval(()=>{step++;if(step>=3)stop();render()},1100);render();};
window.addEventListener('pagehide',stop);
$('try-heavy').onclick=()=>{$('preset').value='heavy';reset();$('lab').scrollIntoView();$('preset').focus({preventScroll:true});};
const questions=[
 [['e1 的曼哈顿长度是多少？','What is the Manhattan length of e1?'],[['4','4'],['6','6'],['8','8']],1,['水平 4 加竖直 2，得到长度 6。','Four horizontal units plus two vertical units gives six.']],
 [['阈值为 96 时插入在哪条边？','Which edge gets a buffer at a limit of 96?'],[['e0','e0'],['e1','e1'],['e2','e2']],1,['只有 e1 的 99 超过 96 加容差。e2 的 95.04 可以通过。','Only e1 at 99 exceeds 96 plus tolerance. Edge e2 at 95.04 passes.']],
 [['阈值恰好 99，插入几个？','How many insertions at exactly 99?'],[['0','0'],['1','1'],['2','2']],0,['最大值等于阈值，满足 s ≤ limit + 10⁻⁹。','The maximum equals the limit and satisfies s ≤ limit + 10⁻⁹.']],
 [['e1 的沿线中点在哪里？','Where is the halfway site on e1?'],[['(7, 3)','(7, 3)'],['(9, 3)','(9, 3)'],['(8, 4)','(8, 4)']],2,['从 (5,4) 沿 HV 路线走 3，尚未转弯。','Walk three units from (5,4) along the HV route. You reach the site before the bend.']],
 [['只增加 S1 负载会改变哪条边的估计？','Which estimate changes if only S1 load increases?'],[['e0 与 e1','e0 and e1'],['只有 e1','e1 alone'],['全部','All three']],1,['这个模型只读取当前边终点的负载。只有 e1 指向 S1。','The model reads only the immediate endpoint load. Only e1 ends at S1.']],
 [['何时结束插入？','When does insertion stop?'],[['扫描完原始边','After scanning the original edges'],['所有段达标后','After every segment passes'],['用完两种缓冲器后','After using both buffer sizes']],0,['每条原始边最多插一个。插入后的时序必须另行求解。','Each original edge receives at most one buffer. Post-insertion timing requires a separate analysis.']]
];
const answered=new Map();
$('questions').innerHTML=questions.map((q,i)=>`<article class="question"><h3 id="q${i}"></h3><form data-q="${i}"><select aria-labelledby="q${i}">${q[1].map((_,j)=>`<option value="${j}"></option>`).join('')}</select><button type="submit"></button></form><p class="feedback" role="status"></p></article>`).join('');
function quiz(){
 document.querySelectorAll('[data-q]').forEach((f,i)=>{
 const [title,options,answer,explanation]=questions[i];$('q'+i).textContent=tr(...title);
 [...f.querySelector('select').options].forEach((o,j)=>o.textContent=tr(...options[j]));
 f.querySelector('button').textContent=tr('核对','Check');
 const feedback=f.nextElementSibling;
 if(answered.has(i)){const ok=answered.get(i)===answer;feedback.className='feedback '+(ok?'good':'bad');feedback.textContent=(ok?tr('正确。','Correct. '):tr('再想想。','Try again. '))+tr(...explanation);}
 else feedback.textContent='';
 f.onsubmit=e=>{e.preventDefault();answered.set(i,Number(f.querySelector('select').value));quiz();};
 f.querySelector('select').onchange=()=>{answered.delete(i);quiz();};
 });
}
function language(v,emit=true){
 lang=v==='en'?'en':'zh';$('language').value=lang;document.documentElement.lang=tr('zh-CN','en');
 document.title=tr('哪条边需要缓冲器？','Which edge needs a buffer?')+' · Buffer 07';
 for(const el of document.querySelectorAll('[data-zh]'))el.textContent=el.dataset[lang];
 for(const a of document.querySelectorAll('[data-local]'))a.href=a.dataset.local+'?lang='+lang;
 try{localStorage.setItem(key,lang)}catch{}
 const u=new URL(location.href);u.searchParams.set('lang',lang);history.replaceState(null,'',u);
 const demo=preset('challenge');$('hero-net').innerHTML=route(demo,scan(demo),2,true);
 quiz();render();
 if(emit)document.dispatchEvent(new CustomEvent('lessonlanguagechange',{detail:{language:lang}}));
}
$('language').onchange=e=>language(e.target.value);
sync();language(lang,false);initLessonPlayer();
