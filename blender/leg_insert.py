# splices leg_entries.js into game/src/anim.js GUNS between // LEG-BEGIN and // LEG-END (adds the markers after the wke line once)
import os
H = os.path.dirname(os.path.abspath(__file__)); p = os.path.join(H, '..', 'game', 'src', 'anim.js')
s = open(p, encoding='utf8').read(); e = open(os.path.join(H, 'leg_entries.js'), encoding='utf8').read()
if '// LEG-BEGIN' not in s:
    i = s.index('\n', s.index('  wke: { label:')) + 1
    s = s[:i] + '  // LEG-BEGIN\n  // LEG-END\n' + s[i:]
a = s.index('  // LEG-BEGIN\n') + len('  // LEG-BEGIN\n'); b = s.index('  // LEG-END')
s = s[:a] + e + s[b:]
open(p, 'w', encoding='utf8').write(s); print('spliced', e.count('\n'), 'legendary entries')
