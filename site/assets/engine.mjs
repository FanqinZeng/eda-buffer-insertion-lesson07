export const tolerance=1e-9;
export function teacher(){
 return {nodes:[{id:'D',x:1,y:4,load:0},{id:'S0',x:5,y:4,load:1},{id:'S1',x:9,y:2,load:1.5},{id:'S2',x:9,y:6,load:1.2}],
 edges:[{id:'e0',a:'D',b:'S0'},{id:'e1',a:'S0',b:'S1'},{id:'e2',a:'S0',b:'S2'}],r:1,c:1,limit:8};
}
function finite(value,nonnegative=false){
 if(!Number.isFinite(value)||(nonnegative&&value<0))throw RangeError('Invalid numeric parameter');
}
function indexed(records){
 const map=new Map();
 for(const rec of records){
  if(typeof rec.id!=='string'||!rec.id||map.has(rec.id))throw Error('Missing or repeated ID');
  map.set(rec.id,rec);
 }
 return map;
}
export function scan({nodes,edges,r,c,limit}){
 const pins=indexed(nodes);indexed(edges);
 for(const p of nodes){finite(p.x);finite(p.y);finite(p.load,true);}
 for(const v of [r,c,limit])finite(v,true);
 const steps=edges.map(({id,a,b})=>{
  const start=pins.get(a),end=pins.get(b);
  if(!start||!end)throw Error('Unknown endpoint');
  const dx=end.x-start.x,dy=end.y-start.y,L=Math.abs(dx)+Math.abs(dy),R=r*L,C=c*L,load=end.load;
  const slew=2.2*R*(C+load);finite(slew);
  const half=L/2,h=Math.min(Math.abs(dx),half);
  return {id,a,b,L,R,C,load,slew,mid:[start.x+Math.sign(dx)*h,start.y+Math.sign(dy)*(half-h)],insert:slew>limit+tolerance};
 });
 return {steps,count:steps.filter(s=>s.insert).length};
}
