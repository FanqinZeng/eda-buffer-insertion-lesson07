"""Render the three-edge scan and threshold comparisons from the JS trace."""
from pathlib import Path
import argparse
import json
import math
from PIL import ImageDraw
from film_common import Film, TEAL, GOLD, MUTED, IVORY, FAINT, PANEL, ease, n

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / 'video/data.json').read_text())
parser = argparse.ArgumentParser()
parser.add_argument('--lang', choices=['zh','en'], default='zh')
parser.add_argument('--stills', action='store_true')
parser.add_argument('--sample', action='store_true')
args = parser.parse_args()
film = Film(ROOT,args.lang)
def say(zh,en):
    return zh if film.lang == 'zh' else en
def point(x,y):
    return (130+85*x,790-73*y)
def frame(t):
    im,scene=film.frame_shell(t)
    d=ImageDraw.Draw(im)
    u=(t-scene['start'])/scene['duration']
    second=t>=scene['units'][1]['start']
    kind=scene['kind']
    case=DATA['challenge'] if kind=='finish' and second else DATA['teacher']
    net=case['input']
    pins={p['id']:p for p in net['nodes']}
    steps=case['steps']
    i=min(2,int(3*u)) if kind in ('scan','compare','finish') else 1
    s=steps[i]
    active=TEAL
    for xx in range(1,11):
        for yy in range(1,8):
            x,y=point(xx,yy)
            d.ellipse((x-2,y-2,x+2,y+2),fill=FAINT)
    def route(st,f,color,width):
        a,b=pins[st['a']],pins[st['b']]
        dx,dy=b['x']-a['x'],b['y']-a['y']
        dist=st['L']*min(1,max(0,f))
        hx=min(abs(dx),dist)
        bend=point(a['x']+math.copysign(hx,dx),a['y'])
        end=point(a['x']+math.copysign(hx,dx),a['y']+math.copysign(dist-hx,dy))
        d.line([point(a['x'],a['y']),bend,end],fill=color,width=width)
        return end
    for st in steps:route(st,1,FAINT,7)
    f=ease(min(1,u*1.8))
    if kind in ('scan','compare','finish'):f=ease((u*3)%1)
    if kind=='site':f=.5*ease(min(1,u*2))
    end=route(s,f,active,9)
    x,y=end;d.ellipse((x-9,y-9,x+9,y+9),fill=IVORY)
    for pid,p in pins.items():
        x,y=point(p['x'],p['y'])
        d.ellipse((x-11,y-11,x+11,y+11),fill=IVORY)
        film.text(im,pid,x-22,y+18,28,IVORY,True)
    def buf(st,label=None):
        x,y=point(*st['mid'])
        d.polygon([(x-13,y-15),(x+16,y),(x-13,y+15)],fill=GOLD)
        if label:
            film.text(im,label,x-35,y-58,25,GOLD,True)
    if kind=='site' and u>.45:buf(s)
    if kind=='finish':
        sites={}
        for st in steps[:i+1]:
            if st['insert']:
                sites.setdefault(tuple(st['mid']),[]).append(st)
        for group in sites.values():
            label=' + '.join(st['id'] for st in group)
            if len(group)>1:label+=' (2)'
            buf(group[0],label)
    if kind=='site' and second:
        a,b=pins[s['a']],pins[s['b']]
        x,y=point((a['x']+b['x'])/2,(a['y']+b['y'])/2)
        d.line((x-12,y-12,x+12,y+12),fill=GOLD,width=4);d.line((x-12,y+12,x+12,y-12),fill=GOLD,width=4)
    film.text(im,s['id']+'   '+s['a']+' → '+s['b'],135,763,32,TEAL)
    d.rounded_rectangle((1050,275,1815,801),radius=23,fill=PANEL,outline=FAINT,width=2)
    def txt(label,y,size=36,color=IVORY):
        film.text(im,label,1090,y,film.fit_size(label,673,size),color)
    if kind=='length':
        txt(say('沿线累积距离','Distance along the route'),319)
        txt(n(f*s['L'])+' / '+n(s['L']),415,62,TEAL)
        txt('|Δx| + |Δy| = 4 + 2',555)
        txt('L = '+n(s['L']),670,44,GOLD)
    elif kind=='rc':
        txt('R = rL = '+n(s['R']),322,45,TEAL)
        if u>.16:txt('C = cL = '+n(s['C']),422,45,TEAL)
        if second:
            txt('C + Cload = '+n(s['C']+s['load']),534)
            txt('2.2 × 6 × 7.5 = '+n(s['slew']),652,47,GOLD)
    elif kind=='site':
        txt(say('沿线长度中点','Half the routed length'),324)
        txt('L / 2 = '+n(s['L']/2),416,49,TEAL)
        txt('BUF_X1   ('+', '.join(map(n,s['mid']))+')',529,41,GOLD)
        if second:txt(say('×   坐标均值 (7, 3)','×   Coordinate average (7, 3)'),655,34)
    elif kind=='scan':
        txt(say('原始边队列','Original edge queue'),316)
        for j,st in enumerate(steps):
            txt(('▶  ' if j==i else '     ')+st['id']+'     '+st['a']+' → '+st['b'],410+102*j,43,TEAL if j==i else MUTED)
    else:
        threshold=net['limit']
        if kind=='boundary':threshold=8+(99-8)*ease(min(1,u*1.85))
        values=[st['slew'] for st in steps]
        if kind=='branch':
            target=DATA['heavy']['steps'][1]['slew']
            values[1]+=(target-values[1])*ease(min(1,u*1.7))
        txt(say('插入前转换时间','Transition time before insertion'),303)
        scale=4.5
        for j,(st,v) in enumerate(zip(steps,values)):
            y=440+j*94
            film.text(im,st['id'],1090,y-16,27,MUTED,True)
            length=v*scale*(ease(min(1,max(0,u*3-j))) if kind=='compare' else 1)
            d.rectangle((1164,y,1164+length,y+22),fill=GOLD if v>threshold+1e-9 else TEAL)
            film.text(im,n(v),1170+length,y-9,26,IVORY)
        tx=1164+threshold*scale
        for y in range(396,662,16):d.line((tx,y,tx,y+8),fill=IVORY,width=2)
        txt(say('阈值 ','Limit ')+n(round(threshold,2)),688,32)
        if kind=='finish':film.text(im,'BUF_X1 × '+str(sum(st['insert'] for st in steps[:i+1])),1468,690,31,GOLD)
    return im
film.output_materials(frame)
if args.stills:film.stills(frame)
else:film.encode(frame,sample=args.sample)
