# M5: Eksperimen Lanjutan dan Tuning

Project ID B07, Kelompok 11. *Ringkasan ini disusun di akhir proyek (Desember 2026) dari hasil eksperimen di repositori, bukan laporan milestone yang dikumpulkan sebelumnya.*

Ablasi fitur (Ward, k=10):

| skenario | ARI_vs_final | silhouette | nmi_penggunaan_lahan |
|---|---|---|---|
| semua fitur | 1.0 | 0.355 | 0.028 |
| tanpa skl_nilai | 0.802 | 0.396 | 0.028 |
| tanpa geologi | 0.482 | 0.455 | 0.027 |
| tanpa jenis tanah | 0.522 | 0.715 | 0.024 |
| hanya numerik/ordinal | 0.409 | 0.967 | 0.025 |

Perbaikan data dan bobot:

| skenario | ARI_vs_acuan | silhouette | davies_bouldin | ARI_subsampel |
|---|---|---|---|---|
| acuan (titik representatif) | 1.0 | 0.355 | 1.329 | 0.931 |
| join luas terbesar | 0.927 | 0.36 | 1.303 | 0.915 |
| bobot one-hot diseimbangkan | 0.533 | 0.37 | 1.326 | 0.904 |

Terbaik tiap keluarga, k=3 sampai 20:

| model | k | silhouette | davies_bouldin |
|---|---|---|---|
| Agg-average | 20 | 0.347 | 1.059 |
| Agg-complete | 20 | 0.283 | 1.051 |
| Agg-ward | 20 | 0.514 | 1.163 |
| GMM-diag | 19 | 0.456 | 1.112 |
| GMM-full | 20 | 0.445 | 1.258 |
| GMM-spherical | 20 | 0.464 | 1.156 |
| GMM-tied | 19 | 0.378 | 1.26 |
| KMeans | 20 | 0.519 | 0.998 |

Kode: `notebooks/06`, `notebooks/07`.
