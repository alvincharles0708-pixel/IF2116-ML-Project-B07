"""Memuat layer geoportal dan menggabungkannya (spatial join pada titik representatif)."""
from pathlib import Path
import geopandas as gpd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
CRS = "EPSG:32748"

def load_data():
    base = gpd.read_file(RAW / "penggunaan_lahan_ar.zip").to_crs(CRS)
    pts = gpd.GeoDataFrame(geometry=base.geometry.representative_point(), crs=CRS)

    def attach(g, mapping):
        g = g.to_crs(CRS)[list(mapping) + ["geometry"]].rename(columns=mapping)
        j = gpd.sjoin(pts, g, how="left", predicate="within")
        j = j[~j.index.duplicated()]
        for c in mapping.values():
            base[c] = j[c]

    for name in ("jenis_tanah", "geologi", "curah_hujan"):
        attach(gpd.read_file(RAW / f"{name}_ar.json"), {"jenis": name})
    for f in sorted(RAW.glob("ows*.xml")):
        g = gpd.read_file(f)
        if "kem_lahan" in g.columns:
            attach(g, {"klasifikas": "kemampuan_lahan", "nilai_skl": "skl_nilai"})
        elif "kelerengan" in g.columns:
            attach(g, {"kelerengan": "kelerengan", "kategori": "morfologi"})

    cols = ["jenis_tanah", "geologi", "curah_hujan", "kelerengan", "skl_nilai", "tutuplhn"]
    base = base.dropna(subset=cols).copy()
    for c in ["jenis_tanah", "geologi", "curah_hujan", "kelerengan", "tutuplhn"]:
        base[c] = base[c].astype(str).str.strip()
    n = base.tutuplhn.value_counts()
    base["penggunaan_lahan"] = base.tutuplhn.where(~base.tutuplhn.isin(n[n < 50].index), "Lainnya")
    return base
