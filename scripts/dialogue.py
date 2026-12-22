"""Three-line, self-contained SVG typewriter for the GitHub image proxy."""
from html import escape
from pathlib import Path
import unicodedata
LINES=("Hi, I'm Roy! 👋",'Python · TypeScript · Swift · Rust','I build desktop tools and livestream scripts.')
DURATION=10
def render():
    out=['''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="174" viewBox="0 0 960 174" role="img" aria-label="'''+escape(' '.join(LINES))+'''">
<rect width="960" height="174" fill="#090724"/>
<path d="M16 6H944V14H952V160H944V168H16V160H8V14H16Z" fill="#070616" stroke="#f7f4ff" stroke-width="4"/>
<path d="M36 41h6v-6h6v6h6v6h-6v6h-6v-6h-6Z" fill="#5dffff"/>
<g font-family="Menlo,Consolas,monospace" font-size="29" font-weight="bold" fill="#ffb33d">''']
    css=[]
    for i,(line,base,speed) in enumerate(zip(LINES,[0,1.55,4.35],[.095,.072,.064])):
        x=72
        for j,c in enumerate(line):
            if not c.isspace():
                key=f'l{i}c{j}'
                a=(base+j*speed)*100/DURATION
                css.append(f'@keyframes {key}{{0%,{a:.2f}%{{opacity:0}}{a+.1:.2f}%,100%{{opacity:1}}}}')
                out.append(f'<text x="{x}" y="{55+i*43}" style="animation:{key} {DURATION}s linear infinite">{escape(c)}</text>')
            x+=30 if unicodedata.east_asian_width(c) in ('W','F') else 18
    return ''.join(out)+'''</g><path d="M887 129h24l-12 12Z" fill="#ff55b8" style="animation:blink 1s steps(2) infinite"/>
<style>@keyframes blink{50%{opacity:.1}}'''+''.join(css)+'''@media(prefers-reduced-motion:reduce){text,path{animation:none!important}}</style></svg>'''
if __name__=='__main__':
    (Path(__file__).resolve().parents[1]/'assets/dialogue.svg').write_text(render())
