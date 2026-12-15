"""Render the public contribution calendar as a self-contained pixel reef."""
import os
import json
import subprocess
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'data-date' in a and 'data-level' in a:
            self.days[date.fromisoformat(a['data-date'])] = int(a['data-level'])


cache = os.getenv('REEF_INPUT')
if cache:
    html = Path(cache).read_text(encoding='utf-8-sig')
else:
    req = Request('https://github.com/users/KushalVadhar/contributions',
                  headers={'User-Agent': 'KushalVadhar-profile-reef'})
    with urlopen(req, timeout=25) as response:
        html = response.read().decode()
cal = Calendar()
cal.feed(html)
days = sorted(cal.days)
if not 360 <= len(days) <= 371 or not all(0 <= x <= 4 for x in cal.days.values()):
    raise ValueError('Incomplete calendar. Keeping the last good reef.')

# Each fish turns at the end of a row. CSS keyframes share a single
# clock so a pellet vanishes as its fish reaches it, including on loops.
svg = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="292" viewBox="0 0 1120 292" role="img">
<title>Reef Rush | GitHub contribution calendar</title>
<defs>
<linearGradient id="sea" x2="0" y2="1"><stop stop-color="#18203f"/><stop offset="1" stop-color="#09122a"/></linearGradient>
<pattern id="lines" width="8" height="4" patternUnits="userSpaceOnUse"><rect width="8" height="1" fill="#070924" opacity=".18"/></pattern>
</defs>
<style>
text{font-family:monospace;font-weight:bold;fill:#dfeaff;font-size:16px}
.loop{animation-duration:24s;animation-timing-function:linear;animation-iteration-count:infinite}
@keyframes bite{50%{transform:translateY(-3px)}}
.jaw{animation:bite .28s infinite alternate}
@keyframes bubbles{to{transform:translate(-15px,-5px);opacity:0}}
.bubble{animation:bubbles .65s infinite}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<rect width="1120" height="292" rx="20" fill="url(#sea)"/>
<rect x="14" y="14" width="1092" height="264" rx="12" stroke="#394871" fill="url(#lines)"/>
<path fill="#ff926c" d="M41 34v22l17-11zM61 34v22l17-11z"/>
<text x="92" y="54" style="font-size:25px;letter-spacing:3px">REEF RUSH</text>
<text x="1080" y="52" text-anchor="end" style="fill:#97b5de;letter-spacing:2px">GITHUB CONTRIBUTIONS</text>
<rect x="36" y="73" width="1048" height="146" rx="9" fill="#080f24"/>
<rect x="48" y="244" width="11" height="11" rx="2" fill="#51658e"/>
<text x="72" y="256">Empty day</text>
<text x="322" y="256">Contribution day</text>''']
add = svg.append
palette = ['#51658e', '#328fa6', '#35cabb', '#58f4bb', '#deff83']
for i, color in enumerate(palette[1:]):
    add(f'<rect x="{242+i*17}" y="243" width="13" height="13" rx="2" fill="{color}"/>')
add(f'<text x="1076" y="256" text-anchor="end" style="fill:#9cb2d7">{days[0]:%b %Y} / {days[-1]:%b %Y}</text>')
cells = {}
for day in days:
    col, row = divmod((day-days[0]).days + (days[0].weekday()+1)%7, 7)
    cells[col, row] = cal.days[day]
cols = max(c for c, r in cells)+1
step = min(19, 1006/cols)


def position(col, row):
    return (560+(col-(cols-1)/2)*step, 89+row*19)


def frame(t, x, y, sign):
    return f'{t:.4f}%{{transform:translate({x:.2f}px,{y}px) scaleX({sign})}}'


def swim(index, rows, body, fin):
    name = f'fish{index}'
    frames = []
    for j, row in enumerate(rows):
        sign = 1 if (index+j)%2 == 0 else -1
        for i in range(cols):
            col = i if sign==1 else cols-i-1
            x, y = position(col, row)
            t = 3 + 91*(j*(cols+3)+i)/(len(rows)*(cols+3)-4)
            if i == 0:
                frames.append(frame(t-1, x-20*sign, y, sign))
            if i == 0 or i == cols-1:
                frames.append(frame(t, x, y, sign))
            if i == cols-1:
                frames.append(frame(t+1, x+20*sign, y, sign))
            level = cells.get((col, row))
            if level is None:
                continue
            if level:
                add(f'<rect x="{x-7}" y="{y-7}" width="14" height="14" rx="3" fill="{palette[level]}"/>')
            else:
                key = f'e{row}_{col}'
                add(f'<style>@keyframes {key}{{0%,{t-.37:.4f}%{{opacity:1}}{t:.4f}%,98%{{opacity:0}}100%{{opacity:1}}}}</style>')
                add(f'<rect x="{x-5}" y="{y-5}" width="10" height="10" rx="2" fill="{palette[0]}" class="loop" style="animation-name:{key}"/>')
    add(f'<style>@keyframes {name}{{0%,100%{{opacity:0}}1%,96%{{opacity:1}}97%{{opacity:0}}{"".join(frames)}}}</style>')
    return f"""<g class="loop" style="animation-name:{name};transform:translate(42px,{position(0,rows[0])[1]}px)">
    <circle class="bubble" cx="-15" cy="-3" r="2" fill="#83e4ff"/>
    <circle class="bubble" cx="-20" cy="4" r="1.5" style="animation-delay:-.3s" fill="#a7eeee"/>
    <path fill="{fin}" d="M-16-8l9 5v6l-9 5zM-7-5l2-6 7 5z"/>
    <path fill="{body}" d="M-11-4l6-4H5l7 6-8 3 4 4-4 3H-5l-6-4z"/>
    <path fill="{body}" class="jaw" d="M2 3l10 1-5 4H2z"/>
    <path fill="{fin}" d="M-6-7h4V7h-4z"/>
    <circle cx="4" cy="-3" r="2.8" fill="white"/><circle cx="5" cy="-3" r="1.5" fill="#051532"/>
    </g>"""


fish = [swim(0, [0,1,2], '#ff824d','#ffdb75'),
        swim(1, [3,4], '#b28aff','#fbccff'),
        swim(2, [5,6], '#35cff7','#b7fafe')]
svg.extend(fish)
add('</svg>')
Path('assets').mkdir(exist_ok=True)
Path('assets/rush.svg').write_text('\n'.join(svg)+'\n', encoding='utf8')

# Feed the same public calendar to the game, keeping both boards in sync.
subprocess.run(['node', 'tools/render.cjs'],
               input=json.dumps([[c,r,v] for (c,r),v in cells.items()]),
               text=True, check=True)
