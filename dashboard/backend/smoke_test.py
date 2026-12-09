"""End-to-end smoke test for the backend (database, SymPy, SM-2, REST API)."""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:  # noqa: BLE001
    pass

from fastapi.testclient import TestClient  # noqa: E402

from database import SessionLocal  # noqa: E402
from main import app  # noqa: E402
from math_eval import (  # noqa: E402
    check_matrix_answer,
    check_mcq_answer,
    check_msq_answer,
    check_numeric_answer,
)
from models import Course, Flashcard, Question, Topic, Week  # noqa: E402
from srs import sm2_update  # noqa: E402

FAILURES: list[str] = []


def check(label: str, condition: bool, detail: str = "") -> None:
    status = "PASS" if condition else "FAIL"
    print(f"  [{status}] {label}" + (f" - {detail}" if detail and not condition else ""))
    if not condition:
        FAILURES.append(label)


def main() -> None:
    db = SessionLocal()
    print("=== DATABASE ===")
    courses = db.query(Course).all()
    weeks = db.query(Week).count()
    questions = db.query(Question).count()
    flashcards = db.query(Flashcard).count()
    topics = db.query(Topic).count()
    check("two courses", len(courses) == 2, str(len(courses)))
    check("24 weeks", weeks == 24, str(weeks))
    check("12+ questions", questions >= 120, str(questions))
    check("100+ flashcards", flashcards >= 100, str(flashcards))
    check("topics created", topics >= 40, str(topics))
    for course in courses:
        course_weeks = db.query(Week).filter(Week.course_id == course.id).all()
        for week in course_weeks:
            count = db.query(Question).filter(Question.week_id == week.id).count()
            check(f"{course.id} week {week.week_number} has questions", count > 0, str(count))
    db.close()

    print("\n=== MATH ENGINE ===")
    cases = [
        ("5", ["5", "5.0"], True, "exact integer"),
        ("1/2", ["0.5"], True, "fraction equals decimal"),
        ("-3/4", ["-0.75"], True, "negative fraction"),
        ("sqrt(25)", ["5"], True, "sqrt expression"),
        ("0.3+0.1", ["0.4"], True, "float arithmetic"),
        ("1/sqrt(2)", ["0.7071"], True, "radical decimal"),
        ("7", ["5"], False, "wrong answer"),
        ("x+1", ["2"], False, "variable rejected"),
        ("__import__('os').system('echo hi')", ["1"], False, "code injection rejected"),
    ]
    for user_input, accepted, expected, label in cases:
        result = check_numeric_answer(user_input, accepted)
        check(label, result["is_correct"] == expected, str(result))

    matrix = check_matrix_answer("[[1,2],[3,4]]", ["[[1,2],[3,4]]"])
    check("matrix equality", matrix["is_correct"])
    matrix_wrong = check_matrix_answer("[[1,2],[3,5]]", ["[[1,2],[3,4]]"])
    check("matrix mismatch", not matrix_wrong["is_correct"])
    check("MSQ exact", check_msq_answer(["A", "C"], ["A", "C"])["is_correct"])
    check("MSQ partial", not check_msq_answer(["A"], ["A", "C"])["is_correct"])
    check("MCQ letter", check_mcq_answer("D", "D")["is_correct"])

    print("\n=== SM-2 ===")
    forgot = sm2_update(2.5, 6, 3, 1)
    hard = sm2_update(2.5, 1, 1, 2)
    good = sm2_update(2.5, 1, 0, 3)
    easy = sm2_update(2.5, 6, 2, 4)
    check("forgot resets interval", forgot["interval_days"] == 1 and forgot["repetition"] == 0)
    check("hard grows interval", hard["interval_days"] >= 6)
    check("good first interval", good["interval_days"] == 1)
    check("easy increases ease", easy["ease_factor"] > 2.5)

    print("\n=== REST API ===")
    client = TestClient(app)
    health = client.get("/api/health")
    check("health", health.status_code == 200 and health.json()["status"] == "ok")

    maths = client.get("/api/questions", params={"course_id": "maths2", "limit": 1000}).json()
    stats = client.get("/api/questions", params={"course_id": "stats2", "limit": 1000}).json()
    course_meta = {c["id"]: c for c in client.get("/api/courses").json()}
    check(
        "course filter maths",
        len(maths) == min(course_meta["maths2"]["question_count"], 1000),
        f"{len(maths)} != {course_meta['maths2']['question_count']}",
    )
    check(
        "course filter stats",
        len(stats) == min(course_meta["stats2"]["question_count"], 1000),
        f"{len(stats)} != {course_meta['stats2']['question_count']}",
    )
    check("no cross-course leakage", all(q["course_id"] == "maths2" for q in maths))
    check("no hints in list payload", all("hint_1_concept" not in q for q in maths))
    check("no solution in list payload", all("solution_steps_json" not in q for q in maths))

    weeks_payload = client.get("/api/courses/maths2/weeks").json()
    expected_quiz1 = sum(w["question_count"] for w in weeks_payload if w["week_number"] <= 4)
    quiz1 = client.get(
        "/api/questions", params={"course_id": "maths2", "weeks": "1,2,3,4", "limit": 1000}
    ).json()
    check("week block filter", len(quiz1) == expected_quiz1, f"{len(quiz1)} != {expected_quiz1}")

    check("week mastery metadata", len(weeks_payload) == 12 and "mastery_percent" in weeks_payload[0])
    check("week topics", len(weeks_payload[1]["topics"]) >= 3)

    target = maths[0]

    # Pick a simple numeric question straight from the content pack so the
    # "correct answer" check does not depend on question ordering.
    from ingest_data import QUESTIONS

    def _plain_number(value: object) -> bool:
        text = str(value).strip().lstrip("+-")
        return text.replace(".", "", 1).isdigit()

    numeric = next(
        p
        for p in QUESTIONS["maths2"]
        if p["question_type"] == "numeric"
        and p.get("accepted_answers")
        and _plain_number(p["accepted_answers"][0])
    )
    hint = client.post(f"/api/questions/{target['id']}/reveal-hint", json={"hint_level": 1})
    check("hint reveal", hint.status_code == 200 and bool(hint.json()["content"]))
    check("hint does not leak solution", "solution_steps_json" not in hint.json())

    wrong = client.post(
        "/api/eval/check-answer",
        json={"question_id": target["id"], "user_input": "999999", "input_type": "numeric"},
    )
    check("wrong answer recorded", wrong.status_code == 200 and wrong.json()["is_correct"] is False)
    check("wrong answer has no answer key", "correct_answer_hint" not in wrong.json())

    right = client.post(
        "/api/eval/check-answer",
        json={
            "question_id": numeric["id"],
            "user_input": str(numeric["accepted_answers"][0]),
            "input_type": "numeric",
            "hints_revealed": 0,
        },
    )
    check("right answer accepted", right.status_code == 200 and right.json()["is_correct"] is True)

    solution = client.post(f"/api/questions/{target['id']}/reveal-solution")
    check("solution reveal", solution.status_code == 200 and len(solution.json()["steps"]) >= 1)
    check("solution demotes status", solution.json()["status"] == "needs_review")

    analytics = client.get("/api/analytics/summary", params={"course_id": "maths2"}).json()
    for key in ("streak", "questions_today", "accuracy_by_week", "diagnostic_breakdown", "activity"):
        check(f"analytics has {key}", key in analytics)

    flag = client.post(
        "/api/mistakes/flag",
        json={"question_id": target["id"], "diagnostic_category": "concept_gap"},
    )
    check("flag mistake", flag.status_code == 200 and "id" in flag.json())
    mistake_id = flag.json()["id"]
    resolved = client.post(f"/api/mistakes/{mistake_id}/resolve")
    check("resolve via POST alias", resolved.status_code == 200)

    due = client.get("/api/flashcards/due", params={"course_id": "maths2", "limit": 500}).json()
    check("due flashcards", len(due) >= 50, str(len(due)))
    if due:
        review = client.post(f"/api/flashcards/{due[0]['id']}/review", json={"rating": 3})
        check("flashcard review", review.status_code == 200 and review.json()["interval_days"] >= 1)

    pdf = client.get("/api/export/pdf", params={"course_id": "maths2", "weeks": "1,2"})
    check("PDF export", pdf.status_code == 200 and pdf.headers["content-type"] == "application/pdf")
    anki = client.get("/api/export/anki", params={"course_id": "maths2"})
    check("Anki TSV export", anki.status_code == 200 and "#separator:tab" in anki.text)
    cheat = client.get("/api/export/cheatsheet", params={"course_id": "stats2"})
    check("cheatsheet export", cheat.status_code == 200 and "Formula Cheat Sheet" in cheat.text)

    config = client.get("/api/config").json()
    check("config countdown", "Quiz 1" in config["exam_dates"] and "days_left" in config["exam_dates"]["Quiz 1"])
    check("AI status endpoint", client.get("/api/ai/status").status_code == 200)

    print("\n" + "=" * 50)
    if FAILURES:
        print(f"FAILED: {len(FAILURES)} check(s)")
        for failure in FAILURES:
            print(f"  - {failure}")
        sys.exit(1)
    print("ALL BACKEND CHECKS PASSED")


if __name__ == "__main__":
    main()
