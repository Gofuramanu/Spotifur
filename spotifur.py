import pygame
from collections import deque
import time
import os
from mutagen.mp3 import MP3
import sys
import threading

try:
    pygame.mixer.pre_init(frequency=22050, size=-16, channels=2, buffer=512)
    pygame.mixer.init()
    print("✅ Pygame mixer berhasil diinisialisasi")
except pygame.error as e:
    print(f"❌ Error inisialisasi pygame mixer: {e}")
    print("💡 Coba jalankan dengan: SDL_AUDIODRIVER=pulse python script.py")
    sys.exit(1)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class Spotifur:
    def __init__(self):
        self.lagu_dict = {
            "mangu": ("Mangu", os.path.join(BASE_DIR, "lagu1.mp3")),
            "nina": ("Nina", os.path.join(BASE_DIR, "lagu2.mp3")),
            "niki": ("Niki", os.path.join(BASE_DIR, "lagu3.mp3")),
            "banyu langit": ("Banyu Langit", os.path.join(BASE_DIR, "lagu4.mp3")),
            "see you again": ("See You Again", os.path.join(BASE_DIR, "lagu5.mp3")),
            "birds of feather": ("Birds of Feather", os.path.join(BASE_DIR, "lagu6.mp3")),
            "komang": ("Komang", os.path.join(BASE_DIR, "lagu7.mp3")),
            "lantas": ("Lantas", os.path.join(BASE_DIR, "lagu8.mp3")),
            "to the bone": ("To The Bone", os.path.join(BASE_DIR, "lagu9.mp3")),
            "disini dibatas kota ini": ("Disini Dibatas Kota Ini", os.path.join(BASE_DIR, "lagu10.mp3"))
        }
        self.playlist = deque()
        self.riwayat = deque()
        self.sedang_diputar = None
        self.paused = False
        self.dihentikan_manual = False
        self.durasi_lagu = 0
        self.berjalan = True

    def format_waktu(self, detik):
        menit = int(detik // 60)
        detik = int(detik % 60)
        return f"{menit:02d}:{detik:02d}"

    def tampilkan_progress(self):
        if self.sedang_diputar and pygame.mixer.music.get_busy():
            posisi = pygame.mixer.music.get_pos() / 1000
            bar_length = 30
            progress = min(int((posisi / self.durasi_lagu) * bar_length), bar_length)
            bar = "=" * progress + " " * (bar_length - progress)
            print(f"\r⏳ [{bar}] {self.format_waktu(posisi)} / {self.format_waktu(self.durasi_lagu)}", end="")

    def cari_judul(self, input_judul):
        key = input_judul.lower().strip()
        return self.lagu_dict.get(key)

    def tambah_lagu_akhir(self, judul):
        lagu = self.cari_judul(judul)
        if lagu:
            self.playlist.append(lagu[0])
            print(f"🎶 Lagu '{lagu[0]}' ditambahkan ke akhir antrian.")
        else:
            print(f"⚠ Lagu '{judul}' tidak ditemukan.")

    def tambah_lagu_selanjutnya(self, judul):
        lagu = self.cari_judul(judul)
        if lagu:
            self.playlist.appendleft(lagu[0])
            print(f"⏭ Lagu '{lagu[0]}' akan diputar setelah lagu sekarang.")
        else:
            print(f"⚠ Lagu '{judul}' tidak ditemukan.")

    def putar_lagu(self, judul):
        lagu = self.cari_judul(judul)
        if lagu:
            try:
                file_lagu = lagu[1]
                if not os.path.exists(file_lagu):
                    print(f"❌ File tidak ditemukan: {file_lagu}")
                    return
                pygame.mixer.music.load(file_lagu)
                pygame.mixer.music.play()
                try:
                    audio = MP3(file_lagu)
                    self.durasi_lagu = audio.info.length
                except Exception as e:
                    print(f"⚠ Tidak bisa mendapatkan durasi lagu: {e}")
                    self.durasi_lagu = 180
                self.sedang_diputar = lagu[0]
                self.paused = False
                print(f"\n▶ Sedang memutar: {lagu[0]} ({self.format_waktu(self.durasi_lagu)})")
            except pygame.error as e:
                print(f"❌ Pygame error: {e}")
            except Exception as e:
                print(f"❌ Error tidak diketahui: {e}")
        else:
            print(f"⚠ Lagu '{judul}' tidak ditemukan.")

    def putar_lagu_tertentu(self):
        if not self.playlist:
            print("⛔ Tidak ada lagu dalam antrian.")
            return
        print("\n📜 Daftar lagu dalam antrian:")
        for i, judul in enumerate(self.playlist, 1):
            print(f"{i}. {judul}")
        try:
            pilihan = int(input("Masukkan nomor lagu yang ingin diputar: "))
            if 1 <= pilihan <= len(self.playlist):
                lagu = list(self.playlist)[pilihan - 1]
                if self.sedang_diputar:
                    self.riwayat.append(self.sedang_diputar)
                self.putar_lagu(lagu)
                self.playlist.remove(lagu)
            else:
                print("❌ Nomor tidak valid.")
        except ValueError:
            print("❌ Masukkan angka yang valid.")

    def hentikan_lagu(self):
        if pygame.mixer.music.get_busy():
            self.dihentikan_manual = True
            pygame.mixer.music.stop()
            self.sedang_diputar = None
            print("\n⏹️ Stop")
        else:
            print("⛔ Tidak ada lagu yang sedang diputar.")

    def pause_lagu(self):
        if pygame.mixer.music.get_busy():
            pygame.mixer.music.pause()
            self.paused = True
            print("⏸️ Pause")
        else:
            print("⛔ Tidak ada lagu yang sedang diputar.")

    def resume_lagu(self):
        if self.paused:
            pygame.mixer.music.unpause()
            self.paused = False
            print("▶️ Play")
        else:
            print("⛔ Tidak ada lagu yang dijeda.")

    def lagu_selanjutnya(self):
        if self.playlist:
            if self.sedang_diputar:
                self.riwayat.append(self.sedang_diputar)
            lagu = self.playlist.popleft()
            self.putar_lagu(lagu)
        else:
            print("⛔ Tidak ada lagu dalam antrian.")

    def lagu_sebelumnya(self):
        if self.riwayat:
            if self.sedang_diputar:
                self.playlist.appendleft(self.sedang_diputar)
            lagu = self.riwayat.pop()
            self.putar_lagu(lagu)
        else:
            print("⛔ Tidak ada riwayat lagu sebelumnya.")

    def lihat_antrian(self):
        print(f"\n🎵 Lagu sekarang: {self.sedang_diputar or 'Belum ada'}")
        if self.playlist:
            print("📜 Antrian lagu:")
            for i, lagu in enumerate(self.playlist, 1):
                print(f"{i}. {lagu}")
        else:
            print("✅ Tidak ada lagu dalam antrian.")

    def cek_dan_putar_berikutnya(self):
        if self.dihentikan_manual:
            self.dihentikan_manual = False
            return
        if not pygame.mixer.music.get_busy() and not self.paused and self.playlist:
            if self.sedang_diputar:
                self.riwayat.append(self.sedang_diputar)
            lagu = self.playlist.popleft()
            self.putar_lagu(lagu)

    def monitor_lagu(self):
        while self.berjalan:
            try:
                self.cek_dan_putar_berikutnya()
                time.sleep(0.5)
            except pygame.error:
                break

print("🔧 Testing audio system...")
print(f"📁 BASE_DIR: {BASE_DIR}")
print(f"📁 Looking for: {os.path.join(BASE_DIR, 'lagu1.mp3')}")
print(f"📂 Files in current directory:")
for file in os.listdir(BASE_DIR):
    if file.endswith('.mp3'):
        print(f"   🎵 {file}")

try:
    pygame.mixer.music.load(os.path.join(BASE_DIR, "lagu1.mp3"))
    print("✅ Audio system working!")
except Exception as e:
    print(f"❌ Audio system error: {e}")

app = Spotifur()
threading.Thread(target=app.monitor_lagu, daemon=True).start()

while True:
    print("\n==== Spotifur ====")
    print("1. Tambah lagu ke akhir antrian")
    print("2. Tambah lagu untuk diputar selanjutnya")
    print("3. Putar lagu dari antrian")
    print("4. Lihat antrian")
    print("5. ⏸️ Pause")
    print("6. ▶️ Resume")
    print("7. ⏩ Next")
    print("8. ⏪ Previous")
    print("9. ⏹️ Stop")
    print("0. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        judul = input("Masukkan judul lagu (bebas huruf besar/kecil): ")
        app.tambah_lagu_akhir(judul)
    elif pilihan == "2":
        judul = input("Masukkan judul lagu (bebas huruf besar/kecil): ")
        app.tambah_lagu_selanjutnya(judul)
    elif pilihan == "3":
        app.putar_lagu_tertentu()
    elif pilihan == "4":
        app.lihat_antrian()
    elif pilihan == "5":
        app.pause_lagu()
    elif pilihan == "6":
        app.resume_lagu()
    elif pilihan == "7":
        app.lagu_selanjutnya()
    elif pilihan == "8":
        app.lagu_sebelumnya()
    elif pilihan == "9":
        app.hentikan_lagu()
    elif pilihan == "0":
        print("📴 Keluar dari Spotifur.")
        app.berjalan = False
        pygame.mixer.quit()
        sys.exit()
    else:
        print("❌ Pilihan tidak valid.")

    if app.sedang_diputar and not app.paused:
        app.tampilkan_progress()

    time.sleep(0.5)
