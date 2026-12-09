# IIT Madras Foundation Term 2: Maths 2 & Stats 2 Mastery Dashboard
## Master System Architecture & Phased Implementation Blueprint

> **Role & Perspective:** Senior Full-Stack Architect, Lead Systems Engineer, and IITM Academic Tutor.  
> **Target Scope:** Mathematics 2 (Linear Algebra & Multivariable Calculus) and Statistics 2 (Joint Distributions, Continuous RVs, Expectation & Inference) for Quiz 1, Quiz 2, and End-Term exam clearance.

---

## 1. Executive Vision & Pedagogical Architecture

Passing and excelling in IIT Madras Foundation Term 2 requires transforming passive studying into **daily active recall, rapid pattern recognition, and deliberate practice under exam-like conditions**.

```mermaid
flowchart TD
    subgraph Client["Frontend Layer (React + Vite + Tailwind + KaTeX)"]
        UI_Theme["Theme Engine (Dark/Light Mode)"]
        Arena["Practice Arena\n(Progressive Hints + Hidden Solutions)"]
        Flash["Flashcard Engine (SM-2 Spaced Repetition)"]
        Speed["15s Concept Recognition Drill"]
        Tools["Interactive Tools\n(IITM Virtual Calc, Canvas Scratchpad, 2D Plotter, Matrix Playground)"]
        Mistake["Mistake Notebook & Diagnostics"]
    end

    subgraph Server["Backend Layer (Python FastAPI)"]
        API["REST API Router"]
        MathEngine["Math Evaluation & SymPy Normalizer"]
        SRSEngine["SM-2 Scheduler & Progress Engine"]
        Ingest["Content Parser (Markdown/PDF to DB)"]
        LLM["Optional Groq AI Doubt Solver"]
    end

    subgraph Data["Persistence Layer (SQLite + SQLAlchemy / Alembic)"]
        DB[("iitm_mastery.db")]
        Tables["Courses, Weeks, Topics, Questions, Flashcards, Attempts, MistakeLogs, Preferences"]
    end

    Client <-->|RESTful JSON / Local KaTeX| Server
    Server <--> Data
```

---

## 2. Technology Stack Selection & Rationale

| Layer | Selected Technology | Why Selected & Technical Rationale |
| :--- | :--- | :--- |
| **Backend Framework** | **Python 3.14 + FastAPI** | High performance (ASGI), auto-generated interactive OpenAPI/Swagger docs, native async, and direct integration with Python mathematical packages (`SymPy`, `NumPy`). |
| **Mathematical Engine** | **SymPy + mathjs (Client-side)** | Handles mathematical equivalence (e.g. testing whether $\frac{-3}{4} = -0.75$, symbolic simplification, matrix operations, and floating-point tolerance with zero hallucinations). |
| **Database & ORM** | **SQLite + SQLAlchemy 2.0** | Serverless, zero-maintenance, file-based (`iitm_mastery.db`), high-speed ACID compliance, easily backupable, and portable across machines. |
| **Frontend Framework** | **React 18 + Vite + TypeScript** | Instant HMR, component modularity, strict typing for complex mathematical data models, lightweight production bundle. |
| **Styling & Theming** | **Tailwind CSS + Headless UI** | Full dual-theme system (Tailwind `dark:` classes with persistent CSS variable tokens), clean slate/indigo/cyan palettes. |
| **Math Rendering** | **KaTeX (v0.16+)** | Synchronous mathematical typesetting, up to 100x faster than MathJax, zero layout flicker during question switching, 100% offline. |
| **Interactive Canvas** | **HTML5 Canvas API / Fabric.js** | Low-latency hardware-accelerated drawing for the built-in rough scratchpad (touch, stylus, and mouse). |
| **Audio Synthesis** | **Web Speech Synthesis API** | Native browser API for voice walkthroughs (zero external dependencies, 100% offline and free). |
| **AI Layer (Optional)** | **Groq Cloud SDK (Llama 3.3 / DeepSeek R1)** | Sub-second ultra-fast inference for the optional "AI Tutor Doubt Solver" and "Explain Step" drawer. |

---

## 3. Database Schema Design (SQLite / SQLAlchemy)

```mermaid
erDiagram
    COURSES ||--o{ WEEKS : contains
    WEEKS ||--o{ TOPICS : groups
    TOPICS ||--o{ QUESTIONS : contains
    TOPICS ||--o{ FLASHCARDS : contains
    QUESTIONS ||--o{ QUESTION_ATTEMPTS : logs
    QUESTIONS ||--o{ MISTAKE_NOTEBOOK : flags
    FLASHCARDS ||--o{ FLASHCARD_REVIEWS : schedules

    COURSES {
        string id PK "maths2 | stats2"
        string title
        string description
    }
    WEEKS {
        int id PK
        string course_id FK
        int week_number "1 to 12"
        string title
        string exam_phase "Quiz 1 | Quiz 2 | End Term"
    }
    QUESTIONS {
        string id PK "m2-w01-q001"
        int week_id FK
        string topic_id FK
        string difficulty "Basic | Intermediate | PYQ-Level"
        string source "e.g. Sept 2025 FN Q4"
        string question_type "numeric | mcq | msq | comprehension"
        text prompt
        text options_json "For MCQ/MSQ"
        text accepted_answers_json "Canonical values"
        text hint_1_concept
        text hint_2_formula
        text hint_3_setup
        text solution_steps_json
        text trap_warning
        string geometric_intuition
    }
    QUESTION_ATTEMPTS {
        int id PK
        string question_id FK
        timestamp attempted_at
        string user_answer
        boolean is_correct
        int hints_revealed "0 to 3"
        boolean solution_opened
        int time_spent_seconds
        string mistake_reason "arithmetic | formula | trap | concept | limits"
    }
    FLASHCARDS {
        string id PK
        int week_id FK
        string concept_name
        text formula_latex
        text key_insight
        text exam_tip
        float sm2_ease_factor "Default 2.5"
        int sm2_interval_days "Default 1"
        int sm2_repetition "Default 0"
        date next_review_date
    }
    MISTAKE_NOTEBOOK {
        int id PK
        string question_id FK
        string diagnostic_category
        text user_notes
        boolean resolved
        timestamp created_at
    }
```

---

## 4. Backend REST API Architecture

The FastAPI backend exposes clean, strongly-typed REST endpoints:

### 1. Curriculum & Content Delivery
- `GET /api/courses`: Returns list of courses with overall mastery percentages.
- `GET /api/courses/{course_id}/weeks`: Returns Weeks 1–12, topics, question counts, and mastery progress.
- `GET /api/questions`: Filter by `course_id`, `week`, `difficulty`, `type`, `source` (e.g. `is_pyq=true`), or `only_unsolved=true`.
- `GET /api/questions/{id}`: Fetch single question with **hints and solutions masked/unmasked based on state**.

### 2. Math & Answer Verification Engine
- `POST /api/eval/check-answer`:
  - **Payload:** `{ question_id: string, user_input: string, input_type: "numeric" | "fraction" | "matrix" | "msq" }`
  - **SymPy Logic:**
    ```python
    def verify_numeric(user_str, accepted_list, tolerance=1e-4):
        user_val = sympy.sympify(user_str)
        for expected in accepted_list:
            exp_val = sympy.sympify(expected)
            if abs(user_val.evalf() - exp_val.evalf()) <= tolerance:
                return True
        return False
    ```
  - **Response:** `{ is_correct: boolean, feedback: string, simplified_form: string }`

### 3. Progressive Hints & Solution Unlocking
- `POST /api/questions/{id}/reveal-hint`:
  - **Payload:** `{ hint_level: 1 | 2 | 3 }`
  - Records hint usage in user attempt metrics and returns only that hint level.
- `POST /api/questions/{id}/reveal-solution`:
  - Records that the solution was inspected (demotes question status to `needs_review` in the algorithm).

### 4. Spaced Repetition (SM-2) Flashcard Service
- `GET /api/flashcards/due`: Returns flashcards due for review today.
- `POST /api/flashcards/{id}/review`:
  - **Payload:** `{ rating: "forgot" (1) | "hard" (2) | "good" (3) | "easy" (4) }`
  - Runs the **SuperMemo-2 (SM-2)** algorithm to update `interval`, `ease_factor`, and `next_review_date`.

### 5. Diagnostics, Mistake Notebook & Analytics
- `POST /api/mistakes/flag`: Add question to Mistake Notebook with diagnostic tag (`calculation_slip`, `formula_forgotten`, `trap_fallen`, `concept_gap`, `limits_error`).
- `GET /api/analytics/summary`: Daily streak, questions solved, accuracy breakdown by topic, and diagnostic pie chart.

### 6. Export Engine
- `GET /api/export/pdf?week=1,2,3,4`: Compiles and streams a clean 2-column KaTeX formula sheet PDF for printing.
- `GET /api/export/anki?course=maths2`: Generates an Anki `.tsv` / `.apkg` file for mobile flashcards.

---

## 5. Frontend Architecture & Theme System

### 1. Dual Theme Engine (Dark & Light Mode)
- **Implementation:** React Context (`ThemeContext`) + Tailwind `class` mode.
- **Persistence:** Synchronized with `localStorage.getItem('iitm_theme')` and system preferences fallback (`prefers-color-scheme`).
- **Color Tokens:**
  - **Dark Mode (Default):** Surface: `#0f172a` (Slate-900), Elevated Card: `#1e293b` (Slate-800), Border: `#334155` (Slate-700), Text: `#f8fafc` (Slate-50), Maths Accent: `#818cf8` (Indigo-400), Stats Accent: `#22d3ee` (Cyan-400).
  - **Light Mode:** Surface: `#f8fafc` (Slate-50), Elevated Card: `#ffffff` (White), Border: `#e2e8f0` (Slate-200), Text: `#0f172a` (Slate-900), Maths Accent: `#4f46e5` (Indigo-600), Stats Accent: `#0891b2` (Cyan-600).
  - **Theme Toggle Button:** Top right navbar pill with animated Sun/Moon icon, hotkey (`Ctrl/Cmd + J`).

### 2. Component Hierarchy
```
AppRoot
├── ThemeProvider & QueryClientProvider
├── TopNavbar
│   ├── Logo & Term Selector
│   ├── CourseSwitchPill [ Maths 2 | Stats 2 ]
│   ├── DailyStreakRing [ 🔥 5 Days | 14/20 Today ]
│   ├── ExamCountdown [ ⏳ Quiz 1: 18 Days Left ]
│   ├── ThemeToggle [ ☀️ / 🌙 ]
│   └── VirtualCalculatorToggle [ 🧮 ]
├── AppBody (Split-Pane / 3-Column Layout)
│   ├── LeftSidebar (Curriculum & Filter Navigator)
│   │   ├── WeekAccordion (Weeks 1 to 12 with Mastery Rings)
│   │   ├── TopicSelector
│   │   └── QuickFilterChips (All, PYQs, Unsolved, Mistake Book)
│   ├── MainStage
│   │   ├── ModeTabs:
│   │   │   ├── [ ⚡ Practice Arena ]
│   │   │   ├── [ 🗂️ Flashcard Memorizer (SM-2) ]
│   │   │   ├── [ ⏱️ 15s Recognition Drill ]
│   │   │   ├── [ 🎯 Timed Exam Simulator (Quiz 1 / Quiz 2 / End Term) ]
│   │   │   └── [ 📕 Mistake Notebook & Diagnostics ]
│   │   └── ActiveViewRenderer
│   │       ├── QuestionCard
│   │       │   ├── KaTeXFormattedPrompt
│   │       │   ├── PanicFormulaPills (Hover Tooltips)
│   │       │   ├── InteractiveAnswerBox & CheckButton
│   │       │   ├── ProgressiveHintAccordion (Levels 1, 2, 3)
│   │       │   ├── StrictlyHiddenSolutionDrawer (Blur / Reveal Toggle)
│   │       │   │   ├── KaTeXStepDerivation
│   │       │   │   ├── TrapAlertBox
│   │       │   │   └── GeometricIntuitionCard
│   │       │   ├── DiagnosticRatingModal (On Incorrect Answer)
│   │       │   └── BottomActionBar [ ❌ Review | ⚠️ Hinted | ✅ Mastered | Next ➔ ]
│   │       └── AuxiliaryWorkbenches (Collapsible Panels)
│   │           ├── BuiltInScratchpadCanvas (Pen / Highlighter / Erase)
│   │           ├── Stats2RegionPlotter (Interactive 2D Integral Bounds)
│   │           └── Maths2RowReductionPlayground (Gaussian Matrix Steps)
│   └── RightSlideDrawer
│       ├── FormulaQuickSheet (Week-contextual formula cheat sheet)
│       └── OptionalGroqChatDrawer (AI Doubt Solver)
```

---

## 6. Detailed Implementation Phases & Milestones

```mermaid
gantt
    title System Implementation Roadmap
    dateFormat  YYYY-MM-DD
    section Phase 1: Foundation & Backend
    FastAPI + SQLite Engine Setup        :p1_1, 2026-11-23, 2d
    Content Ingestion from Markdown/PYQs :p1_2, after p1_1, 3d
    SymPy Math Evaluation API            :p1_3, after p1_1, 2d
    section Phase 2: Core Frontend
    React + Vite + Tailwind + Theme Setup:p2_1, after p1_2, 2d
    KaTeX Integration & Math Styling     :p2_2, after p2_1, 2d
    Practice Arena & Hidden Solutions UI :p2_3, after p2_2, 3d
    section Phase 3: Pedagogy & Tools
    SM-2 Flashcard Memorizer Engine      :p3_1, after p2_3, 2d
    IITM Virtual Calculator & Canvas Pad :p3_2, after p3_1, 2d
    2D Region Plotter & Matrix Tool      :p3_3, after p3_2, 3d
    section Phase 4: Exam Mastery & Polish
    15s Pattern Recognition Drill        :p4_1, after p3_3, 2d
    Timed Quiz 1/2 Mock Simulator        :p4_2, after p4_1, 2d
    Mistake Diagnostics & PDF/Anki Export:p4_3, after p4_2, 2d
```

### Phase 1: Core Backend & Data Ingestion (Days 1–3)
- Initialize FastAPI project structure with SQLAlchemy SQLite database (`iitm_mastery.db`).
- Build Python ingestion script to parse existing `Maths 2 chatgpt.md` (15,200 lines) and `Stats 2 chatgpt.md` into normalized Week 1–12 questions, hints, solutions, and flashcards.
- Implement SymPy-powered `/api/eval/check-answer` supporting numbers, fractions, vectors, and matrices.

### Phase 2: Frontend Arena & Theme Engine (Days 4–6)
- Setup Vite + React + TypeScript + Tailwind CSS with dark/light mode toggle.
- Integrate KaTeX for instantaneous mathematical formula and matrix rendering.
- Build the **Practice Arena**:
  - Progressive 3-tier hints (`Concept` $\to$ `Formula` $\to$ `Setup`).
  - Strictly collapsed/blurred solution accordion with **Exam Trap alerts** and **Geometric Intuition**.
  - One-click keyboard shortcuts (`Space` for Next Question, `H` for Hint, `S` for Solution).

### Phase 3: Specialized Workbenches & Daily Habit Tools (Days 7–9)
- **Daily Flashcard Memorizer:** SuperMemo-2 (SM-2) algorithm for formula retention.
- **Rough Sheet Digital Scratchpad:** HTML5 Canvas with pen, eraser, and dark/light background.
- **IITM Virtual Scientific Calculator:** Modal drawer emulating the exam center calculator.
- **Stats 2 Region Plotter:** 2D dynamic coordinate canvas for plotting double integral regions (e.g. $y > x$, $x + y < 1$).
- **Maths 2 Row Reduction Tool:** Interactive matrix row operation tester.

### Phase 4: Exam Readiness & Diagnostics (Days 10–12)
- **15-Second Pattern Recognition Drill:** Quick-fire drill for concept and first-step identification.
- **Mistake Diagnostics & Notebook:** Automatic error classification and targeted review queue.
- **Timed Quiz Mock Mode:** 45-minute timed simulation for Quiz 1 (Weeks 1–4) and Quiz 2 (Weeks 5–8).
- **One-Click Cheatsheet & Anki Export:** Export printable 2-page PDF formula guides and `.apkg` flashcard decks.
- Optional Groq Cloud key integration in Settings for the AI Tutor Doubt Solver.

---

## 7. Deliverables & Project Structure

The project will reside cleanly within the workspace:

```
o:\IIT BS Degree\Foundation Term2\
├── dashboard/
│   ├── backend/
│   │   ├── main.py              # FastAPI server entry point
│   │   ├── config.py            # Settings (DB path, optional Groq API key)
│   │   ├── database.py          # SQLite engine & sessionmaker
│   │   ├── models.py            # SQLAlchemy database tables
│   │   ├── schemas.py           # Pydantic schemas for request/response
│   │   ├── math_eval.py         # SymPy mathematical parser & checker
│   │   ├── srs.py               # SuperMemo-2 spaced repetition logic
│   │   ├── ingest_data.py       # Extractor from Maths2/Stats2 markdown & PYQs
│   │   └── data/
│   │       └── iitm_mastery.db  # Persisted SQLite database
│   ├── frontend/
│   │   ├── index.html
│   │   ├── package.json
│   │   ├── vite.config.ts
│   │   ├── tailwind.config.js
│   │   └── src/
│   │       ├── App.tsx
│   │       ├── context/ThemeContext.tsx
│   │       ├── components/
│   │       │   ├── Navbar.tsx
│   │       │   ├── Sidebar.tsx
│   │       │   ├── PracticeArena.tsx
│   │       │   ├── KaTeXMath.tsx
│   │       │   ├── ProgressiveHints.tsx
│   │       │   ├── HiddenSolution.tsx
│   │       │   ├── FlashcardViewer.tsx
│   │       │   ├── ScratchpadCanvas.tsx
│   │       │   ├── VirtualCalculator.tsx
│   │       │   ├── RegionPlotter2D.tsx
│   │       │   ├── MatrixRowReducer.tsx
│   │       │   ├── SpeedRecognitionDrill.tsx
│   │       │   ├── MistakeNotebook.tsx
│   │       │   └── MockQuizSimulator.tsx
│   │       └── services/api.ts
│   └── run_dashboard.ps1        # 1-click startup script for backend & frontend
```
