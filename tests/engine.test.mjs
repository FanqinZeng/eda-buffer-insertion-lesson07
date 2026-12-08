import test from 'node:test';
import assert from 'node:assert/strict';
import {scan,teacher} from '../site/assets/engine.mjs';
import {spawnSync} from 'node:child_process';
const near=(a,b)=>assert.ok(Math.abs(a-b)<1e-7, `${a} vs ${b}`);
test('teacher hand calculation, placement and boundary',()=>{
 const data=teacher(),{steps,count}=scan(data);
 assert.equal(count,3);
 steps.forEach((s,i)=>near(s.slew,[44,99,95.04][i]));
 assert.deepEqual(steps[1].mid,[8,4]);
 for(const [gap,want] of [[0,0],[5e-10,0],[2e-9,1]]){
   data.limit=99-gap; assert.equal(scan(data).count,want);
 }
 data.nodes[1].x=1;assert.equal(scan(data).steps[0].slew,0);
 data.nodes[1].id='D';assert.throws(()=>scan(data));
});
test('edge direction, zero RC, input validation',()=>{
 const d=teacher();d.nodes[1].x=1;d.nodes[1].y=-4;
 assert.deepEqual(scan(d).steps[0].mid,[1,0]);d.r=0;assert.equal(scan(d).count,0);
 for(const v of [-1,NaN,Infinity,'1'])assert.throws(()=>scan({...d,c:v}));
 d.edges[0].b='missing';assert.throws(()=>scan(d));
});
test('160 seeded nets: independent Python trace, threshold monotonicity and translation',()=>{
 let state=73;const rnd=()=>((state=(Math.imul(1664525,state)+1013904223)>>>0)/2**32);
 const cases=Array.from({length:160},()=>{const d=teacher(); for(const p of d.nodes){p.x=Math.floor(rnd()*33-16)/4;p.y=Math.floor(rnd()*33-16)/4;p.load=Math.floor(rnd()*11)/2;}d.r=rnd()*2;d.c=rnd()*2;d.limit=rnd()*100;return d});
 const py=spawnSync('python3',['site/downloads/reference.py','--batch'],{input:JSON.stringify(cases),encoding:'utf8',maxBuffer:3000000});
 assert.equal(py.status,0,py.stderr);const results=JSON.parse(py.stdout);
 cases.forEach((d,i)=>{const js=scan(d);assert.deepEqual(results[i],js);
 assert.ok(scan({...d,limit:d.limit/2}).count>=js.count);
 const shifted=scan({...d,nodes:d.nodes.map(p=>({...p,x:p.x+10,y:p.y-7}))});
 js.steps.forEach((s,j)=>{assert.equal(s.slew,shifted.steps[j].slew);assert.deepEqual(shifted.steps[j].mid,[s.mid[0]+10,s.mid[1]-7]);});
 });
});
