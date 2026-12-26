"""Eksperimen perbaikan: join berdasarkan luas terbesar dan penyeimbangan bobot fitur."""
import numpy as np, pandas as pd, geopandas as gpd, shapely
from sklearn.metrics import adjusted_rand_score
from data_preprocessing import RAW, CRS
from feature_engineering import build_matrix, NUM
from models import fit_predict
from evaluation import metrics, stability

LAYERS = [("jenis_tanah", "jenis_tanah_ar.json", "jenis"), ("geologi", "geologi_ar.json", "jenis"),
          ("curah_hujan", "curah_hujan_ar.json", "jenis"), ("kelerengan", "ows.xml", "kelerengan"),
          ("skl_nilai", "ows_1.xml", "nilai_skl")]

def tile(g, size=1000):
    """Potong zona besar menjadi petak agar irisan geometri jauh lebih cepat."""
    x0, y0, x1, y1 = g.total_bounds
    boxes = [shapely.box(x, y, x + size, y + size) for x in np.arange(x0, x1, size) for y in np.arange(y0, y1, size)]
    grid = gpd.GeoDataFrame(geometry=boxes, crs=g.crs)
    out = []
    for z, geom in zip(g.z, g.geometry):
        c = grid.geometry.values[grid.sindex.query(geom, predicate="intersects")]
        for cell in c:
            piece = shapely.intersection(shapely.clip_by_rect(geom, *cell.bounds), cell)
            if not piece.is_empty: out.append((z, piece))
    return gpd.GeoDataFrame({"z": [a for a, _ in out]}, geometry=[b for _, b in out], crs=g.crs)

def majority_join(d):
    """Ganti tiap atribut dengan kategori yang luas irisannya terbesar pada poligon."""
    out = d.copy(); base = gpd.GeoDataFrame({"pid": range(len(d))}, geometry=d.geometry.make_valid().values, crs=d.crs)
    for col, f, src in LAYERS:
        g = gpd.read_file(RAW / f).to_crs(CRS)[[src, "geometry"]].rename(columns={src: "z"})
        g.geometry = g.geometry.make_valid()
        if col != "skl_nilai": g["z"] = g.z.astype(str).str.strip()
        parts = tile(g)
        i, j = parts.sindex.query(base.geometry, predicate="intersects")
        ia = shapely.area(shapely.intersection(base.geometry.values[i], parts.geometry.values[j]))
        o = pd.DataFrame({"pid": i, "z": parts.z.values[j], "ia": ia})
        o = o[o.ia > 0]
        s = o.groupby(["pid", "z"]).ia.sum().reset_index()
        top = s.loc[s.groupby("pid").ia.idxmax()].set_index("pid").z.reindex(range(len(d)))
        out[col] = np.where(top.notna(), top.values, d[col].values)
    out["skl_nilai"] = out.skl_nilai.astype(float)
    return out

def run(d, land_use, k=10):
    X, pre = build_matrix(d.copy())
    n_num = len(NUM); W = X.copy(); W[:, n_num:] /= np.sqrt(2)   # jarak beda kategori = 1
    ref = fit_predict("Agglomerative Ward", X, k)
    D = majority_join(d); D.drop(columns="geometry").to_csv(RAW.parent / "processed" / "dataset_join_luas.csv", index=False); XD, _ = build_matrix(D)
    res = []
    for name, Z in [("acuan (titik representatif)", X), ("join luas terbesar", XD), ("bobot one-hot diseimbangkan", W)]:
        lab = fit_predict("Agglomerative Ward", Z, k); a, sd = stability("Agglomerative Ward", Z, k)
        res.append({"skenario": name, "ARI_vs_acuan": adjusted_rand_score(ref, lab), **metrics(Z, lab, land_use),
                    "ARI_subsampel": a, "ARI_std": sd})
    return pd.DataFrame(res)
