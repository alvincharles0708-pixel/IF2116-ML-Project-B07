# M6: Perbandingan dan Pemilihan Model

Project ID B07, Kelompok 11. *Ringkasan ini disusun di akhir proyek (Desember 2026) dari hasil eksperimen di repositori, bukan laporan milestone yang dikumpulkan sebelumnya.*

| model | k | silhouette | davies_bouldin | ARI_subsampel | nmi_penggunaan_lahan |
|---|---|---|---|---|---|
| K-Means | 10 | 0.346 | 1.347 | 0.66 | 0.027 |
| Agglomerative Ward | 10 | 0.355 | 1.329 | 0.931 | 0.028 |
| Gaussian Mixture | 10 | 0.251 | 1.616 | 0.572 | 0.03 |
| Label acak | 10 | -0.036 | 121.88 | - | 0.002 |

Alternatif k=3:

| model | k | silhouette | davies_bouldin | ARI_subsampel |
|---|---|---|---|---|
| GMM-spherical | 3 | 0.355 | 1.076 | 0.973 |
| K-Means | 3 | 0.345 | 1.121 | 0.971 |
| Agglomerative Ward | 3 | 0.31 | 1.187 | 0.872 |
| Agglomerative Ward | 10 | 0.355 | 1.329 | 0.931 |

Dipilih Ward k=10 demi rincian profil. k=3 setara atau lebih baik secara metrik.

Kode: `notebooks/08`.
