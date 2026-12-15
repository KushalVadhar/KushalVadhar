"""Draw the profile masthead using a pixel alphabet and a seeded skyline."""
from pathlib import Path
from random import Random

rng = Random(711)
parts = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="328" viewBox="0 0 1120 328">
<title>Kushal Vadhar | Flutter developer</title>
<defs>
<linearGradient id="sky" x2="0" y2="1"><stop stop-color="#14112e"/><stop offset=".35" stop-color="#483078"/><stop offset=".62" stop-color="#b44885"/><stop offset=".85" stop-color="#ff8162"/><stop offset="1" stop-color="#ffbe72"/></linearGradient>
<linearGradient id="shade"><stop stop-color="#080f27"/><stop offset=".45" stop-color="#0d112f" stop-opacity=".94"/><stop offset=".72" stop-color="#201039" stop-opacity="0"/></linearGradient>
<linearGradient id="sun" x2="0" y2="1"><stop stop-color="#ffef9a"/><stop offset=".5" stop-color="#ff9661"/><stop offset="1" stop-color="#fe447e"/></linearGradient>
<radialGradient id="haze"><stop stop-color="#ff7091" stop-opacity=".8"/><stop offset="1" stop-color="#ff6d92" stop-opacity="0"/></radialGradient>
<clipPath id="edge"><rect width="1120" height="328" rx="20"/></clipPath>
<clipPath id="disc"><circle r="114" cx="856" cy="164"/></clipPath>
<style>
@keyframes pulse{50%{opacity:.18}}
@keyframes streak{0%,60%{opacity:0;transform:translate(0,0)}62%{opacity:1}74%,100%{opacity:0;transform:translate(-170px,76px)}}
@keyframes blink{0%,94%,100%{transform:scaleY(1)}96%{transform:scaleY(.08)}}
@keyframes wave{50%{transform:translateY(4px)}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
</style></defs>
<g clip-path="url(#edge)">
<rect width="1120" height="328" fill="url(#sky)"/>
<circle r="254" cx="856" cy="164" fill="url(#haze)"/>
''']
add = parts.append


def box(x,y,w,h,c,attrs=''):
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {attrs}/>')


for i in range(100):
    x,y = rng.randrange(1100),rng.randrange(187)
    size = rng.choice([1,2,2,3])
    box(x,y,size,size,'#ffe2cc',f'style="animation:pulse {rng.randrange(2,7)}s -{i}s infinite"')
    if i%8==0:
        box(x-3,y,8,2,'#ffe4af')
        box(x,y-3,2,8,'#ffe4af')
add('<path d="M780 12l-94 44 15-10z" fill="#ffccae" style="animation:streak 8s infinite"/>')
add('<g clip-path="url(#disc)">')
add('<path fill="url(#sun)" d="M740 49h232v90H740zM740 141h232v14H740zM740 158h232v13H740zM740 175h232v11H740zM740 192h232v10H740zM740 209h232v9H740zM740 227h232v7H740zM740 246h232v5H740zM740 265h232v4H740z"/>')
add('</g>')
for k in range(14):
    x,y = rng.randrange(530,1130),rng.randrange(110,211)
    box(x,y,rng.randrange(35,150),rng.randrange(2,6),'#ffb387','opacity=".42"')
for layer,c in enumerate(['#6a376d','#372454','#191937']):
    x=350
    while x<1120:
        w=rng.randrange(14,49)
        y=rng.randrange(165,245)+layer*28
        if x>997 or 580<x<688:
            y-=rng.randrange(24,90)
        box(x,y,w,330-y,c)
        box(x+4,y-6,w//2,8,c)
        if rng.random()<.48:
            box(x+5,y-27,2,28,c)
            box(x+5,y-29,3,3,'#ff9496','style="animation:pulse 2s infinite"')
        for a in range(x+4,x+w-4,8):
            for b in range(y+6,320,10):
                if rng.random()<.34:
                    box(a,b,4,5,rng.choice(['#f68e86','#9075e9','#f4b479','#5262a9']))
        x+=w+2
box(0,0,1120,328,'url(#shade)')
box(724,288,410,40,'#0b0d25')
box(724,288,410,4,'#ff8da6')
box(724,296,410,3,'#513567')
# Cat on the rooftop.
add('''<g transform="translate(845 166) scale(4)">
<path fill="#100f29" stroke="#ff9d95" stroke-width=".5" d="M1 1h2l5 5h6l5-5h2v14l-4 4 3 6v6H2v-6l3-6-4-4z"/>
<path fill="#ff898c" d="M3 4l3 3H3zM19 4v3h-3z"/>
<path stroke="#100f29" fill="none" stroke-width="3" d="M17 29h9q5 0 5-5t4-5"/>
<g transform="translate(0 12)"><path fill="#66f5df" style="animation:blink 6s infinite" d="M5-1h4v2H5zM13-1h4v2h-4z"/></g>
<path fill="#fa568b" d="M4 18h14v2H4z"/>
<path fill="#ff94a0" d="M6 19H-1v-1h-6v-2h-6v2h-4v-3h9v1h5v1h9z"/>
<path fill="#383056" d="M6 23h1v6H6zM15 23h1v6h-1z"/>
</g>''')
alphabet={'K':'1112151c151211','U':'1111111111110e','S':'0f10100e01011e','H':'1111111f111111','A':'0e11111f111111','L':'1010101010101f','V':'11111111110a04','D':'1e11111111111e','R':'1e11111e141211'}
for line,y,c in [('KUSHAL',75,'#f6f5ff'),('VADHAR',162,'#77f4da')]:
    path=[]
    for index,letter in enumerate(line):
        for row,bits in enumerate(bytes.fromhex(alphabet[letter])):
            for col in range(5):
                if bits & (16>>col):
                    path.append(f'M{index*63+col*11} {row*10}h11v10h-11z')
    d=''.join(path)
    add(f'<g transform="translate(52 {y})"><path d="{d}" transform="translate(4 5)" fill="#6540b2"/><path d="{d}" fill="{c}"/></g>')
add('''<g font-family="monospace" font-weight="bold">
<text x="54" y="48" font-size="16" letter-spacing="3" fill="#ffad88">K V  /  DEVELOPER PROFILE</text>
<text x="52" y="279" font-size="22" fill="#eeeaff">Flutter developer</text><rect x="290" y="263" width="12" height="19" fill="#7efbe0" style="animation:pulse 1.4s steps(2) infinite"/>
</g></g></svg>''')
Path('assets/banner.svg').write_text('\n'.join(parts)+'\n',encoding='utf8')
