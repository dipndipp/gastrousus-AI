# GastroCare AI - Sistem Pakar Diagnostik Infeksi Gastro-Usus

GastroCare AI adalah project aplikasi *expert system* (sistem pakar) medis yang dirancang untuk mendeteksi potensi penyakit atau infeksi pada saluran pencernaan gastro-intestinal berdasarkan keluhan dari pengguna. Aplikasi ini dikembangkan menggunakan framework UI **Streamlit** dan menerapkan algoritma *Forward Chaining* yang dilengkapi dengan kalkulasi *Partial Node Evaluation Ratio* untuk menghasilkan persentase probabilitas diagnosis yang lebih akurat dan rasional.

---

## ⚙️ Alur Kerja Sistem (Workflow)

Sistem Pakar ini bekerja melalui sebuah urutan penalaran terstruktur, mulai dari input data gejala awal hingga menghasilkan output berupa diagnosis penyakit. Berikut adalah rincian fungsionalnya:

### 1. Input Data Gejala (Primary Nodes)
Melalui antarmuka pengguna (UI), sistem menyediakan opsi interaktif (*pills/checkbox*) yang berisi 19 indikasi gejala utama dan riwayat konsumsi makanan (sebagai contoh: mual, diare berdarah, atau riwayat memakan jamur). Data yang dipilih oleh user akan disimpan oleh sistem ke dalam himpunan *state* aktif (`active_symptoms`).

### 2. Evaluasi Aturan Perantara (Intermediate Rules)
Di dalam *Knowledge Base* (basis pengetahuan sistem), terdapat aturan-aturan turunan atau *intermediate rules*—contohnya node "Septicaemia" atau "Mencret Berdarah". Mesin inferensi (*Inference Engine*) akan mengecek data *active_symptoms* yang diinputkan user tadi lalu menghitung **Completion Ratio** (rasio pemenuhan prasyarat) pada tiap-tiap aturan turunan tersebut.
*   *Contoh:* Jika node perantara "Muntah" mensyaratkan 3 butir gejala, tetapi user hanya men-ceklist 2 gejala, maka validasi rasio angka pencapaian node tersebut adalah `0.66` (66%).

### 3. Penarikan Kesimpulan (Forward Chaining Execution)
Sistem memiliki 5 klasifikasi akhir untuk target diagnosis penyakit:
1. Keracunan *Staphylococcus aureus*
2. Keracunan Jamur Beracun
3. Keracunan *Salmonellae*
4. Keracunan *Clostridium botulinum*
5. Keracunan *Campylobacter*

Untuk memproses kecocokan pada pohon keputusan (*Decision Graph*), perhitungan algoritma akan mengakumulasi nilai rasio dari setiap *intermediate node* yang tersambung membentuk satu penyakit tertentu. Angka rata-rata dari sub-cabang tersebut dikalkulasikan untuk menghasilkan **Total Skor Kepastian (Confidence Score)** dalam rentang persentase 0.0% hingga 100%.

### 4. Filtrasi Hasil (Thresholding) & Log Tracer
*   **Threshold:** Hasil perhitungan *score* probabilitas dari tiap penyakit akan disaring melewati batas nilai *Confidence Threshold*. Penyakit yang *score*-nya menembus nilai batas *threshold* inilah yang akan dimunculkan sebagai hasil deteksi yang positif positif, lengkap beserta saran tindakannya.
*   **Rule-Based Tracer:** Sistem juga memiliki fitur untuk menampilkan *log trace* dari perputaran *rule*. Fitur evaluasi (*debugging*) ini bertujuan untuk melihat secara langsung pelacakan logika (node/rule mana saja yang sudah terpenuhi penuh (`✅`) maupun belum (`❌`)).

---

## 📂 Struktur Direktori Kode

Project ini dibagi ke dalam tiga script terpisah agar kode tetap bersih dan rapi (*clean code*):

*   **`app.py`**  
    Merupakan pembangun *User Interface* (UI) utama. File ini bertugas untuk mengatur segala urusan visual *dashboard*, membaca input/interaksi dari user, menyuntikkan *custom CSS styling*, dan memanggil perintah kalkulasi dari modul komponen *engines*.
*   **`engines/knowledge_base.py`**  
    Berfungsi sebagai repositori *Rule-Based Database* atau pakar pengetahuan utamanya. Di dalamnya mendefinisikan *dictionary* pemetaan gejala, syarat-syarat pada pemetaan *intermediate rules*, hingga jalur penghubungnya ke masing-masing *disease rules*.
*   **`engines/inference_engine.py`**  
    Sebagai otak pemrosesan logikanya. Memuat *function* pencocokan array/subset, tempat perhitungan kalkulator persentase rata-rata *confidence*, serta proses finalisasi penyortiran *output* diagnosis ke layar (*frontend*).

---

## 🚀 Cara Menjalankan Project

1. Pastikan *library* `streamlit` sudah ter-install dengan baik pada ruang *environment* Python Anda.
2. Buka terminal (*Command Prompt / PowerShell*) lalu arahkan direktori *path* terminal ke folder utama project ini.
3. Jalankan aplikasi menggunakan perintah terminal berikut:
   ```bash
   streamlit run app.py
   ```
4. Aplikasi akan secara otomatis berjalan lalu me-render *view* halaman web di *localhost server* Anda (umumnya memakai port 8501).

---
> **Disclaimer:** *Aplikasi ini dibangun untuk keperluan simulasi project akademis komputasional berfokus di bidang Kecerdasan Buatan (AI), serta bukan ditujukan sebagai rujukan medis riil yang dapat menggantikan kewenangan serta penanganan medis dokter asli.*
