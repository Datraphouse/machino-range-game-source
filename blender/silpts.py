import bpy, sys, numpy as np
g = sys.argv[sys.argv.index('--') + 1]; P = []; rng = np.random.default_rng(1); dg = bpy.context.evaluated_depsgraph_get()
for o in bpy.data.objects:
    if o.type != 'MESH' or o.hide_render: continue
    me = o.evaluated_get(dg).to_mesh(); me.calc_loop_triangles(); n = len(me.loop_triangles)
    if not n: continue
    V = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); M = np.array(o.matrix_world); V = V @ M[:3, :3].T + M[:3, 3]; T = np.empty(n * 3, int); me.loop_triangles.foreach_get('vertices', T); T = V[T.reshape(-1, 3)]
    A = np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1); sz = np.abs(T).max(); print(o.name, n, V.min(0).round(3), V.max(0).round(3)); k = np.minimum(np.ceil(A / A.sum() * 60000).astype(int), 400); I = np.repeat(np.arange(n), k); r = rng.random((len(I), 2)); f = r.sum(1) > 1; r[f] = 1 - r[f]; P.append(T[I, 0] + (T[I, 1] - T[I, 0]) * r[:, :1] + (T[I, 2] - T[I, 0]) * r[:, 1:])
np.save(f'refcam/{g}_pts.npy', np.concatenate(P).astype('f4')); print('PTS', sum(map(len, P)))
