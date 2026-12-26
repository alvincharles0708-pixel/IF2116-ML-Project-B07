"""Uji sensitivitas: titik representatif vs kategori dengan luas irisan terbesar."""
import geopandas as gpd, pandas as pd
from data_preprocessing import RAW, CRS

def check(d):
    d = d[["jenis_tanah", "geologi", "curah_hujan", "kelerengan", "geometry"]].copy()
    d["pid"] = range(len(d)); d["A"] = d.area; d.geometry = d.geometry.make_valid()
    res = []
    for col, f, src in [("jenis_tanah", "jenis_tanah_ar.json", "jenis"), ("geologi", "geologi_ar.json", "jenis"),
                        ("curah_hujan", "curah_hujan_ar.json", "jenis"), ("kelerengan", "ows.xml", "kelerengan")]:
        g = gpd.read_file(RAW / f).to_crs(CRS)[[src, "geometry"]].rename(columns={src: "z"})
        g.geometry = g.geometry.make_valid(); g["z"] = g.z.astype(str).str.strip()
        o = gpd.overlay(d[["pid", "geometry"]], g, how="intersection", keep_geom_type=True); o["ia"] = o.area
        s = o.groupby(["pid", "z"]).ia.sum().reset_index()
        j = d.set_index("pid")[[col, "A"]].join(s.loc[s.groupby("pid").ia.idxmax()].set_index("pid"))
        same = j[col] == j.z
        m = s.merge(j[[col]], left_on="pid", right_index=True)
        res.append({"fitur": col, "poligon_sama_%": same.mean() * 100,
                    "luas_poligon_sama_%": (j.A * same).sum() / j.A.sum() * 100,
                    "luas_irisan_tepat_%": m[m.z == m[col]].ia.sum() / s.ia.sum() * 100})
    return pd.DataFrame(res)
