// Draws the shepherd like the character sheet: flat colour, one hard shadow tone, ink outline.
// window.draw([{yaw, pitch, roll, k, at:[x,y], on:[X,D,Y], rect, persp, ink}, ...])   k = screen pixels per sheet pixel
import * as T from 'three';
import { muatGlb } from './lib/kecil.js';

const q = new URLSearchParams(location.search); export let W = +(q.get('w') || innerWidth), H = +(q.get('h') || innerHeight); export const LIVE = window.pratinjau || q.has('ringan'), RINGAN = !!(window.ringan && LIVE); /* fewer looks at the shadow pictures, for playing a scene on a weak graphics chip */ const SS = +(q.get('ss') || (LIVE ? Math.min(1.5, devicePixelRatio || 1) : W > 4000 ? 1 : 2));
const S = 0.0019; T.ColorManagement.enabled = false;
// flat colour and shadow colour, both sampled from the sheet
export const PAL = {
  kulit: [[207, 125, 70], [136, 71, 39]], rambut: [[47, 32, 26], [47, 32, 26]], serban: [[240, 210, 175], [181, 143, 105]], tali: [[168, 120, 78], [127, 90, 60]],
  terakota: [[175, 80, 49], [100, 43, 28]], nila: [[62, 58, 80], [39, 35, 51]], sabuk: [[184, 136, 84], [132, 92, 54]], sandal: [[85, 52, 37], [57, 34, 25]] };
// the woman
Object.assign(PAL, { kulit_p: [[220, 150, 102], [152, 88, 58]], toska: [[92, 148, 143], [56, 101, 104]], anggur: [[128, 62, 76], [80, 38, 54]], krem: [[238, 214, 176], [180, 148, 114]] });
// the traveller
Object.assign(PAL, { kulit_m: [[190, 113, 66], [120, 63, 37]], gandum: [[226, 203, 160], [168, 138, 100]], hijau: [[66, 96, 84], [38, 60, 58]], kunyit: [[214, 154, 68], [156, 100, 46]], bata: [[158, 68, 50], [102, 40, 36]], celana: [[112, 92, 74], [84, 66, 54]], kulit_sepatu: [[122, 74, 46], [80, 47, 33]], kulit_tas: [[142, 92, 56], [96, 59, 39]] });
// Imam As-Sarakhsi
Object.assign(PAL, { kulit_s: [[236, 178, 131], [186, 124, 104]], uban_s: [[233, 218, 204], [187, 164, 163]], putih_s: [[238, 220, 194], [180, 156, 158]], pasir_s: [[214, 173, 132], [165, 120, 115]], nila_s: [[78, 78, 106], [58, 55, 82]], nila_t: [[86, 87, 121], [64, 61, 92]], cokelat_s: [[138, 88, 62], [100, 60, 54]], sandal_s: [[143, 92, 69], [102, 62, 56]] });
// his three students
Object.assign(PAL, { hitam_s: [[64, 52, 48], [46, 36, 38]], rambut_s: [[92, 66, 53], [68, 47, 44]], krem_s: [[243, 217, 188], [192, 162, 160]], lumut_s: [[131, 124, 78], [98, 80, 82]], merah_s: [[168, 80, 66], [122, 60, 70]], abu_s: [[168, 167, 178], [130, 114, 140]], lipat_s: [[206, 192, 188], [160, 140, 150]], kelabu_s: [[99, 89, 84], [74, 62, 66]], kulit_bot_s: [[133, 87, 62], [96, 60, 52]], sol_s: [[104, 64, 48], [76, 46, 42]], gelap_s: [[120, 84, 64], [92, 62, 56]], wol_s: [[225, 187, 152], [174, 138, 132]], kuning_s: [[218, 161, 90], [168, 114, 84]], tali_s: [[207, 158, 98], [156, 112, 86]], tas_s: [[155, 98, 64], [112, 68, 58]], ikat_s: [[106, 70, 48], [78, 50, 44]], anggur_s: [[125, 40, 50], [84, 30, 54]], emas_s: [[222, 170, 82], [170, 118, 78]], hijau_s: [[78, 94, 72], [56, 62, 66]], abu_rambut_s: [[84, 78, 78], [60, 54, 60]] });
// the people of the kingdom story
Object.assign(PAL, { biru_s: [[98, 150, 196], [74, 104, 158]], linen_s: [[232, 212, 180], [180, 154, 152]], ungu_s: [[84, 58, 112], [56, 40, 86]], merah_tua_s: [[138, 44, 50], [92, 32, 56]], zaitun_s: [[138, 136, 78], [100, 88, 82]], zaitun_t: [[112, 112, 66], [82, 74, 68]], perunggu_s: [[200, 146, 82], [146, 98, 74]], perunggu_t: [[170, 116, 66], [122, 80, 64]], uban_cokelat_s: [[128, 104, 88], [96, 76, 74]], wol_cokelat_s: [[146, 108, 78], [104, 74, 72]], tudung_s: [[122, 90, 68], [84, 60, 62]], tambal_s: [[176, 140, 104], [130, 98, 92]], kulit_t: [[222, 160, 114], [170, 108, 90]], zirah_s: [[104, 72, 56], [72, 48, 50]], merah_zirah_s: [[142, 58, 52], [98, 42, 58]] });
// the king from his own sheets (raja2.py): the whole head is shapes, no pictures
Object.assign(PAL, { kulit_raja_s: [[244, 165, 118], [205, 124, 96]], hidung_raja_s: [[228, 128, 88], [190, 98, 78]], rambut_raja_s: [[99, 68, 60], [74, 50, 50]], uban_raja_s: [[186, 147, 131], [146, 110, 108]], emas_raja_s: [[225, 169, 86], [180, 126, 72]], emas_gelap_raja_s: [[198, 143, 72], [156, 106, 64]], tinta_raja_s: [[66, 36, 30], [50, 28, 28]], putih_raja_s: [[246, 222, 186], [206, 174, 158]], mulut_raja_s: [[92, 38, 34], [72, 30, 32]], jingga_raja_s: [[223, 113, 54], [172, 80, 54]], mantel_raja_s: [[101, 63, 57], [74, 46, 50]], mantel_gelap_raja_s: [[78, 47, 48], [58, 36, 42]], gading_raja_s: [[242, 214, 170], [196, 162, 142]], sepatu_raja_s: [[80, 52, 46], [60, 40, 40]] });
export const TOKOH = q.get('tokoh') || 'penggembala', UKURAN = { pemuda: .97, raja: 1.06, raja2: 1.04, pembesar: .95, pertapa: .95, tentara: 1.03, perempuan: .93, sarakhsi: .92, murid_1: 1, murid_2: .94, murid_3: .86 }[TOKOH] || 1, ART = TOKOH === 'penggembala' ? './art/' : `./art-${TOKOH}/`;
const INK = [38, 22, 20], v3 = c => new T.Vector3(...c).divideScalar(255);
// ?gaya=halus: thinner lines in a dark tone of the colour itself, lighter shadows, painted places (try-out, 2026-12-28). Without it nothing changes.
export const HALUS = q.get('gaya') === 'halus', TIPIS = HALUS ? +(q.get('tebal') || .65) : 1; const campur3 = (a, b, k) => a.map((x, i) => x + (b[i] - x) * k);
const DARI_SHEET = m => /_[st]$/.test(m);                                            // colours sampled from a sheet in the soft style: used as they are
const teduhHalus = m => HALUS && !DARI_SHEET(m) ? campur3(campur3(PAL[m][0], PAL[m][1], .66), [120, 108, 140], .10) : PAL[m][1], tintaDari = m => DARI_SHEET(m) ? { uInkC: { value: v3([78, 48, 41]) } } : HALUS && PAL[m] ? { uInkC: { value: v3(campur3(PAL[m][1].map(x => x * .50), [70, 38, 28], .35)) } } : {};

export const gl = new T.WebGLRenderer({ powerPreference: 'high-performance', antialias: true, preserveDrawingBuffer: true, alpha: false });
gl.setPixelRatio(SS); gl.setSize(W, H); gl.autoClear = false; gl.outputColorSpace = T.LinearSRGBColorSpace; document.body.append(gl.domElement);
export const scene = new T.Scene(), turn = new T.Group(), hidup = new T.Group(); scene.add(turn); turn.add(hidup);          // hidup: people, animals and things in their hands

// ---------- light: comes from the front, above, a little from the left, and stays with the camera
const SM = LIVE ? 2048 : 4096, smap = new T.WebGLRenderTarget(SM, SM, { type: T.FloatType, format: T.RedFormat, minFilter: T.NearestFilter, magFilter: T.NearestFilter });
const lcam = new T.OrthographicCamera(-1, 1, 1, -1, .1, 8);
export const NA = 12, MALAM = `uniform vec4 uApi[${NA}]; uniform float uMalam, uRApi;
// light of the fires on a spot (0 = none); n = direction of the surface
float apiDi(vec3 w, vec3 n){ float s = 0.; for (int i = 0; i < ${NA}; i++){ vec3 d = uApi[i].xyz-w; float r = length(d), a = max(0., 1.-r/uRApi); s += a*a*uApi[i].w*(.30+.70*clamp(dot(n, d/max(r, .01))*1.7+.35, 0., 1.)); } return s; }
vec3 bulanDi(vec3 c){ float l = dot(c, vec3(.3, .55, .15)); return mix(vec3(l), c, .58)*vec3(.30, .41, .66)+vec3(.012, .02, .045); }
float tepi(float d){ float w = max(fwidth(d), 1e-4)*.8; return smoothstep(-w, w, d); }
// c = colour in the moon, t = the same spot in full light: the fire makes two flat steps, like the shadows
vec3 malam(vec3 c, vec3 t, float s){ vec3 o = bulanDi(c); o = mix(o, t*vec3(.62, .47, .42), tepi(s-.075)); o = mix(o, t*vec3(1.02, .80, .56), tepi(s-.20)); return o; }`;
export const U = { uMundur: { value: 0 }, uRApi: { value: 4.3 }, uApi: { value: Array.from({ length: NA }, () => new T.Vector4(0, -99, 0, 0)) }, uMalam: { value: 0 }, uS2: { value: null }, uM2: { value: new T.Matrix4() }, uT2: { value: 1 }, uAda: { value: 0 }, uBias: { value: 1 }, uKep: { value: new T.Vector4(1, 0, 0, 0) }, uKepY: { value: new T.Vector2(0, 1) }, uL: { value: new T.Vector3(-.22, .58, 1).normalize() }, uSM: { value: smap.texture }, uLM: { value: new T.Matrix4() }, uInkC: { value: v3(INK) }, uInk: { value: 1 }, uPx: { value: 1 }, uTex: { value: 1 / SM }, uPersp: { value: 0 }, uEdge: { value: .7 }, uFL: { value: new T.Vector3(-.50, .50, .70).normalize() }, uSoft: { value: v3({ perempuan: [190, 118, 78], musafir: [159, 89, 50], sarakhsi: [210, 147, 113], murid_1: [214, 150, 110], murid_2: [214, 150, 110], murid_3: [214, 150, 110], amir: [206, 142, 104], pemuda: [214, 150, 110], raja: [214, 150, 110], pembesar: [214, 150, 110], pertapa: [214, 150, 110], tentara: [196, 132, 98] }[TOKOH] || [174, 99, 54]) } };

const SKIN_V = `#include <common>
#include <skinning_pars_vertex>
attribute vec3 _data;
varying vec3 vP, vN, vW, vWN, vD; uniform vec4 uKep; uniform vec2 uKepY;                    // uKep: a larger head, turned back to the units of the drawings
#ifdef RAHANG
uniform float uDagu;
#endif
#ifdef GESER
attribute vec3 _pos2; uniform float uGeser;
#endif
#ifdef FACE
attribute vec3 _sn; varying vec3 vSN;
#endif`;
const SKIN_M = `vec3 objectNormal = normal;
#include <skinbase_vertex>
#include <skinnormal_vertex>
vec3 transformed = position;
#ifdef GESER
transformed = mix(position, _pos2, uGeser);           // lids, eyes, brows and mouth of a modelled face
#endif
#ifdef RAHANG
{ float Y = uKep.w+(975.-position.y/0.0019-uKepY.x)/uKepY.y, D = (-position.z/0.0019-uKep.z)/uKep.x; transformed.y -= uDagu*0.0019*uKepY.y*smoothstep(132., 147., Y)*(1.-smoothstep(-36., -8., D))*(1.-RAHANG*smoothstep(163., 177., Y)); }          // the jaw goes down with the mouth
#endif
#include <skinning_vertex>
vP = position; vN = normal; vD = _data; vec4 wp = modelMatrix*vec4(transformed, 1.); vW = wp.xyz; vWN = normalize(mat3(modelMatrix)*objectNormal);
#ifdef FACE
vec3 sn = _sn;
#ifdef USE_SKINNING
sn = (bindMatrixInverse*skinMatrix*bindMatrix*vec4(sn, 0.)).xyz;
#endif
vSN = normalize(mat3(modelMatrix)*sn);
#endif`;
const NOISE = `float h3(vec3 p){ return fract(sin(dot(p, vec3(127.1, 311.7, 74.7)))*43758.5453); }
float n3(vec3 p){ vec3 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z); }`;

export const depthMat = new T.ShaderMaterial({ side: T.DoubleSide, vertexShader: `${SKIN_V}\nvoid main(){ ${SKIN_M}\n gl_Position = projectionMatrix*viewMatrix*wp; }`, fragmentShader: `void main(){ gl_FragColor = vec4(gl_FragCoord.z, 0., 0., 1.); }` });

// trousers lie under the robe: they count as a hand's breadth further away, so a raised thigh does not come through the cloth
const DALAM = (n, m = '') => m === 'sepatu_raja_s' || (m === 'sol_s' && /_raja$/.test(n)) ? ' { vec4 z_ = projectionMatrix*vec4(mv.xy, mv.z-.20, 1.); gl_Position.z = z_.z/z_.w*gl_Position.w; }' /* boots under a robe to the floor */ : /^celana/.test(n) ? ` { vec4 z_ = projectionMatrix*vec4(mv.xy, mv.z-.09${DARI_SHEET(m) ? '*smoothstep(.42, .52, position.y)' : ''}, 1.); gl_Position.z = z_.z/z_.w*gl_Position.w; }` : '';            // trousers that show below a short robe: only the thighs lie further away
const DI_KEPALA = n => /^(kepala|telinga|rambut|janggut|kumis|serban|kopiah|topi)/.test(n), kepBesar = (n, m) => m.kep && DI_KEPALA(n) ? m.kep : {}, tanpaKep = ({ kep, ...m }) => m;
const RAHANG = n => ({ kepala: '1.', janggut: '0.' })[n];
export function inkMat(width, name = '', milik = {}, mat = '') {
  return new T.ShaderMaterial({ side: T.BackSide, defines: RAHANG(name) ? { RAHANG: RAHANG(name) } : {}, uniforms: { ...U, ...tanpaKep(milik), ...kepBesar(name, milik), ...tintaDari(mat), uW: { value: width } }, vertexShader: `${SKIN_V}\n${NOISE}
uniform float uInk, uPx, uPersp, uW;
void main(){ ${SKIN_M}
 vec4 mv = viewMatrix*wp; vec3 n = normalize(mat3(viewMatrix)*vWN);
 float px = mix(1., -mv.z*uPersp, step(1e-6, uPersp))*uPx;                                   // metres on one screen pixel
 float t = uInk*uW*_data.z*(.72+.56*n3(position/${S.toFixed(4)}*.022));                      // the line gets thicker and thinner
 t *= mix(1., .12, step(.5, _data.y));                                                     // the inside of the cloth has no thick line: it would show through
 mv.xyz += n*t*px; mv.z -= .03*step(.5, _data.y); gl_Position = projectionMatrix*mv;${DALAM(name, mat)} }`,
    fragmentShader: `uniform vec3 uInkC; void main(){ gl_FragColor = vec4(uInkC, 1.); }` });
}

const blank = new T.DataTexture(new Uint8Array([0, 0, 0, 255]), 1, 1); blank.needsUpdate = true;
const clear = new T.DataTexture(new Uint8Array([0, 0, 0, 0]), 1, 1); clear.needsUpdate = true;
export function fillMat(name, mat, art, milik = {}) {
  const u = { ...U, ...tanpaKep(milik), ...kepBesar(name, milik), ...tintaDari(mat), uTipis: { value: HALUS ? .22 : 0 }, uA: { value: v3(PAL[mat][0]) }, uB: { value: v3(teduhHalus(mat)) }, uHair: milik.uHair || { value: v3(PAL.rambut[0]) }, uHairB: milik.uHairB || { value: v3(PAL.rambut[1]) } }, def = {};
  for (const s of ['front', 'side', 'back']) { const a = art?.[s]; u['t_' + s] = { value: a ? a.tex : blank }; u['r_' + s] = { value: new T.Vector4(...(a ? a.rect : [0, 0, 1, 1])) }; }
  if (name === 'kepala') { def.FACE = 1; def.BENTUK = !HALUS ? '.17' : DARI_SHEET(mat) ? (+(q.get('bentuk') || -9)).toFixed(2) : '.02'; def.RAHANG = RAHANG(name); u.tFace = { value: art?.face?.tex || clear }; u.rFace = { value: new T.Vector4(...(art?.face?.rect || [0, 0, 1, 1])) }; }
  if (name === 'janggut') def.RAHANG = RAHANG(name);
  if (/telinga|kaki/.test(name) || /^uban_s/.test(mat)) def.FREE = 1;                                           // ears and legs: only drawn shadows
  const rd = { serban: '70., 45., 35.', tunik: '105., 85., 0.', rompi: '88., 72., 0.', hijab: '78., 62., 8.', gaun: '105., 85., 0.' }[name.replace(/_bawah$/, '')]; def.SIDE = '.72'; if (rd) { def.ROUND = `vec3(${rd})`; def.SIDE = '.81'; }
  return new T.ShaderMaterial({ defines: def, uniforms: u, vertexShader: `${SKIN_V}\nvoid main(){ ${SKIN_M}\n vec4 mv = viewMatrix*wp; gl_Position = projectionMatrix*mv;${DALAM(name, mat)} }`,
    fragmentShader: `
uniform vec3 uL, uA, uB, uInkC, uHair, uHairB; uniform sampler2D uSM, t_front, t_side, t_back; uniform vec4 r_front, r_side, r_back; uniform mat4 uLM, uM2; uniform sampler2D uS2; uniform vec4 uKep; uniform vec2 uKepY; uniform float uTipis, uTex, uEdge, uT2, uAda, uBias;
#ifdef FACE
uniform sampler2D tFace, tMulut; uniform vec4 rFace, rMulut; uniform float uBicara; varying vec3 vSN; uniform vec3 uFL, uSoft;
#endif
varying vec3 vP, vN, vW, vWN, vD;
// art pictures: R = ink line, G = shadow shape, B = beard; stored as distance to the edge, .5 = on the edge, 1 step = 1/32 sheet pixel
${MALAM}
vec3 art(sampler2D t, vec4 r, vec2 p){ vec2 u = (p-r.xy)/r.zw; if (any(lessThan(u, vec2(0.)))||any(greaterThan(u, vec2(1.)))) return vec3(-4.); return (texture2D(t, vec2(u.x, 1.-u.y)).rgb*255.-128.)/32.; }
float cut(float d){ float w = max(fwidth(d), 1e-4)*.7; return smoothstep(-w, w, d); }
// shade of the set on him (tree, tent)
float teduh(vec3 w){ if (uAda < .5) return 0.; vec3 p = (uM2*vec4(w, 1.)).xyz*.5+.5; if (any(lessThan(p.xy, vec2(.01)))||any(greaterThan(p.xy, vec2(.99)))) return 0.; float s = 0.; for (int j = -1; j < 2; j++) for (int i = -1; i < 2; i++) s += step(texture2DLodEXT(uS2, p.xy+vec2(i, j)*uT2*1.5, 0.).r, p.z-.0005); return smoothstep(.4, .6, s/9.); }
float lit(vec3 w, vec3 n){
  vec4 c = uLM*vec4(w+n*.0030*uBias, 1.); vec3 p = c.xyz*.5+.5; float s = 0.;
  vec2 f = p.xy/uTex-.5, b = floor(f); f -= b;
${RINGAN ? `  float h[4]; for (int i = 0; i < 4; i++) h[i] = step(p.z-.00018, texture2D(uSM, (b+vec2(i%2, i/2)+.5)*uTex).r); return mix(mix(h[0], h[1], f.x), mix(h[2], h[3], f.x), f.y);` : ''}
  float g[25];
  for (int j = 0; j < 5; j++) for (int i = 0; i < 5; i++) g[j*5+i] = step(p.z-.00018, texture2D(uSM, (b+vec2(i-2, j-2)+.5)*uTex).r);
  for (int j = 0; j < 4; j++) for (int i = 0; i < 4; i++) s += mix(mix(g[j*5+i], g[j*5+i+1], f.x), mix(g[j*5+i+5], g[j*5+i+6], f.x), f.y);
  return s/16.; }
void main(){
  vec3 P = vec3(vP.x, -vP.z, -vP.y)/${S.toFixed(4)}+vec3(0., 0., 975.); P = vec3(P.x/uKep.x+uKep.y, (P.y-uKep.z)/uKep.x, uKep.w+(P.z-uKepY.x)/uKepY.y);              // back to sheet pixels: X, D, Y
  vec3 n = normalize(vN), wn = normalize(vWN); float X = P.x, D = P.y, Y = P.z;
  float nf = n.z, ns = abs(n.x);                                                       // how much this spot faces front / side
#ifdef ROUND
  { vec2 q = vec2(X, D-ROUND.z)/ROUND.xy; q /= max(length(q), 1e-4); ns = abs(q.x); nf = -q.y; }      // cloth: judged by the place round the body, so folds do not mix the drawings
#endif
  vec3 af = art(t_front, r_front, vec2(X, Y)), ab = art(t_back, r_back, vec2(-X, Y)), as = art(t_side, r_side, vec2(D, Y));
  vec3 a = ns > SIDE ? as : (nf > 0. ? af : ab);
  float ink = cut(a.r-uTipis), sh = cut(a.g);
  ink = max(ink, cut(uEdge-abs(vD.x))*step(abs(vD.x), 20.)*min(1., 2.*uEdge/max(fwidth(vD.x), 1e-4)));
  float L = lit(vW, wn), sd = smoothstep(.55, .45, L);
  float nl = dot(wn, uL); sd = max(sd, cut((-.02-nl)*8.)); sd = max(sd, teduh(vW));
  sh = max(sh, smoothstep(.45, .55, vD.y));
#ifdef FACE
  float w = max(smoothstep(.85, .955, ns), step(n.y, -.5));
  float beard = mix(nf > -.1 ? af.b : -4., as.b, w); beard = cut(beard)*step(-.5, vD.y);
  float face = step(D, -9.)*step(-.5, vD.y);                             // the face itself stays free of cast shadows
  float form = cut((BENTUK-dot(normalize(vSN), uFL))*12.);                                 // side planes, side of the nose, under the nose
  float soft = max(form, sd)*face, jt = sd; sd *= 1.-face; 
  vec3 c = mix(mix(uA, uSoft, soft), uB, max(sh, sd));
  vec2 uv = (vec2(X, Y)-rFace.xy)/rFace.zw; vec4 fc = vec4(0.);
  if (nf > .02 && uv.x > 0. && uv.x < 1. && uv.y > 0. && uv.y < 1.) fc = texture2D(tFace, vec2(uv.x, 1.-uv.y));
  { vec2 um = (vec2(X, Y)-rMulut.xy)/rMulut.zw; vec4 mc = texture2D(tMulut, vec2(um.x, 1.-um.y)); if (uBicara > .5 && Y > 124.6) fc = nf > .02 && um.x > 0. && um.x < 1. && um.y < 1. ? mc : vec4(0.); }          // while talking the mouth is a picture of its own
  c = mix(c, mix(uHair, uHairB, jt), beard); c = mix(c, uInkC, ink); c = c*(1.-fc.a)+fc.rgb;
  if (uMalam > 0.) c = mix(c, malam(c*1.35, c, apiDi(vW, normalize(mix(wn, vSN, .6)))), uMalam);
  gl_FragColor = vec4(c, 1.);
#else
#ifdef FREE
  sd = 0.;
#endif
  vec3 c = mix(mix(uA, uB, max(sh, sd)), uInkC, ink); if (uMalam > 0.) c = mix(c, malam(c*1.35, mix(mix(uA, uB, sh), uInkC, ink), apiDi(vW, wn)), uMalam);
  gl_FragColor = vec4(c, 1.);
#endif
}` });
}

// ---------- load
const tex = (url, prem) => new Promise((ok, no) => new T.TextureLoader().load(url, t => { t.colorSpace = T.NoColorSpace; t.anisotropy = 16; t.premultiplyAlpha = !!prem; t.generateMipmaps = true; t.minFilter = T.LinearMipmapLinearFilter; t.needsUpdate = true; ok(t); }, undefined, no));
const SOFT = { perempuan: [190, 118, 78], musafir: [159, 89, 50], sarakhsi: [210, 147, 113], murid_1: [214, 150, 110], murid_2: [214, 150, 110], murid_3: [214, 150, 110], amir: [206, 142, 104], pemuda: [214, 150, 110], raja: [214, 150, 110], pembesar: [214, 150, 110], pertapa: [214, 150, 110], tentara: [196, 132, 98] }, TINGGI = { pemuda: .97, raja: 1.06, raja2: 1.04, pembesar: .95, pertapa: .95, tentara: 1.03, perempuan: .93, sarakhsi: .92, murid_2: .94, murid_3: .86 }, JANGGUT = { raja: 'hitam_s', pembesar: 'uban_cokelat_s', pertapa: 'uban_s', tentara: 'hitam_s', sarakhsi: 'uban_s', murid_1: 'hitam_s', murid_2: 'rambut_s' }, KEPALA = { pemuda: [1.06, 3.2, 17, 101, 103, 1.10], raja: [1.22, 3.2, 15, 101, 97, 1.16], pembesar: [1.24, 3.2, 17, 101, 101, 1.14], pertapa: [1.06, 3.2, 10, 101, 94, 1.18], tentara: [1.10, 3.2, 12, 101, 95, 1.14], sarakhsi: [1.38, 3.2, 6, 101, 101.5, 1.38], murid_1: [1, 3.2, 9, 101, 91, 1.15], murid_2: [1.25, 3.2, 17, 101, 100.6, 1.2], murid_3: [1.12, 3.2, 20, 101, 114.4, 1.02], amir: [1.2, 3.2, 8, 101, 88, 1.2] };            // KEPALA: the head is modelled larger; size, sideways, depth, height before and after, size in height (besar() in sarakhsi.py, KEP in murid_N.py)
// one person: model, drawings, bones. Several can stand in one picture; each has an own face and mouth.
export async function muatOrang(nama) {
  const ART = nama === 'penggembala' ? './art/' : `./art-${nama}/`, UKURAN = TINGGI[nama] || 1, parts = {}, bones = {}, milik = { uSoft: { value: v3(SOFT[nama] || [174, 99, 54]) }, uDagu: { value: 0 }, uBicara: { value: 0 }, tMulut: { value: clear }, rMulut: { value: new T.Vector4(0, 0, 1, 1) } }; if (KEPALA[nama]) { const [k, x, d, y, y1, ky] = KEPALA[nama]; milik.kep = { uKep: { value: new T.Vector4(k, x, d, y) }, uKepY: { value: new T.Vector2(y1, ky) } }; } if (JANGGUT[nama]) [milik.uHair, milik.uHairB] = PAL[JANGGUT[nama]].map((c, i, a) => DARI_SHEET(JANGGUT[nama]) ? a[0] : c).map(c => ({ value: v3(c) }));
  const J = q.has('noart') ? {} : await fetch(ART + 'art.json').then(r => r.ok ? r.json() : {}).catch(() => ({})), art = {};
  await Promise.all(Object.entries(J).flatMap(([p, o]) => Object.entries(o).map(async ([s, a]) => { (art[p] ||= {})[s] = { tex: await tex(ART + a.file, s === 'face' || p === 'muka'), rect: a.rect }; })));
  const JM = q.has('noart') ? null : await fetch(ART + 'mulut.json').then(r => r.ok ? r.json() : null).catch(() => null), mulut = {}; if (JM) { await Promise.all(JM.nama.map(async n => { mulut[n] = await tex(ART + `mulut_${n}.png`, true); })); milik.rMulut.value.set(...JM.rect); }
  const g = await muatGlb(`./${nama}.glb`), rig = g.scene; hidup.add(rig); rig.scale.setScalar(UKURAN);
  const L = []; g.scene.traverse(o => { if (o.isMesh) L.push(o); });
  const thin = { rambut: .8, telinga_L: .85, telinga_R: .85, tali_kepala: .95 };
  const geser = { kedip: { value: 0 }, alis: { value: 0 }, mulut: { value: 0 }, lirik: { value: 0 } }; let modelan = false; const pasangGeser = (M, g) => { M.defines = { ...M.defines, GESER: 1 }; M.uniforms.uGeser = geser[g]; };
  for (const o of L) {
    const name = o.name, m = o.material.name, gs = o.geometry.attributes._pos2 && Object.keys(geser).find(k => name.includes('_' + k)); o.frustumCulled = false; o.material = fillMat(name, m, art[name] || art[name.replace(/_([LR]|bawah)$/, '')], milik); parts[name] = o; o.renderOrder = -2; if (gs) { modelan = true; pasangGeser(o.material, gs); } if (/_raja_s$/.test(m) && !/_ink$/.test(name) && !/^(mantel|jubah)$|^(tangan|sepatu)_/.test(name)) continue;
    const k = o.clone(); k.material = inkMat(thin[name] ?? 1, name, milik, m); k.userData.ink = 1; if (o.isSkinnedMesh) k.bind(o.skeleton, o.bindMatrix); o.parent.add(k); k.frustumCulled = false; if (gs) pasangGeser(k.material, gs); if (/_raja_s$/.test(m) && /_tepi/.test(name)) { o.removeFromParent(); delete parts[name]; }
  }
  rig.traverse(o => { if (o.isBone) bones[o.name] = o; }); // sitting: the skirt, legs and shoes make place for a lap (pangku.py)
  const kain = []; rig.traverse(o => { if (o.isMesh) { const p = /^pangku/.test(o.name), b = /_bawah$|^(kaki|sandal|sepatu|sol|celana|simpul)/.test(o.name); if (p || b) kain.push([o, p]); } }); const adaPangku = kain.some(k => k[1]), duduk = (y, copot = 0) => { for (const [o] of kain) if (/^sandal/.test(o.name)) { o.userData.sembunyi = !!copot; o.visible = !copot; } if (adaPangku) for (const [o, p] of kain) { o.userData.sembunyi = p ? !y : !!y || (copot && /^sandal/.test(o.name)); o.visible = !o.userData.sembunyi; } if (parts.rompi_bawah && !adaPangku) { parts.rompi_bawah.userData.sembunyi = y === 2; rig.traverse(o => { if (/^rompi_bawah/.test(o.name)) { o.userData.sembunyi = y === 2; o.visible = y !== 2; } }); } }; duduk(false);
  if (modelan) { // expressions of a modelled face: brows (1 = up, minus = down), lids (1 = shut, minus = wide open), mouth 0..1
    const RAUT = { calm: [0, 0], tenang: [.15, .08], senyum: [.35, .05], ketawa: [.6, .35], sedih: [.7, .3], lirih: [.5, .3], lelah: [.3, .5], kaget: [1.25, -.35], marah: [-.45, .12], mikir: [.45, .1], buta: [.2, .8], baca: [.1, .45], kedip: [.1, 1] }, HURUF = { a: 1, o: .8, e: .6, u: .5, i: .4, k: .22, diam: 0 };
    return { nama, rig, bones, parts, duduk, ukuran: UKURAN, geser, punya: n => n.replace(/_merem$/, '') in RAUT, muka: n => { const r = RAUT[n.replace(/_merem$/, '')] || RAUT.calm; geser.alis.value = r[0]; geser.kedip.value = /_merem$/.test(n) ? 1 : r[1]; }, mulut: n => { geser.mulut.value = n ? HURUF[n.split('_').pop()] ?? 0 : 0; } };
  }
  return { nama, rig, bones, parts, duduk, ukuran: UKURAN, punya: n => !!art.muka?.[n], muka: n => { parts.kepala.material.uniforms.tFace.value = (art.muka[n] || art.muka[/_merem$/.test(n) ? 'calm_merem' : 'calm']).tex; },      // change the expression
    // mulut('senyum_a', 2.5) = talking mouth and how far the jaw is down (sheet pixels); mulut(null, 1) = the mouth of the expression
    mulut: (n, dagu = 0) => { const t = n && mulut[n]; milik.uBicara.value = t ? 1 : 0; if (t) milik.tMulut.value = t; milik.uDagu.value = dagu; } };
}
export let utama, parts, rig, bones;
try { utama = await muatOrang(TOKOH); ({ parts, rig, bones } = utama); window.muka = utama.muka; } catch (e) { window.failed = String(e.stack || e); throw e; }
window.bones = bones; window.parts = parts;

const off = new T.Vector3(), LAMPU = U.uL.value.clone();
export function size(w, h) { W = w; H = h; gl.setSize(w, h); }
window.draw = (views, bg = 0xcccccd, wipe = true) => {
  gl.setRenderTarget(null); gl.setScissorTest(false); gl.setViewport(0, 0, W, H); gl.setClearColor(bg, 1); if (wipe) gl.clear();
  for (const v of views) {
    const { yaw = 0, pitch = 0, roll = 0, k = 1, at = [W / 2, H / 2], on = [0, 0, 500], persp = 0, ink = 1 } = v, [rx, ry, rw, rh] = v.rect || [0, 0, W, H];
    turn.position.set(0, 0, 0); turn.rotation.set(0, 0, 0); off.set(on[0] * S, (975 - on[2]) * S * UKURAN, -on[1] * S);                       // a smaller person: the same number still means the same part of the body
    const M = new T.Matrix4().makeRotationZ(roll * Math.PI / 180).multiply(new T.Matrix4().makeRotationX(pitch * Math.PI / 180)).multiply(new T.Matrix4().makeRotationY(yaw * Math.PI / 180)).multiply(new T.Matrix4().makeTranslation(-off.x, -off.y, -off.z));
    turn.matrixAutoUpdate = false; turn.matrix.copy(M); turn.updateMatrixWorld(true);
    // shadow picture; with the set (latar: 1) the sun stands still in the set
    const Z = v.latar && window.latarSiap; if (window.latar) window.latar.visible = false; if (Z) { window.latar.visible = true; window.bayangLatar(M, v); window.latar.visible = false; } else U.uL.value.copy(LAMPU);
    const R = v.lebar || 1.15; U.uBias.value = Math.max(1, R / 1.15 * 4096 / SM * .8); lcam.left = lcam.bottom = -R; lcam.right = lcam.top = R; const o_ = v.dia || on, mid = new T.Vector3(o_[0] * S, (975 - 500) * S + (v.dia ? v.dia[2] * S : 0), -o_[1] * S).applyMatrix4(M);
    lcam.position.copy(mid).addScaledVector(U.uL.value, 4); lcam.up.set(0, 1, 0); lcam.lookAt(mid); lcam.updateProjectionMatrix(); lcam.updateMatrixWorld(); U.uLM.value.multiplyMatrices(lcam.projectionMatrix, lcam.matrixWorldInverse);
    scene.traverse(o => { if (o.userData.ink || /^celana/.test(o.name)) o.visible = false; }); scene.overrideMaterial = depthMat; gl.setScissorTest(false); gl.setRenderTarget(smap); gl.setClearColor(0xffffff, 1); gl.clear(); gl.render(scene, lcam); gl.setRenderTarget(null); scene.overrideMaterial = null;
    scene.traverse(o => { if (o.userData.ink || /^celana/.test(o.name)) o.visible = !o.userData.sembunyi; });
    // picture
    U.uAda.value = Z ? 1 : 0; if (!Z) U.uMalam.value = 0; if (Z) window.latar.visible = true;
    const m = S / k; let cam, l = (rx - at[0]) * m, r = (rx + rw - at[0]) * m, t = (at[1] - ry) * m, b = (at[1] - ry - rh) * m;
    if (persp) { const z = persp, n = v.potong ? Math.max(z * .2, z - v.potong) : z * .2, f = n / z; cam = new T.PerspectiveCamera(); cam.projectionMatrix.makePerspective(l * f, r * f, t * f, b * f, n, Z ? 420 : z + 4); cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert(); cam.position.z = z; U.uPersp.value = 1 / z; U.uMundur.value = Math.max(0, z - 14); }
    else { cam = new T.OrthographicCamera(l, r, t, b, .1, 10); cam.position.z = 5; cam.updateProjectionMatrix(); U.uPersp.value = 0; }
    cam.updateMatrixWorld(); U.uPx.value = m; U.uInk.value = ink * TIPIS; U.uEdge.value = .42 * ink * TIPIS / k;
    gl.setViewport(rx, H - ry - rh, rw, rh); gl.setScissor(rx, H - ry - rh, rw, rh); gl.setScissorTest(true); gl.setClearColor(bg, 1); gl.clear(); gl.render(scene, cam);
  }
  gl.setScissorTest(false); gl.getContext().finish(); return true;
};
// the four pictures of the sheet, at the same places
window.sheet = (z = 1, show = 'afsb', bg) => { const p = (a) => a.map(v => v * z), V = [];
  if (show.includes('a')) V.push({ yaw: 29, pitch: 4, roll: -5, k: 2.86 * z, on: [2, -57, 163], at: p([376, 520]), rect: p([0, 0, 535, 1024]), ink: 3.08 * z, persp: 6 });
  if (show.includes('f')) V.push({ yaw: 0, k: z, on: [0, 0, 500], at: p([707, 500]), rect: p([535, 0, 365, 1024]), ink: 1.9 * z });
  if (show.includes('s')) V.push({ yaw: -90, k: z, on: [0, 0, 500], at: p([1020, 500]), rect: p([900, 0, 235, 1024]), ink: 1.9 * z });
  if (show.includes('b')) V.push({ yaw: 180, k: z, on: [0, 0, 500], at: p([1341, 500]), rect: p([1135, 0, 401, 1024]), ink: 1.9 * z });
  return draw(V, bg); };
// turntable: t 0..1 = one full turn, starting and ending three-quarter front
window.turnFrame = t => draw([{ yaw: 25 - 360 * t, pitch: 3, k: 1.8, on: [0, 0, 505], at: [W / 2, H * .5], ink: 3.2, persp: 7 }]);
window.ready = !window.tunggu; if (!q.has('shoot') && !window.pratinjau) { const f = t => { draw([{ yaw: t * .06, k: H / 1080, on: [0, 0, 505], ink: 1.9 * H / 1080, persp: 6 }]); requestAnimationFrame(f); }; requestAnimationFrame(f); }
