# IF2116 ML Project B07: Karakteristik Tanah dan Penggunaan Lahan (Kabupaten Tangerang)

Clustering poligon penggunaan lahan berdasarkan jenis tanah, geologi, curah hujan, kelerengan, dan nilai SKL.

**Kelompok 11:** Alvin Charles Revaldo Matondang (231112443), Felix Gideon Ginting (231112074), Jordani Brema Barus (231112650)

## Hasil utama
| Item | Nilai |
|---|---|
| Model final | Agglomerative Ward, k=10 |
| Silhouette / Davies-Bouldin | 0,355 / 1,329 |
| ARI subsampel 80% | 0,931 |
| NMI terhadap penggunaan lahan | 0,028 (sangat lemah) |

k=3 (GMM-spherical) setara secara metrik; k=10 dipilih demi rincian profil.

## Struktur
`data/` data, `notebooks/` eksperimen 01-09, `src/` modul, `experiments/` dan `results/` keluaran, `models/` model final, `reports/` laporan, `reproducibility/` lingkungan.

## Menjalankan
Python 3.12.
```
pip install -r requirements.txt
cd notebooks
for f in 0*.ipynb; do jupyter nbconvert --to notebook --execute --inplace "$f"; done
cd ..
python reports/final_report/build_report.py
```
