/* SAAB: 3D винтового компрессора для блока «Инновационные решения».
   Модель собрана кодом из примитивов (как на atatrade.by), без файлов .glb: когда клиент пришлёт
   CAD-модель, меняем build*() на GLTFLoader, остальное (подсказки, разлёт, вращение) остаётся.
   init(stage, { reduce }) -> { progress(p 0..1), destroy() }. Узлы и тексты берутся из кнопок [data-part]. */
import * as THREE from './vendor/three.module.min.js';
import { RoomEnvironment } from './vendor/RoomEnvironment.js';

const TEAL = 0x27a9a6, GRAPHITE = 0x22313a, STEEL = 0xb9c4c9, DARK = 0x10181c;

function mat(color, metal = 0.55, rough = 0.38) {
  return new THREE.MeshStandardMaterial({ color, metalness: metal, roughness: rough });
}
function mesh(geo, m, x = 0, y = 0, z = 0) {
  const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); return o;
}
// винтовой ротор: lobes спиралей вокруг сердечника
function rotor(r, len, lobes, turn, m) {
  const g = new THREE.Group();
  g.add(mesh(new THREE.CylinderGeometry(r * 0.55, r * 0.55, len, 20).rotateZ(Math.PI / 2), m));
  for (let k = 0; k < lobes; k++) {
    const pts = [];
    for (let i = 0; i <= 60; i++) {
      const t = i / 60, a = (k / lobes) * Math.PI * 2 + t * turn;
      pts.push(new THREE.Vector3(-len / 2 + t * len, Math.cos(a) * r * 0.78, Math.sin(a) * r * 0.78));
    }
    g.add(mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 90, r * 0.24, 8), m));
  }
  return g;
}

// Каждый узел: группа, точка для подписи (в координатах группы), смещение при разлёте.
function build() {
  const parts = {};
  const add = (key, group, anchor, explode) => { group.userData = { part: key, home: group.position.clone(), explode: new THREE.Vector3(...explode), anchor: new THREE.Vector3(...anchor) }; parts[key] = group; return group; };

  // шумозащитный корпус: закрытый в собранном виде, при разлёте уезжает вправо и приоткрывает крышку
  const body = new THREE.Group(), bm = mat(TEAL, 0.35, 0.42), frameM = mat(GRAPHITE, 0.6, 0.5), panelM = mat(DARK, 0.2, 0.3);
  const top = mesh(new THREE.BoxGeometry(1.84, 0.05, 1.04), bm, 0, 1.17, 0);
  body.add(top, mesh(new THREE.BoxGeometry(1.84, 1.1, 0.04), bm, 0, 0.62, -0.5));
  body.add(mesh(new THREE.BoxGeometry(0.04, 1.1, 1.0), bm, -0.9, 0.62, 0), mesh(new THREE.BoxGeometry(0.04, 1.1, 1.0), bm, 0.9, 0.62, 0));
  body.add(mesh(new THREE.BoxGeometry(1.84, 1.1, 0.04), bm, 0, 0.62, 0.5));
  body.add(mesh(new THREE.BoxGeometry(0.006, 1.0, 0.02), panelM, -0.05, 0.62, 0.52));
  body.add(mesh(new THREE.BoxGeometry(0.34, 0.22, 0.02), panelM, -0.55, 0.88, 0.525));
  for (let i = 0; i < 9; i++) body.add(mesh(new THREE.BoxGeometry(0.62, 0.018, 0.02), panelM, 0.45, 0.3 + i * 0.07, 0.525));
  body.add(mesh(new THREE.BoxGeometry(1.84, 0.08, 1.04), frameM, 0, 0.04, 0));
  top.userData.explode = new THREE.Vector3(0, 0.28, 0);
  body.position.set(0, 0, 0);
  add('body', body, [-0.55, 0.88, 0.53], [1.7, 0, -0.2]);

  // электродвигатель: корпус с рёбрами охлаждения
  const motor = new THREE.Group(), mm = mat(0x3a4a52, 0.7, 0.35);
  motor.add(mesh(new THREE.CylinderGeometry(0.23, 0.23, 0.55, 32).rotateZ(Math.PI / 2), mm));
  for (let i = 0; i < 18; i++) {
    const a = (i / 18) * Math.PI * 2, fin = mesh(new THREE.BoxGeometry(0.5, 0.05, 0.014), mm, 0, Math.cos(a) * 0.25, Math.sin(a) * 0.25);
    fin.rotation.x = -a; motor.add(fin);
  }
  motor.add(mesh(new THREE.CylinderGeometry(0.2, 0.24, 0.08, 32).rotateZ(Math.PI / 2), mat(STEEL), -0.31, 0, 0));
  motor.add(mesh(new THREE.BoxGeometry(0.14, 0.1, 0.12), mm, 0.05, 0.29, 0));
  motor.add(mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.14, 12).rotateZ(Math.PI / 2), mat(STEEL, 0.9, 0.2), 0.34, 0, 0));
  motor.position.set(-0.42, 0.36, 0.08);
  add('motor', motor, [-0.1, 0.25, 0.1], [-0.5, 0, 0.1]);

  // компрессорный (винтовой) блок: корпус и пара роторов
  const airend = new THREE.Group(), am = mat(STEEL, 0.75, 0.3), rm = mat(0xd8dee1, 0.85, 0.22);
  const housing = mesh(new THREE.BoxGeometry(0.44, 0.34, 0.36), am);
  airend.add(housing, mesh(new THREE.CylinderGeometry(0.08, 0.08, 0.12, 20), am, -0.05, 0.22, 0));
  const male = rotor(0.085, 0.5, 4, Math.PI * 1.6, rm), female = rotor(0.07, 0.5, 6, -Math.PI * 1.6, rm);
  male.position.set(0, 0.06, 0.04); female.position.set(0, -0.09, 0.04);
  [male, female].forEach((r) => { r.userData.explode = new THREE.Vector3(0.05, 0.05, 0.5); r.userData.spin = r === male ? 1 : -1.5; airend.add(r); });
  housing.userData.explode = new THREE.Vector3(0, 0.12, 0);
  airend.position.set(0.12, 0.4, 0.08);
  add('airend', airend, [0, 0.0, 0.35], [0.05, 0.05, 0.1]);

  // воздушные фильтры на всасывании
  const filters = new THREE.Group(), fm = mat(0x2e8fc2, 0.3, 0.45), cap = mat(GRAPHITE, 0.5, 0.4);
  [-0.12, 0.12].forEach((x) => {
    filters.add(mesh(new THREE.CylinderGeometry(0.09, 0.09, 0.22, 28), fm, x, 0, 0));
    filters.add(mesh(new THREE.CylinderGeometry(0.095, 0.095, 0.03, 28), cap, x, 0.12, 0));
    for (let i = 0; i < 3; i++) filters.add(mesh(new THREE.TorusGeometry(0.091, 0.005, 6, 28).rotateX(Math.PI / 2), cap, x, -0.07 + i * 0.07, 0));
  });
  filters.position.set(0.1, 0.8, 0.08);
  add('filters', filters, [0.12, 0.12, 0], [-0.05, 0.42, 0.02]);

  // маслоотделитель
  const sep = new THREE.Group(), sm = mat(GRAPHITE, 0.55, 0.4);
  sep.add(mesh(new THREE.CylinderGeometry(0.14, 0.14, 0.46, 32), sm), mesh(new THREE.SphereGeometry(0.14, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2), sm, 0, 0.23, 0));
  sep.add(mesh(new THREE.CylinderGeometry(0.05, 0.05, 0.08, 16), mat(STEEL), 0, 0.38, 0));
  sep.position.set(0.58, 0.42, -0.26);
  add('separator', sep, [0, 0.38, 0], [-0.03, 0, 0.3]);

  // система охлаждения: радиатор и вентилятор
  const cool = new THREE.Group(), core = mat(0x6f8088, 0.7, 0.4), finM = mat(STEEL, 0.8, 0.3);
  cool.add(mesh(new THREE.BoxGeometry(0.08, 0.7, 0.62), core));
  for (let i = 0; i < 22; i++) cool.add(mesh(new THREE.BoxGeometry(0.1, 0.66, 0.006), finM, 0, 0, -0.29 + i * 0.0276));
  const fan = new THREE.Group(), fanM = mat(DARK, 0.3, 0.5);
  fan.add(mesh(new THREE.TorusGeometry(0.27, 0.025, 10, 48).rotateY(Math.PI / 2), fanM));
  fan.add(mesh(new THREE.CylinderGeometry(0.06, 0.06, 0.06, 20).rotateZ(Math.PI / 2), fanM));
  for (let i = 0; i < 6; i++) { const bl = mesh(new THREE.BoxGeometry(0.012, 0.22, 0.08), fanM, 0, 0, 0); bl.geometry.translate(0, 0.13, 0); bl.rotation.x = (i / 6) * Math.PI * 2; bl.rotation.y = 0.35; fan.add(bl); }
  fan.position.x = 0.1; fan.userData.fan = true; cool.add(fan);
  cool.position.set(0.5, 0.6, 0.35); cool.rotation.y = -Math.PI / 2;
  add('cooling', cool, [0, 0.36, 0], [-2.4, 0, -0.3]);

  return parts;
}

export function init(stage, { reduce = false } = {}) {
  const canvasBox = stage.querySelector('[data-c3d-canvas]');
  const svg = stage.querySelector('[data-c3d-lines]');
  const buttons = [...stage.querySelectorAll('[data-part]')];
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  canvasBox.append(renderer.domElement);

  const scene = new THREE.Scene();
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  const key = new THREE.DirectionalLight(0xffffff, 1.6); key.position.set(3, 5, 4); scene.add(key);
  const rim = new THREE.DirectionalLight(0x5fd0cd, 1.2); rim.position.set(-4, 2, -3); scene.add(rim);

  const root = new THREE.Group(); scene.add(root);
  const parts = build();
  Object.values(parts).forEach((g) => root.add(g));
  root.position.y = -0.55;
  const camera = new THREE.PerspectiveCamera(30, 1, 0.1, 50);

  // материалы узла — чтобы подсвечивать только его
  const mats = {};
  Object.entries(parts).forEach(([k, g]) => {
    mats[k] = [];
    g.traverse((o) => { if (o.isMesh) { o.material = o.material.clone(); mats[k].push(o.material); } });
  });

  let w = 1, h = 1;
  const fit = () => {
    w = canvasBox.clientWidth || 1; h = canvasBox.clientHeight || 1;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    // в узком окне отодвигаем камеру, чтобы разобранный компрессор помещался по ширине
    const dist = Math.max(6.2, 6.2 * (1.3 / camera.aspect)) * (w < 640 ? 1.22 : 1);
    camera.position.set(dist * 0.12, dist * 0.36, dist * 0.93);
    camera.lookAt(0.25, 0.1, 0);
    camera.updateProjectionMatrix();
    svg.setAttribute('viewBox', `0 0 ${w} ${h}`);
  };
  const ro = new ResizeObserver(fit); ro.observe(canvasBox); fit();

  // подписи: кнопки висят у своих узлов, линия ведёт к точке на узле
  const lines = {};
  buttons.forEach((b) => {
    const l = document.createElementNS('http://www.w3.org/2000/svg', 'line');
    const dot = document.createElementNS('http://www.w3.org/2000/svg', 'circle'); dot.setAttribute('r', '4');
    svg.append(l, dot); lines[b.dataset.part] = { l, dot, b };
  });
  const v = new THREE.Vector3();
  const place = () => {
    const sx = w / 900;
    buttons.forEach((b) => {
      const g = parts[b.dataset.part]; if (!g) return;
      v.copy(g.userData.anchor); g.localToWorld(v); v.project(camera);
      const x = (v.x * 0.5 + 0.5) * w, y = (-v.y * 0.5 + 0.5) * h;
      const lx = Math.min(w - 8, Math.max(8, x + (+b.dataset.dx || 0) * sx)), ly = Math.min(h - 20, Math.max(20, y + (+b.dataset.dy || 0) * sx));
      b.style.transform = `translate(${lx}px, ${ly}px)`;
      const L = lines[b.dataset.part];
      L.l.setAttribute('x1', x); L.l.setAttribute('y1', y); L.l.setAttribute('x2', lx); L.l.setAttribute('y2', ly);
      L.dot.setAttribute('cx', x); L.dot.setAttribute('cy', y);
    });
  };

  // наведение и выбор узла
  let active = null;
  const select = (k) => {
    if (k === active) return;
    active = k;
    Object.entries(mats).forEach(([p, list]) => list.forEach((m) => { m.emissive.setHex(p === k ? TEAL : 0); m.emissiveIntensity = p === k ? 0.45 : 0; }));
    buttons.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.part === k)));
    Object.entries(lines).forEach(([p, L]) => { L.l.classList.toggle('is-on', p === k); L.dot.classList.toggle('is-on', p === k); });
    stage.dispatchEvent(new CustomEvent('c3d:part', { detail: k }));
  };
  const ray = new THREE.Raycaster(), ptr = new THREE.Vector2();
  const pick = (ev) => {
    const r = renderer.domElement.getBoundingClientRect();
    ptr.set(((ev.clientX - r.left) / r.width) * 2 - 1, -((ev.clientY - r.top) / r.height) * 2 + 1);
    ray.setFromCamera(ptr, camera);
    const hit = ray.intersectObject(root, true)[0];
    let o = hit && hit.object;
    while (o && !(o.userData && o.userData.part)) o = o.parent;
    return o ? o.userData.part : null;
  };

  // вращение перетаскиванием (вертикальный жест остаётся прокруткой: touch-action: pan-y)
  let rotY = 0.32, targetY = 0.32, drag = null, moved = 0, hovering = false;
  const el = renderer.domElement;
  el.addEventListener('pointerdown', (ev) => { drag = ev.clientX; moved = 0; el.setPointerCapture(ev.pointerId); });
  el.addEventListener('pointermove', (ev) => {
    if (drag != null) { const dx = ev.clientX - drag; drag = ev.clientX; moved += Math.abs(dx); targetY += dx * 0.008; return; }
    if (ev.pointerType === 'mouse') { const k = pick(ev); hovering = !!k; el.style.cursor = k ? 'pointer' : 'grab'; if (k) select(k); }
  });
  el.addEventListener('pointerup', (ev) => { if (moved < 6) { const k = pick(ev); if (k) select(k); } drag = null; });
  el.addEventListener('pointerleave', () => { hovering = false; });
  buttons.forEach((b) => {
    b.addEventListener('mouseenter', () => select(b.dataset.part));
    b.addEventListener('focus', () => select(b.dataset.part));
    b.addEventListener('click', () => select(b.dataset.part));
  });

  // разлёт по прокрутке
  let target = reduce ? 1 : 0, cur = target;
  const apply = (p) => {
    const e = p * p * (3 - 2 * p);
    Object.values(parts).forEach((g) => {
      g.position.copy(g.userData.home).addScaledVector(g.userData.explode, e);
      g.children.forEach((c) => { if (c.userData.explode) { c.userData.home ??= c.position.clone(); c.position.copy(c.userData.home).addScaledVector(c.userData.explode, e); } });
    });
  };

  const clock = new THREE.Clock();
  let raf = 0, visible = false;
  const frame = () => {
    raf = 0;
    const t = clock.getElapsedTime();
    cur += (target - cur) * 0.08; apply(cur);
    if (!reduce && drag == null && !hovering) targetY += Math.sin(t * 0.35) * 0.0012;
    rotY += (targetY - rotY) * 0.1; root.rotation.y = rotY;
    if (!reduce) root.traverse((o) => { if (o.userData.spin) o.rotation.x += o.userData.spin * 0.04; if (o.userData.fan) o.rotation.x += 0.12; });
    renderer.render(scene, camera); place();
    if (visible) raf = requestAnimationFrame(frame);
  };
  const io = new IntersectionObserver(([en]) => { visible = en.isIntersecting; if (visible && !raf) raf = requestAnimationFrame(frame); }, { rootMargin: '100px' });
  io.observe(stage);
  stage.classList.add('is-3d');
  select(buttons[0] && buttons[0].dataset.part);
  apply(cur); renderer.render(scene, camera); place();

  return {
    progress(p) { target = reduce ? 1 : Math.max(0, Math.min(1, p)); },
    destroy() { io.disconnect(); ro.disconnect(); cancelAnimationFrame(raf); renderer.dispose(); pmrem.dispose(); el.remove(); },
  };
}
