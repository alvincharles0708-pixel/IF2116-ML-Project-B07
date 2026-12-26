"""Membuat laporan final PDF dari results/ dan experiments/. Isi KELAS dan GITHUB, lalu jalankan ulang."""
from pathlib import Path
import pandas as pd
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.utils import ImageReader
from reportlab.platypus import *
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

KELAS = "IF B Pagi"
GITHUB = "https://github.com/alvincharles0708-pixel/IF2116-ML-Project-B07"

R = Path(__file__).resolve().parents[2]
import matplotlib
F = Path(matplotlib.get_data_path()) / "fonts" / "ttf"
for n, f in [("S", "DejaVuSerif"), ("SB", "DejaVuSerif-Bold"), ("SI", "DejaVuSerif-Italic")]:
    pdfmetrics.registerFont(TTFont(n, str(F / f"{f}.ttf")))
pdfmetrics.registerFontFamily("S", normal="S", bold="SB", italic="SI", boldItalic="SB")
body = ParagraphStyle("b", fontName="S", fontSize=10, leading=15, alignment=4, spaceAfter=7)
h1 = ParagraphStyle("h", fontName="SB", fontSize=13, leading=17, spaceBefore=10, spaceAfter=7, keepWithNext=1)
cap = ParagraphStyle("c", parent=body, fontName="SB", fontSize=9, alignment=1, spaceAfter=4, keepWithNext=1)
cell = ParagraphStyle("t", fontName="S", fontSize=7.8, leading=10)
title = ParagraphStyle("j", parent=h1, fontSize=16, leading=22, alignment=1)
story, n = [], {"t": 0, "g": 0}
P = lambda s: story.append(Paragraph(s, body))
H = lambda s: story.extend([CondPageBreak(6 * cm), Paragraph(s, h1)])
def bul(items):
    for i in items: story.append(Paragraph(i, body, bulletText="•"))
def num(x, d=3): return f"{x:,.{d}f}".replace(",", "~").replace(".", ",").replace("~", ".")
def table(judul, rows, w, ket):
    n["t"] += 1
    t = Table([[Paragraph(f"<b>{c}</b>" if i == 0 else str(c), cell) for c in r] for i, r in enumerate(rows)],
              colWidths=[x * cm for x in w], repeatRows=1)
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), .4, colors.HexColor("#999999")),
                           ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dce6f0")), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    story.extend([KeepTogether([Paragraph(f"Tabel {n['t']}. {judul}", cap), t]), Spacer(1, 5)]); P(ket)
def fig(judul, name, ket, maxh=9.5):
    n["g"] += 1
    p = str(R / "results" / "figures" / f"{name}.png"); w, h = ImageReader(p).getSize()
    s = min(16 * cm / w, maxh * cm / h)
    story.append(KeepTogether([Image(p, w * s, h * s), Spacer(1, 3), Paragraph(f"Gambar {n['g']}. {judul}", cap)])); P(ket)
T = lambda f: pd.read_csv(R / "results" / "tables" / f)

story.append(Paragraph("Pengelompokan Karakteristik Tanah dan Penggunaan Lahan di Kabupaten Tangerang", title))
H("1. Project Identity")
table("Identitas proyek", [["Butir", "Keterangan"], ["Project ID", "B07"],
 ["Judul", "Karakteristik Tanah dan Penggunaan Lahan (Clustering)"], ["Kelas", KELAS], ["Kelompok", "11"],
 ["Anggota", "Alvin Charles Revaldo Matondang (231112443)<br/>Felix Gideon Ginting (231112074)<br/>Jordani Brema Barus (231112650)"],
 ["Dataset", "Geoportal Kabupaten Tangerang (geomaps.tangerangkab.go.id), diakses 4 November 2026"],
 ["Repository", f"<link href='{GITHUB}' color='blue'>{GITHUB}</link>"]], [3.5, 12.5], "Tabel ini merangkum identitas proyek dan sumber data untuk seluruh eksperimen.")

H("2. Problem Formulation")
P("Penggunaan lahan di Kabupaten Tangerang berada pada kondisi jenis tanah, geologi, curah hujan, kelerengan, dan kemampuan lahan yang berbeda-beda. Tipologi kondisi fisik dapat menjadi bahan awal perencanaan tata ruang, misalnya untuk menandai wilayah yang memerlukan kajian kesesuaian lahan. Data tidak memiliki label tipe lahan, sehingga digunakan pendekatan <i>unsupervised learning</i> (clustering).")
P("<b>Tujuan.</b> (1) Mengelompokkan poligon berdasarkan karakteristik tanah dan lahan. (2) Membandingkan beberapa algoritma dan jumlah cluster. (3) Menafsirkan profil cluster serta memeriksa hubungannya dengan penggunaan lahan.")
P("<b>Pertanyaan proyek.</b>")
bul(["P1. Kelompok apa yang terbentuk dari karakteristik tanah dan lahan?",
     "P2. Algoritma dan jumlah cluster mana yang hasilnya baik dan stabil?",
     "P3. Apakah cluster berkaitan dengan jenis penggunaan lahan?"])
P("<b>Luaran.</b> Label cluster tiap poligon, profil tiap cluster, komposisi penggunaan lahan, dan model tersimpan. Proyek ini tidak bertujuan memprediksi penggunaan lahan maupun menetapkan rekomendasi kesesuaian lahan.")

H("3. Dataset and Data Understanding")
table("Layer data", [["Layer", "Peran", "Atribut", "Sumber dan tahun", "Poligon"],
 ["penggunaan_lahan_ar", "Unit observasi, validasi", "tutuplhn", "Interpretasi CSRT 2015-2016", "12.617"],
 ["jenis_tanah_ar", "Fitur", "jenis", "Dit. Geologi Tata Lingkungan, 2017", "19"],
 ["geologi_ar", "Fitur", "jenis", "Dit. Geologi Tata Lingkungan, 2017", "27"],
 ["curah_hujan_ar", "Fitur", "jenis", "BMKG, 2017", "4"],
 ["kemampuan_lahan_ar", "Fitur", "nilai_skl", "Hasil Analisis, 2017", "213"],
 ["morfologi_ar", "Fitur", "kelerengan", "Dit. Geologi Tata Lingkungan, 2017", "179"]], [3.6, 2.8, 2, 5.7, 1.9],
 "Semua layer diproyeksikan ke EPSG:32748. Luas total wilayah yang dianalisis sekitar 1.034,5 km<super>2</super>.")
P("Dataset gabungan berisi 12.617 poligon tanpa nilai kosong pada fitur. Hanya ada <b>229 kombinasi unik</b> dari lima fitur, sehingga banyak poligon memiliki vektor fitur yang sama persis. Hal ini penting saat membaca metrik internal dan menentukan k.")
u = T("distribusi_luas.csv")
table("Distribusi penggunaan lahan menurut jumlah poligon dan luas",
 [["Penggunaan lahan", "Luas (km<super>2</super>)", "% luas", "% poligon"]] + [[r.penggunaan_lahan, num(r.luas_km2,1), num(r.persen_luas,2), num(r.persen_poligon,2)] for r in u.itertuples()],
 [6, 3, 3, 3], "Cara menghitung sangat memengaruhi kesimpulan. Menurut jumlah poligon, Pemukiman (41,50%) terbanyak dan Sawah hanya 5,29%. Menurut luas, <b>Sawah mendominasi (44,84%)</b> karena poligonnya besar, sedangkan Pemukiman 20,60%. Kelas dengan kurang dari 50 poligon digabung menjadi Lainnya.")
fig("Distribusi nilai fitur (jumlah poligon)", "distribusi_fitur", "Sebaran antar kategori tidak seimbang, sehingga kategori besar lebih berpengaruh pada pembentukan cluster.")
fig("Cramer's V antar atribut", "cramers_v", "Nilai mendekati 1 berarti dua atribut hampir saling menentukan. Kelerengan berpasangan satu-satu dengan morfologi (1,000) dan hampir sama dengan kemampuan lahan (0,993). Asosiasi setiap atribut dengan tutupan lahan lemah (0,097 sampai 0,145), indikasi awal untuk P3.", 9)

H("4. Preprocessing and Feature Engineering")
P("Atribut lima layer dipindahkan ke poligon penggunaan lahan dengan <i>spatial join</i> pada titik representatif (titik yang pasti berada di dalam poligon). Spasi berlebih pada teks kategori dirapikan.")
table("Perlakuan fitur", [["Fitur", "Perlakuan", "Alasan"],
 ["curah_hujan, kelerengan", "Encoding ordinal lalu standardisasi", "Kategorinya berurutan"],
 ["nilai SKL", "Standardisasi", "Numerik"], ["jenis_tanah, geologi", "One-hot encoding", "Tidak berurutan"],
 ["morfologi, kemampuan_lahan", "Tidak dipakai", "Redundan"],
 ["tutuplhn, gunalhn", "Tidak dipakai sebagai input", "Dipakai untuk validasi atau turunannya"],
 ["ID, sumber", "Tidak dipakai", "Nomor urut atau konstan"]], [4.5, 5.5, 6],
 "Matriks akhir berukuran 12.617 x 17. Penggunaan lahan dikeluarkan dari input agar validasi eksternal tidak melingkar.")
s = T("cek_spatial_join.csv")
table("Uji sensitivitas spatial join terhadap kategori dengan luas irisan terbesar",
 [["Fitur", "Poligon sama (%)", "Sama, dibobot luas poligon (%)", "Luas irisan yang tepat (%)"]] + [[r[0], num(r[1],1), num(r[2],1), num(r[3],1)] for r in s.values],
 [4, 3.5, 4.5, 4], "Untuk 98-99% poligon, titik representatif memberi kategori yang sama dengan kategori terluas. Namun poligon besar sering melintasi beberapa zona: untuk jenis tanah, hanya 75,4% luas wilayah yang mendapat kategori sesuai lokasinya. Interpretasi berbasis luas perlu hati-hati.")

H("5. Experimental Design")
P("Baseline adalah K-Means. Kandidatnya Agglomerative clustering (linkage Ward) dan Gaussian Mixture (kovarians diagonal). Label acak dipakai sebagai <i>sanity check</i>. Karena tidak ada target, data tidak dibagi menjadi data latih dan uji; generalisasi diganti dengan uji kestabilan pada subsampel. Seed utama 42.")
table("Metrik evaluasi", [["Metrik", "Arti", "Lebih baik"], ["Silhouette (sampel 5.000)", "Kekompakan dan pemisahan cluster", "Tinggi"],
 ["Calinski-Harabasz (CH)", "Rasio sebaran antar dan dalam cluster", "Tinggi"], ["Davies-Bouldin (DB)", "Kemiripan antar cluster", "Rendah"],
 ["ARI subsampel 80% (8 kali)", "Kestabilan terhadap perubahan data", "Tinggi"], ["NMI terhadap penggunaan lahan", "Validasi eksternal", "Tinggi"]],
 [5, 8, 3], "Perbandingan utama memakai k = 2 sampai 10 sesuai rancangan Milestone 1. Aturan awal: silhouette tertinggi dengan k minimal 3, lalu mempertimbangkan kestabilan dan keterbacaan. Pencarian sampai k = 20 hanya untuk melihat perilaku model.")

story.append(CondPageBreak(10*cm)); H("6. Model Development and Tuning")
fig("Metrik internal tiga model untuk k = 2 sampai 10", "metrik_per_k", "Silhouette tertinggi K-Means berada pada k = 2 (0,428). Dua kelompok terlalu umum untuk tujuan profil lahan, sehingga k minimal 3. Pada rentang 3 sampai 10, Ward mencapai nilai terbaiknya pada k = 10.")
fig("Silhouette hasil tuning linkage dan tipe kovarians", "tuning_silhouette", "Tuning mencakup linkage Ward, average, dan complete, serta empat tipe kovarians Gaussian Mixture, masing-masing untuk k = 3 sampai 20.")
t = pd.read_csv(R / "experiments/hyperparameter_tuning/tuning.csv")
def rows(df): return [[r.model, r.k, num(r.silhouette), num(r.davies_bouldin), num(r["cluster_terkecil_%"],2)] for _, r in df.iterrows()]
head = [["Konfigurasi", "k", "Silhouette", "DB", "Cluster terkecil (%)"]]
best = t.loc[t.groupby("model").silhouette.idxmax()].sort_values("silhouette", ascending=False)
table("Konfigurasi terbaik tiap keluarga pada k = 3 sampai 20", head + rows(best), [5, 1.5, 3, 3, 3.5],
 "Silhouette K-Means dan Ward terus naik sampai batas k = 20. Kenaikan k makin mendekati pemisahan per kombinasi nilai fitur, sehingga data tidak menunjukkan satu jumlah cluster yang alami. Linkage average dan complete menghasilkan cluster yang sangat kecil (0,01%).")
a = pd.read_csv(R / "experiments/feature_experiments/ablasi.csv")
table("Eksperimen ablasi fitur (Ward, k = 10)", [["Skenario", "ARI terhadap model final", "Silhouette", "NMI"]] +
 [[r.skenario, num(r.ARI_vs_final), num(r.silhouette), num(r.nmi_penggunaan_lahan)] for r in a.itertuples()], [6, 4, 3, 3],
 "Menghapus jenis tanah atau geologi banyak mengubah susunan cluster. Silhouette yang lebih tinggi pada skenario dengan fitur lebih sedikit tidak dapat dibandingkan langsung karena ruang fiturnya berbeda dan datanya makin diskret. NMI tetap rendah pada semua skenario.")

m = pd.read_csv(R / "experiments/feature_experiments/perbaikan.csv")
table("Eksperimen perbaikan data dan bobot fitur (Ward, k = 10)", [["Skenario", "ARI vs acuan", "Silhouette", "DB", "ARI subsampel", "NMI"]] +
 [[r.skenario, num(r.ARI_vs_acuan), num(r.silhouette), num(r.davies_bouldin), num(r.ARI_subsampel), num(r.nmi_penggunaan_lahan)] for r in m.itertuples()], [5, 2.2, 2.1, 1.7, 2.7, 1.8],
 "Join berdasarkan luas irisan terbesar memperbaiki silhouette dan DB sedikit, kestabilannya sedikit turun, dan susunan cluster mirip (ARI 0,927). Penyeimbangan bobot one-hot mengubah susunan cluster cukup banyak (ARI 0,533); metriknya tidak dapat dibandingkan langsung karena skala jaraknya berbeda. Model final tetap memakai acuan, dan hasil ini menunjukkan cluster peka terhadap bobot fitur.")
H("7. Model Comparison and Selection")
c = T("perbandingan_model.csv")
table("Perbandingan model pada k = 10", [["Model", "Silhouette", "CH", "DB", "ARI subsampel", "NMI"]] +
 [[r.model, num(r.silhouette), num(r.calinski_harabasz,0), num(r.davies_bouldin), "-" if pd.isna(r.ARI_subsampel) else f"{num(r.ARI_subsampel)} ± {num(r.ARI_std)}", num(r.nmi_penggunaan_lahan)] for r in c.itertuples()],
 [4, 2.2, 1.8, 2, 3.8, 2.2], "Ketiga model jauh melampaui label acak pada metrik internal. Ward memiliki silhouette tertinggi, DB terendah di antara ketiganya, dan kestabilan jauh lebih tinggi. K-Means unggul pada CH.")
k3 = T("alternatif_k3.csv")
table("Pemeriksaan alternatif k = 3", [["Model", "k", "Silhouette", "DB", "ARI subsampel", "NMI"]] +
 [[r.model, r.k, num(r.silhouette,4), num(r.davies_bouldin), f"{num(r.ARI_subsampel)} ± {num(r.ARI_std)}", num(r.nmi_penggunaan_lahan)] for r in k3.itertuples()],
 [4.5, 1, 2.3, 2, 4, 2.2], "GMM-spherical k = 3 memiliki silhouette praktis sama (0,3553 berbanding 0,3552), DB lebih rendah, dan ARI rata-rata lebih tinggi daripada Ward k = 10. Secara metrik, pembagian tiga kelompok sama atau lebih baik.")
P("<b>Model final: Agglomerative Ward, k = 10.</b> Pilihan ini adalah <b>kompromi demi rincian profil</b>, bukan klaim bahwa model ini unggul pada semua metrik. Sepuluh tipe membedakan kombinasi hujan, lereng, tanah, dan geologi yang akan melebur bila hanya tiga kelompok. Pada k yang sama, Ward paling stabil (ARI 0,931, dibanding K-Means 0,660 dan GMM-diag 0,572). Bila kebutuhannya hanya zonasi kasar, k = 3 adalah alternatif yang layak.")

H("8. Final Model Evaluation")
P("Model final menghasilkan silhouette 0,355, CH 5.053, DB 1,329, ARI subsampel 0,931, dan NMI 0,028. Nomor cluster diurutkan dari curah hujan rata-rata terendah ke tertinggi.")
p = T("profil_cluster.csv")
table("Profil cluster (nilai dominan)", [["C", "Poligon (%)", "Curah hujan", "Lereng", "SKL", "Jenis tanah (% anggota)", "Geologi (% anggota)"]] +
 [[r.cluster, f"{r.n} ({num(r.persen,1)})", r.curah_hujan, r.kelerengan, num(r.skl,1), f"{r.jenis_tanah} ({num(p.loc[r.Index,'jenis_tanah_%'],0)}%)", f"{r.geologi} ({num(p.loc[r.Index,'geologi_%'],0)}%)"] for r in p.itertuples()],
 [.7, 1.9, 2.3, 1.6, 1.4, 4.5, 3.6], "Angka dalam kurung menunjukkan porsi anggota yang memiliki nilai dominan tersebut. Nilai dominan tidak berarti seluruh anggota sama; rinciannya ada di results/tables/profil_cluster.csv.")
fig("Sebaran spasial cluster", "peta_cluster", "Cluster membentuk wilayah yang berkelompok. Ini sejalan dengan layer fitur yang berupa zona luas; koordinat tidak dipakai sebagai input.", 11)

H("9. Model Interpretation")
table("Tipe lahan hasil interpretasi (menjawab P1)", [["Cluster", "Sebutan ringkas", "Ciri utama"],
 ["1", "Dataran aluvial kering", "Hujan &lt; 2.500 mm, lereng umumnya 0-8%, seluruhnya aluvium, SKL tertinggi (134)"],
 ["2", "Landai kering QTvb", "Hujan umumnya &lt; 2.500 mm, lereng 8-15%, SKL 125"],
 ["3", "Landai sedang Podsolik", "Hujan 2.500-3.000 mm, lereng 8-15%, Podsolik-Hidromorf 99%"],
 ["4", "Agak curam Hidromorf", "Lereng 15-25%, Hidromorf-Paluosol dan QTvb 100%"],
 ["5", "Curam Formasi Genteng", "Hujan sedang, lereng 25-45%, Tpg 100%"],
 ["6", "Agak curam campuran", "Lereng 15-25%, SKL 96, anggota paling beragam"],
 ["7", "Curam Hidromorf", "Lereng 25-45%, Hidromorf-Paluosol 100%"],
 ["8", "Basah curam Glei Humus", "Hujan 3.000-3.500 mm, Glei Humus Rendah 97%"],
 ["9", "Basah curam Formasi Genteng", "Hujan 3.000-3.500 mm, Hidromorf-Paluosol dan Tpg 100%"],
 ["10", "Basah paling curam", "Hujan umumnya 3.000-3.500 mm, lereng banyak &gt; 45%, SKL terendah (61)"]], [1.6, 5, 9.4],
 "Sebutan ini hanya alat bantu baca berdasarkan atribut dalam data, bukan klasifikasi resmi.")
fig("Komposisi penggunaan lahan tiap cluster menurut jumlah poligon", "komposisi_lahan", "Pemukiman dan Kebun/Perkebunan dominan menurut jumlah poligon di hampir semua cluster.", 9)
fig("Komposisi penggunaan lahan tiap cluster menurut luas", "komposisi_luas", "Berdasarkan luas, Sawah menonjol di banyak cluster, terutama cluster 2 dan 3. Cluster 1 memiliki porsi Perairan yang cukup besar, sedangkan cluster 10 memiliki porsi Tegalan/Ladang lebih tinggi daripada kebanyakan cluster. Ini deskripsi, bukan hubungan sebab-akibat.", 8)
P("<b>Menjawab P3.</b> Cluster menggambarkan perbedaan kondisi fisik, tetapi hampir tidak menjelaskan jenis penggunaan lahan per poligon (NMI 0,028). Cluster tidak boleh dipakai untuk menebak penggunaan lahan. Faktor seperti sosial-ekonomi atau akses jalan mungkin berpengaruh, tetapi belum diuji.")

H("10. Error and Limitation Analysis")
e = pd.read_csv(R / "results/error_analysis/silhouette_per_cluster.csv")
table("Silhouette per cluster (seluruh data)", [["Cluster", "Rata-rata silhouette", "Anggota bernilai negatif (%)"]] +
 [[int(r.cluster), num(r["mean"]), num(r.negatif,1)] for _, r in e.iterrows()], [3, 5, 6],
 "Sekitar 8,9% poligon bersilhouette negatif (lebih dekat ke cluster lain). Cluster 6 (39,8%) dan 10 (28,8%) paling lemah; cluster 4 dan 9 paling kompak.")
bul(["<b>Fitur kasar.</b> Hanya 229 kombinasi unik, sehingga metrik dipengaruhi nilai kembar; ARI juga cenderung terlihat tinggi.",
 "<b>Kelerengan perlu diverifikasi.</b> Sekitar 26% luas tercatat 25-45% dan 6,7% di atas 45%. Ini tampak tidak lazim untuk Kabupaten Tangerang yang umumnya dataran rendah. Tanah aluvial yang dominan pada cluster berlereng curam (5 dan 10) juga janggal. Arti atribut perlu dicek ke metadata atau instansi penyedia.",
 "<b>Nilai SKL.</b> Berasal dari layer berlabel Hasil Analisis; belum dipastikan apakah penggunaan lahan ikut dipakai saat menyusunnya.",
 "<b>Waktu data berbeda.</b> Penggunaan lahan 2015-2016, layer fitur 2017.",
 "<b>Spatial join.</b> Satu titik per poligon membuat sebagian luas salah kategori (Tabel 4). Join luas terbesar sudah diuji (bagian 6), tetapi satu poligon tetap hanya mendapat satu kategori.",
 "<b>Bobot fitur.</b> One-hot memberi banyak kolom pada jenis tanah dan geologi. Penyeimbangan bobot sudah diuji (bagian 6); K-Prototypes dan jarak Gower belum.",
 "<b>Model hierarkis</b> tidak memiliki fungsi prediksi untuk data baru; yang disimpan adalah model yang dilatih pada data ini."])

H("11. Reproducibility")
P(f"Repository: <link href='{GITHUB}' color='blue'>{GITHUB}</link>")
table("Isi repository", [["Folder", "Isi"], ["data/", "Data mentah dan dataset gabungan"], ["notebooks/", "Sembilan notebook berurutan (01-09)"],
 ["src/", "Modul preprocessing, fitur, model, evaluasi, visualisasi"], ["experiments/", "Hasil baseline, kandidat, ablasi, dan tuning"],
 ["results/", "Gambar, tabel, evaluasi, analisis kesalahan"], ["models/", "Model final dan konfigurasinya"], ["reproducibility/", "Lingkungan, seed, konfigurasi, instruksi"]],
 [4, 12], "Versi pustaka tercatat di requirements.txt (Python 3.12.3).")
P("<b>Langkah menjalankan:</b> (1) clone repository; (2) <font name='SI'>pip install -r requirements.txt</font>; (3) jalankan notebook 01 sampai 09 berurutan dari folder notebooks; (4) <font name='SI'>python reports/final_report/build_report.py</font> untuk membuat laporan. Saat diuji ulang pada lingkungan yang sama, tabel hasil yang sudah ada tereproduksi identik.")

H("12. Conclusion")
bul(["<b>P1.</b> Sepuluh tipe kondisi fisik terbentuk, bergradasi dari dataran aluvial kering ber-SKL tinggi sampai wilayah lebih basah, curam, dan ber-SKL rendah menurut data.",
 "<b>P2.</b> Pada k = 10, Ward paling stabil (ARI 0,931; silhouette 0,355). Tidak ada jumlah cluster alami yang jelas; k = 3 setara secara metrik dan k = 10 dipilih demi rincian.",
 "<b>P3.</b> Hubungan cluster dengan penggunaan lahan sangat lemah (NMI 0,028)."])
P("Struktur cluster tergolong lemah sampai sedang, sehingga hasil ini sebaiknya dipakai sebagai eksplorasi awal. Pekerjaan lanjutan: memverifikasi data kelerengan, memakai overlay penuh berbobot luas, menambah fitur (jarak ke jalan, hidrologi), dan menguji metode data campuran.")

H("13. References")
for i, r in enumerate(["MacQueen, J. (1967). Some methods for classification and analysis of multivariate observations. Proc. 5th Berkeley Symposium, 1, 281-297.",
 "Ward, J. H. (1963). Hierarchical grouping to optimize an objective function. JASA, 58(301), 236-244.",
 "Rousseeuw, P. J. (1987). Silhouettes: A graphical aid to the interpretation and validation of cluster analysis. J. Comput. Appl. Math., 20, 53-65.",
 "Calinski, T., & Harabasz, J. (1974). A dendrite method for cluster analysis. Communications in Statistics, 3(1), 1-27.",
 "Davies, D. L., & Bouldin, D. W. (1979). A cluster separation measure. IEEE TPAMI, 1(2), 224-227.",
 "Hubert, L., & Arabie, P. (1985). Comparing partitions. Journal of Classification, 2, 193-218.",
 "Pedregosa, F., et al. (2011). Scikit-learn: Machine learning in Python. JMLR, 12, 2825-2830.",
 "Pemerintah Kabupaten Tangerang. Geoportal Kabupaten Tangerang. https://geomaps.tangerangkab.go.id (diakses 4 November 2026)."], 1):
    story.append(Paragraph(f"[{i}] {r}", ParagraphStyle("r", parent=body, alignment=0, fontSize=9, leading=12, spaceAfter=3)))

def foot(cv, doc):
    cv.setFont("S", 8); cv.drawCentredString(A4[0] / 2, 1.2 * cm, str(doc.page))
SimpleDocTemplate(str(Path(__file__).parent / "Laporan_Final_B07.pdf"), pagesize=A4, leftMargin=2.5*cm, rightMargin=2.5*cm,
                  topMargin=2*cm, bottomMargin=2*cm, title="Laporan Final B07").build(story, onFirstPage=foot, onLaterPages=foot)
