# Sistem Pakar Diagnosa Penyakit THT (Telinga, Hidung, Tenggorokan)

# Knowledge Base (Basis Pengetahuan)
knowledge_base = {
    "Tonsilitis": {
        "gejala": [
            "demam",
            "sakit kepala",
            "nyeri bicara menelan",
            "batuk",
            "nyeri tenggorokan",
            "selaput lendir merah"
        ],
        "solusi": "Istirahat yang cukup, minum air hangat, berkumur dengan air garam. Konsultasikan ke dokter untuk pemberian antibiotik jika diperlukan."
    },
    "Sinusitis Maksilaris": {
        "gejala": [
            "demam",
            "sakit kepala",
            "batuk",
            "hidung tersumbat",
            "hidung meler",
            "letih lesu",
            "benjolan di leher"
        ],
        "solusi": "Gunakan dekongestan, cuci hidung dengan larutan saline. Konsultasikan ke dokter untuk antibiotik atau terapi sinus jika gejala berlanjut."
    },
    "Sinusitis Frontalis": {
        "gejala": [
            "demam",
            "sakit kepala",
            "batuk",
            "hidung tersumbat",
            "hidung meler",
            "letih lesu",
            "selaput lendir merah",
            "dahi sakit"
        ],
        "solusi": "Kompres hangat di area dahi, gunakan dekongestan. Segera konsultasikan ke dokter THT untuk penanganan lebih lanjut."
    },
    "Sinusitis Etmoidalis": {
        "gejala": [
            "demam",
            "sakit kepala",
            "batuk",
            "hidung tersumbat",
            "hidung meler",
            "letih lesu",
            "selaput lendir merah",
            "nyeri antara mata",
            "nyeri pinggir hidung",
            "dahi sakit"
        ],
        "solusi": "Konsultasikan segera ke dokter THT. Biasanya memerlukan antibiotik dosis tinggi atau tindakan endoskopi sinus."
    },
    "Sinusitis Sfenoidalis": {
        "gejala": [
            "demam",
            "sakit kepala",
            "batuk",
            "hidung tersumbat",
            "hidung meler",
            "letih lesu",
            "benjolan di leher",
            "nyeri leher"
        ],
        "solusi": "Segera periksakan ke dokter THT. Sinusitis sfenoidalis memerlukan penanganan medis intensif termasuk antibiotik intravena."
    },
    "Abses Peritonsiler": {
        "gejala": [
            "demam",
            "sakit kepala",
            "nyeri tenggorokan",
            "getah bening",
            "suara serak",
            "benjolan di leher",
            "air liur menetes"
        ],
        "solusi": "Segera ke dokter atau IGD rumah sakit. Kondisi ini memerlukan drainase abses dan pemberian antibiotik intravena."
    },
    "Faringitis": {
        "gejala": [
            "demam",
            "nyeri bicara menelan",
            "nyeri tenggorokan",
            "nyeri leher",
            "getah bening"
        ],
        "solusi": "Istirahat, konsumsi cairan yang banyak, kumur air garam hangat. Konsultasikan ke dokter untuk antibiotik jika disebabkan bakteri."
    },
    "Kanker Laring": {
        "gejala": [
            "nyeri bicara menelan",
            "batuk",
            "nyeri tenggorokan",
            "getah bening",
            "suara serak",
            "berat badan turun",
            "nafas abnormal"
        ],
        "solusi": "Segera konsultasikan ke dokter spesialis THT-KL dan onkologi. Penanganan meliputi operasi, radioterapi, atau kemoterapi."
    },
    "Deviasi Septum": {
        "gejala": [
            "demam",
            "hidung tersumbat",
            "nyeri telinga",
            "pendarahan hidung",
            "infeksi sinus",
            "nyeri wajah"
        ],
        "solusi": "Konsultasikan ke dokter THT. Penanganan definitif adalah operasi septoplasti untuk meluruskan septum hidung."
    },
    "Laringitis": {
        "gejala": [
            "demam",
            "nyeri bicara menelan",
            "getah bening",
            "leher bengkak",
            "tenggorokan gatal"
        ],
        "solusi": "Istirahatkan suara, hindari berbicara berlebihan, minum air hangat. Konsultasikan ke dokter jika suara serak lebih dari 2 minggu."
    },
    "Kanker Leher dan Kepala": {
        # G5, G22, G8, G28, G3, G11
        "gejala": [
            "nyeri bicara menelan",
            "benjolan leher",
            "pendarahan hidung",
            "tumbuh di mulut",
            "perubahan kulit",
            "perubahan suara"
        ],
        "solusi": "Segera rujuk ke dokter spesialis onkologi kepala leher. Diperlukan biopsi dan pemeriksaan imaging untuk diagnosis pasti."
    },
    "Otitis Media Akut": {
        "gejala": [
            "demam",
            "nyeri telinga",
            "mual muntah",
            "radang gendang telinga"
        ],
        "solusi": "Konsultasikan ke dokter untuk pemberian antibiotik dan obat tetes telinga. Jangan mengorek telinga sembarangan."
    },
    "Contact Ulcers": {
        "gejala": [
            "nyeri bicara menelan",
            "suara serak"
        ],
        "solusi": "Istirahatkan suara, hindari makanan asam dan pedas. Konsultasikan ke dokter THT untuk terapi suara."
    },
    "Abses Parafaringeal": {
        "gejala": [
            "nyeri bicara menelan",
            "leher bengkak"
        ],
        "solusi": "Segera ke IGD rumah sakit. Kondisi ini memerlukan drainase bedah dan antibiotik intravena segera."
    },
    "Barotitis Media": {
        "gejala": [
            "sakit kepala",
            "nyeri telinga"
        ],
        "solusi": "Lakukan manuver Valsalva (tutup hidung, tiup perlahan). Konsultasikan ke dokter jika nyeri berlanjut."
    },
    "Kanker Nasofaring": {
        "gejala": [
            "hidung tersumbat",
            "pendarahan hidung"
        ],
        "solusi": "Segera konsultasikan ke dokter spesialis THT-KL. Diperlukan nasofaring endoskopi dan biopsi untuk konfirmasi diagnosis."
    },
    "Kanker Tonsil": {
        "gejala": [
            "nyeri tenggorokan",
            "benjolan di leher"
        ],
        "solusi": "Segera periksakan ke dokter spesialis THT dan onkologi untuk evaluasi dan rencana terapi."
    },
    "Neuronitis Vestibularis": {
        "gejala": [
            "mual muntah",
            "bola mata bergerak"
        ],
        "solusi": "Istirahat total, konsumsi obat anti-mual. Konsultasikan ke dokter untuk obat vestibular suppresant."
    },
    "Meniere": {
        "gejala": [
            "nyeri telinga",
            "mual muntah",
            "serangan vertigo",
            "telinga penuh"
        ],
        "solusi": "Hindari konsumsi garam berlebih dan kafein. Konsultasikan ke dokter THT untuk terapi diuretik dan rehabilitasi vestibular."
    },
    "Tumor Syaraf Pendengaran": {
        "gejala": [
            "sakit kepala",
            "tuli",
            "tubuh tak seimbang"
        ],
        "solusi": "Segera konsultasikan ke dokter spesialis saraf dan THT. Diperlukan MRI untuk konfirmasi dan rencana operasi."
    },
    "Kanker Leher Metastatik": {
        "gejala": [
            "benjolan di leher"
        ],
        "solusi": "Segera konsultasikan ke dokter onkologi untuk evaluasi sumber primer dan rencana terapi."
    },
    "Otosklerosis": {
        "gejala": [
            "tuli",
            "telinga berdenging"
        ],
        "solusi": "Konsultasikan ke dokter THT. Penanganan meliputi alat bantu dengar atau operasi stapedektomi."
    },
    "Vertigo Postular": {
        "gejala": [
            "bola mata bergerak"
        ],
        "solusi": "Lakukan manuver Epley atau Semont. Konsultasikan ke dokter THT untuk terapi repositioning kanalit."
    }
}

# Fungsi untuk menampilkan semua gejala yang tersedia
def tampilkan_daftar_gejala():
    semua_gejala = set()
    for data in knowledge_base.values():
        for g in data["gejala"]:
            semua_gejala.add(g)
    semua_gejala = sorted(semua_gejala)

    print("\nDaftar gejala yang tersedia:")
    print("-" * 40)
    for i, g in enumerate(semua_gejala, 1):
        print(f"  {i:2}. {g}")
    print("-" * 40)

# Fungsi inferensi
def diagnosa(gejala_user):
    hasil = []

    for penyakit, data in knowledge_base.items():
        cocok = [g for g in data["gejala"] if g in gejala_user]
        jumlah_cocok = len(cocok)

        if jumlah_cocok > 0:
            skor = jumlah_cocok / len(data["gejala"]) * 100
            hasil.append({
                "penyakit": penyakit,
                "cocok": cocok,
                "jumlah_cocok": jumlah_cocok,
                "total_gejala": len(data["gejala"]),
                "skor": skor,
                "solusi": data["solusi"]
            })

    hasil.sort(key=lambda x: x["skor"], reverse=True)
    return hasil

# ========================
# MAIN PROGRAM
# ========================
print("=" * 50)
print("  SISTEM PAKAR DIAGNOSA PENYAKIT THT")
print("  (Telinga, Hidung, Tenggorokan)")
print("=" * 50)

while True:
    print("\nMenu:")
    print("  1. Mulai diagnosa")
    print("  2. Lihat daftar gejala")
    print("  3. Keluar")
    pilihan = input("\nPilih menu (1/2/3): ").strip()

    if pilihan == "3":
        print("\nTerima kasih telah menggunakan Sistem Pakar THT.")
        break

    elif pilihan == "2":
        tampilkan_daftar_gejala()

    elif pilihan == "1":
        tampilkan_daftar_gejala()
        print("\nMasukkan gejala yang dialami (pisahkan dengan koma):")
        print("Contoh: demam, sakit kepala, batuk")
        user_input = input(">> ").lower()

        gejala_user = [g.strip() for g in user_input.split(",")]

        print("\n" + "=" * 50)
        print("  HASIL DIAGNOSA")
        print("=" * 50)

        hasil = diagnosa(gejala_user)

        if not hasil:
            print("\nGejala tidak dikenali atau tidak cocok dengan penyakit manapun.")
            print("Silakan konsultasikan langsung ke dokter spesialis THT.")
        else:
            print(f"\nDitemukan {len(hasil)} kemungkinan penyakit:\n")
            for i, r in enumerate(hasil[:3], 1):  # Tampilkan top 3
                print(f"[{i}] {r['penyakit']}")
                print(f"    Kesesuaian : {r['skor']:.1f}% ({r['jumlah_cocok']}/{r['total_gejala']} gejala cocok)")
                print(f"    Gejala cocok: {', '.join(r['cocok'])}")
                print(f"    Solusi     : {r['solusi']}")
                print()

            if len(hasil) > 3:
                print(f"  ... dan {len(hasil) - 3} kemungkinan lainnya.")

        print("\n[!] Hasil ini hanya referensi awal.")
        print("    Diagnosis akurat memerlukan pemeriksaan langsung oleh dokter.")

    else:
        print("Pilihan tidak valid. Masukkan 1, 2, atau 3.") 