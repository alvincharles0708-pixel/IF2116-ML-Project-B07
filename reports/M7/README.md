# M7: Evaluasi Final, Interpretasi, dan Keterbatasan

Project ID B07, Kelompok 11. *Ringkasan ini disusun di akhir proyek (Desember 2026) dari hasil eksperimen di repositori, bukan laporan milestone yang dikumpulkan sebelumnya.*

Ward k=10: silhouette 0,355; ARI subsampel 0,931; NMI 0,028.

| cluster | n | curah_hujan | kelerengan | skl |
|---|---|---|---|---|
| 1 | 2747 | < 2.500 mm | 0-8% | 133.972 |
| 2 | 1340 | < 2.500 mm | 8-15% | 124.746 |
| 3 | 766 | 2.500 - 3.000 mm | 8-15% | 108.547 |
| 4 | 1044 | 2.500 - 3.000 mm | 15-25% | 98.185 |
| 5 | 657 | 2.500 - 3.000 mm | 25-45% | 74.0 |
| 6 | 1245 | 2.500 - 3.000 mm | 15-25% | 95.521 |
| 7 | 1096 | 2.500 - 3.000 mm | 25-45% | 73.111 |
| 8 | 894 | 3.000 - 3.500 mm | 25-45% | 72.152 |
| 9 | 1091 | 3.000 - 3.500 mm | 25-45% | 71.384 |
| 10 | 1737 | 3.000 - 3.500 mm | > 45% | 61.12 |

![Peta cluster](../../results/figures/peta_cluster.png)

**Keterbatasan:** hanya 229 kombinasi unik; data kelerengan perlu diverifikasi; satu titik per poligon; cluster hampir tidak menjelaskan penggunaan lahan.

Kode: `notebooks/09`.
