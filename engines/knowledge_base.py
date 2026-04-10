"""
knowledge_base.py
=================
Mendefinisikan seluruh basis pengetahuan sistem pakar gastro-usus.
Terdiri dari:
- Gejala primer (node 1–19): input langsung dari user
- Node intermediate (node 20–32): fakta turunan dari gejala
- Node penyakit (node 33–37): diagnosis akhir

Struktur dikembangkan secara ketat mengikuti pohon inferensi berserta diagram tabel node.
"""

# ─────────────────────────────────────────────
# GEJALA PRIMER (Input dari User)
# Node 1–19
# ─────────────────────────────────────────────
SYMPTOMS: dict[int, str] = {
    1:  "Buang air besar (lebih dari 2 kali)",
    2:  "Berak encer",
    3:  "Berak berdarah",
    4:  "Lesu dan tidak bergairah",
    5:  "Tidak selera makan",
    6:  "Merasa mual dan sering muntah (lebih dari 1 kali)",
    7:  "Merasa sakit di bagian perut",
    8:  "Tekanan darah rendah",
    9:  "Pusing",
    10: "Pingsan",
    11: "Suhu badan tinggi",
    12: "Luka di bagian tertentu",
    13: "Tidak dapat menggerakkan anggota badan tertentu",
    14: "Memakan sesuatu",
    15: "Memakan daging",
    16: "Memakan jamur",
    17: "Memakan makanan kaleng",
    18: "Membeli susu",
    19: "Meminum susu",
}

# ─────────────────────────────────────────────
# NODE INTERMEDIATE
# Fakta turunan yang disimpulkan dari gejala primer.
# "requires": semua symptom dalam list harus aktif (AND logic) dirunut dari tabel bagan.
# Node 20–32
# ─────────────────────────────────────────────
INTERMEDIATE_RULES: dict[int, dict] = {
    20: {
        "name": "Mencret",
        "requires": [1, 2, 4, 5],
    },
    21: {
        "name": "Muntah",
        "requires": [4, 5, 6],
    },
    22: {
        "name": "Sakit Perut",
        "requires": [4, 7],
    },
    23: {
        "name": "Darah Rendah",
        "requires": [4, 8, 9],
    },
    24: {
        "name": "Koma",
        "requires": [8, 10],
    },
    25: {
        "name": "Demam",
        "requires": [4, 5, 9, 11],
    },
    26: {
        "name": "Septicaemia",
        "requires": [4, 8, 11, 12],
    },
    27: {
        "name": "Lumpuh",
        "requires": [4, 13],
    },
    28: {
        "name": "Mencret Berdarah",
        "requires": [1, 2, 3, 4, 5],
    },
    29: {
        "name": "Makan Daging",
        "requires": [14, 15],
    },
    30: {
        "name": "Makan Jamur",
        "requires": [14, 16],
    },
    31: {
        "name": "Makan Makanan Kaleng",
        "requires": [14, 17],
    },
    32: {
        "name": "Minum Susu",
        "requires": [18, 19],
    },
}

# ─────────────────────────────────────────────
# NODE PENYAKIT (Diagnosis Akhir)
# Menggunakan node intermediate sebagai kondisi (Berdasarkan Top-Level Nodes di Bagan).
# Node 33–37
# ─────────────────────────────────────────────
DISEASE_RULES: dict[int, dict] = {
    33: {
        "name": "Keracunan Staphylococcus aureus",
        "requires": [20, 21, 22, 23, 29],
        "description": "Keracunan akibat toksin bakteri Staphylococcus aureus yang umumnya ditemukan pada kontaminasi daging.",
        "saran": "Perbanyak minum cairan elektrolit untuk mencegah dehidrasi. Hindari makanan padat sementara. Konsultasi ke dokter jika gejala memberat.",
    },
    34: {
        "name": "Keracunan jamur beracun",
        "requires": [20, 21, 22, 24, 30],
        "description": "Keracunan sistemik akibat konsumsi sel dan senyawa toksik dari jamur beracun liar.",
        "saran": "DARURAT MEDIS. Segera rujuk pasien ke instalasi gawat darurat. Bawa juga sampel/sisa jamur yang tertelan jika memungkinkan untuk observasi laboratorium.",
    },
    35: {
        "name": "Keracunan Salmonellae",
        "requires": [20, 21, 22, 25, 26, 29],
        "description": "Infeksi bakteri Salmonella yang ditularkan akibat patogen dalam inang silang atau daging terkontaminasi.",
        "saran": "Istirahat total. Hindari konsumsi produk persusuan. Dokter mungkin akan memberikan resep antibiotika dan anti-piretik untuk menangani sepsis.",
    },
    36: {
        "name": "Keracunan Clostridium botulinum",
        "requires": [21, 27, 31],
        "description": "Keracunan neurologis patal akibat paparan Botulinum neurotoxin. Sering menempel pada makanan kaleng.",
        "saran": "DARURAT MEDIS. Botulisme adalah ancaman fatal. Segera rujuk ke instalasi gawat darurat agar pasien mendapat terapi antitoksin sebelum masuk ke fase kelumpuhan pernapasan berat.",
    },
    37: {
        "name": "Keracunan Campylobacter",
        "requires": [28, 22, 25, 32],
        "description": "Infeksi akibat bakteri Campylobacter. Menyerang saluran pencernaan akibat produk susu yang belum ter-pasteurisasi atau rusak.",
        "saran": "Menjaga keseimbangan elektrolit (seperti oralit). Berhenti meminum susu. Pemantauan berkala direkomendasikan.",
    },
}