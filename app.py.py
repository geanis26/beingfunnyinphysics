from flask import Flask, render_template

app = Flask(__name__)

# Data Diri
profil = {
    "nama": "Geanis", # Ganti dengan nama lengkapmu
    "panggilan": "geanis26",
    "jurusan": "Fisika - Universitas Pendidikan Indonesia",
    "bio": "Mendokumentasikan perjalanan kuliah, kode Python, dan catatan kecil di antara ritme lagu The 1975.",
    "album_tema": "Being Funny in a Foreign Language"
}

# Daftar Tugas / Proyek yang ingin di-upload
daftar_tugas = [
    {
        "judul": "Tugas Algoritma & Pemrograman #1",
        "matkul": "Alpro",
        "deskripsi": "Pengolahan data menggunakan library NumPy dan Pandas.",
        "link": "https://github.com/geanis26" # Nanti ganti ke link repo tugasmu
    },
    {
        "judul": "Artikel Analisis Semantik & Metafora",
        "matkul": "Bahasa Indonesia",
        "deskripsi": "Dari 'Gaya' Newton hingga gaya bahasa dalam karya tulis.",
        "link": "#"
    },
    {
        "judul": "Presentasi Teknologi Touch Screen",
        "matkul": "Fisika Terapan",
        "deskripsi": "Prinsip kerja kapasitif dan resistif pada layar sentuh.",
        "link": "#"
    }
]

@app.route('/')
def home():
    return render_template('index.html', profil=profil, tugas=daftar_tugas)

if __name__ == '__main__':
    app.run(debug=True)