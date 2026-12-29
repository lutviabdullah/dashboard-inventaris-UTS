<div align="center">

<!-- Pastel Pink Header Banner -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:FCE7F3,50:FBCFE8,100:F9A8D4&height=180&section=header&text=Clinic%20Inventory%20Dashboard&fontSize=36&fontColor=6B2D46&animation=fadeIn&fontAlignY=38&desc=FastAPI%20%7C%20Vue%203%20%7C%20Midterm%20Project&descAlignY=62&descSize=16&descColor=8C4360" alt="Clinic Inventory Dashboard Banner" width="100%"/>
<!-- Pastel Badges -->
<p>
  <img src="https://img.shields.io/badge/Backend-FastAPI-F9A8D4?style=for-the-badge&logo=fastapi&logoColor=6B2D46" alt="FastAPI"/>
  <img src="https://img.shields.io/badge/Frontend-Vue%203-FBCFE8?style=for-the-badge&logo=vue.js&logoColor=6B2D46" alt="Vue 3"/>
  <img src="https://img.shields.io/badge/Bundler-Vite-F472B6?style=for-the-badge&logo=vite&logoColor=FFFFFF" alt="Vite"/>
  <img src="https://img.shields.io/badge/Tests-Playwright-FCE7F3?style=for-the-badge&logo=playwright&logoColor=6B2D46" alt="Playwright"/>
</p>

<p>
  <em>A clean, full-stack inventory management dashboard for clinic & pharmacy stock — built for clarity, fast updates, and everyday usability.</em> 🍓
</p>

</div>

---

## 🌸 Overview

**dashboard-inventaris-UTS** is a full-stack web application developed for a **Web Application Development** midterm project (UTS). It pairs a **FastAPI** backend with a **Vue 3** frontend to manage clinic and pharmacy inventory records smoothly, complete with seed data, componentized table rows, and E2E testing setup.

* **Project:** Clinic & Pharmacy Inventory Dashboard (`dashboard-inventaris-UTS`)
* **Documentation:** Includes bilingual Product Requirement Documents (`prd_inventaris_klinik.html` & `prd_inventaris_klinik_id.html`)

---

## 🎀 Aesthetic & Design Direction

Inspired by soft editorial dashboards, this repository follows a **pastel pink palette** designed to stay warm, readable, and easy on the eyes:

| Role | Hex | Preview |
| :--- | :--- | :--- |
| **Canvas Blush** | `#FFF5F7` | Soft background surface |
| **Card White** | `#FFFFFF` | Clean container & table cards |
| **Sakura Pink** | `#F9A8D4` | Primary accents & highlights |
| **Rose Berry** | `#EC4899` | Interactive focus & badges |
| **Deep Plum** | `#6B2D46` | High-contrast readable text |

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:F9A8D4,50:FBCFE8,100:FCE7F3&height=100&section=footer" width="100%" alt="footer wave"/>
---

## 🗂️ Project Structure

```text
dashboard-inventaris-UTS/
├── backend-fastapi/
│   ├── main.py                  # FastAPI application entry & endpoints
│   ├── database.py              # Database setup & connection helper
│   ├── data_seed.json           # Initial clinic & pharmacy seed data
│   └── requirements.txt         # Python dependencies
├── frontend-vue/
│   ├── public/
│   │   └── favicon.ico
│   ├── src/
│   │   ├── components/
│   │   │   └── BarangRow.vue    # Reusable inventory row component
│   │   ├── App.vue              # Main dashboard layout & state
│   │   └── main.js              # Vue 3 entry point
│   ├── e2e/
│   │   └── vue.spec.js          # Playwright end-to-end tests
│   ├── index.html
│   ├── package.json
│   ├── playwright.config.js
│   └── vite.config.js
├── prd_inventaris_klinik.html       # Product Requirements Document (EN)
├── prd_inventaris_klinik_id.html    # Product Requirements Document (ID)
└── README.md


