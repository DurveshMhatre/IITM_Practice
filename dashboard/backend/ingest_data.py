"""Content ingestion for the IITM Mastery Dashboard.

Usage:
    python ingest_data.py                 # seed/refresh the full 12-week bank
    python ingest_data.py --extract       # also write best-effort drafts from the
                                          # exported ChatGPT markdown files

The curated pack in ``content_*.py`` is the source of truth for seeded content.
The optional extractor scans the raw markdown notes and writes *draft* questions
to ``content/extracted_*.json`` for manual review; drafts are never inserted into
the database automatically because the notes are conversational and often lack a
verified final answer.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import date, datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Ensure emoji / maths symbols never crash a cp1252 Windows console.
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:  # noqa: BLE001
    pass

from database import Base, SessionLocal, engine, run_migrations  # noqa: E402
from models import (  # noqa: E402
    Course,
    DailyQuestion,
    Flashcard,
    FlashcardReview,
    MistakeNotebook,
    Question,
    QuestionAttempt,
    QuestionProgress,
    SavedItem,
    Topic,
    Week,
)
from content_pack import FLASHCARDS, QUESTIONS, WEEK1_TOPICS, WEEKS  # noqa: E402

COURSES = {
    "maths2": (
        "Mathematics II",
        "Linear algebra, vector spaces, eigenvalues, multivariable calculus and double integrals",
        "#818cf8",
    ),
    "stats2": (
        "Statistics II",
        "Joint, marginal and conditional distributions, expectation, sampling and inference",
        "#22d3ee",
    ),
}


def slug(text: str) -> str:
    cleaned = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return cleaned[:42] or "topic"


def upsert_week(db, course_id: str, number: int, title: str, phase: str) -> Week:
    week = db.query(Week).filter(Week.course_id == course_id, Week.week_number == number).first()
    if week is None:
        week = Week(course_id=course_id, week_number=number)
        db.add(week)
    week.title = title
    week.exam_phase = phase
    db.flush()
    return week


def ensure_topic(db, week: Week, course_prefix: str, title: str, cache: dict) -> Topic:
    key = (week.id, title)
    if key in cache:
        return cache[key]
    base = f"{course_prefix}-w{week.week_number:02d}-{slug(title)}"
    topic_id = base
    suffix = 2
    while db.query(Topic).filter(Topic.id == topic_id).first() is not None:
        topic_id = f"{base}-{suffix}"
        suffix += 1
    topic = Topic(id=topic_id, week_id=week.id, title=title, description=None)
    db.add(topic)
    db.flush()
    cache[key] = topic
    return topic


def apply_question(db, week: Week, payload: dict, topic_id: str) -> bool:
    """Insert or update one question. Returns True when a row was inserted."""
    q = db.query(Question).filter(Question.id == payload["id"]).first()
    created = q is None
    if created:
        q = Question(id=payload["id"])
        db.add(q)
    q.week_id = week.id
    q.topic_id = topic_id
    q.question_type = payload["question_type"]
    q.difficulty = payload["difficulty"]
    q.source = payload["source"]
    q.prompt = payload["prompt"]
    q.accepted_answers_json = json.dumps(payload["accepted_answers"])
    q.hint_1_concept = payload["hint_1_concept"]
    q.hint_2_formula = payload["hint_2_formula"]
    q.hint_3_setup = payload["hint_3_setup"]
    q.solution_steps_json = json.dumps(payload["solution_steps"])
    q.trap_warning = payload["trap_warning"]
    q.geometric_intuition = payload["geometric_intuition"]
    q.is_pyq = bool(payload["is_pyq"])
    q.options_json = json.dumps(payload["options"]) if payload.get("options") else None
    return created


def apply_flashcard(db, week: Week, payload: dict) -> bool:
    card = db.query(Flashcard).filter(Flashcard.id == payload["id"]).first()
    created = card is None
    if created:
        card = Flashcard(id=payload["id"], next_review_date=date.today())
        db.add(card)
    card.week_id = week.id
    card.concept_name = payload["concept_name"]
    card.formula_latex = payload["formula_latex"]
    card.key_insight = payload["key_insight"]
    card.exam_tip = payload["exam_tip"]
    return created


def seed_week_one(db) -> None:
    """Run the original hand-written Week 1 bank, then attach concept topics."""
    import seed_data  # noqa: F401 - module performs the idempotent Week 1 seed

    # Assign Week 1 topics after the seed has committed.
    topic_cache: dict = {}
    for qid, topic_title in WEEK1_TOPICS.items():
        q = db.query(Question).filter(Question.id == qid).first()
        if not q:
            continue
        week = db.query(Week).filter(Week.id == q.week_id).first()
        if not week:
            continue
        topic = ensure_topic(
            db, week, "m2" if week.course_id == "maths2" else "s2", topic_title, topic_cache
        )
        q.topic_id = topic.id
    db.commit()


def seed_curated(db) -> dict:
    inserted_q = inserted_f = 0

    for course_id, (title, description, accent) in COURSES.items():
        course = db.query(Course).filter(Course.id == course_id).first()
        if course is None:
            course = Course(id=course_id)
            db.add(course)
        course.title = title
        course.description = description
        course.accent_color = accent
    db.flush()

    for course_id, weeks in WEEKS.items():
        prefix = "m2" if course_id == "maths2" else "s2"
        topic_cache: dict = {}
        week_objs = {}
        for number, title, phase in weeks:
            week_objs[number] = upsert_week(db, course_id, number, title, phase)

        # Week 1 topics are attached by seed_week_one; still include them in cache.
        for number, week in week_objs.items():
            existing_topics = db.query(Topic).filter(Topic.week_id == week.id).all()
            for topic in existing_topics:
                topic_cache[(week.id, topic.title)] = topic

        for payload in QUESTIONS[course_id]:
            week = week_objs[payload["week"]]
            topic = ensure_topic(db, week, prefix, payload["topic"], topic_cache)
            if apply_question(db, week, payload, topic.id):
                inserted_q += 1

        for payload in FLASHCARDS[course_id]:
            week = week_objs[payload["week"]]
            if apply_flashcard(db, week, payload):
                inserted_f += 1

    db.commit()
    return {"questions": inserted_q, "flashcards": inserted_f}


def _chunks(items: list, size: int = 400):
    for index in range(0, len(items), size):
        yield items[index:index + size]


def prune_obsolete(db) -> dict:
    """Delete questions/flashcards no longer produced by the content pack.

    Dependent learning rows (attempts, mistakes, progress, daily selections,
    reviews, bookmarks) are removed first so no orphan references remain.
    """
    keep_q = {payload["id"] for payloads in QUESTIONS.values() for payload in payloads}
    keep_f = {payload["id"] for payloads in FLASHCARDS.values() for payload in payloads}

    week_ids = [w.id for w in db.query(Week).filter(Week.course_id.in_(list(COURSES))).all()]
    removed_q = removed_f = removed_t = 0
    if not week_ids:
        return {"questions": 0, "flashcards": 0, "topics": 0}

    stale_q = [
        row[0]
        for row in db.query(Question.id).filter(Question.week_id.in_(week_ids)).all()
        if row[0] not in keep_q
    ]
    for chunk in _chunks(stale_q):
        db.query(QuestionAttempt).filter(QuestionAttempt.question_id.in_(chunk)).delete(synchronize_session=False)
        db.query(MistakeNotebook).filter(MistakeNotebook.question_id.in_(chunk)).delete(synchronize_session=False)
        db.query(QuestionProgress).filter(QuestionProgress.question_id.in_(chunk)).delete(synchronize_session=False)
        db.query(DailyQuestion).filter(DailyQuestion.question_id.in_(chunk)).delete(synchronize_session=False)
        db.query(SavedItem).filter(
            SavedItem.item_type == "question", SavedItem.item_id.in_(chunk)
        ).delete(synchronize_session=False)
        removed_q += db.query(Question).filter(Question.id.in_(chunk)).delete(synchronize_session=False)

    stale_f = [
        row[0]
        for row in db.query(Flashcard.id).filter(Flashcard.week_id.in_(week_ids)).all()
        if row[0] not in keep_f
    ]
    for chunk in _chunks(stale_f):
        db.query(FlashcardReview).filter(FlashcardReview.flashcard_id.in_(chunk)).delete(synchronize_session=False)
        db.query(SavedItem).filter(
            SavedItem.item_type == "flashcard", SavedItem.item_id.in_(chunk)
        ).delete(synchronize_session=False)
        removed_f += db.query(Flashcard).filter(Flashcard.id.in_(chunk)).delete(synchronize_session=False)

    # Drop topics that no longer anchor any question.
    for topic in db.query(Topic).filter(Topic.week_id.in_(week_ids)).all():
        has_question = db.query(Question.id).filter(Question.topic_id == topic.id).first()
        if has_question is None:
            db.delete(topic)
            removed_t += 1

    db.commit()
    return {"questions": removed_q, "flashcards": removed_f, "topics": removed_t}


def _extract_blocks(text: str) -> list[dict]:
    """Best-effort extraction of question-like sections from a ChatGPT export."""
    heading = re.compile(r"^(#{1,4})\s*(.+?)\s*$", re.MULTILINE)
    matches = list(heading.finditer(text))
    drafts: list[dict] = []
    for index, match in enumerate(matches):
        title = match.group(2).strip()
        if not re.search(r"(question\s*\d+|\bQ\s*\d+)", title, re.IGNORECASE):
            continue
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        body = text[start:end].strip()
        if len(body) < 40:
            continue
        # Drop the boilerplate "Your turn" style sections and keep the first
        # meaningful paragraph as the prompt draft.
        paragraphs = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]
        prompt = next((p for p in paragraphs if not p.startswith((">", "**Found", "Worked for"))), body[:600])
        drafts.append(
            {
                "title": title,
                "prompt": prompt[:1200],
                "raw_block": body[:4000],
                "status": "needs_review",
            }
        )
    return drafts


def extract_markdown() -> list[str]:
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    sources = {
        "maths2": os.path.join(root, "Maths2", "Maths 2 chatgpt.md"),
        "stats2": os.path.join(root, "Stats2", "Stats 2 chatgpt.md"),
    }
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "content")
    os.makedirs(out_dir, exist_ok=True)
    written: list[str] = []
    for course_id, path in sources.items():
        if not os.path.exists(path):
            continue
        with open(path, "r", encoding="utf-8", errors="replace") as handle:
            text = handle.read()
        drafts = _extract_blocks(text)
        target = os.path.join(out_dir, f"extracted_{course_id}.json")
        with open(target, "w", encoding="utf-8") as handle:
            json.dump(
                {
                    "source": path,
                    "generated_at": datetime.now().isoformat(timespec="seconds"),
                    "count": len(drafts),
                    "drafts": drafts,
                },
                handle,
                indent=2,
                ensure_ascii=False,
            )
        written.append(f"{target} ({len(drafts)} drafts)")
    return written


def main() -> None:
    parser = argparse.ArgumentParser(description="Seed the IITM mastery database")
    parser.add_argument("--extract", action="store_true", help="extract markdown drafts too")
    args = parser.parse_args()

    Base.metadata.create_all(bind=engine)
    run_migrations()
    seed_week_one(SessionLocal())
    db = SessionLocal()
    try:
        stats = seed_curated(db)
        pruned = prune_obsolete(db)
        total_q = db.query(Question).count()
        total_f = db.query(Flashcard).count()
        total_t = db.query(Topic).count()
    finally:
        db.close()

    print("Content ingestion complete")
    print(f"  new questions : {stats['questions']}")
    print(f"  new flashcards: {stats['flashcards']}")
    print(f"  pruned questions : {pruned['questions']}")
    print(f"  pruned flashcards: {pruned['flashcards']}")
    print(f"  pruned topics    : {pruned['topics']}")
    print(f"  database totals: {total_q} questions, {total_f} flashcards, {total_t} topics")
    if args.extract:
        for line in extract_markdown():
            print(f"  extracted: {line}")


if __name__ == "__main__":
    main()
