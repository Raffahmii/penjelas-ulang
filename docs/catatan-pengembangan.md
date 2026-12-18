# Catatan Diskusi: AI Penjelas Ulang + Voice Recorder

Tanggal: 13 Desember 2026 (ide awal dicatat 12 Desember 2026)

## 1. Ide Inti
- Masalah: pemilik susah memahami penjelasan client yang muter-muter.
- Target: punya model/app AI sendiri yang membantu menjelaskan ulang dan memvalidasi maksud client.
- Fitur utama:
  - Perangkat mini voice recorder (rekaman otomatis masuk catatan di HP)
  - Mini app AI yang menjelaskan ulang secara detail

## 2. Alur
Pemilik -> pakai voice recorder -> save to note -> salin teks ke app AI -> AI jelasin ulang mendetail -> pemilik validasi ulang

## 3. Syarat Wajib AI
- Paham istilah campur-campur (Indonesia, Inggris, slang, istilah teknis)
- Kalau masih bingung, AI wajib bilang dan ajukan pertanyaan klarifikasi ke pemilik

## 4. Pertanyaan Terbuka
- Bagaimana bikin perangkat voice recorder sendiri?
- Bagaimana bikin mini app AI lewat Hugging Face?

## 5. Kesimpulan & Saran (Claude)
- JANGAN mulai dari hardware. Validasi dulu masalahnya dengan alat yang sudah ada (HP / recorder murah).
- JANGAN training model sendiri. Cukup pakai model yang sudah ada + system prompt yang bagus + speech-to-text (mis. Whisper).
- Hugging Face Space = tempat hosting app (Gradio/Streamlit) yang memanggil model lewat API, bukan "membuat model dari nol".
- Urutan kerja: (1) Prototipe app teks -> (2) tambah transkripsi audio -> (3) tes dengan rekaman client asli -> (4) baru pikirkan hardware.
- Hardware: opsi termurah dulu = beli recorder siap pakai yang punya sync ke HP; DIY (ESP32 + mic + baterai) hanya kalau sudah terbukti dipakai.

## 6. Action Plan (versi diperbaiki)
1. Kumpulkan 5-10 contoh rekaman/ucapan client yang muter-muter (data uji)
2. Tulis system prompt AI: ringkas maksud, daftar kebutuhan, istilah ambigu, pertanyaan klarifikasi
3. Bikin Hugging Face Space (Gradio): input teks -> output penjelasan + pertanyaan
4. Tambah transkripsi suara (Whisper) di app
5. Tes dengan rekaman asli, catat kesalahan, perbaiki prompt
6. Riset hardware + hitung modal (lihat estimasi di chat)

## 7. Update 13 Des 2026 (sore)
- Poin 1 SELESAI: 5 kalimat panjang campur aduk sudah terkumpul, cocok untuk data uji.
- Poin 2 SELESAI: dites di ChatGPT, flow bagus (poin -> requirement -> pertanyaan). Tambahan yang diminta: 1 kalimat panjang berisi penjelasan ulang detail + pertanyaan yang masih bingung.
- Poin 3 DIKERJAKAN: kode Hugging Face Space (Gradio) sudah dibuat: app.py, requirements.txt, README.md.
  - Input: teks, rekam mic, upload audio (Whisper) -> LLM -> 5 bagian output (poin, requirement, istilah ambigu, pertanyaan, ringkasan 1 kalimat panjang).
  - Ada tombol download hasil .md untuk disimpan ke Files/Notes HP.
  - Model bisa diganti lewat variable LLM_MODEL / STT_MODEL tanpa ubah kode.
  - Syarat deploy: buat Space (SDK Gradio), upload 3 file, tambah secret HF_TOKEN.
- Budget hardware: maks Rp200 rb, harus sudah bisa save to note ke HP. (Belum diriset.)
- Loop kerja berikutnya: ulang tes (data uji) -> catat salah -> perbaiki prompt, sampai stabil, baru hardware.

## 8. Perjalanan hosting / mesin AI (13 Des 2026)
- HF Space Gradio sekarang butuh paket PRO (hanya Static yang gratis) -> tidak dipakai.
- Colab + Gradio jalan, tapi link gradio.live mati kalau sesi Colab berhenti (tidak permanen).
- HF Inference Providers error 402 Payment Required (kredit habis) -> diganti.
- Groq: halaman login error di sisi mereka -> dilewati.
- Gemini: model gemini-2.5-flash ditolak (tidak tersedia untuk pengguna baru); ganti ke gemini-3.5-flash-lite -> BERHASIL, hasil terstruktur bagus.
- Pelajaran: nama model bisa berubah, selalu simpan di env var LLM_MODEL.

## 9. Update sore (website baru, versi permanen)
- Keputusan: bikin website sendiri (FastAPI + index.html), bukan Gradio. Alasan: desain bisa diatur, rekaman bisa diputar ulang, bisa di-hosting.
- Masalah rekaman lama (suara hilang saat diputar, transkripsi tidak jadi) -> diganti perekam WAV di browser (16 kHz mono) + player untuk putar ulang. Upload audio di-decode di browser jadi WAV juga.
- Alur baru: rekam/upload -> transkripsi otomatis masuk kotak teks (bisa diedit) -> klik Jelasin ulang -> hasil per kartu (pertanyaan disorot kuning, ringkasan 1 kalimat ada tombol Salin).
- Fitur: salin semua, download .md, riwayat 20 terakhir (di browser), tema terang/gelap, kode akses (APP_PASSWORD) untuk hosting publik.
- Mikrofon browser butuh https atau localhost. PC user tidak punya mic -> test rekam dari HP via hosting https, atau pakai Upload audio.
- Dua jalur permanen: (a) PC Windows via start.bat (gratis, hidup selama PC nyala); (b) Render via render.yaml (bisa dari HP, bisa tidur kalau lama tidak dipakai).
- Untuk hardware nanti: perangkat cukup kirim WAV ke POST /api/transcribe (field audio).
- Status tes: server dites lokal (kode akses, validasi, error ramah) OK; JS lolos cek syntax. BELUM dites dengan API key Gemini asli dan BELUM dites rekam di browser sungguhan.

## 10. Update malam (prompt 12 bagian + desain monochrome)
- User konfirmasi: versi website sebelumnya, input teks dan audio SUDAH jalan (walau hasil audio tes kurang jelas).
- Prompt final dari user: 12 bagian (Penjelasan Ulang, Inti, Poin Utama, Tujuan/Kebutuhan, Info Jelas, Info Kurang, Ambigu, Asumsi, Hal Dipertimbangkan, Risiko, Pertanyaan Validasi, Ringkasan Akhir). Disimpan di prompt.md, dibaca server tiap request: edit file itu = prompt berubah tanpa restart.
- Label: [JELAS], [PERLU KONFIRMASI], (Asumsi), (Ambigu) tampil sebagai tag.
- Desain: monochrome minimalis, terang/gelap, desktop 2 kolom (input kiri sticky, hasil kanan), mobile 1 kolom, kartu bisa dilipat, tombol Salin di bagian 1, 11, 12 (11 = pertanyaan untuk dikirim ke client).
- Batas output model dinaikkan ke 8000 token karena 12 bagian.
- Dites: parser 12 bagian, render desktop + mobile (screenshot dengan hasil palsu), tanpa error JS. BELUM dites dengan jawaban Gemini asli untuk prompt baru.

## 11. Update: sidebar nempel, loading, kode akses, akses HP
- User puas dengan desain monochrome ("josjis").
- Layout: sidebar kiri nempel penuh tinggi layar (kode akses, teks, rekam/upload, riwayat, scroll sendiri kalau panjang), hasil di kanan. Header hasil (Ciutkan/Salin/Download) ikut menempel saat scroll. Di HP: sidebar di atas, hasil di bawah.
- Animasi: spinner di tombol + kartu "Lagi memahami omongannya..." dengan bar shimmer; hasil lama diredupkan. Spinner kecil juga muncul saat transkripsi/baca audio.
- Kode akses: kalau APP_PASSWORD diisi dan kode salah, AI TIDAK dipanggil (server menolak 401). Sekarang kode dicek langsung via /api/verify ("Kode benar" / "Kode salah"), dan tombol Jelasin ulang diblok dengan pesan jelas. Kalau APP_PASSWORD kosong (PC sendiri), kotak kode tidak muncul.
- Akses HP: (1) satu WiFi lewat start-hp.bat -> http://IP-PC:8000, tapi mic HP TIDAK jalan (butuh https); (2) hosting Render -> https permanen, mic jalan, bisa Add to Home screen.
- Hosting: perlu kalau mau pakai dari HP di mana saja / rekam suara dari HP / hardware nanti (butuh endpoint selalu hidup). Tidak perlu kalau hanya dipakai di PC.
- Dites: kode salah memblokir, kode benar lolos, spinner tampil, sidebar tetap menempel, tanpa error JS (dengan hasil AI palsu). BELUM dites dengan Gemini asli untuk prompt 12 bagian.

## 12. Update 15 Des: desain final website + riset hardware
- Website: hasil full-bleed (nempel sidebar dan tepi kanan), riwayat jadi tombol + popup, tombol Rekam/Upload/Kosongkan sama lebar, copyright di dasar sidebar (ganti `var OWNER` di index.html). Stack: FastAPI (server.py) + index.html + prompt.md.
- RISET HARDWARE (perangkat rekam on/off -> teks masuk ke HP):
  - Arsitektur termurah: ESP32 DevKit + mic I2S INMP441 + modul microSD + 1 tombol toggle + LED. Tekan = mulai rekam ke SD (WAV 16 kHz mono), tekan lagi = stop, simpan file, sambung WiFi, upload ke server (POST /api/transcribe), server transkripsi + jelasin, lalu kirim teks ke Telegram bot = muncul di HP sebagai catatan.
  - "Off" harus tombol soft-stop, BUKAN memutus daya: kalau daya diputus saat merekam, file WAV belum ditutup dan tidak terupload. Sakelar daya terpisah boleh ada.
  - Kenapa SD: RAM ESP32 cuma cukup ~15 detik rekaman. 16 kHz 16-bit mono = ~32 KB/s = ~1,9 MB/menit. Batas server 18 MB (~9 menit) -> pecah rekaman tiap ~5 menit.
  - Kenapa Telegram, bukan Notes: Apple Notes / Samsung Notes / Google Keep (akun pribadi) tidak punya API terbuka (setahu gua, belum diverifikasi). Telegram bot gratis, teks sampai di HP, bisa dicari dan dipin. Batas 4096 karakter per pesan (server perlu memecah).
  - WiFi: ESP32 cuma 2,4 GHz. Di luar rumah harus hotspot HP menyala (iPhone: aktifkan "Maximize Compatibility"). Alternatif: rekam di SD, upload nanti saat ada WiFi rumah.
  - Jebakan INMP441 (dari forum Arduino): data 24-bit dalam frame 32-bit (shift salah = noise/hening), pin L/R ke GND = kanal kiri, tes mic sendirian dulu sebelum digabung. Soldering header rapi.
  - Alternatif tanpa kabel: XIAO ESP32S3 Sense (mic + slot SD + charger baterai bawaan). Harga TIDAK berhasil dicek (Tokopedia butuh JavaScript), kemungkinan di atas budget.
- HARGA (verified = cek langsung ke halaman Tokopedia, lainnya estimasi):
  - INMP441: Rp47.775 (verified, Tokopedia alfaelectro, stok 327, data tersimpan 25 Nov 2026)
  - ESP32 DOT DevKit V1: Rp100.000 (verified, Tokopedia KelasRobot, data 14 Des 2026; penjual lain mungkin lebih murah, belum dicek)
  - Estimasi (belum dicek): modul microSD ~Rp5-15 rb, tombol + LED + resistor + jumper + PCB ~Rp15-25 rb, microSD pakai bekas, casing ~Rp10-25 rb; baterai LiPo + TP4056 ~Rp30-60 rb (bisa dilewati kalau pakai powerbank yang sudah ada).
  - Total perkiraan: ~Rp180-200 rb (pakai powerbank, ESP32 lebih murah) sampai ~Rp250-280 rb (dengan baterai sendiri). Budget Rp200 rb: mepet tapi mungkin.
- Catatan etika/privasi: minta izin client sebelum merekam; audio dikirim ke Gemini (Google) dan teks ke Telegram.
- Fase kerja: (0) rekam pakai HP + upload di website untuk validasi alur, Rp0; (1) breadboard ESP32+INMP441+SD+tombol, rekam WAV ke SD, tes di website; (2) firmware upload WiFi + endpoint server /api/device + Telegram bot; (3) casing + baterai.
- Berikutnya: gua bisa tulis firmware Arduino (rekam toggle, simpan WAV, upload) dan endpoint server + Telegram.

## 13. Status
- [x] Data uji 5 kalimat
- [x] Prompt flow divalidasi (ChatGPT dan Gemini)
- [x] App versi Colab jalan dengan Gemini
- [x] Website baru dibuat (server.py, index.html, start.bat, render.yaml)
- [x] Prompt 12 bagian dipasang + desain monochrome
- [x] Jalankan versi terbaru di PC / Render dan tes dengan API key asli
- [x] Tes rekam suara dari HP (https) dan upload audio
- [x] Tes 4 data uji sisanya, perbaiki prompt kalau perlu
- [x] Riset hardware (arsitektur + estimasi harga, lihat bagian 12)
- [ ] Beli komponen, tes mic INMP441 sendirian
- [ ] Firmware rekam toggle + upload, endpoint /api/device + Telegram bot
- [ ] Siapkan screenshot (desktop + mobile) untuk LinkedIn/portfolio (README sudah tanpa gambar)
- [ ] Upload ke GitHub (tanpa .env)
- [ ] Tambah ke portfolio
- [ ] Posting LinkedIn + tambah di bagian Projects

## 14. Update 18 Des 2026: publikasi ke GitHub, portfolio, LinkedIn
- Tujuan baru: publikasikan proyek ke GitHub, portfolio, dan LinkedIn, dengan README lengkap. Prototype voice recorder dijelaskan jujur sebagai "sedang direncanakan/dibuat".
- Tiga item tes yang belum tercentang (jalankan dengan API key asli, tes rekam dari HP https + upload audio, tes data uji sisanya) dikonfirmasi user SUDAH selesai -> dicentang di bagian 13.
- Hasil baca zip Model-AI.zip: ada app (server.py, index.html, prompt.md, render.yaml, .bat), daftar-komponen.txt, Pertanyaan-campur-aduk.txt, point.md.
- TEMUAN KEAMANAN: ada file `penjelas-ulang/.env` berisi GEMINI_API_KEY dan APP_PASSWORD terisi. JANGAN di-upload ke GitHub. Dibuat .gitignore + .env.example. Disarankan rotasi (buat ulang) API key di aistudio.google.com sebagai pencegahan.
- README lama menyebut `.env.example` tapi file itu tidak ada di zip -> dibuat baru.
- Keputusan struktur repo: file app ditaruh di root repo (supaya render.yaml dan README lama tetap valid), plus folder data-uji/, hardware/, docs/. Folder __pycache__ tidak ikut.
- File dibuat: README.md lengkap (ada bagian "Prototype voice recorder (sedang dibuat)"), .gitignore, .env.example, materi portfolio + LinkedIn.
- Yang masih perlu dilakukan user: ganti link GitHub/LinkedIn/Portfolio di README, ambil screenshot, putuskan lisensi, cek output 5 data uji sebelum diposting.

## 15. Update 18 Des 2026 (lanjutan): README versi tanpa gambar
- README ditulis ulang tanpa gambar/badge/screenshot, tapi tetap menarik di GitHub: header tengah, diagram Mermaid (alur, arsitektur, alur hardware), callout `> [!NOTE/WARNING/CAUTION]`, tabel, bagian lipat `<details>`, emoji.
- Folder docs/screenshots dihapus dari repo. Screenshot sekarang hanya opsional untuk LinkedIn/portfolio.
- Bagian hardware di README diberi callout CAUTION: belum jadi, tahap perencanaan.
- Panduan step by step diberikan di chat: (1) amankan key, (2) tes lokal, (3) push GitHub, (4) rapikan profil repo, (5) portfolio, (6) LinkedIn.
- Sisa yang harus dilakukan user: ganti GANTI-USERNAME / GANTI-LINK-PORTFOLIO di README, rotasi API key, push, posting.

