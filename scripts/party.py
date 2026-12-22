"""Draw both sides of the live view counter on a shared 32 x 20 pixel grid."""
from pathlib import Path
from itertools import groupby

KNIGHT = """
...ooooooo
..ommppmmmo
.ompmoooooo
.omo.oooooo
..o.oowwwcco
...owwwwwccco
..owwwccccccco
..owccoooooooocoo
..occoyyoyyoyyyo
...ocoooooooocoo
.ooommmmmmmmo
ommmmmmccoooocoo
ommoowcccccoowwwoo
omoowcwywccooooooo
oo.occwywcooo
...ooccccooco
....oooooooocooo
....owwcooowwcco
....ooooo.oooooo
"""
MAGE = """
......ooo
.....omwmo
....ommpo
...ommpo
...ompppo
..omppwyppo
..opppyyppo
.oyyyyyyyyyyo
oppmmmmmmmpppo
.ooocoooocooo
..oocooooco
..pooooooopo
.opppyypppwooooo
oppmoyyopppoyyyo
oppompppmppooooo
ooompppppmppo
..oyyypppyyyyo
..oooooooooooo
...occco.occo
"""
SLIME = """
...ooooo
..owwwcco
.owcccccco
occocccocCo
occocccocco
occccccccco
.opppppppo
..ooooooo
"""
def pixels(rows, colors):
    parts=[]
    for y,row in enumerate(rows.strip().splitlines()):
        x=0
        for key,g in groupby(row):
            n=len(list(g))
            if key!='.':
                parts.append(f'<path fill="{colors[key]}" d="M{x} {y}h{n}v1h-{n}z"/>')
            x+=n
    return ''.join(parts)

def render(right):
    palette=dict(o='#100929',w='#fffbdc',c='#49f5ef',C='#49f5ef',p='#7456d3',m='#ff4f9c',y='#ffd456')
    slime=dict(palette)
    if right:slime.update(c='#ff83ba',C='#ff83ba',p='#bc42b3')
    body=pixels(MAGE if right else KNIGHT,palette)
    pet=pixels(SLIME,slime)
    mirror='translate(32) scale(-1 1)' if right else 'translate(0)'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="96" height="60" viewBox="0 0 32 20" shape-rendering="crispEdges">
    <style>
    @media(prefers-reduced-motion:no-preference){{
      .hero{{animation:idle 1.6s steps(2) infinite}}
      .slime{{animation:jump 2.4s steps(4) {'-1.2s' if right else '0s'} infinite}}
      .star{{animation:flash 1.6s steps(2) infinite}}
      .blink{{animation:blink 3.2s steps(1) infinite}}
    }}
    @keyframes idle{{50%{{transform:translateY(-1px)}}}}
    @keyframes jump{{0%,60%,100%{{transform:translateY(0)}}80%{{transform:translateY(-4px)}}}}
    @keyframes flash{{50%{{opacity:.25}}}}
    @keyframes blink{{0%,92%{{opacity:0}}95%{{opacity:1}}100%{{opacity:0}}}}
    </style>
    <g transform="{mirror}">
    <path class="star" d="M8 2h1v2h2v1H9v2H8V5H6V4h2Z" fill="#ffb140"/>
    <g transform="translate(1 12)"><g class="slime">{pet}<path class="blink" opacity="0" fill="{slime['c']}" d="M3 3h1v1H3zM7 3h1v1H7z"/></g></g>
    <g transform="translate(14 1)"><g class="hero">{body}</g></g>
    </g></svg>"""
if __name__ == '__main__':
    for side in ('left','right'):
        (Path(__file__).resolve().parents[1]/'assets'/f'party-{side}.svg').write_text(render(side=='right'))
