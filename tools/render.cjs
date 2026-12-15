// Run from the repository root. The calendar is supplied by tools/reef.py.
const fs = require('node:fs');
const engine = fs.readFileSync('tools/physics.js','utf8');
const calendar = JSON.parse(fs.readFileSync(0,'utf8'));
const {makeBoard,reset,step,colors} = require('./physics.js');
const board = makeBoard(calendar), s = reset();
const frames = 3600, seconds=30, output = [];
const add = v=>output.push(v);
const pct = t => (100*t/frames).toFixed(4)+'%';
const ball = [], paddle = [], scores = [[0,0]];
for (let i=0;i<frames;i++) {
  const hit = step(s, board, s.x+18*Math.sin(i*.014));
  if (s.lives !== 3) throw Error('Missed paddle');
  if (hit && hit.broken) {
    hit.time=i;
    scores.push([i,s.score]);
  }
  if (i%8===0 || hit || s.y===341) {
    ball.push(pct(i)+'{transform:translate('+s.x.toFixed(1)+'px,'+s.y.toFixed(1)+'px)}');
    paddle.push(pct(i)+'{transform:translateX('+s.paddle.toFixed(1)+'px)}');
  }
}
const count = board.filter(b=>b.level).length;
add(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 416" width="1120" height="416">
<title>Night Shift | An animated brick game based on Kushal's GitHub contributions</title>
<defs>
<linearGradient id="sky" x2="0" y2="1"><stop stop-color="#161836"/><stop offset="1" stop-color="#2a1c4b"/></linearGradient>
<linearGradient id="bat"><stop stop-color="#fa74af"/><stop offset=".5" stop-color="#ffe697"/><stop offset="1" stop-color="#ef7094"/></linearGradient>
<clipPath id="score"><rect x="897" y="14" width="110" height="35"/></clipPath>
</defs>
<style>
text{font:bold 17px monospace;fill:#d0d6ff}
.loop{animation-duration:${seconds}s;animation-iteration-count:infinite;animation-timing-function:linear}
@keyframes ball{${ball.join('')}}
@keyframes paddle{${paddle.join('')}}
@keyframes score{${scores.map(([t],i)=>pct(t)+'{transform:translateY(-'+i*40+'px)}').join('')}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}.trail{display:none}}
</style>
<rect width="1120" height="416" rx="20" fill="#0d1026"/>
<path fill="#79fcdc" d="M30 17h8l5 8h14l5-8h8v28H30z"/>
<path fill="#12172d" d="M38 30h6v7h-6zM56 30h6v7h-6z"/>
<text x="86" y="41" style="font-size:25px;letter-spacing:3px;fill:#fff4db">NIGHT SHIFT</text>
<text x="1080" y="40" text-anchor="end" style="fill:#ff84a2;font-size:24px">♥♥♥</text>
<text x="890" y="39" text-anchor="end">SCORE</text>
<g clip-path="url(#score)"><g class="loop" style="animation-name:score;animation-timing-function:steps(1)">`)
scores.forEach(([,value],i)=>add(`<text x="903" y="${39+i*40}" style="fill:#ffdc99;font-size:22px">${String(value).padStart(6,'0')}</text>`));
add('</g></g><rect x="14" y="60" width="1092" height="311" rx="12" fill="url(#sky)" stroke="#413465"/>');
for(let i=0;i<85;i++)add(`<circle cx="${25+i*451%1070}" cy="${80+i*91%272}" r="${i%4===0?1.6:.8}" fill="#b293e4" opacity=".45"/>`);
for(let i=0;i<30;i++)add(`<path d="M${20+i*37} 369L${350+i*14} 260" stroke="#433060" opacity=".55"/>`);
for(const y of [260,265,274,288,307,333,363])add(`<path d="M20 ${y}h1080" stroke="#433060"/>`);
board.forEach(({x,y,level,time},i)=>{
  if(time!==undefined) {
    add(`<style>@keyframes b${i}{0%,${pct(time-1)}{opacity:1;transform:scale(1);fill:#504978}${pct(time)}{opacity:1;transform:scale(1.32);fill:#ffcc99}${pct(Math.min(frames-1,time+22))},100%{opacity:0;transform:scale(0);fill:#ffcc99}}</style>`);
  }
  const animated = time===undefined?'':`class="loop" style="animation-name:b${i}"`;
  add(`<g transform="translate(${x} ${y})"><rect ${animated} width="16" height="16" x="-8" y="-8" rx="3" fill="${colors[level]}"/>${level?'<path stroke="#ccfff5" d="M-4-5h7" opacity=".8"/>':''}</g>`);
});
add(`<g class="loop" style="transform:translateX(560px);animation-name:paddle"><rect x="-65" y="348" width="130" height="13" rx="6" fill="url(#bat)"/><path stroke="#fff6cd" stroke-width="2" d="M-51 350H51"/></g>`);
for(let i=5;i>=0;i--)add(`<circle class="loop ${i?'trail':''}" style="transform:translate(560px,341px);animation-name:ball;animation-delay:${i*.018}s" r="${7-i*.8}" fill="${i?'#fc809d':'#fffbd3'}" opacity="${1-i*.15}"/>`);
add(`<rect x="30" y="388" width="13" height="13" rx="3" fill="#7664a7"/><text x="56" y="401">Empty day</text>
<rect x="210" y="388" width="13" height="13" rx="3" fill="#56edb8"/><text x="235" y="401">Contribution day</text>
<text x="1085" y="401" text-anchor="end" style="fill:#77f4da">${count} ACTIVE DAYS / ${calendar.length} DAYS</text></svg>`);
fs.writeFileSync('assets/night-shift.svg',output.join('\n'));
const html = fs.readFileSync('tools/game.html','utf8').replace('/*ENGINE*/',engine).replace('/*CALENDAR*/',JSON.stringify(calendar));
fs.writeFileSync('night-shift.html',html);
console.log({count, hits:scores.length-1});
