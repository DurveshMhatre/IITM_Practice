"""FastAPI backend for the IITM Foundation Term 2 Mastery Dashboard."""
from __future__ import annotations

import io
import json
import os
import random
import re
from datetime import date, datetime, timedelta
from typing import Any, Iterable

import httpx
from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, Response, StreamingResponse
from sqlalchemy import func
from sqlalchemy.orm import Session

from config import ANSWER_TOLERANCE, CORS_ORIGINS, DAILY_QUESTION_TARGET, EXAM_DATES, GROQ_API_KEY, GROQ_MODEL, GROQ_URL
from database import Base, engine, get_db, run_migrations
from hybrid_generator import generate_week_rollout
from math_eval import check_answer as evaluate_answer
from models import (
    ActivityLog,
    Course,
    DailyQuestion,
    ExamAttempt,
    Flashcard,
    FlashcardReview,
    MistakeNotebook,
    Question,
    QuestionAttempt,
    QuestionProgress,
    SavedItem,
    Topic,
    UserPreference,
    Week,
)
from schemas import (
    AIExplainRequest,
    ActivityLogRequest,
    AnswerCheckRequest,
    ExamResultRequest,
    FlashcardReviewRequest,
    HintRevealRequest,
    MistakeFlagRequest,
    QuestionStatusRequest,
    SavedItemRequest,
)
from srs import sm2_update

Base.metadata.create_all(bind=engine)
run_migrations()

app = FastAPI(
    title="IITM Mastery Dashboard API",
    version="2.0.0",
    description="Maths 2 & Stats 2 practice, SM-2 flashcards, diagnostics, mock exams and exports.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS or ["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def _auto_seed_empty_database() -> None:
    """Populate a fresh database (e.g. a brand-new Neon instance) on first boot.

    Runs in a background thread so the server binds its port immediately.
    Set IITM_AUTO_SEED=false to disable. Existing databases are left untouched.
    """
    if os.getenv("IITM_AUTO_SEED", "true").strip().lower() in {"0", "false", "no", "off"}:
        return

    import threading

    threading.Thread(target=_seed_if_empty, name="auto-seed", daemon=True).start()


def _seed_if_empty() -> None:
    try:
        from database import SessionLocal

        db = SessionLocal()
        try:
            empty = db.query(Question).count() == 0
        finally:
            db.close()
        if not empty:
            return

        import ingest_data as ing

        ing.Base.metadata.create_all(bind=ing.engine)
        ing.run_migrations()
        ing.seed_week_one(ing.SessionLocal())
        db = ing.SessionLocal()
        try:
            ing.seed_curated(db)
            ing.prune_obsolete(db)
        finally:
            db.close()
        print("[auto-seed] curated content loaded into an empty database")
    except Exception as exc:  # pragma: no cover - startup must never crash
        print(f"[auto-seed] skipped: {exc}")


DIAGNOSTIC_CATEGORIES = {
    "calculation_slip",
    "formula_forgotten",
    "trap_fallen",
    "concept_gap",
    "limits_error",
    "arithmetic",
    "formula",
    "trap",
    "concept",
    "limits",
}


# ── helpers ───────────────────────────────────────────────────────────────────
def _week_ids_for_course(db: Session, course_id: str | None) -> list[int]:
    if not course_id:
        return []
    return [w.id for w in db.query(Week).filter(Week.course_id == course_id).all()]


def _parse_weeks(raw: str | None) -> list[int]:
    if not raw:
        return []
    result: list[int] = []
    for chunk in raw.split(","):
        chunk = chunk.strip()
        if chunk.isdigit():
            result.append(int(chunk))
    return sorted(set(result))


def _get_or_create_progress(db: Session, question_id: str) -> QuestionProgress:
    progress = db.query(QuestionProgress).filter(QuestionProgress.question_id == question_id).first()
    if progress is None:
        progress = QuestionProgress(question_id=question_id, status="new")
        db.add(progress)
        db.flush()
    return progress


def _question_payload(q: Question, progress: QuestionProgress | None = None) -> dict[str, Any]:
    options: list[str] = []
    if q.options_json:
        try:
            parsed = json.loads(q.options_json)
            if isinstance(parsed, list):
                options = [str(item) for item in parsed]
        except json.JSONDecodeError:
            options = []
    week = q.week
    topic = q.topic
    return {
        "id": q.id,
        "week_id": q.week_id,
        "week_number": week.week_number if week else None,
        "course_id": week.course_id if week else None,
        "topic_id": q.topic_id,
        "topic_title": topic.title if topic else None,
        "difficulty": q.difficulty,
        "source": q.source,
        "question_type": q.question_type,
        "prompt": q.prompt,
        "options": options,
        "is_pyq": bool(q.is_pyq),
        "frequency_tag": q.frequency_tag,
        "batch_number": int(getattr(q, "batch_number", 1) or 1),
        "is_archived": bool(getattr(q, "is_archived", False)),
        "reattempt_queued": bool(getattr(q, "reattempt_queued", False)),
        "status": progress.status if progress else "new",
        "hints_revealed": progress.hints_revealed if progress else 0,
        "solution_opened": progress.solution_opened if progress else False,
    }


def _week_stats(db: Session, week: Week) -> dict[str, Any]:
    question_ids = [
        row[0]
        for row in db.query(Question.id)
        .filter(Question.week_id == week.id, Question.is_archived == False)  # noqa: E712
        .all()
    ]
    total = len(question_ids)
    if question_ids:
        mastered = (
            db.query(QuestionProgress)
            .filter(
                QuestionProgress.question_id.in_(question_ids),
                QuestionProgress.status == "mastered",
            )
            .count()
        )
        attempted = (
            db.query(QuestionProgress)
            .filter(
                QuestionProgress.question_id.in_(question_ids),
                QuestionProgress.status != "new",
            )
            .count()
        )
    else:
        mastered = attempted = 0
    topics = db.query(Topic).filter(Topic.week_id == week.id).order_by(Topic.title).all()
    mastery_exams = (
        db.query(ExamAttempt)
        .filter(
            ExamAttempt.course_id == week.course_id,
            ExamAttempt.exam_type == f"Week {week.week_number} Mastery",
        )
        .all()
    )
    exam_ready = any(e.total > 0 and (e.score / e.total) >= 0.75 for e in mastery_exams)
    return {
        "id": week.id,
        "course_id": week.course_id,
        "week_number": week.week_number,
        "title": week.title,
        "exam_phase": week.exam_phase,
        "question_count": total,
        "mastered_count": mastered,
        "attempted_count": attempted,
        "mastery_percent": round(mastered / total * 100, 1) if total else 0.0,
        "exam_ready": exam_ready,
        "topics": [{"id": t.id, "title": t.title} for t in topics],
    }


def _streak_and_today(db: Session, course_id: str | None = None) -> tuple[int, int, list[dict]]:
    attempt_query = db.query(func.date(QuestionAttempt.attempted_at))
    review_query = db.query(func.date(FlashcardReview.reviewed_at))
    activity_query = db.query(ActivityLog.day)
    if course_id:
        attempt_query = attempt_query.join(Question, QuestionAttempt.question_id == Question.id).join(
            Week, Question.week_id == Week.id
        ).filter(Week.course_id == course_id)
        review_query = review_query.join(Flashcard, FlashcardReview.flashcard_id == Flashcard.id).join(
            Week, Flashcard.week_id == Week.id
        ).filter(Week.course_id == course_id)

    days: set[date] = set()
    for (raw,) in attempt_query.distinct().all():
        if raw:
            days.add(raw if isinstance(raw, date) else date.fromisoformat(str(raw)))
    for (raw,) in review_query.distinct().all():
        if raw:
            days.add(raw if isinstance(raw, date) else date.fromisoformat(str(raw)))
    for (raw,) in activity_query.distinct().all():
        if raw:
            days.add(raw if isinstance(raw, date) else date.fromisoformat(str(raw)))

    today = date.today()
    cursor = today if today in days else today - timedelta(days=1)
    streak = 0
    while cursor in days:
        streak += 1
        cursor -= timedelta(days=1)

    q_today = db.query(QuestionAttempt).filter(func.date(QuestionAttempt.attempted_at) == today.isoformat())
    if course_id:
        q_today = q_today.join(Question, QuestionAttempt.question_id == Question.id).join(
            Week, Question.week_id == Week.id
        ).filter(Week.course_id == course_id)
    questions_today = len({row.question_id for row in q_today.all()})

    activity: list[dict] = []
    for offset in range(13, -1, -1):
        day = today - timedelta(days=offset)
        day_attempts = db.query(QuestionAttempt).filter(
            func.date(QuestionAttempt.attempted_at) == day.isoformat()
        )
        if course_id:
            day_attempts = day_attempts.join(Question, QuestionAttempt.question_id == Question.id).join(
                Week, Question.week_id == Week.id
            ).filter(Week.course_id == course_id)
        activity.append({"date": day.isoformat(), "attempts": day_attempts.count()})

    return streak, questions_today, activity


def _latex_to_text(latex: str) -> str:
    import re

    text = latex or ""
    text = re.sub(r"\\(?:left|right|,|;|!|quad|qquad)", " ", text)
    text = re.sub(r"\\text\{([^{}]*)\}", r"\1", text)
    text = re.sub(r"\\operatorname\{([^{}]*)\}", r"\1", text)
    text = re.sub(r"\\vec\{?([A-Za-z])\}?", r"\1", text)
    text = re.sub(r"\\hat\{?([A-Za-z])\}?", r"\1", text)
    text = re.sub(r"\\bar\{?([A-Za-z])\}?", r"\1", text)
    text = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"(\1)/(\2)", text)
    text = re.sub(r"\\sqrt\{([^{}]*)\}", r"sqrt(\1)", text)
    replacements = {
        r"\cdot": "·",
        r"\times": "×",
        r"\le": "≤",
        r"\ge": "≥",
        r"\neq": "≠",
        r"\approx": "≈",
        r"\infty": "∞",
        r"\pi": "π",
        r"\lambda": "λ",
        r"\sigma": "σ",
        r"\mu": "μ",
        r"\rho": "ρ",
        r"\theta": "θ",
        r"\alpha": "α",
        r"\beta": "β",
        r"\Sigma": "Σ",
        r"\sum": "Σ",
        r"\int": "∫",
        r"\partial": "∂",
        r"\pm": "±",
        r"\to": "→",
        r"\Rightarrow": "⇒",
        r"\begin{pmatrix}": "[",
        r"\end{pmatrix}": "]",
        r"\begin{bmatrix}": "[",
        r"\end{bmatrix}": "]",
        r"\\": "; ",
    }
    for needle, replacement in replacements.items():
        text = text.replace(needle, replacement)
    text = text.replace("$", "").replace("{", "").replace("}", "")
    return re.sub(r"\s+", " ", text).strip()


def _filter_questions(
    db: Session,
    *,
    course_id: str | None = None,
    week_id: int | None = None,
    weeks: Iterable[int] = (),
    topic_id: str | None = None,
    difficulty: str | None = None,
    question_type: str | None = None,
    is_pyq: bool | None = None,
    only_unsolved: bool = False,
    filter_name: str | None = None,
    search: str | None = None,
    archived: bool = False,
):
    query = db.query(Question).join(Week, Question.week_id == Week.id)
    query = query.filter(Question.is_archived == archived)
    if course_id:
        query = query.filter(Week.course_id == course_id)
    if week_id is not None:
        query = query.filter(Question.week_id == week_id)
    week_list = list(weeks)
    if week_list:
        query = query.filter(Week.week_number.in_(week_list))
    if topic_id:
        query = query.filter(Question.topic_id == topic_id)
    if difficulty:
        query = query.filter(Question.difficulty == difficulty)
    if question_type:
        query = query.filter(Question.question_type == question_type)
    if is_pyq is not None:
        query = query.filter(Question.is_pyq == is_pyq)
    if search:
        query = query.filter(Question.prompt.ilike(f"%{search}%"))

    mode = (filter_name or "").lower()
    if only_unsolved or mode == "unsolved":
        query = query.filter(
            ~Question.progress.has(QuestionProgress.status == "mastered")
        )
    elif mode == "mastered":
        query = query.filter(Question.progress.has(QuestionProgress.status == "mastered"))
    elif mode == "mistakes":
        query = query.filter(
            Question.id.in_(
                db.query(MistakeNotebook.question_id).filter(MistakeNotebook.resolved == False)  # noqa: E712
            )
        )
    elif mode == "pyq":
        query = query.filter(Question.is_pyq == True)  # noqa: E712
    elif mode == "hinted":
        query = query.filter(Question.progress.has(QuestionProgress.hints_revealed > 0))

    return query.order_by(
        Question.reattempt_queued.desc(),
        Week.week_number,
        Question.batch_number.desc(),
        Question.id,
    )


# ── health / config ───────────────────────────────────────────────────────────
@app.get("/")
def root():
    return {
        "message": "IITM Mastery Dashboard API is running",
        "version": "2.0.0",
        "docs": "/docs",
        "ai_tutor": bool(GROQ_API_KEY),
    }


@app.get("/health")
@app.get("/api/health")
def health(db: Session = Depends(get_db)):
    return {
        "status": "ok",
        "courses": db.query(Course).count(),
        "weeks": db.query(Week).count(),
        "questions": db.query(Question).count(),
        "flashcards": db.query(Flashcard).count(),
    }


@app.get("/api/config")
def get_config():
    today = date.today()
    countdown = {
        name: {
            "date": value.isoformat(),
            "days_left": max((value - today).days, 0),
        }
        for name, value in EXAM_DATES.items()
    }
    return {
        "exam_dates": countdown,
        "daily_question_target": DAILY_QUESTION_TARGET,
        "answer_tolerance": ANSWER_TOLERANCE,
        "ai_tutor": {"enabled": bool(GROQ_API_KEY), "model": GROQ_MODEL if GROQ_API_KEY else None},
    }


# ── daily question rollout (10:00 AM local cycle) ────────────────────────────

# A new rollout cycle begins each day at 10:00 local time, so before 10:00 the
# previous day's question is still "today". The one-click Roll button draws an
# instant random question and records it in the same cycle's history.
ROLLOUT_HOUR = 10


def _cycle_date(now: datetime | None = None) -> date:
    """Date key of the active rollout cycle (resets daily at 10:00 local)."""
    now = now or datetime.now()
    if now.hour < ROLLOUT_HOUR:
        return (now - timedelta(days=1)).date()
    return now.date()


def _next_rollout_at(now: datetime | None = None) -> datetime:
    """Timestamp of the next 10:00 rollout."""
    now = now or datetime.now()
    candidate = now.replace(hour=ROLLOUT_HOUR, minute=0, second=0, microsecond=0)
    if now >= candidate:
        candidate += timedelta(days=1)
    return candidate


def _course_question_ids(db: Session, course_id: str, week_number: int | None = None) -> list[str]:
    if week_number is not None:
        week = (
            db.query(Week)
            .filter(Week.course_id == course_id, Week.week_number == week_number)
            .first()
        )
        if not week:
            return []
        return sorted(row[0] for row in db.query(Question.id).filter(Question.week_id == week.id).all())
    week_ids = _week_ids_for_course(db, course_id)
    if not week_ids:
        return []
    return sorted(row[0] for row in db.query(Question.id).filter(Question.week_id.in_(week_ids)).all())


def _current_daily_row(db: Session, course_id: str, cycle: date) -> DailyQuestion | None:
    """The question currently on show for the cycle (latest daily/roll row)."""
    return (
        db.query(DailyQuestion)
        .filter(DailyQuestion.course_id == course_id, DailyQuestion.date == cycle)
        .order_by(DailyQuestion.selected_at.desc(), DailyQuestion.id.desc())
        .first()
    )


def _daily_lock_id(db: Session, course_id: str, cycle: date) -> str | None:
    """Deterministically pick the day's question so it is stable until 10:00."""
    ids = _course_question_ids(db, course_id)
    if not ids:
        return None
    mastered = {
        row[0]
        for row in db.query(QuestionProgress.question_id)
        .filter(QuestionProgress.question_id.in_(ids), QuestionProgress.status == "mastered")
        .all()
    }
    pool = [qid for qid in ids if qid not in mastered] or ids
    rng = random.Random(f"{course_id}:{cycle.isoformat()}")
    return rng.choice(pool)


def _ensure_daily_row(db: Session, course_id: str, cycle: date) -> DailyQuestion | None:
    """Return the active row for the cycle, creating the daily lock if needed."""
    row = _current_daily_row(db, course_id, cycle)
    if row is not None:
        return row
    locked = _daily_lock_id(db, course_id, cycle)
    if locked is None:
        return None
    row = DailyQuestion(
        course_id=course_id,
        question_id=locked,
        date=cycle,
        kind="daily",
        selected_at=datetime.now(),
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def _daily_payload(db: Session, question: Question, cycle: date, row: DailyQuestion | None) -> dict[str, Any]:
    progress = db.query(QuestionProgress).filter(QuestionProgress.question_id == question.id).first()
    payload = _question_payload(question, progress)
    payload["cycle_date"] = cycle.isoformat()
    payload["kind"] = row.kind if row else "daily"
    payload["next_roll_at"] = _next_rollout_at().isoformat(timespec="seconds")
    return payload


@app.get("/api/daily-question")
def get_daily_question(
    course_id: str = Query(...),
    db: Session = Depends(get_db),
):
    cycle = _cycle_date()
    row = _ensure_daily_row(db, course_id, cycle)
    if row is None:
        raise HTTPException(status_code=404, detail="No daily question available")
    question = db.query(Question).filter(Question.id == row.question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="No daily question available")
    return _daily_payload(db, question, cycle, row)


@app.post("/api/daily-question/roll")
def roll_daily_question(
    course_id: str = Query(...),
    exclude: str | None = Query(default=None, description="Question id to avoid repeating"),
    week_number: int | None = Query(default=None, ge=1, le=12, description="Optional week number (1-12) for weekly rollout"),
    db: Session = Depends(get_db),
):
    """One-click instant roll: draw a fresh random question for the cycle (optionally scoped to a week)."""
    cycle = _cycle_date()
    ids = _course_question_ids(db, course_id, week_number=week_number)
    if not ids:
        raise HTTPException(status_code=404, detail="No questions available")
    current = _current_daily_row(db, course_id, cycle)
    current_id = exclude or (current.question_id if current else None)
    unmastered = [
        qid for qid in ids
        if qid not in {
            row[0]
            for row in db.query(QuestionProgress.question_id)
            .filter(QuestionProgress.question_id.in_(ids), QuestionProgress.status == "mastered")
            .all()
        }
    ]
    base_pool = unmastered or ids
    pool = [qid for qid in base_pool if qid != current_id] or [qid for qid in ids if qid != current_id] or ids
    rng = random.Random()
    chosen = rng.choice(pool)
    row = DailyQuestion(
        course_id=course_id,
        question_id=chosen,
        date=cycle,
        kind="roll",
        selected_at=datetime.now(),
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    question = db.query(Question).filter(Question.id == chosen).first()
    if not question:
        raise HTTPException(status_code=404, detail="No daily question available")
    return _daily_payload(db, question, cycle, row)


@app.get("/api/daily-question/history")
def get_daily_question_history(
    course_id: str = Query(...),
    days: int = Query(default=30, ge=1, le=365),
    db: Session = Depends(get_db),
):
    rows = (
        db.query(DailyQuestion)
        .filter(DailyQuestion.course_id == course_id)
        .filter(DailyQuestion.date >= _cycle_date() - timedelta(days=days))
        .order_by(DailyQuestion.date.desc(), DailyQuestion.selected_at.desc())
        .all()
    )
    # Keep only the question that was actually live for each cycle date.
    latest_by_date: dict[str, DailyQuestion] = {}
    for row in rows:
        key = row.date.isoformat()
        if key not in latest_by_date:
            latest_by_date[key] = row
    result = []
    for row in latest_by_date.values():
        q = db.query(Question).filter(Question.id == row.question_id).first()
        p = db.query(QuestionProgress).filter(QuestionProgress.question_id == row.question_id).first()
        saved = (
            db.query(SavedItem)
            .filter(SavedItem.item_type == "question", SavedItem.item_id == row.question_id)
            .first()
            is not None
        )
        result.append({
            "date": row.date.isoformat(),
            "question_id": row.question_id,
            "question_prompt": q.prompt[:200] if q else "",
            "week_number": q.week.week_number if q and q.week else None,
            "difficulty": q.difficulty if q else None,
            "source": q.source if q else None,
            "is_pyq": bool(q.is_pyq) if q else False,
            "kind": row.kind,
            "status": p.status if p else "new",
            "hints_revealed": p.hints_revealed if p else 0,
            "saved": saved,
        })
    return {"history": result, "next_roll_at": _next_rollout_at().isoformat(timespec="seconds")}


@app.post("/api/daily-question/reset")
def reset_daily_question(
    course_id: str = Query(...),
    db: Session = Depends(get_db),
):
    """Force reset the daily question cache (e.g. for a new semester start)."""
    db.query(DailyQuestion).filter(DailyQuestion.course_id == course_id).delete()
    db.commit()
    return {"message": "Daily question cache reset"}


# ── saved library (bookmarked questions & flashcards) ────────────────────────

def _saved_item_payload(db: Session, item: SavedItem) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "id": item.id,
        "item_type": item.item_type,
        "item_id": item.item_id,
        "course_id": item.course_id,
        "note": item.note,
        "created_at": item.created_at.isoformat(),
        "question": None,
        "flashcard": None,
    }
    if item.item_type == "question":
        q = db.query(Question).filter(Question.id == item.item_id).first()
        if q:
            progress = db.query(QuestionProgress).filter(QuestionProgress.question_id == q.id).first()
            payload["question"] = _question_payload(q, progress)
    else:
        card = db.query(Flashcard).filter(Flashcard.id == item.item_id).first()
        if card:
            payload["flashcard"] = {
                "id": card.id,
                "week_id": card.week_id,
                "week_number": card.week.week_number if card.week else None,
                "course_id": card.week.course_id if card.week else None,
                "concept_name": card.concept_name,
                "formula_latex": card.formula_latex,
                "key_insight": card.key_insight,
                "exam_tip": card.exam_tip,
            }
    return payload


@app.get("/api/saved")
def list_saved(
    item_type: str | None = Query(default=None),
    course_id: str | None = Query(default=None),
    db: Session = Depends(get_db),
):
    query = db.query(SavedItem)
    if item_type:
        query = query.filter(SavedItem.item_type == item_type)
    if course_id:
        query = query.filter(SavedItem.course_id == course_id)
    items = query.order_by(SavedItem.created_at.desc()).all()
    return [_saved_item_payload(db, item) for item in items]


@app.get("/api/saved/ids")
def list_saved_ids(
    item_type: str = Query(...),
    db: Session = Depends(get_db),
):
    rows = db.query(SavedItem.item_id).filter(SavedItem.item_type == item_type).all()
    return {"item_ids": [row[0] for row in rows]}


@app.get("/api/saved/status")
def saved_status(
    item_type: str = Query(...),
    item_id: str = Query(...),
    db: Session = Depends(get_db),
):
    exists = (
        db.query(SavedItem)
        .filter(SavedItem.item_type == item_type, SavedItem.item_id == item_id)
        .first()
        is not None
    )
    return {"saved": exists}


@app.post("/api/saved")
def save_item(payload: SavedItemRequest, db: Session = Depends(get_db)):
    item = (
        db.query(SavedItem)
        .filter(SavedItem.item_type == payload.item_type, SavedItem.item_id == payload.item_id)
        .first()
    )
    if item is None:
        item = SavedItem(
            item_type=payload.item_type,
            item_id=payload.item_id,
            course_id=payload.course_id,
            note=payload.note,
            created_at=datetime.now(),
        )
        db.add(item)
    elif payload.note is not None:
        item.note = payload.note
    db.commit()
    db.refresh(item)
    return _saved_item_payload(db, item)


@app.delete("/api/saved/{item_type}/{item_id}")
def unsave_item(item_type: str, item_id: str, db: Session = Depends(get_db)):
    deleted = (
        db.query(SavedItem)
        .filter(SavedItem.item_type == item_type, SavedItem.item_id == item_id)
        .delete()
    )
    db.commit()
    return {"deleted": int(deleted)}

# ── courses / weeks / topics ─────────────────────────────────────────────────
@app.get("/api/courses")
def get_courses(db: Session = Depends(get_db)):
    courses = db.query(Course).order_by(Course.id).all()
    result = []
    for course in courses:
        week_ids = _week_ids_for_course(db, course.id)
        total = db.query(Question).filter(Question.week_id.in_(week_ids)).count() if week_ids else 0
        mastered = 0
        attempted = 0
        if week_ids:
            qids = [row[0] for row in db.query(Question.id).filter(Question.week_id.in_(week_ids)).all()]
            if qids:
                mastered = (
                    db.query(QuestionProgress)
                    .filter(QuestionProgress.question_id.in_(qids), QuestionProgress.status == "mastered")
                    .count()
                )
                attempted = (
                    db.query(QuestionProgress)
                    .filter(QuestionProgress.question_id.in_(qids), QuestionProgress.status != "new")
                    .count()
                )
        result.append(
            {
                "id": course.id,
                "title": course.title,
                "description": course.description,
                "accent_color": course.accent_color,
                "question_count": total,
                "mastered_count": mastered,
                "attempted_count": attempted,
                "mastery_percent": round(mastered / total * 100, 1) if total else 0.0,
            }
        )
    return result


@app.get("/api/courses/{course_id}")
def get_course(course_id: str, db: Session = Depends(get_db)):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course


@app.get("/api/courses/{course_id}/weeks")
def get_weeks(course_id: str, db: Session = Depends(get_db)):
    weeks = db.query(Week).filter(Week.course_id == course_id).order_by(Week.week_number).all()
    return [_week_stats(db, week) for week in weeks]


@app.get("/api/weeks/{week_id}")
def get_week(week_id: int, db: Session = Depends(get_db)):
    week = db.query(Week).filter(Week.id == week_id).first()
    if not week:
        raise HTTPException(status_code=404, detail="Week not found")
    return _week_stats(db, week)


@app.post("/api/weeks/{week_id}/rollout")
def rollout_week_questions(week_id: int, db: Session = Depends(get_db)):
    """Archive attempted questions in this week and generate 50 brand-new Hybrid questions."""
    week = db.query(Week).filter(Week.id == week_id).first()
    if not week:
        raise HTTPException(status_code=404, detail="Week not found")

    active_qs = (
        db.query(Question)
        .filter(Question.week_id == week_id, Question.is_archived == False)  # noqa: E712
        .all()
    )
    active_ids = [q.id for q in active_qs]
    attempted_ids = set()
    if active_ids:
        attempted_ids = {
            row[0]
            for row in db.query(QuestionProgress.question_id)
            .filter(
                QuestionProgress.question_id.in_(active_ids),
                QuestionProgress.status != "new",
            )
            .all()
        }

    archived_count = 0
    for q in active_qs:
        if q.id in attempted_ids:
            q.is_archived = True
            q.reattempt_queued = False
            archived_count += 1

    max_batch = (
        db.query(func.max(Question.batch_number))
        .filter(Question.week_id == week_id)
        .scalar()
        or 1
    )
    next_batch = int(max_batch) + 1

    generated, ai_count = generate_week_rollout(
        course_id=week.course_id,
        week_number=week.week_number,
        week_title=week.title,
        batch_number=next_batch,
        total_count=50,
        ai_target=15,
    )

    existing_topics = {
        t.title.lower(): t
        for t in db.query(Topic).filter(Topic.week_id == week_id).all()
    }
    fallback_topic = next(iter(existing_topics.values()), None)

    for item in generated:
        t_key = item["topic"].lower()
        topic_obj = existing_topics.get(t_key)
        if not topic_obj:
            t_slug = re.sub(r"[^a-z0-9]+", "-", t_key).strip("-")[:40] or "rollout"
            t_id = f"{week.course_id}-w{week.week_number:02d}-{t_slug}-b{next_batch}"
            if db.query(Topic).filter(Topic.id == t_id).first() is None:
                topic_obj = Topic(id=t_id, week_id=week_id, title=item["topic"])
                db.add(topic_obj)
                db.flush()
                existing_topics[t_key] = topic_obj
            else:
                topic_obj = fallback_topic

        db.add(
            Question(
                id=item["id"],
                week_id=week_id,
                topic_id=topic_obj.id if topic_obj else None,
                difficulty=item["difficulty"],
                source=item["source"],
                question_type=item["question_type"],
                prompt=item["prompt"],
                options_json=json.dumps(item["options"]) if item["options"] else None,
                accepted_answers_json=json.dumps(item["accepted_answers"]),
                hint_1_concept=item["hint_1_concept"],
                hint_2_formula=item["hint_2_formula"],
                hint_3_setup=item["hint_3_setup"],
                solution_steps_json=json.dumps(item["solution_steps"]),
                trap_warning=item["trap_warning"],
                geometric_intuition=item["geometric_intuition"],
                is_pyq=item["is_pyq"],
                batch_number=next_batch,
                is_archived=False,
                reattempt_queued=False,
            )
        )

    db.commit()
    return {
        "week_id": week_id,
        "week_number": week.week_number,
        "batch_number": next_batch,
        "archived_count": archived_count,
        "generated_count": len(generated),
        "ai_generated_count": ai_count,
        "message": (
            f"Week {week.week_number} Batch {next_batch} rolled out: "
            f"{len(generated)} brand-new questions ({ai_count} Groq AI + {len(generated)-ai_count} Parametric), "
            f"{archived_count} attempted questions archived."
        ),
    }


@app.get("/api/weeks/{week_id}/topics")
def get_topics(week_id: int, db: Session = Depends(get_db)):
    topics = db.query(Topic).filter(Topic.week_id == week_id).order_by(Topic.title).all()
    result = []
    for topic in topics:
        count = db.query(Question).filter(Question.topic_id == topic.id).count()
        result.append({"id": topic.id, "week_id": topic.week_id, "title": topic.title, "question_count": count})
    return result


# ── questions ────────────────────────────────────────────────────────────────
@app.get("/api/questions")
def get_questions(
    course_id: str | None = Query(default=None),
    week_id: int | None = Query(default=None),
    weeks: str | None = Query(default=None, description="Comma-separated week numbers, e.g. 1,2,3,4"),
    topic_id: str | None = Query(default=None),
    difficulty: str | None = Query(default=None),
    question_type: str | None = Query(default=None),
    is_pyq: bool | None = Query(default=None),
    only_unsolved: bool = Query(default=False),
    filter: str | None = Query(default=None, description="all | pyq | unsolved | mastered | mistakes | hinted"),
    search: str | None = Query(default=None),
    archived: bool = Query(default=False),
    limit: int = Query(default=200, ge=1, le=1000),
    offset: int = Query(default=0, ge=0),
    random_order: bool = Query(default=False),
    db: Session = Depends(get_db),
):
    query = _filter_questions(
        db,
        course_id=course_id,
        week_id=week_id,
        weeks=_parse_weeks(weeks),
        topic_id=topic_id,
        difficulty=difficulty,
        question_type=question_type,
        is_pyq=is_pyq,
        only_unsolved=only_unsolved,
        filter_name=filter,
        search=search,
        archived=archived,
    )
    questions = query.all()
    if random_order:
        random.shuffle(questions)
    questions = questions[offset : offset + limit]
    progress_map = {
        p.question_id: p
        for p in db.query(QuestionProgress)
        .filter(QuestionProgress.question_id.in_([q.id for q in questions]))
        .all()
    }
    return [_question_payload(q, progress_map.get(q.id)) for q in questions]


@app.get("/api/questions/{question_id}")
def get_question(question_id: str, db: Session = Depends(get_db)):
    question = db.query(Question).filter(Question.id == question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    progress = db.query(QuestionProgress).filter(QuestionProgress.question_id == question_id).first()
    return _question_payload(question, progress)


# ── answer checking / progress ───────────────────────────────────────────────
@app.post("/api/eval/check-answer")
def check_answer(payload: AnswerCheckRequest, db: Session = Depends(get_db)):
    question = db.query(Question).filter(Question.id == payload.question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")

    result = evaluate_answer(question, payload.user_input, payload.input_type, ANSWER_TOLERANCE)

    progress = _get_or_create_progress(db, question.id)
    now = datetime.utcnow()
    progress.hints_revealed = max(progress.hints_revealed, payload.hints_revealed)
    progress.solution_opened = progress.solution_opened or payload.solution_opened
    progress.last_attempted_at = now
    progress.updated_at = now

    if result["is_correct"]:
        progress.correct_count += 1
        clean_solve = progress.hints_revealed == 0 and not progress.solution_opened
        if clean_solve:
            progress.status = "mastered"
        elif progress.status != "mastered":
            progress.status = "attempted"
    else:
        progress.wrong_count += 1
        progress.status = "needs_review"

    attempt = QuestionAttempt(
        question_id=question.id,
        attempted_at=now,
        user_answer=payload.user_input,
        is_correct=result["is_correct"],
        hints_revealed=progress.hints_revealed,
        solution_opened=progress.solution_opened,
        time_spent_seconds=payload.time_spent_seconds,
    )
    db.add(attempt)
    db.commit()
    db.refresh(progress)

    return {
        **result,
        "status": progress.status,
        "hints_revealed": progress.hints_revealed,
        "solution_opened": progress.solution_opened,
    }


@app.post("/api/questions/{question_id}/reattempt")
def reattempt_archived_question(question_id: str, db: Session = Depends(get_db)):
    """Move an archived question back to the front of Practice Arena for reattempting."""
    question = db.query(Question).filter(Question.id == question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    question.is_archived = False
    question.reattempt_queued = True
    db.commit()
    return {"id": question_id, "is_archived": False, "reattempt_queued": True}


@app.post("/api/questions/{question_id}/archive-reattempt")
def archive_reattempted_question(question_id: str, db: Session = Depends(get_db)):
    """Mark a reattempted question as attempted and send it back to Archive."""
    question = db.query(Question).filter(Question.id == question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    progress = _get_or_create_progress(db, question_id)
    if progress.status == "new":
        progress.status = "attempted"
    progress.updated_at = datetime.utcnow()
    question.reattempt_queued = False
    question.is_archived = True
    db.commit()
    return {
        "id": question_id,
        "status": progress.status,
        "is_archived": True,
        "reattempt_queued": False,
    }


@app.post("/api/questions/{question_id}/reveal-hint")
def reveal_hint(question_id: str, payload: HintRevealRequest, db: Session = Depends(get_db)):
    question = db.query(Question).filter(Question.id == question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    hints = {
        1: question.hint_1_concept,
        2: question.hint_2_formula,
        3: question.hint_3_setup,
    }
    content = hints.get(payload.hint_level) or ""

    progress = _get_or_create_progress(db, question_id)
    progress.hints_revealed = max(progress.hints_revealed, payload.hint_level)
    if progress.status in {"new", "mastered"}:
        progress.status = "attempted"
    progress.updated_at = datetime.utcnow()
    db.commit()

    return {"hint_level": payload.hint_level, "content": content, "status": progress.status}


@app.post("/api/questions/{question_id}/reveal-solution")
def reveal_solution(question_id: str, db: Session = Depends(get_db)):
    question = db.query(Question).filter(Question.id == question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    progress = _get_or_create_progress(db, question_id)
    progress.solution_opened = True
    progress.status = "needs_review"
    progress.updated_at = datetime.utcnow()
    db.commit()
    return {
        "steps": json.loads(question.solution_steps_json),
        "trap_warning": question.trap_warning,
        "geometric_intuition": question.geometric_intuition,
        "status": progress.status,
    }


@app.post("/api/questions/{question_id}/status")
def set_question_status(question_id: str, payload: QuestionStatusRequest, db: Session = Depends(get_db)):
    question = db.query(Question).filter(Question.id == question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    progress = _get_or_create_progress(db, question_id)
    progress.status = payload.status
    progress.updated_at = datetime.utcnow()
    db.commit()
    return {"question_id": question_id, "status": progress.status}


# ── flashcards ───────────────────────────────────────────────────────────────
@app.get("/api/flashcards/due")
def get_due_flashcards(
    course_id: str | None = Query(default=None),
    limit: int = Query(default=50, ge=1, le=500),
    db: Session = Depends(get_db),
):
    today = date.today()
    query = db.query(Flashcard).filter(Flashcard.next_review_date <= today)
    if course_id:
        query = query.join(Week, Flashcard.week_id == Week.id).filter(Week.course_id == course_id)
    return query.order_by(Flashcard.next_review_date, Flashcard.id).limit(limit).all()


@app.get("/api/flashcards")
def get_flashcards(
    course_id: str | None = Query(default=None),
    week_id: int | None = Query(default=None),
    db: Session = Depends(get_db),
):
    query = db.query(Flashcard).join(Week, Flashcard.week_id == Week.id)
    if course_id:
        query = query.filter(Week.course_id == course_id)
    if week_id is not None:
        query = query.filter(Flashcard.week_id == week_id)
    return query.order_by(Week.week_number, Flashcard.id).all()


@app.get("/api/flashcards/stats")
def get_flashcard_stats(course_id: str | None = Query(default=None), db: Session = Depends(get_db)):
    today = date.today()
    base = db.query(Flashcard)
    if course_id:
        base = base.join(Week, Flashcard.week_id == Week.id).filter(Week.course_id == course_id)
    total = base.count()
    due = base.filter(Flashcard.next_review_date <= today).count()
    review_query = db.query(FlashcardReview).filter(func.date(FlashcardReview.reviewed_at) == today.isoformat())
    if course_id:
        review_query = review_query.join(Flashcard, FlashcardReview.flashcard_id == Flashcard.id).join(
            Week, Flashcard.week_id == Week.id
        ).filter(Week.course_id == course_id)
    reviewed_today = review_query.count()
    return {"total": total, "due": due, "reviewed_today": reviewed_today}


@app.get("/api/flashcards/{flashcard_id}")
def get_flashcard(flashcard_id: str, db: Session = Depends(get_db)):
    card = db.query(Flashcard).filter(Flashcard.id == flashcard_id).first()
    if not card:
        raise HTTPException(status_code=404, detail="Flashcard not found")
    return card


@app.post("/api/flashcards/{flashcard_id}/review")
def review_flashcard(flashcard_id: str, payload: FlashcardReviewRequest, db: Session = Depends(get_db)):
    card = db.query(Flashcard).filter(Flashcard.id == flashcard_id).first()
    if not card:
        raise HTTPException(status_code=404, detail="Flashcard not found")

    updated = sm2_update(card.sm2_ease_factor, card.sm2_interval_days, card.sm2_repetition, payload.rating)
    card.sm2_ease_factor = updated["ease_factor"]
    card.sm2_interval_days = updated["interval_days"]
    card.sm2_repetition = updated["repetition"]
    card.next_review_date = date.fromisoformat(updated["next_review_date"])

    db.add(FlashcardReview(flashcard_id=flashcard_id, reviewed_at=datetime.utcnow(), rating=payload.rating))
    db.commit()
    return {
        "message": "Review recorded",
        "next_review": updated["next_review_date"],
        "interval_days": updated["interval_days"],
        "ease_factor": updated["ease_factor"],
    }


# ── mistakes ─────────────────────────────────────────────────────────────────
@app.post("/api/mistakes/flag")
def flag_mistake(payload: MistakeFlagRequest, db: Session = Depends(get_db)):
    question = db.query(Question).filter(Question.id == payload.question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    category = payload.diagnostic_category if payload.diagnostic_category in DIAGNOSTIC_CATEGORIES else "concept_gap"
    existing = (
        db.query(MistakeNotebook)
        .filter(MistakeNotebook.question_id == payload.question_id, MistakeNotebook.resolved == False)  # noqa: E712
        .first()
    )
    if existing:
        existing.diagnostic_category = category
        if payload.user_notes:
            existing.user_notes = payload.user_notes
        db.commit()
        return {"message": "Mistake updated", "id": existing.id}

    entry = MistakeNotebook(
        question_id=payload.question_id,
        diagnostic_category=category,
        user_notes=payload.user_notes,
        resolved=False,
        created_at=datetime.utcnow(),
    )
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return {"message": "Flagged to mistake notebook", "id": entry.id}


@app.get("/api/mistakes")
def get_mistakes(
    resolved: bool | None = Query(default=False),
    course_id: str | None = Query(default=None),
    db: Session = Depends(get_db),
):
    query = db.query(MistakeNotebook).join(Question, MistakeNotebook.question_id == Question.id).join(
        Week, Question.week_id == Week.id
    )
    if resolved is not None:
        query = query.filter(MistakeNotebook.resolved == resolved)
    if course_id:
        query = query.filter(Week.course_id == course_id)
    rows = query.order_by(MistakeNotebook.created_at.desc()).all()
    result = []
    for row in rows:
        question = row.question
        result.append(
            {
                "id": row.id,
                "question_id": row.question_id,
                "question_prompt": question.prompt if question else None,
                "difficulty": question.difficulty if question else None,
                "source": question.source if question else None,
                "week_id": question.week_id if question else None,
                "week_number": question.week.week_number if question and question.week else None,
                "course_id": question.week.course_id if question and question.week else None,
                "diagnostic_category": row.diagnostic_category,
                "user_notes": row.user_notes,
                "resolved": row.resolved,
                "created_at": row.created_at,
            }
        )
    return result


@app.patch("/api/mistakes/{mistake_id}/resolve")
def resolve_mistake(mistake_id: int, db: Session = Depends(get_db)):
    entry = db.query(MistakeNotebook).filter(MistakeNotebook.id == mistake_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Not found")
    entry.resolved = True
    db.commit()
    return {"message": "Marked as resolved", "id": mistake_id}


@app.post("/api/mistakes/{mistake_id}/resolve")
def resolve_mistake_post(mistake_id: int, db: Session = Depends(get_db)):
    """POST alias kept for older clients and simple HTML forms."""
    return resolve_mistake(mistake_id, db)


# ── analytics ────────────────────────────────────────────────────────────────
@app.get("/api/analytics/summary")
def get_analytics(course_id: str | None = Query(default=None), db: Session = Depends(get_db)):
    attempt_query = db.query(QuestionAttempt)
    if course_id:
        attempt_query = attempt_query.join(Question, QuestionAttempt.question_id == Question.id).join(
            Week, Question.week_id == Week.id
        ).filter(Week.course_id == course_id)
    attempts = attempt_query.all()
    total = len(attempts)
    correct = sum(1 for attempt in attempts if attempt.is_correct)

    mistake_query = db.query(MistakeNotebook).filter(MistakeNotebook.resolved == False)  # noqa: E712
    if course_id:
        mistake_query = mistake_query.join(Question, MistakeNotebook.question_id == Question.id).join(
            Week, Question.week_id == Week.id
        ).filter(Week.course_id == course_id)
    open_mistakes = mistake_query.count()

    week_ids = _week_ids_for_course(db, course_id) if course_id else [w.id for w in db.query(Week).all()]
    question_ids = [row[0] for row in db.query(Question.id).filter(Question.week_id.in_(week_ids)).all()] if week_ids else []
    mastered = 0
    if question_ids:
        mastered = (
            db.query(QuestionProgress)
            .filter(QuestionProgress.question_id.in_(question_ids), QuestionProgress.status == "mastered")
            .count()
        )

    accuracy_by_week = []
    weeks = db.query(Week).filter(Week.id.in_(week_ids)).order_by(Week.week_number).all() if week_ids else []
    for week in weeks:
        week_attempts = [
            a
            for a in attempts
            if a.question is not None and a.question.week_id == week.id
        ]
        week_correct = sum(1 for a in week_attempts if a.is_correct)
        accuracy_by_week.append(
            {
                "week_id": week.id,
                "week_number": week.week_number,
                "title": week.title,
                "attempts": len(week_attempts),
                "correct": week_correct,
                "accuracy": round(week_correct / len(week_attempts) * 100, 1) if week_attempts else 0.0,
            }
        )

    diag_query = (
        db.query(MistakeNotebook.diagnostic_category, func.count(MistakeNotebook.id))
        .filter(MistakeNotebook.resolved == False)  # noqa: E712
    )
    if course_id:
        diag_query = (
            diag_query.join(Question, MistakeNotebook.question_id == Question.id)
            .join(Week, Question.week_id == Week.id)
            .filter(Week.course_id == course_id)
        )
    diagnostics = diag_query.group_by(MistakeNotebook.diagnostic_category).all()

    streak, questions_today, activity = _streak_and_today(db, course_id)
    exams = (
        db.query(ExamAttempt)
        .filter(ExamAttempt.course_id == course_id)
        .order_by(ExamAttempt.finished_at.desc())
        .limit(8)
        .all()
        if course_id
        else db.query(ExamAttempt).order_by(ExamAttempt.finished_at.desc()).limit(8).all()
    )

    return {
        "total_attempts": total,
        "correct_attempts": correct,
        "accuracy_percent": round(correct / total * 100, 1) if total else 0.0,
        "open_mistakes": open_mistakes,
        "streak": streak,
        "questions_today": questions_today,
        "daily_target": DAILY_QUESTION_TARGET,
        "mastered_count": mastered,
        "total_questions": len(question_ids),
        "mastery_percent": round(mastered / len(question_ids) * 100, 1) if question_ids else 0.0,
        "accuracy_by_week": accuracy_by_week,
        "diagnostic_breakdown": {category: count for category, count in diagnostics},
        "activity": activity,
        "exam_results": [
            {
                "id": e.id,
                "exam_type": e.exam_type,
                "score": e.score,
                "total": e.total,
                "percent": round(e.score / e.total * 100, 1) if e.total else 0.0,
                "finished_at": e.finished_at,
                "duration_seconds": e.duration_seconds,
            }
            for e in exams
        ],
    }


@app.get("/api/analytics/topics")
def get_topic_analytics(course_id: str | None = Query(default=None), db: Session = Depends(get_db)):
    query = (
        db.query(Topic.id, Topic.title, Week.week_number, Week.course_id, func.count(QuestionAttempt.id), func.sum(QuestionAttempt.is_correct))
        .join(Question, Question.topic_id == Topic.id)
        .join(Week, Topic.week_id == Week.id)
        .outerjoin(QuestionAttempt, QuestionAttempt.question_id == Question.id)
        .group_by(Topic.id)
    )
    if course_id:
        query = query.filter(Week.course_id == course_id)
    rows = query.all()
    return [
        {
            "topic_id": row[0],
            "topic": row[1],
            "week_number": row[2],
            "course_id": row[3],
            "attempts": row[4] or 0,
            "correct": int(row[5] or 0),
            "accuracy": round((row[5] or 0) / row[4] * 100, 1) if row[4] else 0.0,
        }
        for row in rows
    ]


# ── activity & mock exams ────────────────────────────────────────────────────
@app.post("/api/activity/log")
def log_activity(payload: ActivityLogRequest, db: Session = Depends(get_db)):
    today = date.today()
    entry = db.query(ActivityLog).filter(ActivityLog.day == today, ActivityLog.kind == payload.kind).first()
    if entry:
        entry.count += max(1, payload.count)
    else:
        db.add(
            ActivityLog(
                day=today,
                kind=payload.kind,
                count=max(1, payload.count),
                created_at=datetime.utcnow(),
            )
        )
    db.commit()
    return {"message": "Activity logged", "day": today.isoformat(), "kind": payload.kind}


@app.post("/api/exams")
def save_exam_result(payload: ExamResultRequest, db: Session = Depends(get_db)):
    course = db.query(Course).filter(Course.id == payload.course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    now = datetime.utcnow()
    entry = ExamAttempt(
        course_id=payload.course_id,
        exam_type=payload.exam_type,
        started_at=payload.started_at or now,
        finished_at=payload.finished_at or now,
        score=payload.score,
        total=payload.total,
        duration_seconds=payload.duration_seconds,
        details_json=json.dumps(payload.details) if payload.details is not None else None,
    )
    db.add(entry)
    db.add(ActivityLog(day=date.today(), kind="mock_exam", count=1, created_at=now))
    db.commit()
    db.refresh(entry)
    return {"message": "Exam result saved", "id": entry.id}


@app.get("/api/exams")
def get_exam_results(course_id: str | None = Query(default=None), db: Session = Depends(get_db)):
    query = db.query(ExamAttempt)
    if course_id:
        query = query.filter(ExamAttempt.course_id == course_id)
    return query.order_by(ExamAttempt.finished_at.desc()).limit(50).all()


# ── exports ──────────────────────────────────────────────────────────────────
def _export_cards(db: Session, course_id: str, weeks: list[int]) -> tuple[Course, list[Flashcard], list[Week]]:
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    query = db.query(Flashcard).join(Week, Flashcard.week_id == Week.id).filter(Week.course_id == course_id)
    if weeks:
        query = query.filter(Week.week_number.in_(weeks))
    cards = query.order_by(Week.week_number, Flashcard.id).all()
    week_rows = db.query(Week).filter(Week.course_id == course_id, Week.id.in_([c.week_id for c in cards])).all() if cards else []
    return course, cards, week_rows


@app.get("/api/export/cheatsheet", response_class=HTMLResponse)
def export_cheatsheet(
    course_id: str = Query(...),
    weeks: str | None = Query(default=None),
    db: Session = Depends(get_db),
):
    course, cards, week_rows = _export_cards(db, course_id, _parse_weeks(weeks))
    week_label = ", ".join(str(w.week_number) for w in week_rows) if weeks else "Weeks 1-12"
    card_html = "".join(
        f"""
        <article class="card">
          <h3>{card.concept_name}</h3>
          <div class="formula">$${card.formula_latex}$$</div>
          <p><strong>Key insight:</strong> {card.key_insight}</p>
          {f'<p class="tip"><strong>Exam tip:</strong> {card.exam_tip}</p>' if card.exam_tip else ''}
        </article>"""
        for card in cards
    )
    return f"""<!doctype html>
<html><head><meta charset="utf-8"><title>{course.title} - Formula Sheet</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<style>
  body {{ font-family: Inter, system-ui, sans-serif; margin: 24px; color: #0f172a; }}
  h1 {{ font-size: 22px; margin-bottom: 4px; }}
  .meta {{ color: #64748b; margin-bottom: 18px; }}
  .grid {{ column-count: 2; column-gap: 18px; }}
  .card {{ break-inside: avoid; border: 1px solid #e2e8f0; border-radius: 10px; padding: 12px 14px; margin-bottom: 14px; }}
  .card h3 {{ font-size: 14px; margin: 0 0 8px; color: #4338ca; }}
  .formula {{ font-size: 14px; margin-bottom: 8px; }}
  p {{ font-size: 12px; line-height: 1.45; margin: 6px 0; }}
  .tip {{ color: #92400e; }}
  @media print {{ .grid {{ column-count: 2; }} body {{ margin: 12mm; }} }}
</style></head>
<body>
  <h1>{course.title} - Formula Cheat Sheet</h1>
  <div class="meta">{week_label} · {len(cards)} formulas · Generated {date.today().isoformat()}</div>
  <div class="grid">{card_html}</div>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"
    onload="renderMathInElement(document.body, {{delimiters:[{{left:'$$',right:'$$',display:true}},{{left:'$',right:'$',display:false}}]}});"></script>
</body></html>"""


@app.get("/api/export/pdf")
def export_pdf(
    course_id: str = Query(...),
    weeks: str | None = Query(default=None),
    db: Session = Depends(get_db),
):
    try:
        from reportlab.lib import colors
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
        from reportlab.lib.units import mm
        from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
    except ImportError as exc:  # pragma: no cover - optional dependency
        raise HTTPException(status_code=503, detail="PDF export requires reportlab (pip install reportlab)") from exc

    course, cards, week_rows = _export_cards(db, course_id, _parse_weeks(weeks))
    week_label = ", ".join(str(w.week_number) for w in week_rows) if weeks else "Weeks 1-12"

    def esc(text: str) -> str:
        return (
            (text or "")
            .replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
        )

    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        leftMargin=14 * mm,
        rightMargin=14 * mm,
        topMargin=14 * mm,
        bottomMargin=14 * mm,
        title=f"{course.title} Formula Sheet",
    )
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle("CardTitle", parent=styles["Heading3"], fontSize=10, leading=12, textColor=colors.HexColor("#4338ca"))
    body_style = ParagraphStyle("CardBody", parent=styles["BodyText"], fontSize=7.5, leading=9.5)
    formula_style = ParagraphStyle("Formula", parent=body_style, fontName="Courier", fontSize=8, leading=10)

    story = [
        Paragraph(esc(f"{course.title} - Formula Cheat Sheet"), styles["Title"]),
        Paragraph(esc(f"{week_label} · {len(cards)} formulas · Generated {date.today().isoformat()}"), styles["Normal"]),
        Spacer(1, 6 * mm),
    ]

    cells = []
    for card in cards:
        content = [
            Paragraph(esc(card.concept_name), title_style),
            Paragraph(esc(_latex_to_text(card.formula_latex)), formula_style),
            Spacer(1, 2),
            Paragraph(esc(card.key_insight), body_style),
        ]
        if card.exam_tip:
            content.append(Paragraph(esc(f"Exam tip: {card.exam_tip}"), body_style))
        cells.append(content)

    rows = []
    for index in range(0, len(cells), 2):
        pair = cells[index : index + 2]
        if len(pair) == 1:
            pair.append("")
        rows.append(pair)

    if rows:
        table = Table(rows, colWidths=[88 * mm, 88 * mm])
        table.setStyle(
            TableStyle(
                [
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("BOX", (0, 0), (-1, -1), 0.4, colors.HexColor("#cbd5e1")),
                    ("INNERGRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#e2e8f0")),
                    ("LEFTPADDING", (0, 0), (-1, -1), 6),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                    ("TOPPADDING", (0, 0), (-1, -1), 6),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ]
            )
        )
        story.append(table)
    else:
        story.append(Paragraph("No flashcards found for this selection.", body_style))

    doc.build(story)
    buffer.seek(0)
    filename = f"{course_id}-formula-sheet.pdf"
    return StreamingResponse(
        buffer,
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


@app.get("/api/export/anki")
def export_anki(
    course_id: str = Query(...),
    weeks: str | None = Query(default=None),
    db: Session = Depends(get_db),
):
    course, cards, _ = _export_cards(db, course_id, _parse_weeks(weeks))
    lines = ["#separator:tab", "#html:true", "#deck:" + course.title.replace("\t", " ")]
    for card in cards:
        back_parts = [f"<div>{card.formula_latex}</div>"]
        if card.key_insight:
            back_parts.append(f"<div><b>Insight:</b> {card.key_insight}</div>")
        if card.exam_tip:
            back_parts.append(f"<div><b>Exam tip:</b> {card.exam_tip}</div>")
        front = card.concept_name.replace("\t", " ")
        back = "".join(back_parts).replace("\t", " ")
        lines.append(f"{front}\t{back}")
    payload = "\n".join(lines) + "\n"
    filename = f"{course_id}-flashcards.tsv"
    return Response(
        content=payload,
        media_type="text/tab-separated-values; charset=utf-8",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


# ── optional Groq AI tutor ───────────────────────────────────────────────────
@app.get("/api/ai/status")
def ai_status():
    return {"enabled": bool(GROQ_API_KEY), "model": GROQ_MODEL if GROQ_API_KEY else None}


@app.post("/api/ai/explain")
def ai_explain(payload: AIExplainRequest, db: Session = Depends(get_db)):
    if not GROQ_API_KEY:
        raise HTTPException(
            status_code=503,
            detail="AI tutor is not configured. Set the GROQ_API_KEY environment variable and restart the backend.",
        )

    question_text = payload.question or ""
    solution = ""
    if payload.question_id:
        question = db.query(Question).filter(Question.id == payload.question_id).first()
        if question:
            question_text = question.prompt
            solution = "\n".join(json.loads(question.solution_steps_json))

    if not question_text:
        raise HTTPException(status_code=400, detail="Provide a question or question_id")

    system_prompt = (
        "You are an IIT Madras Foundation Term 2 tutor for Maths 2 and Stats 2. "
        "Explain in short, exam-focused steps. Use LaTeX with $...$ for maths. "
        "Do not give only the final answer; teach the recognition trigger and the method."
    )
    user_prompt = f"Question:\n{question_text}\n\n"
    if payload.user_attempt:
        user_prompt += f"Student attempt:\n{payload.user_attempt}\n\n"
    if solution:
        user_prompt += f"Reference solution (use it, but explain independently):\n{solution}\n\n"
    user_prompt += f"Mode: {payload.mode}. Give a concise walkthrough and one exam trap."

    try:
        response = httpx.post(
            GROQ_URL,
            headers={"Authorization": f"Bearer {GROQ_API_KEY}", "Content-Type": "application/json"},
            json={
                "model": GROQ_MODEL,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                "temperature": 0.2,
                "max_tokens": 700,
            },
            timeout=40.0,
        )
        response.raise_for_status()
        data = response.json()
        answer = data["choices"][0]["message"]["content"]
    except httpx.HTTPError as exc:
        raise HTTPException(status_code=502, detail=f"AI provider error: {exc}") from exc
    except (KeyError, IndexError, ValueError) as exc:
        raise HTTPException(status_code=502, detail="Unexpected AI provider response") from exc

    return {"answer": answer, "model": GROQ_MODEL}


# ── preferences ──────────────────────────────────────────────────────────────
@app.get("/api/preferences/{key}")
def get_preference(key: str, db: Session = Depends(get_db)):
    pref = db.query(UserPreference).filter(UserPreference.key == key).first()
    return {"key": key, "value": pref.value if pref else None}


@app.post("/api/preferences/{key}")
def set_preference(key: str, value: str, db: Session = Depends(get_db)):
    pref = db.query(UserPreference).filter(UserPreference.key == key).first()
    if pref:
        pref.value = value
    else:
        db.add(UserPreference(key=key, value=value))
    db.commit()
    return {"key": key, "value": value}
