from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ORDER = {"curah_hujan": ["< 2.500 mm", "2.500 - 3.000 mm", "3.000 - 3.500 mm", "3.500 - 5.000 mm"],
         "kelerengan": ["0-8%", "8-15%", "15-25%", "25-45%", "> 45%"]}
NUM = ["curah_hujan_ord", "kelerengan_ord", "skl_nilai"]
NOM = ["jenis_tanah", "geologi"]

def build_matrix(d, num=NUM, nom=NOM):
    for c, order in ORDER.items():
        d[c + "_ord"] = d[c].map({v: i for i, v in enumerate(order)})
        assert d[c + "_ord"].notna().all(), f"kategori tak dikenal: {c}"
    pre = ColumnTransformer([("num", StandardScaler(), num),
                             ("nom", OneHotEncoder(sparse_output=False), nom)])
    return pre.fit_transform(d), pre
