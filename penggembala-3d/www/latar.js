// The pasture round the shepherd, drawn with the same rules: flat colour, one hard shadow, ink line. The sun stands still in the set.
//   await pasang('./padang.glb')   then draw([{..., latar: 1, persp: 9}])
import * as T from 'three';
import { muatGlb } from './lib/kecil.js';
import { U, gl, scene, turn, depthMat, LIVE, hidup, RINGAN, NA, MALAM, HALUS } from './view.js';

// lit, shadow, second colour (stripes, bare earth), its shadow
const W = { tanah: ['c9bd7c', '97945d', 'e2c594', 'b08d66'], rumput: ['b3b06a', '80854c'], batu: ['d3c5aa', '95857a'], dalam: ['5a4a45', '4a3b39'], air: ['6f9c9a', '4c7477'], batang: ['94755a', '604838'], daun: ['8f9f62', '58704b'], semak: ['a0a676', '6c7a55'],
  kayu: ['a57e55', '6d4e38'], tali: ['cfae7c', '94744f'], kulit_ember: ['8a5a3a', '593829'], gerabah: ['c98556', '8c5338'], tenda: ['6f5a55', '483a3b', 'd8c09a', '94806c'], karung: ['cbb088', '927859'], tikar: ['8f4a3c', '5f3330', 'd9bd8c', '94795c'], arang: ['4a3a35', '33272a'], besi: ['655c58', '3d3638'],
  pohon_jauh: ['93a072', '708560'], bukit1: ['bfbb82', '98a071'], bukit2: ['b4c19c', '97ab90'], bukit3: ['afc6c0', '9ab5b5'], awan: ['f8f1de', 'd6dfda'], garis: ['261614', '261614'], garis_lubang: ['261614', '261614'], garis_pasir: ['261614', '261614'] };
// other places: only what differs from the pasture. surya = direction of the sun, R / z = size and middle of the shadow picture, langit = sky from the horizon up
const TEMPAT = {
  padang: { bulan: [.115, .315, -.95], surya: [-.52, .74, .50], R: 12.5, z: -2.5, kabut: 'c9dcd6', langit: [[.886, .925, .867], [.655, .831, .851], [.435, .690, .776]], W: {}, tinta: {} },
  gurun: { bulan: [-.02, .45, -.89], surya: [-.64, .60, .48], R: 18.5, z: -4.5, kabut: 'efdcbc', langit: [[.985, .905, .755], [.835, .880, .815], [.455, .700, .765]], tinta: { garis_pasir: 'c39a69', bukit1: '9a6c48', bukit2: '7a4c3a', bukit3: '7d6058', rumput: '6b5228', semak: '4a4628', daun: '2e301c' },
    W: { tanah: ['e8c78f', 'ba9268', 'f1d8aa', 'c5a077'], batu: ['dcc09a', '9c7d62'], batu_dalam: ['a98b70', '7c614e'], batu_gelap: ['6d5647', '54413a'], tebing: ['d18c5b', '965a42', 'b87149', '834b39'], lumpur: ['a97c55', '80593f'], batang: ['9c7b60', '624838'], ranting: ['96714f', '66493a'], daun: ['a9a55c', '6f7845'], semak: ['b5a66a', '83794c'], rumput: ['cdac62', '9a7c45'], bukit1: ['e6c18a', 'c79c6c'], bukit2: ['d3a07a', 'b5806a'], bukit3: ['c9a797', 'b0948d'], awan: ['fdf3dc', 'ecdcc4'], tikar: ['3f6470', '2b4350', 'd9bd8c', '94795c'] } } };
// painted places (?gaya=halus): fresher greens, blue distance, shadows with colour in them
const LUKIS = { padang: { kabut: 'c3dbe6', langit: [[.86, .93, .93], [.55, .78, .90], [.25, .53, .79]], W: { tanah: ['a6b46c', '6f8d63', 'd9c49c', 'a99a8c'], rumput: ['9fb465', '6a8c57'], batu: ['d2cdbd', '97a0aa'], batang: ['94795f', '65594f'], daun: ['89a95a', '4b7350'], semak: ['8fab66', '587f5c'], kayu: ['ad8a63', '7b685c'], bukit1: ['a4c07a', '7fa676'], bukit2: ['98bd9c', '7ba69a'], bukit3: ['9cbdd0', '86a9c4'], pohon_jauh: ['7ba262', '567f5c'], gerabah: ['cf9068', '98695a'], tenda: ['7d6863', '564c57', 'dcc8a6', 'a3958c'] } } };
// places of the well story: sumur (and sumur_potong, the same place cut open), fergana, meja. Made for the soft style only
const LS = [[.87, .93, .92], [.56, .79, .90], [.26, .54, .79]], HIJAU = { rumput: ['a2b56c', '6c8c5c'], batang: ['94795f', '65594f'], daun: ['8bab60', '4c7554'], semak: ['8fab68', '587f5e'], bukit1: ['a3bd7e', '7fa37a'], bukit2: ['9bbca2', '7da59c'], bukit3: ['a9c3d6', '8daac6'], kayu: ['ad8a63', '7b685c'], tali: ['d3b482', '9c8272'], gerabah: ['cf9068', '98695a'], garis_pasir: ['b59a7c', 'b59a7c'] };
Object.assign(TEMPAT, {
  sumur: { bulan: [-.30, .42, -.86], surya: [-.04, .995, .06], R: 9, z: -1.2, kabut: 'c6dce4', langit: LS, tinta: {}, W: { ...HIJAU, tanah: ['a9b572', '738f68', 'd9c4a0', 'a9998f'], batu: ['d0c6b6', '9298a8'], batu_dalam: ['b5a797', '716f86'], batu_gelap: ['a09284', '5d5c74'], dalam: ['4b4553', '3b3846'], lantai: ['d3b78f', '77707e'], lapis1: ['93745a', '6b5750'], lapis2: ['c89f73', '8f7468'], lapis3: ['b18b69', '7c665f'], lapis4: ['967560', '685654'], bata: ['dcc199', 'a4918f'], tikar: ['c9ad7c', '80728a', 'a65c48', '6a4a5c'] } },
  fergana: { bulan: [-.30, .42, -.86], surya: [-.42, .80, .42], R: 10, z: -.6, kabut: 'c6dce4', langit: LS, tinta: {}, W: { ...HIJAU, tanah: ['a9b572', '738f68', 'd9c4a0', 'a9998f'], ubin: ['dcc7a6', 'ab9a96'], plester: ['efe0c6', 'b9a9ae'], kayu: ['a9784f', '74544c'], ceruk: ['c9b69c', '94858c'], permadani: ['a8493e', '743743', 'ecd3a4', 'a58c86'], bantal: ['5d6f94', '434a6c'], delima: ['c9483c', '8c3440'], buku1: ['7c3f3a', '562f38'], buku2: ['47615a', '334547'], buku3: ['b58a4c', '80624c'], garis_pasir: ['c3ab8e', 'c3ab8e'] } },
  meja: { bulan: [-.30, .42, -.86], surya: [-.46, .72, .52], R: 2.6, z: -.2, kabut: 'c6dce4', langit: LS, tinta: {}, garis: { garis_tinta: '4a3a34', garis_merah: 'b5533f', garis_emas: 'd9b36a', garis_pasir: 'a67c55' }, W: { ...HIJAU, lantai_kayu: ['a88563', '776158'], meja_kayu: ['c0905f', '876453'], kertas: ['f3e6c9', 'c2ae9e'], kertas_tepi: ['e2cfa8', 'ad9786'], sampul: ['7a3f38', '532d36'], pita: ['b5402f', '7c2d33'], buku1: ['2f5650', '223c42'], buku2: ['7c3f3a', '562f38'], buku3: ['4a5c80', '353f5c'], kaca: ['dfe8e6', 'a9bac0'], teh: ['b5622c', '86472c'], piring: ['f4eee2', 'bcb2b4'], lampu: ['4d5f62', '364449'], besi: ['5d5552', '3e393d'], dinding: ['ece0cb', 'bdb0b2'], kusen: ['f5efe2', 'c0b5b6'], gorden: ['cfd6c4', '99a4a2'], garis_tinta: ['4a3a34', '4a3a34'], garis_merah: ['b5533f', 'b5533f'], garis_emas: ['d9b36a', 'd9b36a'] } } });
TEMPAT.sumur_potong = TEMPAT.sumur;
// the throne hall of the kingdom story (istana.py): dark violet shade, hard sun from high windows, fires that burn by day too
TEMPAT.istana = { bulan: [-.72, .62, .25], surya: [-.72, .62, .25], R: 12, z: 0, kabut: 'cfdde2', langit: LS, tinta: {}, angin: 1, kain: [5.3, .30], apiSiang: 1, rApi: 5.2, garis: { garis_emas: 'e9bd62', garis_pasir: '8f7478' },
  melayang: [{ j: 0, n: 220, k: [-.8, 2.0, -.6, 2.6, 2.0, 6.5], u: [.005, .010], w: [1, .93, .76, .8], m: .3 }, ...[[-1.36, -4.55], [1.36, -4.55], [-1.36, 5.3], [1.36, 5.3]].map(([x, z]) => ({ j: 4, n: 12, k: [x, 1.75, z, .10, .75, .10], u: [.006, .006], w: [1, .70, .30, 1] }))],
  W: { ...TEMPAT.sumur.W, ubin: ['e4c79c', '7b667c'], plester: ['ecd2a8', '846b80'], merah_d: ['b04a3a', '64344a'], tiang: ['f0dcb8', '917a8c'], emas: ['efbf5e', '9c6a48'], pita: ['e8cf9e', '806a7e', '3f6a86', '3c4668'], batu: ['dccbb0', '7c6c86'], kayu: ['a06c44', '573d4a'], permadani: ['b8402f', '6a2a40', 'eccf96', '927684'], kain1: ['8a2a3a', '561f3c', 'eab95a', '94664c'], kain2: ['55407e', '362c58', 'eab95a', '94664c'], relung: ['5d4a72', '40345a'], bantal: ['55407e', '362c58'], delima: ['cf4a3a', '8a3444'], besi: ['8b8794', '4d4a62'], arang: ['3c3038', '2c2430'], gerabah: ['c67f52', '7c4c50'], daun: ['86ab58', '42644f'], bata: ['e6cb9c', 'ab947f'] } };
// try-out 2026-12-29: the same well, dressed; the sun comes in at a slant, dust floats in the light
TEMPAT.sumur_ramai = { ...TEMPAT.sumur, surya: [-.13, .97, .175], sinar: 1.7, angin: 1, rApi: 2.4, melayang: [{ j: 0, n: 170, sinar: 1, u: [.004, .010], w: [1, .96, .82, .85], m: .2 }, { j: 1, n: 7, k: [0, -2.1, -.45, .7, 2.0, .35], u: [.022, .012], w: [.64, .70, .34, 1], m: .8 }, { j: 2, n: 14, k: [0, -3.2, -.5, 1.0, .8, .4], u: [.034, .020], w: [1, .90, .46, 1], malam: 1 }, { j: 4, n: 12, k: [-.36, -4.02, -.16, .05, 1.1, .05], u: [.004, .004], w: [1, .66, .28, 1], malam: 1 }], W: { ...TEMPAT.sumur.W, semak: ['8fae5e', '4f6f5c'], rumput: ['9ab563', '56765a'], batu_dalam: ['cdb99a', '79758f'], batu_gelap: ['c9b08c', '625f7c'], lantai: ['e6c994', '7c7284'] } };
// the mouth of the well, dressed: lower sun, so that tree and walls throw shadows
TEMPAT.sumur_mulut = { ...TEMPAT.sumur, surya: [-.50, .76, .42], angin: 1, rApi: 3.5, melayang: [{ j: 1, n: 16, k: [-.7, 1.2, .1, 1.9, 1.5, 1.5], u: [.024, .014], w: [.72, .74, .36, 1], m: .7 }, { j: 3, n: 4, k: [0, .42, 1.9, 1.5, .18, .5], u: [.019, .006], w: [1, .95, .86, 1], siang: 1 }, { j: 0, n: 90, k: [0, .9, .8, 2, .9, 2], u: [.004, .007], w: [1, .97, .86, .7], siang: 1 }, { j: 2, n: 42, k: [0, .8, -.6, 2.6, .8, 3.2], u: [.040, .026], w: [1, .90, .46, 1], malam: 1 }, { j: 4, n: 10, k: [1.42, .22, .34, .04, .9, .04], u: [.004, .004], w: [1, .66, .28, 1], malam: 1 }, { j: 4, n: 10, k: [-.60, .22, 1.62, .04, .9, .04], u: [.004, .004], w: [1, .66, .28, 1], malam: 1 }],
  W: { ...TEMPAT.sumur.W, daun: ['93b45c', '4d7657'], semak: ['8fae5e', '4f7259'], bunga1: ['fbf3dc', 'c9bfc6'], bunga2: ['dd6b4e', '9a4a55'], bunga3: ['f0bd4b', 'b98148'], kain1: ['b4553f', '7c3f4c', 'e6c98f', 'a48d7c'], kain2: ['efe2c4', 'b5a5ad', 'c98f5a', '8f6b60'], kain3: ['5f7f9a', '465873', 'e3d3ae', 'a4967f'], roti: ['d79a55', '9c6a4c'] } };
// mountain, sea and open ground of the kingdom story (gunung.py, laut.py, lapangan.py)
TEMPAT.gunung = { bulan: [-.42, .50, -.75], surya: [-.55, .70, .46], R: 11, z: -2, kabut: 'c9deea', langit: [[.90, .93, .92], [.52, .76, .90], [.20, .47, .75]], tinta: {}, angin: 1, garis: { garis_pasir: 'a08c80' }, melayang: [{ j: 0, n: 110, k: [0, 1.4, 0, 3.4, 1.8, 2.6], u: [.004, .009], w: [1, .98, .92, .7], siang: 1 }],
  W: { ...HIJAU, tanah_batu: ['dcc6a4', '9a8894', 'cdb290', '8d7a88'], tebing: ['c9a988', '7d6a80', 'b58f72', '6d5a74'], tebing_d: ['c2a68c', '74657f'], batu: ['d8c7ae', '8b7f92'], batang: ['8d7462', '574a55'], daun: ['8aa062', '4d6c55'], rumput: ['b8b06a', '7d8260'], bukit1: ['8f9d9a', '65779a', 'f6f4ee', 'b9c7de'], bukit2: ['8ea6b6', '6f8db2', 'f4f4f2', 'bccde4'], bukit3: ['a4c0d6', '87a8cc', 'f3f6f8', 'c4d6ea'], mega: ['fdfaf2', 'c3d2e6'], mega_dasar: ['dfe9f0', 'b9cce0'] } };
TEMPAT.laut = { bulan: [-.30, .42, -.86], surya: [-.42, .66, .62], R: 9, z: -.5, kabut: '7f95a6', langit: [[.62, .69, .72], [.36, .46, .56], [.17, .24, .36]], awan: [.52, .56, .64], tinta: {}, angin: 1, ombak: 1, kain: [3.6, .55], rApi: 3.4, apiSiang: 1, garis: { garis_ombak: '1f3b52', garis_buih: 'cfe0e4', garis_pasir: '9a8672' }, melayang: [{ j: 5, n: 420, k: [0, 2.4, .6, 5.5, 3.6, 4.2], u: [.006, .004], w: [.86, .92, .98, .42] }, { j: 0, n: 80, k: [0, 1.0, 0, 3.6, 1.0, 2.4], u: [.006, .012], w: [.93, .97, 1, .6] }],
  W: { ...HIJAU, ombak: ['3f7f92', '2a5672', 'dfeef0', '9fb8cc'], buih: ['eef6f6', 'b4c8d8'], kayu: ['a87a50', '66495a'], kayu_k: ['8d6243', '553d4c'], kayu_d: ['946a4a', '5a4150'], layar: ['e6d8ba', '9f93a4', 'a8493e', '6d3448'], tali: ['cdb084', '8c7680'], besi: ['5d5960', '3c3a48'], karang: ['8b8790', '55566e'], pasir: ['d9c39c', '968898', 'a8916f', '77697e'], bukit3: ['6f8a9c', '5b7690'] } };
TEMPAT.lapangan = { bulan: [-.30, .42, -.86], surya: [-.56, .62, .55], R: 17, z: -1, kabut: 'd6dfe0', langit: [[.96, .92, .82], [.66, .82, .89], [.32, .58, .80]], tinta: {}, angin: 1, kain: [4.6, .5], rApi: 3.6, apiSiang: 1, melayang: [{ j: 0, n: 160, k: [0, 1.6, 3, 6, 1.6, 7], u: [.005, .010], w: [1, .94, .78, .7], m: .3 }, { j: 4, n: 60, k: [0, .9, 34, 5.8, 1.5, .3], u: [.010, .010], w: [1, .66, .28, 1] }],
  W: { ...HIJAU, tanah: ['b0b06c', '7b8a62', 'e6cda0', 'a58f96'], batu: ['dccdb2', '8d8296'], batu_d: ['e2d2b4', '978a9a'], batang: ['8a6b52', '54434e'], plester: ['ecd6b0', 'a08c9a'], bata: ['dcbf94', '93808e'], jendela: ['6b5668', '4e4058'], emas: ['e3b25c', '9c7258'], kain1: ['8a2f3c', '582440', 'e6b65a', '94684e'], kain2: ['56407e', '382d5a', 'e6b65a', '94684e'], galian: ['c69d72', '7d6270', '4a3438', '34262e'], arang: ['3c3038', '2a222c'],
    o_mata: ['3c2a26', '3c2a26'], o_kulit: ['e6ac7c', 'a87268'], o_hitam: ['443833', '2f2830'], o_uban: ['d8cabc', 'a08e98'], o_putih: ['eeddc4', 'ab98a4'], o_krem: ['e4cba6', 'a08a92'], o_cokelat: ['7e5a44', '523c44'], o_baju1: ['a9583f', '6e3b46'], o_baju2: ['7f8a58', '525c56'], o_baju3: ['c08a4a', '7e5a50'], o_baju4: ['8c6a86', '5a4666'], o_baju5: ['b7a68c', '7c6f80'], o_baju6: ['6d8078', '465566'], o_baju7: ['96705a', '604854'], o_baju8: ['c4a27a', '856c76'] } };
let TP = TEMPAT.padang; const warna = n => HALUS && TP.halus?.W[n] || TP.W[n] || W[n]; if (HALUS) for (const n in LUKIS) { TEMPAT[n].halus = LUKIS[n]; TEMPAT[n].kabut = LUKIS[n].kabut; TEMPAT[n].langit = LUKIS[n].langit; }
const JAUH = { bukit1: .25, pohon_jauh: .3, bukit2: .45, bukit3: .62 }, KABUT_M = '2b3d5e', hex = h => new T.Vector3(...[0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16) / 255));
const SM = LIVE ? 4096 : 8192; let R = 12.5; const peta = new T.WebGLRenderTarget(SM, SM, { type: T.FloatType, format: T.RedFormat, minFilter: T.NearestFilter, magFilter: T.NearestFilter });
const surya = new T.Vector3(-.52, .74, .50).normalize(), kam = new T.OrthographicCamera(-R, R, R, -R, 1, 60), pusat = new T.Vector3(0, 0, -2.5);
const lokal = new T.Matrix4(), p3 = new T.Vector3(), taruh = s => { const p = pusat.clone().addScaledVector(s, 30); lokal.lookAt(p, pusat, new T.Vector3(0, 1, 0)).setPosition(p); }; taruh(surya); kam.matrixAutoUpdate = false;
U.uT = { value: 0 }; U.uS2.value = peta.texture; U.uT2.value = 1 / SM; const L = { uB: { value: 2 * R / SM } };
const VTX = `attribute vec3 _n, _arah, _data, _lain; varying vec3 vW, vN, vQ; varying vec3 vL; varying float vG, vZ;`;
const NOI = `float h2(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7)))*43758.5453); } float n2(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h2(i), h2(i+vec2(1,0)), f.x), mix(h2(i+vec2(0,1)), h2(i+vec2(1,1)), f.x), f.y); }`;

const KAIN = () => { const [a, b] = TP.kain || [1.80, 1.3]; return { KA: a.toFixed(2), KB: b.toFixed(2), KC: TP.kain ? '-9.' : '.4' }; }, ANGIN = { daun: '.016', semak: '.012', rumput: '.012', bunga1: '.012', bunga2: '.012', bunga3: '.012', kain1: '.055', kain2: '.055', kain3: '.055', layar: '.075' }, GOYANG = `uniform float uT;
#ifdef OMBAK
vec3 goyang(vec3 p){ float k = smoothstep(24., 17., p.x)*smoothstep(.9, 3.2, length(p.xz*vec2(.55, 1.1))); return p+k*vec3(.10*sin(uT*1.1+p.x*.6+p.z*.9), .17*sin(uT*1.5+p.x*.75+p.z*.55)+.07*sin(uT*2.4-p.x*1.6+p.z*1.2), .12*sin(uT*1.2+p.x*.5))+smoothstep(26., 29., p.x)*vec3(.16*sin(uT*.8+p.z*.3), 0., 0.); }
#elif defined(ANGIN)
vec3 goyang(vec3 p){ float k = ANGIN; if (k > .05) k *= clamp((KA-p.y)*KB, 0., 1.)*step(KC, p.y); float g = .65+.35*sin(uT*.5+p.x*.4); return p+k*g*vec3(sin(uT*1.7+p.x*2.2+p.y*1.4)+.35*sin(uT*4.6+p.x*37.+p.z*29.), .25*sin(uT*2.3+p.x*5.), .9*sin(uT*1.3+p.z*2.+p.x*3.1)); }
#else
#define goyang(p) (p)
#endif`;
function isi(n) {
  const c = warna(n), OM = TP.ombak && /ombak|buih/.test(n), def = { ...(OM ? { OMBAK: 1 } : {}), [/^(daun|semak|awan|bukit|pohon|lapis|bunga|mega|buih)/.test(n) ? 'TANPA' : 'KENA']: 1 }; if (TP.angin && ANGIN[n]) Object.assign(def, KAIN(), { ANGIN: ANGIN[n] }); if (HALUS) { def.HALUS = 1; def.SKALA = /^bukit/.test(n) ? '.09' : /^pohon/.test(n) ? '.35' : '1.'; } def.AMBANG = ({ daun: .34, semak: .30, bukit1: .52, bukit2: .42, bukit3: .46, awan: .30, pohon_jauh: .42, mega: .16, mega_dasar: .5, ombak: .50 }[n] ?? .06).toFixed(2); if (n === 'tanah') def.TANAH = 1; if (n === 'rumput') def.RUMPUT = 1;
  return new T.ShaderMaterial({ defines: def, side: /^(daun|semak|rumput|lumpur|tikar|dalam|air|kulit|gerabah|besi|lantai|lapis|ubin|permadani|kertas|gorden|lampu|kaca|piring|teh|kain|bunga|layar|ombak|galian|kayu_[dk]|o_)/.test(n) ? T.DoubleSide : T.FrontSide, uniforms: { ...U, ...L, a: { value: hex(c[0]) }, b: { value: hex(c[1]) }, a2: { value: hex(c[2] || c[0]) }, b2: { value: hex(c[3] || c[1]) }, kabut: { value: hex(TP.kabut) }, kabutM: { value: hex(KABUT_M) }, jauh: { value: JAUH[n] || 0 } },
    vertexShader: `${VTX}\n${GOYANG}\nuniform float uMundur; void main(){ vec4 w = modelMatrix*vec4(goyang(position), 1.); vW = w.xyz; vQ = position; vN = mat3(modelMatrix)*_n; vG = _data.x; vL = _lain; vec4 mv = viewMatrix*w; vZ = -mv.z-uMundur; gl_Position = projectionMatrix*mv; }`,
    fragmentShader: `uniform vec3 uL, a, b, a2, b2, kabut, kabutM; uniform float jauh, uT2, uB; uniform sampler2D uS2, uSM; uniform mat4 uM2, uLM; uniform float uTex; varying vec3 vW, vN, vQ, vL; varying float vG, vZ;\n${NOI}\n${MALAM}
float cut(float d){ float w = max(fwidth(d), 1e-4)*.7; return smoothstep(-w, w, d); }
// soft border over a few points of a shadow picture
float baca(sampler2D m, vec3 p, float t, float e){ float s = 0.; vec2 f = p.xy/t-.5, q = floor(f); f -= q;
${RINGAN ? `  float h[4]; for (int i = 0; i < 4; i++) h[i] = step(p.z-e, texture2DLodEXT(m, (q+vec2(i%2, i/2)+.5)*t, 0.).r); return mix(mix(h[0], h[1], f.x), mix(h[2], h[3], f.x), f.y);` : ''}
  float g[16];
  for (int j = 0; j < 4; j++) for (int i = 0; i < 4; i++) g[j*4+i] = step(p.z-e, texture2DLodEXT(m, (q+vec2(i-1, j-1)+.5)*t, 0.).r);
  for (int j = 0; j < 3; j++) for (int i = 0; i < 3; i++) s += mix(mix(g[j*4+i], g[j*4+i+1], f.x), mix(g[j*4+i+4], g[j*4+i+5], f.x), f.y); return s/9.; }
// light on a spot: the set's own picture (made once) and the picture of the man (made for every frame)
float sinar(vec3 w, vec3 n){ float s = 1.; vec3 p = (uM2*vec4(w+n*uB*2.2, 1.)).xyz*.5+.5, q = (uLM*vec4(w+n*.004, 1.)).xyz*.5+.5;
  if (all(greaterThan(p.xy, vec2(.004)))&&all(lessThan(p.xy, vec2(.996)))) s = baca(uS2, p, uT2, .00025);
  if (all(greaterThan(q.xy, vec2(.01)))&&all(lessThan(q.xy, vec2(.99)))&&q.z < 1.) s = min(s, baca(uSM, q, uTex, .0006)); return s; }
void main(){ vec3 n = normalize(vN); 
#ifdef HALUS
  vec3 an = abs(n); vec2 bq = an.y > .55 ? vQ.xz : an.x > an.z ? vQ.zy : vQ.xy; bq *= SKALA; float jh = smoothstep(6., 30., vZ);                    // brush marks: large, middle and small dabs; the small ones fade in the distance
  float s1 = n2(bq*vec2(.7, 1.3)+3.), s2 = n2(bq*vec2(2.6, 5.6)+s1*2.4), s3 = n2(bq*vec2(8., 21.)+s2*3.), sap = .5*smoothstep(.25, .75, s1)+.32*smoothstep(.32, .68, s2)+.18*mix(smoothstep(.3, .7, s3), .5, jh);
  float sd = smoothstep(-.10, .10, AMBANG-dot(n, uL)+(s2-.5)*.22);
#else
  float sd = cut((AMBANG-dot(n, uL))*6.);
#endif
#ifdef KENA
  if (sd < .99) sd = max(sd, smoothstep(.56, .44, sinar(vW, n)));
#endif
  sd = max(sd, step(.5, vG)); float z = vL.y; vec3 p = a, q = b;
#ifdef TANAH
  z += (n2(vQ.xz*3.1)-.5)*.26+(n2(vQ.xz*11.)-.5)*.13; float k = cut(n2(vQ.xz*.55+7.)+.35*n2(vQ.xz*2.3)-.86); p *= 1.+.055*k; float t = cut(n2(vQ.xz*vec2(1.6, 1.1)+31.)+.3*n2(vQ.xz*6.)-.98); vec3 r2 = a2*(1.-.05*t); 
#ifdef HALUS
  float m = smoothstep(-.16, .16, z+(s2-.5)*.5+(s3-.5)*.3); p = mix(p, mix(vec3(.77, .78, .50), vec3(.52, .63, .38), s1), .38*smoothstep(.35, .7, n2(vQ.xz*vec2(.35, .8)+11.)));
#else
  float m = cut(z);
#endif
  p = mix(p, r2, m); q = mix(q, b2, m);
#else
  float m = cut(z); p = mix(p, a2, m); q = mix(q, b2, m);
#endif
#ifdef HALUS
  p = mix(p*vec3(.90, .93, .96), p*vec3(1.09, 1.07, .98), sap); q = mix(q*vec3(.90, .93, 1.02), q*vec3(1.08, 1.07, 1.03), sap);
#endif
  vec3 c = mix(p, q, sd)*(1.+.055*vL.x); float h = max(jauh, .30*smoothstep(12., 48., vZ)); vec3 o = mix(c, kabut, h); if (uMalam > 0.) { float s = apiDi(vW, n); vec3 m = malam(c, p*(1.+.055*vL.x), s); o = mix(o, mix(m, kabutM, h*(1.-smoothstep(.05, .10, s))), uMalam); } gl_FragColor = vec4(o, 1.); }` });
}
function tinta(n) {
  const G = /^garis/.test(n), datar = /^(daun|semak|rumput)/.test(n);
  return new T.ShaderMaterial({ defines: TP.ombak && /ombak|buih/.test(n) ? { OMBAK: 1 } : TP.angin && ANGIN[n] ? { ...KAIN(), ANGIN: ANGIN[n] } : {}, side: G || datar ? T.DoubleSide : T.BackSide, uniforms: { ...U, uTip: { value: !HALUS ? 1 : /^(daun|semak|rumput|bukit|pohon_jauh|awan)/.test(n) ? 0 : 1 }, uInkC: { value: HALUS && !G ? hex(warna(n)[1]).multiplyScalar(.58) : HALUS ? hex(TP.garis?.[n] || (n === 'garis_pasir' && TP.W[n]?.[0]) || '75604f') : hex(TP.tinta[n] || { rumput: '5d5a30', daun: '26301f', semak: '37402a', bukit1: '6d6f4c', pohon_jauh: '46553c' }[n] || '261614') }, kabut: { value: hex(TP.kabut) }, kabutM: { value: hex(KABUT_M) }, jauh: { value: JAUH[n] || 0 } }, vertexShader: `${VTX}\n${NOI}\n${GOYANG}\nuniform float uInk, uPx, uPersp, uTip, uMundur;
void main(){ vec4 mv = viewMatrix*modelMatrix*vec4(goyang(position), 1.); float d = -mv.z, r = uPersp > 0. ? 1./(uPersp*d) : 1., px = uPersp > 0. ? d*uPersp*uPx : uPx; vZ = d-uMundur; float t = uInk*_data.y*.92*pow(min(r, 1.25), .5)*(.72+.56*n2(position.xz*9.+position.y*7.)); mv.xyz += normalize(mat3(modelMatrix)*_arah)*t*px; if (_data.y*uTip < .001) { gl_Position = vec4(2., 2., 2., 1.); return; }
 gl_Position = projectionMatrix*mv; vec4 q = projectionMatrix*vec4(mv.xyz*(1.+_data.z/d), 1.); gl_Position.z = q.z/q.w*gl_Position.w; }`,
    fragmentShader: `uniform vec3 uInkC, kabut, kabutM; uniform float jauh, uMalam; varying float vZ; void main(){ float h = max(jauh*1.1, .55*smoothstep(9., 48., vZ)); gl_FragColor = vec4(mix(mix(uInkC, kabut*.82, h), mix(${n === 'garis_pasir' ? 'vec3(.17, .23, .38)' : 'uInkC*.55'}, kabutM*.72, h), uMalam), 1.); }` });
}
const bulan = new T.Vector3(.115, .315, -.95).normalize(), suryaM = new T.Vector3(-.40, .58, -.71).normalize();            // where the moon is drawn; its light falls a little steeper
const langit = new T.Mesh(new T.SphereGeometry(300, 48, 24), new T.ShaderMaterial({ side: T.BackSide, depthWrite: false, defines: HALUS ? { HALUS: 1 } : {}, uniforms: { uMalam: U.uMalam, uAwan: { value: new T.Vector3(1, 1, 1) }, bulan: { value: bulan }, uT: { value: 0 }, l0: { value: new T.Vector3(...TP.langit[0]) }, l1: { value: new T.Vector3(...TP.langit[1]) }, l2: { value: new T.Vector3(...TP.langit[2]) } }, vertexShader: `varying vec3 p; void main(){ p = normalize(position); gl_Position = projectionMatrix*viewMatrix*modelMatrix*vec4(position, 1.); }`,
  fragmentShader: `varying vec3 p; uniform float uMalam, uT; uniform vec3 bulan, l0, l1, l2, uAwan; float h3(vec3 p){ return fract(sin(dot(p, vec3(127.1, 311.7, 74.7)))*43758.5453); }
${NOI}
// heaps of round clouds, lit from the upper left, with soft painted edges. o = middle of the heap (sideways, up), s = size
vec4 awanDi(vec2 u, vec2 o, float s, float no){ vec2 q = (u-o)/s; if (abs(q.x) > 2.6 || q.y < -.8 || q.y > 2.) return vec4(0.); q += (vec2(n2(q*2.6+no), n2(q*2.6+no+9.))-.5)*.30+(vec2(n2(q*8.+no), n2(q*8.+no+5.))-.5)*.09; float best = -9., lt = 0., wt = 0.;
 for (int i = 0; i < 26; i++) { float k = float(i), a = h2(vec2(k, no)), b = h2(vec2(k+31., no)), x = (a-.5)*3.7, tg = exp(-x*x*.9); vec2 c = vec2(x, tg*b*1.05); float r = .17+.24*tg*(1.-.5*b)+.07*h2(vec2(k+7., no)), e = r-length(q-c), w = exp(clamp(e*16., -30., 8.)); best = max(best, e); lt += w*dot((q-c)/r, normalize(vec2(-.55, .83))); wt += w; } lt /= max(wt, 1e-6);
 float al = smoothstep(-.03, .05, best)*smoothstep(-.30, .02, q.y+.10*n2(q*5.+no)); float l = lt+(n2(q*5.+no*3.)-.5)*.5+.35*q.y; vec3 c = mix(vec3(.66, .77, .87), vec3(.86, .91, .94), smoothstep(-.55, .0, l)); c = mix(c, vec3(.995, .985, .955), smoothstep(-.05, .35, l)); return vec4(c*uAwan, al); }
void main(){ vec3 d = normalize(p); float t = clamp(d.y*2.2, 0., 1.); vec3 c = mix(l0, l1, smoothstep(0., .34, t)); c = mix(c, l2, smoothstep(.25, 1., t));
#ifdef HALUS
 { vec2 u = vec2(atan(d.x, -d.z), d.y); c *= 1.+(.03*n2(u*vec2(5., 14.))-.015)*smoothstep(.92, .6, d.y); vec4 a; a = awanDi(u, vec2(.05, .13), .10, 7.); c = mix(c, a.rgb, a.a*.9); a = awanDi(u, vec2(-.62, .15), .12, 23.); c = mix(c, a.rgb, a.a); a = awanDi(u, vec2(.50, .17), .19, 3.); c = mix(c, a.rgb, a.a); a = awanDi(u, vec2(-.20, .33), .07, 41.); c = mix(c, a.rgb, a.a*.85); a = awanDi(u, vec2(1.35, .16), .2, 5.); c = mix(c, a.rgb, a.a); a = awanDi(u, vec2(-1.5, .16), .2, 13.); c = mix(c, a.rgb, a.a); a = awanDi(u, vec2(2.5, .16), .2, 17.); c = mix(c, a.rgb, a.a); a = awanDi(u, vec2(-2.5, .16), .18, 19.); c = mix(c, a.rgb, a.a); }
#endif

 if (uMalam > 0.) { vec3 m = mix(vec3(.235, .335, .47), vec3(.115, .18, .325), smoothstep(0., .42, t)); m = mix(m, vec3(.055, .09, .20), smoothstep(.35, 1., t)); float a = acos(clamp(dot(d, bulan), -1., 1.)), w = fwidth(a);
  for (int k = 0; k < 2; k++) { float g = k == 0 ? 46. : 27.; vec3 q = d*g, i = floor(q), f = fract(q)-.5; float r = h3(i+float(k)*9.); if (r > (k == 0 ? .90 : .955)) { vec3 o = vec3(h3(i+1.3), h3(i+2.7), h3(i+4.1))-.5; float R = (k == 0 ? .062 : .055)*(.7+.6*h3(i+8.))*(.85+.25*step(.5, fract(uT*.35+r*97.))); vec3 z = f-o*.7; z -= d*dot(z, d); m = mix(m, vec3(.93, .94, .86), smoothstep(R+fwidth(q.x)*.7, R-.004, length(z))*smoothstep(.02, .16, d.y)*(k == 0 ? .72 : 1.)); } }
  m += vec3(.030, .040, .050)*smoothstep(w, -w, a-.155)+vec3(.045, .055, .060)*smoothstep(w, -w, a-.088); vec3 u = normalize(cross(bulan, vec3(0., 1., 0.))), v = cross(u, bulan); vec2 b = vec2(dot(d, u), dot(d, v)); float kw = smoothstep(w, -w, length(b-vec2(-.011, .010))-.0095)+smoothstep(w, -w, length(b-vec2(.013, -.004))-.0065)+smoothstep(w, -w, length(b-vec2(-.004, -.017))-.0050);
  m = mix(m, mix(vec3(.975, .955, .84), vec3(.87, .85, .74), min(kw, 1.)), smoothstep(w, -w, a-.040)); c = mix(c, m, uMalam); }
 gl_FragColor = vec4(c, 1.); }` }));
langit.renderOrder = -10; langit.userData.diam = 1; langit.frustumCulled = false;

let titik = [];
// light that falls into the well, a pale beam with soft sides; and a wall nobody sees that only keeps the sun out
const berkas = () => new T.ShaderMaterial({ transparent: true, depthWrite: false, side: T.DoubleSide, uniforms: { uMalam: U.uMalam }, vertexShader: 'varying float y; void main(){ y = position.y; gl_Position = projectionMatrix*viewMatrix*modelMatrix*vec4(position, 1.); }', fragmentShader: 'varying float y; uniform float uMalam; void main(){ gl_FragColor = vec4(mix(vec3(1., .90, .66), vec3(.55, .68, .95), uMalam), mix(.02, .10, clamp(y/5.5, 0., 1.))*mix(1., .55, uMalam)); }' });
const cahaya = () => new T.ShaderMaterial({ transparent: true, depthWrite: false, side: T.DoubleSide, uniforms: { uMalam: U.uMalam, uSinar: { value: TP.sinar || 1 }, uAs: { value: new T.Vector2(...(TP.sinar ? [TP.surya[0] / TP.surya[1], TP.surya[2] / TP.surya[1]] : [0, 0])) } }, vertexShader: `uniform vec2 uAs; varying vec3 vN, vV; varying float vY; void main(){ vec4 mv = viewMatrix*modelMatrix*vec4(position, 1.); vec2 r = normalize(position.xz-uAs*position.y+vec2(1e-5)); vN = normalize(mat3(viewMatrix)*mat3(modelMatrix)*vec3(r.x, 0., r.y)); vV = normalize(-mv.xyz); vY = position.y; gl_Position = projectionMatrix*mv; }`, fragmentShader: `varying vec3 vN, vV; varying float vY; uniform float uMalam, uSinar; void main(){ float a = uSinar*pow(abs(dot(normalize(vN), normalize(vV))), 1.6)*mix(.30, .16, clamp(-vY/4.2, 0., 1.)); gl_FragColor = vec4(mix(vec3(1., .95, .80), vec3(.60, .72, .95), uMalam), a*mix(1., .45, uMalam)); }` }), gaib = () => new T.ShaderMaterial({ colorWrite: false, depthWrite: false, vertexShader: 'void main(){ gl_Position = vec4(2., 2., 2., 1.); }', fragmentShader: 'void main(){ gl_FragColor = vec4(0.); }' });
export const latar = new T.Group(); latar.visible = false; turn.add(latar); latar.add(langit);
// ---- fire: flat drawn flames that always face the camera, redrawn 12 times a second like a drawn film
const nyala = [], waktu = v => v.t ?? performance.now() / 1000;
function buatApi(A) {
  const jadi_ = (w, h, y0, frag, order) => { const g = new T.BufferGeometry(), P = [], C = [], F = [], I = []; A.forEach(([x, y, z, k], i) => { for (const [a, b] of [[-1, 0], [1, 0], [1, 1], [-1, 1]]) { P.push(a, b, k); C.push(x, y, z); F.push(i); } const o = i * 4; I.push(o, o + 1, o + 2, o, o + 2, o + 3); }); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('pus', new T.Float32BufferAttribute(C, 3)); g.setAttribute('no', new T.Float32BufferAttribute(F, 1)); g.setIndex(I);
    const m = new T.Mesh(g, new T.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { uT: { value: 0 }, uApi: U.uApi }, vertexShader: `attribute vec3 pus; attribute float no; uniform vec4 uApi[${NA}]; varying vec2 u; varying float vK, vF; void main(){ vK = uApi[int(no)].w; vF = no; float s = position.z*min(1., vK); u = position.xy; vec4 mv = viewMatrix*modelMatrix*vec4(pus, 1.); vec3 up = normalize((viewMatrix*modelMatrix*vec4(0., 1., 0., 0.)).xyz), sd = normalize(cross(up, vec3(0., 0., 1.))); mv.xyz += sd*position.x*${w}*s+up*(position.y*${h}+${y0})*s; gl_Position = projectionMatrix*mv; vec4 q = projectionMatrix*vec4(mv.xyz*(1.-.10/length(mv.xyz)), 1.); gl_Position.z = q.z/q.w*gl_Position.w; }`, fragmentShader: `varying vec2 u; varying float vK, vF; uniform float uT; ${NOI}\n${frag}` })); m.frustumCulled = false; m.renderOrder = order; m.userData.diam = 1; m.visible = false; nyala.push(m); latar.add(m); };
  jadi_('1.05', '2.1', '-.83', `void main(){ if (vK < .02) discard; float r = length(vec2(u.x, u.y*2.-1.))*(1.+.05*sin(uT*7.+vF*2.)), w = fwidth(r); float g = max(0., 1.-r); float a = .30*g*g+.13*smoothstep(w, -w, r-.40); gl_FragColor = vec4(1., .60, .26, a); }`, 9);
  jadi_('.215', '.66', '-.07', `
float lidah(vec2 p, float s, float t){ float y = p.y/s; if (y < 0. || y > 1.) return -1.; float x = p.x/s-(n2(vec2(y*2.2-t*2.6, vF*7.))-.5)*1.0*y-.10*sin(t*5.+vF)*y*y; float w = 1.02*pow(y+.015, .42)*pow(1.-y, .85)*(.80+.55*n2(vec2(y*3.6-t*3.8, vF*3.+x*1.3))); return w-abs(x); }
void main(){ if (vK < .02) discard; float t = floor(uT*12.)/12.+vF*3.7; vec2 p = vec2(u.x, u.y*1.12); float a = lidah(p, 1., t), b = lidah(p*vec2(1., 1.)-vec2(0., .035), .70, t+.4), c = lidah(p-vec2(0., .05), .42, t+.9); vec3 col = vec3(.60, .17, .10); col = mix(col, vec3(.90, .40, .15), step(.09, a)); if (b > 0.) col = vec3(.97, .68, .22); if (c > 0.) col = vec3(1., .93, .68);
 float al = step(0., a); for (int i = 0; i < 3; i++) { float k = float(i), f = fract(t*.55+k*.37+vF*.21); vec2 q = vec2((n2(vec2(k*5.+floor(t*.55+k*.37), vF))-.5)*1.3+.18*sin(f*9.+k), .45+f*.6); if (length((u-q)*vec2(.31, 1.)) < .013*(1.3-f)) { al = 1.; col = vec3(1., .74, .32); } } if (al < .5) discard; gl_FragColor = vec4(col, 1.); }`, 10);
}
// night on or off, softly; the fires are lit one after another
let tujuM = 0, kM = 0, jamM = null, arahM = 0; export const malam = (x, langsung) => { tujuM = x ? 1 : 0; if (langsung) kM = tujuM; };
// small things that float: j 0 dust, 1 falling leaves, 2 fireflies, 3 butterflies, 4 sparks over a flame. k = middle and half size of the box, u = size, w = colour
function buatMelayang(q) {
  const P = [], C = [], F = [], I = [], a = TP.surya, h = k => { const x = Math.sin((k + q.j * 7.7) * 127.1) * 43758.5453; return x - Math.floor(x); };
  for (let i = 0; i < q.n; i++) { let c; if (q.sinar) { const y = -4.1 * h(i + .1), r = .80 * Math.sqrt(h(i + .3)), b = 6.283 * h(i + .7); c = [a[0] / a[1] * y + r * Math.cos(b), y, a[2] / a[1] * y + r * Math.sin(b)]; } else c = [0, 1, 2].map(e => q.k[e] + q.k[e + 3] * (2 * h(i + .1 + e * .3) - 1)); for (const [u, v] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { P.push(u, v, q.u[0] + q.u[1] * h(i + .9) ** 2); C.push(...c); F.push(h(i + .55)); } const o = i * 4; I.push(o, o + 1, o + 2, o, o + 2, o + 3); }
  const g = new T.BufferGeometry(), y = q.k ? [q.k[1] - q.k[4], 2 * q.k[4]] : [0, 1]; g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('pus', new T.Float32BufferAttribute(C, 3)); g.setAttribute('no', new T.Float32BufferAttribute(F, 1)); g.setIndex(I);
  const m = new T.Mesh(g, new T.ShaderMaterial({ defines: { J: q.j }, transparent: true, depthWrite: false, uniforms: { uT: { value: 0 }, uMalam: U.uMalam, uY: { value: new T.Vector2(...y) }, uW: { value: new T.Vector4(...q.w) }, uK: { value: q.m ?? 1 } }, vertexShader: `attribute vec3 pus; attribute float no; uniform float uT; uniform vec2 uY; varying vec2 u; varying float k, vF; void main(){ u = position.xy; vF = no; float s = no*62.8, r = 0.; vec3 p = pus; vec2 e = position.xy; k = 1.;
#if J == 0
 p += vec3(sin(uT*.31+s)*.10, sin(uT*.23+s*1.7)*.12, cos(uT*.27+s*2.3)*.10); k = .55+.45*sin(uT*.9+s*5.);
#elif J == 5
 float f = fract((pus.y-uY.x)/uY.y-uT*(1.5+.5*no)); p.y = uY.x+uY.y*f; p.x += .9*(1.-f); e = vec2(e.x*.35-e.y*2.6, e.y*13.);
#elif J == 1
 float f = fract((pus.y-uY.x)/uY.y-uT*(.16+.10*no)/uY.y); p.y = uY.x+uY.y*f; p.x += .16*sin(uT*1.1+s)+.25*(1.-f); p.z += .12*cos(uT*.9+s); r = uT*(.8+no)+s; e.y *= .35+.65*abs(cos(uT*1.7+s)); k = smoothstep(0., .06, f)*smoothstep(1., .92, f);
#elif J == 2
 p += vec3(sin(uT*.42+s)*.35+.1*sin(uT*1.3+s*3.), sin(uT*.53+s*1.7)*.22, cos(uT*.37+s*2.3)*.35); k = smoothstep(-.1, .8, sin(uT*1.1+s*7.));
#elif J == 3
 p += vec3(sin(uT*.55+s)*.55, .10*sin(uT*2.6+s)+.12*sin(uT*.8+s), cos(uT*.47+s*2.)*.40); e.x *= .22+.78*abs(sin(uT*11.+s)); r = .5*sin(uT*.7+s);
#else
 float f = fract(no*7.+uT*(.35+.3*no)); p.y = uY.x+uY.y*f; p.xz += vec2(sin(uT*3.+s), cos(uT*2.6+s))*.07*f; k = 1.-f;
#endif
 e = mat2(cos(r), sin(r), -sin(r), cos(r))*e; vec4 mv = viewMatrix*modelMatrix*vec4(p, 1.); mv.xy += e*position.z; gl_Position = projectionMatrix*mv; }`, fragmentShader: `varying vec2 u; varying float k, vF; uniform float uMalam, uK; uniform vec4 uW; void main(){ float r = length(u), a = 1.; vec3 c = uW.rgb;
#if J == 1
 if (abs(u.y) > .46*(1.-u.x*u.x)) discard; c *= .8+.35*vF+.12*step(0., u.y);
#elif J == 2
 if (r > 1.) discard; a = max(smoothstep(.20, .13, r), .55*(1.-r)*(1.-r)); c = mix(c, vec3(1., .98, .80), smoothstep(.2, .1, r));
#elif J == 3
 vec2 q = vec2(abs(u.x), u.y); float d = min(length((q-vec2(.50, .32))/vec2(.48, .50)), length((q-vec2(.38, -.38))/vec2(.36, .40))); if (d > 1. && !(q.x < .06 && abs(u.y) < .5)) discard; c = q.x < .06 ? vec3(.25, .18, .17) : mix(mix(c, vec3(.96, .66, .30), step(.6, vF)), vec3(.40, .28, .26), step(.82, d));
#else
 if (r > 1.) discard; a = 1.-r*r;
#endif
 gl_FragColor = vec4(mix(c, c*vec3(.45, .55, .85), uMalam*${q.malam ? '0.' : '1.'}), uW.a*a*k*mix(1., uK, uMalam)); }` })); m.frustumCulled = false; m.renderOrder = 8; m.userData.diam = 1; m.userData.kapan = q.malam ? k => k > .5 : q.siang ? k => k < .5 : () => true; nyala.push(m); latar.add(m);
}
let isiSet = null; export async function pasang(url) {
  // another place: take the old one away first
  const nama = url.match(/(\w+)\.glb/)[1]; if (isiSet) { window.latarSiap = false; latar.remove(isiSet); isiSet.traverse(o => { if (o.isMesh) { o.geometry.dispose(); o.material.dispose(); } }); for (const m of nyala.splice(0)) { latar.remove(m); m.geometry.dispose(); m.material.dispose(); } U.uApi.value.forEach(a => a.set(0, -99, 0, 0)); }
  TP = TEMPAT[nama] || TEMPAT.padang; U.uRApi.value = TP.rApi || 4.3; surya.set(...TP.surya).normalize(); bulan.set(...TP.bulan).normalize(); R = TP.R; pusat.z = TP.z; kam.left = kam.bottom = -R; kam.right = kam.top = R; L.uB.value = 2 * R / SM; taruh(arahM ? suryaM : surya); jadi = false; langit.material.uniforms.uAwan.value.set(...(TP.awan || [1, 1, 1])); ['l0', 'l1', 'l2'].forEach((k, i) => langit.material.uniforms[k].value.set(...TP.langit[i]));
  const J = await fetch(url.replace('.glb', '.json')).then(r => r.json()); titik = J.api.slice(0, NA); buatApi(titik); for (const q of TP.melayang || []) buatMelayang(q);
  const g = await muatGlb(url), M = []; g.scene.traverse(o => { if (o.isMesh) M.push(o); });
  for (const o of M) { const n = o.material.name; o.frustumCulled = false; if (n === 'gaib') { o.material = gaib(); continue; } if (n === 'berkas') { o.material = berkas(); o.renderOrder = 6; o.userData.diam = 1; continue; } if (n === 'cahaya') { o.material = cahaya(); o.renderOrder = 6; o.userData.diam = 1; continue; } if (HALUS && /^awan/.test(n)) { o.visible = false; continue; } if (/^garis/.test(n)) { o.material = tinta(n); o.userData.ink = 1; continue; } o.material = isi(n); if (/^(bukit|awan|pohon_jauh|tanah|rumput|mega|ombak|buih|galian|pasir)/.test(n)) o.userData.diam = 1; if (/^(awan|tanah|mega|ombak|buih|galian|pasir|batu_d$|dalam|air|lumpur|lantai|lapis|ubin|teh)/.test(n)) continue; const k = o.clone(); k.material = tinta(n); k.userData = { ink: 1 }; o.parent.add(k); }
  latar.add(isiSet = g.scene); window.latarSiap = true;
}
// called by draw(): puts the sun in the right place; the shadow picture of the set is made only once, the set does not move
let jadi = false;
window.bayangLatar = (P, v = {}) => {
  const t = waktu(v), dt = jamM === null ? 0 : Math.max(0, Math.min(.1, t - jamM)); jamM = t; kM += Math.sign(tujuM - kM) * Math.min(Math.abs(tujuM - kM), dt / 1.8); if (v.malam !== undefined) kM = v.malam; const e = kM * kM * (3 - 2 * kM); U.uMalam.value = e; U.uT.value = t; langit.material.uniforms.uT.value = t;
  const malamHari = kM > .5 ? 1 : 0; if (malamHari !== arahM) { arahM = malamHari; jadi = false; taruh(arahM ? suryaM : surya); }
  titik.forEach(([x, y, z, k], i) => { const n = TP.apiSiang ? 1 : Math.min(1, Math.max(0, (kM * 1.9 - .55 - i * .07) / .25)), f = Math.floor(t * 12), g = .5 + .5 * Math.sin(f * 1.7 + i * 2.3) * Math.sin(f * .61 + i); p3.set(x, y + .28, z).applyMatrix4(P); U.uApi.value[i].set(p3.x, p3.y, p3.z, n * k * (.90 + .14 * g)); }); for (const m of nyala) { m.visible = m.userData.kapan ? m.userData.kapan(kM) : TP.apiSiang || kM > .25; m.material.uniforms.uT.value = t; }
  U.uL.value.copy(arahM ? suryaM : surya).transformDirection(P); kam.matrix.multiplyMatrices(P, lokal); kam.matrixWorld.copy(kam.matrix); kam.matrixWorldInverse.copy(kam.matrix).invert(); kam.updateProjectionMatrix(); U.uM2.value.multiplyMatrices(kam.projectionMatrix, kam.matrixWorldInverse); kam.matrixWorldAutoUpdate = false; if (jadi) return; jadi = true;
  const off = []; hidup.visible = false; scene.traverse(o => { if ((o.userData.ink || o.userData.diam) && o.visible) { o.visible = false; off.push(o); } }); scene.overrideMaterial = depthMat; gl.setScissorTest(false); gl.setRenderTarget(peta); gl.setClearColor(0xffffff, 1); gl.clear(); gl.render(scene, kam); gl.setRenderTarget(null); scene.overrideMaterial = null; off.forEach(o => o.visible = true); hidup.visible = true;
};
window.latar = latar;
