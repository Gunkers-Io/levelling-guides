// The Raid ghost class figures (figures.js), one per page: your class, turning slowly, drag to spin, click to swing or cast.
import * as THREE from 'three';
import { hero, PAL } from './figures.js';
const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
export function mount(cls) {
  const canvas = document.createElement('canvas'); canvas.className = 'h3d'; canvas.setAttribute('role', 'img'); canvas.setAttribute('aria-label', cls + ' in raid armour. Drag to turn.');
  let r; try { r = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'low-power' }); } catch (e) { return null; }
  r.setClearColor(0, 0); r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.15;
  const sc = new THREE.Scene(), cam = new THREE.PerspectiveCamera(30, 1, .1, 60), H = hero(cls, PAL[cls].g, false, { scale: 1, rim: .8 }); sc.add(H.g);
  // a soft pool of light in the class colour
  const pool = new THREE.Mesh(new THREE.CircleGeometry(2.3, 48), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { c: { value: new THREE.Color(PAL[cls].g) } }, vertexShader: 'varying vec2 q;void main(){q=uv-.5;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'varying vec2 q;uniform vec3 c;void main(){float d=length(q)*2.;gl_FragColor=vec4(c*.55,(1.-smoothstep(0.,1.,d))*.5);}' })); pool.rotation.x = -Math.PI / 2; pool.position.y = .02; sc.add(pool);
  let a = cls === 'Paladin' ? .34 : -.35, drag = null, cast = 0, last = 0, t = 0, host = null, raf = 0, w = 0, h = 0, seen = true, moved = 0;
  const size = () => { const b = canvas.getBoundingClientRect(), W = Math.round(b.width), Q = Math.round(b.height); if (!W || !Q || (W === w && Q === h)) return W && Q; w = W; h = Q; r.setPixelRatio(Math.min(devicePixelRatio || 1, 1.75)); r.setSize(w, h, false); cam.aspect = w / h; const need = 6.1, half = Math.tan(cam.fov * Math.PI / 360), d = Math.max(need / 2 / half, 4.5 / 2 / half / cam.aspect); cam.position.set(0, 2.9, d); cam.lookAt(0, 2.55, 0); cam.updateProjectionMatrix(); return true; };
  const draw = dt => { if (!size()) return; H.g.rotation.y = a; H.step(dt, t, cast > 0); r.render(sc, cam); };
  const tick = now => { raf = 0; if (!host || document.hidden || !seen || !canvas.isConnected) return; const dt = Math.min(.05, (now - last) / 1000 || .016); last = now; t += dt; cast = Math.max(0, cast - dt); if (!drag) a += Math.sin(t * .35) * .1 * dt; draw(dt); raf = requestAnimationFrame(tick); };
  const wake = () => { if (still) { for (let i = 0; i < 40; i++) { t += .03; H.step(.03, t, false); } draw(.03); return; } if (!raf) { last = performance.now(); raf = requestAnimationFrame(tick); } };
  canvas.addEventListener('pointerdown', e => { drag = e.clientX; moved = 0; canvas.setPointerCapture(e.pointerId); });
  canvas.addEventListener('pointermove', e => { if (drag == null) return; a += (e.clientX - drag) * .011; moved += Math.abs(e.clientX - drag); drag = e.clientX; if (still) draw(.016); });
  canvas.addEventListener('pointerup', () => { if (moved < 6) cast = 1.6; drag = null; }); canvas.addEventListener('pointercancel', () => { drag = null; });
  document.addEventListener('visibilitychange', wake); new IntersectionObserver(L => { seen = L[0].isIntersecting; if (seen) wake(); }).observe(canvas); new ResizeObserver(() => { if (still) draw(.016); }).observe(canvas);
  return { to(el) { if (host === el) { wake(); return; } host = el; el.appendChild(canvas); w = h = 0; wake(); } };
}
