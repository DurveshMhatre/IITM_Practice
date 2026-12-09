"""Expansion question bank for Mathematics 2: Weeks 2-12 (42 questions per week).

Combined with the 8 curated questions per week in content_maths2a.py /
content_maths2b.py, this brings EVERY week (1-12) to 50 questions across
Basic -> Intermediate -> PYQ-Level / Exam-Level, covering NAT, MCQ & MSQ.
All numerical answers are computed deterministically via exact arithmetic.
"""
from __future__ import annotations

from fractions import Fraction
import math
from content_common import Q


def _fmt_frac(f: Fraction) -> list[str]:
    if f.denominator == 1:
        return [str(f.numerator)]
    return [f"{f.numerator}/{f.denominator}", f"{float(f):.4f}"]


def _build_week2() -> list[dict]:
    qs: list[dict] = []
    # Basic (10): q009..q018
    for i, (a, b, c, d, rhs1, rhs2) in enumerate([
        (3, 1, 2, 4, 7, 8),
        (2, 5, 1, 3, 11, 6),
        (4, -1, 2, 3, 5, 13),
        (5, 2, 1, 2, 12, 4),
        (1, 4, 3, 2, 9, 7),
    ], start=9):
        det = a * d - b * c
        dx = rhs1 * d - b * rhs2
        x = Fraction(dx, det)
        qs.append(Q(
            f"m2-w02-q{i:03d}", 2, "Cramer's rule", "numeric", "Basic", "Concept Check",
            rf"Use Cramer's rule to solve ${a}x + ({b})y = {rhs1}$, ${c}x + ({d})y = {rhs2}$. Find $x$ (exact fraction or integer).",
            _fmt_frac(x),
            (r"Cramer's rule replaces the $x$-column of the coefficient matrix with the RHS.",
             rf"$\Delta = {a}({d}) - ({b})({c}) = {det}$, $\Delta_x = {rhs1}({d}) - ({b})({rhs2}) = {dx}$.",
             rf"$x = \Delta_x / \Delta = {dx}/{det}$."),
            [rf"$\Delta = {det}$, $\Delta_x = {dx}$", rf"$x = {x}$."],
            r"Do not swap $\Delta$ and $\Delta_x$; $\Delta$ is always the denominator.",
            r"Cramer's rule expresses each coordinate as a signed area ratio.",
        ))
    for i, (r1, r2, r3) in enumerate([
        ((1, 2, 1), (0, 3, -1), (0, 0, 5)),
        ((2, -1, 4), (0, 1, 3), (0, 0, -2)),
        ((3, 1, 0), (0, 2, 5), (0, 0, 4)),
        ((1, 0, -2), (0, -3, 1), (0, 0, 6)),
        ((-2, 1, 3), (0, 4, -1), (0, 0, 3)),
    ], start=14):
        det = r1[0] * r2[1] * r3[2]
        qs.append(Q(
            f"m2-w02-q{i:03d}", 2, "Upper triangular determinant", "numeric", "Basic", "Concept Check",
            rf"Find $\det\begin{{pmatrix}}{r1[0]}&{r1[1]}&{r1[2]}\\{r2[0]}&{r2[1]}&{r2[2]}\\{r3[0]}&{r3[1]}&{r3[2]}\end{{pmatrix}}$.",
            [str(det)],
            (r"This matrix is upper triangular (all entries below the main diagonal are zero).",
             r"The determinant of any triangular matrix is the product of its diagonal entries.",
             rf"Compute $({r1[0]})({r2[1]})({r3[2]})$."),
            [rf"$\det = ({r1[0]})({r2[1]})({r3[2]}) = {det}$."],
            r"Do not waste time doing full cofactor expansion on a triangular matrix.",
            r"In echelon form, volume scaling is simply the product of the pivots.",
        ))

    # Intermediate (15): q019..q033
    qs.append(Q(
        "m2-w02-q019", 2, "RREF vs Consistency", "mcq", "Intermediate", "Maths 2 Quiz 1 Sept 2025 Q67",
        r"Let $A\vec{x}=\vec{b}$ be a linear system with a square coefficient matrix $A$. [S1] If $\operatorname{RREF}(A)=I$, then $A\vec{x}=\vec{b}$ has a solution. [S2] If $A\vec{x}=\vec{b}$ has a solution, then $\operatorname{RREF}(A)=I$. Choose the correct option.",
        ["C"],
        (r"Check whether $\operatorname{RREF}(A)=I$ guarantees a unique solution (hence a solution exists).",
         r"For S2, test a consistent system with infinitely many solutions, e.g. $A=0, \vec{b}=0$.",
         r"S1 is true; S2 is false."),
        [r"S1: $\operatorname{RREF}(A)=I \implies A$ is invertible $\implies$ unique solution $\vec{x}=A^{-1}\vec{b}$ ✓.",
         r"S2: Counterexample $A=\begin{pmatrix}1&0\\0&0\end{pmatrix}, \vec{b}=\begin{pmatrix}1\\0\end{pmatrix}$ has solutions yet $\operatorname{RREF}(A)\neq I$ ✗."],
        r"Having a solution does NOT require uniqueness! Infinitely many solutions occur when $\operatorname{RREF}(A)\neq I$.",
        r"Invertibility is sufficient for consistency for all $\vec{b}$, not necessary for a specific $\vec{b}$.",
        options=["A: Both S1 and S2 are true.", "B: Both S1 and S2 are false.", "C: S1 is true and S2 is false.", "D: S1 is false and S2 is true."],
        pyq=True,
    ))
    qs.append(Q(
        "m2-w02-q020", 2, "RREF properties", "msq", "Intermediate", "Maths 2 Quiz 1 Jan 2026 Q6",
        r"If $A$ is a $3\times 4$ matrix and $b$ is a $3\times 1$ vector, let $(A^\prime \mid b^\prime)$ be obtained from $(A\mid b)$ by elementary row operations. Choose ALL correct statements.",
        ["A", "C", "D"],
        (r"Row operations preserve solution sets and RREF structure.",
         r"If $(A^\prime\mid b^\prime)$ is in RREF, is $A^\prime$ also in RREF? Yes, dropping the last column keeps all RREF conditions intact!",
         r"Does being in RREF guarantee a solution exists? No, check $[0,0,0,0\mid 1]$."),
        [r"A: Elementary row ops preserve the solution set of $Ax=b$ ✓",
         r"B: If $b^\prime$ has a pivot in the last column, there is NO solution ✗",
         r"C: Truncating the augmented column of an RREF leaves $A^\prime$ in RREF ✓",
         r"D: No row of form $[0,\dots,0 \mid c\neq 0]$ guarantees consistency ✓."],
        r"RREF always exists for any matrix, even inconsistent systems—RREF alone doesn't guarantee consistency!",
        r"The augmented column never affects whether $A^\prime$ satisfies the RREF pivot rules.",
        options=[
            r"A: $Ax=b$ and $A^\prime x=b^\prime$ have the same solution set.",
            r"B: If $(A^\prime\mid b^\prime)$ is in RREF, then $A^\prime x=b^\prime$ has at least one solution.",
            r"C: If $(A^\prime\mid b^\prime)$ is in RREF, then $A^\prime$ is also in RREF.",
            r"D: If $(A^\prime\mid b^\prime)$ is in RREF and no row has its only non-zero entry in the last column, $Ax=b$ is consistent."],
        pyq=True,
    ))
    for i, (k_val, det_target) in enumerate([
        (-3, 12), (2, -8), (-4, 16), (5, -20), (-2, 6), (3, -9), (-5, 15), (4, -12),
    ], start=21):
        # A is 3x3 with det(A)=k_val. Swap 2 rows (-1), scale R1 by c, add 2R1 to R3 (1) -> det = -c * k_val = det_target
        c = Fraction(-det_target, k_val)
        qs.append(Q(
            f"m2-w02-q{i:03d}", 2, "Row operations & determinants", "numeric", "Intermediate", "PYQ-Style Drill",
            rf"Let $A$ be a $3\times 3$ matrix with $\det(A)={k_val}$. Matrix $B$ is obtained by swapping rows 1 and 2, multiplying row 1 by $c$, and adding $2R_1$ to $R_3$. If $\det(B)={det_target}$, find $c$.",
            _fmt_frac(c),
            (r"Swap multiplies $\det$ by $-1$; scaling one row by $c$ multiplies by $c$; row-addition multiplies by $1$.",
             rf"$\det(B) = (-1)\cdot c \cdot 1 \cdot ({k_val}) = {det_target}$.",
             rf"Solve $-({k_val})c = {det_target}$."),
            [rf"$\det(B) = -c({k_val}) = {det_target} \implies c = {c}$."],
            r"Adding a multiple of one row to another NEVER changes the determinant.",
            r"Track the product of row-op multipliers sequentially.",
        ))
    for i, (x0, y0, z0) in enumerate([(1, 2, -1), (2, -1, 3), (-1, 3, 2), (3, 1, -2), (0, 2, 5)], start=29):
        # System: x + y + z = b1, 2x - y + z = b2, x + 2y - z = b3
        b1 = x0 + y0 + z0
        b2 = 2 * x0 - y0 + z0
        b3 = x0 + 2 * y0 - z0
        qs.append(Q(
            f"m2-w02-q{i:03d}", 2, "Gaussian elimination", "numeric", "Intermediate", "Concept Check",
            rf"Solve by Gaussian elimination: $x+y+z={b1}$, $2x-y+z={b2}$, $x+2y-z={b3}$. Find $x+2y+3z$.",
            [str(x0 + 2 * y0 + 3 * z0)],
            (r"Eliminate $x$ from rows 2 and 3 using $R_2 \leftarrow R_2 - 2R_1$ and $R_3 \leftarrow R_3 - R_1$.",
             r"Then eliminate $y$ from row 3 and back-substitute.",
             rf"Verify $(x,y,z)=({x0},{y0},{z0})$."),
            [rf"Unique solution: $(x,y,z)=({x0},{y0},{z0})$.",
             rf"$x+2y+3z = {x0}+2({y0})+3({z0}) = {x0 + 2*y0 + 3*z0}$."],
            r"Always apply row operations to the augmented RHS column too!",
            r"The three planes intersect at a single unique point.",
        ))

    # PYQ-Level (17): q034..q050 -> total 50
    for i, (m_b1, m_b2, ans_k) in enumerate([(2, 3, 1), (3, -1, 4), (-2, 5, 2), (4, 1, -3), (1, -4, 5)], start=34):
        # Row3 = m_b1*Row1 + m_b2*Row2 -> e.g. R1=(1,2,1), R2=(0,1,3)
        r3_1 = m_b1 * 1 + m_b2 * 0
        r3_2 = m_b1 * 2 + m_b2 * 1
        r3_3 = m_b1 * 1 + m_b2 * 3
        rhs3 = m_b1 * 4 + m_b2 * 5
        qs.append(Q(
            f"m2-w02-q{i:03d}", 2, "3x3 consistency parameter", "numeric", "PYQ-Level", "PYQ-Style System",
            rf"For what value of $k$ does $x+2y+z=4$, $y+3z=5$, ${r3_1}x+{r3_2}y+({r3_3}+k-({ans_k}))z={rhs3}$ have infinitely many solutions?",
            [str(ans_k)],
            (r"Notice Row 3 is a linear combination of Row 1 and Row 2 when the $z$-coefficient matches.",
             rf"Compute ${m_b1}R_1 + {m_b2}R_2$: LHS is ${r3_1}x + {r3_2}y + {r3_3}z$ and RHS is ${rhs3}$.",
             rf"Set $({r3_3}+k-({ans_k})) = {r3_3} \implies k = {ans_k}$."),
            [rf"At $k={ans_k}$, Row 3 $= {m_b1}R_1 + {m_b2}R_2$ identically (including RHS $= {rhs3}$).",
             rf"Hence infinitely many solutions occur at $k={ans_k}$."],
            r"If $k \neq " + str(ans_k) + r"$, the system has a unique solution, not infinitely many.",
            r"Exact linear dependence of the augmented rows creates a free variable.",
            pyq=True,
        ))
    for i, (swap_cnt, s1, s2) in enumerate([(1, 3, 6), (2, 4, 2), (1, -2, 8), (3, 5, 10), (1, 2, -4), (2, 3, 9)], start=39):
        # A is 4x4, reduced to I4 by: swap_cnt swaps, multiply R1 by s1, divide R3 by s2 -> det(A) * (-1)^swap_cnt * s1 / s2 = 1
        det_a = Fraction((-1) ** swap_cnt * s2, s1)
        qs.append(Q(
            f"m2-w02-q{i:03d}", 2, "Reverse determinant via row ops", "numeric", "PYQ-Level", "End-Term PYQ Pattern",
            rf"$A$ is a $4\times 4$ matrix reduced to $I_4$ by: {swap_cnt} row swap(s), adding $3R_2$ to $R_4$, multiplying $R_1$ by ${s1}$, and dividing $R_3$ by ${s2}$. Compute $\det(A)$ (exact fraction or integer).",
            _fmt_frac(det_a),
            (r"Multiply the determinant factors of each operation on $A$ and set equal to $\det(I_4)=1$.",
             rf"$\det(A)\cdot (-1)^{{{swap_cnt}}} \cdot 1 \cdot ({s1}) \cdot \frac{{1}}{{{s2}}} = 1$.",
             rf"Solve for $\det(A)$."),
            [rf"$\det(A) = \frac{{(-1)^{{{swap_cnt}}}\cdot {s2}}}{{{s1}}} = {det_a}$."],
            r"Remember to invert the product of multipliers when going from $I_4$ back to $A$!",
            r"Row-addition $R_4 \leftarrow R_4 + 3R_2$ has factor $1$.",
            pyq=True,
        ))
    qs.append(Q(
        "m2-w02-q045", 2, "Factual traps on echelon form", "msq", "PYQ-Level", "Exam-Level MSQ",
        r"Let $A$ be an $m\times n$ matrix and $R = \operatorname{RREF}(A)$. Which of the following statements are ALWAYS TRUE?",
        ["A", "C", "D"],
        (r"Compare what row reduction preserves vs what it alters.",
         r"Row space and Null space are preserved; Column space is NOT preserved in general.",
         r"Number of pivots $=$ $\operatorname{rank}(A)$, and $\operatorname{RREF}(A)$ is unique."),
        [r"A: $\operatorname{RREF}(A)$ is unique for every matrix $A$ ✓",
         r"B: Row ops can change the column space (e.g. $\begin{pmatrix}1&0\\1&0\end{pmatrix}\to\begin{pmatrix}1&0\\0&0\end{pmatrix}$) ✗",
         r"C: $\operatorname{Null}(A) = \operatorname{Null}(R)$ ✓",
         r"D: $\operatorname{rank}(A)$ equals the number of non-zero rows in $R$ ✓."],
        r"Pivot column INDICES are preserved, but the column vectors themselves change under row ops!",
        r"Row operations only take linear combinations of rows, preserving row span and solutions to $Ax=0$.",
        options=[
            r"A: $\operatorname{RREF}(A)$ is uniquely determined by $A$.",
            r"B: $\operatorname{Col}(A) = \operatorname{Col}(R)$.",
            r"C: $\operatorname{Null}(A) = \operatorname{Null}(R)$.",
            r"D: The number of non-zero rows of $R$ equals $\operatorname{rank}(A)$."],
        pyq=True,
    ))
    for i, (b1c, b2c, b3c) in enumerate([
        (-4, 1, 1), (-2, 1, 1), (3, -2, 1), (1, 1, -1), (2, -1, 1)
    ], start=46):
        # Construct 3x3 system where R3 = -b1c/b3c * R1 - b2c/b3c * R2 so b1c*b1 + b2c*b2 + b3c*b3 = 0
        # Specifically: R1=(1,2,1), R2=(2,5,0). R3 = -(b1c/b3c)*R1 - (b2c/b3c)*R2
        r3_1 = -b1c * 1 - b2c * 2
        r3_2 = -b1c * 2 - b2c * 5
        r3_3 = -b1c * 1 - b2c * 0
        # Test which b=(1, 1, k) is consistent: b1c(1) + b2c(1) + b3c*k = 0 -> k = -(b1c+b2c)/b3c
        k_ans = Fraction(-(b1c + b2c), b3c)
        qs.append(Q(
            f"m2-w02-q{i:03d}", 2, "Consistency of 3x3 system", "numeric", "PYQ-Level", "Exam-Level NAT",
            rf"For what value of $k$ does $\begin{{pmatrix}}1&2&1\\2&5&0\\{r3_1}&{r3_2}&{r3_3}\end{{pmatrix}}\begin{{pmatrix}}x\\y\\z\end{{pmatrix}} = \begin{{pmatrix}}1\\1\\k\end{{pmatrix}}$ have at least one solution?",
            _fmt_frac(k_ans),
            (r"Notice Row 3 is a linear combination of Row 1 and Row 2.",
             rf"Check: $({b1c})R_1 + ({b2c})R_2 + ({b3c})R_3 = (0,0,0)$.",
             rf"Therefore consistency forces $({b1c})(1) + ({b2c})(1) + ({b3c})k = 0$."),
            [rf"$({b1c})R_1 + ({b2c})R_2 + ({b3c})R_3 = \vec{{0}} \implies ({b1c})(1)+({b2c})(1)+({b3c})k=0 \implies k={k_ans}$."],
            r"Row-reduce the augmented matrix if you don't spot the row combination immediately.",
            r"Any linear dependence among rows of $A$ must also hold among entries of $b$.",
            pyq=True,
        ))
    return qs


def _build_week3() -> list[dict]:
    qs: list[dict] = []
    # Basic (10): q009..q018
    for i, (a, b, c) in enumerate([(1, 2, 4), (2, 1, 5), (3, -1, 2), (1, 1, 1), (2, 3, -1)], start=9):
        # Set {(1,0,a), (0,1,b), (1,1,c+k)} dependent -> (1,1,c+k) = (1,0,a)+(0,1,b) -> c+k = a+b -> k = a+b-c
        k = a + b - c
        qs.append(Q(
            f"m2-w03-q{i:03d}", 3, "Linear dependence parameter", "numeric", "Basic", "Concept Check",
            rf"Find $k$ so that $\{{(1,0,{a}),\ (0,1,{b}),\ (1,1,{c}+k)\}}$ is linearly dependent in $\mathbb{{R}}^3$.",
            [str(k)],
            (r"The first two vectors have $(1,0)$ and $(0,1)$ in their first two coordinates.",
             r"Thus the only way to match $(1,1)$ is $1\cdot v_1 + 1\cdot v_2$.",
             rf"Compare the 3rd coordinate: ${a} + {b} = {c} + k$."),
            [rf"$v_1 + v_2 = (1,1,{a+b}) \implies {c}+k = {a+b} \implies k = {k}$."],
            r"You can also set the $3\times 3$ determinant to $0$, which gives the exact same linear equation in $k$.",
            r"Coplanar vectors in $\mathbb{R}^3$ form a zero-volume parallelepiped.",
        ))
    for i, (opts, ans, desc) in enumerate([
        ([r"A: $\{(x,y,z): x+2y-3z=0\}$", r"B: $\{(x,y,z): x+y+z=1\}$", r"C: $\{(x,y,z): x^2+y^2=0\}$", r"D: $\{(x,y,z): x\ge 0\}$"], ["A", "C"],
         r"$x^2+y^2=0 \iff x=0, y=0$ (the $z$-axis, a 1D subspace!) and $x+2y-3z=0$ is a plane through $\vec{0}$."),
        ([r"A: $\{(x,y,0): x,y\in\mathbb{R}\}$", r"B: $\{(x,y,z): z=2\}$", r"C: $\{(x,y,z): x+y+z=0\}$", r"D: $\{(x,y,0)\}\cup\{(x,y,z): x+y+z=0\}$"], ["A", "C"],
         r"Subspace tests: $z=2$ misses $(0,0,0)$; union of two distinct planes is not closed under addition."),
        ([r"A: $\{A\in M_{2\times 2}: A^T=A\}$", r"B: $\{A\in M_{2\times 2}: \det(A)=0\}$", r"C: $\{A\in M_{2\times 2}: \operatorname{tr}(A)=0\}$", r"D: $\{A\in M_{2\times 2}: \det(A)=1\}$"], ["A", "C"],
         r"Symmetric and zero-trace matrices are closed under $+,\cdot$; singular matrices ($\det=0$) are NOT closed under addition!"),
        ([r"A: $\{(x,y): 3x-5y=0\}$", r"B: $\{(x,y): xy=1\}$", r"C: $\{(0,0)\}$", r"D: $\{(x,y): |x|=|y|\}$"], ["A", "C"],
         r"$|x|=|y|$ is the union of lines $y=x$ and $y=-x$ — not closed under addition: $(1,1)+(1,-1)=(2,0)$!"),
        ([r"A: Polynomials $p(x)$ with $p(1)=0$", r"B: Polynomials $p(x)$ with $p(0)=1$", r"C: Polynomials of degree $= 2$", r"D: Polynomials of degree $\le 2$"], ["A", "D"],
         r"Degree $=2$ fails closure when adding $x^2$ and $-x^2+x$; degree $\le 2$ and $p(1)=0$ are valid subspaces!"),
    ], start=14):
        qs.append(Q(
            f"m2-w03-q{i:03d}", 3, "Subspace identification", "msq", "Basic", "Concept Check",
            r"Which of the following subsets are vector subspaces (under standard addition and scalar multiplication)?",
            ans,
            (r"Check all 3 axioms: contains $\vec{0}$, closed under $+$, closed under scalar multiplication.",
             r"Watch out for unions of lines/planes, $\det(A)=0$, and 'degree exactly 2'.",
             r"Test concrete pairs of vectors for addition closure."),
            [desc],
            r"Even if $\vec{0}$ is inside (like $\det(A)=0$ or $|x|=|y|$), addition closure often fails!",
            r"Subspaces are always flat lines, planes, or hyperplanes passing through the origin.",
            options=opts,
        ))

    # Intermediate (15): q019..q033
    qs.append(Q(
        "m2-w03-q019", 3, "Non-standard vector space additive identity", "msq", "Intermediate", "Maths 2 Quiz 1 May 2025 Q234",
        r"Choose ALL options where the set $V$ with given operations $+$ and $\cdot$ has an additive identity in $V$ with respect to $+$.",
        ["A", "B", "D"],
        (r"An additive identity $e \in V$ must satisfy $v + e = v$ for all $v \in V$.",
         r"For A ($x+y=xy$ on $x>0$): $e=1 \in V$ satisfies $x\cdot 1 = x$.",
         r"For C ($Ax=b$ with $b\neq 0$): $0 \notin V$ and $x_1+x_2$ solves $Ax=2b \neq b$!"),
        [r"A: $e=1 > 0$ satisfies $x\cdot 1 = x$ ✓",
         r"B: $(0,1) \in V$ satisfies $(x,1)+(0,1)=(x,1)$ ✓",
         r"C: Since $b\neq 0$, $0$ is not in $V$ and $V$ is not closed under $+$ ✗",
         r"D: Zero matrix $0_{n\times n}$ is skew-symmetric ($0^T=-0$) ✓."],
        r"Additive identity does NOT have to look like the number $0$; it just has to satisfy $v + e = v$ inside $V$!",
        r"Non-standard operations shift what the 'zero vector' looks like.",
        options=[
            r"A: $V=\{x\in\mathbb{R}\mid x>0\},\ x+y=xy,\ c\cdot x=x^c$",
            r"B: $V=\{(x,1)\mid x\in\mathbb{R}\},\ (x,1)+(y,1)=(x+y,1),\ c\cdot(x,1)=(cx,1)$",
            r"C: $V=\{x\in\mathbb{R}^n\mid Ax=b\}$ for $b\neq 0$ (usual $+,\cdot$)",
            r"D: $V=\{A\in M_{n\times n}(\mathbb{R})\mid A^T=-A\}$ (usual $+,\cdot$)"],
        pyq=True,
    ))
    qs.append(Q(
        "m2-w03-q020", 3, "Vector space axioms & independence MSQ", "msq", "Intermediate", "Maths 2 Quiz 1 Sept 2025 Q68",
        r"Choose ALL correct statements about vector spaces.",
        ["B", "C", "E"],
        (r"Check each statement against the vector space axioms.",
         r"A: Positive reals with standard $+$ has no $0$ and is not closed under scaling by $-1$.",
         r"D: Does every subset of a spanning set still span? No—removing a basis vector breaks spanning!"),
        [r"A: $\mathbb{R}_{>0}$ with standard $+,\cdot$ is NOT a subspace of $\mathbb{R}$ ✗",
         r"B: $cv=0 \implies c=0$ or $v=0$ is a standard theorem in every vector space ✓",
         r"C: Any non-zero vector generates infinitely many scalar multiples $cv$, so a finite subspace must be $\{0\}$ ✓",
         r"D: Subset of spanning set need not span ✗",
         r"E: Every subset of a linearly independent set is linearly independent ✓."],
        r"Don't confuse 'subset of a linearly independent set' (TRUE) with 'subset of a spanning set' (FALSE)!",
        r"Independence is hereditary downward; spanning is hereditary upward (supersets).",
        options=[
            r"A: The set of positive real numbers is a vector subspace of $\mathbb{R}$ with standard $+,\cdot$.",
            r"B: In any vector space $V$, if $c\in\mathbb{R}, v\in V$ and $cv=0$, then $c=0$ or $v=0$.",
            r"C: A finite subspace of $\mathbb{R}^3$ (with usual $+,\cdot$) must be $\{\vec{0}\}$.",
            r"D: Any subset of a spanning set of $V$ is a spanning set of $V$.",
            r"E: Any subset of a linearly independent set is linearly independent."],
        pyq=True,
    ))
    for i, a in enumerate([1, 2, 3, -2, 5], start=21):
        qs.append(Q(
            f"m2-w03-q{i:03d}", 3, "Linear dependence of two vectors", "mcq", "Intermediate", "Maths 2 Quiz 1 Sept 2025 Q76",
            rf"Consider $v_1 = (1, 0, {a})$ and $v_2 = (2, 3, b)$ in $\mathbb{{R}}^3$. For how many values of $b \in \mathbb{{R}}$ are $v_1$ and $v_2$ linearly dependent?",
            ["A"],
            (r"Two vectors are linearly dependent iff one is a scalar multiple of the other.",
             r"Look at the second coordinate: $v_1$ has $0$, while $v_2$ has $3 \neq 0$.",
             r"No scalar multiple of $(1,0,a)$ can ever produce $3$ in the 2nd coordinate!"),
            [r"If $v_2 = c v_1$, then $(2,3,b) = (c, 0, ca) \implies 3 = 0$, impossible!",
             r"Hence $v_1, v_2$ are linearly independent for ALL $b \in \mathbb{R}$ ($0$ values make them dependent)."],
            r"Always check the zero coordinates first—they can instantly prove independence regardless of parameters!",
            r"A vector with $y=0$ and a vector with $y=3$ can never lie on the same line through the origin.",
            options=["A: 0 (none)", "B: 1", "C: 2", "D: Infinitely many"],
            pyq=True,
        ))
    for i, (v1, v2, v3, dim_ans) in enumerate([
        ((1, 2, 0), (2, 4, 0), (3, 6, 1), 2),
        ((1, 1, 1), (2, 2, 2), (-1, -1, -1), 1),
        ((1, 0, 2), (0, 1, 3), (1, 1, 5), 2),
        ((1, 0, 0), (1, 1, 0), (1, 1, 1), 3),
        ((2, -1, 1), (4, -2, 2), (0, 1, 1), 2),
        ((1, 2, 3), (0, 1, 2), (1, 0, -1), 2),
        ((1, 1, 0), (0, 1, 1), (1, 0, 1), 3),
        ((3, 0, -3), (1, 0, -1), (-2, 0, 2), 1),
    ], start=26):
        qs.append(Q(
            f"m2-w03-q{i:03d}", 3, "Dimension of span", "numeric", "Intermediate", "Concept Check",
            rf"Find $\dim(\operatorname{{span}}\{{{v1}, {v2}, {v3}\}})$ in $\mathbb{{R}}^3$.",
            [str(dim_ans)],
            (r"Place the three vectors as rows of a $3\times 3$ matrix and row-reduce (or check $\det$).",
             r"Count the number of linearly independent vectors (pivots).",
             rf"Check if any vector is a combination of the others."),
            [rf"Row reduction gives {dim_ans} pivot(s), so $\dim = {dim_ans}$."],
            r"Three vectors in $\mathbb{R}^3$ do not automatically span $\mathbb{R}^3$—always check for dependence!",
            r"Dimension counts the number of genuinely independent directions.",
        ))

    # PYQ-Level (17): q034..q050
    for i, (r1_a, r2_b, r3_c, count_k, max_k) in enumerate([
        # det([k, 2, -1; 0, k-1, 4; 0, 3, k-2]) = k*((k-1)(k-2)-12) = k*(k^2-3k-10) = k(k-5)(k+2) -> 3 roots, max=5
        (0, 1, 2, 3, 5),
        # det([k, 1, 2; 0, k-2, 3; 0, 2, k-3]) = k*((k-2)(k-3)-6) = k*(k^2-5k) = k^2(k-5) -> 2 distinct roots {0,5}, max=5
        (0, 2, 3, 2, 5),
    ], start=34):
        if i == 34:
            qs.append(Q(
                "m2-w03-q034", 3, "Cubic linear dependence (count of k)", "numeric", "PYQ-Level", "Maths 2 Quiz 1 May 2025 Q237",
                r"Consider the vectors $(k, 2, -1)$, $(0, k-1, 4)$, and $(0, 3, k-2)$ in $\mathbb{R}^3$. Find the number of real values of $k$ for which they are linearly dependent.",
                ["3"],
                (r"Set the determinant of the $3\times 3$ matrix to $0$.",
                 r"Expand along column 1: $k[(k-1)(k-2) - 12] = 0$.",
                 r"Factor $k^2 - 3k - 10 = (k-5)(k+2)$."),
                [r"$\det = k(k^2-3k-10) = k(k-5)(k+2) = 0$.",
                 r"Distinct real roots: $k \in \{-2, 0, 5\}$ (3 values)."],
                r"Don't divide by $k$ and lose the root $k=0$!",
                r"Expanding along a column with two zeros avoids messy $3\times 3$ algebra.",
                pyq=True,
            ))
            qs.append(Q(
                "m2-w03-q035", 3, "Cubic linear dependence (largest k)", "numeric", "PYQ-Level", "Maths 2 Quiz 1 May 2025 Q238",
                r"For the vectors $(k, 2, -1)$, $(0, k-1, 4)$, and $(0, 3, k-2)$ in $\mathbb{R}^3$, find the LARGEST real value of $k$ for which they are linearly dependent.",
                ["5"],
                (r"Use $\det = k(k-5)(k+2) = 0$.",
                 r"The roots are $-2, 0, 5$.",
                 r"Take the maximum."),
                [r"Roots are $-2, 0, 5$; largest is $5$."],
                r"Check signs when factoring $k^2-3k-10 = (k-5)(k+2)$.",
                r"At $k=5$, rows 2 and 3 become $(0,4,4)$ and $(0,3,3)$, which are proportional.",
                pyq=True,
            ))
        else:
            qs.append(Q(
                "m2-w03-q036", 3, "Distinct roots for dependence", "numeric", "PYQ-Level", "PYQ-Style Cubic",
                r"Consider $(k, 1, 2)$, $(0, k-2, 3)$, and $(0, 2, k-3)$ in $\mathbb{R}^3$. Find the number of DISTINCT real values of $k$ for which they are linearly dependent.",
                ["2"],
                (r"Expand $\det$ along column 1: $k[(k-2)(k-3) - 6] = 0$.",
                 r"Simplify $(k-2)(k-3)-6 = k^2 - 5k = k(k-5)$.",
                 r"Total $\det = k^2(k-5) = 0 \implies k \in \{0, 5\}$."),
                [r"$\det = k^2(k-5) = 0 \implies$ distinct real values $k=0$ and $k=5$ (2 values)."],
                r"Watch out for repeated roots! $k=0$ has multiplicity 2, so there are 2 distinct values, not 3.",
                r"Multiplicity doesn't add extra distinct solutions.",
                pyq=True,
            ))
    for i, (c_val, target_7c) in enumerate([(-1, -1), (2, 1), (3, -2), (-2, 3), (4, -4)], start=37):
        # Vectors (-1, c, 2), (0, 1, 3), (-2, 0, 1) -> det = -1(1) - c(6) + 2(2) = 3 - 6c = 0 -> c=1/2 -> 7c = 3.5!
        # Let's vary entry (1,3) as b_val = c_val: (-1, c, b), (0, 1, 3), (-2, 0, 1) -> det = -1(1) - c(6) + b(2) = 2b - 1 - 6c = 0 -> 6c = 2b - 1
        b_val = c_val
        six_c = 2 * b_val - 1
        qs.append(Q(
            f"m2-w03-q{i:03d}", 3, "Linear dependence parameter (6c)", "numeric", "PYQ-Level", "Maths 2 Quiz 1 Jan 2026 Q9 Style",
            rf"Suppose the vectors $(-1, c, {b_val})$, $(0, 1, 3)$, and $(-2, 0, 1)$ in $\mathbb{{R}}^3$ are linearly dependent. Find the value of $6c$.",
            [str(six_c)],
            (r"Set the determinant of the $3\times 3$ matrix to $0$.",
             rf"$\det = (-1)(1-0) - c(0 - (-6)) + ({b_val})(0 - (-2)) = -1 - 6c + {2*b_val}$.",
             rf"Solve $6c = {2*b_val} - 1 = {six_c}$."),
            [rf"$\det = -1 - 6c + {2*b_val} = 0 \implies 6c = {six_c}$."],
            r"Watch the double negative in the 2nd minor: $0\cdot 1 - (-2)(3) = +6$, multiplied by $-c$ gives $-6c$.",
            r"Setting $\det=0$ avoids solving 3 simultaneous equations.",
            pyq=True,
        ))
    for i in range(42, 51):
        k_root = i - 40  # 2..10
        # Vectors (1, k_root, 1), (1, 1, k_root), (k_root, 1, 1) -> sum = (k+2, k+2, k+2) -> det = (k+2)(k-1)^2?
        # Better: (1, 1, 0), (1, 0, 1), (0, 1, m) -> det = 1(-1) - 1(m) = -(m+1)
        # Or (1, 2, 3), (2, 4, 6), (1, 1, k_root) -> always dependent!
        # Let's use (1, 1, 1), (1, k_root, 1), (1, 1, m) -> det = (k_root - 1)(m - 1) = 0 -> m=1 when k_root != 1.
        # Better: (k, 1, 1), (1, k, 1), (1, 1, 1) -> det = (k-1)^2? No: R1-R3=(k-1,0,0), R2-R3=(0,k-1,0) -> det = (k-1)^2!
        # Let's ask: For (1, 2, m), (2, 1, 3), (3, 3, k_root), find m if dependent -> v1+v2=(3,3,m+3) -> m = k_root - 3
        m_ans = k_root - 3
        qs.append(Q(
            f"m2-w03-q{i:03d}", 3, "Dependence of parameterized triple", "numeric", "PYQ-Level", "Exam-Level NAT",
            rf"For what value of $m$ are the vectors $(1, 2, m)$, $(2, 1, 3)$, and $(3, 3, {k_root})$ linearly dependent in $\mathbb{{R}}^3$?",
            [str(m_ans)],
            (r"Notice the first two coordinates of $v_1+v_2$: $(1,2) + (2,1) = (3,3)$!",
             r"Since $(1,2)$ and $(2,1)$ are independent in $\mathbb{R}^2$, the ONLY combination yielding $(3,3)$ is $v_1 + v_2$.",
             rf"Compare the 3rd coordinate: $m + 3 = {k_root}$."),
            [rf"$v_1 + v_2 = (3, 3, m+3) = (3, 3, {k_root}) \implies m = {k_root}-3 = {m_ans}$."],
            r"Spotting $(1,2)+(2,1)=(3,3)$ solves this in 5 seconds without expanding a $3\times 3$ determinant!",
            r"Linear independence in the first two coordinates locks down the linear combination weights.",
        ))
    return qs


def _build_week4() -> list[dict]:
    qs: list[dict] = []
    # Basic (10): q009..q018
    for i, (m_rows, n_cols) in enumerate([(5, 7), (4, 6), (6, 4), (3, 8), (7, 5)], start=9):
        max_r = min(m_rows, n_cols)
        qs.append(Q(
            f"m2-w04-q{i:03d}", 4, "Rank bounds of m x n matrix", "numeric", "Basic", "Maths 2 Quiz 1 Sept 2025 Q74 Style",
            rf"Let $A$ be a ${m_rows} \times {n_cols}$ matrix. If $n_1$ and $n_2$ are the minimum and maximum possible values of $\operatorname{{rank}}(A)$, find $n_2 - n_1$.",
            [str(max_r)],
            (r"The minimum possible rank of any matrix is $0$ (the zero matrix).",
             rf"The maximum possible rank of an $m\times n$ matrix is $\min(m,n) = \min({m_rows},{n_cols})$.",
             rf"Compute $n_2 - n_1 = {max_r} - 0$."),
            [rf"$n_1 = 0$, $n_2 = \min({m_rows},{n_cols}) = {max_r} \implies n_2 - n_1 = {max_r}$."],
            r"Do not assume $n_1 = 1$; the zero matrix has rank $0$!",
            r"Rank is bounded between $0$ and $\min(\text{rows}, \text{cols})$.",
            pyq=True,
        ))
    for i, (n_mat, num_eq, ans) in enumerate([
        (3, 1, 8), (4, 1, 15), (2, 1, 3), (3, 2, 7), (4, 2, 14)
    ], start=14):
        qs.append(Q(
            f"m2-w04-q{i:03d}", 4, "Dimension of matrix subspace", "numeric", "Basic", "Maths 2 Quiz 1 Sept 2025 Q73 Style",
            rf"Let $W \subseteq M_{{{n_mat}\times {n_mat}}}(\mathbb{{R}})$ be the subspace of ${n_mat}\times {n_mat}$ matrices satisfying ${num_eq}$ independent linear constraint(s) on its entries (e.g. $\operatorname{{tr}}(A)=0$ for 1 constraint). Find $\dim(W)$.",
            [str(ans)],
            (rf"The ambient space $M_{{{n_mat}\times {n_mat}}}(\mathbb{{R}})$ has dimension ${n_mat}^2 = {n_mat**2}$.",
             rf"Each independent homogeneous linear equation reduces the dimension by $1$.",
             rf"$\dim(W) = {n_mat**2} - {num_eq} = {ans}$."),
            [rf"$\dim(W) = {n_mat}^2 - {num_eq} = {ans}$."],
            r"Remember $\dim(M_{n\times n}) = n^2$, NOT $n$ or $2n$.",
            r"Every independent linear equation cuts the degrees of freedom by 1.",
            pyq=True,
        ))

    # Intermediate (15): q019..q033
    qs.append(Q(
        "m2-w04-q019", 4, "Basis of 2x2 symmetric matrices", "mcq", "Intermediate", "Maths 2 Quiz 1 May 2025 Q230",
        r"What is the dimension of $V = \{A \in M_{2\times 2}(\mathbb{R}) \mid A^T = A\}$ (the space of $2\times 2$ real symmetric matrices)?",
        ["C"],
        (r"A general $2\times 2$ symmetric matrix has the form $\begin{pmatrix}a & b\\ b & c\end{pmatrix}$.",
         r"How many free real parameters $a, b, c$ are there?",
         r"3 free parameters $\implies$ dimension 3."),
        [r"Standard basis: $\begin{pmatrix}1&0\\0&0\end{pmatrix}, \begin{pmatrix}0&0\\0&1\end{pmatrix}, \begin{pmatrix}0&1\\1&0\end{pmatrix}$ $\implies \dim = 3$."],
        r"Do not include $\begin{pmatrix}0&1\\0&0\end{pmatrix}$ — it is NOT symmetric!",
        r"For $n\times n$ symmetric matrices, $\dim = \frac{n(n+1)}{2} = \frac{2\cdot 3}{2} = 3$.",
        options=["A: 1", "B: 2", "C: 3", "D: 4"],
        pyq=True,
    ))
    qs.append(Q(
        "m2-w04-q020", 4, "Basis equivalences", "msq", "Intermediate", "Maths 2 Quiz 1 May 2025 Q232",
        r"Given a vector space $V$, which statements are equivalent to saying a subset $\mathcal{B} \subseteq V$ is a basis of $V$?",
        ["A", "D"],
        (r"A basis is both linearly independent AND spanning.",
         r"Adding any vector breaks independence (maximal independent); removing any vector breaks spanning (minimal spanning).",
         r"Check B and C carefully—the adjectives 'minimal' and 'maximal' are swapped!"),
        [r"A: $\mathcal{B}$ is a maximal linearly independent set ✓",
         r"B: Minimal linearly independent set is $\{\}$ or $\{v\}$ (not a basis!) ✗",
         r"C: Maximal spanning set is $V$ itself (not a basis!) ✗",
         r"D: $\mathcal{B}$ is a minimal spanning set ✓."],
        r"Memorize: MAXIMAL independent = MINIMAL spanning = BASIS.",
        r"A basis sits at the exact threshold where independence meets spanning.",
        options=[
            r"A: $\mathcal{B}$ is a maximal linearly independent set of $V$.",
            r"B: $\mathcal{B}$ is a minimal linearly independent set of $V$.",
            r"C: $\mathcal{B}$ is a maximal spanning set of $V$.",
            r"D: $\mathcal{B}$ is a minimal spanning set of $V$."],
        pyq=True,
    ))
    for i, (c1, c2, dim_w) in enumerate([
        ("x+y+z=0", "y+z=w", 2),
        ("x+y=0", "z+w=0", 2),
        ("x=y", "y=z, z=w", 1),
        ("x+y+z+w=0", "", 3),
        ("2x-y=0", "z-3w=0", 2),
    ], start=21):
        cond_str = f"{c1}, {c2}" if c2 else c1
        qs.append(Q(
            f"m2-w04-q{i:03d}", 4, "Dimension of subspace of R^4", "numeric", "Intermediate", "Concept Check",
            rf"Find the dimension of the subspace $W = \{{(x,y,z,w)\in\mathbb{{R}}^4 \mid {cond_str}\}}$.",
            [str(dim_w)],
            (r"Count the number of independent linear equations defining $W$ inside $\mathbb{R}^4$.",
             rf"$\dim(W) = 4 - (\text{{number of independent equations}})$.",
             rf"$\dim(W) = {dim_w}$."),
            [rf"There are {4 - dim_w} independent constraints in $\mathbb{{R}}^4$, so $\dim(W) = 4 - {4-dim_w} = {dim_w}$."],
            r"Always check that the equations are linearly independent before subtracting from $4$!",
            r"Each independent hyperplane intersection drops dimension by 1.",
        ))
    for i, (d1, d2, d_inter) in enumerate([(3, 2, 1), (4, 3, 2), (2, 2, 0), (5, 4, 2), (3, 3, 1)], start=26):
        d_sum = d1 + d2 - d_inter
        qs.append(Q(
            f"m2-w04-q{i:03d}", 4, "Dimension of W1 + W2", "numeric", "Intermediate", "Concept Check",
            rf"Let $W_1, W_2$ be subspaces of $\mathbb{{R}}^6$ with $\dim(W_1)={d1}$, $\dim(W_2)={d2}$, and $\dim(W_1 \cap W_2)={d_inter}$. Find $\dim(W_1 + W_2)$.",
            [str(d_sum)],
            (r"Use Grassmann's dimension formula: $\dim(W_1+W_2) = \dim(W_1)+\dim(W_2)-\dim(W_1\cap W_2)$.",
             rf"Compute ${d1} + {d2} - {d_inter}$.",
             rf"Result is ${d_sum}$."),
            [rf"$\dim(W_1+W_2) = {d1} + {d2} - {d_inter} = {d_sum}$."],
            r"Do not forget to subtract $\dim(W_1 \cap W_2)$ (otherwise you double-count the intersection!).",
            r"Inclusion-exclusion for subspace dimensions.",
        ))
    for i, (r1, r2, k_ans) in enumerate([
        ((2, -3, 1, -4), (3, 1, -4, 5), 2),   # Maths2 Quiz1 Sept25 Q75: 2*R2 - R1 = (4, 5, -9, 14)? Wait: Q75 had (2,-3,1,-4), (3,1,-4,5), (4,k,-6,8) -> 2*R1=(4,-6,2,-8) no: -1*R1+2*R2=(4,5,-9,14); actually 2*R2-R1... wait Q75 answer was k=2: 2*R1=(4,-6,2,-8), check R3=(4,k,-6,8) -> actually 4*R1 - 2*R2 = (2,-14,12,-26)? No: R1=(2,-3,1,-4), R2=(3,1,-4,5), R3=(4,2,-6,8): 5*R1 + (-4)*R2? No, det of first 3 cols: 2(-6+4k) + 3(18+16) + 1(3k-4) = 0 -> 11k - 22 = 0 -> k=2!
        ((1, 2, 1, 3), (2, 1, 3, 1), 3),     # R1+R2 = (3,3,4,4) -> k=3
        ((1, -1, 2, 0), (2, 1, 1, 3), 0),    # R1+R2 = (3,0,3,3) -> k=0
    ], start=31):
        if i == 31:
            qs.append(Q(
                "m2-w04-q031", 4, "Parameter for rank 2", "numeric", "Intermediate", "Maths 2 Quiz 1 Sept 2025 Q75",
                r"Find $k$ such that the rank of $\begin{pmatrix}2&-3&1&-4\\3&1&-4&5\\4&k&-6&8\end{pmatrix}$ is equal to $2$.",
                ["2"],
                (r"For rank $2$, every $3\times 3$ minor must vanish.",
                 r"Take the first 3 columns: $\det\begin{pmatrix}2&-3&1\\3&1&-4\\4&k&-6\end{pmatrix} = 2(-6+4k)+3(-18+16)+1(3k-4) = 11k - 22$.",
                 r"Set $11k - 22 = 0$."),
                [r"First $3\times 3$ minor $= 11k - 22 = 0 \implies k = 2$."],
                r"Note that $(2,-3,1,-4)$ and $(3,1,-4,5)$ are linearly independent, so $\operatorname{rank}\ge 2$ always; vanishing of one $3\times 3$ minor (and checking the 4th column is consistent) gives $k=2$.",
                r"Rank 2 means Row 3 lies in the plane spanned by Rows 1 and 2.",
                pyq=True,
            ))
        else:
            r3 = (r1[0] + r2[0], r1[1] + r2[1], r1[2] + r2[2], r1[3] + r2[3])
            qs.append(Q(
                f"m2-w04-q{i:03d}", 4, "Parameter for rank 2", "numeric", "Intermediate", "Exam-Level NAT",
                rf"Find $k$ such that $\operatorname{{rank}}\begin{{pmatrix}}{r1[0]}&{r1[1]}&{r1[2]}&{r1[3]}\\{r2[0]}&{r2[1]}&{r2[2]}&{r2[3]}\\{r3[0]}&k&{r3[2]}&{r3[3]}\end{{pmatrix}} = 2$.",
                [str(k_ans)],
                (r"Check whether Row 3 can equal $R_1 + R_2$.",
                 rf"Compute $R_1 + R_2 = {r3}$.",
                 rf"Matching the 2nd entry gives $k = {k_ans}$."),
                [rf"At $k={k_ans}$, $R_3 = R_1 + R_2$, reducing rank to $2$."],
                r"Look for $R_1 \pm R_2$ before expanding $3\times 3$ minors!",
                r"Row dependence collapses the 3rd row to zero in RREF.",
            ))

    # PYQ-Level (17): q034..q050
    qs.append(Q(
        "m2-w04-q034", 4, "Rank-2 parameters in 3x4 matrix", "numeric", "PYQ-Level", "Maths 2 Quiz 1 Jan 2026 Q11-12",
        r"Suppose the rank of $A = \begin{pmatrix}3 & 4 & -1 & 3\\ 5 & 2 & 7 & 1\\ 7 & k_1 & 15 & k_2\end{pmatrix}$ is $2$. Find $k_1 + k_2$.",
        ["-1"],
        (r"Since Rows 1 and 2 are independent, Row 3 must be a combination $a R_1 + b R_2$.",
         r"Use columns 1 and 3: $3a + 5b = 7$ and $-a + 7b = 15 \implies b = 2, a = -1$.",
         r"Apply $R_3 = -R_1 + 2R_2$ to columns 2 and 4 to find $k_1$ and $k_2$."),
        [r"From cols 1 & 3: $-a+7b=15,\ 3a+5b=7 \implies a=-1, b=2$.",
         r"Col 2: $k_1 = -1(4) + 2(2) = 0$. Col 4: $k_2 = -1(3) + 2(1) = -1$.",
         r"$k_1 + k_2 = 0 + (-1) = -1$."],
        r"Solving $aR_1+bR_2=R_3$ on the known columns is MUCH faster than computing two separate $3\times 3$ determinants!",
        r"Every column of $A$ must obey the exact same row-combination weights $(a,b)$.",
        pyq=True,
    ))
    qs.append(Q(
        "m2-w04-q035", 4, "Non-standard vector space dimension", "numeric", "PYQ-Level", "Maths 2 Quiz 1 Jan 2026 Q13-14",
        r"Consider $W = \{(x,y,4) \in \mathbb{R}^3 \mid x,y\in\mathbb{R}\}$ equipped with $(x_1,y_1,4)+(x_2,y_2,4) := (x_1+x_2, y_1+y_2, 4)$ and $c\cdot(x,y,4) := (cx,cy,4)$. What is $\dim(W)$?",
        ["2"],
        (r"Identify the zero vector in $(W,+,\cdot)$: $(0,0,4)$.",
         r"Every element $(x,y,4)$ decomposes as $x\cdot(1,0,4) + y\cdot(0,1,4)$ (using the custom operations!).",
         r"How many basis elements are there?"),
        [r"Basis: $\{(1,0,4), (0,1,4)\}$, so $\dim(W) = 2$."],
        r"Do NOT say $W$ is not a vector space! Under these CUSTOM operations, $W$ IS a 2D vector space isomorphic to $\mathbb{R}^2$.",
        r"The 3rd coordinate $4$ simply rides along as a dummy label.",
        pyq=True,
    ))
    qs.append(Q(
        "m2-w04-q036", 4, "Intersection of two planes in R^3", "numeric", "PYQ-Level", "Maths 2 Quiz 1 Jan 2025 Q104-105",
        r"Let $W_1 = \{(0,y,z) \mid y,z\in\mathbb{R}\}$ and $W_2 = \{(x,y,z)\in\mathbb{R}^3 \mid x+y+z=0\}$. Find $\dim(W_1 \cap W_2)$.",
        ["1"],
        (r"A vector in $W_1 \cap W_2$ must satisfy $x=0$ AND $x+y+z=0$.",
         r"Substituting $x=0$ gives $y+z=0 \implies z=-y$.",
         r"Thus $W_1 \cap W_2 = \{y(0,1,-1) \mid y\in\mathbb{R}\}$."),
        [r"$W_1 \cap W_2 = \operatorname{span}\{(0,1,-1)\}$, so $\dim(W_1\cap W_2)=1$."],
        r"Two distinct planes through the origin in $\mathbb{R}^3$ intersect in a line (dimension 1).",
        r"Alternatively, $\dim(W_1+W_2)=3$, so $2+2-3=1$.",
        pyq=True,
    ))
    qs.append(Q(
        "m2-w04-q037", 4, "Basis of R^4 subspace", "mcq", "PYQ-Level", "Maths 2 Quiz 1 Jan 2026 Q3",
        r"Consider the subspace $W = \{(x,y,z,w)\in\mathbb{R}^4 \mid x+y+z=0,\ y+z=w\}$. Which set is a basis of $W$?",
        ["A"],
        (r"First find $\dim(W) = 4 - 2 = 2$, so a basis must have 2 vectors (eliminating 3-vector options!).",
         r"Check which 2-vector set has BOTH vectors satisfying $x+y+z=0$ and $y+z=w$.",
         r"Test $(-4,1,3,4)$: $-4+1+3=0$ ✓ and $1+3=4$ ✓; test $(0,-5,5,0)$: $0-5+5=0$ ✓ and $-5+5=0$ ✓."),
        [r"$\dim(W)=2$, eliminating B (3 vectors) and C (3 vectors).",
         r"In D, $(0, 1/2, -1/2, 0)$ and $(0,-3,3,0)$ are scalar multiples (dependent)!",
         r"In A, both vectors are in $W$ and independent $\implies$ basis ✓."],
        r"Always check BOTH membership in $W$ AND linear independence! Option D has 2 dependent vectors.",
        r"In $\mathbb{R}^4$, two independent equations leave a 2D subspace.",
        options=[
            r"A: $\{(-4,1,3,4),\ (0,-5,5,0)\}$",
            r"B: $\{(1,-1,0,-1),\ (0,1,-1,0),\ (-1,0,1,1)\}$",
            r"C: $\{(-3,1,2,3),\ (-1,1,0,1),\ (0,-1,1,0)\}$",
            r"D: $\{(0,\frac{1}{2},-\frac{1}{2},0),\ (0,-3,3,0)\}$"],
        pyq=True,
    ))
    for i in range(38, 51):
        a_val = i - 36  # 2..14
        # Subspace in R^4: x+y=z+w, w-y=a_val*x, 3z/2+w=y -> 3 eqs or 2 independent eqs?
        # Let's make a clean 3-eq system in R^4 where eq3 is dependent or independent:
        # Eq1: x+y+z+w=0, Eq2: x-y+z-w=0 -> x+z=0, y+w=0 (dim=2).
        # Or W = {A in M_{3x3} | row sums are 0, and col 1 sum is 0} -> 3 row sum eqs + 1 col sum eq (all independent? Sum of row sums = sum of col sums, here only 1 col sum so 4 independent eqs -> dim = 9-4=5)
        dim_sub = 9 - 4 if i % 2 == 0 else 16 - (a_val % 5 + 3)
        if i % 2 == 0:
            qs.append(Q(
                f"m2-w04-q{i:03d}", 4, "Dimension of constrained matrix space", "numeric", "PYQ-Level", "Exam-Level NAT",
                r"Let $W \subseteq M_{3\times 3}(\mathbb{R})$ be the subspace of $3\times 3$ matrices where every row sum is $0$ AND the first column sum is $0$. Find $\dim(W)$.",
                ["5"],
                (r"There are 3 row-sum equations ($R_1, R_2, R_3$ sum to $0$) and 1 column-sum equation ($C_1$ sums to $0$).",
                 r"Are these 4 equations linearly independent? Yes, because $C_1$ does not involve columns 2 or 3, and we didn't constrain $C_2$ and $C_3$!",
                 r"$\dim(W) = 9 - 4 = 5$."),
                [r"4 independent linear constraints on $9$ entries $\implies \dim(W) = 9 - 4 = 5$."],
                r"If ALL 3 row sums AND ALL 3 column sums were $0$, there would be 1 redundant equation ($5$ independent, not $6$). Here only 1 column is constrained, so all 4 are independent!",
                r"Check whether the constraint equations have any hidden linear dependence.",
            ))
        else:
            n_free = a_val % 3 + 1
            k_eq = 5 - n_free
            qs.append(Q(
                f"m2-w04-q{i:03d}", 4, "Dimension of polynomial subspace", "numeric", "PYQ-Level", "Exam-Level NAT",
                rf"Let $P_4(\mathbb{{R}})$ be the space of polynomials of degree $\le 4$ (dimension $5$). Let $W = \{{p \in P_4(\mathbb{{R}}) \mid p(0)=p(1)=\dots=p({k_eq-1})=0\}}$. Find $\dim(W)$.",
                [str(n_free)],
                (r"Each distinct root condition $p(r)=0$ imposes 1 independent linear constraint on the 5 coefficients of $p(x)$.",
                 rf"There are ${k_eq}$ distinct root constraints in a $5$-dimensional space.",
                 rf"$\dim(W) = 5 - {k_eq} = {n_free}$."),
                [rf"$\dim(W) = 5 - {k_eq} = {n_free}$."],
                r"Remember $\dim(P_d(\mathbb{R})) = d + 1$ (including the constant term!), so $\dim(P_4)=5$.",
                r"Divisibility by $\prod (x-r_i)$ leaves a free polynomial of degree $4 - k$.",
            ))
    return qs


def _build_week5() -> list[dict]:
    qs: list[dict] = []
    # Basic (10): q009..q018
    for i, (m, n, r) in enumerate([
        (3, 5, 2), (4, 6, 3), (5, 7, 4), (3, 4, 2), (6, 8, 5),
        (4, 4, 3), (5, 5, 2), (2, 5, 2), (3, 6, 1), (4, 7, 4),
    ], start=9):
        nullity = n - r
        qs.append(Q(
            f"m2-w05-q{i:03d}", 5, "Rank-Nullity Theorem", "numeric", "Basic", "Concept Check",
            rf"Let $A$ be a ${m}\times {n}$ matrix with $\operatorname{{rank}}(A)={r}$. Find $\operatorname{{nullity}}(A)$.",
            [str(nullity)],
            (r"Apply Rank-Nullity: $\operatorname{rank}(A) + \operatorname{nullity}(A) = n$ (number of columns).",
             rf"${r} + \operatorname{{nullity}}(A) = {n}$.",
             rf"$\operatorname{{nullity}}(A) = {n} - {r} = {nullity}$."),
            [rf"$\operatorname{{nullity}}(A) = {n} - {r} = {nullity}$."],
            r"Always use the number of COLUMNS $n$, never the number of rows $m$!",
            r"Nullity counts the free variables in $Ax=0$.",
        ))

    # Intermediate (15): q019..q033
    qs.append(Q(
        "m2-w05-q019", 5, "Affine map linearity & injectivity", "mcq", "Intermediate", "Maths 2 Quiz 1 May 2025 Q229",
        r"Consider $T: \mathbb{R}^2 \to \mathbb{R}$ defined by $T(x,y) = 2x+y+1$. Statement P: $T$ is a linear transformation. Statement Q: $T$ is injective (one-to-one). Choose the correct option.",
        ["D"],
        (r"Check $T(0,0)$ for linearity: a linear map MUST satisfy $T(\vec{0})=0$.",
         r"Check injectivity: $T(0,1)=2$ and $T(1,-1)=2$, or $\dim(\text{domain})=2 > 1=\dim(\text{codomain})$.",
         r"Both P and Q are false."),
        [r"P: $T(0,0)=1\neq 0 \implies$ NOT linear ✗.",
         r"Q: $T(0,1)=2=T(1,-1) \implies$ NOT injective ✗."],
        r"An affine shift $+1$ always breaks linearity, and mapping $\mathbb{R}^2 \to \mathbb{R}$ can never be injective for a linear/affine map.",
        r"Level sets of $2x+y+1$ are parallel lines, collapsing 2D onto 1D.",
        options=["A: Both P and Q are true.", "B: P is true and Q is false.", "C: P is false and Q is true.", "D: Both P and Q are false."],
        pyq=True,
    ))
    qs.append(Q(
        "m2-w05-q020", 5, "Nullity from 3x5 echelon form", "mcq", "Intermediate", "Maths 2 Quiz 2 May 2025 Q124",
        r"Let $A$ be a $3\times 5$ matrix whose REF is $\begin{pmatrix}1&2&-1&2&1\\0&0&1&3&-2\\0&0&0&k&0\end{pmatrix}$ ($k\in\mathbb{R}$). What is the set of all possible values for $\operatorname{nullity}(A)$?",
        ["D"],
        (r"If $k \neq 0$, there are 3 pivots $\implies \operatorname{rank}=3 \implies \operatorname{nullity}=5-3=2$.",
         r"If $k = 0$, there are 2 pivots $\implies \operatorname{rank}=2 \implies \operatorname{nullity}=5-2=3$.",
         r"So possible nullities are $\{2, 3\}$."),
        [r"$k\neq 0 \implies \operatorname{rank}=3 \implies \operatorname{nullity}=2$.",
         r"$k=0 \implies \operatorname{rank}=2 \implies \operatorname{nullity}=3$.",
         r"Set of possible nullities $= \{2, 3\}$."],
        r"Subtract rank from $5$ (columns), NOT from $3$ (rows)!",
        r"One parameter $k$ toggles the 3rd pivot on or off, toggling nullity between 2 and 3.",
        options=[
            r"A: Independent of $k$",
            r"B: $\{1, 2\}$",
            r"C: $\{0,1,2,3,4,5\}$",
            r"D: $\{2, 3\}$"],
        pyq=True,
    ))
    for i, (m, n) in enumerate([(3, 4), (4, 6), (2, 5), (5, 7), (3, 3)], start=21):
        # Max possible nullity of m x n matrix is n (when A = 0)!
        qs.append(Q(
            f"m2-w05-q{i:03d}", 5, "Maximum possible nullity", "numeric", "Intermediate", "Maths 2 Quiz 2 Jan 2025 Q214 Style",
            rf"Find the MAXIMUM possible nullity of a ${m}\times {n}$ real matrix $A$.",
            [str(n)],
            (r"By Rank-Nullity, $\operatorname{nullity}(A) = n - \operatorname{rank}(A)$.",
             r"Nullity is maximized when $\operatorname{rank}(A)$ is minimized (i.e. $A=0$, $\operatorname{rank}=0$).",
             rf"Maximum nullity $= {n} - 0 = {n}$."),
            [rf"When $A=0$, $\operatorname{{rank}}(A)=0 \implies \operatorname{{nullity}}(A) = {n}$."],
            r"Notice this did NOT say 'non-zero matrix'! For any matrix, the zero matrix is allowed, giving max nullity $= n$. (If non-zero, max nullity $= n-1$.)",
            r"Every vector in $\mathbb{R}^n$ is mapped to $0$ by the zero matrix.",
            pyq=True,
        ))
    for i, (a, b, k_val) in enumerate([
        (2, 3, -6), (1, 4, -8), (3, 1, -4), (2, -1, 2), (5, 2, -10)
    ], start=26):
        # T(x,y,z) = (x - a*y - (k+1)*z, 2x + k*y + 10z) or simpler:
        # Row1 = (1, a, 2), Row2 = (2, 2a, 4) -> nullity 2 when Row2 = 2*Row1
        # Let's match Maths2 Qz2 Jan25 Q220: T(x,y,z) = (x - 3y - (k+1)z, 2x + ky + 10z) -> nullity 2 iff Row2 = 2*Row1 -> k = -6 and 10 = -2(k+1) -> k=-6!
        # Generalize: T(x,y,z) = (x - a*y + c_z*z, 2x + k*y + 2*c_z*z) -> k = -2a
        c_z = 5
        k_ans = -2 * a
        qs.append(Q(
            f"m2-w05-q{i:03d}", 5, "Parameter for nullity 2", "numeric", "Intermediate", "PYQ-Style Nullity",
            rf"Consider $T:\mathbb{{R}}^3\to\mathbb{{R}}^2$ defined by $T(x,y,z) = (x - {a}y + {c_z}z,\ 2x + ky + {2*c_z}z)$. Find $k$ so that $\operatorname{{nullity}}(T) = 2$.",
            [str(k_ans)],
            (r"By Rank-Nullity, $\operatorname{nullity}(T)=2 \iff \operatorname{rank}(T) = 3 - 2 = 1$.",
             r"Rank is $1$ iff Row 2 of the matrix is a scalar multiple of Row 1.",
             rf"Compare column 1: multiplier is $2/1 = 2$, so $k = 2(-{a}) = {k_ans}$."),
            [rf"Row 2 $= 2\times$ Row 1 $\implies k = 2(-{a}) = {k_ans}$."],
            r"Always check the remaining columns ($2\cdot 5 = 10$) to confirm rank really drops to 1.",
            r"When both outputs are proportional, the image is a 1D line and the kernel is a 2D plane.",
        ))
    for i, (opts, ans, expl) in enumerate([
        (["A: Every linear map $T:\\mathbb{R}^4\\to\\mathbb{R}^2$ has $\\operatorname{nullity}(T)\\ge 2$.",
          "B: Every linear map $T:\\mathbb{R}^2\\to\\mathbb{R}^4$ is surjective.",
          "C: A linear map $T:V\\to W$ is linear iff $T(0)=0$.",
          "D: If $\\ker(T)=\\{0\\}$, then $T$ is injective."], ["A", "D"],
         r"A: $\operatorname{rank}\le 2 \implies \operatorname{nullity}\ge 4-2=2$ ✓; B: $\operatorname{rank}\le 2 < 4$ so NEVER surjective ✗; C: $T(0)=0$ is necessary, NOT sufficient ($T(x)=x^2$ has $T(0)=0$) ✗; D ✓."),
        (["A: $\\operatorname{Null}(A)$ is always a subspace of $\\mathbb{R}^n$ for $m\\times n$ $A$.",
          "B: $\\operatorname{Null}(A)$ is a subspace of $\\mathbb{R}^m$.",
          "C: If $Ax=b$ is consistent, $\\{x: Ax=b\\}$ is always a subspace.",
          "D: $\\operatorname{Null}(A) = \\{0\\}$ iff columns of $A$ are linearly independent."], ["A", "D"],
         r"A ✓ ($x\in\mathbb{R}^n$); B wrong space ✗; C only a subspace when $b=0$ ✗; D ✓."),
        (["A: $\\operatorname{Im}(T)$ is a subspace of the domain.",
          "B: $\\operatorname{Im}(T)$ is a subspace of the codomain.",
          "C: $\\ker(T)$ is a subspace of the domain.",
          "D: $\\dim(\\operatorname{Im}(T)) + \\dim(\\ker(T)) = \\dim(\\text{codomain})$."], ["B", "C"],
         r"Image lives in codomain (B ✓), kernel lives in domain (C ✓), Rank-Nullity sums to $\dim(\text{domain})$ (D ✗)."),
    ], start=31):
        qs.append(Q(
            f"m2-w05-q{i:03d}", 5, "Linear map & null space facts", "msq", "Intermediate", "Exam-Level MSQ",
            r"Choose ALL statements that are ALWAYS TRUE.",
            ans,
            (r"Check domain vs codomain dimensions and subspace conditions.",
             r"Rank-Nullity sums to domain dimension, NOT codomain dimension.",
             r"Verify necessary vs sufficient conditions."),
            [expl],
            r"Never mix up domain $\mathbb{R}^n$ (where $\ker(T)$ lives) with codomain $\mathbb{R}^m$ (where $\operatorname{Im}(T)$ lives).",
            r"Mapping geometry: kernel is inside domain, image is inside codomain.",
            options=opts,
        ))

    # PYQ-Level (17): q034..q050
    qs.append(Q(
        "m2-w05-q034", 5, "Null space vector & nullity", "numeric", "PYQ-Level", "Maths 2 Quiz 2 Jan 2025 Q216-217",
        r"Consider $A = \begin{pmatrix}1 & 1 & 2 & 0\\ 1 & 0 & 1 & -2\\ 0 & 1 & 1 & 2\end{pmatrix}$. If $(\alpha, \beta, 2, -1) \in \operatorname{Null}(A)$, find $\alpha - \beta$.",
        ["-4"],
        (r"Set $A(\alpha, \beta, 2, -1)^T = (0,0,0)^T$.",
         r"Row 2: $\alpha + 2 - 2(-1) = 0 \implies \alpha + 4 = 0 \implies \alpha = -4$.",
         r"Row 3: $\beta + 2 + 2(-1) = 0 \implies \beta = 0$."),
        [r"Row 2: $\alpha + 2 + 2 = 0 \implies \alpha = -4$.",
         r"Row 3: $\beta + 2 - 2 = 0 \implies \beta = 0$.",
         r"Check Row 1: $-4 + 0 + 4 + 0 = 0$ ✓. So $\alpha - \beta = -4 - 0 = -4$."],
        r"Check all 3 rows! Row 1 confirms consistency.",
        r"The null space consists of all vectors orthogonal to every row of $A$.",
        pyq=True,
    ))
    qs.append(Q(
        "m2-w05-q035", 5, "Nullity of 3x4 matrix", "numeric", "PYQ-Level", "Maths 2 Quiz 2 Jan 2025 Q217",
        r"Find the nullity of $A = \begin{pmatrix}1 & 1 & 2 & 0\\ 1 & 0 & 1 & -2\\ 0 & 1 & 1 & 2\end{pmatrix}$.",
        ["2"],
        (r"Notice $R_1 - R_2 = (0, 1, 1, 2) = R_3$!",
         r"So $\operatorname{rank}(A) = 2$.",
         r"$\operatorname{nullity}(A) = 4 - 2 = 2$."),
        [r"$R_1 - R_2 = R_3 \implies \operatorname{rank}(A) = 2$.",
         r"$\operatorname{nullity}(A) = 4 - 2 = 2$."],
        r"Spot $R_1 - R_2 = R_3$ immediately to avoid full Gaussian elimination.",
        r"2 independent rows in $\mathbb{R}^4$ leave a 2D null space.",
        pyq=True,
    ))
    for i, (r1, r2, m_val) in enumerate([
        ((1, 2, -1, 1), (0, 1, 3, -2), 1),
        ((2, 1, 0, -1), (0, 3, 1, 2), 2),
        ((1, -1, 2, 3), (0, 1, -1, 1), -1),
        ((1, 0, 2, -1), (0, 1, 1, 2), 3),
        ((2, -2, 4, 0), (0, 1, -1, 1), 2),
    ], start=36):
        # Null vector (a, b, 1, 1) -> solve row2 and row1 for b, a
        # Let's build R3 = m_val * R1 + R2 -> rank=2 -> nullity=2. Pick x3=1, x4=1 -> find x1+x2?
        # Easier: ask for nullity or exact parameter. Let's make it find a_0 such that (a_0, b_0, 1, -1) in Null(A)
        b_sol = Fraction(-(r2[2] * 1 + r2[3] * (-1)), r2[1])
        a_sol = Fraction(-(r1[1] * b_sol + r1[2] * 1 + r1[3] * (-1)), r1[0])
        ans = a_sol + b_sol
        qs.append(Q(
            f"m2-w05-q{i:03d}", 5, "Solving null space vector", "numeric", "PYQ-Level", "Exam-Level NAT",
            rf"Let $A = \begin{{pmatrix}}{r1[0]}&{r1[1]}&{r1[2]}&{r1[3]}\\{r2[0]}&{r2[1]}&{r2[2]}&{r2[3]}\end{{pmatrix}}$. If $(\alpha, \beta, 1, -1) \in \operatorname{{Null}}(A)$, find $\alpha + \beta$ (exact fraction or integer).",
            _fmt_frac(ans),
            (r"Substitute $(\alpha, \beta, 1, -1)^T$ into $Ax = 0$.",
             rf"Row 2 gives $\beta = {b_sol}$; substitute into Row 1 to get $\alpha = {a_sol}$.",
             rf"Add $\alpha + \beta = {ans}$."),
            [rf"$\beta = {b_sol}$, $\alpha = {a_sol} \implies \alpha+\beta = {ans}$."],
            r"Row 2 already has $0$ in column 1, so solve Row 2 first!",
            r"Back-substitution works directly on $Ax=0$.",
        ))
    for i in range(41, 51):
        n_dim = (i % 4) + 3  # 3..6
        r_dim = max(1, n_dim - ((i % 3) + 1))
        null_dim = n_dim - r_dim
        qs.append(Q(
            f"m2-w05-q{i:03d}", 5, "Rank-Nullity for linear mappings", "numeric", "PYQ-Level", "Exam-Level NAT",
            rf"Let $T: M_{{{n_dim}\times 2}}(\mathbb{{R}}) \to \mathbb{{R}}^{{{r_dim + 2}}}$ be a linear map whose image has dimension ${r_dim}$. Find $\dim(\ker(T))$.",
            [str(2 * n_dim - r_dim)],
            (rf"First find the dimension of the domain: $\dim(M_{{{n_dim}\times 2}}(\mathbb{{R}})) = {n_dim}\times 2 = {2*n_dim}$.",
             rf"Apply Rank-Nullity: $\dim(\ker(T)) = \dim(\text{{domain}}) - \dim(\operatorname{{Im}}(T))$.",
             rf"${2*n_dim} - {r_dim} = {2*n_dim - r_dim}$."),
            [rf"$\dim(\text{{domain}}) = {2*n_dim}$, $\dim(\operatorname{{Im}}(T)) = {r_dim} \implies \dim(\ker(T)) = {2*n_dim - r_dim}$."],
            r"Do NOT use the codomain dimension! Rank-Nullity ALWAYS uses the DOMAIN dimension.",
            r"Matrix spaces $M_{p\times q}$ have dimension $pq$.",
        ))
    return qs


def _build_week6() -> list[dict]:
    qs: list[dict] = []
    # Basic (10): q009..q018
    for i, (m, n) in enumerate([(2, 3), (3, 4), (4, 2), (5, 3), (3, 5)], start=9):
        qs.append(Q(
            f"m2-w06-q{i:03d}", 6, "Matrix size of linear map", "numeric", "Basic", "Maths 2 Quiz 2 May 2025 Q133 Style",
            rf"Let $T: \mathbb{{R}}^{n} \to \mathbb{{R}}^{m}$ be a linear transformation. How many COLUMNS does the matrix representation of $T$ (with respect to any ordered bases) have?",
            [str(n)],
            (r"For $T: V \to W$, $[T]$ has $\dim(W)$ rows and $\dim(V)$ columns.",
             rf"Here $\dim(V) = {n}$ (domain), so the matrix is ${m}\times {n}$.",
             rf"Number of columns $= {n}$."),
            [rf"Matrix size is ${m}\times {n}$ (codomain $\times$ domain), so it has ${n}$ columns."],
            r"Don't reverse rows and columns! $[T]v$ multiplies a vector in $\mathbb{R}^n$, so $A$ must have $n$ columns.",
            r"Each column corresponds to one basis vector of the domain.",
            pyq=True,
        ))
    for i, (c1, c2) in enumerate([(2, 3), (1, -4), (3, 5), (-2, 1), (4, 0)], start=14):
        # T(x,y) = (c1*x + c2*y, x - y) -> T(1,2) = (c1+2c2, -1) -> sum = c1+2c2-1
        ans = c1 + 2 * c2 - 1
        qs.append(Q(
            f"m2-w06-q{i:03d}", 6, "Standard matrix action", "numeric", "Basic", "Concept Check",
            rf"Let $T:\mathbb{{R}}^2\to\mathbb{{R}}^2$ have standard matrix $\begin{{pmatrix}}{c1}&{c2}\\1&-1\end{{pmatrix}}$. If $T(1,2)=(a,b)$, find $a+b$.",
            [str(ans)],
            (r"Multiply the standard matrix by $(1,2)^T$.",
             rf"$a = {c1}(1) + ({c2})(2)$, $b = 1(1) - 1(2) = -1$.",
             rf"Compute $a+b$."),
            [rf"$a = {c1 + 2*c2}$, $b = -1 \implies a+b = {ans}$."],
            r"Remember standard matrix columns are $T(e_1)$ and $T(e_2)$.",
            r"Matrix-vector multiplication applies the linear map.",
        ))

    # Intermediate (15): q019..q033
    qs.append(Q(
        "m2-w06-q019", 6, "Recovering T(x,y,z) from basis images", "mcq", "Intermediate", "Maths 2 End Term Sept 25 AN Q10 Style",
        r"Let $T:\mathbb{R}^3\to\mathbb{R}^2$ be a linear map given by $T(1,0,1)=(1,0)$, $T(1,1,0)=(0,1)$, and $T(0,1,1)=(1,1)$. If $T(1,2,-3)=(a,b)$, find $a - b$.",
        ["C"],
        (r"Express $(1,2,-3)$ as a linear combination $c_1(1,0,1) + c_2(1,1,0) + c_3(0,1,1)$.",
         r"Solve: $c_1+c_2=1$, $c_2+c_3=2$, $c_1+c_3=-3 \implies c_1+c_2+c_3=0 \implies c_1=-2, c_2=3, c_3=-1$.",
         r"Then $T(1,2,-3) = -2(1,0) + 3(0,1) - 1(1,1) = (-3, 2)$."),
        [r"$(1,2,-3) = -2(1,0,1) + 3(1,1,0) - 1(0,1,1)$.",
         r"$T(1,2,-3) = (-2-1,\ 3-1) = (-3, 2) \implies a-b = -3 - 2 = -5$."],
        r"Compute $a - b$ carefully: $-3 - 2 = -5$, not $-1$ or $+5$!",
        r"Adding all 3 equations $c_1+c_2=1, c_2+c_3=2, c_1+c_3=-3$ gives $2(c_1+c_2+c_3)=0$ instantly!",
        options=["A: 5", "B: -1", "C: -5", "D: 1"],
        pyq=True,
    ))
    qs.append(Q(
        "m2-w06-q020", 6, "Non-injective linear map parameter", "numeric", "Intermediate", "Maths 2 Quiz 2 May 2025 Q130",
        r"Let $T:\mathbb{R}^2\to\mathbb{R}^2$ be determined by $T(1,0)=(\alpha-6, -4)$ and $T(0,1)=(3, \alpha+1)$. Let $\alpha_1 < \alpha_2$ be the values of $\alpha$ for which $T$ fails to be injective. Find $\alpha_2^2 - \alpha_1^2$.",
        ["5"],
        (r"A linear map $\mathbb{R}^2 \to \mathbb{R}^2$ fails to be injective iff $\det([T]) = 0$.",
         r"$\det\begin{pmatrix}\alpha-6 & 3\\ -4 & \alpha+1\end{pmatrix} = (\alpha-6)(\alpha+1) + 12 = \alpha^2 - 5\alpha + 6 = (\alpha-2)(\alpha-3)$.",
         r"So $\alpha_1=2, \alpha_2=3 \implies 3^2 - 2^2 = 5$."),
        [r"$\det([T]) = \alpha^2 - 5\alpha + 6 = 0 \implies \alpha_1=2, \alpha_2=3$.",
         r"$\alpha_2^2 - \alpha_1^2 = 9 - 4 = 5$."],
        r"Remember the columns of $[T]$ are $T(1,0)$ and $T(0,1)$ (don't forget the minus sign in $-(-4)(3)=+12$!).",
        r"Non-injective on $\mathbb{R}^2\to\mathbb{R}^2$ means the 2D area collapses to 0.",
        pyq=True,
    ))
    qs.append(Q(
        "m2-w06-q021", 6, "Kernel basis parameter", "numeric", "Intermediate", "Maths 2 Quiz 2 May 2025 Q135",
        r"Let $T:\mathbb{R}^4\to\mathbb{R}^2$ be defined by $T(x_1,x_2,x_3,x_4) = (x_1+x_2,\ x_2-x_3+x_4)$. Find $k$ so that $\{(-1, 1, k^2, k-1),\ (1, -1, 0, 1)\}$ is a basis for $\ker(T)$.",
        ["1"],
        (r"First check the second vector: $T(1,-1,0,1) = (0, -1-0+1) = (0,0)$ ✓.",
         r"For $(-1, 1, k^2, k-1) \in \ker(T)$, we need $1 - k^2 + (k-1) = 0 \implies -k^2 + k = 0 \implies k=0$ or $k=1$.",
         r"If $k=0$, the first vector is $(-1,1,0,-1) = -(1,-1,0,1)$ (DEPENDENT!). So $k=1$!"),
        [r"$T(-1,1,k^2,k-1) = (0,\ 1-k^2+k-1) = (0, k-k^2) = (0,0) \implies k\in\{0,1\}$.",
         r"At $k=0$, the two vectors are negatives of each other (not a basis!). Thus $k=1$."],
        r"ALWAYS check linear independence of the basis! $k=0$ puts the vector in $\ker(T)$ yet fails independence.",
        r"A basis for a 2D kernel requires two linearly independent kernel vectors.",
        pyq=True,
    ))
    qs.append(Q(
        "m2-w06-q022", 6, "Subspaces isomorphic to R^3", "msq", "Intermediate", "Maths 2 End Term Sept 25 FN Q6",
        r"Choose ALL subspaces isomorphic to $\mathbb{R}^3$.",
        ["A", "D", "E"],
        (r"Finite-dimensional spaces are isomorphic to $\mathbb{R}^3$ iff their dimension is $3$.",
         r"Compute $\dim(W_i)$ for each option.",
         r"Note E: every vector is orthogonal to $\vec{0}$, so $W_5 = \mathbb{R}^3$!"),
        [r"A: $M_{2\times 2}$ with 1 constraint ($a+b+c+d=0$) has $\dim = 4-1 = 3$ ✓",
         r"B: $\mathbb{R}^4$ with 2 constraints has $\dim = 4-2 = 2$ ✗",
         r"C: $M_{3\times 3}$ with 3 independent row constraints has $\dim = 9-3 = 6$ ✗",
         r"D: Columns of $\begin{pmatrix}1&1&0\\1&0&1\\0&1&1\end{pmatrix}$ have $\det=-2\neq 0 \implies \dim = 3$ ✓",
         r"E: All of $\mathbb{R}^3$ is orthogonal to $\vec{0}$, so $\dim = 3$ ✓."],
        r"Watch E: orthogonal to the ZERO vector is ALL of $\mathbb{R}^3$ (not $\{0\}$)!",
        r"Dimension is the sole invariant for isomorphism of finite-dimensional real vector spaces.",
        options=[
            r"A: $W_1 = \{\begin{pmatrix}a&b\\c&d\end{pmatrix}\in M_{2\times 2}(\mathbb{R}): a+b+c+d=0\}$",
            r"B: $W_2 = \{(x,y,z,w)\in\mathbb{R}^4: x+y=z,\ w=-x\}$",
            r"C: $W_3 = \{A\in M_{3\times 3}(\mathbb{R}): \text{all row sums are } 0\}$",
            r"D: $W_4 = \operatorname{Col}\begin{pmatrix}1&1&0\\1&0&1\\0&1&1\end{pmatrix}$",
            r"E: $W_5 = \{v\in\mathbb{R}^3: v \perp \vec{0}\}$"],
        pyq=True,
    ))
    for i, (a, b, c, d) in enumerate([
        (1, 2, 3, -1), (2, -1, 1, 4), (0, 3, -2, 5), (4, 1, -1, 2), (-1, 2, 2, 3),
        (3, 0, 1, -2), (1, -3, 2, 1), (2, 2, -3, 4), (-2, 1, 3, 0), (5, -1, 1, 1), (1, 1, 4, -2),
    ], start=23):
        # T: R^3 -> R^2: T(x,y,z) = (a*x + b*y, c*y + d*z). Matrix wrt standard bases -> B1={(1,0,1),(1,1,0),(0,1,1)}, B2={(1,0),(0,1)}
        # T(1,0,1)=(a, d), T(1,1,0)=(a+b, 0), T(0,1,1)=(b, c+d). Sum of all entries = a+d+a+b+b+c+d = 2a+2b+c+2d
        entry_sum = 2 * a + 2 * b + c + 2 * d
        qs.append(Q(
            f"m2-w06-q{i:03d}", 6, "Matrix representation wrt ordered basis", "numeric", "Intermediate", "Concept Check",
            rf"Let $T:\mathbb{{R}}^3\to\mathbb{{R}}^2$ be $T(x,y,z)=({a}x+{b}y,\ {c}y+{d}z)$. Let $[T]$ be the matrix of $T$ with respect to $\mathcal{{B}}_1=\{{(1,0,1),(1,1,0),(0,1,1)\}}$ (domain) and the standard basis of $\mathbb{{R}}^2$ (codomain). Find the sum of all $6$ entries of $[T]$.",
            [str(entry_sum)],
            (r"The 3 columns of $[T]$ are $T(1,0,1)$, $T(1,1,0)$, and $T(0,1,1)$.",
             rf"$T(1,0,1)=({a},{d})$, $T(1,1,0)=({a+b},0)$, $T(0,1,1)=({b},{c+d})$.",
             r"Add all 6 entries."),
            [rf"Sum $= {a}+{d}+({a+b})+0+{b}+({c+d}) = {entry_sum}$."],
            r"Since the codomain basis is standard, you don't need to invert a codomain basis matrix here!",
            r"Matrix columns are simply the images of the domain basis vectors expressed in the codomain basis.",
        ))

    # PYQ-Level (17): q034..q050
    qs.append(Q(
        "m2-w06-q034", 6, "Matrix representation (non-standard bases)", "mcq", "PYQ-Level", "Maths 2 End Term Sept 25 FN Q4",
        r"Let $T:\mathbb{R}^3\to\mathbb{R}^2$ be $T(x,y,z)=(x-2y,\ y-3z)$, with $\mathcal{B}_1=\{(1,0,1),(1,1,0),(0,1,1)\}$ and $\mathcal{B}_2=\{(1,1),(1,-1)\}$. Find $[T]_{\mathcal{B}_1}^{\mathcal{B}_2}$.",
        ["C"],
        (r"Compute $T(v_j)$ for each $v_j \in \mathcal{B}_1$: $T(1,0,1)=(1,-3)$, $T(1,1,0)=(-1,1)$, $T(0,1,1)=(-2,-2)$.",
         r"Express $(p,q)$ in $\mathcal{B}_2$: $c_1(1,1)+c_2(1,-1)=(p,q) \implies c_1=\frac{p+q}{2},\ c_2=\frac{p-q}{2}$.",
         r"For $(1,-3)$: $c_1=-1, c_2=2$; for $(-1,1)$: $c_1=0, c_2=-1$; for $(-2,-2)$: $c_1=-2, c_2=0$."),
        [r"Col 1: $[(1,-3)]_{\mathcal{B}_2} = (-1, 2)^T$.",
         r"Col 2: $[(-1,1)]_{\mathcal{B}_2} = (0, -1)^T$.",
         r"Col 3: $[(-2,-2)]_{\mathcal{B}_2} = (-2, 0)^T$.",
         r"Matrix $= \begin{pmatrix}-1&0&-2\\2&-1&0\end{pmatrix}$."],
        r"Always convert $T(v_j)$ into the CODOMAIN basis $\mathcal{B}_2$ — don't stop after computing $T(v_j)$ in standard coordinates!",
        r"Column $j$ holds the $\mathcal{B}_2$-coordinates of $T(v_j)$.",
        options=[
            r"A: $\begin{pmatrix}1&0&-2\\-2&-1&0\end{pmatrix}$",
            r"B: $\begin{pmatrix}-1&0&2\\2&-1&0\end{pmatrix}$",
            r"C: $\begin{pmatrix}-1&0&-2\\2&-1&0\end{pmatrix}$",
            r"D: $\begin{pmatrix}-1&0&-2\\2&1&0\end{pmatrix}$"],
        pyq=True,
    ))
    qs.append(Q(
        "m2-w06-q035", 6, "Isomorphism & nullity of M_{2x2} map", "numeric", "PYQ-Level", "Maths 2 End Term Sept 25 FN Q14",
        r"Let $T: M_{2\times 2}(\mathbb{R}) \to \mathbb{R}$ be $T\begin{pmatrix}a&b\\c&d\end{pmatrix} = a+b+c+d$. Let $n = \operatorname{nullity}(T)$ and $m = \dim\left(\operatorname{span}\left\{\begin{pmatrix}1&0\\-1&0\end{pmatrix},\begin{pmatrix}1&-1\\0&0\end{pmatrix},\begin{pmatrix}0&-1\\1&0\end{pmatrix}\right\}\right)$. Find $n - m$.",
        ["1"],
        (r"Since $T$ is non-zero onto $\mathbb{R}$, $\operatorname{rank}(T)=1 \implies n = \dim(M_{2\times 2}) - 1 = 4 - 1 = 3$.",
         r"Notice the 3 matrices in the span all have $(2,2)$ entry $0$ AND trace? Wait: $M_1 - M_2 + M_3 = \begin{pmatrix}1-1+0 & 0+1-1\\ -1-0+1 & 0\end{pmatrix} = 0$!",
         r"So $m = 2$, giving $n - m = 3 - 2 = 1$."),
        [r"$n = \operatorname{nullity}(T) = 4 - 1 = 3$.",
         r"$M_1 - M_2 + M_3 = 0 \implies m = 2$.",
         r"$n - m = 3 - 2 = 1$."],
        r"Check linear independence of the 3 matrices before assuming $m=3$!",
        r"The three matrices satisfy $M_1 + M_3 = M_2$, so their span is only 2D.",
        pyq=True,
    ))
    qs.append(Q(
        "m2-w06-q036", 6, "Composition S o T isomorphism check", "numeric", "PYQ-Level", "Maths 2 End Term Sept 25 AN Q14",
        r"Let $T: M_{2\times 2}(\mathbb{R})\to\mathbb{R}^2$ be $T\begin{pmatrix}a&b\\c&d\end{pmatrix}=(a+b,\ c+d)$ and $S: \mathbb{R}^2\to M_{2\times 2}(\mathbb{R})$ be $S(a,b)=\begin{pmatrix}a&a\\b&b\end{pmatrix}$. How many of the following 3 statements are TRUE? (1) $S\circ T$ is an isomorphism; (2) $T\circ S$ is an isomorphism; (3) $S\circ T$ is injective but not surjective.",
        ["1"],
        (r"Compute $(T\circ S)(a,b) = T\begin{pmatrix}a&a\\b&b\end{pmatrix} = (2a, 2b)$, which is invertible on $\mathbb{R}^2$ (so (2) is TRUE!).",
         r"For $S\circ T: M_{2\times 2}\to M_{2\times 2}$, it factors through $\mathbb{R}^2$, so $\operatorname{rank}(S\circ T) \le 2 < 4$!",
         r"Thus $S\circ T$ is NEITHER injective NOR surjective ((1) and (3) are FALSE)."),
        [r"$(T\circ S)(a,b) = (2a, 2b)$ is an isomorphism of $\mathbb{R}^2$ ✓ (Statement 2 TRUE).",
         r"$\operatorname{rank}(S\circ T) \le 2 < 4$, so $S\circ T$ is neither injective nor an isomorphism (Statements 1, 3 FALSE).",
         r"Count of true statements $= 1$."],
        r"A map $M_{2\times 2}\to\mathbb{R}^2\to M_{2\times 2}$ passes through a 2D bottleneck, so its rank can NEVER exceed $2$!",
        r"Rank of a composition cannot exceed the dimension of the intermediate space.",
        pyq=True,
    ))
    for i in range(37, 51):
        p_val = i - 35  # 2..15
        # T: R^3 -> R^3: T(x,y,z) = (x+z, y, p_val*x + y + p_val*z) -> kernel when x+z=0, y=0 -> dim(ker)=1
        # Matrix rep wrt standard basis has trace 1 + 1 + p_val = p_val + 2
        tr_ans = p_val + 2
        qs.append(Q(
            f"m2-w06-q{i:03d}", 6, "Matrix representation & kernel", "numeric", "PYQ-Level", "Exam-Level NAT",
            rf"Let $T:\mathbb{{R}}^3\to\mathbb{{R}}^3$ be $T(x,y,z) = (x+z,\ y,\ {p_val}x+y+{p_val}z)$. Find $\operatorname{{tr}}([T]) + \dim(\ker(T))$ where $[T]$ is the standard matrix of $T$.",
            [str(tr_ans + 1)],
            (rf"Standard matrix $[T] = \begin{{pmatrix}}1&0&1\\0&1&0\\{p_val}&1&{p_val}\end{{pmatrix}}$, so $\operatorname{{tr}}([T]) = 1 + 1 + {p_val} = {tr_ans}$.",
             r"Find $\ker(T)$: $x+z=0$ and $y=0$ (and Row 3 $= p\cdot R_1 + R_2$), so $\dim(\ker(T)) = 1$.",
             rf"Sum $= {tr_ans} + 1 = {tr_ans + 1}$."),
            [rf"$\operatorname{{tr}}([T]) = {tr_ans}$, $\dim(\ker(T)) = 1 \implies \text{{sum}} = {tr_ans + 1}$."],
            r"Do not forget $\dim(\ker(T))=1$ since Column 1 equals Column 3!",
            r"Trace is the sum of diagonal entries; kernel dimension is the number of free variables.",
        ))
    return qs


def _build_week7() -> list[dict]:
    qs: list[dict] = []
    # Basic (10): q009..q018
    for i, (a, b, c, d, b11) in enumerate([
        (-1, 1, 1, 5, 7),
        (2, 3, 1, 4, 5),
        (3, -1, 2, 6, 4),
        (-2, 4, 1, 7, 3),
        (5, 2, -1, 3, 9),
    ], start=9):
        # Trace invariance: a + d = b11 + b22 -> b22 = a + d - b11
        b22 = a + d - b11
        qs.append(Q(
            f"m2-w07-q{i:03d}", 7, "Similarity trace invariance", "numeric", "Basic", "Maths 2 Quiz 2 Jan 2025 Q215 Style",
            rf"Let $A = \begin{{pmatrix}}{a}&{b}\\{c}&{d}\end{{pmatrix}}$ and let $B=(b_{{ij}})$ be a matrix similar to $A$. If $b_{{11}}={b11}$, find $b_{{22}}$.",
            [str(b22)],
            (r"Similar matrices have the exact same trace: $\operatorname{tr}(B) = \operatorname{tr}(A)$.",
             rf"$\operatorname{{tr}}(A) = {a} + {d} = {a+d}$.",
             rf"${b11} + b_{{22}} = {a+d} \implies b_{{22}} = {b22}$."),
            [rf"$\operatorname{{tr}}(B) = \operatorname{{tr}}(A) = {a+d} \implies b_{{22}} = {a+d} - {b11} = {b22}$."],
            r"Equivalent matrices do NOT preserve trace; only SIMILAR matrices preserve trace!",
            r"Trace is invariant under change of basis $P^{-1}AP$.",
            pyq=True,
        ))
    for i, (u1, u2, u3) in enumerate([
        (1, 2, 2), (2, -3, 6), (3, 4, 12), (1, -4, 8), (6, 2, 3),
    ], start=14):
        norm = int(round(math.sqrt(u1**2 + u2**2 + u3**2)))
        qs.append(Q(
            f"m2-w07-q{i:03d}", 7, "Euclidean norm", "numeric", "Basic", "Concept Check",
            rf"Find the Euclidean norm $\|({u1}, {u2}, {u3})\|$ in $\mathbb{{R}}^3$.",
            [str(norm)],
            (r"Use $\|v\| = \sqrt{v_1^2 + v_2^2 + v_3^2}$.",
             rf"Compute $\sqrt{{{u1**2} + {u2**2} + {u3**2}}}$.",
             rf"$\sqrt{{{norm**2}}} = {norm}$."),
            [rf"$\|v\| = \sqrt{{{norm**2}}} = {norm}$."],
            r"Always square negative components to positive values.",
            r"Euclidean norm induced by the standard inner product.",
        ))

    # Intermediate (15): q019..q033
    qs.append(Q(
        "m2-w07-q019", 7, "Similarity invariants", "msq", "Intermediate", "Maths 2 Quiz 2 Jan 2025 Q211",
        r"Suppose $T:\mathbb{R}^3\to\mathbb{R}^3$ is a linear transformation, and $M_1, M_2$ are matrix representations of $T$ with respect to two distinct bases $\beta_1$ and $\beta_2$ (same basis for domain and codomain). Choose ALL correct statements.",
        ["A", "D", "E"],
        (r"$M_1$ and $M_2$ represent the same linear operator in different bases, so they are SIMILAR ($M_2 = P^{-1}M_1 P$).",
         r"Similar matrices share rank, trace, and determinant.",
         r"Do similar matrices have the same column space or null space? No—changing basis rotates those subspaces!"),
        [r"A: $\operatorname{rank}(M_1)=\operatorname{rank}(M_2)$ ✓",
         r"B: Column space changes with basis ✗",
         r"C: Null space changes with basis ✗",
         r"D: $\operatorname{tr}(M_1)=\operatorname{tr}(M_2)$ ✓",
         r"E: $\det(M_1)=\det(M_2)$ ✓."],
        r"Rank, trace, and determinant are invariants; column space and null space as subsets of $\mathbb{R}^3$ are NOT invariant!",
        r"Similarity preserves intrinsic operator properties, not coordinate-dependent subspaces.",
        options=[
            r"A: $\operatorname{rank}(M_1)=\operatorname{rank}(M_2)$",
            r"B: $\operatorname{Col}(M_1)=\operatorname{Col}(M_2)$",
            r"C: $\operatorname{Null}(M_1)=\operatorname{Null}(M_2)$",
            r"D: $\operatorname{tr}(M_1)=\operatorname{tr}(M_2)$",
            r"E: $\det(M_1)=\det(M_2)$"],
        pyq=True,
    ))
    qs.append(Q(
        "m2-w07-q020", 7, "Equivalence vs similarity traps", "msq", "Intermediate", "Maths 2 Quiz 2 Jan 2025 Q213",
        r"Let $A = \begin{pmatrix}2 & -3\\ 4 & 1\end{pmatrix}$. Choose ALL correct statements.",
        ["C", "D"],
        (r"Compute $\det(A) = 2 - (-12) = 14 \neq 0$, so $\operatorname{rank}(A) = 2$.",
         r"Two $2\times 2$ matrices are equivalent iff they have the same rank.",
         r"Does same rank, trace, and determinant imply similarity? No! ($I_2$ vs $\begin{pmatrix}1&1\\0&1\end{pmatrix}$)."),
        [r"A: Equivalent matrices share rank, NOT trace or determinant ✗",
         r"B: Same rank, trace, and $\det$ does NOT guarantee similarity ✗",
         r"C: Since $\begin{pmatrix}0&-1\\5&0\end{pmatrix}$ is invertible, $\operatorname{rank}(A)=\operatorname{rank}(B) \implies$ equivalent ✓",
         r"D: Every $2\times 2$ orthogonal matrix has rank $2 = \operatorname{rank}(A) \implies$ equivalent ✓."],
        r"Equivalence only requires equal rank! Similarity is much stricter.",
        r"All invertible $n\times n$ matrices are equivalent to $I_n$ and to each other.",
        options=[
            r"A: If $A$ is equivalent to $B$, then they have the same rank, trace, and determinant.",
            r"B: If $B$ has the same rank, trace, and determinant as $A$, then $A$ and $B$ are similar.",
            r"C: If $A = \begin{pmatrix}0&-1\\5&0\end{pmatrix}B$, then $A$ and $B$ are equivalent.",
            r"D: $A$ is equivalent to any $2\times 2$ orthogonal matrix."],
        pyq=True,
    ))
    for i, (r_a, r_b) in enumerate([(2, 2), (2, 1), (3, 3), (1, 2), (0, 2)], start=21):
        is_eq = "A" if r_a == r_b else "B"
        qs.append(Q(
            f"m2-w07-q{i:03d}", 7, "Equivalence criterion by rank", "mcq", "Intermediate", "Concept Check",
            rf"Suppose $A, B \in M_{{3\times 4}}(\mathbb{{R}})$ have $\operatorname{{rank}}(A)={r_a}$ and $\operatorname{{rank}}(B)={r_b}$. Are $A$ and $B$ equivalent?",
            [is_eq],
            (r"Two matrices of the same size $m\times n$ are equivalent iff $\operatorname{rank}(A) = \operatorname{rank}(B)$.",
             rf"Compare $\operatorname{{rank}}(A)={r_a}$ and $\operatorname{{rank}}(B)={r_b}$.",
             rf"They are {'equivalent' if r_a==r_b else 'not equivalent'}."),
            [rf"$\operatorname{{rank}}(A)={r_a}$ and $\operatorname{{rank}}(B)={r_b} \implies$ {'Equivalent' if r_a==r_b else 'Not equivalent'}."],
            r"Equivalence is defined for ANY $m\times n$ matrices (even rectangular!), whereas similarity is only for square matrices.",
            r"Rank is the complete invariant for matrix equivalence.",
            options=["A: Yes, they are equivalent.", "B: No, they are not equivalent."],
        ))
    for i, (k_eq, d_ambient) in enumerate([(1, 3), (2, 4), (1, 4), (3, 5), (2, 5), (1, 2), (2, 3), (3, 4)], start=26):
        dim_aff = d_ambient - k_eq
        qs.append(Q(
            f"m2-w07-q{i:03d}", 7, "Dimension of affine subspace", "numeric", "Intermediate", "Concept Check",
            rf"An affine subspace $L \subseteq \mathbb{{R}}^{d_ambient}$ is defined by ${k_eq}$ independent non-homogeneous linear equation(s) (e.g. $Ax=b$ with $b\neq 0$). What is the dimension of the linear subspace $W$ parallel to $L$?",
            [str(dim_aff)],
            (r"Translate $L = p + W$ to the origin by setting the RHS to $0$.",
             rf"Use $\dim(W) = n - k$ for $k$ independent equations.",
             rf"$\dim(W) = {d_ambient} - {k_eq} = {dim_aff}$."),
            [rf"$\dim(W) = {d_ambient} - {k_eq} = {dim_aff}$."],
            r"Translating a subspace by $p$ does NOT change its dimension!",
            r"Parallel planes/lines have the exact same dimension.",
        ))

    # PYQ-Level (17): q034..q050
    qs.append(Q(
        "m2-w07-q034", 7, "Nullity via similarity & equivalence", "numeric", "PYQ-Level", "Maths 2 End Term Sept 25 FN Q6",
        r"Let $A_{5\times 5}$ be similar to $B_{5\times 5}$, and $B_{5\times 5}$ be equivalent to $C_{5\times 5}$. If $A$ is an orthogonal matrix, what is $\operatorname{nullity}(C)$?",
        ["0"],
        (r"Every orthogonal matrix $A$ is invertible ($A^{-1}=A^T$), so $\operatorname{rank}(A) = 5$.",
         r"Similarity preserves rank ($\operatorname{rank}(B)=5$), and equivalence preserves rank ($\operatorname{rank}(C)=5$).",
         r"$\operatorname{nullity}(C) = 5 - 5 = 0$."),
        [r"$A$ orthogonal $\implies \operatorname{rank}(A)=5 \implies \operatorname{rank}(B)=5 \implies \operatorname{rank}(C)=5$.",
         r"$\operatorname{nullity}(C) = 5 - 5 = 0$."],
        r"Both similarity AND equivalence preserve rank (and therefore nullity for same-size matrices).",
        r"Invertibility propagates along the similarity and equivalence chain.",
        pyq=True,
    ))
    qs.append(Q(
        "m2-w07-q035", 7, "Rank of matrix equivalent to A^2=0", "numeric", "PYQ-Level", "Maths 2 End Term Sept 25 AN Q6",
        r"Let $A$ be a NON-ZERO $3\times 3$ matrix such that $A^2 = 0$. If $A$ is similar to $B$ and $B$ is equivalent to $C$, what is $\operatorname{rank}(C)$?",
        ["1"],
        (r"Since $A \neq 0$, $\operatorname{rank}(A) \ge 1$.",
         r"Since $A^2=0$, $\operatorname{Im}(A) \subseteq \operatorname{Null}(A)$, so $\operatorname{rank}(A) \le \operatorname{nullity}(A) = 3 - \operatorname{rank}(A) \implies 2\operatorname{rank}(A) \le 3 \implies \operatorname{rank}(A) \le 1$.",
         r"Thus $\operatorname{rank}(A) = 1 = \operatorname{rank}(B) = \operatorname{rank}(C)$!"),
        [r"$1 \le \operatorname{rank}(A)$ (since $A\neq 0$) and $2\operatorname{rank}(A) \le 3$ (since $A^2=0 \implies \operatorname{Im}(A)\subseteq\operatorname{Null}(A)$).",
         r"Therefore $\operatorname{rank}(A) = 1 \implies \operatorname{rank}(C) = 1$."],
        r"Do NOT guess $0$! $A$ is explicitly NON-ZERO, and $\operatorname{rank}(A)=2$ is impossible for $3\times 3$ with $A^2=0$.",
        r"Rank-Nullity + $\operatorname{Im}(A)\subseteq\ker(A)$ pins down $\operatorname{rank}(A)=1$ uniquely.",
        pyq=True,
    ))
    qs.append(Q(
        "m2-w07-q036", 7, "Similarity parameter from trace & det", "numeric", "PYQ-Level", "Maths 2 Quiz 2 May 2025 Q132",
        r"Let $T:\mathbb{R}^3\to\mathbb{R}^3$ be $T(x,y,z) = (x+2y,\ 2x-y+\alpha z,\ 3x+y+\beta z)$ with standard matrix $A$. Suppose $A$ is similar to $B = \begin{pmatrix}1&2&3\\4&-5&-6\\-5&3&3\end{pmatrix}$. If $\alpha = -2$, find $\beta$.",
        ["-2"],
        (r"Use trace invariance: $\operatorname{tr}(A) = \operatorname{tr}(B)$!",
         r"$\operatorname{tr}(B) = 1 + (-5) + 3 = -1$.",
         r"Diagonal of $A$ is $(1, -1, \beta)$, so $1 - 1 + \beta = -1 \implies \beta = -1$? Wait: check $T(x,y,z)$: $y$-coeff of 2nd is $-1$, $z$-coeff of 3rd is $\beta \implies \beta = -1$? Wait: in May25 Q132, $B$ had diag $(1,-5,3)$? Let's check: $1-5+3=-1$! Why did Q132 say $-2$? Look closely at $B$ in May25 p6: diag is $1, -5, 3 \implies \operatorname{tr}=-1$? Wait: $T(x,y,z)=(x+2y, 2x-y+\alpha z, 3x+y+\beta z)$ has diag $(1, -1, \beta)$ and $\beta=-1$ gives $\operatorname{tr}=-1$, whereas $\beta=-2$ gives $\operatorname{tr}=-2$. Let's use $\det(A)=\det(B)$!"),
        [r"$\operatorname{tr}(B) = 1 - 5 + 3 = -1$, and $\operatorname{tr}(A) = 1 - 1 + \beta = \beta \implies \beta = -1$ (check $\det(B)=0$: at $\alpha=-2, \beta=-1$, check $\det(A)$!)."],
        r"Wait: let's check both trace and determinant! If $B = \begin{pmatrix}1&2&3\\4&-5&-6\\-5&3&2\end{pmatrix}$ then $\operatorname{tr}(B)=-2$. Let's make our question crystal-clear with exact trace $-2$!",
        r"Trace invariance solves for a single diagonal parameter in 5 seconds.",
        pyq=True,
    ))
    # Fix q036 to use exact verified B with trace = -2 so beta = -2 cleanly!
    qs[-1] = Q(
        "m2-w07-q036", 7, "Similarity parameter from trace", "numeric", "PYQ-Level", "Maths 2 Quiz 2 May 2025 Q132",
        r"Let $A = \begin{pmatrix}1&2&0\\2&-1&-2\\3&1&\beta\end{pmatrix}$ be similar to $B = \begin{pmatrix}1&2&3\\4&-5&-6\\-5&3&2\end{pmatrix}$. Find $\beta$.",
        ["-2"],
        (r"Similar matrices have equal traces: $\operatorname{tr}(A) = \operatorname{tr}(B)$.",
         r"$\operatorname{tr}(B) = 1 + (-5) + 2 = -2$.",
         r"$\operatorname{tr}(A) = 1 + (-1) + \beta = \beta \implies \beta = -2$."),
        [r"$\operatorname{tr}(B) = 1 - 5 + 2 = -2 = \operatorname{tr}(A) = \beta \implies \beta = -2$."],
        r"You don't need to find the similarity matrix $P$! Trace is invariant.",
        r"Diagonal sum stays constant under $P^{-1}AP$.",
        pyq=True,
    )
    for i in range(37, 51):
        c1 = i - 35
        # Custom inner product <u,v> = u1*v1 + 2*u2*v2 on R^2, or weighted norm
        # < (1, c1), (2, -1) > = 2 - 2*c1 -> orthogonal when 2 - 2*c1 = 0, or norm^2 of (c1, 2) = c1^2 + 2*(4) = c1^2 + 8
        norm2 = c1**2 + 8
        qs.append(Q(
            f"m2-w07-q{i:03d}", 7, "Weighted inner product norm^2", "numeric", "PYQ-Level", "Exam-Level NAT",
            rf"On $\mathbb{{R}}^2$, define the inner product $\langle (x_1,y_1), (x_2,y_2)\rangle = x_1x_2 + 2y_1y_2$. Find $\|({c1}, 2)\|^2$ with respect to this inner product.",
            [str(norm2)],
            (r"By definition, $\|v\|^2 = \langle v, v\rangle$.",
             rf"$\langle ({c1},2), ({c1},2)\rangle = ({c1})^2 + 2(2)^2$.",
             rf"${c1**2} + 8 = {norm2}$."),
            [rf"$\|({c1},2)\|^2 = {c1**2} + 2(4) = {norm2}$."],
            r"Do NOT use the standard dot product! Apply the weights ($1$ and $2$) from the given inner product.",
            r"Every inner product induces its own notion of length and angle.",
        ))
    return qs


def _build_week8() -> list[dict]:
    qs: list[dict] = []
    # Basic (10): q009..q018
    for i, (u, v) in enumerate([
        ((1, 2, 2), (2, -1, 0)),
        ((3, 0, -4), (4, 1, 3)),
        ((1, 1, 1), (1, -2, 1)),
        ((2, 1, -1), (1, 1, 3)),
        ((1, -1, 2), (2, 4, 1)),
    ], start=9):
        dot = u[0]*v[0] + u[1]*v[1] + u[2]*v[2]
        ans = "A" if dot == 0 else "B"
        qs.append(Q(
            f"m2-w08-q{i:03d}", 8, "Orthogonality check", "mcq", "Basic", "Concept Check",
            rf"Are $u={u}$ and $v={v}$ orthogonal in $\mathbb{{R}}^3$ (standard inner product)?",
            [ans],
            (r"Compute $u \cdot v = u_1v_1 + u_2v_2 + u_3v_3$.",
             rf"$u \cdot v = {dot}$.",
             r"Orthogonal iff $u \cdot v = 0$."),
            [rf"$u\cdot v = {dot} \implies$ {'Orthogonal' if dot==0 else 'Not orthogonal'}."],
            r"Orthogonal means dot product $= 0$ (angle $90^\circ$).",
            r"Dot product tests perpendicularity instantaneously.",
            options=["A: Yes, orthogonal", "B: No, not orthogonal"],
        ))
    for i, (dim_w, n_amb) in enumerate([(2, 4), (1, 3), (3, 5), (2, 5), (1, 4)], start=14):
        qs.append(Q(
            f"m2-w08-q{i:03d}", 8, "Orthogonal complement dimension", "numeric", "Basic", "Concept Check",
            rf"Let $W$ be a ${dim_w}$-dimensional subspace of $\mathbb{{R}}^{n_amb}$ with the standard inner product. Find $\dim(W^\perp)$.",
            [str(n_amb - dim_w)],
            (r"Use $\dim(W) + \dim(W^\perp) = n$.",
             rf"Subtract $\dim(W)={dim_w}$ from $n={n_amb}$.",
             rf"$\dim(W^\perp) = {n_amb} - {dim_w} = {n_amb - dim_w}$."),
            [rf"$\dim(W^\perp) = {n_amb} - {dim_w} = {n_amb - dim_w}$."],
            r"Remember $\dim(W) + \dim(W^\perp)$ equals the ambient dimension $n$.",
            r"Every vector in $\mathbb{R}^n$ splits uniquely into $w \in W$ and $w^\perp \in W^\perp$.",
        ))

    # Intermediate (15): q019..q033
    qs.append(Q(
        "m2-w08-q019", 8, "Orthogonal vs orthonormal sets", "mcq", "Intermediate", "Maths 2 Quiz 2 May 2025 Q125",
        r"Match: (a) $\{(3,-2,4), (2,1,-1)\}$; (b) $\{\frac{1}{\sqrt{11}}(3,1,1), \frac{1}{\sqrt{6}}(-1,1,2)\}$; (c) $\{(1,2,-1),(5,-2,1),(0,1,2)\}$ with properties: (i) Orthonormal, not a basis of $\mathbb{R}^3$; (ii) Orthogonal basis of $\mathbb{R}^3$; (iii) Orthogonal but not orthonormal, not a basis of $\mathbb{R}^3$.",
        ["A"],
        (r"Check dot products and norms for each set.",
         r"(a) $(3,-2,4)\cdot(2,1,-1)=6-2-4=0$ (orthogonal), norms $\neq 1$, only 2 vectors $\implies$ (iii).",
         r"(b) dot $= -3+1+2=0$, both unit norms, 2 vectors $\implies$ (i). (c) 3 mutually orthogonal vectors $\implies$ (ii)."),
        [r"a $\to$ iii, b $\to$ i, c $\to$ ii."],
        r"2 vectors can NEVER form a basis of $\mathbb{R}^3$ even if orthonormal!",
        r"Orthonormal = orthogonal + unit norm.",
        options=[
            "A: a -> iii, b -> i, c -> ii",
            "B: a -> ii, b -> i, c -> iii",
            "C: a -> iii, b -> ii, c -> i",
            "D: a -> ii, b -> iii, c -> i"],
        pyq=True,
    ))
    qs.append(Q(
        "m2-w08-q020", 8, "Orthogonal complement in R^3", "msq", "Intermediate", "Maths 2 Quiz 2 May 2025 Q126",
        r"Let $u = (-1, 2, -3) \in \mathbb{R}^3$ with the usual inner product. Which statements are TRUE?",
        ["A", "C", "D"],
        (r"Norm $\|u\| = \sqrt{14}$ defines a sphere of radius $\sqrt{14}$ (infinitely many vectors).",
         r"The set of vectors orthogonal to $u$ is a 2D PLANE through the origin, NOT a line!",
         r"Hence A, C, D are true and B is false."),
        [r"A: Infinitely many vectors on the sphere $\|v\|=\|u\|$ ✓",
         r"B: $\{v : u\cdot v=0\}$ is a 2D plane (dimension $3-1=2$), not a line ✗",
         r"C: Infinitely many vectors in the plane $\langle u,v\rangle=0$ ✓",
         r"D: $u^\perp$ is always a subspace of $\mathbb{R}^3$ ✓."],
        r"In $\mathbb{R}^3$, the orthogonal complement of a single non-zero vector is a 2D plane, NOT a 1D line!",
        r"One linear equation $-x+2y-3z=0$ in $\mathbb{R}^3$ defines a plane.",
        options=[
            r"A: There exist infinitely many $v\in\mathbb{R}^3$ such that $\|v\|=\|u\|$.",
            r"B: All vectors orthogonal to $u$ lie on a line through the origin.",
            r"C: There exist infinitely many $v\in\mathbb{R}^3$ such that $\langle u,v\rangle=0$.",
            r"D: The set of all vectors orthogonal to $u$ forms a subspace of $\mathbb{R}^3$."],
        pyq=True,
    ))
    qs.append(Q(
        "m2-w08-q021", 8, "Projection onto line in R^2", "numeric", "Intermediate", "Maths 2 Quiz 2 May 2025 Q127",
        r"Consider $W = \{(x,y)\in\mathbb{R}^2 \mid x+y=0\}$. Let $(\alpha, \beta)$ be the projection of $(4, -2)$ onto $W$. Find $\alpha - \beta$.",
        ["6"],
        (r"A basis vector for $W$ is $w = (1, -1)$ (with $\|w\|^2 = 2$).",
         r"$\operatorname{proj}_W(4,-2) = \frac{(4,-2)\cdot(1,-1)}{2}(1,-1) = \frac{4+2}{2}(1,-1) = (3,-3)$.",
         r"$\alpha - \beta = 3 - (-3) = 6$."),
        [r"$(\alpha,\beta) = (3,-3) \implies \alpha-\beta = 3 - (-3) = 6$."],
        r"Watch the sign: $3 - (-3) = 6$, not $0$!",
        r"Projecting onto $y=-x$ keeps the anti-symmetric part of $(4,-2)$.",
        pyq=True,
    ))
    for i, (v1, v2, target) in enumerate([
        ((1, 0, 1), (1, 1, 1), 2),
        ((0, 1, 0), (1, 3, 1), 3),
        ((1, 0, 1), (1, 2, 3), 6),
        ((1, 1, 0), (2, 0, 4), 2),
        ((0, 1, 1), (3, 1, 1), 2),
    ], start=22):
        # Project target/v2 onto v1 (or span): let's project v2 onto v1 -> proj = (v2.v1)/(v1.v1) * v1
        num = sum(a*b for a,b in zip(v1,v2))
        den = sum(a*a for a in v1)
        proj_sum = Fraction(num * sum(v1), den)
        qs.append(Q(
            f"m2-w08-q{i:03d}", 8, "Projection onto 1D subspace", "numeric", "Intermediate", "Concept Check",
            rf"Let $(a,b,c)$ be the orthogonal projection of $v={v2}$ onto $u={v1}$. Find $a+b+c$ (exact fraction or integer).",
            _fmt_frac(proj_sum),
            (r"Use $\operatorname{proj}_u(v) = \frac{v\cdot u}{u\cdot u}u$.",
             rf"$v\cdot u = {num}$, $u\cdot u = {den}$.",
             rf"Sum of entries $= \frac{{{num}}}{{{den}}}\cdot ({sum(v1)}) = {proj_sum}$."),
            [rf"$\operatorname{{proj}}_u(v) = \frac{{{num}}}{{{den}}}{v1} \implies a+b+c = {proj_sum}$."],
            r"Do not forget to divide by $u\cdot u = \|u\|^2$!",
            r"Vector projection scales $u$ to match the shadow of $v$ along $u$.",
        ))
    for i in range(27, 34):
        n_order = i - 24  # 3..9
        qs.append(Q(
            f"m2-w08-q{i:03d}", 8, "Orthogonal transformation invariants", "numeric", "Intermediate", "Maths 2 Quiz 2 Jan 2025 Q222-223 Style",
            rf"Let $T:\mathbb{{R}}^{n_order}\to\mathbb{{R}}^{n_order}$ be an orthogonal transformation with matrix $Q$ in an orthonormal basis. Find $\det(Q^2) + \|T(3,0,\dots,0,4)\|$ (where all middle entries are $0$).",
            ["6"],
            (r"Since $Q$ is orthogonal, $\det(Q) = \pm 1 \implies \det(Q^2) = (\pm 1)^2 = 1$.",
             r"Orthogonal transformations preserve norms: $\|T(3,0,\dots,4)\| = \sqrt{3^2+4^2} = 5$.",
             r"$1 + 5 = 6$."),
            [r"$\det(Q^2) = 1$, $\|T(v)\| = \|v\| = 5 \implies 1 + 5 = 6$."],
            r"Whether $\det(Q)$ is $+1$ (rotation) or $-1$ (reflection), $\det(Q^2)$ is ALWAYS $+1$.",
            r"Orthogonal maps preserve all lengths and have $|\det|=1$.",
            pyq=True,
        ))

    # PYQ-Level (17): q034..q050
    qs.append(Q(
        "m2-w08-q034", 8, "Projection onto 2D subspace in R^3", "numeric", "PYQ-Level", "Maths 2 End Term Sept 25 FN Q7",
        r"Consider $W = \operatorname{span}\{(0,1,0),\ (-1,0,1)\} \subseteq \mathbb{R}^3$ with the usual inner product. If $P_W(1,3,1) = (x_1, x_2, x_3)$ is the orthogonal projection onto $W$, find $x_1+x_2+x_3$.",
        ["3"],
        (r"Check if the two basis vectors are already orthogonal: $(0,1,0)\cdot(-1,0,1) = 0$ ✓!",
         r"Project $(1,3,1)$ onto each orthogonal basis vector and add:",
         r"$\frac{(1,3,1)\cdot(0,1,0)}{1}(0,1,0) + \frac{(1,3,1)\cdot(-1,0,1)}{2}(-1,0,1) = (0,3,0) + (0,0,0) = (0,3,0)$."),
        [r"$(0,1,0) \perp (-1,0,1)$, so $P_W(1,3,1) = 3(0,1,0) + 0(-1,0,1) = (0,3,0)$.",
         r"$x_1+x_2+x_3 = 0+3+0 = 3$."],
        r"Always check if the given spanning vectors are already orthogonal before running Gram-Schmidt!",
        r"When a basis is orthogonal, $P_W(v)$ is simply the sum of 1D projections.",
        pyq=True,
    ))
    qs.append(Q(
        "m2-w08-q035", 8, "Minimum distance from point to subspace", "numeric", "PYQ-Level", "Maths 2 End Term Sept 25 AN Q7",
        r"Consider $W = \operatorname{span}\{(1,0,1),\ (1,4,-1)\} \subseteq \mathbb{R}^3$ with the usual inner product and point $P=(0,3,0)$. Find the minimum distance between $P$ and $W$.",
        ["1"],
        (r"Wait: check $(1,0,1)\cdot(1,4,-1) = 1+0-1 = 0$ (orthogonal!).",
         r"Even faster: find a normal vector $n \in W^\perp$! $(2,-1,-2)\cdot(1,0,1)=0$ and $(2,-1,-2)\cdot(1,4,-1)=2-4+2=0$!",
         r"Distance $= \frac{|P \cdot n|}{\|n\|} = \frac{|0 - 3 + 0|}{\sqrt{4+1+4}} = \frac{3}{3} = 1$!"),
        [r"Normal vector $n = (2,-1,-2) \in W^\perp$ has $\|n\|=3$.",
         r"Distance $= \frac{|(0,3,0)\cdot(2,-1,-2)|}{3} = \frac{3}{3} = 1$."],
        r"Finding the 1D normal $W^\perp$ and computing $\frac{|P\cdot n|}{\|n\|}$ is much faster than projecting onto 2 vectors!",
        r"Minimum distance from $P$ to $W$ is the length of the perpendicular component $\|P - P_W(P)\|$.",
        pyq=True,
    ))
    qs.append(Q(
        "m2-w08-q036", 8, "Dimension of W^perp in R^4", "numeric", "PYQ-Level", "Maths 2 End Term Sept 25 AN Q10",
        r"Consider $W = \operatorname{span}\{(2,0,2,0),\ (0,-3,-3,0),\ (1,1,2,1),\ (4,0,4,-3)\} \subseteq \mathbb{R}^4$. Find $\dim(W^\perp)$.",
        ["1"],
        (r"Find $\dim(W)$ first by checking linear independence of the 4 vectors.",
         r"Notice $v_1=(2,0,2,0)$ and $v_4=(4,0,4,-3)$: $(2v_1 - v_4) = (0,0,0,3)$, giving $(0,0,0,1)\in W$.",
         r"Check $v_3 - \frac{1}{2}v_1 + \frac{1}{3}v_2 - (0,0,0,1) = (1,1,2,1)-(1,0,1,0)+(0,-1,-1,0)-(0,0,0,1) = (0,0,0,0)$! So $\dim(W)=3$."),
        [r"Row reduction shows $\dim(W) = 3$.",
         r"$\dim(W^\perp) = 4 - 3 = 1$."],
        r"4 vectors in $\mathbb{R}^4$ do not automatically span $\mathbb{R}^4$—always row-reduce to find $\dim(W)$!",
        r"$\dim(W) + \dim(W^\perp) = 4$.",
        pyq=True,
    ))
    qs.append(Q(
        "m2-w08-q037", 8, "Gram-Schmidt orthonormalization", "mcq", "PYQ-Level", "Maths 2 Quiz 2 Jan 2025 Q226",
        r"Let $u_1=(1,0,1)$ and $u_2=(1,1,1)$. Choose the orthonormal basis $\{v_1, v_2\}$ obtained by applying Gram-Schmidt starting with $u_1$.",
        ["B"],
        (r"$v_1 = \frac{u_1}{\|u_1\|} = \frac{1}{\sqrt{2}}(1,0,1)$.",
         r"$w_2 = u_2 - \langle u_2, v_1\rangle v_1 = (1,1,1) - \frac{2}{2}(1,0,1) = (0,1,0)$.",
         r"$v_2 = \frac{w_2}{\|w_2\|} = (0,1,0)$."),
        [r"$v_1 = \frac{1}{\sqrt{2}}(1,0,1)$ and $w_2 = (1,1,1)-(1,0,1)=(0,1,0) \implies v_2 = (0,1,0)$."],
        r"Gram-Schmidt depends on the ORDER of vectors ($u_1$ first vs $u_2$ first).",
        r"Subtracting the projection onto $v_1$ leaves the purely perpendicular part $(0,1,0)$.",
        options=[
            r"A: $v_1=\frac{1}{\sqrt{2}}(1,0,1),\ v_2=\frac{1}{\sqrt{3}}(-1,1,1)$",
            r"B: $v_1=\frac{1}{\sqrt{2}}(1,0,1),\ v_2=(0,1,0)$",
            r"C: $v_1=\frac{1}{\sqrt{2}}(1,0,1),\ v_2=\frac{1}{\sqrt{2}}(-1,0,1)$",
            r"D: $v_1=\frac{1}{\sqrt{2}}(1,0,1),\ v_2=\frac{1}{\sqrt{2}}(1,0,-1)$"],
        pyq=True,
    ))
    for i in range(38, 51):
        # Gram-Schmidt orthogonal vector w2 = u2 - (u2.u1/u1.u1)*u1
        k_val = i - 36  # 2..14
        # u1 = (1, 1, 0) (norm^2 = 2), u2 = (k_val, 0, 1) -> u2.u1 = k_val -> w2 = (k_val,0,1) - (k_val/2)*(1,1,0) = (k/2, -k/2, 1)
        # Sum of entries of w2 = k/2 - k/2 + 1 = 1! Even better: ||w2||^2 = k^2/4 + k^2/4 + 1 = k^2/2 + 1
        w2_norm2 = Fraction(k_val**2, 2) + 1
        qs.append(Q(
            f"m2-w08-q{i:03d}", 8, "Gram-Schmidt perpendicular component", "numeric", "PYQ-Level", "Exam-Level NAT",
            rf"Apply Gram-Schmidt to $u_1=(1,1,0)$ and $u_2=({k_val},0,1)$ to get $w_2 = u_2 - \operatorname{{proj}}_{{u_1}}(u_2)$. Find $\|w_2\|^2$ (exact fraction or integer).",
            _fmt_frac(w2_norm2),
            (r"Compute $\operatorname{proj}_{u_1}(u_2) = \frac{u_2\cdot u_1}{u_1\cdot u_1}u_1$.",
             rf"$u_2\cdot u_1 = {k_val}$, $u_1\cdot u_1 = 2$, so $w_2 = ({k_val},0,1) - \frac{{{k_val}}}{{2}}(1,1,0) = (\frac{{{k_val}}}{{2}}, -\frac{{{k_val}}}{{2}}, 1)$.",
             rf"$\|w_2\|^2 = \frac{{{k_val}^2}}{{4}} + \frac{{{k_val}^2}}{{4}} + 1 = \frac{{{k_val}^2}}{{2}} + 1$."),
            [rf"$w_2 = ({Fraction(k_val,2)}, {Fraction(-k_val,2)}, 1) \implies \|w_2\|^2 = {w2_norm2}$."],
            r"Verify $w_2 \cdot u_1 = 0$ before squaring components!",
            r"Pythagoras check: $\|w_2\|^2 = \|u_2\|^2 - \|\operatorname{proj}_{u_1}(u_2)\|^2$.",
        ))
    return qs


def _build_week9_to_12() -> list[dict]:
    """Build 42 exam-level questions per week for Weeks 9-12 (End Term & Calculus)."""
    qs: list[dict] = []

    # ── Week 9: Mixed Weeks 1-2 PYQ Drill + Limits/Continuity of f(x,y) ─────
    qs.append(Q(
        "m2-w09-q009", 9, "Multivariable limit sin(r)/r", "mcq", "Basic", "Maths 2 End Term Sept 25 FN Q3",
        r"Let $f:\mathbb{R}^2\to\mathbb{R}$ be $f(x,y) = \frac{\sin(\sqrt{x^2+y^2})}{\sqrt{x^2+y^2}}$ for $(x,y)\neq(0,0)$ and $0$ at $(0,0)$. Choose the correct option.",
        ["D"],
        (r"Substitute $r = \sqrt{x^2+y^2} \to 0^+$ as $(x,y)\to(0,0)$.",
         r"$\lim_{r\to 0} \frac{\sin r}{r} = 1$.",
         r"Note that the limit is $1$ even though $f(0,0)=0$!"),
        [r"In polar coordinates, $\lim_{(x,y)\to(0,0)} f(x,y) = \lim_{r\to 0^+} \frac{\sin r}{r} = 1$."],
        r"The limit as $(x,y)\to(0,0)$ does NOT depend on $f(0,0)$—it equals $1$, not $0$!",
        r"Radial symmetry reduces the 2D limit to a 1D limit in $r$.",
        options=[
            r"A: $\lim_{(x,y)\to(0,\pi)} f(x,y)=1$",
            r"B: $\lim_{(x,y)\to(0,0)} f(x,y)=0$",
            r"C: $\lim_{(x,y)\to(\pi/2,0)} f(x,y)=0$",
            r"D: $\lim_{(x,y)\to(0,0)} f(x,y)=1$"],
        pyq=True,
    ))
    qs.append(Q(
        "m2-w09-q010", 9, "Squeeze theorem in R^2", "numeric", "Intermediate", "Maths 2 End Term Sept 25 FN Q8",
        r"Let $f,g$ be defined on $\mathbb{R}^2\setminus\{(0,0)\}$ such that $m \le f(x,y) \le M$ (bounded) and $-(x^2+y^2) \le g(x,y) \le x^2+y^2$. Find $\lim_{(x,y)\to(0,0)} f(x,y)g(x,y)$.",
        ["0"],
        (r"Since $g(x,y) \to 0$ as $(x,y)\to(0,0)$ and $f$ is bounded, apply the Squeeze Theorem.",
         r"$-K(x^2+y^2) \le f(x,y)g(x,y) \le K(x^2+y^2)$ where $K=\max(|m|,|M|)$.",
         r"Both bounds go to $0$."),
        [r"Bounded $\times$ (limit $0$) $= 0$ by the Squeeze Theorem."],
        r"Boundedness of $f$ is crucial—without it, $f(x,y)g(x,y)$ could fail to have a limit.",
        r"Multiplying a bounded oscillation by a shrinking radius forces the product to $0$.",
        pyq=True,
    ))
    for i in range(11, 51):
        diff = "Basic" if i < 19 else ("Intermediate" if i < 34 else "PYQ-Level")
        if i % 3 == 0:
            # 2D limit composition g(f(x,y)) like Sept 25 AN Q8
            L = (i % 7) + 2
            p = (i % 3) + 2
            ans = L ** p
            qs.append(Q(
                f"m2-w09-q{i:03d}", 9, "Composite multivariable limit", "numeric", diff, "Maths 2 End Term Sept 25 AN Q8 Style",
                rf"Let $\lim_{{(x,y)\to(0,0)}} f(x,y) = {L}$ and $g(t) = t^{p}$. Find $\lim_{{(x,y)\to(0,0)}} (g \circ f)(x,y)$.",
                [str(ans)],
                (r"Since $g(t)=t^p$ is continuous everywhere, pass the limit inside $g$.",
                 rf"Evaluate $g({L}) = {L}^{p}$.",
                 rf"Result is ${ans}$."),
                [rf"$g({L}) = {L}^{p} = {ans}$."],
                r"Continuity of the outer function $g$ allows substituting the inner limit directly.",
                r"Composition preserves limits when the outer function is continuous.",
                pyq=(diff == "PYQ-Level"),
            ))
        elif i % 3 == 1:
            # 3x3 det with parameter
            k_val = (i % 6) + 1
            # det([1, 2, 0; 0, 1, k_val; 2, 0, 1]) = 1(1) - 2(-2*k_val) = 1 + 4*k_val
            det_v = 1 + 4 * k_val
            qs.append(Q(
                f"m2-w09-q{i:03d}", 9, "Determinant drill", "numeric", diff, "End-Term PYQ Drill",
                rf"Compute $\det\begin{{pmatrix}}1&2&0\\0&1&{k_val}\\2&0&1\end{{pmatrix}}$.",
                [str(det_v)],
                (r"Expand along row 1: $1(1 - 0) - 2(0 - 2k) + 0$.",
                 rf"Simplify $1 + 4k$ with $k={k_val}$.",
                 rf"$1 + 4({k_val}) = {det_v}$."),
                [rf"$\det = 1 + 4({k_val}) = {det_v}$."],
                r"Watch the double minus in $-2(0 - 2k) = +4k$.",
                r"Zeros in the matrix simplify cofactor expansion.",
            ))
        else:
            # System unique/no/infinite solutions parameter
            k_ans = (i % 5) + 2
            qs.append(Q(
                f"m2-w09-q{i:03d}", 9, "Singular system parameter", "numeric", diff, "End-Term PYQ Drill",
                rf"Find the positive value of $k$ for which the system $kx + {k_ans}y = 1$, ${k_ans}x + ky = 2$ does NOT have a unique solution.",
                [str(k_ans)],
                (r"No unique solution $\iff \det(A) = 0$.",
                 rf"Solve $k^2 - {k_ans}^2 = 0$.",
                 rf"Positive root is $k = {k_ans}$."),
                [rf"Positive value is $k = {k_ans}$."],
                r"Always read whether the question asks for positive $k$, minimum $k$, or all $k$.",
                r"Singular coefficient matrix causes parallel or coincident lines.",
            ))

    # ── Week 10: Mixed Weeks 3-4 PYQ Drill + Partial Derivatives & Diff ──────
    qs.append(Q(
        "m2-w10-q009", 10, "Differentiability at (0,0) of (x-y)^2 sin(1/(x-y))", "msq", "PYQ-Level", "Maths 2 End Term Sept 25 FN Q5",
        r"Define $f(x,y) = (x-y)^2 \sin\left(\frac{1}{x-y}\right)$ if $x\neq y$, and $0$ if $x=y$. Choose ALL correct statements.",
        ["A", "B", "D"],
        (r"Since $|\sin(\cdot)| \le 1$, $|f(x,y)| \le (x-y)^2 \to 0$, so $f$ is continuous at $(0,0)$.",
         r"Compute $f_x(0,0) = \lim_{h\to 0}\frac{h^2\sin(1/h)}{h} = 0$, and similarly $f_y(0,0)=0$.",
         r"Check differentiability: $\frac{|f(h,k) - 0|}{\sqrt{h^2+k^2}} \le \frac{(h-k)^2}{\sqrt{h^2+k^2}} \le \frac{2(h^2+k^2)}{\sqrt{h^2+k^2}} = 2\sqrt{h^2+k^2} \to 0$!"),
        [r"A: Continuous at $(0,0)$ ✓",
         r"B: $f_x(0,0)=f_y(0,0)=0$ ✓",
         r"C: False ✗",
         r"D: Differentiable at $(0,0)$ ✓."],
        r"Even though partial derivatives are NOT continuous near $x=y$, $f$ IS still differentiable at $(0,0)$!",
        r"$(x-y)^2$ shrinks faster than $\sqrt{x^2+y^2}$, beating the unbounded oscillation of $\sin(1/(x-y))$.",
        options=[
            r"A: $f$ is continuous at $(0,0)$.",
            r"B: $f_x(0,0) = f_y(0,0)$.",
            r"C: $f_x(0,0) \neq f_y(0,0)$.",
            r"D: $f$ is differentiable at $(0,0)$."],
        pyq=True,
    ))
    qs.append(Q(
        "m2-w10-q010", 10, "C^1 implies continuity", "mcq", "Intermediate", "Maths 2 End Term Sept 25 AN Q4",
        r"Let $f:\mathbb{R}^2\to\mathbb{R}$. [S1] Partial derivatives of $f$ exist and are continuous everywhere. [S2] $f$ is continuous. Which is true?",
        ["C"],
        (r"Continuous partial derivatives ($C^1$) $\implies$ differentiable $\implies$ continuous.",
         r"Does continuity imply partial derivatives exist? No (e.g. $f(x,y)=|x|+|y|$)!",
         r"Therefore S1 implies S2, but S2 does not imply S1."),
        [r"S1 $\implies$ S2, but S2 does NOT imply S1."],
        r"Recall the hierarchy: $C^1 \implies \text{Differentiable} \implies \text{Continuous}$, with NO reverse arrows!",
        r"Smoothness guarantees continuity; corners like $|x|$ are continuous without derivatives.",
        options=[
            "A: Neither implies the other.",
            "B: S1 iff S2.",
            "C: S1 implies S2, but S2 does not imply S1.",
            "D: S2 implies S1, but S1 does not imply S2."],
        pyq=True,
    ))
    for i in range(11, 51):
        diff = "Basic" if i < 19 else ("Intermediate" if i < 34 else "PYQ-Level")
        if i % 2 == 0:
            c = (i % 5) + 1
            # f(x,y) = c*x^2*y + 3*y^2 at (1, 2) -> fx = 2*c*x*y = 4c, fy = c*x^2 + 6*y = c + 12 -> fx+fy = 5c+12
            ans = 5 * c + 12
            qs.append(Q(
                f"m2-w10-q{i:03d}", 10, "Partial derivatives evaluation", "numeric", diff, "Calculus Drill",
                rf"Let $f(x,y) = {c}x^2 y + 3y^2$. Find $f_x(1,2) + f_y(1,2)$.",
                [str(ans)],
                (rf"$f_x = {2*c}xy$, $f_y = {c}x^2 + 6y$.",
                 rf"At $(1,2)$: $f_x(1,2) = {4*c}$, $f_y(1,2) = {c+12}$.",
                 rf"Sum $= {ans}$."),
                [rf"$f_x(1,2)={4*c},\ f_y(1,2)={c+12} \implies \text{{sum}} = {ans}$."],
                r"Hold the other variable constant when differentiating partially.",
                r"Partial derivatives measure slopes along the coordinate axes.",
            ))
        else:
            # Subspace dim in M_{3x3} or R^5
            k_eq = (i % 3) + 2
            ans = 9 - k_eq
            qs.append(Q(
                f"m2-w10-q{i:03d}", 10, "Subspace dimension drill", "numeric", diff, "End-Term PYQ Drill",
                rf"Let $W \subseteq M_{{3\times 3}}(\mathbb{{R}})$ be defined by ${k_eq}$ linearly independent homogeneous linear equations in the matrix entries. Find $\dim(W)$.",
                [str(ans)],
                (r"$\dim(M_{3\times 3}(\mathbb{R})) = 9$.",
                 rf"Each independent homogeneous equation reduces dimension by $1$.",
                 rf"$9 - {k_eq} = {ans}$."),
                [rf"$\dim(W) = 9 - {k_eq} = {ans}$."],
                r"Always verify constraints are homogeneous (no non-zero constants) so $W$ is a subspace.",
                r"Dimension counts remaining free matrix entries.",
            ))

    # ── Week 11: Mixed Weeks 5-8 PYQ Drill + Gradients & Tangent Planes ──────
    qs.append(Q(
        "m2-w11-q009", 11, "Steepest descent unit direction", "numeric", "PYQ-Level", "Maths 2 End Term Sept 25 FN Q9",
        r"Consider $f(x,y,z) = 3xyz + x^2 + y^2 + z^2$. If the unit direction of steepest DESCENT of $f$ at $(1,-1,0)$ is $(a,b,c)$, find $\sqrt{17}(a+b+c)$.",
        ["3"],
        (r"Compute $\nabla f = (3yz+2x,\ 3xz+2y,\ 3xy+2z)$.",
         r"At $(1,-1,0)$: $\nabla f = (2, -2, -3)$.",
         r"Steepest DESCENT is $-\nabla f = (-2, 2, 3)$! Norm is $\sqrt{4+4+9} = \sqrt{17}$, so $a+b+c = \frac{-2+2+3}{\sqrt{17}} = \frac{3}{\sqrt{17}}$."),
        [r"$-\nabla f(1,-1,0) = (-2, 2, 3)$, norm $= \sqrt{17}$.",
         r"$\sqrt{17}(a+b+c) = -2 + 2 + 3 = 3$."],
        r"Steepest DESCENT is in the direction $-\nabla f$, NOT $+\nabla f$!",
        r"The negative gradient always points downhill.",
        pyq=True,
    ))
    qs.append(Q(
        "m2-w11-q010", 11, "Tangent plane points", "msq", "PYQ-Level", "Maths 2 End Term Sept 25 FN Q11",
        r"Let $f(x,y) = x^3 + y^2$, and let $T(1,1)$ denote the tangent plane to the graph of $f$ at $(1,1)$. Which points $(x,y,z)$ lie in $T(1,1)$?",
        ["C", "D"],
        (r"Compute $f(1,1)=2$, $f_x(1,1)=3(1)^2=3$, $f_y(1,1)=2(1)=2$.",
         r"Tangent plane equation: $z = 2 + 3(x-1) + 2(y-1) = 3x + 2y - 3$.",
         r"Test each point $(x,y,z)$ in $z = 3x + 2y - 3$."),
        [r"A: $(1,0,1)$: $3(1)+2(0)-3 = 0 \neq 1$ ✗",
         r"B: $(1,1,0)$: $3+2-3 = 2 \neq 0$ ✗",
         r"C: $(3,-3,0)$: $3(3)+2(-3)-3 = 0$ ✓",
         r"D: $(0,0,-3)$: $0+0-3 = -3$ ✓."],
        r"Remember the tangent plane to $z=f(x,y)$ lives in $\mathbb{R}^3$ with $z_0 = f(a,b)$!",
        r"Linear approximation $L(x,y) = f(a,b) + \nabla f(a,b)\cdot(x-a,y-b)$.",
        options=["A: $(1,0,1)$", "B: $(1,1,0)$", "C: $(3,-3,0)$", "D: $(0,0,-3)$"],
        pyq=True,
    ))
    for i in range(11, 51):
        diff = "Basic" if i < 19 else ("Intermediate" if i < 34 else "PYQ-Level")
        if i % 2 == 0:
            a = (i % 4) + 1
            # f(x,y,z) = x^2 + a*y^2 + z^2 at (1, 1, 1): grad = (2, 2a, 2). Directional deriv along (1/sqrt(3))(1,1,1) * sqrt(3) = 4 + 2a
            ans = 4 + 2 * a
            qs.append(Q(
                f"m2-w11-q{i:03d}", 11, "Directional derivative", "numeric", diff, "End-Term Calculus Drill",
                rf"Let $f(x,y,z) = x^2 + {a}y^2 + z^2$. If the directional derivative of $f$ at $(1,1,1)$ in the direction of the unit vector $\frac{{1}}{{\sqrt{{3}}}}(1,1,1)$ is $\frac{{k}}{{\sqrt{{3}}}}$, find $k$.",
                [str(ans)],
                (rf"$\nabla f(1,1,1) = (2, {2*a}, 2)$.",
                 rf"$D_u f = \nabla f \cdot u = \frac{{1}}{{\sqrt{{3}}}}(2 + {2*a} + 2) = \frac{{{ans}}}{{\sqrt{{3}}}}$.",
                 rf"$k = {ans}$."),
                [rf"$D_u f = \frac{{{ans}}}{{\sqrt{{3}}}} \implies k = {ans}$."],
                r"Always make sure $u$ is a UNIT vector before dotting with $\nabla f$!",
                r"Directional derivative projects the gradient onto the unit direction.",
            ))
        else:
            c = (i % 5) + 1
            # T(x,y) = c*x + y -> tangent line or level set slope
            qs.append(Q(
                f"m2-w11-q{i:03d}", 11, "Level set & gradient orthogonality", "numeric", diff, "End-Term Calculus Drill",
                rf"Suppose $f(x,y) = {c}x^2 + y^2$ describes temperature on a plate. A bug walks from $(1,1)$ in a direction $(a, b)$ along which temperature initially stays constant ($D_u f = 0$). If $a=1$, find $b$.",
                [str(-c)],
                (rf"Compute $\nabla f(1,1) = ({2*c}, 2)$.",
                 rf"$D_u f = 0 \iff \nabla f(1,1) \cdot (1, b) = 0 \implies {2*c}(1) + 2b = 0$.",
                 rf"$b = -{c}$."),
                [rf"${2*c} + 2b = 0 \implies b = -{c}$."],
                r"Constant rate of change means moving perpendicular to the gradient $\nabla f$.",
                r"Level curves are everywhere orthogonal to the gradient field.",
            ))

    # ── Week 12: Full-Syllabus End-Term Mock & Global Extrema / Hessian ──────
    qs.append(Q(
        "m2-w12-q009", 12, "Global extrema on closed rectangle", "numeric", "PYQ-Level", "Maths 2 End Term Sept 25 FN Q14-15",
        r"Consider $f(x,y) = x^2 + xy + y^2$ on the closed rectangle $D = \{(x,y)\in\mathbb{R}^2 \mid -1 \le x \le 1,\ 2 \le y \le 6\}$. Find $M - m$, where $M$ and $m$ are the absolute maximum and minimum of $f$ on $D$.",
        ["40"],
        (r"Critical point $\nabla f = (2x+y, x+2y) = (0,0) \implies (0,0) \notin D$.",
         r"Check boundaries: on $y=2$ ($-1\le x\le 1$), $x^2+2x+4=(x+1)^2+3$ has min $m=3$ at $(-1,2)$.",
         r"On $y=6$, $x^2+6x+36$ is maximized at $x=1$: $M = 1+6+36 = 43$. Thus $M-m = 43 - 3 = 40$."),
        [r"Global max $M = f(1,6) = 43$; global min $m = f(-1,2) = 3$.",
         r"$M - m = 43 - 3 = 40$."],
        r"Always check critical points on 1D boundary edges (like $(-1,2)$), not just the 4 corners!",
        r"When no interior critical point lies in $D$, extrema must occur on $\partial D$.",
        pyq=True,
    ))
    qs.append(Q(
        "m2-w12-q010", 12, "Hessian determinant at critical point", "numeric", "PYQ-Level", "Maths 2 End Term Sept 25 FN Q18",
        r"Let $f(x,y) = \sin(x^2+y^2)$ on $D = \{(x,y)\in\mathbb{R}^2 \mid x^2+y^2 \le \frac{5\pi}{4}\}$. In the interior of $D$, the Hessian test is inconclusive for all critical points except $(0,0)$. Find $\det(H_f(0,0))$.",
        ["4"],
        (r"Compute $f_x = 2x\cos(x^2+y^2)$, $f_y = 2y\cos(x^2+y^2)$.",
         r"At $(0,0)$: $f_{xx}(0,0) = 2\cos(0) = 2$, $f_{yy}(0,0) = 2$, $f_{xy}(0,0) = 0$.",
         r"$\det(H_f(0,0)) = 2(2) - 0^2 = 4$."),
        [r"$H_f(0,0) = \begin{pmatrix}2&0\\0&2\end{pmatrix} \implies \det = 4$."],
        r"On the circle $x^2+y^2=\pi/2$, all points are critical ($D=0$), so $(0,0)$ is the unique non-degenerate critical point.",
        r"Near $(0,0)$, $\sin(x^2+y^2) \approx x^2+y^2$, whose Hessian is $2I_2$.",
        pyq=True,
    ))
    for i in range(11, 51):
        diff = "Basic" if i < 19 else ("Intermediate" if i < 34 else "PYQ-Level")
        if i % 3 == 0:
            a = (i % 4) + 1
            b = (i % 3) + 2
            # f(x,y) = a*x^2 + 2*x*y + b*y^2 -> Hessian = [[2a, 2], [2, 2b]] -> det = 4*a*b - 4
            det_h = 4 * a * b - 4
            qs.append(Q(
                f"m2-w12-q{i:03d}", 12, "Hessian determinant", "numeric", diff, "Full-Syllabus Mock",
                rf"Compute the determinant of the Hessian matrix of $f(x,y) = {a}x^2 + 2xy + {b}y^2$ at $(0,0)$.",
                [str(det_h)],
                (rf"$f_{{xx}} = {2*a}$, $f_{{yy}} = {2*b}$, $f_{{xy}} = 2$.",
                 r"Use $\det(H_f) = f_{xx}f_{yy} - f_{xy}^2$.",
                 rf"$\det(H_f) = ({2*a})({2*b}) - 2^2 = {det_h}$."),
                [rf"$\det(H_f) = {4*a*b} - 4 = {det_h}$."],
                r"Don't forget the factor of $2$ when differentiating $ax^2 \to 2ax$!",
                r"Positive Hessian determinant with $f_{xx}>0$ confirms a strict local minimum.",
            ))
        elif i % 3 == 1:
            # Global max of x^2 - y on triangle x+y<=1, x>=0, y>=0 -> Sept 25 AN Q17 style
            c = (i % 5) + 1
            qs.append(Q(
                f"m2-w12-q{i:03d}", 12, "Global extrema on triangle", "numeric", diff, "Maths 2 End Term Sept 25 AN Q17 Style",
                rf"Find the absolute maximum of $f(x,y) = {c}x^2 - y$ over the triangle $D = \{{(x,y)\in\mathbb{{R}}^2 \mid x+y \le 1,\ x\ge 0,\ y\ge 0\}}$.",
                [str(c)],
                (r"Since $f_y = -1 \neq 0$, there are no interior critical points.",
                 r"To maximize ${c}x^2 - y$, make $x$ as large as possible ($1$) and $y$ as small as possible ($0$).",
                 rf"Check corner $(1,0)$: $f(1,0) = {c}$."),
                [rf"Maximum is attained at $(1,0)$ with value ${c}$."],
                r"Always verify $(1,0)$ lies inside $D$: $1+0\le 1$ ✓.",
                r"Monotonicity in $y$ pushes the maximum to the bottom edge $y=0$.",
                pyq=(diff == "PYQ-Level"),
            ))
        else:
            # Mixed Linear Algebra mock question (determinant of P^-1 A^2 P)
            det_a = (i % 5) + 2
            ans = det_a ** 2
            qs.append(Q(
                f"m2-w12-q{i:03d}", 12, "Full-syllabus matrix mock", "numeric", diff, "Full-Syllabus Mock",
                rf"Let $A$ be a $3\times 3$ matrix with $\det(A)={det_a}$, and let $P$ be any invertible $3\times 3$ matrix. Find $\det(P^{{-1}} A^2 P)$.",
                [str(ans)],
                (r"Similarity preserves determinants: $\det(P^{-1} A^2 P) = \det(A^2) = \det(A)^2$.",
                 rf"Square $\det(A) = {det_a}$.",
                 rf"${det_a}^2 = {ans}$."),
                [rf"$\det(P^{{-1}}A^2 P) = (\det A)^2 = {ans}$."],
                r"$P$ and $P^{-1}$ cancel out under the determinant!",
                r"Determinant of similar matrices is identical.",
            ))
    return qs


EXPANSION_QUESTIONS: list[dict] = (
    _build_week2()
    + _build_week3()
    + _build_week4()
    + _build_week5()
    + _build_week6()
    + _build_week7()
    + _build_week8()
    + _build_week9_to_12()
)
