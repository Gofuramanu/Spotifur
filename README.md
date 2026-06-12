# Spotifur 🎵

Spotifur adalah aplikasi pemutar musik lokal sederhana (berbasis Python) yang dibuat menyerupai Spotify. Aplikasi ini menyediakan dua antarmuka: antarmuka klasik berbasis Terminal (CLI) dan antarmuka Web modern yang elegan.

## ✨ Fitur Utama

*   **Dua Mode Antarmuka:** 
    *   **Web GUI**: Tampilan modern dengan efek *Glassmorphism*, *Dark Mode*, warna aksen *vibrant*, dan animasi yang mulus. Menggunakan HTML5 Audio API untuk transisi pemutaran yang responsif.
    *   **Terminal CLI**: Pemutar musik klasik berbasis teks yang menggunakan `pygame.mixer` untuk Anda yang menyukai tampilan retro di terminal.
*   **Sistem Antrian (Queue)**: Tambahkan lagu ke antrian untuk diputar selanjutnya.
*   **Kontrol Penuh**: Fitur *Play*, *Pause*, *Next*, *Previous*, dan penggeser waktu (*Progress Bar*).
*   **Ringan & Cepat**: Backend dibangun menggunakan arsitektur web framework **Flask** yang sangat ringan.

## 🚀 Teknologi yang Digunakan

*   **Backend**: Python, Flask
*   **Audio Engine**: HTML5 `<audio>` API (Web) & Pygame (CLI)
*   **Frontend (Web)**: HTML5, CSS3 (Vanilla dengan Flexbox & CSS Variables), Vanilla JavaScript.

## 🛠️ Cara Instalasi

1. Pastikan Anda sudah menginstal Python di komputer Anda.
2. Kloning (clone) repositori ini ke komputer lokal Anda:
   ```bash
   git clone https://github.com/username/Spotifur.git
   cd Spotifur
   ```
3. Instal semua dependensi yang dibutuhkan:
   ```bash
   pip install -r requirements.txt
   ```

## 🎧 Cara Menjalankan Aplikasi

### Mode Web (Rekomendasi)
Untuk menjalankan aplikasi web dengan antarmuka grafis yang modern:
```bash
python app.py
```
Lalu buka browser Anda dan akses: `http://127.0.0.1:5000`

### Mode Terminal (CLI)
Jika Anda lebih suka menggunakan antarmuka berbasis teks di terminal:
```bash
python spotifur.py
```

## 📂 Struktur Direktori

```text
Spotifur/
│
├── app.py                # Server web backend utama (Flask)
├── spotifur.py           # Versi antarmuka Terminal (CLI)
├── requirements.txt      # Daftar dependensi Python
├── poster.jpg            # Gambar profil pengguna
│
├── templates/
│   └── index.html        # Struktur antarmuka HTML
│
└── static/
    ├── css/
    │   └── style.css     # Desain visual & efek Glassmorphism
    └── js/
        └── script.js     # Logika pemutar lagu HTML5
```

---
*Dibuat untuk memenuhi Tugas Akhir Struktur Data.*
