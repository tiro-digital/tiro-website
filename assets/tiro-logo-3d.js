// Tiro Digital: 3D hero logo. Five teal chart bars rise, then transform into the Tiro "T" on its tile
// ("from the chart of accounts to the audited outcome"), float and follow the pointer, then rebuild.
// three.js r160 (MIT). Falls back to the static SVG mark when WebGL is unavailable.
// ?t=<seconds> freezes the timeline at that moment (for screenshots).
import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js';

const wrap = document.getElementById('heroVisual');
const canvas = document.getElementById('tiroCanvas');
const params = new URLSearchParams(location.search);
const FROZEN = params.has('t') ? parseFloat(params.get('t')) : null;
const REDUCED = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

function fallback() { wrap.classList.add('no-webgl'); }

let renderer;
try {
  renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: FROZEN !== null });
  if (!renderer.getContext()) throw new Error('no context');
} catch (e) { fallback(); }

if (renderer) start();

function start() {
  renderer.setClearColor(0x000000, 0);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(30, 1, 1, 500);
  camera.position.set(0, 0, 104);

  // ---------- light ----------
  scene.add(new THREE.HemisphereLight(0xdff7ef, 0x0b2440, 0.9));
  const key = new THREE.DirectionalLight(0xffffff, 2.2); key.position.set(-30, 40, 60); scene.add(key);
  const rim = new THREE.PointLight(0x1bbf9e, 900, 200, 2); rim.position.set(40, -10, 30); scene.add(rim);
  const sweep = new THREE.PointLight(0xffffff, 280, 160, 2); scene.add(sweep);

  // ---------- geometry ----------
  function rr(w, h, r) {
    const s = new THREE.Shape(), x = -w / 2, y = -h / 2;
    s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r);
    s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
    s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r);
    s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y);
    return s;
  }
  function slab(w, h, r, d, bevel = 0.35) {
    const g = new THREE.ExtrudeGeometry(rr(w, h, r), { depth: d, bevelEnabled: true, bevelThickness: bevel, bevelSize: bevel * 0.85, bevelSegments: 5, curveSegments: 14 });
    g.translate(0, 0, -d / 2);
    return g;
  }

  // tile gradient (the mark's #1BBF9E -> #0E7A64 diagonal)
  const gc = document.createElement('canvas'); gc.width = gc.height = 256;
  const gx = gc.getContext('2d'), gr = gx.createLinearGradient(0, 0, 256, 256);
  gr.addColorStop(0, '#1BBF9E'); gr.addColorStop(1, '#0E7A64');
  gx.fillStyle = gr; gx.fillRect(0, 0, 256, 256);
  const tex = new THREE.CanvasTexture(gc);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.repeat.set(1 / 34, 1 / 34); tex.offset.set(0.5, 0.5);

  const TEAL = new THREE.Color(0x17a589), WHITE = new THREE.Color(0xffffff), NAVY = new THREE.Color(0x0b2440);
  const logo = new THREE.Group(); scene.add(logo);

  const tile = new THREE.Mesh(slab(32, 32, 7, 3.2, 0.6),
    new THREE.MeshPhysicalMaterial({ map: tex, roughness: 0.32, metalness: 0.08, clearcoat: 0.7, clearcoatRoughness: 0.22 }));
  logo.add(tile);

  // pieces of the mark (positions from the SVG, centred, y up). start = the bar it begins as.
  const Z = 3.1, BOTTOM = -12.5;
  const defs = [
    { w: 3, h: 7, r: 1.1, to: [-5.5, -2.5], col: NAVY, bar: { x: -12, h: 6 } },        // left navy bar
    { w: 3.4, h: 14, r: 1.3, to: [0, 1], col: WHITE, bar: { x: -6, h: 11 } },          // stem
    { w: 3, h: 9.5, r: 1.1, to: [5.5, -1.25], col: NAVY, bar: { x: 0, h: 8.5 } },      // right navy bar
    { w: 19, h: 3.4, r: 1.3, to: [0, 6.3], col: WHITE, bar: { x: 6, h: 14 }, rotated: true }, // crossbar
  ];
  const pieces = defs.map((d) => {
    const m = new THREE.Mesh(slab(d.w, d.h, d.r, 2.2, 0.3),
      new THREE.MeshPhysicalMaterial({ color: TEAL.clone(), roughness: 0.28, metalness: 0.05, clearcoat: 0.9, clearcoatRoughness: 0.15 }));
    logo.add(m); return { ...d, m };
  });
  // fifth bar: becomes the tile
  const bar5 = new THREE.Mesh(slab(3.4, 18, 1.3, 2.2, 0.3),
    new THREE.MeshPhysicalMaterial({ color: TEAL.clone(), roughness: 0.28, clearcoat: 0.9, clearcoatRoughness: 0.15 }));
  logo.add(bar5);

  // ---------- timeline ----------
  const LOOP = 14;
  const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
  const seg = (t, a, b) => clamp((t - a) / (b - a), 0, 1);
  const lerp = (a, b, k) => a + (b - a) * k;
  const io = (k) => (k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2);
  const back = (k) => { const s = 1.5; return 1 + (s + 1) * Math.pow(k - 1, 3) + s * Math.pow(k - 1, 2); };

  function pose(t) {
    // rise (0-1), transform (1.3-3), hold (3-11.5), un-transform (11.5-13), sink (13-13.8)
    const rise = back(seg(t, 0.05, 0.95)) * (1 - io(seg(t, 13.0, 13.8)));
    const wasAssembling = t < 7;
    pieces.forEach((p, i) => {
      const k = wasAssembling ? io(seg(t, 1.3 + i * 0.09, 2.7 + i * 0.09)) : 1 - io(seg(t, 11.5 + i * 0.08, 12.9 + i * 0.08));
      const growI = clamp(rise * 1.0 - 0 * i, 0, 2);
      const g = clamp(back(seg(t, 0.05 + i * 0.07, 0.85 + i * 0.07)) * (1 - io(seg(t, 13.0, 13.8))), 0, 1.2);
      const barLen = p.bar.h * Math.max(g, 0.001);
      // start transform (as a vertical bar standing on BOTTOM)
      const sx0 = p.rotated ? barLen / p.w : 3.4 / p.w, sy0 = p.rotated ? 3.4 / p.h : barLen / p.h;
      const x0 = p.bar.x, y0 = BOTTOM + barLen / 2, rz0 = p.rotated ? Math.PI / 2 : 0;
      // flourish: arc toward the viewer and a full spin
      const arc = Math.sin(Math.PI * k);
      p.m.position.set(lerp(x0, p.to[0], k), lerp(y0, p.to[1], k), Z + arc * 14);
      p.m.rotation.set(arc * 0.6, (wasAssembling ? 1 : -1) * k * Math.PI * 2 * (i % 2 ? 1 : -1), lerp(rz0, 0, k));
      p.m.scale.set(lerp(sx0, 1, k), lerp(sy0, 1, k), 1);
      p.m.material.color.lerpColors(TEAL, p.col, k);
      p.m.visible = g > 0.01 || k > 0;
      void growI;
    });
    // bar 5 -> tile
    const g5 = clamp(back(seg(t, 0.33, 1.13)) * (1 - io(seg(t, 13.0, 13.8))), 0, 1.2);
    const k5 = wasAssembling ? io(seg(t, 1.3, 2.1)) : 1 - io(seg(t, 12.3, 13.0));
    const len5 = 18 * Math.max(g5, 0.001);
    bar5.position.set(lerp(12, 0, k5), lerp(BOTTOM + len5 / 2, 0, k5), lerp(Z, -2, k5));
    bar5.scale.set(1 - k5, (len5 / 18) * (1 - k5) + 0.0001, 1);
    bar5.visible = g5 > 0.01 && k5 < 0.999;
    const u = wasAssembling ? back(seg(t, 1.85, 3.0)) : 1 - io(seg(t, 11.8, 12.8));
    tile.visible = u > 0.002;
    tile.rotation.set(-Math.PI / 2 * (1 - clamp(u, 0, 1.1)), 0, 0);
    const ts = 0.35 + 0.65 * u; tile.scale.set(ts, ts, ts);
    // float while assembled
    const hold = seg(t, 3.0, 4.6) * (1 - seg(t, 10.4, 11.5));
    const h = t - 3;
    logo.rotation.y = hold * Math.sin(h * 0.55) * 0.5;
    logo.rotation.x = hold * Math.sin(h * 0.37) * 0.14;
    logo.position.y = hold * Math.sin(h * 0.9) * 0.8;
    sweep.position.set(Math.sin(t * 0.7) * 45, 18, 38);
    wrap.classList.toggle('assembled', t > 3.1 && t < 11.4);
  }

  // ---------- pointer tilt ----------
  let tx = 0, ty = 0, cx = 0, cy = 0;
  const hero = wrap.closest('section') || wrap;
  hero.addEventListener('pointermove', (e) => {
    const r = hero.getBoundingClientRect();
    tx = ((e.clientX - r.left) / r.width - 0.5) * 0.6;
    ty = ((e.clientY - r.top) / r.height - 0.5) * 0.35;
  });
  hero.addEventListener('pointerleave', () => { tx = ty = 0; });

  // ---------- size ----------
  function resize() {
    const w = wrap.clientWidth, h = wrap.clientHeight;
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.setSize(w, h, false);
    camera.aspect = w / h; camera.updateProjectionMatrix();
  }
  new ResizeObserver(resize).observe(wrap); resize();

  // ---------- run ----------
  if (FROZEN !== null || REDUCED) {
    pose(FROZEN !== null ? FROZEN % LOOP : 6);
    renderer.render(scene, camera);
    window.TIRO_READY = true;
    return;
  }
  let visible = true;
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; }).observe(wrap);
  const t0 = performance.now();
  function frame(now) {
    requestAnimationFrame(frame);
    if (!visible || document.hidden) return;
    const t = ((now - t0) / 1000) % LOOP;
    pose(t);
    cx += (tx - cx) * 0.06; cy += (ty - cy) * 0.06;
    logo.rotation.y += cx; logo.rotation.x += cy;
    renderer.render(scene, camera);
  }
  requestAnimationFrame(frame);
  window.TIRO_READY = true;
}
