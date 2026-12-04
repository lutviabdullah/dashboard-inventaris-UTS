<script setup>
import { computed } from "vue";

const props = defineProps({
  barang: {
    type: Object,
    required: true,
  },
});

const emit = defineEmits(["hapus", "ubah-stok"]);

const statusStok = computed(() => {
  if (props.barang.jumlah_stok === 0) {
    return { label: "Habis", kelas: "badge-habis" };
  }
  if (props.barang.jumlah_stok <= 10) {
    return { label: "Menipis", kelas: "badge-menipis" };
  }
  return { label: "Aman", kelas: "badge-aman" };
});
</script>

<template>
  <tr>
    <td>{{ barang.id }}</td>
    <td><strong>{{ barang.nama }}</strong></td>
    <td>{{ barang.kategori }}</td>
    <td>
      <div class="stok-control">
        <button
          type="button"
          class="btn-mini"
          :disabled="barang.jumlah_stok <= 0"
          @click="emit('ubah-stok', barang.id, barang.jumlah_stok - 1)"
        >
          -
        </button>
        <span>{{ barang.jumlah_stok }}</span>
        <button
          type="button"
          class="btn-mini"
          @click="emit('ubah-stok', barang.id, barang.jumlah_stok + 1)"
        >
          +
        </button>
      </div>
    </td>
    <td>
      <span class="badge" :class="statusStok.kelas">{{ statusStok.label }}</span>
    </td>
    <td>{{ barang.lokasi_gudang }}</td>
    <td>
      <button type="button" class="btn-hapus" @click="emit('hapus', barang.id)">
        Hapus
      </button>
    </td>
  </tr>
</template>

<style scoped>
td {
  padding: 0.75rem;
  border-bottom: 1px solid #e2e8f0;
  vertical-align: middle;
}
.badge {
  display: inline-block;
  padding: 0.25rem 0.65rem;
  border-radius: 999px;
  font-size: 0.8rem;
  font-weight: 700;
}
.badge-aman {
  background: #dcfce7;
  color: #166534;
}
.badge-menipis {
  background: #fef3c7;
  color: #92400e;
}
.badge-habis {
  background: #fee2e2;
  color: #991b1b;
}
.stok-control {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
}
.btn-mini {
  width: 26px;
  height: 26px;
  border: 1px solid #cbd5e1;
  border-radius: 6px;
  background: #f8fafc;
  cursor: pointer;
  font-weight: bold;
}
.btn-mini:disabled {
  opacity: 0.4;
  cursor: not-allowed;
}
.btn-hapus {
  padding: 0.35rem 0.75rem;
  border: none;
  border-radius: 6px;
  background: #dc2626;
  color: #ffffff;
  cursor: pointer;
  font-size: 0.85rem;
}
.btn-hapus:hover {
  background: #b91c1c;
}
</style>