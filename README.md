# UTBrew – Your Virtual Barista

Chatbot sederhana berbasis Flask yang berperan sebagai "virtual barista" untuk memberi rekomendasi minuman kopi sesuai preferensi kata kunci pengguna (pahit, manis, creamy, dingin, panas, mood, dll). Sistem ini memakai pendekatan rule-based (pencocokan keyword) dengan data yang disimpan dalam file `data.json` sehingga mudah dikembangkan tanpa perlu model Machine Learning.

## Fitur Utama

- Respon otomatis terhadap preferensi rasa / mood (pahit, manis, ngantuk, galau, dll).
- Pencocokan kata kunci menggunakan regex word-boundary agar lebih presisi.
- Balasan acak dari kumpulan respons tiap kategori untuk variasi percakapan.
- Fallback ramah ketika keyword belum dikenali.
- Frontend ringan (HTML + vanilla JS) dengan simulasi "barista mengetik".
- Mudah menambah aturan cukup dengan meng-edit `data.json`.

## rsitektur Singkat

```
Browser (index.html + JS fetch) -> Flask (/chat) -> load data.json -> rule matching -> JSON reply
```

Komponen:

- `app.py` : Endpoint `/` (render halaman), `/chat` (API POST), fungsi normalisasi & rule-based response.
- `templates/index.html` : Antarmuka chat satu halaman.
- `data.json` : Kumpulan rules (keyword → responses), greeting, fallback.

## Konsep AI yang Dipakai

- Rule-based keyword matching.
- Normalisasi input: lowercase + pembersihan karakter non-alfanumerik.
- Regex `\b(keyword)\b` agar cocok kata utuh, mengurangi false positive.
- Random selection untuk variasi balasan.

## Struktur Direktori

```
UTBrew/
├─ app.py
├─ data.json
├─ requirements.txt
├─ templates/
│  └─ index.html
└─ README.md (ini)
```

## Prasyarat

- Python 3.10+ (disarankan)
- Pip terbaru
- Akses terminal (Windows: Command Prompt / PowerShell)

## Instalasi (Windows)

1. Clone atau download repository ini.
2. Masuk ke folder project.
3. (Opsional) Buat dan aktifkan virtual environment.
4. Install dependencies.

Contoh perintah (Command Prompt):

```
cd path\to\UTBrew
python -m venv .venv
.venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
```

Jika tidak pakai virtualenv, cukup:

```
pip install -r requirements.txt
```

## Menjalankan Aplikasi

Pastikan berada di direktori root project dan (jika dipakai) virtualenv aktif.

```
python app.py
```

Aplikasi akan berjalan pada: `http://127.0.0.1:5000/` (atau `http://localhost:5000/`). Buka di browser.

## 🔌 Endpoint API

`POST /chat`

- Request JSON:
  ```json
  { "message": "manis dan creamy" }
  ```
- Response JSON:
  ```json
  { "reply": "Caramel latte creamy, manisnya halus dan tetap kerasa kopinya." }
  ```

### Contoh Curl (PowerShell gunakan tanda kutip yang sesuai)

```
curl -X POST -H "Content-Type: application/json" -d "{\"message\":\"pahit\"}" http://127.0.0.1:5000/chat
```

## Kustomisasi Rules

Edit `data.json`:

- Tambah objek di array `rules`:

```json
{
  "keyword": ["tegang", "stress"],
  "responses": [
    "Coba hot caramel latte buat nenangin pikiran.",
    "Flat white hangat bisa bantu rileks."
  ]
}
```

- Simpan, lalu restart aplikasi (atau bisa hot-reload jika debug=True).

Tips:

- Gunakan variasi sinonim di `keyword` agar robust.
- Pastikan respons tetap ringkas & konsisten gaya.

## Pengujian Manual Cepat

Coba beberapa input di UI:

- "pahit" → rekomendasi espresso/Americano.
- "manis" → caramel/vanilla/mocha.
- "manis dan creamy" → vanilla latte / caramel latte.
- "ngantuk" → espresso / cappuccino.
- "(kata tak dikenal)" → fallback menanyakan preferensi.

## 📄 Lisensi

Gunakan bebas untuk keperluan akademik / tugas. Tambahkan attribution "UTBrew Virtual Barista" bila dipublikasikan.

## 🙌 Kredit

Dibangun dengan Python + Flask. Data rules disusun manual agar mudah diperluas.

---

Selamat ngoprek! ☕ Jika butuh dokumentasi UTS versi PDF, gunakan struktur ini sebagai referensi.
