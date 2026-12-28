import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { EXRLoader } from 'three/examples/jsm/loaders/EXRLoader.js';
import type { Nuqta } from '../physics/harakat.ts';
import { tasmaChiz, vergul, type KameraNomi, type Korinish } from './korinish.ts';

export interface Model { glb: string; exr: string; pol: string; xona: string; gilam: string; oqx: string; oqy: string; }
const Z = .0027, G_R = .0325; // gilam sirti balandligi va g‘ildirak radiusi, m
const V = (x: number, y: number, z = Z) => new THREE.Vector3(x, z, -y); // laboratoriya (x, y, balandlik) → three.js
const bufer = (d: string): ArrayBuffer => { const b = atob(d.slice(d.indexOf(',') + 1)), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return u.buffer; };
const KERAK = ['aravacha', 'ara_ekran', 'gildirak_old_chap', 'gildirak_old_ong', 'gildirak_orqa_chap', 'gildirak_orqa_ong', 'ruletka', 'sekundomer', 'sek_ekran', 'oqlar', 'oq_x_yuz', 'oq_y_yuz', 'bosh', 'oxir', 'st_pol', 'st_xona', 'st_gilam'];

export async function sahna3D(joy: HTMLElement, M: Model): Promise<Korinish> {
  const R = new THREE.WebGLRenderer({ antialias: true, powerPreference: 'high-performance' }); // WebGL bo‘lmasa, xato chiqadi va 2D ko‘rinish ochiladi
  let zich = Math.min(devicePixelRatio || 1, 2); R.setPixelRatio(zich); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFShadowMap; R.toneMapping = THREE.NeutralToneMapping; R.toneMappingExposure = .95; R.autoClear = false;
  const el = R.domElement; el.tabIndex = 0; el.className = 'l11-canvas'; joy.appendChild(el);
  const S = new THREE.Scene(); S.background = new THREE.Color('#cfd6d3'); const K = new THREE.PerspectiveCamera(36, 16 / 9, .02, 30);
  const gl = await new GLTFLoader().parseAsync(bufer(M.glb), ''); S.add(gl.scene);
  const D = (n: string): THREE.Object3D => { const o = gl.scene.getObjectByName(n); if (!o) throw new Error('GLB faylida detal topilmadi: ' + n); return o; };
  KERAK.forEach(D);
  // Atrof-muhit aksi (Poly Haven HDRI, CC0)
  const ex = new EXRLoader().parse(bufer(M.exr)) as unknown as { data: Uint16Array<ArrayBuffer>; width: number; height: number; format: THREE.PixelFormat; type: THREE.TextureDataType };
  const et = new THREE.DataTexture(ex.data, ex.width, ex.height, ex.format, ex.type); et.mapping = THREE.EquirectangularReflectionMapping; et.minFilter = et.magFilter = THREE.LinearFilter; et.needsUpdate = true;
  const pm = new THREE.PMREMGenerator(R); S.environment = pm.fromEquirectangular(et).texture; S.environmentIntensity = .62; et.dispose(); pm.dispose();
  const maxA = R.capabilities.getMaxAnisotropy();
  const surat = (u: string) => new Promise<THREE.Texture>((ha, yoq) => { const i = new Image(); i.onload = () => { const t = new THREE.Texture(i); t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; t.anisotropy = maxA; t.needsUpdate = true; ha(t); }; i.onerror = () => yoq(new Error('Tekstura ochilmadi')); i.src = u; });
  const [tp, tx, tg, tox, toy] = await Promise.all([M.pol, M.xona, M.gilam, M.oqx, M.oqy].map(surat));
  const asosiy = (n: string, t: THREE.Texture) => D(n).traverse(o => { if (o instanceof THREE.Mesh) { o.material = new THREE.MeshBasicMaterial({ map: t, toneMapped: false }); o.receiveShadow = false; } });
  asosiy('st_pol', tp); asosiy('st_xona', tx); asosiy('st_gilam', tg);
  for (const [n, t] of [['oq_x_yuz', tox], ['oq_y_yuz', toy]] as const) D(n).traverse(o => { if (o instanceof THREE.Mesh) o.material = new THREE.MeshPhysicalMaterial({ map: t, roughness: .45, clearcoat: .15 }); });
  for (const n of ['aravacha', 'ruletka', 'sekundomer', 'bosh', 'oxir', 'oqlar']) D(n).traverse(o => { if (o instanceof THREE.Mesh) { o.castShadow = true; o.receiveShadow = true; } });
  // Yorug‘lik: derazadan tushayotgan nur yo‘nalishi sahnani pishirishdagi bilan bir xil
  const Q = new THREE.DirectionalLight('#fff1dc', 2.1); Q.position.set(3.6, 2.6, .35); Q.target.position.set(1, 0, -.6); Q.castShadow = true; Q.shadow.mapSize.set(2048, 2048); Object.assign(Q.shadow.camera, { left: -1.5, right: 1.5, top: 1.3, bottom: -1.3, near: .5, far: 6 }); Q.shadow.radius = 7; Q.shadow.bias = -.0004; Q.shadow.normalBias = .002; S.add(Q, Q.target);
  const soya = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 1.8), new THREE.ShadowMaterial({ opacity: .34 })); soya.rotation.x = -Math.PI / 2; soya.position.copy(V(1, .6, Z + .0002)); soya.receiveShadow = true; S.add(soya);
  // Aravacha ostidagi yumshoq kontakt soyasi
  const dog = document.createElement('canvas'); dog.width = dog.height = 128; { const g = dog.getContext('2d')!, r = g.createRadialGradient(64, 64, 8, 64, 64, 64); r.addColorStop(0, 'rgba(20,18,16,.62)'); r.addColorStop(.55, 'rgba(20,18,16,.34)'); r.addColorStop(1, 'rgba(20,18,16,0)'); g.fillStyle = r; g.fillRect(0, 0, 128, 128); }
  const ks = new THREE.Mesh(new THREE.PlaneGeometry(.25, .2), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(dog), transparent: true, depthWrite: false })); ks.rotation.x = -Math.PI / 2; ks.position.y = .0009; const A = D('aravacha'); A.add(ks);

  // Raqamli ekranlar
  const ekran = (n: string, w: number, h: number) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; t.anisotropy = maxA; D(n).traverse(o => { if (o instanceof THREE.Mesh) o.material = new THREE.MeshBasicMaterial({ map: t, toneMapped: false }); }); return { c, t, y: '' }; };
  const E1 = ekran('ara_ekran', 640, 360), E2 = ekran('sek_ekran', 420, 200);
  const yoz = (e: typeof E1, bosh: string, asos: string, rang: string) => { const k = bosh + asos; if (e.y === k) return; e.y = k; const g = e.c.getContext('2d')!, { width: w, height: h } = e.c; g.fillStyle = '#04141c'; g.fillRect(0, 0, w, h); g.fillStyle = '#9fd8ec'; g.textAlign = 'center'; if (bosh) { g.font = `600 ${h * .17}px Inter, sans-serif`; g.fillText(bosh, w / 2, h * .25); } g.fillStyle = rang; g.font = `700 ${h * (bosh ? .42 : .62)}px "JetBrains Mono", monospace`; g.fillText(asos, w / 2, bosh ? h * .76 : h * .72); e.t.needsUpdate = true; };

  const O = D('oqlar'), RU = D('ruletka'), B1 = D('bosh'), B2 = D('oxir'), SEK = D('sekundomer'), W = ['old_chap', 'old_ong', 'orqa_chap', 'orqa_ong'].map(n => D('gildirak_' + n)); SEK.position.copy(V(.42, -.17)); SEK.scale.setScalar(1.5);
  // Chiziqlar gilamga yopishgan yassi tasma ko‘rinishida
  const lenta = (rang: string, en: number, bal: number, op = 1) => { const m = new THREE.Mesh(new THREE.BufferGeometry(), new THREE.MeshBasicMaterial({ color: rang, transparent: op < 1, opacity: op, side: THREE.DoubleSide, toneMapped: false })); m.position.y = bal; m.visible = false; m.frustumCulled = false; S.add(m); return Object.assign(m, { en }); };
  const LI = lenta('#cf1f24', .0045, Z + .0006), LR = lenta('#1d6fd6', .009, Z + .0004, .8);
  function chiziq(m: ReturnType<typeof lenta>, p: readonly Nuqta[] | null, uzuq = false) {
    m.visible = !!p && p.length > 1; if (!m.visible || !p) return; const v: number[] = [], q: number[] = []; let yurgan = 0;
    for (let i = 1; i < p.length; i++) { const [x0, y0] = p[i - 1], [x1, y1] = p[i], L = Math.hypot(x1 - x0, y1 - y0); if (!L) continue; const ux = (x1 - x0) / L, uy = (y1 - y0) / L, k = m.en / 2, D1 = uzuq ? .03 : L; let a = 0;
      while (a < L - 1e-9) { const faza = yurgan % .05, b = uzuq ? Math.min(L, a + Math.max(1e-4, faza < D1 ? D1 - faza : .05 - faza)) : L; if (!uzuq || faza < D1 - 1e-6) { const e = uzuq ? 0 : k * .9, n = v.length / 3, xa = x0 + ux * (a - e), ya = y0 + uy * (a - e), xb = x0 + ux * (b + e), yb = y0 + uy * (b + e); v.push(xa - uy * k, 0, -(ya + ux * k), xa + uy * k, 0, -(ya - ux * k), xb - uy * k, 0, -(yb + ux * k), xb + uy * k, 0, -(yb - ux * k)); q.push(n, n + 1, n + 2, n + 1, n + 3, n + 2); } yurgan += b - a; a = b; } }
    m.geometry.dispose(); m.geometry = new THREE.BufferGeometry(); m.geometry.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); m.geometry.setIndex(q);
  }
  // Ko‘chish vektori: gilam ustida turgan strelka
  const ST = new THREE.Group(), sm = new THREE.MeshStandardMaterial({ color: '#0f9d58', roughness: .35, emissive: '#0b6b3c', emissiveIntensity: .35 }), tana = new THREE.Mesh(new THREE.CylinderGeometry(.0055, .0055, 1, 24), sm), uch = new THREE.Mesh(new THREE.ConeGeometry(.017, .05, 32), sm); tana.castShadow = uch.castShadow = true; ST.add(tana, uch); ST.visible = false; S.add(ST);
  // Nishon: A va B nuqtalar ustidagi ingichka xoch
  const nishon = (rang: string) => { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d')!; g.fillStyle = '#fff'; g.beginPath(); g.arc(128, 128, 120, 0, 7); g.fill(); g.lineWidth = 14; g.strokeStyle = rang; g.stroke(); g.lineWidth = 5; g.strokeStyle = '#111'; g.beginPath(); g.moveTo(128, 10); g.lineTo(128, 246); g.moveTo(10, 128); g.lineTo(246, 128); g.stroke(); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; const m = new THREE.Mesh(new THREE.PlaneGeometry(.03, .03), new THREE.MeshBasicMaterial({ map: t, transparent: true, toneMapped: false })); m.rotation.x = -Math.PI / 2; m.visible = false; S.add(m); return m; };
  const N1 = nishon('#11964f'), N2 = nishon('#d2231f');
  // Ruletka tasmasi: 0,5 m li bo‘laklar, shkala qirrasi AB chizig‘ida
  const T = new THREE.Group(); T.visible = false; S.add(T); const bol: THREE.Mesh<THREE.PlaneGeometry, THREE.MeshStandardMaterial>[] = [];
  for (let i = 0; i < 6; i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(.5, .019), new THREE.MeshStandardMaterial({ roughness: .5, metalness: .08 })); m.rotation.x = -Math.PI / 2; m.castShadow = m.receiveShadow = true; m.visible = false; T.add(m); bol.push(m); }
  const ilgak = new THREE.Mesh(new THREE.BoxGeometry(.0012, .008, .021), new THREE.MeshStandardMaterial({ color: '#d5d9dc', metalness: 1, roughness: .25 })); ilgak.position.set(-.0006, .003, .0095); T.add(ilgak);
  const tasma = (L: number) => bol.forEach((m, i) => { const l = Math.min(.5, L - i * .5); m.visible = l > .0005; if (!m.visible) return; if (!m.material.map) { const t = new THREE.CanvasTexture(tasmaChiz(i)); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = maxA; m.material.map = t; m.material.needsUpdate = true; } m.scale.x = l / .5; m.position.set(i * .5 + l / 2, .0016, .0095); m.material.map!.repeat.x = l / .5; });

  const C = new OrbitControls(K, el); C.enableDamping = true; C.dampingFactor = .12; C.minDistance = .3; C.maxDistance = 5; C.maxPolarAngle = 1.42; C.minAzimuthAngle = -.7; C.maxAzimuthAngle = 1.9; C.enablePan = false; C.enabled = true; C.zoomSpeed = .7; el.style.touchAction = 'pan-y';
  const LK = new THREE.PerspectiveCamera(8.6, 2, .05, 3); let lup = false, xira = true, tirik = true, nishK: { p: THREE.Vector3; t: THREE.Vector3 } | null = null, holat: KameraNomi = 'umumiy', ohirgi = 0, sekinlar = 0, kadr = 0;
  const kichik = matchMedia('(prefers-reduced-motion: reduce)');
  const joylar: Record<KameraNomi, () => [THREE.Vector3, THREE.Vector3]> = {
    umumiy: () => { const u = Math.max(1, Math.min(2.1, 1.8 / K.aspect)); return [V(.9 + .5 * u, .5 - 1.62 * u, 1.46 * u), V(.9, .5, 0)]; }, tepa: () => { const z = Math.max(2.55, Math.min(4.6, 3.75 / K.aspect)); return [V(1, .55 - .1 * z, z), V(1, .55, 0)]; },
    jihoz: () => { const p = A.position; return [new THREE.Vector3(p.x + .36, .30, p.z + .46), new THREE.Vector3(p.x, .05, p.z)]; },
    ekran: () => { const p = A.position, f = A.rotation.y; return [new THREE.Vector3(p.x - .30 * Math.cos(f) + .05 * Math.sin(f), .34, p.z + .30 * Math.sin(f) + .05 * Math.cos(f)), new THREE.Vector3(p.x - .04 * Math.cos(f), .11, p.z + .04 * Math.sin(f))]; },
    oqlar: () => [new THREE.Vector3(O.position.x + .75, .8, O.position.z + .75), new THREE.Vector3(O.position.x + .35, 0, O.position.z - .25)],
    ruletka: () => { const p = RU.position; return [new THREE.Vector3(p.x + .28, .42, p.z + .5), new THREE.Vector3(p.x - .05, .02, p.z)]; }, bosh: () => { const p = N1.position; return [new THREE.Vector3(p.x + .35, .38, p.z + .5), new THREE.Vector3(p.x + .06, .04, p.z)]; },
  };
  function chiz(tt: number) {
    if (!tirik) return; requestAnimationFrame(chiz); const dt = Math.min(.1, (tt - ohirgi) / 1000 || .016); ohirgi = tt;
    if (nishK) { const k = 1 - Math.exp(-dt * 4.2); K.position.lerp(nishK.p, k); C.target.lerp(nishK.t, k); xira = true; if (K.position.distanceTo(nishK.p) < .004) nishK = null; }
    if (C.update()) xira = true; if (!xira || !el.clientWidth) return; xira = false; const t0 = performance.now();
    R.setViewport(0, 0, el.clientWidth, el.clientHeight); R.setScissorTest(false); R.clear(); R.render(S, K);
    if (lup) { const w = Math.min(el.clientWidth * .44, 360), h = w * .5, x = 10, y = el.clientHeight - h - 10; R.setScissorTest(true); R.setScissor(x - 3, y - 3, w + 6, h + 6); R.setViewport(x - 3, y - 3, w + 6, h + 6); R.setClearColor('#f2b705'); R.clear(); R.setScissor(x, y, w, h); R.setViewport(x, y, w, h); R.clearDepth(); R.render(S, LK); R.setClearColor('#000'); R.setScissorTest(false); }
    // Zaif qurilma: avval aniqlik, keyin soya kamayadi; hisob va shkala o‘zgarmaydi
    if (++kadr > 5 && performance.now() - t0 > 45) { if (++sekinlar === 12 && zich > 1) { zich = 1; R.setPixelRatio(1); olcha(); } else if (sekinlar === 40) { Q.shadow.mapSize.set(1024, 1024); Q.shadow.map?.dispose(); Q.shadow.map = null; } }
  }
  function olcha() { const w = joy.clientWidth, h = joy.clientHeight; if (!w || !h) return; R.setSize(w, h, false); K.aspect = w / h; K.updateProjectionMatrix(); xira = true; }
  const ro = new ResizeObserver(() => { olcha(); if (!nishK && holat !== 'jihoz') kam(holat, true); }); ro.observe(joy);
  function kam(n: KameraNomi, birdan = false) { holat = n; const [p, t] = joylar[n](); if (birdan || kichik.matches) { K.position.copy(p); C.target.copy(t); nishK = null; C.update(); } else nishK = { p, t }; xira = true; }
  C.addEventListener('start', () => { nishK = null; });
  let bx = 0, by = 0; const nur = new THREE.Raycaster(), tek = new THREE.Plane(new THREE.Vector3(0, 1, 0), -Z);
  el.addEventListener('pointerdown', e => { bx = e.clientX; by = e.clientY; });
  el.addEventListener('pointerup', e => { if (!X.bosildi || Math.hypot(e.clientX - bx, e.clientY - by) > 6) return; const b = el.getBoundingClientRect(); nur.setFromCamera(new THREE.Vector2((e.clientX - b.left) / b.width * 2 - 1, 1 - (e.clientY - b.top) / b.height * 2), K); const q = nur.ray.intersectPlane(tek, new THREE.Vector3()); if (q) X.bosildi([q.x, -q.z]); });
  el.addEventListener('keydown', e => { const s = new THREE.Spherical().setFromVector3(K.position.clone().sub(C.target)), k = { ArrowLeft: [-.12, 0, 1], ArrowRight: [.12, 0, 1], ArrowUp: [0, -.1, 1], ArrowDown: [0, .1, 1], '+': [0, 0, .88], '=': [0, 0, .88], '-': [0, 0, 1.14] }[e.key]; if (!k) return; e.preventDefault(); nishK = null; s.theta = Math.max(-.7, Math.min(1.9, s.theta + k[0])); s.phi = Math.max(.05, Math.min(1.42, s.phi + k[1])); s.radius = Math.max(.3, Math.min(5, s.radius * k[2])); K.position.setFromSpherical(s).add(C.target); xira = true; });

  const X: Korinish = {
    tur: '3d', bosildi: null,
    aravacha(r, f, s) { A.position.copy(V(r[0], r[1])); A.rotation.y = f; W.forEach(w => { w.rotation.set(0, 0, -s / G_R); }); yoz(E1, 'HODOMETR  s', vergul(s) + ' m', '#63f0a2'); xira = true; },
    reja(p) { chiziq(LR, p, true); xira = true; }, iz(p) { chiziq(LI, p); xira = true; },
    bosh(r) { B1.visible = N1.visible = !!r; if (r) { B1.position.copy(V(r[0], r[1])); N1.position.copy(V(r[0], r[1], Z + .0007)); } xira = true; },
    oxir(r) { B2.visible = N2.visible = !!r; if (r) { B2.position.copy(V(r[0], r[1])); N2.position.copy(V(r[0], r[1], Z + .0008)); } xira = true; },
    oqlar(o) { O.visible = !!o; if (o) O.position.copy(V(o[0], o[1], Z + .0004)); xira = true; },
    ruletka(a, b, u = 1) { const L = a && b ? Math.hypot(b[0] - a[0], b[1] - a[1]) : 0; T.visible = RU.visible = L > .001; if (a && b && T.visible) { const f = Math.atan2(b[1] - a[1], b[0] - a[0]), l = (L + .09) * Math.max(.02, u); T.position.copy(V(a[0], a[1])); T.rotation.y = f; tasma(l); RU.position.copy(V(a[0] + l * Math.cos(f) + .0095 * Math.sin(f), a[1] + l * Math.sin(f) - .0095 * Math.cos(f))); RU.rotation.y = f; } xira = true; },
    strelka(a, b) { const L = a && b ? Math.hypot(b[0] - a[0], b[1] - a[1]) : 0; ST.visible = L > .06; if (a && b && ST.visible) { const k = new THREE.Vector3(b[0] - a[0], 0, a[1] - b[1]).normalize(), p = V(a[0], a[1], .012); tana.scale.y = L - .05; const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), k); tana.quaternion.copy(q); uch.quaternion.copy(q); tana.position.copy(p).addScaledVector(k, (L - .05) / 2); uch.position.copy(p).addScaledVector(k, L - .025); } xira = true; },
    sekund(t) { yoz(E2, '', vergul(t, 1) + ' s', '#ffd75a'); xira = true; }, kamera: kam,
    lupa(r, f = 0) { lup = !!r; if (r) { const c = V(r[0], r[1]); LK.position.set(c.x, .42, c.z); LK.up.set(-Math.sin(f), 0, -Math.cos(f)); LK.lookAt(c.x + .006 * Math.sin(f) * 0, 0, c.z); LK.updateProjectionMatrix(); } xira = true; },
    yangila() { xira = true; }, tugat() { tirik = false; ro.disconnect(); C.dispose(); R.dispose(); el.remove(); },
  };
  X.bosh(null); X.oxir(null); X.oqlar(null); X.ruletka(null); X.strelka(null); X.sekund(0); X.aravacha([0, 0], 0, 0); olcha(); kam('umumiy', true); requestAnimationFrame(chiz); return X;
}
