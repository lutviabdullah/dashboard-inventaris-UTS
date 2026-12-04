<script setup>
import { ref, computed, onMounted } from "vue";
import BarangRow from "./components/BarangRow.vue";

const API_URL = "http://127.0.0.1:8000/barang";

const daftarBarang = ref([]);
const statusRequest = ref("loading"); // loading | empty | error | success
const pesanError = ref("");

const queryPencarian = ref("");
const arahUrut = ref("asc"); // asc (A-Z) | desc (Z-A)

const formBaru = ref({
  nama: "",
  kategori: "",
  jumlah_stok: 0,
  lokasi_gudang: "",
});
const sedangMenyimpan = ref(false);
const pesanForm = ref("");

async function muatBarang() {
  statusRequest.value = "loading";
  pesanError.value = "";
  try {
    const res = await fetch(API_URL);
    if (!res.ok) throw new Error(`HTTP Error: ${res.status}`);
    const data = await res.json();
    daftarBarang.value = data;
    statusRequest.value = data.length === 0 ? "empty" : "success";
  } catch (err) {
    console.error("Gagal memuat inventaris:", err);
    pesanError.value =
      "Gagal terhubung ke backend FastAPI. Pastikan server aktif di http://127.0.0.1:8000.";
    statusRequest.value = "error";
  }
}

async function tambahBarang() {
  sedangMenyimpan.value = true;
  pesanForm.value = "";
  try {
    const res = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        nama: formBaru.value.nama.trim(),
        kategori: formBaru.value.kategori.trim(),
        jumlah_stok: Number(formBaru.value.jumlah_stok),
        lokasi_gudang: formBaru.value.lokasi_gudang.trim(),
      }),
    });
    if (!res.ok) {
      const errData = await res.json().catch(() => ({}));
      throw new Error(errData.detail ? JSON.stringify(errData.detail) : `HTTP ${res.status}`);
    }
    formBaru.value = { nama: "", kategori: "", jumlah_stok: 0, lokasi_gudang: "" };
    pesanForm.value = "Barang berhasil ditambahkan!";
    await muatBarang();
  } catch (err) {
    console.error("Gagal menambah barang:", err);
    pesanForm.value = "Gagal menambah barang. Periksa kembali isian form.";
  } finally {
    sedangMenyimpan.value = false;
  }
}

async function hapusBarang(id) {
  try {
    const res = await fetch(`${API_URL}/${id}`, { method: "DELETE" });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    await muatBarang();
  } catch (err) {
    console.error("Gagal menghapus barang:", err);
    pesanError.value = "Gagal menghapus barang dari server.";
    statusRequest.value = "error";
  }
}

async function ubahStok(id, stokBaru) {
  if (stokBaru < 0) return;
  try {
    const res = await fetch(`${API_URL}/${id}`, {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ jumlah_stok: stokBaru }),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    await muatBarang();
  } catch (err) {
    console.error("Gagal memperbarui stok:", err);
  }
}

// Computed berantai: filter -> sort
const barangTersaring = computed(() => {
  const q = queryPencarian.value.toLowerCase().trim();
  if (!q) return daftarBarang.value;
  return daftarBarang.value.filter(
    (b) =>
      b.nama.toLowerCase().includes(q) ||
      b.kategori.toLowerCase().includes(q)
  );
});

const barangTerurut = computed(() => {
  return [...barangTersaring.value].sort((a, b) => {
    const hasil = a.nama.localeCompare(b.nama, "id");
    return arahUrut.value === "asc" ? hasil : -hasil;
  });
});

function toggleUrutan() {
  arahUrut.value = arahUrut.value === "asc" ? "desc" : "asc";
}

// 4 Tile Ringkasan dengan computed + method array native
const totalBarang = computed(() => daftarBarang.value.length);

const stokMenipisDanHabis = computed(
  () => daftarBarang.value.filter((b) => b.jumlah_stok <= 10).length
);

const jumlahKategori = computed(
  () => new Set(daftarBarang.value.map((b) => b.kategori)).size
);

const totalUnit = computed(() =>
  daftarBarang.value.reduce((acc, b) => acc + b.jumlah_stok, 0)
);

// Bonus: Ringkasan stok per kategori (CSS bar)
const ringkasanKategori = computed(() => {
  const peta = daftarBarang.value.reduce((acc, b) => {
    acc[b.kategori] = (acc[b.kategori] || 0) + b.jumlah_stok;
    return acc;
  }, {});
  const entri = Object.entries(peta).map(([kategori, total]) => ({ kategori, total }));
  const maks = Math.max(...entri.map((e) => e.total), 1);
  return entri.map((e) => ({
    ...e,
    persen: Math.round((e.total / maks) * 100),
  }));
});

onMounted(() => {
  muatBarang();
});
</script>

<template>
  <div class="dashboard">
    <header class="topbar">
      <h1>Dashboard Inventaris Klinik &amp; Apotek</h1>
      <button type="button" class="btn-secondary" @click="muatBarang">Muat Ulang</button>
    </header>

    <main class="content">
      <section class="stat-cards" aria-label="Ringkasan Inventaris">
        <article class="stat-card">
          <p class="stat-label">Total Barang</p>
          <p class="stat-value">{{ totalBarang }}</p>
        </article>
        <article class="stat-card">
          <p class="stat-label">Stok Menipis + Habis</p>
          <p class="stat-value warning">{{ stokMenipisDanHabis }}</p>
        </article>
        <article class="stat-card">
          <p class="stat-label">Jumlah Kategori</p>
          <p class="stat-value">{{ jumlahKategori }}</p>
        </article>
        <article class="stat-card">
          <p class="stat-label">Total Unit</p>
          <p class="stat-value">{{ totalUnit }}</p>
        </article>
      </section>

      <section class="panel" aria-label="Tambah Barang Baru">
        <h2>Tambah Barang Baru</h2>
        <form class="form-grid" @submit.prevent="tambahBarang">
          <input
            v-model="formBaru.nama"
            type="text"
            placeholder="Nama barang (misal: Masker N95)"
            required
            minlength="2"
          />
          <input
            v-model="formBaru.kategori"
            type="text"
            placeholder="Kategori (misal: Alat Kesehatan)"
            required
            minlength="2"
          />
          <input
            v-model.number="formBaru.jumlah_stok"
            type="number"
            min="0"
            placeholder="Jumlah stok"
            required
          />
          <input
            v-model="formBaru.lokasi_gudang"
            type="text"
            placeholder="Lokasi gudang (misal: Rak D2)"
            required
            minlength="2"
          />
          <button type="submit" class="btn-primary" :disabled="sedangMenyimpan">
            {{ sedangMenyimpan ? "Menyimpan..." : "+ Tambah Barang" }}
          </button>
        </form>
        <p v-if="pesanForm" class="info-text">{{ pesanForm }}</p>
      </section>

      <section class="panel" aria-label="Daftar Inventaris">
        <div class="toolbar">
          <input
            v-model="queryPencarian"
            type="text"
            class="search-input"
            placeholder="Cari nama atau kategori barang..."
          />
          <button type="button" class="btn-secondary" @click="toggleUrutan">
            Urutkan Nama: {{ arahUrut === "asc" ? "A → Z" : "Z → A" }}
          </button>
        </div>

        <p v-if="statusRequest === 'loading'" class="state-box">Memuat data inventaris...</p>
        <div v-else-if="statusRequest === 'error'" class="state-box error">
          <p>{{ pesanError }}</p>
          <button type="button" class="btn-secondary" @click="muatBarang">Coba Lagi</button>
        </div>
        <p
          v-else-if="statusRequest === 'empty' || barangTerurut.length === 0"
          class="state-box"
        >
          Tidak ada barang yang cocok dengan pencarian atau data masih kosong.
        </p>
        <div v-else class="table-wrapper">
          <table>
            <thead>
              <tr>
                <th>ID</th>
                <th>Nama Barang</th>
                <th>Kategori</th>
                <th>Stok</th>
                <th>Status</th>
                <th>Lokasi Gudang</th>
                <th>Aksi</th>
              </tr>
            </thead>
            <tbody>
              <BarangRow
                v-for="item in barangTerurut"
                :key="item.id"
                :barang="item"
                @hapus="hapusBarang"
                @ubah-stok="ubahStok"
              />
            </tbody>
          </table>
        </div>
      </section>

      <section
        v-if="ringkasanKategori.length > 0"
        class="panel"
        aria-label="Ringkasan Stok per Kategori"
      >
        <h2>Ringkasan Stok per Kategori</h2>
        <div class="bar-list">
          <div v-for="kat in ringkasanKategori" :key="kat.kategori" class="bar-item">
            <div class="bar-label">
              <span>{{ kat.kategori }}</span>
              <strong>{{ kat.total }} unit</strong>
            </div>
            <div class="bar-track">
              <div class="bar-fill" :style="{ width: kat.persen + '%' }"></div>
            </div>
          </div>
        </div>
      </section>
    </main>
  </div>
</template>

<style scoped>
* {
  box-sizing: border-box;
}

.dashboard {
  min-height: 100vh;
  background: #f1f5f9;
  color: #1e293b;
  font-family: system-ui, -apple-system, sans-serif;
}

.topbar {
  background: #0b4f6c;
  color: #ffffff;
  padding: 1rem 1.25rem;
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 0.75rem;
}

.topbar h1 {
  margin: 0;
  font-size: 1.25rem;
}

.content {
  max-width: 1200px;
  margin: 0 auto;
  padding: 1rem;
  display: grid;
  gap: 1.25rem;
}

.stat-cards {
  display: grid;
  grid-template-columns: 1fr;
  gap: 0.75rem;
}

.stat-card,
.panel {
  background: #ffffff;
  border-radius: 10px;
  padding: 1rem;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.08);
}

.stat-label {
  margin: 0;
  font-size: 0.85rem;
  color: #64748b;
}

.stat-value {
  margin: 0.35rem 0 0;
  font-size: 1.75rem;
  font-weight: 700;
  color: #0b4f6c;
}

.stat-value.warning {
  color: #d97706;
}

.panel h2 {
  margin: 0 0 0.75rem;
  font-size: 1.05rem;
}

.form-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 0.65rem;
}

.form-grid input,
.search-input {
  width: 100%;
  padding: 0.6rem 0.75rem;
  border: 1px solid #cbd5e1;
  border-radius: 8px;
  font-size: 0.95rem;
}

.info-text {
  margin: 0.5rem 0 0;
  font-size: 0.9rem;
  font-weight: 600;
  color: #0b4f6c;
}

.toolbar {
  display: flex;
  flex-wrap: wrap;
  gap: 0.75rem;
  margin-bottom: 1rem;
}

.search-input {
  flex: 1 1 220px;
}

.btn-primary,
.btn-secondary {
  padding: 0.6rem 1rem;
  border: none;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
}

.btn-primary {
  background: #0b4f6c;
  color: #ffffff;
}

.btn-secondary {
  background: #e2e8f0;
  color: #1e293b;
}

.state-box {
  padding: 1rem;
  border-radius: 8px;
  background: #eef5f7;
  text-align: center;
}

.state-box.error {
  background: #fee2e2;
  color: #991b1b;
}

.table-wrapper {
  width: 100%;
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
  min-width: 620px;
}

th {
  text-align: left;
  padding: 0.75rem;
  background: #f8fafc;
  border-bottom: 2px solid #cbd5e1;
  font-size: 0.85rem;
}

.bar-list {
  display: grid;
  gap: 0.75rem;
}

.bar-label {
  display: flex;
  justify-content: space-between;
  font-size: 0.9rem;
  margin-bottom: 0.25rem;
}

.bar-track {
  width: 100%;
  height: 12px;
  background: #e2e8f0;
  border-radius: 999px;
  overflow: hidden;
}

.bar-fill {
  height: 100%;
  background: #0b4f6c;
  border-radius: 999px;
  transition: width 0.3s ease;
}

@media (min-width: 768px) {
  .stat-cards {
    grid-template-columns: repeat(2, 1fr);
  }
  .form-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (min-width: 1024px) {
  .stat-cards {
    grid-template-columns: repeat(4, 1fr);
  }
  .form-grid {
    grid-template-columns: 2fr 1.5fr 1fr 1.5fr auto;
  }
}
</style>