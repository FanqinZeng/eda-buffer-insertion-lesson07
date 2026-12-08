import {teacher,scan,tolerance} from '../site/assets/engine.mjs';
import {writeFileSync} from 'node:fs';

function chain(lengths,limit,r=1,c=1){
 const nodes=[{id:'p0',x:0,y:0,load:0}], edges=[];
 lengths.forEach((length,i)=>{
  const a=nodes[i],b={id:'p'+(i+1),x:a.x+length,y:0,load:1};
  nodes.push(b);edges.push({id:'e'+i,a:a.id,b:b.id});
 });
 return {nodes,edges,limit,r,c};
}
const atLimit=limit=>({...teacher(),limit});
const cases={teacher:teacher(),equal:atLimit(99),challenge:atLimit(96),heavy:teacher()};
cases.heavy.nodes[2].load=3;
for(const L of [2,4,8])cases['L'+L]=chain([L],96);
for(const value of [.5,1,2]){
 cases['r'+value]=chain([4],96,value,1);
 cases['c'+value]=chain([4],96,1,value);
}
for(const value of [8,44,95.04,96,99,98.9999999995,98.999999998])cases['limit'+value]=atLimit(value);
cases.scale=chain(Array.from({length:16},(_,i)=>1+i%4),20);
cases.zeroLength=chain([0],0);cases.zeroR=chain([4],0,0);
cases.equalLoads=atLimit(96);cases.equalLoads.nodes[3].load=1.5;

function exportTrace(input){
 const {steps,count}=scan(input);
 const pins=new Map(input.nodes.map(p=>[p.id,p]));
 const threshold=input.limit+tolerance;
 let appended=0;
 const rows=steps.map((step,i)=>{
  const a=pins.get(step.a),b=pins.get(step.b);
  if(step.insert)appended++;
  return {...step,dx:b.x-a.x,dy:b.y-a.y,half:step.L/2,avg:[(a.x+b.x)/2,(a.y+b.y)/2],
   wireTerm:2.2*step.R*step.C,loadTerm:2.2*step.R*step.load,totalCap:step.C+step.load,
   checks:i+1,appended,threshold,decision:step.insert?'>':'≤'};
 });
 return {input,steps:rows,count,checks:rows.length};
}
const write=(path,data)=>writeFileSync(new URL('../'+path,import.meta.url),JSON.stringify(data,null,2)+'\n');
write('site/downloads/examples.json',cases);
write('video/data.json',Object.fromEntries(Object.entries(cases).map(([id,net])=>[id,exportTrace(net)])));
