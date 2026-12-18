<div align="center">

# 🗣️ Penjelas Ulang

**AI yang menjelaskan ulang omongan client yang muter-muter, lalu memvalidasi maksudnya.**

_An AI assistant that turns rambling client briefs into a structured, validated summary._

`Python 3.10+` · `FastAPI` · `Google Gemini` · `Vanilla JS` · `ESP32 (dalam pengerjaan)`

**[Masalah](#-masalah-yang-diselesaikan)** · **[Cara kerja](#-cara-kerja)** · **[Mulai cepat](#-mulai-cepat)** · **[Deploy](#-deploy-ke-render)** · **[Hardware](#-prototype-voice-recorder-sedang-dibuat)** · **[Roadmap](#-status--roadmap)**

</div>

---

> [!NOTE]
> **Status proyek:** web app **berjalan**. Perangkat voice recorder (ESP32) masih **tahap perencanaan**: riset, daftar komponen, dan endpoint server sudah ada, perangkat dan firmware belum dibuat.

## 🎯 Masalah yang diselesaikan

Pemilik bisnis sering kesulitan memahami penjelasan client yang berputar-putar: topik lompat-lompat, istilah campur Indonesia-Inggris-slang, dan banyak hal yang diasumsikan tanpa diucapkan. Hasilnya salah paham, revisi berulang, dan kebutuhan yang terlewat.

**Penjelas Ulang** mengubah omongan seperti itu menjadi sesuatu yang jelas dan bisa divalidasi, **tanpa mengarang** informasi yang tidak pernah disebut client.

| Sebelum                                                                            | Sesudah                                                                                                        |
| ---------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- |
| "Pokoknya yang seamless gitu lah mas, kayak marketplace tapi bukan marketplace..." | Inti, daftar kebutuhan, bagian ambigu, asumsi tersembunyi, dan pertanyaan validasi yang siap dikirim ke client |

## ⚙️ Cara kerja

```mermaid
flowchart LR
    A[🎙️ Client bicara] --> B[Rekam suara<br/>HP / perangkat mini*]
    B --> C[Teks atau audio WAV]
    C --> D[🌐 Website Penjelas Ulang<br/>FastAPI]
    D --> E[Transkripsi<br/>Gemini]
    E --> F[Analisis 12 bagian<br/>Gemini + prompt.md]
    F --> G[✅ Penjelasan ulang<br/>+ pertanyaan validasi]
    G --> H[Pemilik validasi ke client]
```

<sub>\* Perangkat mini masih dalam pengerjaan, lihat [bagian hardware](#-prototype-voice-recorder-sedang-dibuat).</sub>

## ✨ Fitur

|     | Fitur                      | Keterangan                                                      |
| --- | -------------------------- | --------------------------------------------------------------- |
| 🎤  | **3 cara input**           | Ketik/tempel teks, rekam langsung di browser, atau upload audio |
| 📝  | **Transkripsi otomatis**   | Hasilnya masuk kotak teks yang masih bisa diedit                |
| 🔊  | **Perekam WAV di browser** | 16 kHz mono, ada player untuk memutar ulang                     |
| 🧩  | **Analisis 12 bagian**     | Label `[JELAS]` `[PERLU KONFIRMASI]` `(Asumsi)` `(Ambigu)`      |
| 🌏  | **Bahasa campur-campur**   | Indonesia, Inggris, slang, istilah teknis                       |
| ❓  | **Bertanya balik**         | Kalau informasi kurang, AI bertanya, bukan menebak              |
| ♻️  | **Prompt tanpa restart**   | Edit `prompt.md`, langsung berlaku di request berikutnya        |
| 📋  | **Salin & ekspor**         | Salin per bagian, salin semua, download `.md`                   |
| 🕘  | **Riwayat 20 terakhir**    | Disimpan di browser, bukan di server                            |
| 🔐  | **Kode akses**             | Kode salah = AI tidak dipanggil, kuota API aman                 |
| 🌗  | **Monochrome responsif**   | Terang/gelap, 2 kolom di desktop, 1 kolom di HP                 |

## 🧠 Format hasil: 12 bagian

<details>
<summary><b>Klik untuk melihat semua bagian</b></summary>

|  #  | Bagian                         | Isi                                                |
| :-: | ------------------------------ | -------------------------------------------------- |
|  1  | Penjelasan Ulang               | Maksud client dengan bahasa lebih jelas dan runtut |
|  2  | Inti Pembicaraan               | 1-3 kalimat inti                                   |
|  3  | Poin-Poin Utama                | Daftar poin penting                                |
|  4  | Tujuan atau Kebutuhan          | Apa yang sebenarnya diinginkan                     |
|  5  | Informasi yang Sudah Jelas     | Fakta pasti, label `[JELAS]`                       |
|  6  | Informasi yang Masih Kurang    | Label `[PERLU KONFIRMASI]`                         |
|  7  | Bagian yang Ambigu             | Kalimat berarti ganda beserta alasannya            |
|  8  | Asumsi yang Terbaca            | Hal yang dianggap sudah jelas, label `(Asumsi)`    |
|  9  | Hal yang Perlu Dipertimbangkan | Untuk keputusan atau perencanaan                   |
| 10  | Risiko Jika Salah Memahami     | Dampak kalau salah tafsir                          |
| 11  | Pertanyaan Validasi            | Berprioritas, siap dikirim ke client               |
| 12  | Ringkasan Akhir                | Satu paragraf rangkuman                            |

</details>

> [!IMPORTANT]
> Aturan utama AI: **jangan mengarang informasi baru**, jangan memaksakan solusi, dan tandai semua asumsi. Lihat [`prompt.md`](prompt.md).

## 🏗️ Arsitektur

```mermaid
flowchart TB
    subgraph Browser
      UI[index.html<br/>rekam WAV, edit teks, riwayat]
    end
    subgraph Server[FastAPI - server.py]
      V[/api/verify/]
      T[/api/transcribe/]
      X[/api/explain/]
      P[(prompt.md)]
    end
    G[(Gemini API)]
    UI --> V
    UI --> T
    UI --> X
    T --> G
    X --> G
    P -.dibaca tiap request.-> X
```

- **Backend:** FastAPI + SDK `google-genai`
- **Frontend:** satu file `index.html`, tanpa framework dan tanpa build step
- **Tanpa database:** riwayat di `localStorage` browser, server tidak menyimpan data
- **Hosting:** PC Windows lokal, atau Render (free tier) untuk HTTPS permanen

## 🚀 Mulai cepat

<details open>
<summary><b>Windows (paling mudah)</b></summary>

1. Install Python 3.10+ dari [python.org](https://python.org) (centang _Add Python to PATH_).
2. Salin `.env.example` jadi `.env`, isi `GEMINI_API_KEY` (dari [aistudio.google.com](https://aistudio.google.com)).
3. Klik dua kali `start.bat`. Browser terbuka di http://127.0.0.1:8000.

</details>

<details>
<summary><b>Manual (Windows / macOS / Linux)</b></summary>

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # lalu isi GEMINI_API_KEY
uvicorn server:app --host 127.0.0.1 --port 8000
```

</details>

<details>
<summary><b>Dari HP di WiFi yang sama</b></summary>

Jalankan `start-hp.bat`, lalu buka `http://IP-PC:8000` dari HP. **Isi `APP_PASSWORD`**, karena siapa pun di WiFi itu bisa mengakses.

> [!WARNING]
> Mikrofon HP **tidak berfungsi** lewat `http://`. Browser hanya mengizinkan mic di HTTPS atau `localhost`. Pakai Upload audio, atau deploy ke Render.

</details>

## ☁️ Deploy ke Render

HTTPS membuat tombol rekam di HP berfungsi dan PC tidak perlu menyala.

1. Push repo ke GitHub. **Pastikan `.env` tidak ikut** (sudah diatur di `.gitignore`).
2. Di [render.com](https://render.com): **New → Web Service** → pilih repo. Render membaca `render.yaml`.
3. Isi Environment: `GEMINI_API_KEY` dan `APP_PASSWORD`.
4. Deploy, buka `https://nama-app.onrender.com` di HP, lalu pilih **Add to Home screen**.

> [!TIP]
> Layanan gratis Render "tidur" kalau lama tidak dipakai, jadi akses pertama bisa lambat.

## 🔧 Konfigurasi

| Variabel         | Wajib | Keterangan                                                         |
| ---------------- | :---: | ------------------------------------------------------------------ |
| `GEMINI_API_KEY` |  ✅   | API key Gemini                                                     |
| `LLM_MODEL`      |  ➖   | Default `gemini-3.5-flash-lite`. Ganti kalau model tidak tersedia  |
| `APP_PASSWORD`   |  ⚠️   | Wajib untuk hosting publik. Kosong = kotak kode akses tidak muncul |

## 🔌 API

| Method | Endpoint          | Fungsi                                  |
| ------ | ----------------- | --------------------------------------- |
| `GET`  | `/`               | Halaman website                         |
| `GET`  | `/api/config`     | Info kode akses dan model aktif         |
| `GET`  | `/api/verify`     | Cek kode akses (header `X-Access-Code`) |
| `POST` | `/api/transcribe` | Audio WAV (field `audio`) → teks        |
| `POST` | `/api/explain`    | Teks → analisis 12 bagian (Markdown)    |

Batas: audio ±18 MB (sekitar 8 menit WAV 16 kHz mono), teks 20.000 karakter.

```bash
curl -X POST http://127.0.0.1:8000/api/transcribe \
  -H "X-Access-Code: KODE_KAMU" \
  -F "audio=@rekaman.wav"
```

## 📁 Struktur repo

```text
penjelas-ulang/
├── server.py                        # backend FastAPI
├── index.html                       # tampilan website
├── prompt.md                        # instruksi AI (edit tanpa restart)
├── requirements.txt
├── render.yaml                      # konfigurasi deploy Render
├── start.bat                        # jalankan di PC Windows
├── start-hp.bat                     # akses dari HP (WiFi sama)
├── .env.example                     # contoh konfigurasi, tanpa rahasia
├── data-uji/
│   └── pertanyaan-campur-aduk.txt   # 5 contoh omongan client untuk tes
├── hardware/
│   └── daftar-komponen.txt          # BOM + peta kabel voice recorder
└── docs/
    └── catatan-pengembangan.md      # log keputusan dan perjalanan proyek
```

## 🔴 Prototype voice recorder (sedang dibuat)

> [!CAUTION]
> **Belum jadi.** Perangkat belum dirakit dan firmware belum ditulis. Yang sudah ada: riset arsitektur, daftar komponen, estimasi biaya, dan endpoint server yang siap menerima audio.

Tujuannya perangkat saku kecil: **tekan satu tombol untuk rekam, hasil penjelasannya muncul di HP**.

```mermaid
flowchart LR
    B[🔘 Tombol] --> E[ESP32 + mic INMP441]
    E --> S[(microSD<br/>WAV 16 kHz)]
    S -->|tekan lagi = stop| W[📶 WiFi / hotspot HP]
    W -->|POST /api/transcribe| SV[Server<br/>transkripsi + penjelasan]
    SV --> TG[💬 Bot Telegram]
    TG --> HP[📱 Muncul di HP]
```

| Komponen            | Fungsi                                              |
| ------------------- | --------------------------------------------------- |
| ESP32 DevKit V1     | Mikrokontroler + WiFi                               |
| Mic I2S INMP441     | Menangkap suara digital                             |
| Modul microSD (SPI) | Menyimpan rekaman (RAM ESP32 hanya cukup ±15 detik) |
| Tombol + LED        | Mulai/stop rekam + indikator                        |

**Target biaya:** maksimal **Rp200 ribu**. Detail dan peta kabel ada di [`hardware/daftar-komponen.txt`](hardware/daftar-komponen.txt).

<details>
<summary><b>Keputusan desain</b></summary>

- **Telegram, bukan aplikasi Notes:** Apple Notes, Samsung Notes, dan Google Keep tidak punya API terbuka (belum diverifikasi penuh). Bot Telegram gratis, teksnya bisa dicari dan di-pin.
- **Stop lewat tombol (soft-stop):** memutus daya saat merekam membuat file WAV tidak tertutup dan gagal terupload.
- **Rekam ke SD dulu, baru upload:** tahan terhadap WiFi putus.

</details>

| Fase | Isi                                                          | Status |
| :--: | ------------------------------------------------------------ | :----: |
|  0   | Validasi alur dengan rekaman HP + upload di website          |   ✅   |
|  1   | Breadboard ESP32 + INMP441 + SD + tombol, rekam WAV          |   ⬜   |
|  2   | Firmware upload WiFi + endpoint `/api/device` + bot Telegram |   ⬜   |
|  3   | Casing + baterai                                             |   ⬜   |

## 🗺️ Status & roadmap

- [x] Data uji 5 contoh omongan client
- [x] Prompt divalidasi (ChatGPT dan Gemini)
- [x] Website FastAPI + Gemini (teks, rekam, upload audio)
- [x] Prompt 12 bagian + desain monochrome responsif
- [x] Kode akses, riwayat, ekspor `.md`
- [x] Riset hardware, BOM, estimasi biaya
- [ ] Tes 4 data uji tersisa dan perbaikan prompt
- [ ] Beli komponen, tes mic INMP441 sendirian
- [ ] Firmware rekam toggle + upload WiFi
- [ ] Endpoint `/api/device` + bot Telegram
- [ ] Casing dan baterai

## 🔒 Privasi & etika

- **Minta izin client sebelum merekam pembicaraan.**
- Audio dan teks dikirim ke layanan Gemini (Google) untuk diproses.
- Server tidak menyimpan data. Riwayat hanya ada di browser perangkat itu.
- Jangan commit `.env`, API key, atau kode akses ke repo publik.
- Hasil AI adalah **alat bantu validasi**, bukan kebenaran final. Selalu konfirmasi ke client.

## 💡 Yang dipelajari

- Nama model AI bisa berubah atau tidak tersedia untuk akun baru, jadi disimpan di env var `LLM_MODEL`, bukan ditulis tetap di kode.
- Mic browser hanya jalan di HTTPS atau localhost, sehingga hosting jadi kebutuhan nyata untuk rekam dari HP.
- Perekam bawaan browser menghasilkan audio yang sulit diputar ulang dan ditranskripsi. Merekam langsung ke WAV 16 kHz mono jauh lebih stabil.
- Prompt sebagai file terpisah mempercepat iterasi: ubah, tes, ulangi tanpa restart.
- Validasi masalah dulu dengan alat yang sudah ada sebelum membangun hardware.

## 👤 Pembuat

**M Raffa Izzel H**

[GitHub](https://github.com/RaffaHmii) · [LinkedIn](https://www.linkedin.com/in/m-raffa-izzel-hendro) · [Portfolio](https://raffaportfolio.vercel.app/)
