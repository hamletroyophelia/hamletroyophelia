from html import escape
import re
from pathlib import Path
from urllib.request import urlopen
from datetime import date
from xml.etree import ElementTree as ET
def render(d, page=None):
    if page is None:
        with urlopen('https://github.com/users/hamletroyophelia/contributions',timeout=20) as response:
            page=response.read().decode()
    days={}
    for tag in re.findall(r'<td [^>]*data-date=[^>]*>',page):
        attrs=dict(re.findall(r'([\w-]+)="([^"]*)"',tag))
        days[attrs['id']]=date.fromisoformat(attrs['data-date'])
    rows=sorted((days[k],int(n) if n!='No' else 0) for k,n in re.findall(r'<tool-tip [^>]*for="([^"]+)"[^>]*>(No|\d+) contributions? on',page) if k in days)
    assert len(rows)>=365 and (rows[-1][0]-rows[0][0]).days==len(rows)-1
    v=[n for _,n in rows[-364:]]
    best=now=0
    for n in v:
        now=now+1 if n else 0
        best=max(now,best)
    m=d['metrics']; a=d['public_activity']
    s=['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 448" font-family="Helvetica Neue,Arial,sans-serif">
    <defs><linearGradient id="sky" x2="1" y2=".5"><stop stop-color="#0b1836"/><stop offset="1" stop-color="#252055"/></linearGradient><linearGradient id="line"><stop stop-color="#85daff"/><stop offset=".6" stop-color="#c49cff"/><stop offset="1" stop-color="#ffd37a"/></linearGradient></defs>
    <rect width="960" height="448" fill="url(#sky)" rx="4"/>
    <style>@media(prefers-reduced-motion:reduce){.snake{display:none}}</style>''']
    add=s.append
    add('<path d="M18 6H942V14H954V434H942V442H18V434H6V14H18Z" fill="none" stroke="#ba935a" stroke-width="3"/>')
    for x in (17,943):
        for y in (17,431):
            add(f'<path transform="translate({x} {y})" fill="#ffdf8a" d="M-2 -9h4v6h6v6h-6v6h-4v-6h-6v-6h6Z"/>')
    for i in range(38):
        add(f'<rect x="{35+(i*263)%888}" y="{178+(i*i*7)%49}" width="2" height="2" fill="#91a9f7"/>')
    def t(x,y,label,size=15,color='#c6c9f4',anchor='start'):
        add(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-size="{size}" font-weight="{650 if size>25 else 500}">{escape(str(label))}</text>')
    t(32,36,'✦  GitHub',16,'#ffda86')
    t(924,36,a['window_start']+'   —   '+a['window_end']+'   UTC',14,anchor='end')
    for i,(name,val) in enumerate(zip(['Projects','Stars','Followers','Commits 30d','PRs 30d','Issues 30d'],[m['project_count'],m['total_stars'],m['followers'],a['authored_commits'],a['created_prs'],a['created_issues']])):
        x=96+i*153
        t(x,85,val if val!=None else '—',36,'#fff','middle');t(x,110,name,17,anchor='middle')
    add('<path d="M32 132H928" stroke="#ffffff30"/>')
    t(32,165,'52 weeks   ·   '+str(sum(v))+' contributions',18,'#fff')
    t(925,165,f'Streak   {now} d      ·      Best   {best} d',16,'#ffda86','end')
    w=[sum(v[i:i+7]) for i in range(0,364,7)]
    points=[]
    for i,n in enumerate(w):
        x=44+i*17
        y=235-48*n/max(1,max(w))
        points.append(f'{x},{y:.1f}')
        for j,c in enumerate(v[7*i:7*i+7]):
            u=x-8+j*2; b=262+j*12
            color=['#364374','#898fe7','#c69afc','#ffcb6a','#ffe3bc'][min(4,c)]
            h=min(27,c*3)
            if h:add(f'<path d="M{u} {b}v-{h}l14 -2v{h}z" fill="#986ebe"/>')
            add(f'<path d="M{u} {b-h}l14 -2 2 9 -14 2z" fill="{color}"/>')
    add(f'<polyline points="{" ".join(points)}" stroke="url(#line)" fill="none" stroke-width="3" stroke-linejoin="round"/>')
    for i in range(7):
        add(f'<circle class="snake" r="{5-i*.38}" fill="#fff1cf"><animateMotion dur="36s" begin="-{7-i}s" repeatCount="indefinite" path="M43 266h867l2 12H45l2 12H914l2 12H49l2 12H918l2 12H53l2 12H922"/></circle>')
    t(32,370,str(rows[-364][0]),13);t(926,370,str(rows[-1][0]),13,anchor='end')
    x=32
    for (lang,num),col in zip(sorted(m['primary_languages'].items(),key=lambda e:-e[1])[:5],['#9bdeff','#c9aaff','#ffacca','#ffdeaa','#a6f4dd']):
        width=896*num/max(1,sum(m['primary_languages'].values()))
        add(f'<rect x="{x}" y="390" width="{max(1,width-3)}" height="6" rx="3" fill="{col}"/>')
        t(x,424,lang+'  '+str(num),15,col); x+=width
    add('</svg>')
    out=''.join(s)
    ET.fromstring(out)
    return out
