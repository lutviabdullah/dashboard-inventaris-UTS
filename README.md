<div align="center">

  <!-- Animated Typing Header (Palet Hijau-Oranye Klinik & Apotek) -->
  <a href="https://github.com/lutviabdullah/dashboard-inventaris-UTS">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=24&duration=3000&pause=1000&color=16A34A&center=true&vCenter=true&width=720&lines=Dashboard+Inventaris+Klinik+%26+Apotek;Full-Stack+Web+App+%E2%80%A2+FastAPI+%2B+Vue+3;UTS+Pengembangan+Aplikasi+Web+(Kode+014)" alt="Typing SVG" />
  </a>

  <p>
    Aplikasi web full-stack untuk memantau dan mengelola stok obat serta alat kesehatan klinik & apotek secara <em>real-time</em>.
  </p>

  <!-- Badges -->
  <p>
    <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" />
    <img src="https://img.shields.io/badge/Vue.js_3-35495E?style=for-the-badge&logo=vuedotjs&logoColor=4FC08D" alt="Vue 3" />
    <img src="https://img.shields.io/badge/Python-3.13-15803D?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
    <img src="https://img.shields.io/badge/Pydantic-v2-EA580C?style=for-the-badge&logo=pydantic&logoColor=white" alt="Pydantic" />
    <img src="https://img.shields.io/badge/Studi_Kasus-014-F59E0B?style=for-the-badge" alt="Studi Kasus 014" />
  </p>

  <!-- Quick Navigation -->
  <p>
    <a href="#-identitas-mahasiswa">Identitas</a> •
    <a href="#-arsitektur-sistem">Arsitektur</a> •
    <a href="#-fitur-utama">Fitur Utama</a> •
    <a href="#-dokumentasi-api-interaktif">API Explorer</a> •
    <a href="#-cara-menjalankan">Quick Start</a>
  </p>

</div>

---

## 📋 Identitas Mahasiswa

| Atribut | Detail |
| :--- | :--- |
| **Nama** | **Lutvi Abdullah** |
| **NIM** | `25120400014` |
| **Mata Kuliah** | Ujian Tengah Semester — Pengembangan Aplikasi Web (WAD) |
| **Studi Kasus** | **Inventaris Klinik & Apotek (`014`)** |

---

## 🏗️ Arsitektur Sistem

```mermaid
flowchart LR
    subgraph Frontend ["🖥️ Frontend (Vue 3 • :5173)"]
        UI["App.vue<br/>Summary Tiles & CSS Chart"]
        ROW["BarangRow.vue<br/>Kontrol Stok (+ / - / Hapus)"]
        UI <--> ROW
    end

    subgraph Backend ["⚙️ Backend (FastAPI • :8000)"]
        API["REST Endpoints<br/>/barang & /barang/{id}"]
        VAL["Pydantic Schemas<br/>BarangIn • BarangUpdate • BarangOut"]
        MEM[("In-Memory Store<br/>22 Item Awal")]
        API <--> VAL <--> MEM
    end

    SEED[("📄 data_seed.json")] -.->|Load saat startup| MEM
    Frontend <-->|"HTTP / JSON (CORS)"| Backend
