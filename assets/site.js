// The page works without this file: it only adds the phoenix rising from its ashes, the embers and the videos that play in view.
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const EMBERS = ['#ff6600', '#ff1a12', '#ffb52e', '#800018'];
const onScreen = (el, f) => new IntersectionObserver(l => f(l[l.length - 1].isIntersecting), { threshold: .15 }).observe(el);

// Runs draw(seconds, canvas context, width, height) while the element is on screen
function animate(canvas, draw) {
  const g = canvas.getContext('2d'); let on = false, last = 0;
  const frame = now => {
    if (!on) return;
    const w = canvas.clientWidth, h = canvas.clientHeight, d = Math.min(2, devicePixelRatio || 1);
    if (canvas.width !== Math.round(w * d) || canvas.height !== Math.round(h * d)) { canvas.width = Math.round(w * d); canvas.height = Math.round(h * d); }
    g.setTransform(d, 0, 0, d, 0, 0); g.clearRect(0, 0, w, h);
    draw(Math.min(.05, (now - last) / 1000), g, w, h); last = now; requestAnimationFrame(frame);
  };
  onScreen(canvas, v => { if (v && !on) { on = true; last = performance.now(); requestAnimationFrame(frame); } else if (!v) on = false; });
}

function phoenix(box) {
  const pic = box.querySelector('img'), img = Object.assign(document.createElement('canvas'), { width: 800, height: 772 }), canvas = box.querySelector('canvas'), N = 30, embers = [];
  img.getContext('2d').drawImage(pic, 0, 0, img.width, img.height);  // a fixed size, whichever file the browser chose
  let t = 0, tiles = [];
  const reset = () => {
    t = 0; tiles = [];
    for (let y = 0; y < N; y++) for (let x = 0; x < N; x++)
      tiles.push({ x, y, wait: (1 - y / N) * .9 + Math.random() * .35, dx: (Math.random() - .5) * .7, dy: .35 + Math.random() * .5 });
  };
  reset();
  animate(canvas, (dt, g, w, h) => {
    t += dt; g.imageSmoothingEnabled = true;
    const m = w * .1, iw = w - 2 * m, ih = iw * img.height / img.width, top = h - ih - m * .5;
    const bob = t > 2.2 ? Math.round(Math.sin((t - 2.2) * 1.8) * 2) * 3 : 0;   // moves in steps, like a sprite
    if (t > 2) g.drawImage(img, m, top + bob, iw, ih);
    else {
      const sw = img.width / N, sh = img.height / N, tw = iw / N, th = ih / N;
      for (const q of tiles) {
        const k = Math.min(1, Math.max(0, (t - q.wait) / .65)); if (!k) continue;
        const e = (1 - k) ** 3;
        g.drawImage(img, q.x * sw, q.y * sh, sw, sh, m + q.x * tw + q.dx * iw * e, Math.min(h - th, top + q.y * th + q.dy * ih * e), tw + .6, th + .6);
      }
    }
    if (embers.length < 34 && Math.random() < dt * 16) embers.push({ x: m + Math.random() * iw, y: h * (.45 + Math.random() * .5), v: 25 + Math.random() * 55, s: [4, 6, 8][Math.random() * 3 | 0], c: EMBERS[Math.random() * 4 | 0], life: 1, p: Math.random() * 6 });
    for (let i = embers.length; i--;) {
      const q = embers[i]; q.y -= q.v * dt; q.life -= dt * .4; if (q.life <= 0) { embers.splice(i, 1); continue; }
      const s = Math.ceil(q.s * q.life / 2) * 2; g.fillStyle = q.c; g.fillRect(Math.round((q.x + Math.sin(q.p + t * 2) * 8) / 2) * 2, Math.round(q.y / 2) * 2, s, s);
    }
  });
  box.classList.add('live'); box.addEventListener('click', () => { if (t > 2.2) reset(); });
}

// Sparks torn from the burning ball of the cover art; data-x and data-y give its place, in hundredths, for the wide and the square picture
function sparks(canvas) {
  const wide = matchMedia('(min-width: 761px)'), l = [];
  animate(canvas, (dt, g, w, h) => {
    const [x, y, r] = (wide.matches ? canvas.dataset.wide : canvas.dataset.square).split(' ').map(v => v / 100 * w), u = r / 5;
    if (l.length < 70) { const a = Math.random() * 6.3; l.push({ x: x + Math.cos(a) * r, y: y + Math.sin(a) * r, vx: -r * (1 + Math.random() * 4), vy: r * (Math.random() * 1.1 - .35), s: u * (.6 + Math.random() * .9), life: Math.random() * .5 + .5, c: ['#ffd23f', '#ff8a24', '#fff3a8'][Math.random() * 3 | 0] }); }
    for (let i = l.length; i--;) {
      const q = l[i]; q.x += q.vx * dt; q.y += q.vy * dt; q.life -= dt * .6; if (q.life <= 0) { l.splice(i, 1); continue; }
      g.globalAlpha = Math.min(1, q.life * 2); g.fillStyle = q.c; g.fillRect(q.x, q.y, q.s, q.s);
    }
    g.globalAlpha = 1;
  });
}

if (!calm) {
  document.querySelectorAll('.phoenix').forEach(b => { const i = b.querySelector('img'); i.decode().then(() => phoenix(b), () => {}); });
  document.querySelectorAll('.sparks').forEach(sparks);
}
// Videos play while on screen; a tap pauses or resumes them
for (const v of document.querySelectorAll('video')) {
  let paused = calm; const play = () => v.play().catch(() => {});
  onScreen(v, seen => { if (seen && !paused) play(); else v.pause(); });
  const toggle = () => { paused = !v.paused; if (paused) v.pause(); else play(); };
  v.addEventListener('click', toggle);
  v.addEventListener('keydown', e => { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); toggle(); } });
}
