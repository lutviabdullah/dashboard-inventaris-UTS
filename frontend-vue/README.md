# Dashboard Inventaris Klinik & Apotek (UTS WAD)

Aplikasi web full-stack untuk mengelola stok inventaris klinik dan apotek, dibangun menggunakan **FastAPI** (backend) dan **Vue 3 Composition API** (frontend).

- **Nama:** Lutvi Abdullah
- **NIM:** 25120400014
- **Studi Kasus:** Inventaris Klinik & Apotek (014)

---

## Fitur Utama

### Backend (`backend-fastapi`)
- REST API berbasis FastAPI dengan penyimpanan *in-memory* yang dimuat dari `data_seed.json` (22 item inventaris klinik & apotek).
- Validasi skema request & response menggunakan **Pydantic** (`BarangIn`, `BarangUpdate`, `BarangOut`).
- Konfigurasi **CORS** untuk origin frontend (`http://localhost:5173`).
- Dokumentasi interaktif **OpenAPI / Swagger UI** di `/docs`.
- Endpoint tersedia:
  - `GET /` — Cek status server.
  - `GET /barang` — Ambil seluruh daftar barang (mendukung filter query `?q=`).
  - `POST /barang` — Tambah barang baru (status `201`, validasi `422` jika tidak valid).
  - `PATCH /barang/{barang_id}` — Perbarui jumlah stok barang secara cepat.
  - `DELETE /barang/{barang_id}` — Hapus barang berdasarkan ID.

### Frontend (`frontend-vue`)
- Dibangun dengan **Vue 3 (`<script setup>`)** dan komponen terpisah (`BarangRow.vue`).
- **4 Kartu Ringkasan (*Summary Tiles*):** Total Barang, Stok Menipis + Habis, Jumlah Kategori, dan Total Unit.
- **CRUD & Kontrol Stok:** Tambah barang baru, tombol cepat `+` / `-` untuk ubah stok (`PATCH`), serta hapus barang (`DELETE`).
- **Pencarian & Pengurutan:** Filter real-time berdasarkan nama/kategori serta toggle urutan `A → Z` dan `Z → A`.
- **Manajemen State:** Menangani tampilan *loading*, *empty*, *error* (dengan tombol *Coba Lagi*), dan *success*.
- **Visualisasi & Responsivitas:** Bar chart CSS ringkasan stok per kategori serta tata letak responsif untuk Mobile (`375px`), Tablet (`768px`), dan Desktop (`1280px`).

---

## Struktur Folder

```text
.
├── backend-fastapi/
│   ├── data_seed.json
│   ├── main.py
│   └── requirements.txt
├── frontend-vue/
│   ├── src/
│   │   ├── components/
│   │   │   └── BarangRow.vue
│   │   └── App.vue
│   └── package.json
├── .gitignore
└── README.md

Menjalankan Backend 
cd backend-fastapi
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload

API berjalan di: http://127.0.0.1:8000

Swagger UI: http://127.0.0.1:8000/docs

Menjalankan Frontend 
cd frontend-vue
npm install
npm run dev

cd frontend-vue
npm install
npm run dev

Aplikasi berjalan di: http://localhost:5173

---

### 2. Commit & Push Final ke GitHub
Buka **tab Terminal baru** di VS Code (klik ikon **`+`** di pojok kanan atas panel Terminal) agar posisinya berada di folder utama `UTS-Dashboard- Inventaris %`, lalu jalankan perintah ini satu per satu:

1. Cek file yang akan di-upload (pastikan `node_modules` dan `venv` **tidak** ikut terdaftar):
   ```bash
   git status

   git add .
git commit -m "Selesaikan frontend Vue 3, integrasi API, dan dokumentasi README"
git push