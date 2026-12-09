"""Hybrid Question Generator for Weekly Rollout (Python Parametric Exact Engine + Groq AI)."""
from __future__ import annotations

import json
import math
import random
import time
from fractions import Fraction
from typing import Any

import httpx

from config import GROQ_API_KEY, GROQ_MODEL, GROQ_URL


def _num_ans(val: Fraction | int | float, decimals: int = 4) -> list[str]:
    if isinstance(val, int):
        return [str(val)]
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return [str(val.numerator)]
        return list(
            dict.fromkeys(
                [f"{val.numerator}/{val.denominator}", f"{float(val):.{decimals}f}", f"{float(val):.2f}"]
            )
        )
    f = float(val)
    if abs(f - round(f)) < 1e-9:
        return [str(int(round(f)))]
    return list(dict.fromkeys([f"{f:.{decimals}f}", f"{f:.3f}", f"{f:.2f}"]))


def _norm_cdf(z: float) -> float:
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def _q(
    qid: str,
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
    is_pyq: bool = False,
) -> dict[str, Any]:
    return {
        "id": qid,
        "topic": topic,
        "question_type": qtype,
        "difficulty": difficulty,
        "source": source,
        "prompt": prompt,
        "options": options,
        "accepted_answers": answers,
        "hint_1_concept": hints[0],
        "hint_2_formula": hints[1],
        "hint_3_setup": hints[2],
        "solution_steps": steps,
        "trap_warning": trap,
        "geometric_intuition": intuition,
        "is_pyq": is_pyq,
    }


def _gen_maths2_one(rng: random.Random, week: int, idx: int, qid: str) -> dict[str, Any]:
    diff = "Basic" if idx % 3 == 0 else ("Intermediate" if idx % 3 == 1 else "PYQ-Level")
    src = f"Rollout Parametric · W{week}"

    if week == 1:
        mode = idx % 3
        if mode == 0:
            a, b, c, d = rng.sample([-4, -3, -2, -1, 1, 2, 3, 4, 5], 4)
            det = a * d - b * c
            return _q(
                qid, "2x2 Determinant", "numeric", diff, src,
                rf"Compute $\det\begin{{pmatrix}}{a}&{b}\\{c}&{d}\end{{pmatrix}}$.",
                [str(det)],
                ("Use $\\det(A) = ad - bc$.", f"Compute $({a})({d}) - ({b})({c})$.", f"Result is ${det}$."),
                [rf"$({a})({d}) - ({b})({c}) = {det}$."],
                "Watch double negative signs in $-bc$.",
                "Signed area of the parallelogram spanned by the columns.",
            )
        if mode == 1:
            u = [rng.randint(-4, 4) for _ in range(3)]
            v = [rng.randint(-4, 4) for _ in range(3)]
            dot = sum(x * y for x, y in zip(u, v))
            return _q(
                qid, "Dot Product in R^3", "numeric", diff, src,
                rf"Find the dot product $u \cdot v$ for $u = ({u[0]}, {u[1]}, {u[2]})$ and $v = ({v[0]}, {v[1]}, {v[2]})$.",
                [str(dot)],
                ("Multiply corresponding coordinates and sum.", f"Sum $u_1v_1 + u_2v_2 + u_3v_3$.", f"Result is ${dot}$."),
                [rf"$u\cdot v = {u[0]*v[0]} + ({u[1]*v[1]}) + ({u[2]*v[2]}) = {dot}$."],
                "Dot product returns a scalar, not a vector.",
                "Measures alignment scaled by lengths.",
            )
        p, q, r = rng.randint(1, 5), rng.randint(-4, 4), rng.randint(1, 5)
        k = rng.randint(2, 4)
        # upper triangular 3x3 det with parameter
        det = p * (q + k) * r
        return _q(
            qid, "Triangular Matrix Determinant", "numeric", diff, src,
            rf"Compute $\det\begin{{pmatrix}}{p}&{rng.randint(-3,3)}&{rng.randint(-3,3)}\\0&{q+k}&{rng.randint(-3,3)}\\0&0&{r}\end{{pmatrix}}$.",
            [str(det)],
            ("Determinant of an upper-triangular matrix is the product of diagonal entries.",
             f"Diagonal entries are ${p}, {q+k}, {r}$.",
             f"Product $= {det}$."),
            [rf"$\det = ({p})({q+k})({r}) = {det}$."],
            "Above-diagonal entries do not affect the determinant of a triangular matrix.",
            "Diagonal entries scale each coordinate axis independently.",
        )

    if week == 2:
        mode = idx % 2
        if mode == 0:
            # System kx + ay = b, ax + ky = c -> singular when k = a (positive)
            a = rng.randint(2, 7)
            return _q(
                qid, "Singular 2x2 Linear System", "numeric", diff, src,
                rf"Find the positive value of $k$ for which $kx + {a}y = 1$ and ${a}x + ky = 2$ has NO unique solution.",
                [str(a)],
                ("A square system has no unique solution iff $\\det(A) = 0$.",
                 f"$k^2 - {a}^2 = 0$.",
                 f"Positive root is $k = {a}$."),
                [rf"$k^2 - {a*a} = 0 \implies k = {a}$ (positive)."],
                "Check whether the question asks for positive $k$ or all $k$.",
                "Zero determinant makes the two lines parallel or coincident.",
            )
        x0, y0 = rng.randint(-3, 4), rng.randint(-3, 4)
        a1, b1 = rng.randint(1, 4), rng.randint(-3, 3)
        a2, b2 = rng.randint(-3, 3), rng.randint(1, 4)
        while a1 * b2 - a2 * b1 == 0:
            b2 += 1
        rhs1 = a1 * x0 + b1 * y0
        rhs2 = a2 * x0 + b2 * y0
        return _q(
            qid, "Solving 2x2 Linear System", "numeric", diff, src,
            rf"If $(x, y)$ solves ${a1}x + ({b1})y = {rhs1}$ and ${a2}x + ({b2})y = {rhs2}$, find $x + y$.",
            [str(x0 + y0)],
            ("Solve via elimination or Cramer's rule.", f"Find $x={x0}$ and $y={y0}$.", f"$x + y = {x0 + y0}$."),
            [rf"Unique solution $(x, y) = ({x0}, {y0}) \implies x+y = {x0+y0}$."],
            "Plug $(x, y)$ back into both equations to verify.",
            "Intersection point of two non-parallel lines.",
        )

    if week in (3, 4):
        n = rng.randint(4, 7)
        r = rng.randint(1, n - 1)
        return _q(
            qid, "Rank-Nullity Theorem", "numeric", diff, src,
            rf"Let $A$ be a $5 \times {n}$ matrix with $\operatorname{{rank}}(A) = {r}$. Find $\dim(\ker(A))$.",
            [str(n - r)],
            ("By Rank-Nullity, $\\operatorname{rank}(A) + \\operatorname{nullity}(A) = \\text{number of columns}$.",
             f"Here number of columns is ${n}$.",
             f"$\\text{{nullity}}(A) = {n} - {r} = {n - r}$."),
            [rf"$\dim(\ker A) = {n} - {r} = {n - r}$."],
            "Always use the number of COLUMNS ($n$), not the number of rows!",
            "Free variables in RREF equal $n - r$.",
        )

    if week in (5, 6, 7):
        if idx % 2 == 0:
            # Linear map T(x,y) = (ax + by, cx + dy) -> trace or det
            a, b, c, d = rng.randint(-4, 5), rng.randint(-4, 5), rng.randint(-4, 5), rng.randint(-4, 5)
            x, y = rng.randint(-3, 3), rng.randint(-3, 3)
            tx, ty = a * x + b * y, c * x + d * y
            return _q(
                qid, "Linear Transformation Evaluation", "numeric", diff, src,
                rf"Let $T(x,y) = ({a}x + ({b})y,\ {c}x + ({d})y)$. If $T({x}, {y}) = (p, q)$, find $p + q$.",
                [str(tx + ty)],
                ("Substitute $x, y$ directly into both components.", f"$p = {tx}, q = {ty}$.", f"$p + q = {tx + ty}$."),
                [rf"$T({x},{y}) = ({tx}, {ty}) \implies p+q = {tx+ty}$."],
                "Watch signs when substituting negative coordinates.",
                "Matrix-vector multiplication $A[x, y]^T$.",
            )
        # Eigenvalue / trace / det of 2x2 similar matrix
        l1, l2 = rng.randint(-4, 6), rng.randint(-4, 6)
        return _q(
            qid, "Trace & Determinant of Similar Matrices", "numeric", diff, src,
            rf"A $2\times 2$ matrix $A$ has eigenvalues $\lambda_1 = {l1}$ and $\lambda_2 = {l2}$, and $B = P^{{-1}} A^2 P$. Find $\operatorname{{tr}}(B)$.",
            [str(l1 * l1 + l2 * l2)],
            ("Eigenvalues of $A^2$ are $\\lambda_1^2, \\lambda_2^2$, and similarity preserves trace.",
             f"$\\operatorname{{tr}}(B) = \\operatorname{{tr}}(A^2) = ({l1})^2 + ({l2})^2$.",
             f"Result $= {l1*l1 + l2*l2}$."),
            [rf"$\operatorname{{tr}}(P^{{-1}}A^2 P) = {l1}^2 + {l2}^2 = {l1*l1+l2*l2}$."],
            "Square the eigenvalues before summing for $\\operatorname{tr}(A^2)$!",
            "Similarity preserves spectrum.",
        )

    if week == 8:
        n = rng.randint(4, 7)
        d = rng.randint(1, n - 1)
        return _q(
            qid, "Orthogonal Complement Dimension", "numeric", diff, src,
            rf"Let $W$ be a ${d}$-dimensional subspace of $\mathbb{{R}}^{n}$ with standard inner product. Find $\dim(W^\perp)$.",
            [str(n - d)],
            ("Use $\\dim(W) + \\dim(W^\\perp) = n$.", f"Subtract ${d}$ from ${n}$.", f"Result $= {n - d}$."),
            [rf"$\dim(W^\perp) = {n} - {d} = {n - d}$."],
            "Orthogonal complement dimension complements $\\dim(W)$ to ambient $n$.",
            "Every vector splits uniquely into $W$ and $W^\\perp$.",
        )

    if week in (9, 10):
        c1, c2 = rng.randint(1, 5), rng.randint(1, 5)
        x0, y0 = rng.randint(1, 3), rng.randint(1, 3)
        # f(x,y) = c1 x^2 y + c2 y^2 -> fx = 2 c1 x y, fy = c1 x^2 + 2 c2 y
        fx = 2 * c1 * x0 * y0
        fy = c1 * x0 * x0 + 2 * c2 * y0
        return _q(
            qid, "Partial Derivatives at a Point", "numeric", diff, src,
            rf"Let $f(x, y) = {c1}x^2 y + {c2}y^2$. Compute $f_x({x0}, {y0}) + f_y({x0}, {y0})$.",
            [str(fx + fy)],
            (f"Compute $f_x = {2*c1}xy$ and $f_y = {c1}x^2 + {2*c2}y$.",
             f"Evaluate at $({x0}, {y0})$: $f_x = {fx}, f_y = {fy}$.",
             f"Sum $= {fx + fy}$."),
            [rf"$f_x({x0},{y0})={fx},\ f_y({x0},{y0})={fy} \implies {fx+fy}$."],
            "Hold the other variable constant during partial differentiation.",
            "Coordinate-axis directional slopes.",
        )

    # Weeks 11-12: Gradient / Directional Derivative / Hessian
    a, b = rng.randint(2, 5), rng.randint(2, 5)
    det_h = 4 * a * b - 4
    return _q(
        qid, "Hessian Determinant", "numeric", diff, src,
        rf"Find the determinant of the Hessian matrix of $f(x, y) = {a}x^2 + 2xy + {b}y^2$ at $(0, 0)$.",
        [str(det_h)],
        (f"$f_{{xx}} = {2*a}$, $f_{{yy}} = {2*b}$, $f_{{xy}} = 2$.",
         "Use $\\det(H) = f_{xx}f_{yy} - f_{xy}^2$.",
         f"$({2*a})({2*b}) - 4 = {det_h}$."),
        [rf"$\det(H) = {4*a*b} - 4 = {det_h}$."],
        "Don't forget the factor of $2$ in $f_{xx} = 2a$ and $f_{yy} = 2b$.",
        "Positive Hessian det with $f_{xx}>0$ guarantees a strict local minimum.",
    )


def _gen_stats2_one(rng: random.Random, week: int, idx: int, qid: str) -> dict[str, Any]:
    diff = "Basic" if idx % 3 == 0 else ("Intermediate" if idx % 3 == 1 else "PYQ-Level")
    src = f"Rollout Parametric · W{week}"

    if week in (1, 2):
        l1, l2 = rng.randint(1, 4), rng.randint(1, 4)
        n_tot = rng.randint(3, 5)
        k = rng.randint(1, n_tot - 1)
        p = Fraction(l1, l1 + l2)
        ans = Fraction(math.comb(n_tot, k)) * (p ** k) * ((1 - p) ** (n_tot - k))
        return _q(
            qid, "Poisson Conditional Binomial", "numeric", diff, src,
            f"Let $X \\sim \\text{{Poisson}}({l1})$ and $Y \\sim \\text{{Poisson}}({l2})$ be independent. "
            f"Find $P(X = {k} \\mid X + Y = {n_tot})$.",
            _num_ans(ans),
            ("For independent Poissons, $X \\mid (X+Y=n) \\sim \\text{Bin}(n, \\lambda_1/(\\lambda_1+\\lambda_2))$.",
             f"Here $n={n_tot}, p={p}$.",
             f"Result $= {ans}$."),
            [f"$X \\mid (X+Y={n_tot}) \\sim \\text{{Bin}}({n_tot}, {p}) \\implies {ans}$."],
            "Poisson conditioning yields Binomial (not Hypergeometric).",
            "Each arrival independently belongs to stream 1 with probability $\\lambda_1/(\\lambda_1+\\lambda_2)$.",
        )

    if week == 3:
        vx = rng.randint(4, 12)
        vy = rng.randint(4, 12)
        cov = rng.randint(-3, 3)
        a = rng.choice([-2, -1, 2, 3])
        b = rng.choice([-2, 1, 2, 3])
        var = a * a * vx + b * b * vy + 2 * a * b * cov
        return _q(
            qid, "Variance of Linear Combination", "numeric", diff, src,
            f"Given $\\text{{Var}}(X) = {vx}$, $\\text{{Var}}(Y) = {vy}$, and $\\text{{Cov}}(X, Y) = {cov}$, "
            f"find $\\text{{Var}}({a}X + ({b})Y)$.",
            [str(var)],
            ("Use $\\text{Var}(aX+bY) = a^2\\text{Var}(X) + b^2\\text{Var}(Y) + 2ab\\text{Cov}(X,Y)$.",
             f"Substitute $a={a}, b={b}$.",
             f"Result $= {var}$."),
            [f"$({a})^2({vx}) + ({b})^2({vy}) + 2({a})({b})({cov}) = {var}$."],
            "Watch the sign of $2ab\\text{Cov}(X,Y)$!",
            "Quadratic scaling with cross-covariance term.",
        )

    if week == 4:
        lam = Fraction(rng.randint(1, 4), 2)
        s = rng.randint(1, 5)
        t = rng.randint(1, 4)
        ans = math.exp(-float(lam) * t)
        return _q(
            qid, "Exponential Memoryless Property", "numeric", diff, src,
            f"Let $X \\sim \\text{{Exp}}(\\lambda = {lam})$. Find $P(X > {s+t} \\mid X > {s})$ to 4 decimal places.",
            _num_ans(ans, 4),
            ("Exponential is memoryless: $P(X > s+t \\mid X > s) = P(X > t)$.",
             f"Here $t = {t}$.",
             f"$e^{{-({lam})({t})}} \\approx {ans:.4f}$."),
            [f"$P(X>{t}) = e^{{-{float(lam)*t}}} \\approx {ans:.4f}$."],
            "Conditioning cancels $e^{-\\lambda s}$.",
            "Memoryless survival resets at $s$.",
        )

    if week == 5:
        k = rng.randint(2, 6)
        ex = Fraction(k + 1, k + 2)
        ex2 = Fraction(k + 1, k + 3)
        var = ex2 - ex * ex
        return _q(
            qid, "Variance of Power-Law PDF", "numeric", diff, src,
            f"A continuous RV $X$ has PDF $f(x) = {k+1}x^{k}$ on $[0, 1]$. Find $\\text{{Var}}(X)$.",
            _num_ans(var),
            (f"$E[X] = {ex}$ and $E[X^2] = {ex2}$.",
             "Use $\\text{Var}(X) = E[X^2] - (E[X])^2$.",
             f"${ex2} - ({ex})^2 = {var}$."),
            [f"$\\text{{Var}}(X) = {var}$."],
            "Remember to square $E[X]$!",
            "Beta$(k+1, 1)$ variance.",
        )

    if week == 6:
        l1, l2 = rng.randint(1, 6), rng.randint(1, 6)
        ans = Fraction(l1, l1 + l2)
        return _q(
            qid, "Comparing Independent Exponentials", "numeric", diff, src,
            f"Let $X \\sim \\text{{Exp}}({l1})$ and $Y \\sim \\text{{Exp}}({l2})$ be independent. Find $P(X < Y)$.",
            _num_ans(ans),
            ("Use competing exponential rates: $P(X < Y) = \\lambda_1 / (\\lambda_1 + \\lambda_2)$.",
             f"${l1} / ({l1} + {l2})$.",
             f"Result $= {ans}$."),
            [f"$P(X<Y) = {ans}$."],
            "Higher rate means shorter expected waiting time, so larger $P(X < Y)$.",
            "Competing exponential clocks.",
        )

    if week == 7:
        n = rng.choice([4, 9, 16, 25])
        sig2 = rng.randint(2, 8) * n
        mu = rng.randint(10, 50)
        var_xbar = Fraction(sig2, n)
        return _q(
            qid, "Second Moment of Sample Mean", "numeric", diff, src,
            f"Let $X_1, \\dots, X_{{{n}}}$ be i.i.d. with $\\mu = {mu}$ and $\\sigma^2 = {sig2}$. Find $E[\\bar{{X}}^2]$.",
            _num_ans(var_xbar + mu * mu),
            ("$E[\\bar{X}^2] = \\text{Var}(\\bar{X}) + (E[\\bar{X}])^2$.",
             f"$\\text{{Var}}(\\bar{{X}}) = {sig2}/{n} = {var_xbar}$.",
             f"${var_xbar} + {mu}^2 = {var_xbar + mu*mu}$."),
            [f"$E[\\bar{{X}}^2] = {var_xbar + mu*mu}$."],
            "Divide $\\sigma^2$ by $n$ before adding $\\mu^2$.",
            "Variance plus squared mean.",
        )

    if week == 8:
        mu = rng.randint(-5, 10)
        c = rng.randint(2, 9)
        return _q(
            qid, "Normal MGF Variance", "numeric", diff, src,
            f"An RV $X$ has MGF $M_X(t) = \\exp({mu}t + {c}t^2)$. Find $\\text{{Var}}(X)$.",
            [str(2 * c)],
            ("Compare with $\\exp(\\mu t + \\frac{1}{2}\\sigma^2 t^2)$.",
             f"$\\frac{{1}}{{2}}\\sigma^2 = {c}$.",
             f"$\\sigma^2 = {2*c}$."),
            [f"$\\sigma^2 = 2({c}) = {2*c}$."],
            "Multiply the $t^2$ coefficient by $2$!",
            "Normal MGF exponent.",
        )

    if week == 9:
        var = rng.randint(2, 15)
        bias = rng.choice([-4, -3, -2, 2, 3, 4])
        mse = var + bias * bias
        return _q(
            qid, "Mean Squared Error", "numeric", diff, src,
            f"An estimator $\\hat{{\\theta}}$ has $\\text{{Var}}(\\hat{{\\theta}}) = {var}$ and $\\text{{Bias}}(\\hat{{\\theta}}) = {bias}$. Find $\\text{{MSE}}(\\hat{{\\theta}})$.",
            [str(mse)],
            ("$\\text{MSE} = \\text{Var} + \\text{Bias}^2$.", f"${var} + ({bias})^2$.", f"${mse}$."),
            [f"$\\text{{MSE}} = {var} + {bias*bias} = {mse}$."],
            "Always square the bias.",
            "Variance + squared bias.",
        )

    if week == 10:
        a, b = rng.randint(1, 5), rng.randint(1, 5)
        n = rng.randint(6, 15)
        k = rng.randint(1, n - 1)
        mean = Fraction(a + k, a + b + n)
        return _q(
            qid, "Beta-Binomial Posterior Mean", "numeric", diff, src,
            f"Prior $p \\sim \\text{{Beta}}({a}, {b})$. In $n={n}$ trials, $k={k}$ successes occur. Find $E[p \\mid X={k}]$.",
            _num_ans(mean),
            ("Posterior is $\\text{Beta}(\\alpha+k, \\beta+n-k)$.",
             f"Parameters: $\\alpha'={a+k}, \\beta'={b+n-k}$.",
             f"Mean $= {mean}$."),
            [f"$E[p\\mid X={k}] = {mean}$."],
            "Add successes to $\\alpha$ and failures to $\\beta$.",
            "Conjugate Beta update.",
        )

    # Weeks 11-12
    mu0 = rng.randint(20, 80)
    sig = rng.choice([4, 6, 8, 10, 12])
    n = rng.choice([16, 25, 36])
    se = sig / math.sqrt(n)
    z_step = rng.choice([-2, -1, 1, 2])
    xbar = mu0 + z_step * se
    return _q(
        qid, "Z-Test Statistic", "numeric", diff, src,
        f"Testing $H_0: \\mu = {mu0}$ with known $\\sigma = {sig}$, $n = {n}$, and $\\bar{{x}} = {xbar:.1f}$. Compute the $Z$-statistic.",
        _num_ans(z_step),
        ("$Z = \\frac{\\bar{x} - \\mu_0}{\\sigma/\\sqrt{n}}$.",
         f"$\\text{{SE}} = {sig}/\\sqrt{{{n}}} = {se:.1f}$.",
         f"$Z = {z_step}$."),
        [f"$Z = ({xbar:.1f} - {mu0})/{se:.1f} = {z_step}$."],
        "Divide $\\sigma$ by $\\sqrt{n}$.",
        "Standardized sample mean.",
    )


def _generate_groq_conceptual(
    course_id: str,
    week_number: int,
    week_title: str,
    batch_number: int,
    count: int,
) -> list[dict[str, Any]]:
    """Call Groq AI to generate fresh conceptual/tricky MCQ & MSQ questions in structured JSON."""
    if not GROQ_API_KEY or count <= 0:
        return []

    course_name = "Mathematics II (Linear Algebra & Multivariable Calculus)" if course_id == "maths2" else "Statistics II (Probability & Inference)"
    prompt = (
        f"Generate exactly {count} brand-new, exam-level IIT Madras Foundation Term 2 {course_name} questions "
        f"for Week {week_number}: '{week_title}' (Rollout Batch {batch_number}).\n"
        f"Mix 'mcq' (single letter answer) and 'msq' (2 or 3 letter answers) with tricky wording, factual/theory traps, and PYQ-style reasoning.\n"
        f"Return ONLY a valid JSON array (no markdown fences) where each object has:\n"
        f'- "topic": short topic string\n'
        f'- "question_type": "mcq" or "msq"\n'
        f'- "difficulty": "Basic" | "Intermediate" | "PYQ-Level"\n'
        f'- "prompt": clear question using $...$ for LaTeX\n'
        f'- "options": array of 4 strings (e.g. ["Option A text", "Option B text", "Option C text", "Option D text"])\n'
        f'- "accepted_answers": array of uppercase letters e.g. ["B"] for mcq or ["A","C"] for msq\n'
        f'- "hints": array of 3 progressive hint strings\n'
        f'- "steps": array of 1-3 solution step strings\n'
        f'- "trap_warning": 1 sentence exam trap\n'
        f'- "geometric_intuition": 1 sentence intuition\n'
    )
    try:
        resp = httpx.post(
            GROQ_URL,
            headers={"Authorization": f"Bearer {GROQ_API_KEY}", "Content-Type": "application/json"},
            json={
                "model": GROQ_MODEL,
                "messages": [
                    {"role": "system", "content": "You output strictly valid JSON arrays of exam questions. No markdown."},
                    {"role": "user", "content": prompt},
                ],
                "temperature": 0.7,
                "max_tokens": 3500,
            },
            timeout=35.0,
        )
        resp.raise_for_status()
        raw = resp.json()["choices"][0]["message"]["content"].strip()
        if raw.startswith("```"):
            raw = raw.split("\n", 1)[-1]
            if raw.endswith("```"):
                raw = raw[:-3].strip()
        items = json.loads(raw)
        if not isinstance(items, list):
            return []
    except Exception:
        return []

    valid: list[dict[str, Any]] = []
    prefix = "m2" if course_id == "maths2" else "s2"
    for item in items:
        if not isinstance(item, dict):
            continue
        qtype = str(item.get("question_type", "")).lower().strip()
        if qtype not in ("mcq", "msq"):
            continue
        options = item.get("options")
        if not isinstance(options, list) or len(options) != 4:
            continue
        ans = item.get("accepted_answers")
        if not isinstance(ans, list) or not ans:
            continue
        clean_ans = sorted({str(a).strip().upper()[:1] for a in ans if str(a).strip().upper()[:1] in ("A", "B", "C", "D")})
        if qtype == "mcq" and len(clean_ans) != 1:
            continue
        if qtype == "msq" and len(clean_ans) < 1:
            continue
        hints = item.get("hints") or []
        if not isinstance(hints, list) or len(hints) < 3:
            hints = (list(hints) + ["Recall the core definition.", "Check edge cases and counterexamples.", "Eliminate false options."])[:3]
        steps = item.get("steps") or ["Verify each option against the theorem."]
        if not isinstance(steps, list):
            steps = [str(steps)]
        qid = f"{prefix}-w{week_number:02d}-b{batch_number}-q{len(valid)+1:03d}"
        valid.append(
            _q(
                qid=qid,
                topic=str(item.get("topic") or week_title)[:80],
                qtype=qtype,
                difficulty=str(item.get("difficulty") or "Intermediate"),
                source=f"Groq AI Rollout · B{batch_number}",
                prompt=str(item.get("prompt") or "").strip(),
                answers=clean_ans,
                hints=(str(hints[0]), str(hints[1]), str(hints[2])),
                steps=[str(s) for s in steps],
                trap=str(item.get("trap_warning") or "Read every quantifier carefully."),
                intuition=str(item.get("geometric_intuition") or "Connect definitions to concrete examples."),
                options=[str(o) for o in options],
                is_pyq=(str(item.get("difficulty")) == "PYQ-Level"),
            )
        )
        if len(valid) >= count:
            break
    return valid


def generate_week_rollout(
    course_id: str,
    week_number: int,
    week_title: str,
    batch_number: int,
    total_count: int = 50,
    ai_target: int = 15,
) -> tuple[list[dict[str, Any]], int]:
    """Generate `total_count` brand-new questions using Hybrid (Groq AI + Python Parametric)."""
    rng = random.Random(f"{course_id}-w{week_number}-b{batch_number}-{time.time_ns()}")
    prefix = "m2" if course_id == "maths2" else "s2"

    ai_questions = _generate_groq_conceptual(course_id, week_number, week_title, batch_number, count=ai_target)
    ai_count = len(ai_questions)

    needed_param = total_count - ai_count
    param_questions: list[dict[str, Any]] = []
    for i in range(needed_param):
        q_idx = ai_count + i + 1
        qid = f"{prefix}-w{week_number:02d}-b{batch_number}-q{q_idx:03d}"
        if course_id == "maths2":
            param_questions.append(_gen_maths2_one(rng, week_number, i, qid))
        else:
            param_questions.append(_gen_stats2_one(rng, week_number, i, qid))

    combined = ai_questions + param_questions
    rng.shuffle(combined)
    # Re-index sequentially q001..q050 for clean ordering
    for idx, q in enumerate(combined, start=1):
        q["id"] = f"{prefix}-w{week_number:02d}-b{batch_number}-q{idx:03d}"
    return combined, ai_count
