# 🎓 IIT Madras Foundation Term 2: Mastery Dashboard
### Mathematics II & Statistics II — Daily Tutorial & Practice System

An interactive, exam-oriented tutorial dashboard designed for IIT Madras BS Degree students to master **Maths 2** (Linear Algebra & Calculus) and **Stats 2** (Joint Distributions & Probability) through daily active recall, progressive hints, hidden step-by-step solutions, and SM-2 spaced repetition formula drills.

---

## ⚡ Quick Start (1-Command Launch)

Open **PowerShell** and run:

```powershell
cd "O:\IIT BS Degree\Foundation Term2\dashboard"
.\run_dashboard.ps1
```

> **Note:** If PowerShell blocks script execution, run:
> ```powershell
> powershell -ExecutionPolicy Bypass -File "O:\IIT BS Degree\Foundation Term2\dashboard\run_dashboard.ps1"
> ```

This script automatically:
1. Launches the **FastAPI backend** on `http://127.0.0.1:8000`
2. Launches the **Vite + React frontend** on `http://localhost:5173`
3. Opens the dashboard in your default browser

---

## 🖥️ Manual Terminal Run (Step-by-Step)

If you prefer to run the backend and frontend in separate terminal windows:

### Terminal 1: Backend (FastAPI + SQLite + SymPy)

```powershell
cd "O:\IIT BS Degree\Foundation Term2\dashboard\backend"
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

* **Backend Health Check:** `http://127.0.0.1:8000/`
* **Interactive API Docs (Swagger):** `http://127.0.0.1:8000/docs`

---

### Terminal 2: Frontend (React + Vite + Tailwind + KaTeX)

```powershell
cd "O:\IIT BS Degree\Foundation Term2\dashboard\frontend"
npm run dev
```

* **Frontend Web App:** `http://localhost:5173`

---

## 📦 First-Time Setup & Prerequisites (New System)

If you are setting this up on a fresh machine or reinstalling:

### 1. Prerequisites
- **Python 3.10+** (Python 3.14 compatible)
- **Node.js v18+** & `npm`

### 2. Backend Dependencies & Database Seed
```powershell
cd "O:\IIT BS Degree\Foundation Term2\dashboard\backend"
pip install -r requirements.txt
python seed_data.py
```
*(Seeds the SQLite database `data/iitm_mastery.db` with courses, 24 weeks, questions, and flashcards).*

### 3. Frontend Dependencies
```powershell
cd "O:\IIT BS Degree\Foundation Term2\dashboard\frontend"
npm install
```

---

## 🌐 URLs & Ports

| Component | URL | Purpose |
| :--- | :--- | :--- |
| **Frontend UI** | [http://localhost:5173](http://localhost:5173) | Main Practice Arena, Flashcards & Mistakes |
| **Backend API** | [http://127.0.0.1:8000](http://127.0.0.1:8000) | REST API endpoints |
| **API Docs (Swagger)** | [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) | Interactive testing for all endpoints |

---

## ⌨️ Keyboard Shortcuts & Features

| Shortcut / Button | Action |
| :--- | :--- |
| **`Ctrl + J`** | Toggle **Dark Mode** / **Light Mode** |
| **Course Pills** | Switch between **📘 Maths 2** and **📊 Stats 2** |
| **`💡 Hint 1/2/3`** | Progressive disclosure: Concept $\to$ Formula $\to$ First Step |
| **`👁️ Reveal Solution`** | Unlocks step-by-step arithmetic + **⚠️ Exam Trap Warning** |
| **`❌ Need Review`** | Flags question with error diagnosis (`Calculation Slip`, `Forgot Formula`, etc.) |
| **Flashcard Flip** | 3D flip card with **SuperMemo-2 (SM-2)** spaced repetition ratings |

---

## 📂 Project Structure

```
dashboard/
├── run_dashboard.ps1          # 1-Click launcher script
├── README.md                  # This documentation file
├── backend/
│   ├── main.py                # FastAPI routes & endpoints
│   ├── database.py            # SQLite database connection
│   ├── models.py              # SQLAlchemy database tables
│   ├── schemas.py             # Pydantic request/response models
│   ├── math_eval.py           # SymPy mathematical equivalence checker
│   ├── srs.py                 # SuperMemo-2 (SM-2) algorithm
│   ├── seed_data.py           # Seeds Maths 2 & Stats 2 questions/cards
│   ├── smoke_test.py          # Backend test script
│   └── data/
│       └── iitm_mastery.db    # SQLite database file
└── frontend/
    ├── index.html
    ├── package.json
    ├── vite.config.ts
    ├── tailwind.config.js
    └── src/
        ├── App.tsx            # Main application layout
        ├── context/           # Theme (Dark/Light) & Course contexts
        ├── services/api.ts    # Axios API client
        ├── utils/katex.tsx    # KaTeX math rendering engine
        └── components/        # Navbar, Sidebar, PracticeArena, Flashcards, etc.
```

---

## ☁️ Deployment (Vercel + Render + Neon)

| Where | Setting | Value |
| :--- | :--- | :--- |
| **Vercel** (frontend) | Root directory | `dashboard/frontend` |
| | Build command | `npm run build` |
| | Output directory | `dist` |
| | Env var | `VITE_API_URL` = `https://<your-render-service>.onrender.com` |
| **Render** (backend) | Root directory | `dashboard/backend` |
| | Build command | `pip install -r requirements.txt` |
| | Start command | `uvicorn main:app --host 0.0.0.0 --port $PORT` |
| **Neon** (database) | Connection string | Paste into Render as `DATABASE_URL` |

### Render environment variables

```text
DATABASE_URL=postgresql://USER:PASSWORD@ep-xxxx.region.aws.neon.tech/neondb?sslmode=require
IITM_CORS_ORIGINS=https://your-app.vercel.app
IITM_AUTO_SEED=true
# optional
GROQ_API_KEY=...
IITM_QUIZ1_DATE=2027-01-24
IITM_QUIZ2_DATE=2027-03-07
IITM_ENDTERM_DATE=2027-04-25
IITM_DAILY_TARGET=20
```

Notes:
- `VITE_API_URL` is baked in at **build time** — set it, then redeploy on Vercel. No trailing slash.
- `IITM_CORS_ORIGINS` must contain the exact Vercel origin(s), comma-separated.
- On first boot against an empty Neon database, the app seeds the curated 126 questions / 108 flashcards automatically (disable with `IITM_AUTO_SEED=false`).
- Use Neon's **direct** connection string for a long-running Render service; the pooled (`-pooler`) string is meant for serverless functions. `sslmode=require` is added automatically if missing.
