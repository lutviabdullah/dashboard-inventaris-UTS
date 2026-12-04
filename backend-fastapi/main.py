import json
from pathlib import Path
from typing import Optional
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(
    title="API Dashboard Inventaris Klinik & Apotek",
    description="REST API UTS WAD untuk mengelola stok barang klinik/apotek (GET, POST, PATCH, DELETE) dari data seed JSON in-memory.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# --- Skema Pydantic (Request & Response) ---
class BarangIn(BaseModel):
    nama: str = Field(..., min_length=2, description="Nama barang")
    kategori: str = Field(..., min_length=2, description="Kategori barang")
    jumlah_stok: int = Field(..., ge=0, description="Jumlah stok (angka >= 0)")
    lokasi_gudang: str = Field(..., min_length=2, description="Lokasi rak/gudang")


class BarangUpdate(BaseModel):
    jumlah_stok: int = Field(..., ge=0, description="Jumlah stok terbaru")


class BarangOut(BaseModel):
    id: int
    nama: str
    kategori: str
    jumlah_stok: int
    lokasi_gudang: str


class PesanRespons(BaseModel):
    pesan: str


# --- Muat Seed JSON ke List In-Memory ---
SEED_PATH = Path(__file__).parent / "data_seed.json"
with open(SEED_PATH, "r", encoding="utf-8") as f:
    barang_db: list[dict] = json.load(f)


# --- Endpoints ---
@app.get("/", tags=["Root"], summary="Cek status server")
def baca_root():
    return {"pesan": "Backend FastAPI Dashboard Inventaris berjalan"}


@app.get(
    "/barang",
    tags=["Inventaris"],
    response_model=list[BarangOut],
    summary="Ambil semua data barang",
    description="Mengembalikan seluruh daftar barang inventaris. Bisa disaring dengan query parameter q.",
)
def ambil_semua_barang(q: Optional[str] = None):
    if q:
        keyword = q.lower()
        return [
            b for b in barang_db
            if keyword in b["nama"].lower() or keyword in b["kategori"].lower()
        ]
    return barang_db


@app.post(
    "/barang",
    status_code=201,
    tags=["Inventaris"],
    response_model=BarangOut,
    summary="Tambah barang baru",
    description="Menambahkan satu barang baru ke daftar inventaris dengan validasi Pydantic.",
)
def tambah_barang(barang: BarangIn):
    id_baru = max((b["id"] for b in barang_db), default=0) + 1
    data_baru = {"id": id_baru, **barang.model_dump()}
    barang_db.append(data_baru)
    return data_baru


@app.patch(
    "/barang/{barang_id}",
    tags=["Inventaris"],
    response_model=BarangOut,
    summary="Perbarui stok barang (Fitur Bonus)",
    description="Mengubah jumlah_stok barang berdasarkan id. Mengembalikan 404 jika id tidak ditemukan.",
)
def perbarui_stok_barang(barang_id: int, payload: BarangUpdate):
    for b in barang_db:
        if b["id"] == barang_id:
            b["jumlah_stok"] = payload.jumlah_stok
            return b
    raise HTTPException(status_code=404, detail="Barang tidak ditemukan")


@app.delete(
    "/barang/{barang_id}",
    tags=["Inventaris"],
    response_model=PesanRespons,
    summary="Hapus barang berdasarkan ID",
    description="Menghapus satu item barang dari daftar inventaris berdasarkan id.",
)
def hapus_barang(barang_id: int):
    for i, b in enumerate(barang_db):
        if b["id"] == barang_id:
            barang_db.pop(i)
            return {"pesan": f"Barang dengan ID {barang_id} berhasil dihapus"}
    raise HTTPException(status_code=404, detail="Barang tidak ditemukan")