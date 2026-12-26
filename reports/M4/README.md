# M4: Baseline dan Kandidat Model

Project ID B07, Kelompok 11. *Ringkasan ini disusun di akhir proyek (Desember 2026) dari hasil eksperimen di repositori, bukan laporan milestone yang dikumpulkan sebelumnya.*

Baseline K-Means; kandidat Agglomerative Ward dan Gaussian Mixture (diagonal). Silhouette:

| k | Agglomerative Ward | Gaussian Mixture | K-Means |
|---|---|---|---|
| 2 | 0.398 | 0.404 | 0.428 |
| 3 | 0.31 | 0.242 | 0.345 |
| 4 | 0.298 | 0.199 | 0.304 |
| 5 | 0.261 | 0.274 | 0.297 |
| 6 | 0.26 | 0.101 | 0.303 |
| 7 | 0.286 | 0.288 | 0.333 |
| 8 | 0.3 | 0.218 | 0.33 |
| 9 | 0.325 | 0.29 | 0.328 |
| 10 | 0.355 | 0.251 | 0.346 |

Kode: `notebooks/04`, `notebooks/05`.
