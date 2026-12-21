s = open('src/anim.js', encoding='utf8').read()
s = s.replace("const LOWER = /^(root|pelvis|thigh|calf|foot|ball)/;\nconst SPINE = /^(spine_0\\d|neck|head)$/;",
              "const LOWER = /^mixamorig(Hips|(Left|Right)(UpLeg|Leg|Foot|ToeBase|Toe_End))$/;   // Mixamo skeleton (three strips the ':')\nconst SPINE = /^mixamorig(Spine\\d?|Neck|Head)$/;")
s = s.replace("await load('machino.glb')", "await load('machino_mixamo.glb')")
s = s.replace("  if (!mixer) return;\n  // movement / legs", "  if (!mixer) return;\n  if (INS.on) { inspectorFrame(dt); renderer.render(scene, camera); return; }\n  // movement / legs")
s = s.replace("function resize() {", open('src/inspector.js', encoding='utf8').read() + "\nfunction resize() {", 1)
s = s.replace("equip('rifle'); frame();", "equip('rifle'); frame(); if (location.search.includes('inspect')) setTimeout(() => insToggle(true), 50);")
s = s.replace("addEventListener('wheel', (e) => equip(", "addEventListener('wheel', (e) => !INS.on && equip(")
s = s.replace("canvas.addEventListener('mousedown', (e) => {\n  if (!AC)", "canvas.addEventListener('mousedown', (e) => {\n  if (INS.on) return;\n  if (!AC)")
s = s.replace("1-6 / Q E / wheel: weapon", "I: animation inspector · 1-6 / Q E / wheel: weapon")
for k in ('mixamorig(Hips', 'machino_mixamo', 'inspectorFrame(dt)', 'insToggle(true)', '!INS.on && equip', 'if (INS.on) return;', 'I: animation'):
    assert k in s, k
open('src/anim.js', 'w', encoding='utf8').write(s)
h = open('dist/anim/index.html', encoding='utf8').read()
if '#ins{' not in h:
    h = h.replace('</style>', '#ins{display:none;position:fixed;right:16px;top:16px;width:min(380px,calc(100% - 32px));background:#0b0d10e6;padding:12px;border-radius:8px;box-sizing:border-box}'
                  '#ins div{margin:6px 0}#ins select,#ins button{background:#22272e;color:#dfe6ea;border:1px solid #3a414a;border-radius:4px;padding:4px 7px;margin:2px;font:inherit}'
                  '#ins select#iclip{width:100%}#ins input[type=range]{width:100%}#ins b{color:#7fe3ff}</style>')
    open('dist/anim/index.html', 'w', encoding='utf8').write(h)
print('patched')
