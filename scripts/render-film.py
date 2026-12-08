"""Cue-synchronized lesson animation using exported per-edge JS decisions."""
import argparse
import json
import math
from pathlib import Path
from PIL import ImageDraw
from film_common import Film, TEAL, GOLD, MUTED, IVORY, FAINT, PANEL, ease, n

ROOT=Path(__file__).resolve().parents[1]
DATA=json.loads((ROOT/'video/data.json').read_text())
BASE=DATA['challenge']
STEPS=BASE['steps']
PINS={p['id']:p for p in BASE['input']['nodes']}
ROSE='#ed9e89'
def pt(x,y):
    return 130+78*x,735-64*y
def split_phase(p,parts):
    """Discrete item and its within-item progress without looping at the end."""
    k=min(parts-1,int(p*parts))
    return k,min(1,max(0,p*parts-k))
def scaled(p):
    return ease(min(1,p*1.65))

class Lesson:
    def __init__(self,film):
        self.film=film
    def tr(self,z,e):
        return z if self.film.lang=='zh' else e
    def text(self,value,x,y,size=34,color=IVORY,width=790,mono=False):
        label=str(value)
        size=self.film.fit_size(label,width,size,mono)
        self.film.text(self.im,label,x,y,size,color,mono)
    def panel(self,x1,y1,x2,y2):
        self.d.rounded_rectangle((x1,y1,x2,y2),radius=16,fill=PANEL,outline=FAINT,width=2)
    def tag(self,value,x,y,color=TEAL,width=780):
        self.text(value,x,y,29,color,width)
    def route(self,row,f,color,width):
        a=PINS[row['a']]
        travel=max(0,min(1,f))*row['L']
        h=min(abs(row['dx']),travel)
        bx=a['x']+math.copysign(h,row['dx'])
        by=a['y']+math.copysign(travel-h,row['dy'])
        end=pt(bx,by)
        self.d.line([pt(a['x'],a['y']),pt(bx,a['y']),end],fill=color,width=width)
        return end
    def net(self,idx=None,f=1,records=(),cross=False):
        for x in range(1,11):
            for y in range(1,8):
                X,Y=pt(x,y);self.d.ellipse((X-2,Y-2,X+2,Y+2),fill=FAINT)
        for row in STEPS:self.route(row,1,FAINT,7)
        if idx is not None:
            ex,ey=self.route(STEPS[idx],f,TEAL,9)
            self.d.ellipse((ex-8,ey-8,ex+8,ey+8),fill=TEAL)
        for a in PINS.values():
            x,y=pt(a['x'],a['y']);self.d.ellipse((x-10,y-10,x+10,y+10),fill=IVORY)
            self.text(a['id'],x-20,y+17,27,IVORY,70,True)
        groups={}
        for row in records:groups.setdefault(tuple(row['mid']),[]).append(row['id'])
        for pos,ids in groups.items():
            x,y=pt(*pos);self.d.polygon([(x-13,y-15),(x+16,y),(x-13,y+15)],fill=GOLD)
            self.text(' + '.join(ids),x-48,y-53,25,GOLD,200,True)
        if cross:
            x,y=pt(*STEPS[1]['avg'])
            for a in [-1,1]:self.d.line((x-12,y+a*12,x+12,y-a*12),fill=ROSE,width=4)
            self.text('(7, 3)',x-48,y+18,25,ROSE,120,True)
    def queue(self,index,records):
        self.tag(self.tr('输入顺序','Input order'),116,715)
        for j,st in enumerate(STEPS):
            x=120+j*126
            self.d.rounded_rectangle((x,765,x+108,816),radius=8,outline=TEAL if j==index else FAINT,width=3)
            self.text(st['id'],x+25,775,24,IVORY,70,True)
        self.text(self.tr('候选列表','Records')+'  ['+', '.join(records)+']',556,771,28,GOLD,360)
    def code(self,active,linevalue):
        self.panel(960,273,1818,826)
        self.tag(self.tr('伪代码 · 原始边扫描','Pseudocode · original edge scan'),995,294)
        lines=['for e in edges:', '  L = route_length(e)', '  R, C, load = lookup(e, L)',
               '  s = 2.2 * R * (C + load)', '  if s > limit + 1e-9:', '    append(e, BUF_X1, half_HV(e))']
        for i,line in enumerate(lines):
            y=372+55*i
            if i==active:self.d.rounded_rectangle((984,y-6,1794,y+39),radius=7,fill='#184b4b')
            self.text(f'{i+1:02}',997,y,23,TEAL if i==active else MUTED,60,True)
            self.text(line,1057,y,30,IVORY if i==active else MUTED,725,True)
        self.d.line((992,718,1780,718),fill=FAINT,width=2)
        self.text(linevalue,996,747,36,GOLD,773)
    def lines(self,heading,rows):
        self.panel(960,273,1818,826)
        self.tag(heading,995,304)
        gap=min(118,385/max(1,len(rows)-1))
        for j,line in enumerate(rows):
            self.text(line,995,404+j*gap,45,IVORY if j<len(rows)-1 else GOLD,770)
    def header(self,z,e):
        self.tag(self.tr(z,e),119,275,TEAL,1640)
    def two_terms(self,values,labels,selected,heading,maxv,progress,footer):
        self.header(*heading)
        self.text(self.tr('线项','Wire term')+'   2.2 r c L²',118,342,31,TEAL,650)
        self.text(self.tr('负载项','Load term')+'   2.2 r L Cload',860,342,31,GOLD,800)
        x0=520;scale=925/maxv
        for j,(row,label) in enumerate(zip(values,labels)):
            y=447+j*106
            self.text(label,129,y-6,33,IVORY if j<=selected else MUTED,340)
            self.d.rounded_rectangle((x0,y,x0+925,y+42),radius=5,fill=PANEL)
            if j>selected:continue
            f=scaled(progress) if j==selected else 1
            wire=scale*row['wireTerm']*f;load=scale*row['loadTerm']*f
            if wire>0:self.d.rectangle((x0,y,x0+wire,y+42),fill=TEAL)
            if load>0:self.d.rectangle((x0+wire,y,x0+wire+load,y+42),fill=GOLD)
            self.text(n(row['slew']),1470,y-8,39,IVORY,290)
        self.d.line((116,760,1790,760),fill=FAINT,width=2)
        self.text(footer,120,785,31,IVORY,1640)
    def compare_pair(self,left,right,heading,p=1):
        self.header(*heading)
        for j,(name,data,accent) in enumerate([(*left,TEAL),(*right,GOLD)]):
            x=118+j*855
            self.panel(x,355,x+808,800);self.tag(name,x+32,390,accent,735)
            for i,(lab,val) in enumerate(data):
                yy=481+i*86
                self.text(lab,x+32,yy,31,MUTED,500)
                self.text(val,x+480,yy,40,accent if i==len(data)-1 else IVORY,300)
                self.d.line((x+32,yy+62,x+32+(735*scaled(p) if i==len(data)-1 else 735),yy+62),fill=FAINT,width=2)
    def parameter_pair(self,u,p):
        self.header('同一基线，每次只改变一个参数','One baseline. Change one parameter at a time.')
        self.text('L = 4   Cload = 1   r = c = 1  →  s ≈ 44',120,326,30,IVORY,1610)
        self.text(self.tr('线项','Wire term'),1230,326,26,TEAL,220)
        self.text(self.tr('负载项','Receiver term'),1500,326,26,GOLD,280)
        # Both panels use the same numerical scale and retain the common baseline.
        scale=395/max(DATA[prefix+str(value)]['steps'][0]['slew'] for prefix in ['r','c'] for value in [.5,1,2])
        for side,prefix in enumerate(['r','c']):
            x=114+side*856
            self.panel(x,373,x+824,830)
            title=self.tr('只改单位电阻 · c = 1','Resistance only · c = 1') if side==0 else self.tr('只改单位电容 · r = 1','Capacitance only · r = 1')
            self.tag(title,x+24,393,TEAL if u==side+1 else IVORY,775)
            current,f=split_phase(p,3) if u==side+1 else (2,1)
            for j,value in enumerate([.5,1,2]):
                row=DATA[prefix+str(value)]['steps'][0];y=490+95*j
                ready=(j==1) or u>side+1 or (u==side+1 and j<=current)
                active=u==side+1 and j==current
                factor=scaled(f) if active and j!=1 else 1
                self.text(prefix+' = '+n(value),x+24,y-8,29,IVORY if ready else MUTED,145)
                self.d.rectangle((x+185,y,x+580,y+28),fill=FAINT)
                if ready:
                    wire=row['wireTerm']*scale*factor
                    load=row['loadTerm']*scale*(factor if prefix=='r' else 1)
                    self.d.rectangle((x+185,y,x+185+wire,y+28),fill=TEAL)
                    self.d.rectangle((x+185+wire,y,x+185+wire+load,y+28),fill=GOLD)
                    self.text(n(row['slew']),x+608,y-10,32,GOLD if active else IVORY,180)
            footer=self.tr('线项与负载项一起缩放','Both contributions scale') if side==0 else self.tr('负载项始终为 8.8','Receiver term stays at 8.8')
            self.text(footer if u>=side+1 else self.tr('基线：估计值 44','Baseline estimate: 44'),x+24,774,28,MUTED,775)
    def draw(self,t):
        self.im,s=self.film.frame_shell(t);self.d=ImageDraw.Draw(self.im)
        units=s['units']
        u=next((i for i,unit in enumerate(units) if t<unit['end']),len(units)-1)
        p=max(0,min(1,(t-units[u]['start'])/(units[u]['end']-units[u]['start'])))
        self.scene(s['kind'],u,p)
        return self.im
    def scene(self,k,u,p):
        T=self.tr
        row=STEPS[1]
        if k in ['scan','queue','first','length','rc','site','compare','identity','finish']:
            if k=='scan':
                i=[1,split_phase(p,3)[0],1][u];self.net(i,scaled(p));self.queue(i,[])
                if u==0:self.lines(T('设计问题','Design question'),['s(e) ≤ 96 ?',T('哪条边会超限？','Which edge will violate?')])
                elif u==1:self.lines(T('输入 → 候选记录','Inputs → candidate records'),['e0   e1   e2','r, c, Cload, limit','→ (edge, BUF_X1, x, y)'])
                else:self.lines(T('输出字段','Output fields'),[T('原始边编号','Original edge ID'),T('插入前转换时间','Pre-insertion slew'),'BUF_X1, (x, y)'])
            elif k=='queue':
                phase,_=split_phase(p,[1,2,3][u])
                advanced=u==2 and phase==2
                i=1 if advanced else 0
                self.net(i,0 if advanced else scaled(p));self.queue(i,[])
                active=[[0],[1,2],[3,4,0]][u][phase]
                messages=[T('取出 e0','Take e0'),T('沿 HV 量长度','Measure the HV route'),T('读取终点负载','Read the endpoint load'),T('合成估计值','Combine the RC terms'),T('比较并分支','Compare and branch'),T('仅超限时写入列表','Append on violation only')]
                self.code(active,T('e0 通过，移到 e1','e0 passes. Advance to e1.') if advanced else messages[active])
            elif k=='first':
                st=STEPS[0];j,_=split_phase(p,3)
                i=1 if u==1 and j==2 else 0
                self.net(i,0 if i==1 else scaled(p));self.queue(i,[])
                self.code(([0,1,2] if u==0 else [3,4,0])[j],
                    ([st['a']+' → '+st['b'],'L = '+n(st['L']),'R = C = '+n(st['R'])+'   Cload = '+n(st['load'])] if u==0 else
                     ['s = 2.2 × 4 × 5 = '+n(st['slew']),T('44 通过，跳过插入','44 passes. Skip insertion.'),T('移到 e1','Advance to e1')])[j])
            elif k=='length':
                h=abs(row['dx'])/row['L'];f=scaled(p)*h if u==0 else h+(1-h)*scaled(p)
                self.net(1,f);self.queue(1,[])
                self.lines(T('曼哈顿长度','Manhattan length'),(['S0 (5, 4) → (9, 4)','|Δx| = '+n(abs(row['dx']))] if u==0 else
                    ['(9, 4) → S1 (9, 2)','|Δy| = '+n(abs(row['dy'])),'L = 4 + 2 = '+n(row['L'])]))
            elif k=='rc':
                self.net(1,1);self.queue(1,[])
                rows=[['R = rL = '+n(row['R']),'C = cL = '+n(row['C'])],
                      ['C = '+n(row['C']),'Cload(S1) = '+n(row['load']),'C + Cload = '+n(row['totalCap'])],
                      ['R = '+n(row['R']),'C + Cload = '+n(row['totalCap']),'s ≈ 2.2 × 6 × 7.5 = '+n(row['slew'])]][u]
                self.lines(T('e1 的插入前估计','Pre-insertion estimate for e1'),rows[:1+min(len(rows)-1,int(p*len(rows)*1.7))])
            elif k=='site':
                self.net(1,1 if u==0 else .5*(scaled(p) if u==1 else 1),[row] if u>0 and (u==2 or p>.48) else [],u==2)
                self.queue(1,[])
                if u==0:self.code(4,T('约 99，超过阈值加容差','About 99, above limit + tolerance'))
                elif u==1:self.lines(T('到半程时停下','Stop halfway along the wire'),['L / 2 = '+n(row['half']),'S0 (5, 4) → (8, 4)','BUF_X1 @ (8, 4)'])
                else:self.lines(T('两种中点','Two midpoint conventions'),[T('沿线中点   (8, 4)','Route midpoint   (8, 4)'),T('坐标均值   (7, 3)','Coordinate average   (7, 3)')])
            elif k=='compare':
                if u<2:
                    i=1 if u==0 and p<.6 else 2
                    self.net(i,1 if i==1 else scaled(p),[row]);self.queue(i,[row['id']])
                    if u==0:self.code(5 if i==1 else 0,'(e1, BUF_X1, 8, 4)' if i==1 else T('移到 e2','Advance to e2'))
                    else:self.code(3 if p<.55 else 4,'2.2 × 6 × 7.2 ≈ '+n(STEPS[2]['slew']) if p<.55 else T('通过，保留一条记录','Pass. Keep one record.'))
                else:
                    def pair(st):
                        return (st['id']+'   '+st['a']+' → '+st['b'],[('L',n(st['L'])),('Cload',n(st['load'])),('s ≈',n(st['slew'])),(T('判定','Decision'),T('插入','Insert') if st['insert'] else T('通过','Pass'))])
                    self.compare_pair(pair(row),pair(STEPS[2]),('相同长度 · 阈值 96','Equal lengths · limit 96'),p)
            elif k=='identity':
                recs=DATA['teacher']['steps']
                i=1 if u==0 and p<.5 else 2
                self.net(i,1,recs[:i+1]);self.queue(i,[r['id'] for r in recs[:i+1]])
                self.lines(T('每条原始边的候选','Candidates per original edge'),[r['id']+'   BUF_X1 @ ('+', '.join(map(n,r['mid']))+')' for r in recs[:i+1]]+([T('共享位置需要物理检查','Shared sites need a physical check')] if u==2 else []))
            else:
                final=DATA['equalLoads']['steps']
                self.net(2,scaled(p),[row] if u==0 else final[1:])
                self.queue(2,['e1'] if u==0 else ['e1','e2'])
                self.lines(T('实验室预测 · 阈值 96','Lab prediction · limit 96'),['Cload(S2): 1.2 → 1.5','L(e1) = L(e2) = '+n(final[2]['L']),T('预测 e2 的判定','Predict the e2 decision')] if u==0 else
                    ['s(e1) ≈ s(e2) ≈ '+n(final[2]['slew']),T('候选编号：e1、e2','Candidate IDs: e1, e2'),T('用 Python 核对记录','Verify the records in Python')])
        elif k=='terms':
            r=DATA['L4']['steps'][0]
            self.header('展开一阶 RC 模型','Expand the first-order RC model')
            self.text('s = 2.2 r (c L² + Cload L)',136,364,57,IVORY,1570)
            x=140;y=520;scale=1370/r['slew'];w=scale*r['wireTerm'];l=scale*r['loadTerm']
            self.d.rounded_rectangle((x,y,x+1370,y+72),radius=6,fill=PANEL)
            self.d.rectangle((x,y,x+w*(scaled(p) if u==0 else 1),y+72),fill=TEAL)
            if u:self.d.rectangle((x+w,y,x+w+l*scaled(p),y+72),fill=GOLD)
            self.text('2.2 r c L² = '+n(r['wireTerm']),x,y+106,41,TEAL,810)
            if u:self.text('2.2 r Cload L = '+n(r['loadTerm']),926,y+106,41,GOLD,850)
            self.text('L = 4     r = c = Cload = 1',x,761,31,MUTED,1260)
        elif k=='parameters':
            self.parameter_pair(u,p)
        elif k in ['lengths','resistance','capacitance']:
            if k=='lengths':
                ids=['L2','L4','L8'];labels=['L = 2','L = 4','L = 8'];idx=u;f=p
                heading=('只变长度 · r = c = Cload = 1','Length only · r = c = Cload = 1')
            else:
                prefix='r' if k=='resistance' else 'c'
                fixed='c' if prefix=='r' else 'r'
                ids=[prefix+'0.5',prefix+'1',prefix+'2'];labels=[prefix+' = '+n(x) for x in [.5,1,2]]
                idx,f=split_phase(p,3) if u==0 else (2,1)
                heading=('只变 '+prefix+' · L = 4，'+fixed+' = Cload = 1','Vary '+prefix+' only · L = 4, '+fixed+' = Cload = 1')
            rows=[DATA[name]['steps'][0] for name in ids];curr=rows[idx]
            footer=T('当前行：线项 + 负载项','Current row: wire + receiver')+' = '+n(curr['wireTerm'])+' + '+n(curr['loadTerm'])+' ≈ '+n(curr['slew'])
            self.two_terms(rows,labels,idx,heading,max(st['slew'] for st in rows),f,footer)
        elif k=='boundary':
            limits=[8,44,95.04,96,99]
            j=min(4,2*u+(1 if p>.49 and u<2 else 0))
            case=DATA['limit'+str(limits[j])]
            self.header('固定线网 · 改变同单位的阈值','Fixed net · vary the limit in the same time unit')
            self.panel(114,352,1040,812);self.panel(1070,352,1800,812)
            x0=220;scale=6.8;xx=x0+case['input']['limit']*scale
            for i,st in enumerate(case['steps']):
                y=438+103*i;self.text(st['id'],137,y,26,IVORY,72,True)
                self.d.rectangle((x0,y,x0+st['slew']*scale,y+28),fill=GOLD if st['insert'] else TEAL)
                self.text('s ≈ '+n(st['slew'])+'   '+(T('超限','over') if st['insert'] else T('通过','pass')),x0,y+39,24,IVORY,680)
            for yy in range(400,727,17):self.d.line((xx,yy,xx,yy+8),fill=IVORY,width=2)
            self.tag(T('阈值','Limit')+' = '+n(limits[j]),140,749)
            for i,lim in enumerate(limits):
                y=389+i*77;selected=i==j
                self.text(n(lim),1112,y,34,TEAL if selected else MUTED,270)
                if i<=j:
                    count=DATA['limit'+str(lim)]['count']
                    self.text(str(count)+' '+T('个候选','candidate' if count==1 else 'candidates'),1405,y,35,GOLD if selected else MUTED,355)
        elif k=='tolerance':
            self.header('比较实际操作数 · 绝对容差 1e-9','Compare actual operands · absolute tolerance 1e-9')
            self.text('s ≤ limit + 1e−9',123,363,50,IVORY,1600)
            for i,key in enumerate(['limit98.9999999995','limit98.999999998']):
                case=DATA[key];r=case['steps'][1]
                if u==0 or (u==1 and p<.45 and i==1):continue
                y=459+145*i;self.panel(118,y,1795,y+120)
                self.tag('limit = '+str(case['input']['limit']),148,y+12)
                expr=str(r['slew'])+' '+r['decision']+' '+repr(r['threshold'])
                self.text(expr,145,y+65,34,IVORY,1170,True)
                self.text(T('插入','Insert') if r['insert'] else T('通过','Pass'),1380,y+56,38,GOLD if r['insert'] else TEAL,360)
            if u==0:self.text(T('相等通过；严格超出时插入','Equality passes. Insert on strict excess.'),132,568,37,GOLD,1560)
        elif k=='scale':
            case=DATA['scale'];rows=case['steps'];count=[0,1+int(p*6),7+int(scaled(p)*9)][u]
            self.header('十六条原始边 · r = c = Cload = 1 · 阈值 20','Sixteen original edges · r = c = Cload = 1 · limit 20')
            for i,st in enumerate(rows):
                x=116+(i%8)*212;y=371+(i//8)*159
                self.panel(x,y,x+185,y+133)
                color=GOLD if st['insert'] else TEAL
                self.text(st['id'],x+13,y+9,27,color if i<count else MUTED,135,True)
                self.text('L '+n(st['L']),x+13,y+53,26,IVORY,155)
                if i<count:self.text(('+' if st['insert'] else '✓')+' '+n(st['slew']),x+13,y+89,25,color,155)
            records=rows[count-1]['appended'] if count else 0
            self.text(T('已检查','Checks')+f'   {count} / '+str(case['checks']),125,732,47,TEAL,750)
            self.text(T('候选记录','Candidates')+'   '+str(records),987,732,47,GOLD,770)
        elif k=='zero':
            def card(key,title):
                r=DATA[key]['steps'][0]
                return (title,[('L / r',n(r['L'])+' / '+n(DATA[key]['input']['r'])),('R / C',n(r['R'])+' / '+n(r['C'])),('Cload',n(r['load'])),('s',n(r['slew'])+' · '+T('通过','pass'))])
            left=card('zeroLength',T('端点重合','Coincident endpoints'));right=card('zeroR',T('单位电阻为零','Zero unit resistance'))
            if u==0:right=(T('接下来保持 L = 4','Next: keep L = 4'),[('L','4'),('r','?')])
            self.compare_pair(left,right,('两个零边界 · 阈值为零','Two zero cases · limit zero'),p)
        elif k=='branch':
            self.header('单独调整 S1 的终点负载','Change only the load at S1')
            self.net(1 if u==0 else 0,scaled(p))
            self.tag(T('仅查当前边的终点负载','Read only the current endpoint load'),120,758)
            self.panel(960,343,1815,823)
            for i,(before,after) in enumerate(zip(DATA['teacher']['steps'],DATA['heavy']['steps'])):
                y=393+109*i
                self.text(before['id'],992,y,31,TEAL,103,True)
                self.text(n(before['slew'])+' → '+n(after['slew']),1110,y,41,GOLD if i==1 else IVORY,655)
            self.text(T('插入后必须重建 RC 模型','Rebuild RC after insertion') if u==2 else 'Cload(S1): 1.5 → 3',994,754,30,TEAL,760)
        else:raise ValueError(k)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--lang',choices=['zh','en'],default='zh')
    ap.add_argument('--stills',action='store_true')
    ap.add_argument('--sample',action='store_true')
    args=ap.parse_args()
    film=Film(ROOT,args.lang)
    lesson=Lesson(film)
    film.output_materials(lesson.draw)
    if args.stills:film.stills(lesson.draw)
    else:film.encode(lesson.draw,sample=args.sample)
