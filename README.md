
# Task Management API

RESTful API untuk membantu mahasiswa mengelola tugas kuliah berdasarkan sisa hari menuju tenggat waktu (deadline) dan tingkat prioritas tugas.

## Fitur

- Registrasi dan login pengguna
- Autentikasi menggunakan JWT
- Menambahkan, melihat, memperbarui, dan menghapus tugas
- Pengelompokan prioritas tugas secara otomatis
- Kepemilikan tugas berdasarkan pengguna
- Validasi input
- Pengamanan password menggunakan hashing
- Pemisahan data tugas setiap pengguna

## Teknologi yang Digunakan

- Python
- Flask
- Flask-SQLAlchemy
- PostgreSQL (Neon)
- Flask-JWT-Extended
- Werkzeug Security

## Tingkat Prioritas Tugas

Prioritas tugas ditentukan secara otomatis berdasarkan sisa hari menuju deadline.

| Sisa Hari | Prioritas |
|---|---|
| 0–1 hari | URGENT |
| 2–3 hari | HIGH |
| 4–6 hari | MEDIUM |
| Lebih dari 6 hari | LOW |

## Daftar Endpoint API

| Method | Endpoint | Deskripsi | Autentikasi |
|---|---|---|---|
| POST | /register | Mendaftarkan pengguna baru | Tidak |
| POST | /login | Login dan mendapatkan JWT | Tidak |
| POST | /tasks | Menambahkan tugas | Ya |
| GET | /tasks | Melihat seluruh tugas milik pengguna | Ya |
| GET | /tasks/<task_id> | Melihat detail tugas | Ya |
| PUT | /tasks/<task_id> | Memperbarui tugas | Ya |
| DELETE | /tasks/<task_id> | Menghapus tugas | Ya |

## Autentikasi

Endpoint yang memerlukan autentikasi harus menggunakan JWT Access Token.

Token dikirim melalui header request dengan format:

Authorization: Bearer <your_access_token>

Token diperoleh setelah pengguna berhasil melakukan login.

## Struktur Database

### User
- id
- username
- password (dalam bentuk hash)

### Task
- id
- matKul
- sisaHari
- prioritas
- user_id

Setiap tugas terhubung dengan satu pengguna melalui user_id. Dengan demikian, setiap pengguna hanya dapat mengakses tugas miliknya sendiri.

## Keamanan

Beberapa mekanisme keamanan yang diterapkan:

- Autentikasi menggunakan JWT
- Password disimpan dalam bentuk hash
- Pembatasan akses tugas berdasarkan kepemilikan pengguna
- Validasi input untuk mencegah data yang tidak sesuai
- Perlindungan terhadap akses tanpa autentikasi
- SQLAlchemy ORM untuk operasi database

## Pengujian API

Pengujian API dilakukan menggunakan Postman untuk memastikan seluruh endpoint berjalan sesuai fungsinya.

Pengujian meliputi:

- Registrasi dan login pengguna
- Menambahkan, melihat, memperbarui, dan menghapus tugas
- Mengakses endpoint tanpa autentikasi
- Validasi input yang tidak sesuai
- Pengujian pemisahan data antar pengguna

## Cara Menjalankan Project

Berikut langkah-langkah untuk mencoba menjalankan API ini:

1. Clone repository ini ke komputer:

   git clone <URL_REPOSITORY>

2. Masuk ke folder project:

   cd OTI-PenugasanBackend

3. Install library yang dibutuhkan:

   pip install -r requirements.txt

4. Jalankan aplikasi:

   python app.py

Setelah aplikasi berjalan, API sudah bisa dicoba melalui Postman.

Database akan dibuat secara otomatis saat aplikasi pertama kali dijalankan.

## Dokumentasi Pengujian Postman

Postman Collection berisi kumpulan request untuk menguji seluruh endpoint API, termasuk autentikasi, pengelolaan tugas, dan pengujian keamanan.

Collection dapat diunduh melalui file berikut:

[Download Postman Collection](./postman_collection.json)
postman_collection.json)
