s = open('src/anim.js', encoding='utf8').read()
def R(a, b):
    global s
    assert a in s, a[:70]; s = s.replace(a, b, 1)
i0 = s.index("function captureGrips() {"); i1 = s.index("// world-space rotate a bone")
s = s[:i0] + """function captureGrips() {            // grips come from grips.js (no old clips needed)
  const M = (e) => new THREE.Matrix4().fromArray(e), Q = (a) => new THREE.Quaternion(...a);
  for (const g of ORDER) { const d = GRIPS[g], fingers = {};
    for (const [side, set] of [['Left', d.F], ['Right', RIGHT_FINGERS]]) for (const f in set) set[f].forEach((q, i) => { fingers[`mixamorig${side}Hand${f}${i + 1}`] = Q(q); });
    GRIP[g] = { root: man.getObjectByName(g + '_root'), L: M(d.L), rootLocal: M(d.rootLocal), fingers }; }
}
""" + s[i1:]
s = "import { GRIPS, RIGHT_FINGERS } from './grips.js';\n" + s
# aim pitch: lean the spine procedurally instead of the old aim_offsets clip
i0 = s.index("function buildLayers() {"); i1 = s.index("\n}\n", i0) + 3
s = s[:i0] + "function buildLayers() {}            // (old aim_offsets clip removed: spine pitch is procedural, see lookForward)\n" + s[i1:]
R("  for (const [n, w] of [['mixamorigNeck', 0.45], ['mixamorigHead', 1]]) {", """  for (const n of ['mixamorigSpine', 'mixamorigSpine1', 'mixamorigSpine2']) if (bones[n] && pitch) rotWorld(bones[n], _qp.setFromAxisAngle(_ax, pitch * 0.22));   // lean the chest with the aim
  for (const [n, w] of [['mixamorigNeck', 0.45], ['mixamorigHead', 1]]) {""")
open('src/anim.js', 'w', encoding='utf8').write(s); print('ok')
