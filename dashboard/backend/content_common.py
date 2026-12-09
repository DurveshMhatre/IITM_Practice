"""Shared helpers for the curated 12-week content packs."""


def Q(
    qid: str,
    week: int,
    topic: str,
    qtype: str,
    difficulty: str,
    source: str,
    prompt: str,
    answers: list[str],
    hints: tuple[str, str, str],
    steps: list[str],
    trap: str,
    intuition: str,
    options: list[str] | None = None,
    pyq: bool = False,
) -> dict:
    return {
        "id": qid,
        "week": week,
        "topic": topic,
        "question_type": qtype,
        "difficulty": difficulty,
        "source": source,
        "prompt": prompt,
        "accepted_answers": answers,
        "hint_1_concept": hints[0],
        "hint_2_formula": hints[1],
        "hint_3_setup": hints[2],
        "solution_steps": steps,
        "trap_warning": trap,
        "geometric_intuition": intuition,
        "options": options,
        "is_pyq": pyq,
    }


def F(cid: str, week: int, concept: str, formula: str, insight: str, tip: str) -> dict:
    return {
        "id": cid,
        "week": week,
        "concept_name": concept,
        "formula_latex": formula,
        "key_insight": insight,
        "exam_tip": tip,
    }
