"""Render the public contribution calendar as a self-contained pixel reef."""
import os
import random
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

rng = random.Random(47)
svg = ['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 430" width="1100" height="430" role="img" aria-labelledby="title desc">
<title id="title">Kushal Vadhar | Contribution Reef</title>
<desc id="desc">Pixel fish swim over the last year of GitHub activity. Brighter tiles mean more contributions. Look for a starfish, a pearl and a treasure chest.</desc>
<defs>
 <linearGradient id="sea" x2="0" y2="1">
 <stop stop-color="#075777"/><stop offset=".45" stop-color="#093550"/><stop offset="1" stop-color="#070e29"/>
 </linearGradient>
 <linearGradient id="ray" x2="0" y2="1"><stop stop-color="#67fce9" stop-opacity=".19"/><stop offset="1" stop-color="#63cfff" stop-opacity="0"/></linearGradient>
 <clipPath id="mask"><rect width="1100" height="430" rx="24"/></clipPath>
</defs>
<style>text{font-family:monospace;font-weight:bold;fill:#e5fbff}.tiny{font-size:14px;letter-spacing:2px;fill:#87ecdb}.drift{animation:bob 4s ease-in-out infinite alternate}@keyframes bob{to{transform:translateY(-9px)}}@media(prefers-reduced-motion:reduce){*{animation:none!important}}</style>
<g clip-path="url(#mask)">
<rect width="1100" height="430" fill="url(#sea)"/>
<path fill="url(#ray)" d="M60 0h120L0 340H-100zM218 0h50L100 370H20zM880 0h120L720 370H500zM1040 0h42L920 290H824z"/>''']
add = svg.append


def box(x, y, w, h, color, radius=0):
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{color}"/>')


def sprite(rows, x, y, unit, palette):
    for j, row in enumerate(rows):
        for k, pixel in enumerate(row):
            if pixel in palette:
                box(x+k*unit, y+j*unit, unit, unit, palette[pixel])


for _ in range(95):
    box(rng.randrange(1100), rng.randrange(420), 2, 2, '#4aa1bc')
add('<text x="48" y="52" class="tiny">PLAYER 01   /   FLUTTER DEVELOPER</text>')
add('<text x="44" y="111" style="font: bold 58px sans-serif;letter-spacing:-2px">Kushal Vadhar</text>')
add('<text x="48" y="163" class="tiny">CONTRIBUTION REEF</text>')
add(f'<text x="1050" y="163" text-anchor="end" class="tiny">{days[0]:%b %Y}  /  {days[-1]:%b %Y}</text>')
colors = ['#1a4863', '#1a818c', '#20b5ac', '#54e3bb', '#d3ff86']
for day in days:
    i = (day-days[0]).days + (days[0].weekday()+1)%7
    x, y = 48+19*(i//7), 180+19*(i%7)
    box(x, y, 15, 15, colors[cal.days[day]], 3)
add('<text x="48" y="342" class="tiny">LESS</text>')
for i, color in enumerate(colors):
    box(102+i*19, 330, 14, 14, color, 3)
add('<text x="206" y="342" class="tiny">MORE</text>')
for x in (35, 535, 760, 1044):
    for i in range(4):
        add(f'<g transform="translate({x+i%2*11} {365-i*24})"><circle class="drift" style="animation-delay:-{i}s" r="{i+2}" fill="none" stroke="#81e6ec" stroke-width="1.6"/></g>')
for i in range(110):
    y = rng.randrange(389,413)
    box(10*i,y,10,430-y,'#153456')
    box(10*i,y,10,5,'#20607c')
for x in [0,82,204,405,685,763,1010,1070]:
    for j in range(3):
        for k in range(rng.randrange(4,10)):
            box(x+j*9+int(4*((k//2+j)%2)),402-k*6,7,7,['#108577','#38cfab','#1d938e'][j])
coral = ['....r....','..p.r...p','r.r.r.r.r','rrrrr.rrr','..r.r.r..','..rrrrr..','....r....','...rrr...']
for x in (130,610,970):
    sprite(coral,x,358,6,{'p':'#ffc1ae','r':'#ff7582'})
sprite(['....y....','...yyy...','yyyyyyyyy','.yyyyyyy.','..yyyyy..','..yy.yy..','.yy...yy.'],278,372,5,{'y':'#ffbd58'})
sprite(['..www..','.wwwww.','.wwwww.','p.ww..p','ppppppp','.vvvvv.'],468,366,6,{'w':'#eafaff','p':'#f49dff','v':'#b279ed'})
sprite(['.yyyyyyyyy.','yobbbbbbboy','yobbbbbbboy','yyyyyyyyyyy','bobbyyybbob','bobbybybbob','bobbbbbbbob','yyyyyyyyyyy'],868,352,7,{'o':'#ff9148','b':'#884133','y':'#ffcf62'})
fish = ['......aa......','....aaaaaa...a','..bbbaabbba.aa','.baawbaabbaaaa','aaaakbaabbaaaa','..bbbaabbba.aa','....aaaaaa...a','......aa......']
for idx,(x,y,u,dist,a,b) in enumerate([
        (790,45,8,210,'#ff894d','#ffdf94'),(946,83,5,135,'#6affda','#1cbaa7'),
        (636,87,4,104,'#ce9cff','#8765e4'), (374,218,4,295,'#ffd461','#fa8f46'),
        (724,290,4,215,'#66dfff','#4787ec')]):
    name = f'swim{idx}'
    add(f'<style>@keyframes {name}{{0%,100%{{transform:translate(0,0) scaleX(1)}}48%{{transform:translate(-{dist}px,8px) scaleX(1)}}50%{{transform:translate(-{dist}px,8px) scaleX(-1)}}98%{{transform:translate(0,0) scaleX(-1)}}}}</style>')
    add(f'<g transform="translate({x} {y})"><g style="animation:{name} {15+idx*4}s ease-in-out infinite"><g class="drift">')
    sprite(fish,-7*u,0,u,{'a':a,'b':b,'w':'#fff','k':'#001735'})
    add('</g></g></g>')
add('</g></svg>')
Path('assets').mkdir(exist_ok=True)
Path('assets/reef.svg').write_text('\n'.join(svg)+'\n', encoding='utf8')
