/* Pierwszy ekran 3D: szkic na biurku składa się w działającą stronę (postęp = przewinięcie sekcji .hero3d).
   Budowanie: python3 sites/szkico/js/src/bundle.py  →  js/hero3d.js (three.js r169, MIT) */
import {
  WebGLRenderer, Scene, PerspectiveCamera, Group, Mesh, InstancedMesh, Object3D, PlaneGeometry, BoxGeometry, CylinderGeometry, ConeGeometry,
  ShapeGeometry, ExtrudeGeometry, Shape, MeshStandardMaterial, MeshBasicMaterial, SpotLight, DirectionalLight, PointLight, TextureLoader, CanvasTexture,
  PMREMGenerator, Vector3, Quaternion, Euler, Matrix4, Color, SRGBColorSpace, ACESFilmicToneMapping, PCFSoftShadowMap, DoubleSide
} from 'three';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';

const PW = 2.5, PH = PW / 1.6;                    // kartka
const LW = 3.3, LD = 2.2, SW = 3.1, SH = SW / 1.6; // laptop i ekran
const HZ = -1.25, LID = 111 * Math.PI / 180;
// elementy strony OKTAN: x, y, szerokość, wysokość w ułamku ekranu (z tekstury.py)
const PARTS = [
  [.0217, .0028, .107, .0744], [.1497, .002, .0398, .0759], [.2006, .002, .0997, .0759], [.3114, .002, .0727, .0759], [.7716, .0184, .2066, .0431],
  [.0122, .1592, .9738, .1845], [.0217, .8041, .2521, .0696], [.3053, .8016, .1601, .0746], [.6958, .7978, .1656, .0822], [.8572, .7978, .1211, .0822], [0, .8967, 1, .1033]
];
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const seg = (p, a, b) => clamp((p - a) / (b - a));
const io = t => t * t * t * (t * (6 * t - 15) + 10);
const out = t => 1 - (1 - t) ** 3;

function rounded(w, h, r) {
  const s = new Shape(), x = -w / 2, y = -h / 2;
  s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r); s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r); s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y);
  return s;
}
function flatRounded(w, h, r) { // płaska forma z UV 0–1
  const g = new ShapeGeometry(rounded(w, h, r), 8), p = g.attributes.position, uv = g.attributes.uv;
  for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / w + .5, p.getY(i) / h + .5);
  return g;
}
function crop([x, y, w, h]) { // wycinek strony jako osobna płytka
  const g = new PlaneGeometry(w * PW, h * PH), uv = g.attributes.uv;
  for (let i = 0; i < uv.count; i++) uv.setXY(i, x + uv.getX(i) * w, 1 - y - h + uv.getY(i) * h);
  g.translate((x + w / 2 - .5) * PW, (.5 - y - h / 2) * PH, 0);
  return g;
}
function canvas(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); return c; }
const speck = (size, base, spread) => canvas(size, size, (x, w, h) => {
  const d = x.createImageData(w, h); let s = 7;
  for (let i = 0; i < d.data.length; i += 4) { s = (s * 16807) % 2147483647; const v = base + ((s / 2147483647) - .5) * spread; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; }
  x.putImageData(d, 0, 0);
});

export async function start(hero, cv, base) {
  const small = matchMedia('(max-width:860px)');
  const R = new WebGLRenderer({ canvas: cv, antialias: true, alpha: true, powerPreference: 'high-performance' });
  R.toneMapping = ACESFilmicToneMapping; R.toneMappingExposure = 1.05;
  R.shadowMap.enabled = true; R.shadowMap.type = PCFSoftShadowMap;
  const aniso = Math.min(8, R.capabilities.getMaxAnisotropy());
  const L = new TextureLoader(), load = async n => { const t = await L.loadAsync(base + n); t.colorSpace = SRGBColorSpace; t.anisotropy = aniso; return t; };
  const [tBg, tUi, tSkBg, tSkUi, tM, tLogo] = await Promise.all(['ok-bg.webp', 'ok-ui.webp', 'ok-sk-bg.webp', 'ok-sk-ui.webp', 'ok-m.webp', 'znak.webp'].map(load));

  const S = new Scene(), cam = new PerspectiveCamera(30, 1, .1, 60);

  // otoczenie do odbić: trzy świecące płaszczyzny w ciemnym pokoju
  { const room = new Scene(), pm = new PMREMGenerator(R);
    const pan = (c, i, w, h, x, y, z) => { const m = new Mesh(new PlaneGeometry(w, h), new MeshBasicMaterial({ color: new Color(c).multiplyScalar(i), side: DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); room.add(m); };
    room.background = new Color(0x08090a);
    pan(0xfff0dc, 9, 5, 3, -5, 5, 3); pan(0xd5e0ff, 3, 1.2, 7, 6, 3, -3); pan(0xffffff, 3.4, 9, 3, 0, 6, -5);
    S.environment = pm.fromScene(room, .03).texture; S.environmentIntensity = .55; pm.dispose(); }

  const key = new SpotLight(0xffe9cf, 150, 0, .62, 1, 1.9); key.position.set(-3.6, 6.4, 4.2); key.target.position.set(.1, 0, .7);
  key.castShadow = true; key.shadow.mapSize.set(small.matches ? 1024 : 2048, small.matches ? 1024 : 2048); key.shadow.radius = 5; key.shadow.bias = -.0004; key.shadow.normalBias = .02;
  key.shadow.camera.near = 2; key.shadow.camera.far = 14;
  const rim = new DirectionalLight(0xc4d3f2, .45); rim.position.set(3.5, 3, -6);
  const glow = new PointLight(0xd5dcea, 0, 7, 1.7); glow.position.set(0, 1.25, -.2);
  S.add(key, key.target, rim, glow);

  // biurko, które gaśnie ku krawędziom
  const grain = new CanvasTexture(speck(512, 128, 90)); grain.wrapS = grain.wrapT = 1000; grain.repeat.set(9, 9);
  const fade = new CanvasTexture(canvas(256, 256, (x, w) => { const g = x.createRadialGradient(w / 2, w / 2, 10, w / 2, w / 2, w / 2); g.addColorStop(0, '#fff'); g.addColorStop(.42, '#ddd'); g.addColorStop(.75, '#333'); g.addColorStop(1, '#000'); x.fillStyle = g; x.fillRect(0, 0, w, w); }));
  const desk = new Mesh(new PlaneGeometry(17, 17), new MeshStandardMaterial({ color: 0x2a2b2e, roughness: .62, bumpMap: grain, bumpScale: .5, alphaMap: fade, transparent: true, dithering: true }));
  desk.rotation.x = -Math.PI / 2; desk.position.z = .4; desk.receiveShadow = true; desk.renderOrder = -1; S.add(desk);

  // laptop
  const metal = new MeshStandardMaterial({ color: 0x74777d, metalness: .85, roughness: .42, envMapIntensity: 1.7 }), black = new MeshStandardMaterial({ color: 0x08090a, roughness: .5 });
  const lap = new Group(); S.add(lap);
  const add = (g, m, parent, x = 0, y = 0, z = 0, cast = true) => { const o = new Mesh(g, m); o.position.set(x, y, z); o.castShadow = cast; o.receiveShadow = true; parent.add(o); return o; };
  add(new RoundedBoxGeometry(LW, .085, LD, 4, .04), metal, lap, 0, .045, HZ + LD / 2);
  { const g = new RoundedBoxGeometry(.166, .02, .15, 2, .012), rows = 5, cols = 14, im = new InstancedMesh(g, new MeshStandardMaterial({ color: 0x0d0e10, roughness: .62 }), rows * cols), o = new Object3D(); let i = 0;
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) { o.position.set((c - (cols - 1) / 2) * .197, .092, HZ + .34 + r * .185); o.updateMatrix(); im.setMatrixAt(i++, o.matrix); }
    im.receiveShadow = true; lap.add(im);
    const pad = add(flatRounded(1.08, .66, .04), new MeshStandardMaterial({ color: 0x5d6066, metalness: .7, roughness: .55, envMapIntensity: 1.4 }), lap, 0, .0885, HZ + 1.68, false); pad.rotation.x = -Math.PI / 2; }
  const lid = new Group(); lid.position.set(0, .1, HZ); lap.add(lid);
  add(new RoundedBoxGeometry(LW, .05, 2.13, 4, .024), metal, lid, 0, 0, 1.065);
  const mark = add(new PlaneGeometry(.62, .62), new MeshStandardMaterial({ map: tLogo, transparent: true, opacity: .8, roughness: .5, polygonOffset: true, polygonOffsetFactor: -2 }), lid, 0, .0256, 1.12, false); mark.rotation.x = -Math.PI / 2;
  const bez = add(flatRounded(LW - .05, 2.07, .05), black, lid, 0, -.0262, 1.065, false); bez.rotation.x = Math.PI / 2;
  const anchor = new Object3D(); anchor.position.set(0, -.0275, 1.085); anchor.rotation.x = Math.PI / 2; lid.add(anchor);

  // kartka ze szkicem, lekko podwinięty róg
  const paperTex = new CanvasTexture(speck(512, 236, 16)); paperTex.colorSpace = SRGBColorSpace;
  const paperMat = new MeshStandardMaterial({ map: paperTex, color: 0xf1eee6, roughness: .93, side: DoubleSide, envMapIntensity: .3 });
  const curl = g => { const p = g.attributes.position; for (let i = 0; i < p.count; i++) { const d = Math.max(0, (p.getX(i) / PW - p.getY(i) / PH) - .62); p.setZ(i, p.getZ(i) + d * d * .9); } g.computeVertexNormals(); return g; };
  const sheet = new Group(); sheet.rotation.set(-Math.PI / 2, .16, 0, 'YXZ'); sheet.position.set(-.1, .006, 2.35); S.add(sheet);
  const PG = () => curl(new PlaneGeometry(PW, PH, 32, 20));
  const pm = add(PG(), paperMat, sheet);
  const mask = canvas(512, 320, x => { x.fillStyle = '#000'; x.fillRect(0, 0, 512, 320); }), mx = mask.getContext('2d'), tMask = new CanvasTexture(mask);
  const lead = (map, extra) => new MeshStandardMaterial({ map, transparent: true, roughness: .55, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, envMapIntensity: .3, ...extra });
  const drawn = [tSkBg, tSkUi].map((t, i) => { const m = new Mesh(PG(), lead(t, { alphaMap: tMask })); m.position.z = .002 + i * .001; m.receiveShadow = true; m.renderOrder = 1 + i; sheet.add(m); return m; });

  // ołówek Szkico
  const pen = new Group(); S.add(pen);
  { const lac = new MeshStandardMaterial({ color: 0xb5281f, roughness: .3 }), wood = new MeshStandardMaterial({ color: 0xd9b48a, roughness: .8 }), gr = new MeshStandardMaterial({ color: 0x26272b, roughness: .45 });
    const b = add(new CylinderGeometry(.052, .052, 1.75, 6), lac, pen, 0, 1.115, 0); b.material.flatShading = true;
    add(new ConeGeometry(.052, .24, 6), wood, pen, 0, .12, 0).rotation.x = Math.PI; add(new ConeGeometry(.0155, .072, 10), gr, pen, 0, .036, 0).rotation.x = Math.PI;
    add(new CylinderGeometry(.0525, .0525, .05, 6), gr, pen, 0, 2.0, 0); }

  // „strona”: ta sama kartka, która wstaje z biurka i siada w ekranie
  const page = new Group(); page.visible = false; S.add(page);
  const back = add(new PlaneGeometry(PW, PH), paperMat.clone(), page); back.renderOrder = 3; back.material.transparent = true;
  const layer = (g, sk, site, z, ord) => { const a = new Mesh(g, lead(sk)), b = new Mesh(g, new MeshBasicMaterial({ map: site, transparent: true, toneMapped: false, depthWrite: false, opacity: 0 })); a.renderOrder = ord; b.renderOrder = ord + 1; const o = new Group(); o.add(a, b); page.add(o); return { o, a: a.material, b: b.material, z }; };
  const photo = layer(new PlaneGeometry(PW, PH), tSkBg, tBg, 0, 4);
  const depth = [.34, .3, .36, .42, .52, .16, .78, .56, .7, .6, .5]; // napis stoi za autem, więc odchodzi najmniej
  const bits = PARTS.map((r, i) => layer(crop(r), tSkUi, tUi, depth[i], 6 + i * 2));

  // telefon
  const ph = new Group(); S.add(ph); const pw = .66, phh = pw * 844 / 390;
  { const g = new ExtrudeGeometry(rounded(pw + .05, phh + .05, .11), { depth: .05, bevelEnabled: true, bevelSize: .012, bevelThickness: .012, bevelSegments: 3, curveSegments: 10 }); g.translate(0, 0, -.05); add(g, metal, ph);
    add(flatRounded(pw + .03, phh + .03, .1), black, ph, 0, 0, .0125, false); }
  const phS = new Mesh(flatRounded(pw, phh, .085), new MeshBasicMaterial({ map: tM, transparent: true, toneMapped: false, opacity: 0 })); phS.position.z = .014; ph.add(phS);

  // pozy
  const V = (x, y, z) => new Vector3(x, y, z), v0 = V(), v1 = V(), q0 = new Quaternion(), q1 = new Quaternion(), sc = V(), look = V(), dir = V();
  const phA = { p: V(1.75, .064, 1.7), q: new Quaternion().setFromEuler(new Euler(-Math.PI / 2, 0, -.34)) }, phB = { p: V(1.3, phh / 2 + .045, 1.12), q: new Quaternion().setFromEuler(new Euler(-.12, -.36, 0, 'YXZ')) };
  const penRest = { p: V(-1.05, .053, 3.46), q: new Quaternion().setFromEuler(new Euler(0, .1, -Math.PI / 2, 'YXZ')) };
  const tilt = new Quaternion().setFromEuler(new Euler(.5, 0, -.62));

  // rysowanie: zygzak odsłania szkic, czubek ołówka idzie tą samą drogą
  const N = 15, tip = t => { const k = clamp(t) * N, i = Math.min(N - 1, Math.floor(k)), f = k - i, x = i % 2 ? 1 - f : f; return [.03 + x * .94, .02 + (i + f * .95) / N * .96]; };
  let drawnTo = 0;
  const drawMask = t => { if (t <= drawnTo) return; mx.strokeStyle = '#fff'; mx.lineWidth = 34; mx.lineCap = mx.lineJoin = 'round'; mx.beginPath();
    for (let a = drawnTo; ; a = Math.min(t, a + .003)) { const [x, y] = tip(a); a === drawnTo ? mx.moveTo(x * 512, y * 320) : mx.lineTo(x * 512, y * 320); if (a >= t) break; } mx.stroke();
    if (t >= 1) { mx.fillStyle = '#fff'; mx.fillRect(0, 0, 512, 320); } drawnTo = t; tMask.needsUpdate = true; };

  const $in = hero.querySelector('.hero-in');
  let W = 0, H = 0, asp = 1, mob = false;
  const size = () => { W = cv.clientWidth; H = cv.clientHeight; if (!W || !H) return; asp = W / H; mob = small.matches; R.setPixelRatio(Math.min(devicePixelRatio || 1, mob ? 1.6 : 1.75)); R.setSize(W, H, false); cam.aspect = asp;
    const tb = $in.offsetHeight; hero.style.setProperty('--tb', tb + 'px'); // na telefonie scena mieści się pod tekstem
    cam.setViewOffset(W, H, mob ? 0 : -W * .185, mob ? -(tb / 2 + 24) : -H * .02, W, H); cam.updateProjectionMatrix(); };

  const pose = (p, intro, mxp, myp) => {
    // kamera: z góry na szkic → na wprost ekranu; odległość liczona z szerokości, którą ma zająć obiekt
    const c = io(seg(p, .1, .86)), T = Math.tan(cam.fov * Math.PI / 360) * 2;
    const dA = Math.max(PW / (mob ? .8 : .4) / (T * asp), mob ? 0 : 5.4), dB = Math.max((mob ? 3.7 : 3.7) / (mob ? .92 : .54) / (T * asp), mob ? 0 : 6);
    look.set(.12, 0, 2.05).lerp(v0.set(mob ? .06 : .1, mob ? .82 : .74, 0), c); look.y += .3 * Math.sin(Math.PI * c);
    dir.set(.05, .86, .62).lerp(v0.set(-.09, .19, 1), c).normalize();
    dir.applyAxisAngle(v1.set(0, 1, 0), mxp * .07); dir.y += myp * .03; dir.normalize();
    cam.position.copy(look).addScaledVector(dir, dA + (dB - dA) * c); cam.lookAt(look);

    lid.rotation.x = -LID * io(seg(p, .06, .5));
    // ołówek
    const lift = out(seg(intro, .9, 1)), d = clamp(intro / .9); drawMask(d);
    const [tx, ty] = tip(d); v0.set((tx - .5) * PW, (.5 - ty) * PH, .012); sheet.updateMatrixWorld(); sheet.localToWorld(v0);
    pen.position.copy(v0).lerp(penRest.p, io(lift)); pen.position.y += Math.sin(Math.PI * lift) * .5; pen.quaternion.copy(tilt).slerp(penRest.q, io(lift));

    // strona wstaje z biurka
    page.visible = p > .1; const e = io(seg(p, .11, .7)); lap.updateMatrixWorld(true);
    anchor.matrixWorld.decompose(v1, q1, sc); sheet.matrixWorld.decompose(v0, q0, sc);
    page.position.copy(v0).lerp(v1, e); page.position.y += Math.sin(Math.PI * e) * .75 + .012 * (1 - e); page.position.z += Math.sin(Math.PI * e) * .55;
    page.quaternion.copy(q0).slerp(q1, e); page.scale.setScalar(1 + (SW / PW - 1) * e); back.castShadow = p > .13;
    const ex = io(seg(p, .16, .4)) * (1 - io(seg(p, .6, .84)));
    const f = io(seg(p, .34, .5)); photo.b.opacity = f; photo.a.opacity = 1 - f; photo.o.position.z = .003;
    bits.forEach((b, i) => { const g = io(seg(p, .36 + i * .012, .45 + i * .012)); b.a.opacity = 1 - g; b.b.opacity = g; b.o.position.z = .006 + i * .0004 + b.z * ex + .016 * e; });
    glow.intensity = 3.2 * io(seg(p, .45, .85));

    const t = io(seg(p, .52, .9)); ph.position.copy(phA.p).lerp(phB.p, t); ph.position.y += Math.sin(Math.PI * t) * .35; ph.quaternion.copy(phA.q).slerp(phB.q, t); phS.material.opacity = io(seg(p, .7, .9));
    hero.style.setProperty('--p', c.toFixed(3));
  };

  let p = 0, target = 0, intro = 0, mxp = 0, myp = 0, tx = 0, ty = 0, last = 0, raf = 0, seen = true, manual = null;
  const read = () => { const r = hero.getBoundingClientRect(); target = clamp(-r.top / Math.max(1, r.height - innerHeight)); };
  const frame = now => {
    raf = 0; const dt = Math.min(.05, (now - last) / 1000 || .016); last = now;
    const k = 1 - Math.exp(-dt * 9); p += (target - p) * k; mxp += (tx - mxp) * k * .5; myp += (ty - myp) * k * .5;
    if (intro < 1) intro = Math.min(1, intro + dt / (target > .04 ? .5 : 3));
    if (Math.abs(target - p) < .0004) p = target;
    pose(p, intro, mxp, myp); R.render(S, cam);
    if (seen && (intro < 1 || p !== target || Math.abs(tx - mxp) + Math.abs(ty - myp) > .002)) kick();
  };
  const kick = () => { if (!raf && manual === null) { raf = requestAnimationFrame(frame); } };
  new IntersectionObserver(es => { seen = es[0].isIntersecting; if (seen) { last = performance.now(); kick(); } }).observe(hero);
  addEventListener('scroll', () => { read(); kick(); }, { passive: true });
  addEventListener('resize', () => { size(); read(); kick(); });
  if (matchMedia('(hover:hover)').matches) hero.addEventListener('pointermove', e => { tx = e.clientX / innerWidth * 2 - 1; ty = 1 - e.clientY / innerHeight * 2; kick(); }, { passive: true });
  cv.addEventListener('webglcontextlost', e => { e.preventDefault(); hero.classList.remove('ready'); });
  // klatka na żądanie: testy i plakaty
  cv.still = (q, i = 1) => { manual = q; cancelAnimationFrame(raf); size(); pose(q, i, 0, 0); R.render(S, cam); };

  size(); read(); p = target; if (p > .04) intro = 1; pose(p, intro, 0, 0);
  await R.compileAsync(S, cam); // shadery kompilują się w tle, telefon nie zamiera
  last = performance.now(); R.render(S, cam); hero.classList.add('ready'); kick();
}
