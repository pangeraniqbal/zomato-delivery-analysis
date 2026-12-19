# Proyek Analisis Dataset: Zomato Delivery Operations Analytics

**Nama:** Pangeran Iqbal Rizki Suharto

Proyek ini merupakan implementasi analisis data secara _end-to-end_ untuk studi kasus **From Data to Insight: Exploratory Data Analysis for Decision Making** menggunakan dataset operasional pengiriman makanan Zomato. Seluruh analisis disusun dengan teknik analisis data dan Machine Learning dasar yang logis, transparan, dan mudah dijelaskan, mulai dari tahap _Data Wrangling_, _Exploratory Data Analysis (EDA)_, visualisasi eksplanatori, pengelompokan sederhana (_binning_), klasifikasi sederhana menggunakan **Decision Tree**, hingga penyajian hasil melalui dashboard **Streamlit**.

---

## Deskripsi Singkat Proyek

Ketepatan waktu pengantaran merupakan faktor penting bagi kepuasan pelanggan layanan pesan-antar makanan. Menggunakan acuan standar waktu pengiriman maksimal 30 menit, proyek ini menganalisis 45.584 catatan pengantaran Zomato untuk menjawab dua pertanyaan bisnis utama, yakni bagaimana pengaruh kondisi cuaca dan kepadatan lalu lintas terhadap waktu pengiriman, serta bagaimana pengaruh jumlah pengantaran bersamaan (_multiple_deliveries_), hari festival, dan kondisi kendaraan terhadap keterlambatan pengiriman. Hasil analisis diperkaya dengan pengelompokan kecepatan (_binning_) dan model **Decision Tree Classifier** sederhana, lalu disajikan melalui aplikasi Streamlit.

---

## Dataset yang Digunakan

Dataset yang digunakan adalah **Zomato Delivery Operations Analytics Dataset** yang tersimpan pada data/Zomato Dataset.csv dengan ukuran awal 45.584 baris dan 20 kolom. Variabel di dalamnya mencakup identitas pesanan dan kurir, usia dan rating kurir, koordinat lokasi restoran dan tujuan, tanggal dan waktu pemesanan, kondisi cuaca (Weather_conditions), kepadatan lalu lintas (Road_traffic_density), kondisi kendaraan (Vehicle_condition), jenis kendaraan (Type_of_vehicle), jenis pesanan (Type_of_order), jumlah pengantaran bersamaan (multiple_deliveries), status hari festival (Festival), tipe wilayah (City), serta target utama waktu pengiriman dalam menit (Time_taken (min)).

Selama tahap _Data Preparation_, pemeriksaan membuktikan terdapat 0 baris duplikat dan 0 ID duplikat sehingga tidak diperlukan penghapusan duplikat. Sebanyak 520 baris pada Vehicle_condition == 3 dihapus karena seluruhnya tidak memiliki data cuaca, lalu lintas, serta waktu pemesanan dan memuat nilai rating rusak (6.0) serta usia ekstrem (15 dan 50 tahun). Penulisan typo Metropolitian diperbaiki menjadi Metropolitan, nilai kosong pada kolom angka diisi menggunakan median, nilai kosong pada kolom kategori diisi menggunakan modus, dan kolom tanggal dikonversi ke tipe datetime. Setelah dibersihkan, dataset data/zomato_cleaned.csv memiliki 45.064 baris bersih dengan 0 _missing value_ dan 0 duplikasi.

---

## Struktur Proyek

Direktori proyek disusun secara sederhana agar mudah dipahami serta siap diunggah ke GitHub maupun dideploy ke Streamlit Community Cloud. Pada folder data/ tersimpan dataset mentah Zomato Dataset.csv dan dataset bersih hasil pembersihan zomato_cleaned.csv. Pada folder utama proyek terdapat notebook analisis ML_Pangeran Iqbal Rizki Suharto.ipynb yang mengikuti struktur template resmi, skrip utama dashboard dashboard.py, daftar library requirements.txt, file .gitignore, dan dokumentasi README.md.

---

## Cara Menjalankan Notebook dan Dashboard

1. **Siapkan Virtual Environment.** Buat dan aktifkan lingkungan virtual Python pada direktori proyek agar seluruh dependensi terpasang dengan rapi. Pada Windows PowerShell, jalankan perintah berikut:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. **Install Seluruh Library Python.** Jalankan perintah berikut untuk memasang seluruh paket yang tercatat pada requirements.txt:

```bash
pip install -r requirements.txt
```

3. **Menjalankan Jupyter Notebook.** Buka dan jalankan file ML_Pangeran Iqbal Rizki Suharto.ipynb melalui VS Code, Jupyter Notebook, atau Google Colab:

```bash
jupyter notebook "ML_Pangeran Iqbal Rizki Suharto.ipynb"
```

4. **Menjalankan Dashboard Streamlit secara Lokal.** Jalankan perintah berikut dari folder utama proyek, lalu buka http://localhost:8501 di browser:

```bash
streamlit run dashboard.py
```

---

## Ringkasan Insight Hasil Analisis

Rata-rata waktu pengiriman di seluruh 45.064 transaksi bersih adalah 26,29 menit (nilai tengah 26,0 menit), dengan 70,17% pesanan selesai tepat waktu (<= 30 menit) dan 29,83% pesanan (13.443 transaksi) mengalami keterlambatan (> 30 menit).

1. **Pengaruh Kondisi Cuaca dan Kepadatan Lalu Lintas (Pertanyaan 1).** Kepadatan lalu lintas mendorong peningkatan waktu pengiriman dari 21,3 menit saat lalu lintas Low menjadi 31,2 menit saat Jam. Efek kemacetan meningkat tajam ketika bertemu cuaca berkabut (Fog) atau berawan (Cloudy) dengan rata-rata waktu antar mencapai 36,7 hingga 36,8 menit, sementara pada cuaca cerah (Sunny) durasi pengiriman tetap terjaga di sekitar 23,1 menit meskipun kondisi lalu lintas padat.
2. **Pengaruh Multiple Deliveries, Hari Festival, dan Kondisi Kendaraan (Pertanyaan 2).** Membawa 2 atau 3 pesanan bersamaan membuat rata-rata waktu pengantaran melonjak drastis menjadi 40,5 dan 47,8 menit dibandingkan 22,9–26,7 menit pada 0–1 pesanan. Lonjakan serupa terjadi pada hari Festival (rata-rata 45,5 menit dibanding 25,9 menit di hari biasa) serta wilayah Semi-Urban (49,7 menit). Selain itu, kendaraan dengan kondisi buruk (Vehicle_condition = 0) mencatat rata-rata 30,1 menit atau lebih lambat sekitar 5,7 menit dibandingkan kondisi cukup (1: 24,4 menit) maupun baik (2: 24,5 menit), sedangkan jenis pesanan makanan (Drinks, Buffet, Snack, Meal) tidak menunjukkan perbedaan berarti.
3. **Hasil Analisis Lanjutan (Binning dan Decision Tree Sederhana).** Pengelompokan sederhana (_binning_) menunjukkan bahwa 31,0% pesanan masuk kategori Cepat (<= 20 menit), 39,1% kategori Normal (21–30 menit), dan 29,8% kategori Terlambat (> 30 menit). Model klasifikasi sederhana **Decision Tree** (max_depth=3) mencapai akurasi 87,0% pada data uji dan memperlihatkan aturan keputusan yang mudah dibaca, yaitu keterlambatan sangat kuat dipicu oleh rating kurir <= 4,45 saat jalan tidak lengang atau jumlah multiple_deliveries >= 2.
4. **Rekomendasi.** Manajemen disarankan membatasi penggabungan pesanan maksimal 1 pengantaran saat lalu lintas macet, cuaca buruk, dan hari festival, menjalankan pemeriksaan serta perawatan rutin untuk armada berkondisi buruk (Vehicle_condition = 0), dan memanfaatkan aturan ambang batas sederhana dari Decision Tree sebagai acuan pembagian tugas kurir serta estimasi waktu tiba yang lebih akurat.
