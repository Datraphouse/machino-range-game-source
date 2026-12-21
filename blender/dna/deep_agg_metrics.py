import numpy as np
def arch(L): return 'sidearm' if L < 560 else 'compact' if L < 780 else 'rifle' if L < 1120 else 'long'
def metrics(d):
    S = [s for s in d['sections'] if s]
    W = np.array([s['w'] for s in S]); Hh = np.array([s['h'] for s in S])
    crown = [s['w85'] / s['w50'] for s in S if s['w50'] > 5 and s['w85'] > 0]
    return {'L': d['L_mm'], 'H/L': d['H_mm'] / d['L_mm'], 'W/L': d['W_mm'] / d['L_mm'], 'maxW': d['W_mm'], 'medW': float(np.median(W)),
            'W_cv': float(W.std() / W.mean()), 'fill': float(np.median([s['fill'] for s in S])), 'chamf_per_sec': float(np.median([s['chamfers'] for s in S])),
            'chamf_mm': float(np.median([s['chamfer_mm'] for s in S if s['chamfer_mm']] or [0])), 'crown_w85_w50': float(np.median(crown)) if crown else None,
            'islands': float(np.median([s['islands'] for s in S])), 'wsteps': d['width_steps_gt3mm'], 'flat': d['normals']['flat_lt5'],
            'soft': d['normals']['soft_5_25'], 'chamfer': d['normals']['chamfer_25_50'], 'side_flat_faces': d['flat_faces_by_dir']['side'],
            'side_layers': len(d['side']['layers_mm']), 'side_depth_mm': d['side']['max_depth_mm'], 'side_flatfrac': d['side']['flat_frac'],
            'chg100': d['side']['changes_per_100mm'], 'holes': d['side']['holes'], 'hole_frac': d['side']['hole_area_frac'],
            'top_layers': len(d['top']['layers_mm']), 'tris': d['tris'], 'parts': d['n_parts']}
