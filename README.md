# Sistem Pakar Diagnosis Kerusakan Komputer

**Metode:** Certainty Factor (CF) — Forward Chaining  
**Tujuan:** UAS Kecerdasan Buatan  
**Tech Stack:** Python, Flask, Bootstrap 5

---

## Fitur

- 18 gejala kerusakan komputer
- 8 jenis kerusakan dengan deskripsi dan saran perbaikan
- 19 aturan inferensi dengan nilai Certainty Factor
- Forward chaining untuk pencocokan aturan
- Kombinasi CF (Certainty Factor) untuk multiple rules
- Tingkat keyakinan per gejala (Yakin / Cukup Yakin / Ragu)
- Tampilan web responsif (Desktop, Tablet, Mobile)
- Dark/Light mode toggle
- Cetak hasil diagnosis
- Siap deploy ke cloud gratis (Render.com)

---

## Struktur Program

```
sistem-pakar-cf/
├── app.py                  # Flask application (routes & main logic)
├── knowledge_base.py       # Basis pengetahuan (gejala, kerusakan, aturan + CF)
├── inference_engine.py     # Mesin inferensi (forward chaining + CF kombinasi)
├── requirements.txt        # Dependencies Python
├── runtime.txt             # Versi Python untuk deployment
├── templates/
│   └── index.html          # Tampilan web Bootstrap 5 (responsif)
├── static/
│   ├── style.css           # Custom styling
│   └── script.js           # Interaktivitas frontend
└── README.md               # Dokumentasi
```

---

## Cara Menjalankan di Lokal

### 1. Install Python 3.8+

Download dan install Python dari [python.org](https://www.python.org/downloads/).  
Centang **"Add Python to PATH"** saat instalasi.

### 2. Clone atau download project

```bash
cd path/ke/project
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Jalankan aplikasi

```bash
python app.py
```

### 5. Buka di browser

```
http://127.0.0.1:5000
```

---

## Cara Deploy ke Render.com (GRATIS)

### 1. Push ke GitHub

```bash
git init
git add .
git commit -m "Sistem Pakar CF"
git remote add origin https://github.com/username/nama-repo.git
git push -u origin main
```

### 2. Buat akun Render.com

- Buka [https://render.com](https://render.com)
- Sign up dengan GitHub

### 3. Buat Web Service baru

- Dashboard Render → **New +** → **Web Service**
- Connect GitHub repository
- Isi:

| Field | Value |
|-------|-------|
| Name | `sistem-pakar-cf` |
| Region | `Singapore` (terdekat) |
| Branch | `main` |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `gunicorn app:app` |
| Plan | **Free** |

### 4. Deploy

- Klik **Create Web Service**
- Tunggu ~2-3 menit
- ✅ Dapat URL: `https://sistem-pakar-cf.onrender.com`

---

## Cara Menggunakan

1. Buka aplikasi di browser
2. Centang **gejala** yang dialami komputer
3. Atur **tingkat keyakinan** untuk setiap gejala:
   - **Yakin (1.0)** — gejala benar-benar terjadi
   - **Cukup Yakin (0.7)** — gejala mungkin terjadi
   - **Ragu (0.4)** — gejala belum pasti
4. Klik **Proses Diagnosis**
5. Sistem akan menampilkan hasil diagnosis diurutkan dari CF tertinggi
6. Klik **Detail & Saran** untuk melihat deskripsi dan saran perbaikan

---

## Metode Certainty Factor

Certainty Factor (CF) adalah metode untuk mengakomodasi ketidakpastian dalam sistem pakar.

### Rumus CF

**CF(H, E) = MB(H, E) - MD(H, E)**

Dimana:
- CF = Certainty Factor
- MB = Measure of Belief
- MD = Measure of Disbelief
- H = Hipotesis (kerusakan)
- E = Evidence (gejala)

### Kombinasi CF (Multiple Rules)

Untuk dua CF dengan nilai positif:

```
CFcombine(CF1, CF2) = CF1 + CF2 * (1 - CF1)
```

### Perhitungan dalam Sistem

1. **CF Premis**: Untuk aturan dengan AND, CF premis = min(CF gejala)
2. **CF Kesimpulan**: CF = CF premis × CF aturan
3. **CF Final**: Kombinasi CF dari semua aturan yang terpicu untuk hipotesis yang sama

### Contoh Perhitungan

User memilih gejala:
- G01 (Komputer tidak mau menyala) — Yakin (CF = 1.0)
- G14 (Pesan error booting) — Cukup Yakin (CF = 0.7)

Aturan R01 terpicu:
- Premis: min(1.0, 0.7) = 0.7
- CF Kesimpulan: 0.7 × 0.90 = 0.63
- Hasil: H01 (PSU Rusak) dengan CF = 63%

---

## Lisensi

Proyek ini dibuat untuk tujuan pendidikan.
