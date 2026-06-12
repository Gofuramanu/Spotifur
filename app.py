import os
from flask import Flask, jsonify, send_from_directory, render_template

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Data statis lagu (mengikuti struktur spotifur.py)
lagu_list = [
    {"id": "mangu", "title": "Mangu", "file": "lagu1.mp3", "artist": "Unknown Artist"},
    {"id": "nina", "title": "Nina", "file": "lagu2.mp3", "artist": "Unknown Artist"},
    {"id": "niki", "title": "Niki", "file": "lagu3.mp3", "artist": "Unknown Artist"},
    {"id": "banyu_langit", "title": "Banyu Langit", "file": "lagu4.mp3", "artist": "Unknown Artist"},
    {"id": "see_you_again", "title": "See You Again", "file": "lagu5.mp3", "artist": "Unknown Artist"},
    {"id": "birds_of_feather", "title": "Birds of Feather", "file": "lagu6.mp3", "artist": "Unknown Artist"},
    {"id": "komang", "title": "Komang", "file": "lagu7.mp3", "artist": "Unknown Artist"},
    {"id": "lantas", "title": "Lantas", "file": "lagu8.mp3", "artist": "Unknown Artist"},
    {"id": "to_the_bone", "title": "To The Bone", "file": "lagu9.mp3", "artist": "Unknown Artist"},
    {"id": "disini_dibatas_kota_ini", "title": "Disini Dibatas Kota Ini", "file": "lagu10.mp3", "artist": "Unknown Artist"}
]

@app.route('/')
def index():
    """Menampilkan antarmuka utama (HTML)"""
    return render_template('index.html')

@app.route('/api/songs', methods=['GET'])
def get_songs():
    """Mengembalikan daftar lagu dalam format JSON"""
    return jsonify(lagu_list)

@app.route('/audio/<filename>', methods=['GET'])
def get_audio(filename):
    """Menyajikan file MP3 untuk diputar di browser"""
    return send_from_directory(BASE_DIR, filename)

if __name__ == '__main__':
    print("Memulai Server Spotifur Web...")
    print("Buka browser dan akses: http://127.0.0.1:5000")
    # debug=True memudahkan pengembangan, host 0.0.0.0 agar bisa diakses di jaringan lokal
    app.run(debug=True, host='0.0.0.0', port=5000)
