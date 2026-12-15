// Fixed time step shared by the playable game and the profile replay.
const W = 1120, H = 416, floor = 348, half = 65, radius = 7;
const colors = ['#504978', '#268ea7', '#2ec9cc', '#56edb8', '#c9ff80'];
function makeBoard(calendar) {
  return calendar.map(([col, row, level]) => ({
    x: 40 + col * 20, y: 81 + row * 20, level, broken: false
  }));
}
function reset() {
  return { x: 560, y: floor-radius, vx: 2.7, vy: -3.1, paddle: 560, score: 0, lives: 3 };
}
function step(s, board, target) {
  s.paddle = Math.max(half+16,Math.min(W-half-16,
    s.paddle + Math.max(-6, Math.min(6, target-s.paddle))));
  s.x += s.vx;
  s.y += s.vy;
  if (s.x < 22 || s.x > W-22) {
    s.x = Math.max(22, Math.min(W-22, s.x));
    s.vx *= -1;
  }
  if (s.y < 71) { s.y = 71; s.vy = Math.abs(s.vy); }
  if (s.vy > 0 && s.y >= floor-radius && s.y < floor &&
      Math.abs(s.x-s.paddle) <= half+radius) {
    s.y = floor-radius;
    s.vx = Math.max(-3.55, Math.min(3.55, s.vx*.84+(s.x-s.paddle)*.047));
    if (Math.abs(s.vx)<1.2) s.vx = s.vx < 0 ? -1.2 : 1.2;
    s.vy = -Math.sqrt(17-s.vx*s.vx);
  }
  if (s.y > floor+26) {
    const {lives, score} = s;
    Object.assign(s,reset(),{lives:lives-1,score});
  }
  if (s.y>236) return;
  for (const brick of board) {
    if (brick.broken) continue;
    const dx = s.x-brick.x, dy = s.y-brick.y;
    if (Math.abs(dx)>=15 || Math.abs(dy)>=15) continue;
    if (Math.abs(dx)>Math.abs(dy)) {
      s.vx = Math.sign(dx)*Math.abs(s.vx);
      s.x = brick.x+Math.sign(dx)*15;
    } else {
      s.vy = Math.sign(dy)*Math.abs(s.vy);
      s.y = brick.y+Math.sign(dy)*15;
    }
    if (!brick.level) { brick.broken=true; s.score+=10; }
    return brick;
  }
}
if (typeof module !== 'undefined') module.exports={makeBoard, reset, step, colors};
