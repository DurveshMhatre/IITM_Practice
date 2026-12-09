"""SymPy powered answer checking.

The evaluator is deliberately conservative: only a small whitelist of maths
names is exposed, inputs are length-limited, and expressions containing
identifiers that look like Python internals are rejected.  A wrong answer never
receives the correct answer in the feedback (solutions stay behind the explicit
reveal endpoint).
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

import sympy
from sympy.parsing.sympy_parser import (
    convert_xor,
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)

TRANSFORMATIONS = standard_transformations + (
    implicit_multiplication_application,
    convert_xor,
)

_ALLOWED_NAMES: dict[str, Any] = {
    "sqrt": sympy.sqrt,
    "cbrt": sympy.cbrt,
    "sin": sympy.sin,
    "cos": sympy.cos,
    "tan": sympy.tan,
    "asin": sympy.asin,
    "acos": sympy.acos,
    "atan": sympy.atan,
    "sinh": sympy.sinh,
    "cosh": sympy.cosh,
    "tanh": sympy.tanh,
    "exp": sympy.exp,
    "log": sympy.log,
    "ln": sympy.log,
    "log10": lambda x: sympy.log(x, 10),
    "abs": sympy.Abs,
    "Abs": sympy.Abs,
    "factorial": sympy.factorial,
    "pi": sympy.pi,
    "e": sympy.E,
    "E": sympy.E,
    "oo": sympy.oo,
    "Rational": sympy.Rational,
    "Integer": sympy.Integer,
    "Float": sympy.Float,
    "Symbol": sympy.Symbol,
    "Matrix": sympy.Matrix,
}

_FORBIDDEN = re.compile(
    r"(__|\bimport\b|\bexec\b|\beval\b|\bopen\b|\blambda\b|\bglobals\b|\blocals\b|"
    r"\bcompile\b|\bos\b|\bsys\b|\bsubprocess\b|\[|\]|\{|\})"
)


class AnswerParseError(ValueError):
    pass


def _parse_expr(raw: str) -> sympy.Expr:
    text = (raw or "").strip()
    if not text:
        raise AnswerParseError("empty answer")
    if len(text) > 300:
        raise AnswerParseError("answer is too long")
    # A leading "=" is a common habit (e.g. "= 5").
    text = text.lstrip("=").strip()
    text = text.replace("−", "-").replace("×", "*").replace("÷", "/").replace("√", "sqrt")
    if _FORBIDDEN.search(text):
        raise AnswerParseError("unsupported characters")
    try:
        expr = parse_expr(
            text,
            local_dict=_ALLOWED_NAMES,
            global_dict={"__builtins__": {}},
            transformations=TRANSFORMATIONS,
            evaluate=True,
        )
    except Exception as exc:  # noqa: BLE001 - surface a friendly message
        raise AnswerParseError("could not parse the answer") from exc
    if not isinstance(expr, sympy.Expr):
        raise AnswerParseError("not a scalar expression")
    return expr


def _to_complex(expr: sympy.Expr) -> complex | None:
    if expr.free_symbols:
        return None
    try:
        value = expr.evalf()
        if value.is_real is False:
            return complex(value)
        return complex(float(value))
    except (TypeError, ValueError, AttributeError):
        try:
            return complex(expr)
        except (TypeError, ValueError):
            return None


def _close(a: complex, b: complex, tolerance: float) -> bool:
    return abs(a - b) <= tolerance * max(1.0, abs(b))


def _simplify_text(expr: sympy.Expr) -> str:
    try:
        return str(sympy.simplify(expr))
    except Exception:  # noqa: BLE001
        return str(expr)


def _parse_matrix(raw: str) -> sympy.Matrix:
    text = (raw or "").strip().replace("−", "-")
    if not text:
        raise AnswerParseError("empty matrix")
    if len(text) > 2000:
        raise AnswerParseError("matrix is too large")
    try:
        data = json.loads(text)
        if isinstance(data, list):
            return sympy.Matrix(data)
    except json.JSONDecodeError:
        pass
    # Accept "1,2;3,4" and "[[1,2],[3,4]]" style input as well.
    try:
        cleaned = text.replace(" ", "")
        if cleaned.startswith("[[") and cleaned.endswith("]]"):
            data = json.loads(cleaned.replace(";", ","))
            return sympy.Matrix(data)
        rows = [row for row in re.split(r"[;\n]", cleaned) if row]
        return sympy.Matrix([[sympy.sympify(cell) for cell in row.split(",")] for row in rows])
    except Exception as exc:  # noqa: BLE001
        raise AnswerParseError("could not parse the matrix") from exc


def _matrix_matches(user: sympy.Matrix, expected: sympy.Matrix, tolerance: float) -> bool:
    if user.shape != expected.shape:
        return False
    for i in range(user.rows):
        for j in range(user.cols):
            u = _to_complex(user[i, j])
            e = _to_complex(expected[i, j])
            if u is None or e is None or not _close(u, e, tolerance):
                return False
    return True


def check_numeric_answer(
    user_input: str, accepted_answers: list[str], tolerance: float = 1e-4
) -> dict:
    try:
        user_expr = _parse_expr(user_input)
    except AnswerParseError:
        return {
            "is_correct": False,
            "feedback": "Could not read that answer. Use a number, fraction or expression such as 3/4 or sqrt(2).",
            "simplified_form": user_input,
        }

    user_val = _to_complex(user_expr)
    if user_val is None:
        return {
            "is_correct": False,
            "feedback": "Your answer still contains a variable. Substitute a numerical value.",
            "simplified_form": _simplify_text(user_expr),
        }

    for ans in accepted_answers:
        try:
            expected = _parse_expr(str(ans))
        except AnswerParseError:
            continue
        expected_val = _to_complex(expected)
        if expected_val is not None and _close(user_val, expected_val, tolerance):
            return {
                "is_correct": True,
                "feedback": "Correct! Well done.",
                "simplified_form": _simplify_text(user_expr),
            }

    return {
        "is_correct": False,
        "feedback": f"Not quite. Your answer simplifies to {_simplify_text(user_expr)}. Re-check the formula or arithmetic, then try again.",
        "simplified_form": _simplify_text(user_expr),
    }


def check_matrix_answer(
    user_input: str, accepted_answers: list[str], tolerance: float = 1e-4
) -> dict:
    try:
        user_matrix = _parse_matrix(user_input)
    except AnswerParseError:
        return {
            "is_correct": False,
            "feedback": "Could not read that matrix. Use JSON such as [[1,2],[3,4]].",
            "simplified_form": user_input,
        }
    for ans in accepted_answers:
        try:
            expected = _parse_matrix(str(ans))
        except AnswerParseError:
            continue
        if _matrix_matches(user_matrix, expected, tolerance):
            return {
                "is_correct": True,
                "feedback": "Correct! The matrix matches.",
                "simplified_form": str(user_matrix.tolist()),
            }
    return {
        "is_correct": False,
        "feedback": "That matrix does not match. Check the size and every entry.",
        "simplified_form": str(user_matrix.tolist()),
    }


def _normalise_selection(value: str) -> set[str]:
    value = (value or "").strip()
    if not value:
        return set()
    try:
        parsed = json.loads(value)
        if isinstance(parsed, list):
            return {str(item).strip().upper() for item in parsed if str(item).strip()}
    except json.JSONDecodeError:
        pass
    tokens = re.split(r"[,;\s]+", value)
    letters = {token.strip().upper() for token in tokens if token.strip()}
    # Also support compact input like "AC".
    if len(letters) == 1 and re.fullmatch(r"[A-F]{2,6}", next(iter(letters))):
        return set(next(iter(letters)))
    return letters


def check_mcq_answer(user_selection: str, correct_selection: str) -> dict:
    user = (user_selection or "").strip().upper()
    correct = (correct_selection or "").strip().upper()
    match = re.search(r"[A-F]", user)
    user = match.group(0) if match else user
    is_correct = bool(user) and user == correct[:1]
    return {
        "is_correct": is_correct,
        "feedback": "Correct! That's the right choice."
        if is_correct
        else "Incorrect. Re-read the options and eliminate the ones that violate a definition or condition.",
        "simplified_form": user,
    }


def check_msq_answer(user_selections: list[str], correct_selections: list[str]) -> dict:
    user_set = {str(s).strip().upper() for s in user_selections if str(s).strip()}
    correct_set = {str(s).strip().upper() for s in correct_selections if str(s).strip()}
    is_correct = user_set == correct_set
    missing = sorted(correct_set - user_set)
    extra = sorted(user_set - correct_set)
    if is_correct:
        feedback = "Correct! All selections are right."
    elif missing and extra:
        feedback = f"Not quite. You missed {', '.join(missing)} and included {', '.join(extra)}."
    elif missing:
        feedback = f"Not quite. You missed {', '.join(missing)}."
    else:
        feedback = f"Not quite. Remove {', '.join(extra)}."
    return {
        "is_correct": is_correct,
        "feedback": feedback,
        "simplified_form": str(sorted(user_set)),
    }


def check_msq_input(user_input: str, accepted_answers: list[str]) -> dict:
    return check_msq_answer(list(_normalise_selection(user_input)), accepted_answers)


def check_answer(question, user_input: str, input_type: str, tolerance: float = 1e-4) -> dict:
    accepted = json.loads(question.accepted_answers_json)
    kind = (input_type or question.question_type or "numeric").lower()
    if kind in {"mcq", "multiple_choice"}:
        return check_mcq_answer(user_input, accepted[0])
    if kind in {"msq", "multiple_select", "multiple_select_questions"}:
        return check_msq_input(user_input, accepted)
    if kind in {"matrix", "vector"}:
        return check_matrix_answer(user_input, accepted, tolerance)
    return check_numeric_answer(user_input, accepted, tolerance)


def approximately_equal(a: float, b: float, tolerance: float = 1e-9) -> bool:
    return math.isclose(a, b, rel_tol=tolerance, abs_tol=tolerance)
