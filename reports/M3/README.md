# M3: Preprocessing dan Feature Engineering

Project ID B07, Kelompok 11. *Ringkasan ini disusun di akhir proyek (Desember 2026) dari hasil eksperimen di repositori, bukan laporan milestone yang dikumpulkan sebelumnya.*

- Spatial join pada titik representatif, EPSG:32748.
- curah_hujan dan kelerengan: ordinal lalu standardisasi.
- skl_nilai: standardisasi.
- jenis_tanah dan geologi: one-hot.
- morfologi dan kemampuan_lahan tidak dipakai karena redundan.
- Penggunaan lahan tidak menjadi input. Matriks akhir 12.617 x 17.

Uji spatial join:

| fitur | poligon_sama_% | luas_poligon_sama_% | luas_irisan_tepat_% |
|---|---|---|---|
| jenis_tanah | 99.16 | 79.024 | 75.412 |
| geologi | 98.859 | 88.941 | 81.099 |
| curah_hujan | 99.834 | 98.148 | 94.975 |
| kelerengan | 98.193 | 83.176 | 81.317 |

Kode: `notebooks/03`, `src/`.
