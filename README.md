<div align="center">

# 🌷 Dashboard Inventaris Klinik · UTS 🌷

### *A tidy, soft-spoken clinic inventory dashboard — built with FastAPI & Vue.*

<p>
  <img src="https://img.shields.io/badge/Backend-FastAPI-D8F3DC?style=for-the-badge&logo=fastapi&logoColor=3D6B4F&labelColor=C3EAD0" alt="Backend FastAPI" />
  <img src="https://img.shields.io/badge/Frontend-Vue.js-E2ECE9?style=for-the-badge&logo=vuedotjs&logoColor=3D6B5F&labelColor=C5DDD6" alt="Frontend Vue.js" />
  <img src="https://img.shields.io/badge/Bundler-Vite-E2D1F9?style=for-the-badge&logo=vite&logoColor=5E4B73&labelColor=D3BAFA" alt="Bundler Vite" />
  <img src="https://img.shields.io/badge/Tests-Playwright-FDE2E4?style=for-the-badge&logo=playwright&logoColor=7D4E5D&labelColor=F9C6C9" alt="Tests Playwright" />
  <img src="https://img.shields.io/badge/PRD-EN%20%7C%20ID-FFF1E6?style=for-the-badge&logo=html5&logoColor=805D46&labelColor=FCDFC8" alt="Bilingual PRD" />
  <img src="https://img.shields.io/badge/Project-UTS-DFE7FD?style=for-the-badge&labelColor=C2D2FB" alt="UTS Project" />
</p>

<p>
  <a href="#-overview">Overview</a> •
  <a href="#-architecture--repo-map">Architecture</a> •
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-product-requirements-prd">PRD Docs</a> •
  <a href="#-pastel-palette">Palette</a>
</p>

<sub>･ﾟ✧ &nbsp; clean structure &nbsp;·&nbsp; fast local setup &nbsp;·&nbsp; bilingual documentation &nbsp; ✧ﾟ･</sub>

</div>

<br />

## 🎀 Overview

`dashboard-inventaris-uts` brings clinic inventory tracking together in one lightweight full-stack workspace (`backend-fastapi/`; `frontend-vue/`; bilingual HTML PRDs). Rather than bundling everything into a monolithic template, the repo separates the FastAPI service layer, seed dataset, Vue interface, and Playwright end-to-end tests into clear, easy-to-navigate folders.

> **Preview slot:** `[Add a screenshot or GIF of the running dashboard here — e.g., ./docs/preview.png]`

* **API & Data Layer (`backend-fastapi/`):** Houses the FastAPI entrypoint (`main.py`), database configuration (`database.py`), initial inventory seed (`data_seed.json`), and Python dependency list (`requirements.txt`).
* **Interactive UI (`frontend-vue/`):** Organizes the Vite-powered Vue interface around `src/App.vue` and row-level item display in `src/components/BarangRow.vue`.
* **End-to-End Verification (`frontend-vue/e2e/`):** Ships with a Playwright configuration (`playwright.config.js`) and starter spec (`e2e/vue.spec.js`) so UI flows can be checked cleanly.
* **Bilingual Specs:** Includes matching HTML Product Requirements Documents in both English (`prd_inventaris_klinik.html`) and Bahasa Indonesia (`prd_inventaris_klinik_id.html`).

<br />

## 🫧 Architecture & Repo Map

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'primaryColor': '#FDE2E4',
    'primaryTextColor': '#5C4B51',
    'primaryBorderColor': '#F7B2BD',
    'secondaryColor': '#E2ECE9',
    'secondaryTextColor': '#445952',
    'secondaryBorderColor': '#B7D3C9',
    'tertiaryColor': '#DFE7FD',
    'tertiaryTextColor': '#4A5568',
    'tertiaryBorderColor': '#B6C6F7',
    'lineColor': '#C8B6FF',
    'fontFamily': 'Segoe UI, sans-serif'
  }
}}%%
flowchart LR
    UI["🌸 Vue + Vite<br/>frontend-vue/src/App.vue"]
    ROW["🧁 Item Component<br/>components/BarangRow.vue"]
    API["🍓 FastAPI Backend<br/>backend-fastapi/main.py"]
    DB["☁️ Data & Seed<br/>database.py · data_seed.json"]
    E2E["🎀 Playwright E2E<br/>e2e/vue.spec.js"]

    UI --> ROW
    UI <-->|"HTTP / API"| API
    API <--> DB
    E2E -.->|"tests"| UI
```

<details>
<summary><b>🗂️ Expand full repository tree</b></summary>

<br />

```text
dashboard-inventaris-uts/
├── backend-fastapi/
│   ├── main.py                       # FastAPI application entrypoint
│   ├── database.py                   # Database setup & connection module
│   ├── data_seed.json                # Sample clinic inventory seed data
│   └── requirements.txt              # Python dependencies
├── frontend-vue/
│   ├── e2e/
│   │   └── vue.spec.js               # Playwright E2E test spec
│   ├── public/
│   │   └── favicon.ico
│   ├── src/
│   │   ├── components/
│   │   │   └── BarangRow.vue         # Inventory row component
│   │   ├── App.vue                   # Main dashboard view
│   │   └── main.js                   # App bootstrap
│   ├── index.html
│   ├── jsconfig.json
│   ├── package.json
│   ├── playwright.config.js
│   ├── vite.config.js
│   └── README.md                     # Vue template notes
├── prd_inventaris_klinik.html        # PRD (English)
├── prd_inventaris_klinik_id.html     # PRD (Bahasa Indonesia)
└── README.md                         # You are here ✿
```

</details>

<br />

## 🍓 Quick Start

Run the backend and frontend side by side in two terminals.

### 1. Backend · FastAPI

```bash
cd backend-fastapi
python -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload            # Default: [http://127.0.0.1:8000](http://127.0.0.1:8000) (Swagger at /docs)
```

* **Data seed:** Loaded via `database.py` and `data_seed.json` — `[add any extra env vars or reset notes here]`.
* **Key endpoints:** `[List exact routes from main.py — e.g., GET/POST/PUT/DELETE endpoints]`.

### 2. Frontend · Vue + Vite

```bash
cd frontend-vue
npm install
npm run dev                          # Check terminal output for local Vite URL
```

### 3. End-to-End Tests · Playwright

```bash
cd frontend-vue
npx playwright install               # First-time browser setup
npx playwright test                  # Runs specs in e2e/vue.spec.js
```

> **Tip:** Adjust ports, proxy settings, or test base URLs in `frontend-vue/vite.config.js` and `frontend-vue/playwright.config.js` if your local environment uses custom ports.

<br />

## 💌 Product Requirements (PRD)

Two standalone HTML specification documents live at the root of the repository — open either file directly in your browser.

| Language | File | Focus |
| --- | --- | --- |
| 🇬🇧 **English** | [`prd_inventaris_klinik.html`](./prd_inventaris_klinik.html) | Clinic inventory product requirements & workflow specs |
| 🇮🇩 **Bahasa Indonesia** | [`prd_inventaris_klinik_id.html`](./prd_inventaris_klinik_id.html) | Dokumen kebutuhan produk (PRD) inventaris klinik |

<br />

## 🎨 Pastel Palette

A quick swatch guide for the README badges and Mermaid diagram — soft enough to stay easy on the eyes, with muted dark text for clear readability.

<p align="center">
  <img src="https://img.shields.io/badge/Blush-%23FDE2E4-FDE2E4?style=flat-square&labelColor=F9C6C9" alt="Blush #FDE2E4" />
  <img src="https://img.shields.io/badge/Mint-%23D8F3DC-D8F3DC?style=flat-square&labelColor=BDE8C6" alt="Mint #D8F3DC" />
  <img src="https://img.shields.io/badge/Aqua-%23E2ECE9-E2ECE9?style=flat-square&labelColor=C5DDD6" alt="Aqua #E2ECE9" />
  <img src="https://img.shields.io/badge/Periwinkle-%23DFE7FD-DFE7FD?style=flat-square&labelColor=C2D2FB" alt="Periwinkle #DFE7FD" />
  <img src="https://img.shields.io/badge/Lavender-%23E2D1F9-E2D1F9?style=flat-square&labelColor=D3BAFA" alt="Lavender #E2D1F9" />
  <img src="https://img.shields.io/badge/Peach-%23FFF1E6-FFF1E6?style=flat-square&labelColor=FCDFC8" alt="Peach #FFF1E6" />
</p>

<br />

## 🌿 Author & Notes

<div align="center">

**Built with care by [lutviabdullah](https://github.com/lutviabdullah)**  
<sub>UTS Project · `dashboard-inventaris-uts` · `[License / Course info]`</sub>

<br />

*Thanks for stopping by — feel free to open an issue or send a PR if something looks off.* 🌷

</div>
