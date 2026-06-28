gejala = {
    "G01": "Komputer tidak mau menyala sama sekali",
    "G02": "Ada suara beep saat booting",
    "G03": "Layar blank/hitam tapi kipas menyala",
    "G04": "Komputer sering restart sendiri",
    "G05": "Blue screen error (BSOD)",
    "G06": "Komputer mati mendadak saat dipakai",
    "G07": "Kipas berisik atau tidak berputar",
    "G08": "Suhu komputer panas berlebih",
    "G09": "Hardisk berbunyi aneh (clicking)",
    "G10": "File sering corrupt atau hilang",
    "G11": "Komputer lambat saat booting",
    "G12": "Komputer lambat menjalankan aplikasi",
    "G13": "CPU usage 100% terus tanpa sebab",
    "G14": "Muncul pesan error saat booting",
    "G15": "Keyboard/mouse tidak terdeteksi",
    "G16": "Monitor tidak menampilkan gambar",
    "G17": "Komputer tidak bisa shutdown normal",
    "G18": "USB port tidak berfungsi",
}

kerusakan = {
    "H01": {
        "nama": "Kerusakan Power Supply (PSU)",
        "deskripsi": "Power Supply Unit (PSU) adalah komponen yang menyuplai daya ke seluruh bagian komputer. Jika PSU rusak, komputer tidak akan mendapatkan daya yang stabil atau bahkan tidak menyala sama sekali.",
        "saran": "Periksa kabel power, ganti PSU dengan yang baru sesuai spesifikasi (minimal 500W untuk PC standar). Pastikan tegangan listrik stabil dengan menggunakan stabilizer/AVR.",
    },
    "H02": {
        "nama": "Kerusakan RAM",
        "deskripsi": "RAM (Random Access Memory) menyimpan data sementara yang sedang diproses. RAM yang bermasalah menyebabkan sistem sering crash, blue screen, atau gagal booting dengan suara beep.",
        "saran": "Bersihkan pin RAM dengan penghapus karet, pasang kembali dengan benar. Coba gunakan satu slot RAM secara bergantian untuk mendeteksi mana yang rusak. Ganti RAM jika masih bermasalah.",
    },
    "H03": {
        "nama": "Kerusakan Motherboard",
        "deskripsi": "Motherboard adalah papan sirkuit utama yang menghubungkan semua komponen. Kerusakan motherboard dapat menyebabkan berbagai masalah kompleks mulai dari tidak menyala hingga komponen tidak terdeteksi.",
        "saran": "Periksa kapasitor motherboard (apakah ada yang menggembung/bocor). Jika motherboard masih garansi, klaim ke service center. Biaya perbaikan motherboard seringkali tidak sebanding, pertimbangkan penggantian.",
    },
    "H04": {
        "nama": "Kerusakan Hardisk/SSD",
        "deskripsi": "Hardisk/SSD adalah media penyimpanan data permanen. Tanda kerusakan meliputi suara clicking, file corrupt, dan komputer lambat. Kerusakan fisik hardisk menyebabkan data hilang permanen.",
        "saran": "Segera backup data penting jika masih bisa diakses. Gunakan tools seperti CrystalDiskInfo untuk cek kesehatan hardisk. Ganti hardisk/SSD baru dan instal ulang sistem operasi.",
    },
    "H05": {
        "nama": "Overheating (Kepanasan)",
        "deskripsi": "Overheating terjadi ketika suhu komponen melebihi batas aman. Penyebabnya bisa karena kipas tidak berfungsi, thermal paste kering, atau sirkulasi udara buruk dalam casing.",
        "saran": "Bersihkan debu dari kipas dan heatsink, ganti thermal paste processor, pastikan kipas casing berfungsi, dan posisikan komputer di tempat yang memiliki sirkulasi udara baik.",
    },
    "H06": {
        "nama": "Infeksi Virus/Malware",
        "deskripsi": "Virus atau malware adalah program berbahaya yang mengganggu kinerja sistem. Gejalanya meliputi komputer lambat, CPU usage tinggi, pop-up aneh, dan file corrupt.",
        "saran": "Scan dengan antivirus updated (Windows Defender, Malwarebytes). Boot dalam Safe Mode untuk pembersihan lebih efektif. Jika parah, backup data dan instal ulang Windows.",
    },
    "H07": {
        "nama": "Kerusakan VGA/Chipset Grafis",
        "deskripsi": "VGA (Video Graphics Array) bertanggung jawab menampilkan gambar ke monitor. Kerusakan VGA menyebabkan layar blank, artifak (garis-garis), atau monitor tidak mendeteksi sinyal.",
        "saran": "Untuk VGA card, bersihkan pin dan pasang kembali. Coba gunakan VGA onboard untuk memastikan kerusakan ada di VGA card. Ganti VGA jika tidak ada output sama sekali.",
    },
    "H08": {
        "nama": "Kerusakan Kipas/Cooling Fan",
        "deskripsi": "Kipas (fan) berfungsi mendinginkan komponen. Kipas yang rusak menyebabkan suhu meningkat drastis dan komputer akan mati otomatis untuk melindungi komponen.",
        "saran": "Bersihkan kipas dari debu, beri oli pada bearing kipas jika masih bisa diperbaiki. Ganti kipas baru jika sudah berisik atau tidak berputar sama sekali.",
    },
}

rules = [
    {
        "id": "R01",
        "antecedent": ["G01", "G14"],
        "cf_rule": 0.90,
        "consequent": "H01",
        "deskripsi": "Komputer mati total dengan pesan error saat booting"
    },
    {
        "id": "R02",
        "antecedent": ["G01"],
        "cf_rule": 0.70,
        "consequent": "H01",
        "deskripsi": "Komputer tidak mau menyala sama sekali"
    },
    {
        "id": "R03",
        "antecedent": ["G02", "G14"],
        "cf_rule": 0.85,
        "consequent": "H02",
        "deskripsi": "Suara beep disertai pesan error booting"
    },
    {
        "id": "R04",
        "antecedent": ["G02", "G03"],
        "cf_rule": 0.75,
        "consequent": "H02",
        "deskripsi": "Suara beep dan layar blank tapi kipas menyala"
    },
    {
        "id": "R05",
        "antecedent": ["G01", "G03", "G07"],
        "cf_rule": 0.80,
        "consequent": "H03",
        "deskripsi": "Komputer mati, layar blank, kipas tidak berfungsi"
    },
    {
        "id": "R06",
        "antecedent": ["G04", "G05"],
        "cf_rule": 0.70,
        "consequent": "H06",
        "deskripsi": "Restart sendiri dan blue screen"
    },
    {
        "id": "R07",
        "antecedent": ["G09", "G10"],
        "cf_rule": 0.90,
        "consequent": "H04",
        "deskripsi": "Hardisk berbunyi aneh dan file corrupt"
    },
    {
        "id": "R08",
        "antecedent": ["G07", "G08"],
        "cf_rule": 0.85,
        "consequent": "H08",
        "deskripsi": "Kipas bermasalah dan suhu panas"
    },
    {
        "id": "R09",
        "antecedent": ["G06", "G08"],
        "cf_rule": 0.80,
        "consequent": "H05",
        "deskripsi": "Komputer mati mendadak karena panas berlebih"
    },
    {
        "id": "R10",
        "antecedent": ["G03", "G16"],
        "cf_rule": 0.85,
        "consequent": "H07",
        "deskripsi": "Layar blank dan monitor tidak mendeteksi sinyal"
    },
    {
        "id": "R11",
        "antecedent": ["G05", "G06"],
        "cf_rule": 0.60,
        "consequent": "H01",
        "deskripsi": "Blue screen dan mati mendadak (indikasi PSU tidak stabil)"
    },
    {
        "id": "R12",
        "antecedent": ["G04", "G08"],
        "cf_rule": 0.70,
        "consequent": "H05",
        "deskripsi": "Restart sendiri dengan suhu panas"
    },
    {
        "id": "R13",
        "antecedent": ["G02", "G15"],
        "cf_rule": 0.65,
        "consequent": "H02",
        "deskripsi": "Beep dan periferal tidak terdeteksi"
    },
    {
        "id": "R14",
        "antecedent": ["G10", "G11"],
        "cf_rule": 0.75,
        "consequent": "H04",
        "deskripsi": "File corrupt dan booting lambat"
    },
    {
        "id": "R15",
        "antecedent": ["G12", "G13"],
        "cf_rule": 0.80,
        "consequent": "H06",
        "deskripsi": "Aplikasi lambat dengan CPU 100%"
    },
    {
        "id": "R16",
        "antecedent": ["G07", "G08"],
        "cf_rule": 0.90,
        "consequent": "H08",
        "deskripsi": "Kipas mati total dan suhu sangat panas"
    },
    {
        "id": "R17",
        "antecedent": ["G11", "G12", "G13"],
        "cf_rule": 0.70,
        "consequent": "H06",
        "deskripsi": "Kombinasi lambat booting, aplikasi lambat, dan CPU tinggi"
    },
    {
        "id": "R18",
        "antecedent": ["G03", "G07", "G08"],
        "cf_rule": 0.75,
        "consequent": "H03",
        "deskripsi": "Motherboard mengalami overheat dan kipas mati"
    },
    {
        "id": "R19",
        "antecedent": ["G04", "G17"],
        "cf_rule": 0.60,
        "consequent": "H05",
        "deskripsi": "Komputer restart dan tidak bisa shutdown normal"
    },
]
