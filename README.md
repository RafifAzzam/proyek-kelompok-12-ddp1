# CodeQuest

CodeQuest adalah website belajar interaktif untuk materi Fasilkom UI. Proyek kelompok ini dibuat untuk mata kuliah Dasar-Dasar Pemrograman 1 (DDP1). Di dalamnya, pengguna dapat memilih mata kuliah, mempelajari materi dalam beberapa langkah, lalu mengerjakan kuis dan melihat pembahasannya.

## Fitur

- Materi DDP1 dan Matematika Diskret 1 disusun dalam topik dan pelajaran.
- Penjelasan materi diselingi kuis pilihan ganda.
- Jawaban kuis mendapat umpan balik dan pembahasan langsung.
- Progres pelajaran dan XP disimpan di browser menggunakan `localStorage`.
- Pelajaran berikutnya terbuka setelah pelajaran sebelumnya diselesaikan.
- Materi dan soal mendukung gambar.

Progres tersimpan di browser yang digunakan dan tidak memakai akun. Karena itu, progres tidak tersinkron ke browser atau perangkat lain.

## Teknologi

- Python dan Django untuk aplikasi web.
- HTML, CSS, dan JavaScript untuk halaman dan interaksi.
- Kelas Python `Course`, `Topic`, `Lesson`, dan `Step` untuk menyusun data pembelajaran.
- Web Audio API untuk efek suara pada umpan balik kuis.
- `localStorage` untuk menyimpan progres di browser.

## Persiapan
Pastikan Git dan Python sudah terinstal.
Proyek ini menggunakan Django 6.1.3 dan
mendukung Python 3.12, 3.13, 3.14, atau 3.15.

Langkah berikut menggunakan Windows PowerShell.

Clone repositori dari GitHub, kemudian masuk ke folder proyek:

```powershell
git clone https://github.com/RafifAzzam/proyek-kelompok-12-ddp1.git
cd proyek-kelompok-12-ddp1
```

Buat virtual environment, pasang dependensi, siapkan database lokal, lalu jalankan server:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

Buka <http://127.0.0.1:8000/> di browser. Untuk menghentikan server, tekan `Ctrl+C` di terminal. Pada penggunaan berikutnya, cukup jalankan perintah `runserver` dari folder proyek:

```powershell
.\.venv\Scripts\python.exe manage.py runserver
```

## Struktur folder

```text
config/                         Pengaturan proyek dan URL Django
learning/
  courses/                      Struktur data serta materi tiap mata kuliah
  templates/learning/           Template halaman utama dan pelajaran
  static/learning/               CSS, JavaScript, dan aset statis
  data.py                        Registry mata kuliah dan pelajaran
manage.py                        Perintah administrasi Django
requirements.txt                 Daftar dependensi Python
.gitignore                       Berkas dan folder lokal yang tidak dilacak Git
```

## Mengubah materi

Data materi disimpan per mata kuliah:

- `learning/courses/ddp1.py`
- `learning/courses/matdis1.py`

Struktur kelas untuk data kursus ada di `learning/courses/base.py`. Setiap pelajaran memiliki daftar `steps` yang berisi langkah materi (`material`) dan kuis (`quiz`). Untuk menambah pelajaran, tambahkan datanya ke topik yang sesuai dan pastikan ID pelajaran unik.

Langkah materi dapat memuat paragraf, potongan kode, kotak informasi, dan gambar. Simpan gambar di `learning/static/learning/images/`, lalu rujuk dari data materi, misalnya:

```python
{
    "type": "image",
    "src": "/static/learning/images/diagram.png",
    "caption": "Keterangan gambar",
}
```

Untuk kuis, lengkapi pertanyaan, pilihan, jawaban, dan pembahasan. Gambar kuis dapat ditambahkan melalui properti `image` dan `image_caption`.

## Pengujian

Jalankan pengujian Django dengan perintah berikut:

```powershell
.\.venv\Scripts\python.exe manage.py test
```

## Kontribusi kelompok

Kerjakan perubahan pada branch masing-masing atau branch fitur, lalu ajukan perubahan ke branch utama melalui pull request. Sebelum mengirim perubahan, tarik pembaruan terbaru dan pastikan aplikasi dapat dijalankan.

Gunakan pesan commit yang singkat dan menjelaskan perubahan, misalnya:

```text
Tambah materi perulangan for
Perbaiki tampilan kuis di layar kecil
```

Setiap anggota sebaiknya melakukan commit dari akun GitHub masing-masing untuk mencatat kontribusi sesuai pekerjaan yang dibuat. Jangan memasukkan `.venv`, database lokal, atau informasi rahasia ke repositori; aturan `.gitignore` sudah membantu mengecualikan beberapa berkas lokal tersebut.
