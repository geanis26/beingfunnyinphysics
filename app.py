from flask import Flask, render_template

app = Flask(__name__)

profil = {
    "nama_lengkap": "Geanis Putri Rengganis",
    "judul_hero": "Hi, I'm Gea!",
    "prodi": "Fisika",
    "universitas": "Universitas Pendidikan Indonesia",
    "nim": "2613249",
    "badge": "ARCHIVE // Being Funny In Physics",
    "foto": "foto.jpeg"
}

daftar_tugas = [
    {
        "judul": "Tugas Algoritma & Pemrograman #1",
        "matkul": "Alpro",
        "deskripsi": "Pengolahan data menggunakan library NumPy dan Pandas.",
        "link": "#"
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
