from html import escape
import re
from datetime import timedelta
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
    s=['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 608" font-family="Helvetica Neue,Arial,sans-serif">
    <defs><linearGradient id="sky" x2="1" y2=".5"><stop stop-color="#090620"/><stop offset="1" stop-color="#231254"/></linearGradient><linearGradient id="line"><stop stop-color="#85daff"/><stop offset=".6" stop-color="#c49cff"/><stop offset="1" stop-color="#ff57be"/></linearGradient></defs>
    <rect width="960" height="608" fill="url(#sky)" rx="4"/>
    <style>@media(prefers-reduced-motion:reduce){.snake{display:none}.food{animation:none!important}}</style>''']
    add=s.append
    add('<path d="M18 6H942V14H954V594H942V602H18V594H6V14H18Z" fill="none" stroke="#8a73ff" stroke-width="3"/>')
    for x in (17,943):
        for y in (17,591):
            add(f'<path transform="translate({x} {y})" fill="#ff57be" d="M-2 -9h4v6h6v6h-6v6h-4v-6h-6v-6h6Z"/>')
    for i in range(38):
        add(f'<rect x="{35+(i*263)%888}" y="{178+(i*i*7)%49}" width="2" height="2" fill="#91a9f7"/>')
    def t(x,y,label,size=15,color='#c6c9f4',anchor='start'):
        add(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-size="{size}" font-weight="{650 if size>25 else 500}">{escape(str(label))}</text>')
    t(32,36,'✦  GitHub',16,'#ffb33d')
    t(924,36,a['window_start']+'   —   '+a['window_end']+'   UTC',14,anchor='end')
    for i,(name,val) in enumerate(zip(['Projects','Stars','Followers','Commits 30d','PRs 30d','Issues 30d'],[m['project_count'],m['total_stars'],m['followers'],a['authored_commits'],a['created_prs'],a['created_issues']])):
        x=96+i*153
        t(x,85,val if val!=None else '—',36,'#fff','middle');t(x,110,name,17,anchor='middle')
    add('<path d="M32 132H928" stroke="#ffffff30"/>')
    t(32,165,'52 weeks   ·   '+str(sum(v))+' contributions',18,'#fff')
    t(925,165,f'Streak   {now} d      ·      Best   {best} d',16,'#ffb33d','end')
    w=[sum(v[i:i+7]) for i in range(0,364,7)]
    points=[]
    for i,n in enumerate(w):
        x=44+i*17
        y=235-48*n/max(1,max(w))
        points.append(f'{x},{y:.1f}')
        for j,c in enumerate(v[7*i:7*i+7]):
            x0,y0=x-7,248+j*15
            color=['#33406c','#898fe7','#c69afc','#ffcb6a','#ffe3bc'][min(4,c)]
            add(f'<rect x="{x0}" y="{y0}" width="14" height="12" rx="2" fill="#33406c"/>')
            if c:
                step=j*52+(i if j%2==0 else 51-i)
                add(f'<rect class="food" x="{x0}" y="{y0}" width="14" height="12" rx="2" fill="{color}" style="animation:bite 36.4s linear {step/10-4:.1f}s infinite"/>')
    add(f'<polyline points="{" ".join(points)}" stroke="url(#line)" fill="none" stroke-width="3" stroke-linejoin="round"/>')
    add('<style>@keyframes bite{0%,24%{opacity:0}28%,100%{opacity:1}}</style>')
    path="M44 254h867v15H44v15h867v15H44v15h867v15H44v15h867"
    for i in reversed(range(9)):
        col=('#ffb33d' if i==0 else '#52faff' if i<5 else '#65aea8')
        add(f'<g class="snake"><animateMotion dur="36.4s" begin="{i/10-4}s" repeatCount="indefinite" path="{path}"/><rect x="-7" y="-6" width="14" height="12" rx="3" fill="{col}"/>')
        if not i:
            add('<path d="M-4 -3h2v4h-2zM2 -3h2v4H2z" fill="#13203f"/>')
        add('</g>')
    t(32,371,str(rows[-364][0]),14)
    t(926,371,str(rows[-1][0]),14,anchor='end')
    add('<path d="M32 390H928M464 407V578" stroke="#59648d"/>')
    end=rows[-1][0]
    week=v[-1-end.weekday():]
    start=end-timedelta(days=end.weekday())
    t(34,426,'This week   '+str(sum(week)),21,'#ffb33d')
    t(428,426,f'{start:%m/%d} – {end:%m/%d}',16,anchor='end')
    for i,label in enumerate('Mon Tue Wed Thu Fri Sat Sun'.split()):
        x=58+i*58
        n=week[i] if i<len(week) else None
        h=68*(n or 0)/max(1,max(week))
        add(f'<rect x="{x-14}" y="467" width="28" height="78" rx="4" fill="#2e3963"/>')
        if n:
            add(f'<rect x="{x-14}" y="{545-h}" width="28" height="{h}" rx="4" fill="#52faff"/>')
        t(x,460,n if n is not None else '–',16,'#ecf6ff','middle')
        t(x,570,label,15,anchor='middle')
    t(498,426,'Languages',21,'#ffb33d')
    t(924,426,'By public repository count',16,anchor='end')
    langs=sorted(m['primary_languages'].items(),key=lambda pair:-pair[1])
    total=sum(n for _,n in langs)
    if len(langs)>4:
        langs=langs[:3]+[('Other',sum(n for _,n in langs[3:]))]
    for i,(lang,num) in enumerate(langs):
        y=459+i*36
        col=['#51f9ff','#c9aaff','#ff60ba','#ffdeaa'][i]
        t(498,y,lang[:12],16,col)
        add(f'<rect x="620" y="{y-11}" width="225" height="10" rx="5" fill="#39446c"/><rect x="620" y="{y-11}" width="{225*num/total:.2f}" height="10" rx="5" fill="{col}"/>')
        t(924,y,f'{num/total:.1%}',16,'#fff','end')
    add('</svg>')
    out=''.join(s)
    ET.fromstring(out)
    return out
