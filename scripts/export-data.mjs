import {teacher,scan} from '../site/assets/engine.mjs';
import {writeFileSync} from 'node:fs';
const heavy=teacher();heavy.nodes[2].load=3;
const cases={teacher:teacher(),equal:{...teacher(),limit:99},challenge:{...teacher(),limit:96},heavy};
const write=(path,data)=>writeFileSync(new URL('../'+path,import.meta.url),JSON.stringify(data,null,2)+'\n');
write('site/downloads/examples.json',cases);
write('video/data.json',Object.fromEntries(Object.entries(cases).map(([name,input])=>[name,{input,...scan(input)}])));
