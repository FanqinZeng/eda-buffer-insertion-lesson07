import test from 'node:test';
import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
const data=JSON.parse(readFileSync(new URL('../video/data.json',import.meta.url)));
const approx=(v,w)=>assert.ok(Math.abs(v-w)<1e-9,`${v} vs ${w}`);
test('every published fixture and augmented film row verified with independent Python arithmetic',()=>{
 const py=spawnSync('python3',['tests/verify_film_rows.py'],{encoding:'utf8'});
 assert.equal(py.status,0,py.stderr);
});
test('length, r, c controlled experiments and threshold staircase',()=>{
 const sweeps=[[['L2','L4','L8'],[13.2,44,158.4]],[['r0.5','r1','r2'],[22,44,88]],[['c0.5','c1','c2'],[26.4,44,79.2]]];
 for(const [names,expected] of sweeps)names.forEach((name,i)=>approx(data[name].steps[0].slew,expected[i]));
 assert.deepEqual([8,44,95.04,96,99].map(n=>data['limit'+n].count),[3,2,1,1,0]);
 assert.equal(data.scale.checks,16);assert.equal(data.scale.count,8);
 assert.deepEqual(data.equalLoads.steps.filter(s=>s.insert).map(s=>s.id),['e1','e2']);
 for(const key of ['zeroLength','zeroR'])assert.equal(data[key].count,0);
});
