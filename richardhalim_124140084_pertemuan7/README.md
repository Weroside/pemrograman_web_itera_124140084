# Katalog Bacaan

Richard Halim · 124140084 · RA

API ini mencatat penulis dan buku. Satu penulis bisa memiliki beberapa buku. Setiap buku menyimpan `penulis_id` yang merujuk ke tabel penulis. Untuk menghapus penulis, pindahkan atau hapus dulu buku yang masih terhubung dengannya.

## Menjalankan proyek

Siapkan Python dan PostgreSQL. Jalankan perintah berikut di PowerShell dari folder Pertemuan 7.

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -e .
createdb -h localhost -U postgres katalog_paw
Copy-Item .env.example .env
```

Isi `DATABASE_URL` di `.env` dengan nama pengguna, kata sandi, port, dan nama database PostgreSQL lokal. Jalankan migrasi dan server dengan perintah berikut.

```powershell
alembic -c development.ini upgrade head
pserve development.ini
```

## Menggunakan API

Alamat dasar server adalah `http://127.0.0.1:6543/api/v1`. Gunakan `GET` dan `POST` pada koleksi `/penulis` atau `/buku`. Untuk membaca, memperbarui, atau menghapus satu data, gunakan `GET`, `PUT`, atau `DELETE` pada alamat koleksi diikuti ID, misalnya `/buku/1`. Saat memperbarui data, cukup kirim kolom yang ingin diubah.

Contoh mencatat penulis dan buku dari terminal kedua:

```powershell
$api = 'http://127.0.0.1:6543/api/v1'
$penulis = Invoke-RestMethod "$api/penulis" -Method Post -ContentType 'application/json' -Body '{"nama":"Ayu Sari"}'
$buku = @{ judul = 'Jalan Pagi'; penulis_id = $penulis.id } | ConvertTo-Json
Invoke-RestMethod "$api/buku" -Method Post -ContentType 'application/json' -Body $buku
Invoke-RestMethod "$api/buku"
```

## Tes

Jalankan `python -m pytest -q` dari folder proyek dengan venv aktif. Tes menggunakan SQLite dalam memori dan mencakup CRUD, validasi isi permintaan, dan aturan relasi penulis–buku.
