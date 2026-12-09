# Dashboard Inventaris — UTS Pengembangan Aplikasi Web

Backend REST API untuk sistem manajemen pengguna, saldo, dan pesanan inventaris yang dibangun menggunakan **FastAPI**, **SQLAlchemy**, **Alembic**, dan **PostgreSQL (NeonDB)**.

## Fitur Utama

- **Manajemen Pengguna (`/users`)**: Tambah pengguna baru, daftar pengguna, pencarian berdasarkan nama/username (`?q=`), dan detail pengguna beserta saldo.
- **Transaksi Pesanan Atomik (`/orders`)**: Pembuatan pesanan dengan pengecekan saldo otomatis (`flush` & `rollback` saat saldo tidak mencukupi) serta proteksi *foreign key* di tingkat database.
- **Autentikasi & Validasi Data**: Validasi skema request/response dengan Pydantic dan dukungan autentikasi pengguna.
- **Migrasi Skema & Seed Data**: Pengelolaan perubahan tabel menggunakan Alembic serta dukungan data awal (`seed.json`).

## Struktur Proyek

```text
dashboard-inventaris-UTS/
├── alembic/             # Skrip migrasi database Alembic
├── alembic.ini          # Konfigurasi Alembic
├── database.py          # Koneksi engine & session SQLAlchemy ke NeonDB
├── main.py              # Aplikasi utama FastAPI & definisi endpoint
├── main_memory.py       # Versi prototipe awal berbasis in-memory
├── models.py            # Model ORM SQLAlchemy (User & Order)
├── schemas.py           # Skema validasi Pydantic
├── seed.json            # Data awal (seed) aplikasi
└── requirements.txt     # Daftar dependensi Python
