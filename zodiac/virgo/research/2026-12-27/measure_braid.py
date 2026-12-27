"""Дева 105. Расчёт наклона трёх зон косы в Blender. Чтение сетки без изменения сцены."""
import bpy
import numpy as np

# Локальные координаты косы в миллиметрах. p_стола = p @ ROT + SHIFT.
ROT = np.array([
    [-.9989764391138924, -.00115044698953174, .04521891824282922],
    [.00115044699246226, .9987069374210584, .05082449821461912],
    [-.0452189182427547, .05082449821468557, -.9976833765349508],
])
SHIFT = np.array([163.81833114367, 129.74781860771, 19.82795511738])
RES = 54  # лучей на миллиметр по каждой оси


def read_mesh():
    data = bpy.data.meshes['105 • Коса с ходом педали']
    if (len(data.vertices), len(data.polygons)) != (610166, 1220360):
        raise ValueError('Нужна исходная сетка Deva-105-Curl.blend')
    v = np.empty((len(data.vertices), 3), 'f')
    f = np.empty((len(data.polygons), 3), 'i')
    mat = np.empty(len(f), 'i')
    data.vertices.foreach_get('co', v.ravel())
    data.polygons.foreach_get('vertices', f.ravel())
    data.polygons.foreach_get('material_index', mat)
    return v, f, mat


def side(a, e, x, y):
    a, e = np.radians([a, e])
    sa, se, ca, ce = np.sin(a), np.sin(e), np.cos(a), np.cos(e)
    view = np.array([[ca, sa, 0], [-se*sa, se*ca, ce], [ce*sa, -ce*ca, se]])
    return view, 9, np.array([240-x, 96-y + (9-20*se)*9])


def bottom():
    a = np.radians(9)
    s, c = np.sin(a), np.cos(a)
    view = np.array([[-s, c, 0], [-c, -s, 0], [0, 0, 1]]) @ ROT.T
    center = view @ [0, 0, 6.37]
    return view, 6.53, np.array([63, 140])-center[:2]*[6.53, -6.53]


def inside(x, y, polygon):
    mask = np.zeros_like(x, dtype=bool)
    for (a, b), (c, d) in zip(polygon, polygon[1:]+polygon[:1]):
        if b != d:
            mask ^= ((y<b) != (y<d)) & (x < a+(c-a)*(y-b)/(d-b))
    return mask


def visible_faces(v, f, mat, camera, polygon):
    # Растеризация проекции. Для каждого луча оставляем ближайшую грань.
    view, zoom, offset = camera
    scale = RES / zoom
    p = v @ view.T
    p[:, :2] = (p[:, :2] * [zoom, -zoom] + offset) * scale
    p = p.astype('f')
    w, h = np.ceil(np.max(polygon, axis=0)*scale).astype(int) + 1
    lower = np.maximum(0, np.ceil(p[f, :2].min(axis=1)).astype(int))
    upper = np.minimum([w-1, h-1], np.floor(p[f, :2].max(axis=1)).astype(int))
    count = np.maximum(upper-lower+1, 0)
    n = count[:, 0]*count[:, 1]
    ends = np.cumsum(n)
    depth = np.full(w*h, -np.inf, 'f')
    index = np.full(w*h, -1, 'i')
    for start in range(0, ends[-1], 350000):
        pos = np.arange(start, min(start+350000, ends[-1]))
        tri = np.searchsorted(ends, pos, side='right')
        local = pos - (ends[tri]-n[tri])
        x = lower[tri, 0] + local % count[tri, 0]
        y = lower[tri, 1] + local // count[tri, 0]
        a, b, c = p[f[tri]].transpose(1, 0, 2)
        u, t = b-a, c-a
        det = u[:, 0]*t[:, 1]-u[:, 1]*t[:, 0]
        rx, ry = x.astype('f')-a[:, 0], y.astype('f')-a[:, 1]
        with np.errstate(divide='ignore', invalid='ignore'):
            m = (rx*t[:, 1]-ry*t[:, 0])/det
            k = (u[:, 0]*ry-u[:, 1]*rx)/det
            ok = (det!=0) & (m>=0) & (k>=0) & (m+k<=1)
        ix = (x+y*w)[ok]
        z = a[ok, 2]+m[ok]*u[ok, 2]+k[ok]*t[ok, 2]
        np.maximum.at(depth, ix, z)
        keep = z == depth[ix]
        index[ix[keep]] = tri[ok][keep]
    pixels = np.flatnonzero(index >= 0)
    hits = np.unique(index[pixels[inside((pixels%w)/scale, (pixels//w)/scale, polygon)]])
    hits = hits[mat[hits] == 1]
    xy = (v[f[hits]].mean(1) @ view.T)[:, :2]*[zoom, -zoom] + offset
    return hits[inside(xy[:, 0], xy[:, 1], polygon)]


def run():
    v, f, mat = read_mesh()
    regions = [
        ('A', side(345, -27, 176, 94), [(0,0),(171,0),(171,50),(0,50)]),
        ('B', side(280, -30, 128, 61), [(0,36),(31,31),(49,26),(85,31),(108,34),
                                        (161,31),(198,37),(225,54),(225,86),(0,86)]),
        ('C', bottom(), [(169,85),(201,92),(211,130),(209,171),(197,213),(181,242),
                         (156,261),(129,265),(124,250),(144,232),(153,210),(162,181),
                         (173,160),(175,130)]),
    ]
    print('zone,area_mm2,median_deg,under15_pct,under30_pct,flat_seam_under15_pct')
    for name, camera, polygon in regions:
        hits = visible_faces(v, f, mat, camera, polygon)
        a, b, c = (v[f[hits]] @ ROT + SHIFT).transpose(1, 0, 2)
        n = np.cross(b-a, c-a)
        area = np.linalg.norm(n, axis=1)*.5
        n /= np.maximum(2*area[:, None], 1e-10)
        angle = np.degrees(np.arccos(np.clip(abs(n[:, 2]), 0, 1)))
        flat = np.degrees(np.arccos(np.clip(abs(n @ ROT[2]), 0, 1)))
        order = np.argsort(angle)
        w = area[order]
        median = np.interp(.5, (w.cumsum()-.5*w)/w.sum(), angle[order])
        vals = [area.sum(), median]+[100*area[m].sum()/area.sum() for m in
                                    (angle<15, angle<30, flat<15)]
        print(name + ',' + ','.join(f'{a:.2f}' for a in vals), flush=True)


if __name__ == '__main__':
    run()
