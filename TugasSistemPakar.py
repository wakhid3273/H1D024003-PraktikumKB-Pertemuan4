# Sistem Pakar Diagnosa Kerusakan Komputer

# Knowledge Base (Basis Pengetahuan)
knowledge_base = {
    "RAM Rusak": {
        "gejala": [
            "komputer sering restart",
            "layar biru",
            "tidak bisa booting"
        ],
        "solusi": "Coba bersihkan pin RAM dengan penghapus atau ganti RAM."
    },
    "Power Supply Lemah": {
        "gejala": [
            "komputer mati mendadak",
            "tidak menyala sama sekali",
            "kipas tidak berputar"
        ],
        "solusi": "Periksa PSU dan coba ganti dengan yang baru."
    },
    "Overheat Prosesor": {
        "gejala": [
            "komputer panas",
            "kipas berisik",
            "komputer mati sendiri saat digunakan"
        ],
        "solusi": "Bersihkan kipas dan ganti thermal paste."
    },
    "VGA Bermasalah": {
        "gejala": [
            "layar tidak tampil",
            "tampilan bergaris",
            "resolusi tidak normal"
        ],
        "solusi": "Periksa VGA, bersihkan, atau ganti jika perlu."
    },
    "Harddisk Corrupt": {
        "gejala": [
            "loading lama",
            "file sering hilang",
            "muncul suara aneh dari harddisk"
        ],
        "solusi": "Lakukan scan disk atau ganti harddisk."
    }
}

# Input gejala dari user
print("=== Sistem Pakar Diagnosa Komputer ===")
print("Masukkan gejala yang dialami (pisahkan dengan koma): ")
user_input = input().lower()

# Ubah input menjadi list
gejala_user = [g.strip() for g in user_input.split(",")]

# Proses inferensi
hasil_diagnosa = None
skor_tertinggi = 0

for kerusakan, data in knowledge_base.items():
    cocok = 0
    for gejala in data["gejala"]:
        if gejala in gejala_user:
            cocok += 1
    
    if cocok > skor_tertinggi:
        skor_tertinggi = cocok
        hasil_diagnosa = kerusakan

# Output hasil
print("\n=== Hasil Diagnosa ===")
if hasil_diagnosa and skor_tertinggi > 0:
    print("Kemungkinan kerusakan:", hasil_diagnosa)
    print("Solusi:", knowledge_base[hasil_diagnosa]["solusi"])
else:
    print("Gejala tidak dikenali. Silakan konsultasi lebih lanjut.")