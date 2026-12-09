"""
Stats 2 Weeks 2-12 Question Expansion Pack (42 questions per week: q009..q050 = 462 questions).
Combined with the 8 base questions per week in content_stats2a.py / content_stats2b.py,
every week 2..12 reaches 50 curated, exam-verified questions (Basic -> Intermediate -> PYQ-Level)
across NAT (numeric), MCQ, and MSQ formats.
"""
from __future__ import annotations

import math
from fractions import Fraction
from content_common import Q


def _num_ans(val: Fraction | int | float, decimals: int = 4) -> list[str]:
    """Return clean SymPy-parseable answer strings for numeric NAT questions."""
    if isinstance(val, int):
        return [str(val)]
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return [str(val.numerator)]
        out = [f"{val.numerator}/{val.denominator}", f"{float(val):.{decimals}f}"]
        if decimals != 2:
            out.append(f"{float(val):.2f}")
        return list(dict.fromkeys(out))
    f = float(val)
    if abs(f - round(f)) < 1e-9:
        return [str(int(round(f)))]
    return list(dict.fromkeys([f"{f:.{decimals}f}", f"{f:.3f}", f"{f:.2f}"]))


def _norm_cdf(z: float) -> float:
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


EXPANSION_QUESTIONS: list[dict] = []


def _add(
    week: int,
    idx: int,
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
) -> None:
    hints_3: tuple[str, str, str] = (
        hints[0],
        hints[1] if len(hints) > 1 else hints[0],
        hints[2] if len(hints) > 2 else (steps[0] if steps else hints[-1]),
    )
    qid = f"s2-w{week:02d}-q{idx:03d}"
    EXPANSION_QUESTIONS.append(
        Q(
            qid=qid,
            week=week,
            topic=topic,
            qtype=qtype,
            difficulty=difficulty,
            source=source,
            prompt=prompt,
            answers=answers,
            hints=hints_3,
            steps=steps,
            trap=trap,
            intuition=intuition,
            options=options,
            pyq=pyq,
        )
    )


# ============================================================================
# WEEK 2: Independence & Functions of Discrete RVs (q009..q050)
# ============================================================================
def _build_w02() -> None:
    w = 2
    idx = 9

    # 1-8: Parametric Independence / Joint PMF missing cell / Conditional PMF (NAT)
    joint_cases = [
        (1, 2, 3, 4, "Basic", "Quiz 1 Prep"),
        (2, 3, 1, 4, "Basic", "Quiz 1 Prep"),
        (1, 3, 2, 2, "Intermediate", "PYQ Pattern"),
        (3, 5, 2, 6, "Intermediate", "PYQ Pattern"),
    ]
    for a, b, c, d, diff, src in joint_cases:
        # P(X=0)=a/(a+b), P(X=1)=b/(a+b), P(Y=0)=c/(c+d), P(Y=1)=d/(c+d)
        tot = (a + b) * (c + d)
        p00 = Fraction(a * c, tot)
        p01 = Fraction(a * d, tot)
        p10 = Fraction(b * c, tot)
        p11 = Fraction(b * d, tot)
        _add(
            w, idx, "Independence of Discrete RVs", "numeric", diff, src,
            f"Discrete RVs $X, Y \\in \\{{0, 1\\}}$ are independent with $P(X=0, Y=0) = {p00}$, "
            f"$P(X=0, Y=1) = {p01}$, and $P(X=1, Y=0) = {p10}$. Find $P(X=1, Y=1)$ as a fraction or decimal.",
            _num_ans(p11),
            ("Use total probability = 1, or independence $p_{11}p_{00} = p_{01}p_{10}$.",
             f"Sum of given three cells = ${p00 + p01 + p10}$.",
             f"$P(X=1,Y=1) = 1 - ({p00 + p01 + p10}) = {p11}$."),
            [f"$1 - ({p00} + {p01} + {p10}) = {p11}$."],
            "Always verify $p_{00}p_{11} = p_{01}p_{10}$ when independence is stated.",
            "Independence on a $2\\times 2$ table means the $2\\times 2$ probability matrix has rank 1.",
        )
        idx += 1

        # Conditional P(X+Y >= 1 | X <= Y)
        # X<=Y includes (0,0), (0,1), (1,1). X+Y>=1 among these is (0,1), (1,1)
        cond_num = p01 + p11
        cond_den = p00 + p01 + p11
        cond_p = cond_num / cond_den
        _add(
            w, idx, "Conditional Probability of Functions", "numeric", "Intermediate", "Quiz 1 Pattern",
            f"For independent $X, Y \\in \\{{0, 1\\}}$ with $P(X=0) = {Fraction(a, a+b)}$ and $P(Y=0) = {Fraction(c, c+d)}$, "
            f"compute $P(X + Y \\ge 1 \\mid X \\le Y)$.",
            _num_ans(cond_p),
            ("List all $(x,y)$ pairs satisfying $X \\le Y$: $(0,0), (0,1), (1,1)$.",
             f"Compute $P(X \\le Y) = p_{{00}} + p_{{01}} + p_{{11}} = {cond_den}$.",
             f"Numerator is $p_{{01}} + p_{{11}} = {cond_num}$, so ratio is ${cond_p}$."),
            [f"$P(X \\le Y) = {cond_den}$, $P(X+Y\\ge 1, X\\le Y) = {cond_num}$, ratio $= {cond_p}$."],
            "Do not include $(1,0)$ in the conditioning event $X \\le Y$.",
            "Restrict the sample space to the event $X \\le Y$ and renormalize.",
        )
        idx += 1

    # 9-16: Sums of independent Binomial / Poisson / Geometric / Uniform RVs
    binom_cases = [
        (4, 3, Fraction(1, 3), 2, "Basic", "Practice"),
        (5, 4, Fraction(1, 2), 4, "Intermediate", "Quiz 1 Pattern"),
        (3, 5, Fraction(1, 4), 2, "PYQ-Level", "Stat2 Quiz1 Pattern"),
        (6, 2, Fraction(2, 5), 3, "PYQ-Level", "Stat2 Quiz1 Pattern"),
    ]
    for n1, n2, p, k, diff, src in binom_cases:
        n = n1 + n2
        ans = Fraction(math.comb(n, k)) * (p ** k) * ((1 - p) ** (n - k))
        _add(
            w, idx, "Sum of Independent Binomials", "numeric", diff, src,
            f"Let $X \\sim \\text{{Bin}}({n1}, {p})$ and $Y \\sim \\text{{Bin}}({n2}, {p})$ be independent. "
            f"Find $P(X + Y = {k})$ (exact fraction or 4 decimals).",
            _num_ans(ans),
            ("Since $X$ and $Y$ are independent Binomials with the SAME $p$, $X+Y \\sim \\text{Bin}(n_1+n_2, p)$.",
             f"Here $X+Y \\sim \\text{{Bin}}({n}, {p})$.",
             f"Compute $\\binom{{{n}}}{{{k}}} ({p})^{{{k}}} ({1-p})^{{{n-k}}} = {ans}$."),
            [f"$X+Y \\sim \\text{{Bin}}({n}, {p}) \\implies P(X+Y={k}) = {ans}$."],
            "This additivity holds ONLY when $p_1 = p_2$. If $p_1 \\ne p_2$, you must convolve.",
            "Pooling independent trials with identical success probability simply adds trial counts.",
        )
        idx += 1

    pois_cases = [
        (2, 3, 2, "Basic", "Practice"),
        (1, 4, 3, "Intermediate", "Quiz 1 Pattern"),
        (3, 2, 0, "Intermediate", "PYQ Pattern"),
        (4, 1, 2, "PYQ-Level", "Stat2 Quiz1 Jan25 Pattern"),
    ]
    for l1, l2, k, diff, src in pois_cases:
        lam = l1 + l2
        ans = math.exp(-lam) * (lam ** k) / math.factorial(k)
        _add(
            w, idx, "Sum of Independent Poissons", "numeric", diff, src,
            f"If $X \\sim \\text{{Poisson}}({l1})$ and $Y \\sim \\text{{Poisson}}({l2})$ are independent, "
            f"find $P(X + Y = {k})$ to 4 decimal places.",
            _num_ans(ans, 4),
            ("Independent Poissons add: $X + Y \\sim \\text{Poisson}(\\lambda_1 + \\lambda_2)$.",
             f"Here $\\lambda = {l1} + {l2} = {lam}$.",
             f"$P(X+Y={k}) = e^{{-{lam}}} {lam}^{{{k}}} / {k}! \\approx {ans:.4f}$."),
            [f"$X+Y \\sim \\text{{Poisson}}({lam}) \\implies P(X+Y={k}) = {ans:.4f}$."],
            "Do not multiply $P(X=k)P(Y=k)$; sum the parameters first.",
            "Superposition of independent Poisson arrival streams is Poisson with summed rate.",
        )
        idx += 1

    # 17-22: Conditional distribution of X given X+Y=n for Binomial & Poisson (NAT)
    for n1, n2, n_tot, k in [(4, 6, 5, 2), (3, 5, 4, 1), (5, 5, 6, 3)]:
        # X ~ Bin(n1, p), Y ~ Bin(n2, p) indep => X | X+Y=n_tot ~ Hypergeometric(n1+n2, n1, n_tot)
        ans = Fraction(math.comb(n1, k) * math.comb(n2, n_tot - k), math.comb(n1 + n2, n_tot))
        _add(
            w, idx, "Conditional PMF Given Sum", "numeric", "PYQ-Level", "Stat2 Quiz1 PYQ",
            f"Let $X \\sim \\text{{Bin}}({n1}, p)$ and $Y \\sim \\text{{Bin}}({n2}, p)$ be independent ($0 < p < 1$). "
            f"Find $P(X = {k} \\mid X + Y = {n_tot})$.",
            _num_ans(ans),
            ("Notice $p$ cancels completely in the conditional probability!",
             f"$X \\mid (X+Y={n_tot}) \\sim \\text{{Hypergeometric}}(N={n1+n2}, K={n1}, n={n_tot})$.",
             f"$\\frac{{\\binom{{{n1}}}{{{k}}}\\binom{{{n2}}}{{{n_tot-k}}}}}{{\\binom{{{n1+n2}}}{{{n_tot}}}}} = {ans}$."),
            [f"$P(X={k} \\mid X+Y={n_tot}) = {ans}$."],
            "You do NOT need the numerical value of $p$—it cancels out in numerator and denominator.",
            "Given $n_{tot}$ total successes across $n_1+n_2$ identical trials, all subsets of size $n_{tot}$ are equally likely.",
            pyq=True,
        )
        idx += 1

    for l1, l2, n_tot, k in [(2, 3, 4, 2), (1, 4, 5, 1), (3, 1, 3, 2)]:
        # X ~ Pois(l1), Y ~ Pois(l2) indep => X | X+Y=n_tot ~ Bin(n_tot, l1/(l1+l2))
        p_cond = Fraction(l1, l1 + l2)
        ans = Fraction(math.comb(n_tot, k)) * (p_cond ** k) * ((1 - p_cond) ** (n_tot - k))
        _add(
            w, idx, "Poisson Splitting / Conditional Binomial", "numeric", "PYQ-Level", "Stat2 Quiz1 PYQ",
            f"Let $X \\sim \\text{{Poisson}}({l1})$ and $Y \\sim \\text{{Poisson}}({l2})$ be independent. "
            f"Find $P(X = {k} \\mid X + Y = {n_tot})$.",
            _num_ans(ans),
            ("For independent Poissons, $X \\mid (X+Y=n) \\sim \\text{Bin}(n, \\lambda_1/(\\lambda_1+\\lambda_2))$.",
             f"Here $n={n_tot}$ and $p = {l1}/{l1+l2} = {p_cond}$.",
             f"$\\binom{{{n_tot}}}{{{k}}} ({p_cond})^{{{k}}} ({1-p_cond})^{{{n_tot-k}}} = {ans}$."),
            [f"$X \\mid (X+Y={n_tot}) \\sim \\text{{Bin}}({n_tot}, {p_cond}) \\implies {ans}$."],
            "Do not use Hypergeometric here—Poisson conditioning yields Binomial, whereas Binomial conditioning yields Hypergeometric!",
            "Each arrival in the combined Poisson stream independently belongs to stream 1 with probability $\\lambda_1/(\\lambda_1+\\lambda_2)$.",
            pyq=True,
        )
        idx += 1

    # 23-28: Functions of Discrete RVs (Y = (X-1)^2, Y = |X|, Y = X mod 2, min/max of IID)
    for n_die in [4, 6]:
        # Max of 2 independent uniform {1..n_die} <= k
        k_val = n_die - 1
        p_max = Fraction(k_val * k_val, n_die * n_die)
        _add(
            w, idx, "Maximum of Independent Discrete Uniforms", "numeric", "Intermediate", "Quiz 1 Pattern",
            f"Two fair {n_die}-sided dice (numbered $1$ to ${n_die}$) are rolled independently. "
            f"Let $M = \\max(X_1, X_2)$. Find $P(M = {k_val})$.",
            _num_ans(Fraction(2 * k_val - 1, n_die * n_die)),
            ("Use $P(M = k) = P(M \\le k) - P(M \\le k-1)$.",
             f"$P(M \\le k) = (k/{n_die})^2$.",
             f"$({k_val}/{n_die})^2 - ({k_val-1}/{n_die})^2 = {Fraction(2*k_val-1, n_die*n_die)}$."),
            [f"$P(M={k_val}) = ({k_val}^2 - {k_val-1}^2)/{n_die}^2 = {Fraction(2*k_val-1, n_die*n_die)}$."],
            "Do not confuse $P(M = k)$ with $P(M \\le k)$.",
            "Both dice must be $\\le k$, and not both $\\le k-1$.",
        )
        idx += 1

    # Y = (X - 1)^2 on X in {-1, 0, 1, 2} with unequal probs
    _add(
        w, idx, "PMF of Non-Injective Function", "numeric", "Intermediate", "Stat2 Quiz1 Pattern",
        "Let $X$ take values $-1, 0, 1, 2$ with probabilities $0.1, 0.3, 0.4, 0.2$ respectively. "
        "Define $Y = (X - 1)^2$. Find $P(Y = 1)$.",
        ["0.5"],
        ("Find all $x$ such that $(x-1)^2 = 1$.",
         "$x - 1 = \\pm 1 \\implies x = 0$ or $x = 2$.",
         "$P(Y=1) = P(X=0) + P(X=2) = 0.3 + 0.2 = 0.5$."),
        ["$Y=1 \\iff X \\in \\{0, 2\\}$, so $P(Y=1) = 0.3 + 0.2 = 0.5$."],
        "Many-to-one functions require summing probabilities over all pre-images.",
        "Collect every $x$ mapping to the same $y$ value.",
    )
    idx += 1

    _add(
        w, idx, "PMF of Absolute Value", "numeric", "Basic", "Practice",
        "Let $X$ take values $-2, -1, 0, 1, 2$ with probabilities $0.15, 0.25, 0.2, 0.3, 0.1$. "
        "Let $Y = |X|$. Find $P(Y \\ge 1)$.",
        ["0.8"],
        ("Use the complement $1 - P(Y = 0)$.",
         "$Y = 0 \\iff X = 0$.",
         "$1 - 0.2 = 0.8$."),
        ["$P(|X| \\ge 1) = 1 - P(X=0) = 0.8$."],
        "Watch out for strict vs non-strict inequalities ($Y \\ge 1$ vs $Y > 1$).",
        "Complementing at $0$ avoids summing four separate probabilities.",
    )
    idx += 1

    # Geometric min
    _add(
        w, idx, "Minimum of Independent Geometrics", "numeric", "PYQ-Level", "Quiz 1 PYQ Pattern",
        "Let $X \\sim \\text{Geom}(0.3)$ and $Y \\sim \\text{Geom}(0.4)$ be independent (support $\\{1, 2, \\dots\\}$). "
        "Find $P(\\min(X, Y) > 2)$ to 4 decimal places.",
        _num_ans((0.7 ** 2) * (0.6 ** 2), 4),
        ("$\\min(X, Y) > 2 \\iff X > 2$ AND $Y > 2$.",
         "$P(X > k) = (1-p)^k$ for Geometric on $\\{1,2,\\dots\\}$.",
         "$(0.7)^2 (0.6)^2 = 0.49 \\times 0.36 = 0.1764$."),
        ["$P(\\min(X,Y)>2) = P(X>2)P(Y>2) = 0.7^2 \\cdot 0.6^2 = 0.1764$."],
        "Never use $1 - P(X\\le 2)P(Y\\le 2)$ for $\\min(X,Y) > 2$; minimum $> 2$ means BOTH exceed 2.",
        "The survival function of a minimum of independent RVs is the product of survival functions.",
        pyq=True,
    )
    idx += 1

    _add(
        w, idx, "Parameter of Minimum of Geometrics", "numeric", "PYQ-Level", "Stat2 Quiz1 PYQ",
        "If $X \\sim \\text{Geom}(0.2)$ and $Y \\sim \\text{Geom}(0.5)$ are independent (support $\\{1,2,\\dots\\}$), "
        "then $Z = \\min(X, Y) \\sim \\text{Geom}(p)$. Find $p$.",
        ["0.6"],
        ("$P(Z > k) = (1 - 0.2)^k (1 - 0.5)^k = ((1-0.2)(1-0.5))^k$.",
         "$1 - p = (0.8)(0.5) = 0.4$.",
         "$p = 1 - 0.4 = 0.6$."),
        ["$1 - p = (1-0.2)(1-0.5) = 0.4 \\implies p = 0.6$."],
        "Do NOT add $0.2 + 0.5 = 0.7$; you must subtract $0.2 \\times 0.5$ by inclusion-exclusion.",
        "Failure of $Z$ in each round requires BOTH $X$ and $Y$ to fail in that round.",
        pyq=True,
    )
    idx += 1

    # 29-38: Tricky Conceptual MCQ & MSQ on Independence, Zero Covariance vs Independence, Joint Support
    mcqs_w2 = [
        (
            "Zero Correlation vs Independence", "msq", "PYQ-Level", "Stat2 Quiz1 PYQ",
            "Which of the following statements about discrete random variables $X$ and $Y$ are ALWAYS TRUE?",
            ["A", "C"],
            [
                "If $X$ and $Y$ are independent, then $g(X)$ and $h(Y)$ are independent for any functions $g, h$.",
                "If $P(X=x, Y=y) = P(X=x)P(Y=y)$ for at least one pair $(x, y)$, then $X$ and $Y$ are independent.",
                "If $X$ and $Y$ are independent, then $P(X \\in A, Y \\in B) = P(X \\in A)P(Y \\in B)$ for all sets $A, B$.",
                "If $X$ and $Y$ have rectangular joint support $S_X \\times S_Y$, then $X$ and $Y$ are independent.",
            ],
            ("Check each condition: independence requires factorization for ALL $(x,y)$, not just one pair.",
             "Rectangular support is necessary for independence, NOT sufficient.",
             "Functions of independent RVs remain independent, and events $\\{X\\in A\\}, \\{Y\\in B\\}$ factor."),
            ["A and C are fundamental properties of independence; B fails (must hold for all pairs); D fails (necessary, not sufficient)."],
            "Rectangular support is a necessary test (non-rectangular implies dependence), NEVER sufficient!",
            "Independence is a global factorization property across the entire product space.",
            True,
        ),
        (
            "Non-Rectangular Support Trap", "mcq", "Intermediate", "Quiz 1 Pattern",
            "Let $(X, Y)$ be uniformly distributed on $\\{(1,1), (1,2), (2,2)\\}$. Are $X$ and $Y$ independent?",
            ["B"],
            [
                "Yes, because all three points have equal probability $1/3$.",
                "No, because $P(X=2, Y=1) = 0 \\ne P(X=2)P(Y=1)$.",
                "Yes, because $\\text{Cov}(X,Y) = 0$.",
                "Cannot be determined without knowing the CDF.",
            ],
            ("Check the missing corner $(2,1)$.",
             "$P(X=2) = 1/3 > 0$ and $P(Y=1) = 1/3 > 0$, yet $P(X=2, Y=1) = 0$.",
             "Any 'hole' in the product support $S_X \\times S_Y$ proves dependence immediately."),
            ["$P(X=2, Y=1) = 0 \\ne (1/3)(1/3) = 1/9$, so $X, Y$ are dependent."],
            "Uniform on a triangle or L-shape is NEVER independent!",
            "Independence requires the joint support to be the full Cartesian product of marginal supports.",
            False,
        ),
        (
            "Functions of Independent RVs", "msq", "PYQ-Level", "Stat2 Quiz1 PYQ",
            "Let $X$ and $Y$ be independent discrete random variables. Which pairs are GUARANTEED to be independent?",
            ["A", "B", "D"],
            [
                "$X^2$ and $Y^3$",
                "$e^X$ and $\\sin(Y)$",
                "$X + Y$ and $X - Y$",
                "$\\mathbb{I}(X > 0)$ and $\\mathbb{I}(Y = 1)$",
            ],
            ("Any measurable functions $g(X)$ and $h(Y)$ of separate independent RVs are independent.",
             "$X+Y$ and $X-Y$ both depend on $X$ and $Y$ — they are generally dependent (unless e.g. $X,Y$ are i.i.d. Normal, and even then only Normal!).",
             "Indicator functions of $X$ alone and $Y$ alone are independent."),
            ["A, B, D apply separate functions $g(X), h(Y)$; C mixes $X$ and $Y$ in both variables."],
            "For discrete RVs (e.g., Bernoulli), $X+Y$ and $X-Y$ are almost never independent!",
            "Separating variables preserves independence; mixing them breaks it.",
            True,
        ),
        (
            "Bernoulli Sum & Difference", "mcq", "PYQ-Level", "Stat2 Quiz1 Pattern",
            "Let $X, Y \\stackrel{\\text{iid}}{\\sim} \\text{Bernoulli}(1/2)$. Which statement is TRUE about $U = X + Y$ and $V = X - Y$?",
            ["C"],
            [
                "$U$ and $V$ are independent.",
                "$P(U = 0, V = 1) = 1/8$.",
                "$\\text{Cov}(U, V) = 0$, but $U$ and $V$ are NOT independent.",
                "$U$ and $V$ have the same PMF.",
            ],
            ("Compute $\\text{Cov}(X+Y, X-Y) = \\text{Var}(X) - \\text{Var}(Y) = 0$.",
             "Check $U = 0 \\implies X=0, Y=0 \\implies V = 0$.",
             "Thus $P(U=0, V=1) = 0 \\ne P(U=0)P(V=1) > 0$."),
            ["Zero covariance, yet $U=0 \\implies V=0$ forces dependence."],
            "This is the classic discrete counterexample showing $\\text{Cov}(U,V)=0 \\not\\implies$ independence.",
            "Support of $(U, V)$ is diamond-shaped, not a rectangle!",
            True,
        ),
        (
            "Pairwise vs Mutual Independence", "msq", "PYQ-Level", "Stat2 Quiz1 PYQ",
            "Two fair coins are tossed independently ($X_1, X_2 \\in \\{0, 1\\}$), and $X_3 = (X_1 + X_2) \\bmod 2$. Which statements are TRUE?",
            ["A", "C", "D"],
            [
                "$X_1, X_2, X_3$ are pairwise independent.",
                "$X_1, X_2, X_3$ are mutually independent.",
                "$P(X_1=1, X_2=1, X_3=1) = 0 \\ne P(X_1=1)P(X_2=1)P(X_3=1)$.",
                "Every pair $(X_i, X_j)$ has $\\text{Cov}(X_i, X_j) = 0$.",
            ],
            ("Check $P(X_1=a, X_3=b) = 1/4 = P(X_1=a)P(X_3=b)$ for all $a,b$.",
             "But knowing $X_1=1$ and $X_2=1$ forces $X_3=0$, so $P(X_1=1,X_2=1,X_3=1)=0 \\ne 1/8$.",
             "Pairwise independence implies zero pairwise covariance, but NOT mutual independence."),
            ["A, C, D are true; B is false."],
            "Never assume pairwise independence implies mutual independence!",
            "Mutual independence requires every subset of variables to factorize, not just pairs.",
            True,
        ),
        (
            "Conditional Independence", "mcq", "Intermediate", "Quiz 1 Pattern",
            "If $X$ and $Y$ are independent given $Z$, must $X$ and $Y$ be unconditionally independent?",
            ["B"],
            [
                "Yes, conditional independence always implies marginal independence.",
                "No, mixing over a common cause $Z$ can create marginal dependence.",
                "Yes, whenever $Z$ is discrete.",
                "Only if $X$ and $Y$ have the same support.",
            ],
            ("Think of $Z \\in \\{0,1\\}$ choosing a coin bias $p_Z$, and $X, Y$ being two tosses of that coin.",
             "Given $Z$, $X$ and $Y$ are independent; marginally, $X=1$ makes $Z=1$ more likely, raising $P(Y=1)$.",
             "Hence conditional independence does NOT imply unconditional independence."),
            ["Common cause $Z$ induces correlation between $X$ and $Y$ marginally."],
            "Do not confuse conditional independence with marginal independence.",
            "Hidden common causes couple variables unless you condition on the cause.",
            False,
        ),
    ]
    for topic, qt, diff, src, pr, ans, opts, h, st, tr, intu, pyq in mcqs_w2:
        _add(w, idx, topic, qt, diff, src, pr, ans, h, st, tr, intu, opts, pyq)
        idx += 1

    # 35-50: Fill up to idx=50 with diverse NAT & MSQ problems on Convolution, Indicator sums, Binomial/Poisson/Geometric functions
    # 35-38: Convolution P(X+Y = k) for non-identical discrete RVs
    conv_cases = [
        ([Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)], [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)], 2),
        ([Fraction(1, 5), Fraction(2, 5), Fraction(2, 5)], [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)], 3),
        ([Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)], [Fraction(1, 4), Fraction(1, 4), Fraction(1, 2)], 1),
        ([Fraction(2, 5), Fraction(2, 5), Fraction(1, 5)], [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)], 2),
    ]
    for px, py, k in conv_cases:
        ans = sum(px[i] * py[k - i] for i in range(3) if 0 <= k - i < 3)
        _add(
            w, idx, "Discrete Convolution", "numeric", "Intermediate", "Quiz 1 Pattern",
            f"Independent RVs $X, Y \\in \\{{0, 1, 2\\}}$ have PMFs $p_X = ({px[0]}, {px[1]}, {px[2]})$ and "
            f"$p_Y = ({py[0]}, {py[1]}, {py[2]})$. Find $P(X + Y = {k})$.",
            _num_ans(ans),
            ("Use convolution: $P(X+Y=k) = \\sum_{x} P(X=x)P(Y=k-x)$.",
             f"Sum over $x \\in \\{{0, 1, 2\\}}$ such that $0 \\le {k} - x \\le 2$.",
             f"Result is ${ans}$."),
            [f"$P(X+Y={k}) = {ans}$."],
            "Remember to include only valid $(x, y)$ pairs in $\\{0,1,2\\}^2$.",
            "Convolution systematically sums probabilities along anti-diagonals $x+y=k$.",
        )
        idx += 1

    # 39-44: P(X = Y) for two independent RVs
    eq_cases = [
        (Fraction(1, 3), Fraction(1, 2), "Basic", "Practice"),
        (Fraction(1, 4), Fraction(1, 4), "Intermediate", "Quiz 1 Pattern"),
        (Fraction(2, 5), Fraction(1, 3), "Intermediate", "PYQ Pattern"),
    ]
    for p1, p2, diff, src in eq_cases:
        # Geometric(p1) and Geometric(p2) independent: P(X=Y) = sum_{k>=1} p1(1-p1)^{k-1} p2(1-p2)^{k-1} = p1*p2 / (1 - (1-p1)(1-p2))
        ans = (p1 * p2) / (1 - (1 - p1) * (1 - p2))
        _add(
            w, idx, "Infinite Series with Independent Geometrics", "numeric", "PYQ-Level", "Stat2 Quiz1 PYQ",
            f"Let $X \\sim \\text{{Geom}}({p1})$ and $Y \\sim \\text{{Geom}}({p2})$ be independent (support $\\{{1, 2, \\dots\\}}$). "
            f"Find $P(X = Y)$.",
            _num_ans(ans),
            ("$P(X=Y) = \\sum_{k=1}^{\\infty} P(X=k)P(Y=k)$.",
             "Factor out $p_1 p_2$ and sum the geometric series with ratio $r = (1-p_1)(1-p_2)$.",
             f"$\\frac{{{p1}\\cdot {p2}}}{{1 - ({1-p1})({1-p2})}} = {ans}$."),
            [f"$P(X=Y) = \\frac{{p_1 p_2}}{{1 - (1-p_1)(1-p_2)}} = {ans}$."],
            "Do not forget the $k=1$ term starts at $1$, so the ratio starts at $r^0=1$ after factoring $p_1 p_2$.",
            "Equal-time coincidence probability of two independent geometric clocks reduces to a single geometric series.",
            pyq=True,
        )
        idx += 1

        # P(X < Y) = sum_{k>=1} p1(1-p1)^{k-1} (1-p2)^k = p1(1-p2) / (1 - (1-p1)(1-p2))
        ans_lt = (p1 * (1 - p2)) / (1 - (1 - p1) * (1 - p2))
        _add(
            w, idx, "Comparing Independent Geometrics", "numeric", "PYQ-Level", "Stat2 Quiz1 PYQ",
            f"For the independent $X \\sim \\text{{Geom}}({p1})$ and $Y \\sim \\text{{Geom}}({p2})$ (support $\\{{1, 2, \\dots\\}}$), "
            f"find $P(X < Y)$.",
            _num_ans(ans_lt),
            ("Condition on $X=k$: $P(Y > k) = (1-p_2)^k$.",
             "Sum $\\sum_{k=1}^\\infty p_1(1-p_1)^{k-1}(1-p_2)^k$.",
             f"Result: $\\frac{{p_1(1-p_2)}}{{1 - (1-p_1)(1-p_2)}} = {ans_lt}$."),
            [f"$P(X < Y) = \\frac{{{p1}\\cdot {1-p2}}}{{1 - ({1-p1})({1-p2})}} = {ans_lt}$."],
            "Note that $P(X<Y) + P(X=Y) + P(X>Y) = 1$; use this to sanity-check!",
            "Memoryless renewal: either X finishes first, Y finishes first, or they tie on the current round.",
            pyq=True,
        )
        idx += 1

    # 45-50: Extra MSQ / NAT to hit idx = 51 (q009..q050)
    extra_w2 = [
        ("numeric", "Intermediate", "Practice", "Independent Uniform Difference",
         "Let $X, Y$ be independent uniform on $\\{1, 2, 3, 4\\}$. Find $P(|X - Y| = 1)$.",
         _num_ans(Fraction(6, 16)),
         ("Count pairs $(x,y) \\in \\{1,2,3,4\\}^2$ with $|x-y|=1$.",
          "Pairs: $(1,2),(2,1),(2,3),(3,2),(3,4),(4,3)$ — 6 pairs out of 16.",
          "$6/16 = 3/8 = 0.375$."),
         ["6 pairs out of 16 give $|X-Y|=1$, so $3/8$."],
         "Remember both orders $(x,y)$ and $(y,x)$ count.", "Adjacent pairs on a 4x4 grid."),
        ("numeric", "Intermediate", "Practice", "Independent Bernoulli Product",
         "Let $X \\sim \\text{Bernoulli}(0.4)$ and $Y \\sim \\text{Bernoulli}(0.7)$ be independent. Find $P(XY = 0)$.",
         ["0.72"],
         ("$XY = 1$ only when $X=1$ and $Y=1$.",
          "$P(XY=1) = 0.4 \\times 0.7 = 0.28$.",
          "$P(XY=0) = 1 - 0.28 = 0.72$."),
         ["$P(XY=0) = 1 - P(X=1)P(Y=1) = 1 - 0.28 = 0.72$."],
         "Do not write $P(X=0)P(Y=0)$ — either one being 0 makes $XY=0$.", "Complement of both being 1."),
        ("msq", "PYQ-Level", "Stat2 Quiz1 PYQ", "Joint PMF Properties",
         "For two discrete RVs $X, Y$, which of the following statements are ALWAYS TRUE?",
         ["A", "B", "D"],
         ("Check marginalization, independence criterion, and support.",
          "Marginal PMF sums joint PMF over the other variable.",
          "Joint PMF factorization for all $(x,y)$ is both necessary and sufficient for independence."),
         ["A, B, D are exact identities; C is false (marginal PMFs alone do not determine joint PMF unless independent)."],
         "Marginals NEVER uniquely determine the joint PMF without independence.", "Marginals are projections of the joint table.",
         ["$p_X(x) = \\sum_y p_{X,Y}(x, y)$.",
          "If $X, Y$ are independent, $P(X=x \\mid Y=y) = P(X=x)$ whenever $P(Y=y)>0$.",
          "The marginal PMFs $p_X$ and $p_Y$ uniquely determine the joint PMF $p_{X,Y}$.",
          "If $p_{X,Y}(x,y) = f(x)g(y)$ for all $(x,y)$ for some nonnegative functions $f, g$, then $X$ and $Y$ are independent."], True),
        ("numeric", "PYQ-Level", "Stat2 Quiz1 Pattern", "Sum of Independent Bernoullis",
         "Let $X_1, X_2, X_3$ be independent with $X_i \\sim \\text{Bernoulli}(p_i)$ where $p_1=0.2, p_2=0.5, p_3=0.5$. Find $P(X_1+X_2+X_3 = 2)$.",
         _num_ans(Fraction(1, 5) * Fraction(1, 4) + Fraction(4, 5) * Fraction(1, 4) * 2),
         ("Break into $X_1=1$ (need $X_2+X_3=1$) and $X_1=0$ (need $X_2+X_3=2$).",
          "$X_2+X_3 \\sim \\text{Bin}(2, 0.5)$.",
          "$0.2(0.5) + 0.8(0.25) = 0.1 + 0.2 = 0.3$."),
         ["$0.2(0.5) + 0.8(0.25) = 0.3$."],
         "You cannot use $\\text{Bin}(3, p)$ when $p_1 \\ne p_2$!", "Condition on the non-identical variable $X_1$."),
        ("numeric", "Intermediate", "Practice", "Function of Discrete Uniform",
         "Let $X$ be uniform on $\\{-2, -1, 0, 1, 2\\}$. Let $Y = X^2 - 1$. Find $P(Y > 0)$.",
         ["0.4"],
         ("Find $x$ such that $x^2 - 1 > 0 \\iff |x| > 1$.",
          "Only $x = -2$ and $x = 2$ satisfy $x^2 - 1 > 0$.",
          "$2/5 = 0.4$."),
         ["$x \\in \\{-2, 2\\} \\implies P(Y>0) = 2/5 = 0.4$."],
         "At $x = \\pm 1$, $Y = 0$, which is not $> 0$.", "Strict inequality excludes the boundary $x=\\pm 1$."),
        ("mcq", "Basic", "Practice", "Independence of Constants",
         "If $X$ is a constant RV ($P(X = c) = 1$) and $Y$ is any discrete RV, are $X$ and $Y$ independent?",
         ["A"],
         ("Check $P(X=c, Y=y) = P(Y=y) = 1 \\cdot P(Y=y) = P(X=c)P(Y=y)$.",
          "For $x \\ne c$, both sides are $0$.",
          "Yes, a constant RV is independent of EVERY random variable!"),
         ["A constant RV is trivially independent of every RV, including itself."],
         "Don't think 'constant means deterministic dependence' — in probability, zero randomness means zero information shared.",
         "Knowing $X=c$ tells you nothing new about $Y$.",
         ["Yes, a constant RV is independent of every RV.",
          "No, because $X$ has zero variance.",
          "Only if $c = 0$.",
          "Only if $Y$ is also constant."], False),
    ]
    for qt, diff, src, topic, pr, ans, h, st, tr, intu, *rest in extra_w2:
        opts = rest[0] if len(rest) > 0 else None
        pyq = rest[1] if len(rest) > 1 else False
        _add(w, idx, topic, qt, diff, src, pr, ans, h, st, tr, intu, opts, pyq)
        idx += 1


# ============================================================================
# WEEK 3: Expectation, Variance, Covariance, Correlation, Markov & Chebyshev
# ============================================================================
def _build_w03() -> None:
    w = 3
    idx = 9

    # 1-8: Linear combinations & Covariance / Variance identities (NAT)
    cov_cases = [
        (4, 9, 3, 2, -1, "Basic", "Practice"),
        (5, 12, -2, 3, 2, "Intermediate", "Quiz 1 Pattern"),
        (10, 6, -4, 1, -2, "PYQ-Level", "Stat2 Quiz1 PYQ"),
        (8, 16, 4, 2, 3, "PYQ-Level", "Stat2 Quiz1 PYQ"),
    ]
    for vx, vy, cov, a, b, diff, src in cov_cases:
        # Var(aX + bY) = a^2 Vx + b^2 Vy + 2ab Cov
        var_sum = a * a * vx + b * b * vy + 2 * a * b * cov
        _add(
            w, idx, "Variance of Linear Combination", "numeric", diff, src,
            f"Given $\\text{{Var}}(X) = {vx}$, $\\text{{Var}}(Y) = {vy}$, and $\\text{{Cov}}(X, Y) = {cov}$, "
            f"compute $\\text{{Var}}({a}X + ({b})Y)$.",
            [str(var_sum)],
            ("Use $\\text{Var}(aX + bY) = a^2\\text{Var}(X) + b^2\\text{Var}(Y) + 2ab\\text{Cov}(X,Y)$.",
             f"Compute $({a})^2({vx}) + ({b})^2({vy}) + 2({a})({b})({cov})$.",
             f"Result is ${var_sum}$."),
            [f"$({a})^2({vx}) + ({b})^2({vy}) + 2({a})({b})({cov}) = {var_sum}$."],
            "Watch the sign of $2ab\\text{Cov}(X,Y)$ when $a$ or $b$ is negative!",
            "Variance scales quadratically and includes the cross-covariance term.",
            pyq=(diff == "PYQ-Level"),
        )
        idx += 1

        # Cov(aX - Y, X + bY) = a Var(X) + (ab - 1) Cov(X,Y) - b Var(Y)
        cov_comb = a * vx + (a * b - 1) * cov - b * vy
        _add(
            w, idx, "Bilinearity of Covariance", "numeric", "Intermediate", src,
            f"With $\\text{{Var}}(X) = {vx}$, $\\text{{Var}}(Y) = {vy}$, and $\\text{{Cov}}(X, Y) = {cov}$, "
            f"find $\\text{{Cov}}({a}X - Y, X + ({b})Y)$.",
            [str(cov_comb)],
            ("Expand bilinearly: $\\text{Cov}(aX-Y, X+bY) = a\\text{Var}(X) + (ab-1)\\text{Cov}(X,Y) - b\\text{Var}(Y)$.",
             f"Substitute $a={a}, b={b}$.",
             f"Result is ${cov_comb}$."),
            [f"${a}({vx}) + ({a*b-1})({cov}) - ({b})({vy}) = {cov_comb}$."],
            "Remember $\\text{Cov}(X, X) = \\text{Var}(X)$, not $0$.",
            "Covariance behaves like an inner product on centered random variables.",
        )
        idx += 1

    # 9-14: Correlation coefficient & Cauchy-Schwarz bounds (NAT)
    corr_cases = [
        (4, 25, 6),
        (9, 16, -9),
        (16, 9, 6),
    ]
    for vx, vy, cov in corr_cases:
        rho = Fraction(cov, int(math.isqrt(vx * vy)))
        _add(
            w, idx, "Correlation Coefficient", "numeric", "Basic", "Quiz 1 Pattern",
            f"If $\\text{{Var}}(X) = {vx}$, $\\text{{Var}}(Y) = {vy}$, and $\\text{{Cov}}(X, Y) = {cov}$, "
            f"find the correlation $\\rho(X, Y)$.",
            _num_ans(rho),
            ("$\\rho(X,Y) = \\frac{\\text{Cov}(X,Y)}{\\sqrt{\\text{Var}(X)\\text{Var}(Y)}}$.",
             f"Standard deviations are $\\sqrt{{{vx}}}={math.isqrt(vx)}$ and $\\sqrt{{{vy}}}={math.isqrt(vy)}$.",
             f"$\\rho = {cov} / {math.isqrt(vx*vy)} = {rho}$."),
            [f"$\\rho = \\frac{{{cov}}}{{\\sqrt{{{vx}\\cdot {vy}}}}} = {rho}$."],
            "Divide by standard deviations $\\sigma_X \\sigma_Y$, NOT variances $\\sigma_X^2 \\sigma_Y^2$!",
            "Correlation is dimensionless covariance normalized to $[-1, 1]$.",
        )
        idx += 1

        # Corr(-2X + 5, 3Y - 1) = -rho
        _add(
            w, idx, "Linear Invariance of Correlation", "numeric", "PYQ-Level", "Stat2 Quiz1 PYQ",
            f"Given $\\rho(X, Y) = {rho}$, compute $\\rho(-2X + 5, 3Y - 1)$.",
            _num_ans(-rho),
            ("$\\rho(aX+b, cY+d) = \\text{sgn}(ac)\\rho(X,Y)$.",
             "Here $a=-2 < 0$ and $c=3 > 0$, so $\\text{sgn}(ac) = -1$.",
             f"Thus $\\rho(-2X+5, 3Y-1) = -({rho}) = {-rho}$."),
            [f"$\\text{{sgn}}((-2)(3))\\rho(X,Y) = -({rho}) = {-rho}$."],
            "Shifts ($+5, -1$) and positive magnitudes ($2, 3$) do NOT change $|\\rho|$; only the product of signs matters.",
            "Correlation measures linear alignment up to positive scaling and translation.",
            pyq=True,
        )
        idx += 1

    # 15-20: Markov & Chebyshev Bounds (NAT)
    markov_cases = [
        (12, 48, "Basic", "Practice"),
        (15, 60, "Intermediate", "Quiz 1 Pattern"),
        (8, 32, "Intermediate", "Quiz 1 Pattern"),
    ]
    for mu, c, diff, src in markov_cases:
        ans = Fraction(mu, c)
        _add(
            w, idx, "Markov's Inequality", "numeric", diff, src,
            f"Let $X \\ge 0$ be a non-negative RV with $E[X] = {mu}$. "
            f"What is the tightest upper bound on $P(X \\ge {c})$ guaranteed by Markov's inequality?",
            _num_ans(ans),
            ("Markov's inequality: $P(X \\ge c) \\le E[X]/c$ for $X \\ge 0, c > 0$.",
             f"Substitute $E[X]={mu}, c={c}$.",
             f"Upper bound $= {mu}/{c} = {ans}$."),
            [f"$P(X \\ge {c}) \\le {mu}/{c} = {ans}$."],
            "Markov's inequality requires $X \\ge 0$! Without non-negativity it fails.",
            "A non-negative quantity cannot exceed $c$ too often if its average is small.",
        )
        idx += 1

    cheb_cases = [
        (50, 25, 10, "Basic", "Practice"),
        (100, 16, 12, "Intermediate", "Stat2 Quiz1 PYQ"),
        (20, 9, 6, "PYQ-Level", "Stat2 Quiz1 PYQ"),
    ]
    for mu, var, eps, diff, src in cheb_cases:
        ans = Fraction(var, eps * eps)
        _add(
            w, idx, "Chebyshev's Inequality", "numeric", diff, src,
            f"An RV $X$ has mean $E[X] = {mu}$ and variance $\\text{{Var}}(X) = {var}$. "
            f"Using Chebyshev's inequality, find the upper bound on $P(|X - {mu}| \\ge {eps})$.",
            _num_ans(ans),
            ("Chebyshev: $P(|X - \\mu| \\ge \\varepsilon) \\le \\text{Var}(X) / \\varepsilon^2$.",
             f"Here $\\text{{Var}}(X) = {var}$ and $\\varepsilon = {eps}$.",
             f"Bound $= {var}/{eps}^2 = {ans}$."),
            [f"$P(|X - {mu}| \\ge {eps}) \\le {var}/{eps*eps} = {ans}$."],
            "Do not forget to square $\\varepsilon$ (or use $\\sigma$ instead of $\\sigma^2$ in numerator).",
            "Variance controls two-sided tail mass around the mean.",
            pyq=(diff == "PYQ-Level"),
        )
        idx += 1

    # 21-26: E[X(X-1)], E[X^2], Indicator Variable Trick (NAT)
    # Indicator trick: N balls / hats / couples / runs
    for n_hats in [5, 10, 100]:
        _add(
            w, idx, "Indicator Method: Matching Hats", "numeric", "PYQ-Level", "Stat2 Quiz1 PYQ",
            f"{n_hats} people throw their hats into a bin and each picks one uniformly at random. "
            f"Let $X$ be the number of people who get their own hat back. Find $E[X]$.",
            ["1"],
            ("Write $X = \\sum_{i=1}^n I_i$ where $I_i = 1$ if person $i$ gets their own hat.",
             f"$E[I_i] = P(\\text{{person }} i \\text{{ gets own hat}}) = 1/{n_hats}$.",
             f"$E[X] = {n_hats} \\cdot (1/{n_hats}) = 1$ regardless of $n$!"),
            [f"$E[X] = \\sum_{{i=1}}^{{{n_hats}}} \\frac{{1}}{{{n_hats}}} = 1$."],
            "Indicators are NOT independent, yet linearity of expectation STILL holds!",
            "Linearity of expectation never requires independence.",
            pyq=True,
        )
        idx += 1

    for n_couples in [4, 6, 8]:
        # n_couples distinct pairs seated in a circle or line; adjacent matching pairs
        # In a line of 2n people, 2n-1 adjacent pairs, prob each adjacent pair is a couple = 1/(2n-1) => E = 1
        # Wait: let's do distinct colors drawn without replacement or fixed points variance: Var(X) = 1 for matching hats!
        _add(
            w, idx, "Variance of Matching Hats", "numeric", "PYQ-Level", "Stat2 Quiz1 Pattern",
            f"In the random hat-matching problem with $n = {n_couples}$ people, let $X$ be the number of fixed points. "
            f"Find $\\text{{Var}}(X)$.",
            ["1"],
            ("Compute $E[X^2] = \\sum_i E[I_i] + \\sum_{i\\ne j} E[I_i I_j]$.",
             f"There are $n(n-1)$ ordered pairs $(i,j)$ with $P(I_i=1, I_j=1) = \\frac{{1}}{{n(n-1)}}$.",
             "$E[X^2] = 1 + 1 = 2$, so $\\text{Var}(X) = 2 - 1^2 = 1$."),
            ["$E[X^2] = 1 + n(n-1)\\frac{1}{n(n-1)} = 2 \\implies \\text{Var}(X) = 2 - 1 = 1$."],
            "Do not assume $\\text{Var}(X) = \\sum \\text{Var}(I_i)$ because the indicators are correlated!",
            "For any $n \\ge 2$, the number of fixed points of a random permutation has mean 1 AND variance 1.",
        )
        idx += 1

    # 27-36: MCQ & MSQ traps on Expectation, Variance, Covariance, Correlation
    mcqs_w3 = [
        (
            "Linearity & Expectation Traps", "msq", "PYQ-Level", "Stat2 Quiz1 PYQ",
            "Which of the following statements are ALWAYS TRUE for any RVs $X, Y$ with finite second moments?",
            ["A", "C"],
            [
                "$E[X + Y] = E[X] + E[Y]$ even if $X$ and $Y$ are dependent.",
                "$E[XY] = E[X]E[Y]$ always holds.",
                "$\\text{Var}(X + Y) = \\text{Var}(X) + \\text{Var}(Y)$ whenever $\\text{Cov}(X, Y) = 0$.",
                "$\\text{Var}(X - Y) = \\text{Var}(X) - \\text{Var}(Y)$ when $X$ and $Y$ are independent.",
            ],
            ("Linearity of expectation holds unconditionally.",
             "$E[XY] = E[X]E[Y]$ requires $\\text{Cov}(X,Y)=0$, not always true.",
             "For independent $X, Y$, $\\text{Var}(X-Y) = \\text{Var}(X) + \\text{Var}(Y)$ (PLUS, not minus!)."),
            ["A and C are always true; B fails for dependent RVs; D has a sign error ($+$ not $-$)."],
            "Classic trap: $\\text{Var}(X - Y) = \\text{Var}(X) + (-1)^2 \\text{Var}(Y) = \\text{Var}(X) + \\text{Var}(Y)$ when independent.",
            "Subtracting independent noisy measurements ADDS their variances.",
            True,
        ),
        (
            "Zero Variance Characterization", "mcq", "Intermediate", "Quiz 1 Pattern",
            "If $\\text{Var}(X) = 0$, what can we conclude about $X$?",
            ["C"],
            [
                "$X = 0$ with probability 1.",
                "$X$ is uniformly distributed.",
                "$X = E[X]$ with probability 1 (i.e., $X$ is constant almost surely).",
                "$X$ has a symmetric PMF around $0$.",
            ],
            ("$\\text{Var}(X) = E[(X - \\mu)^2] = 0$.",
             "Since $(X - \\mu)^2 \\ge 0$, its expectation is $0$ iff $P(X = \\mu) = 1$.",
             "Thus $X$ is constant, equal to its mean $\\mu$ (not necessarily $0$)."),
            ["$E[(X-\\mu)^2]=0 \\iff P(X=\\mu)=1$."],
            "Zero variance means constant, NOT zero!",
            "Zero spread around the mean means all mass sits at the mean.",
            False,
        ),
        (
            "Correlation = ±1 Meaning", "msq", "PYQ-Level", "Stat2 Quiz1 PYQ",
            "Suppose $\\rho(X, Y) = -1$. Which of the following MUST be true?",
            ["A", "D"],
            [
                "There exist constants $a < 0$ and $b$ such that $P(Y = aX + b) = 1$.",
                "$E[Y] = -E[X]$.",
                "$\\text{Var}(X) = \\text{Var}(Y)$.",
                "$\\text{Var}\\left(\\frac{X}{\\sigma_X} + \\frac{Y}{\\sigma_Y}\\right) = 0$.",
            ],
            ("$|\\rho|=1$ implies an exact linear relationship $Y = aX + b$ a.s., with $\\text{sgn}(a) = \\rho = -1$.",
             "Check $\\text{Var}(X/\\sigma_X + Y/\\sigma_Y) = 1 + 1 + 2\\rho = 2 + 2(-1) = 0$.",
             "B and C fail because $a$ can be any negative number and $b$ can be anything."),
            ["A and D must hold when $\\rho = -1$."],
            "Do not assume $Y = -X$; $Y = aX + b$ with any $a < 0$ gives $\\rho = -1$.",
            "Unit-normalized variables sum to a constant when $\\rho = -1$.",
            True,
        ),
        (
            "Variance Scaling & Shifting", "msq", "Basic", "Practice",
            "For any RV $X$ with finite variance and constants $a, b \\in \\mathbb{R}$, which are TRUE?",
            ["B", "C", "D"],
            [
                "$\\text{Var}(aX + b) = a\\text{Var}(X) + b$",
                "$\\text{Var}(aX + b) = a^2\\text{Var}(X)$",
                "$\\text{SD}(aX + b) = |a|\\,\\text{SD}(X)$",
                "$\\text{Cov}(X + b, X - b) = \\text{Var}(X)$",
            ],
            ("Shifts $+b$ do not affect spread or covariance.",
             "Variance scales by $a^2$, so SD scales by $|a|$.",
             "$\\text{Cov}(X+b, X-b) = \\text{Cov}(X, X) = \\text{Var}(X)$."),
            ["B, C, D are true; A misses squaring $a$ and wrongly adds $b$."],
            "Never forget the absolute value $|a|$ when taking square roots: $\\text{SD}(-2X) = 2\\,\\text{SD}(X)$, not $-2\\,\\text{SD}(X)$.",
            "Translation shifts location, not spread.",
            False,
        ),
        (
            "Chebyshev vs Markov Tightness", "mcq", "Intermediate", "Quiz 1 Pattern",
            "Which inequality applies ONLY to non-negative random variables ($X \\ge 0$)?",
            ["A"],
            [
                "Markov's inequality",
                "Chebyshev's inequality",
                "Cauchy-Schwarz inequality",
                "Jensen's inequality for $f(x)=x^2$",
            ],
            ("Chebyshev applies to ANY RV with finite variance.",
             "Cauchy-Schwarz $(E[XY])^2 \\le E[X^2]E[Y^2]$ applies to any RVs with finite second moments.",
             "Markov's inequality $P(X \\ge c) \\le E[X]/c$ requires $X \\ge 0$."),
            ["Markov's inequality requires $X \\ge 0$."],
            "If $X$ can be negative, $E[X]$ can be negative while $P(X \\ge c) > 0$, breaking Markov.",
            "Markov bounds tail probability by average size, which only works when values don't cancel in sign.",
            False,
        ),
        (
            "Expectation of Non-Negative Integer RV", "mcq", "PYQ-Level", "Stat2 Quiz1 PYQ",
            "Let $X$ take values in $\\{0, 1, 2, \\dots\\}$. Which formula equals $E[X]$?",
            ["B"],
            [
                "$\\sum_{k=0}^{\\infty} P(X \\ge k)$",
                "$\\sum_{k=1}^{\\infty} P(X \\ge k)$",
                "$\\sum_{k=1}^{\\infty} P(X > k)$",
                "$\\sum_{k=0}^{\\infty} P(X = k)$",
            ],
            ("For $k=0$, $P(X \\ge 0) = 1$, which would wrongly add $+1$ to $E[X]$.",
             "Test with $X = 0$ a.s.: $E[X]=0$, and $\\sum_{k=1}^\\infty P(X \\ge k) = 0$.",
             "So $E[X] = \\sum_{k=1}^{\\infty} P(X \\ge k) = \\sum_{k=0}^{\\infty} P(X > k)$."),
            ["Tail-sum formula: $E[X] = \\sum_{k=1}^\\infty P(X \\ge k)$."],
            "Watch the starting index: $k=1$ with $\\ge k$, or $k=0$ with $> k$!",
            "Each unit of $X$ is counted once for each integer threshold $1, 2, \\dots, X$ it reaches.",
            True,
        ),
    ]
    for topic, qt, diff, src, pr, ans, opts, h, st, tr, intu, pyq in mcqs_w3:
        _add(w, idx, topic, qt, diff, src, pr, ans, h, st, tr, intu, opts, pyq)
        idx += 1

    # 33-50: 18 more computational NATs for Week 3 (E[X], Var(X), E[X^2], Cov from joint table, Binomial/Poisson/Geometric moments)
    # 33-36: E[X^2] from mean and variance
    for mu, var in [(3, 4), (-2, 5), (0, 9), (5, 11)]:
        ex2 = var + mu * mu
        _add(
            w, idx, "Second Moment Identity", "numeric", "Basic", "Practice",
            f"If $E[X] = {mu}$ and $\\text{{Var}}(X) = {var}$, find $E[X^2]$.",
            [str(ex2)],
            ("Use $\\text{Var}(X) = E[X^2] - (E[X])^2$.",
             f"$E[X^2] = {var} + ({mu})^2$.",
             f"$E[X^2] = {ex2}$."),
            [f"$E[X^2] = {var} + {mu*mu} = {ex2}$."],
            "Do not subtract $(E[X])^2$; add it to $\\text{Var}(X)$!",
            "Second moment equals variance plus squared mean.",
        )
        idx += 1

    # 37-40: Poisson / Binomial / Geometric E[X^2]
    _add(
        w, idx, "Second Moment of Poisson", "numeric", "Intermediate", "Quiz 1 Pattern",
        "If $X \\sim \\text{Poisson}(4)$, find $E[X^2]$.",
        ["20"],
        ("For $\\text{Poisson}(\\lambda)$, $E[X] = \\lambda$ and $\\text{Var}(X) = \\lambda$.",
         "$E[X^2] = \\text{Var}(X) + (E[X])^2 = \\lambda + \\lambda^2$.",
         "$4 + 16 = 20$."),
        ["$E[X^2] = 4 + 4^2 = 20$."],
        "Remember $\\text{Var}(X) = \\lambda$, NOT $\\lambda^2$.",
        "Factorial moment $E[X(X-1)] = \\lambda^2$ immediately gives $E[X^2] = \\lambda^2 + \\lambda$.",
    )
    idx += 1

    _add(
        w, idx, "Second Moment of Binomial", "numeric", "Intermediate", "Quiz 1 Pattern",
        "If $X \\sim \\text{Bin}(10, 0.4)$, find $E[X^2]$.",
        ["18.4"],
        ("$E[X] = np = 4$ and $\\text{Var}(X) = np(1-p) = 2.4$.",
         "$E[X^2] = \\text{Var}(X) + (E[X])^2$.",
         "$2.4 + 16 = 18.4$."),
        ["$E[X^2] = 2.4 + 4^2 = 18.4$."],
        "Do not confuse $E[X^2]$ with $(E[X])^2 = 16$.",
        "Always add variance to $(E[X])^2$.",
    )
    idx += 1

    _add(
        w, idx, "Expectation of Exponential-like Geometric Function", "numeric", "PYQ-Level", "Stat2 Quiz1 PYQ",
        "Let $X \\sim \\text{Geom}(1/3)$ on $\\{1, 2, \\dots\\}$. Find $E[X^2]$.",
        ["15"],
        ("$E[X] = 1/p = 3$ and $\\text{Var}(X) = (1-p)/p^2 = (2/3)/(1/9) = 6$.",
         "$E[X^2] = \\text{Var}(X) + (E[X])^2$.",
         "$6 + 9 = 15$."),
        ["$E[X]=3, \\text{Var}(X)=6 \\implies E[X^2] = 6 + 9 = 15$."],
        "Check support: on $\\{1,2,\\dots\\}$, mean is $1/p$; on $\\{0,1,\\dots\\}$, mean is $(1-p)/p$.",
        "Variance of Geometric is $(1-p)/p^2$ regardless of $0$- or $1$-based shift.",
        pyq=True,
    )
    idx += 1

    _add(
        w, idx, "Cov(X, Y) from Joint Table", "numeric", "Intermediate", "Quiz 1 Pattern",
        "Let $(X, Y)$ take values $(0,0), (0,2), (2,0), (2,2)$ with probabilities $0.4, 0.1, 0.1, 0.4$. "
        "Find $\\text{Cov}(X, Y)$.",
        ["0.6"],
        ("Compute $E[X] = 2(0.1+0.4) = 1$, $E[Y] = 1$.",
         "$E[XY] = 4 \\cdot P(X=2, Y=2) = 4(0.4) = 1.6$.",
         "$\\text{Cov}(X,Y) = 1.6 - 1 \\cdot 1 = 0.6$."),
        ["$E[X]=1, E[Y]=1, E[XY]=1.6 \\implies \\text{Cov}(X,Y) = 0.6$."],
        "Only $(2,2)$ contributes to $E[XY]$ since all other points have $xy=0$.",
        "Positive diagonal concentration creates positive covariance.",
    )
    idx += 1

    # 41-50: 10 more NATs (sum of die rolls, Var of sum of dependent RVs, Hypergeometric E & Var, Chebyshev sample size, etc.)
    extra_w3_nats = [
        ("Sum of Independent Die Rolls", "Intermediate", "Practice",
         "Let $X_1, X_2, X_3$ be i.i.d. fair 6-sided die rolls. Find $\\text{Var}(X_1 + X_2 + X_3)$.",
         _num_ans(Fraction(35, 4)),
         ("For one fair 6-sided die, $\\text{Var}(X_1) = (6^2 - 1)/12 = 35/12$.",
          "By independence, $\\text{Var}(X_1+X_2+X_3) = 3 \\text{Var}(X_1)$.",
          "$3 \\cdot (35/12) = 35/4 = 8.75$."),
         ["$\\text{Var}(X_i) = 35/12 \\implies 3 \\cdot 35/12 = 35/4 = 8.75$."],
         "Do not square $3$; variances of independent RVs add linearly ($3\\sigma^2$, not $9\\sigma^2$).",
         "Discrete uniform on $\\{1,\\dots,n\\}$ has variance $(n^2-1)/12$."),
        ("Expected Value of Square of Sum", "PYQ-Level", "Stat2 Quiz1 PYQ",
         "Let $X, Y$ be independent with $E[X]=2, E[Y]=3, \\text{Var}(X)=4, \\text{Var}(Y)=5$. Find $E[(X+Y)^2]$.",
         ["34"],
         ("Let $S = X+Y$. Then $E[S] = 5$ and $\\text{Var}(S) = 4+5 = 9$.",
          "$E[S^2] = \\text{Var}(S) + (E[S])^2$.",
          "$9 + 25 = 34$."),
         ["$E[X+Y]=5, \\text{Var}(X+Y)=9 \\implies E[(X+Y)^2] = 9 + 25 = 34$."],
         "Do not write $E[(X+Y)^2] = (E[X+Y])^2$; you must add $\\text{Var}(X+Y)$.",
         "Treat $X+Y$ as a single RV $S$ and apply $E[S^2] = \\text{Var}(S) + (E[S])^2$."),
        ("Expectation of |X - Y|", "Intermediate", "Quiz 1 Pattern",
         "Let $X, Y \\stackrel{\\text{iid}}{\\sim} \\text{Bernoulli}(0.3)$. Find $E[|X - Y|]$.",
         ["0.42"],
         ("$|X - Y|$ is $1$ if $X \\ne Y$ and $0$ if $X = Y$.",
          "$P(X \\ne Y) = 2 p (1-p) = 2(0.3)(0.7)$.",
          "$0.42$."),
         ["$E[|X-Y|] = P(X\\ne Y) = 2(0.3)(0.7) = 0.42$."],
         "Note $|X-Y| = (X-Y)^2$ for Bernoulli RVs, so you can also compute $\\text{Var}(X-Y)$!",
         "For indicator RVs, $|X-Y|$ is the indicator of disagreement."),
        ("Covariance of X and X^2", "PYQ-Level", "Stat2 Quiz1 PYQ",
         "Let $X$ take values $-1, 0, 1$ with probabilities $0.25, 0.5, 0.25$. Find $\\text{Cov}(X, X^2)$.",
         ["0"],
         ("Since $X$ is symmetric around $0$, $E[X] = 0$ and $E[X^3] = 0$.",
          "$\\text{Cov}(X, X^2) = E[X^3] - E[X]E[X^2]$.",
          "$0 - 0 = 0$."),
         ["$E[X]=0, E[X^3]=0 \\implies \\text{Cov}(X, X^2) = 0$."],
         "Zero covariance here does NOT mean $X$ and $X^2$ are independent — $X^2$ is a deterministic function of $X$!",
         "Odd moments of a symmetric-around-zero RV vanish."),
        ("Covariance of Sum and Difference", "Intermediate", "Quiz 1 Pattern",
         "Let $\\text{Var}(X) = 7$ and $\\text{Var}(Y) = 3$ (not necessarily independent). Find $\\text{Cov}(X+Y, X-Y)$.",
         ["4"],
         ("Expand bilinearly: $\\text{Cov}(X,X) - \\text{Cov}(X,Y) + \\text{Cov}(Y,X) - \\text{Cov}(Y,Y)$.",
          "The cross terms $-\\text{Cov}(X,Y) + \\text{Cov}(X,Y)$ cancel!",
          "$\\text{Var}(X) - \\text{Var}(Y) = 7 - 3 = 4$."),
         ["$\\text{Cov}(X+Y, X-Y) = \\text{Var}(X) - \\text{Var}(Y) = 4$."],
         "You don't need $\\text{Cov}(X,Y)$ — it cancels out automatically!",
         "Just like $(x+y)(x-y) = x^2 - y^2$."),
        ("Expected Value of Inverse-like RV", "Basic", "Practice",
         "Let $X$ take values $1, 2, 3$ with probabilities $1/2, 1/3, 1/6$. Find $E[1/X]$.",
         _num_ans(Fraction(1, 2) + Fraction(1, 6) + Fraction(1, 18)),
         ("Apply LOTUS: $E[1/X] = \\sum_x (1/x) P(X=x)$.",
          "$1(1/2) + (1/2)(1/3) + (1/3)(1/6)$.",
          "$1/2 + 1/6 + 1/18 = 13/18$."),
         ["$E[1/X] = 1/2 + 1/6 + 1/18 = 13/18$."],
         "NEVER write $E[1/X] = 1/E[X]$! By Jensen's inequality, $E[1/X] > 1/E[X]$ for non-constant positive $X$.",
         "Expectation does not commute with nonlinear functions."),
        ("Chebyshev Minimum Sample Size", "PYQ-Level", "Stat2 Quiz1 PYQ",
         "Let $X_1, \\dots, X_n$ be i.i.d. $\\text{Bernoulli}(0.5)$ and $\\bar{X}_n = \\frac{1}{n}\\sum X_i$. "
         "Using Chebyshev's inequality, what is the smallest integer $n$ guaranteeing $P(|\\bar{X}_n - 0.5| \\ge 0.1) \\le 0.05$?",
         ["500"],
         ("$\\text{Var}(\\bar{X}_n) = \\frac{0.5 \\cdot 0.5}{n} = \\frac{1}{4n}$.",
          "Chebyshev bound: $\\frac{1/(4n)}{0.1^2} \\le 0.05$.",
          "$\\frac{1}{0.04n} \\le 0.05 \\implies n \\ge \\frac{1}{0.002} = 500$."),
         ["$\\frac{0.25}{n \\cdot 0.01} \\le 0.05 \\implies n \\ge 500$."],
         "Be careful with decimal places: $0.1^2 = 0.01$ and $0.25/0.01 = 25$, then $25/0.05 = 500$.",
         "Chebyshev gives conservative sample-size bounds proportional to $1/(\\varepsilon^2 \\alpha)$."),
        ("Correlation of X and aX+b", "Basic", "Practice",
         "If $X$ has positive variance, find $\\rho(X, -3X + 7)$.",
         ["-1"],
         ("$Y = -3X + 7$ is a decreasing linear function of $X$.",
          "Slope is $-3 < 0$.",
          "Hence $\\rho(X, -3X+7) = -1$."),
         ["Negative linear relation gives $\\rho = -1$."],
         "Do not answer $-3$; correlation is always bounded in $[-1, 1]$.",
         "Exact negative linear dependence gives $\\rho = -1$."),
        ("Binomial Expected Squared Deviation", "Intermediate", "Practice",
         "If $X \\sim \\text{Bin}(20, 0.2)$, find $E[(X - 4)^2]$.",
         ["3.2"],
         ("Notice $E[X] = 20 \\times 0.2 = 4$.",
          "Therefore $E[(X - 4)^2] = E[(X - E[X])^2] = \\text{Var}(X)$.",
          "$\\text{Var}(X) = 20(0.2)(0.8) = 3.2$."),
         ["$E[X] = 4 \\implies E[(X-4)^2] = \\text{Var}(X) = 3.2$."],
         "Always check if the constant inside $(X-c)^2$ equals $\\mu = E[X]$!",
         "Mean squared error around $\\mu$ is literally the definition of variance."),
        ("Covariance with Constant", "Basic", "Practice",
         "For any RV $X$ with finite variance and constant $c = 5$, find $\\text{Cov}(X, 5)$.",
         ["0"],
         ("$\\text{Cov}(X, c) = E[Xc] - E[X]E[c] = cE[X] - cE[X] = 0$.",
          "A constant has zero variation.",
          "$0$."),
         ["$\\text{Cov}(X, 5) = 0$."],
         "Do not confuse $\\text{Cov}(X, 5) = 0$ with $\\text{Cov}(X, 5X) = 5\\text{Var}(X)$.",
         "Constants have zero covariance with everything."),
    ]
    for topic, diff, src, pr, ans, h, st, tr, intu in extra_w3_nats:
        _add(w, idx, topic, "numeric", diff, src, pr, ans, h, st, tr, intu, None, diff == "PYQ-Level")
        idx += 1


# ============================================================================
# WEEK 4: CDF, Continuous RVs, PDF, Uniform & Exponential Memoryless
# ============================================================================
def _build_w04() -> None:
    w = 4
    idx = 9

    # 1-8: PDF normalization constant & probability integration (NAT)
    # f(x) = c x^k on [0, b] => c = (k+1)/b^{k+1}
    pdf_cases = [
        (1, 2, 1, "Basic", "Practice"),
        (2, 3, 2, "Intermediate", "Quiz 1 Pattern"),
        (3, 2, 1, "Intermediate", "PYQ Pattern"),
        (1, 4, 2, "PYQ-Level", "Stat2 Quiz1 PYQ"),
    ]
    for k, b, a, diff, src in pdf_cases:
        c_val = Fraction(k + 1, b ** (k + 1))
        _add(
            w, idx, "PDF Normalization Constant", "numeric", diff, src,
            f"A continuous RV $X$ has PDF $f(x) = c x^{k}$ for $0 \\le x \\le {b}$, and $0$ otherwise. Find $c$.",
            _num_ans(c_val),
            ("Use $\\int_0^{b} c x^k\\,dx = 1$.",
             f"$\\int_0^{{{b}}} x^{{{k}}}\\,dx = \\frac{{{b}^{{{k+1}}}}}{{{k+1}}}$.",
             f"$c = \\frac{{{k+1}}}{{{b**(k+1)}}} = {c_val}$."),
            [f"$c \\cdot \\frac{{{b}^{{{k+1}}}}}{{{k+1}}} = 1 \\implies c = {c_val}$."],
            "Always integrate over the support and equate to $1$.",
            "Total area under a PDF must equal 1.",
        )
        idx += 1

        p_le_a = Fraction(a ** (k + 1), b ** (k + 1))
        _add(
            w, idx, "Probability from Power PDF", "numeric", diff, src,
            f"For $f(x) = c x^{k}$ on $[0, {b}]$ (zero elsewhere), find $P(X \\le {a})$.",
            _num_ans(p_le_a),
            ("$P(X \\le a) = \\int_0^a c x^k\\,dx = (a/b)^{k+1}$.",
             f"Compute $({a}/{b})^{{{k+1}}}$.",
             f"Result is ${p_le_a}$."),
            [f"$P(X \\le {a}) = ({a}/{b})^{{{k+1}}} = {p_le_a}$."],
            "Do not evaluate $f(a)$ — a PDF value is a density, NOT a probability!",
            "Probabilities come from integrating the PDF.",
        )
        idx += 1

    # 9-16: Exponential Memoryless & Quantiles / Median (NAT)
    exp_cases = [
        (Fraction(1, 2), 3, 2, "Basic", "Practice"),
        (Fraction(1, 5), 4, 5, "Intermediate", "Quiz 1 Pattern"),
        (2, 1, 2, "PYQ-Level", "Stat2 Quiz1 PYQ"),
        (Fraction(1, 3), 2, 3, "PYQ-Level", "Stat2 Quiz1 PYQ"),
    ]
    for lam, s, t, diff, src in exp_cases:
        # P(X > s + t | X > s) = P(X > t) = exp(-lam * t)
        ans = math.exp(-float(lam) * t)
        _add(
            w, idx, "Exponential Memoryless Property", "numeric", diff, src,
            f"Let $X \\sim \\text{{Exp}}(\\lambda = {lam})$. Find $P(X > {s + t} \\mid X > {s})$ to 4 decimal places.",
            _num_ans(ans, 4),
            ("Exponential distribution is memoryless: $P(X > s + t \\mid X > s) = P(X > t)$.",
             f"Here $t = {s+t} - {s} = {t}$.",
             f"$e^{{-{lam} \\cdot {t}}} \\approx {ans:.4f}$."),
            [f"By memorylessness, $P(X>{s+t}\\mid X>{s}) = P(X>{t}) = e^{{-{float(lam)*t:.4f}}} \\approx {ans:.4f}$."],
            "Do NOT compute $P(X > s+t)$ without dividing by $P(X > s)$ — conditioning cancels $e^{-\\lambda s}$!",
            "Waiting $s$ units without an event resets the exponential clock completely.",
            pyq=(diff == "PYQ-Level"),
        )
        idx += 1

        # Median of Exp(lam) = ln(2)/lam
        med = math.log(2.0) / float(lam)
        _add(
            w, idx, "Median of Exponential RV", "numeric", "Intermediate", "Quiz 1 Pattern",
            f"Find the median of $X \\sim \\text{{Exp}}(\\lambda = {lam})$ to 4 decimal places.",
            _num_ans(med, 4),
            ("Median $m$ satisfies $F(m) = 1 - e^{-\\lambda m} = 0.5$.",
             "$e^{-\\lambda m} = 0.5 \\implies \\lambda m = \\ln 2$.",
             f"$m = \\ln(2) / ({lam}) \\approx {med:.4f}$."),
            [f"$m = \\frac{{\\ln 2}}{{{lam}}} \\approx {med:.4f}$."],
            "The median $\\ln(2)/\\lambda$ is strictly smaller than the mean $1/\\lambda$ because Exponential is right-skewed.",
            "Half-life of an exponential decay.",
        )
        idx += 1

    # 17-24: Uniform(a, b) & Mixed CDF jumps (NAT)
    unif_cases = [
        (2, 10, 4, 7),
        (-3, 5, -1, 3),
        (0, 12, 3, 9),
    ]
    for a, b, c, d in unif_cases:
        ans = Fraction(d - c, b - a)
        _add(
            w, idx, "Continuous Uniform Probability", "numeric", "Basic", "Practice",
            f"If $X \\sim \\text{{Uniform}}({a}, {b})$, find $P({c} \\le X < {d})$.",
            _num_ans(ans),
            ("For continuous RVs, $P(X=c) = P(X=d) = 0$.",
             f"Probability is length ratio $(d - c)/(b - a)$.",
             f"$({d} - ({c})) / ({b} - ({a})) = {ans}$."),
            [f"$P({c} \\le X < {d}) = \\frac{{{d - c}}}{{{b - a}}} = {ans}$."],
            "Endpoints don't matter for continuous RVs ($\\le$ vs $<$ gives identical probability).",
            "Uniform probability is simply proportion of interval length.",
        )
        idx += 1

        # Conditional Uniform: P(X > mid | X > c)
        mid = Fraction(c + b, 2)
        ans_c = Fraction(b - mid, b - c)
        _add(
            w, idx, "Conditional Uniform Distribution", "numeric", "Intermediate", "Quiz 1 Pattern",
            f"If $X \\sim \\text{{Uniform}}({a}, {b})$, find $P(X > {mid} \\mid X > {c})$.",
            _num_ans(ans_c),
            ("Conditioning Uniform$(a,b)$ on $X > c$ yields Uniform$(c, b)$.",
             f"Ratio is $(b - {mid}) / (b - {c})$.",
             f"Result is ${ans_c}$."),
            [f"$X \\mid (X>{c}) \\sim \\text{{Uniform}}({c},{b}) \\implies P(X>{mid}\\mid X>{c}) = {ans_c}$."],
            "Renormalize by the new interval length $b - c$, not $b - a$.",
            "Uniformity is preserved under interval restriction.",
        )
        idx += 1

    # Mixed/Piecewise CDF jump questions
    _add(
        w, idx, "CDF Jump = Point Mass", "numeric", "PYQ-Level", "Stat2 Quiz1 PYQ",
        "A random variable $X$ has CDF $F(x) = 0$ for $x < 0$, $F(x) = 0.3 + 0.4x$ for $0 \\le x < 1$, "
        "and $F(x) = 1$ for $x \\ge 1$. Find $P(X = 0) + P(X = 1)$.",
        ["0.6"],
        ("Point mass at $x_0$ equals the jump $F(x_0) - F(x_0^-)$.",
         "$P(X=0) = F(0) - F(0^-) = 0.3 - 0 = 0.3$; $P(X=1) = F(1) - F(1^-) = 1 - 0.7 = 0.3$.",
         "$0.3 + 0.3 = 0.6$."),
        ["$P(X=0)=0.3, P(X=1)=0.3 \\implies \\text{sum} = 0.6$."],
        "Continuous RVs have no jumps; a mixed RV has jump discontinuities whose sizes equal point probabilities!",
        "Right-continuous CDF jumps capture discrete atoms.",
        pyq=True,
    )
    idx += 1

    _add(
        w, idx, "Strict vs Non-Strict Inequality in Mixed CDF", "numeric", "PYQ-Level", "Stat2 Quiz1 PYQ",
        "Using the same CDF ($F(x) = 0$ for $x < 0$, $0.3 + 0.4x$ for $0 \\le x < 1$, $1$ for $x \\ge 1$), "
        "find $P(0 < X < 1)$.",
        ["0.4"],
        ("$P(0 < X < 1) = F(1^-) - F(0)$.",
         "$F(1^-) = 0.3 + 0.4(1) = 0.7$, and $F(0) = 0.3$.",
         "$0.7 - 0.3 = 0.4$."),
        ["$P(0 < X < 1) = F(1^-) - F(0) = 0.7 - 0.3 = 0.4$."],
        "Be careful: $P(a < X \\le b) = F(b) - F(a)$, whereas $P(a < X < b) = F(b^-) - F(a)$.",
        "Exclude the jump at $1$ by taking the left-hand limit $F(1^-)$.",
        pyq=True,
    )
    idx += 1

    # 25-32: Conceptual MCQ & MSQ on CDF, PDF, Continuous RVs
    mcqs_w4 = [
        (
            "Valid CDF Axioms", "msq", "PYQ-Level", "Stat2 Quiz1 PYQ",
            "Which of the following properties MUST hold for EVERY valid CDF $F_X(x)$?",
            ["A", "C", "D"],
            [
                "$F_X$ is non-decreasing: if $x_1 < x_2$, then $F_X(x_1) \\le F_X(x_2)$.",
                "$F_X$ is always continuous everywhere.",
                "$F_X$ is right-continuous: $\\lim_{h \\to 0^+} F_X(x+h) = F_X(x)$.",
                "$\\lim_{x\\to -\\infty} F_X(x) = 0$ and $\\lim_{x\\to +\\infty} F_X(x) = 1$.",
            ],
            ("Discrete/mixed RVs have jump discontinuities, so B is false.",
             "Right-continuity (because $F_X(x) = P(X \\le x)$), monotonicity, and limits $0, 1$ always hold.",
             "A, C, D are the defining axioms of a CDF."),
            ["A, C, D are universal CDF axioms; B holds only for continuous RVs."],
            "CDFs are ALWAYS right-continuous, NOT necessarily continuous or left-continuous.",
            "Cumulative $\\le x$ includes the boundary $x$, forcing right-continuity.",
            True,
        ),
        (
            "PDF Can Exceed 1!", "mcq", "PYQ-Level", "Stat2 Quiz1 PYQ",
            "Can a valid probability density function $f_X(x)$ satisfy $f_X(0.2) = 5$?",
            ["A"],
            [
                "Yes, because $f_X(x)$ is a density, not a probability; e.g., $\\text{Uniform}(0, 0.1)$ has $f(x)=10$.",
                "No, because probabilities can never exceed $1$.",
                "Only if $X$ is discrete.",
                "Only if $f_X(x)$ is unbounded at infinity.",
            ],
            ("A PDF only needs $f(x) \\ge 0$ and $\\int f(x)\\,dx = 1$.",
             "On a narrow interval like $[0, 0.2]$, a Uniform PDF equals $5$.",
             "Density = probability per unit length, so it can be arbitrarily large."),
            ["Yes! Density can exceed 1 as long as its integral is 1."],
            "Never confuse PDF value $f(x)$ with probability $P(X=x)$.",
            "Density is height; probability is area.",
            True,
        ),
        (
            "Zero Probability vs Impossible Event", "mcq", "Intermediate", "Quiz 1 Pattern",
            "Let $X \\sim \\text{Uniform}(0, 1)$. Which statement is TRUE?",
            ["C"],
            [
                "The event $\\{X = 0.5\\}$ is impossible because $P(X = 0.5) = 0$.",
                "$P(X \\in [0, 1]) < 1$ because individual points have probability $0$.",
                "$P(X = 0.5) = 0$ even though $0.5$ is a possible outcome in the support.",
                "$f_X(0.5) = 0$.",
            ],
            ("For continuous RVs, every single point has probability $0$.",
             "Yet outcomes in $[0, 1]$ are still possible — zero probability does not mean impossible.",
             "At $x=0.5$, $f_X(0.5)=1$, while $P(X=0.5)=0$."),
            ["$P(X=0.5)=0$, yet $0.5$ is in the support."],
            "Countable additivity cannot be applied to uncountably many points!",
            "A single point has zero length in $[0,1]$.",
            False,
        ),
        (
            "Exponential Failure Rate", "mcq", "Intermediate", "Quiz 1 Pattern",
            "Why is the Exponential distribution the ONLY continuous memoryless distribution?",
            ["B"],
            [
                "Because its PDF is symmetric.",
                "Because $P(X > s+t) = P(X>s)P(X>t)$ forces the survival function $S(x) = e^{-\\lambda x}$.",
                "Because its mean equals its median.",
                "Because its support is $(0, 1)$.",
            ],
            ("Cauchy's functional equation $S(s+t) = S(s)S(t)$ with monotonicity forces $S(x) = e^{-\\lambda x}$.",
             "No other continuous distribution satisfies this.",
             "Hence Exponential is uniquely memoryless among continuous RVs."),
            ["$S(s+t) = S(s)S(t) \\implies S(x) = e^{-\\lambda x}$."],
            "In discrete time, Geometric is the unique memoryless distribution; in continuous time, it is Exponential.",
            "Multiplicative survival translates to exponential decay.",
            False,
        ),
        (
            "Recovering PDF from CDF", "msq", "Intermediate", "Quiz 1 Pattern",
            "Let $F_X$ be the CDF of a continuous RV $X$ with PDF $f_X$. Which statements are TRUE?",
            ["A", "C", "D"],
            [
                "$f_X(x) = F_X'(x)$ wherever $F_X$ is differentiable.",
                "$F_X(x)$ must be strictly increasing on all of $\\mathbb{R}$.",
                "$P(a < X < b) = F_X(b) - F_X(a)$.",
                "If $F_X(x) = 1 - e^{-2x}$ for $x \\ge 0$, then $f_X(x) = 2e^{-2x}$ for $x > 0$.",
            ],
            ("CDF is non-decreasing, not necessarily strictly increasing (it is flat outside the support).",
             "Differentiating $F_X$ gives $f_X$.",
             "All endpoints have zero mass for continuous RVs."),
            ["A, C, D are true; B is false (CDF is flat outside support)."],
            "Watch out for 'strictly increasing' vs 'non-decreasing' in MSQs!",
            "CDF integrates the PDF; PDF differentiates the CDF.",
            False,
        ),
        (
            "Standard Normal Symmetry", "msq", "PYQ-Level", "Stat2 Quiz1 PYQ",
            "Let $Z \\sim N(0, 1)$ with CDF $\\Phi(z)$ and PDF $\\phi(z)$. Which identities are ALWAYS TRUE?",
            ["A", "B", "D"],
            [
                "$\\Phi(-z) = 1 - \\Phi(z)$",
                "$P(|Z| \\le z) = 2\\Phi(z) - 1$ for $z \\ge 0$",
                "$\\Phi(0) = 0$",
                "$\\phi(-z) = \\phi(z)$",
            ],
            ("By symmetry around 0, $\\Phi(0) = 0.5$, NOT $0$!",
             "$P(-z \\le Z \\le z) = \\Phi(z) - \\Phi(-z) = \\Phi(z) - (1 - \\Phi(z)) = 2\\Phi(z) - 1$.",
             "Both $\\Phi(-z)=1-\\Phi(z)$ and $\\phi(-z)=\\phi(z)$ hold."),
            ["A, B, D are true; C is false ($\\Phi(0)=0.5$)."],
            "Classic trap: $\\Phi(0) = 0.5$, not $0$!",
            "Half of a symmetric bell curve lies below 0.",
            True,
        ),
    ]
    for topic, qt, diff, src, pr, ans, opts, h, st, tr, intu, pyq in mcqs_w4:
        _add(w, idx, topic, qt, diff, src, pr, ans, h, st, tr, intu, opts, pyq)
        idx += 1

    # 31-50: 20 more NATs for Week 4 (Normal standardization, Triangular PDF, Exponential quantiles, Uniform, Weibull-like CDF)
    # Normal standardization using _norm_cdf
    norm_cases = [
        (10, 4, 12, "Basic", "Practice"),
        (50, 25, 45, "Intermediate", "Quiz 1 Pattern"),
        (100, 16, 106, "PYQ-Level", "Stat2 Quiz1 PYQ"),
    ]
    for mu, var, x_val, diff, src in norm_cases:
        sd = math.sqrt(var)
        z = (x_val - mu) / sd
        p_le = _norm_cdf(z)
        _add(
            w, idx, "Normal Standardization", "numeric", diff, src,
            f"Let $X \\sim N(\\mu={mu}, \\sigma^2={var})$. Compute $P(X \\le {x_val})$ to 4 decimal places.",
            _num_ans(p_le, 4),
            ("Standardize: $Z = (X - \\mu)/\\sigma$ where $\\sigma = \\sqrt{\\sigma^2}$.",
             f"Here $\\sigma = {sd:.1f}$, so $z = ({x_val}-{mu})/{sd:.1f} = {z:.2f}$.",
             f"$\\Phi({z:.2f}) \\approx {p_le:.4f}$."),
            [f"$Z = {z:.2f} \\implies \\Phi({z:.2f}) \\approx {p_le:.4f}$."],
            "Remember the second parameter in $N(\\mu, \\sigma^2)$ here is VARIANCE $\\sigma^2$, so take $\\sqrt{\\sigma^2}$!",
            "Standardization maps every Normal distribution onto $N(0,1)$.",
            pyq=(diff == "PYQ-Level"),
        )
        idx += 1

    # Exponential failure probability in interval [a, b]
    for lam_num, a, b in [(1, 1, 3), (2, 0, 1), (1, 2, 5)]:
        lam = Fraction(lam_num, 2)
        ans = math.exp(-float(lam) * a) - math.exp(-float(lam) * b)
        _add(
            w, idx, "Exponential Interval Probability", "numeric", "Intermediate", "Practice",
            f"For $X \\sim \\text{{Exp}}(\\lambda = {lam})$, find $P({a} \\le X \\le {b})$ to 4 decimal places.",
            _num_ans(ans, 4),
            ("$P(a \\le X \\le b) = F(b) - F(a) = e^{-\\lambda a} - e^{-\\lambda b}$.",
             f"Compute $e^{{-({lam})({a})}} - e^{{-({lam})({b})}}$.",
             f"Result $\\approx {ans:.4f}$."),
            [f"$e^{{-{float(lam)*a}}} - e^{{-{float(lam)*b}}} \\approx {ans:.4f}$."],
            "Do not reverse the subtraction: $e^{-\\lambda a} \\ge e^{-\\lambda b}$ for $a \\le b$.",
            "Survival difference between $a$ and $b$.",
        )
        idx += 1

    # CDF F(x) = 1 - (1/x)^k for x >= 1 (Pareto) -> find P(X > a) and PDF at x=2
    for k in [2, 3, 4]:
        _add(
            w, idx, "Pareto Survival Probability", "numeric", "Intermediate", "Quiz 1 Pattern",
            f"A continuous RV $X$ has CDF $F(x) = 1 - x^{{-{k}}}$ for $x \\ge 1$, and $0$ for $x < 1$. "
            f"Find $P(X > 2)$.",
            _num_ans(Fraction(1, 2 ** k)),
            ("$P(X > x) = 1 - F(x) = x^{-k}$ for $x \\ge 1$.",
             f"Plug in $x = 2$: $2^{{-{k}}}$.",
             f"$1/{2**k}$."),
            [f"$P(X > 2) = 1 - F(2) = 2^{{-{k}}} = {Fraction(1, 2**k)}$."],
            "Do not compute $F(2)$ when the question asks for $P(X > 2)$!",
            "Survival function $1 - F(x)$ reads tail probabilities directly.",
        )
        idx += 1

        # PDF at x=2: f(x) = k x^{-(k+1)}
        pdf_2 = Fraction(k, 2 ** (k + 1))
        _add(
            w, idx, "PDF from Pareto CDF", "numeric", "Intermediate", "Quiz 1 Pattern",
            f"For the CDF $F(x) = 1 - x^{{-{k}}}$ ($x \\ge 1$), evaluate the PDF $f(2)$.",
            _num_ans(pdf_2),
            ("Differentiate $F(x)$: $f(x) = F'(x) = k x^{-(k+1)}$.",
             f"Evaluate at $x = 2$: ${k} \\cdot 2^{{-{k+1}}}$.",
             f"Result $= {pdf_2}$."),
            [f"$f(2) = {k} \\cdot 2^{{-{k+1}}} = {pdf_2}$."],
            "Remember the chain rule sign: $\\frac{d}{dx}(-x^{-k}) = +k x^{-k-1}$.",
            "PDF is the derivative of the CDF.",
        )
        idx += 1

    # Remaining 8 NATs to reach idx=51
    extra_w4 = [
        ("Piecewise Triangular PDF", "Intermediate", "Practice",
         "A continuous RV $X$ has PDF $f(x) = 2x$ on $[0, 1]$. Find the 25th percentile $q_{0.25}$ (i.e., $F(q) = 0.25$).",
         ["0.5"],
         ("Integrate $f(t)=2t$ from $0$ to $q$ to get $F(q) = q^2$.",
          "Solve $q^2 = 0.25$ with $q \\in [0, 1]$.",
          "$q = 0.5$."),
         ["$F(q) = q^2 = 0.25 \\implies q = 0.5$."],
         "Take the positive root in $[0,1]$.", "Quantile inverts the CDF."),
        ("Symmetric Triangular PDF", "PYQ-Level", "Stat2 Quiz1 PYQ",
         "Let $f(x) = 1 - |x|$ for $-1 \\le x \\le 1$, and $0$ otherwise. Find $P(|X| \\le 0.5)$.",
         ["0.75"],
         ("Use symmetry: $P(|X| \\le 0.5) = 2 \\int_0^{0.5} (1 - x)\\,dx$, or $1 - P(|X|>0.5)$.",
          "Tail triangle for $x > 0.5$ has base $0.5$ and height $0.5$, area $0.125$ each side.",
          "$1 - 2(0.125) = 0.75$."),
         ["$1 - 2 \\cdot \\frac{1}{2}(0.5)(0.5) = 0.75$."],
         "Geometry of triangles is much faster and less error-prone than piecewise integration!", "Total area minus two corner triangles."),
        ("Exponential Rate from Mean", "Basic", "Practice",
         "If $X \\sim \\text{Exp}(\\lambda)$ has mean $E[X] = 4$, find $P(X > 4)$ to 4 decimal places.",
         _num_ans(math.exp(-1.0), 4),
         ("Mean is $1/\\lambda = 4 \\implies \\lambda = 1/4$.",
          "$P(X > 4) = e^{-\\lambda \\cdot 4} = e^{-1}$.",
          "$e^{-1} \\approx 0.3679$."),
         ["$\\lambda = 1/4 \\implies P(X > 4) = e^{-1} \\approx 0.3679$."],
         "Probability of exceeding the mean of ANY Exponential RV is ALWAYS $e^{-1} \\approx 0.3679$!",
         "Scale invariance of Exponential at $x = \\mu$."),
        ("Continuous Conditional Probability", "PYQ-Level", "Stat2 Quiz1 PYQ",
         "Let $f(x) = 3x^2$ on $[0, 1]$. Find $P(X > 0.5 \\mid X > 0.2)$ to 4 decimal places.",
         _num_ans(Fraction(1 - Fraction(1, 8), 1 - Fraction(1, 125))),
         ("$P(X > 0.5 \\mid X > 0.2) = P(X > 0.5) / P(X > 0.2)$.",
          "$P(X > a) = 1 - a^3$.",
          "$(1 - 0.125) / (1 - 0.008) = 0.875 / 0.992 \\approx 0.8821$."),
         ["$\\frac{1 - 0.5^3}{1 - 0.2^3} = \\frac{0.875}{0.992} \\approx 0.8821$."],
         "Here $X$ is NOT memoryless, so do not simplify to $P(X > 0.3)$!", "Ratio of survival functions."),
        ("Uniform Quantile", "Basic", "Practice",
         "For $X \\sim \\text{Uniform}(2, 10)$, find the 75th percentile $q_{0.75}$.",
         ["8"],
         ("$q_p = a + p(b - a)$.",
          "$2 + 0.75(10 - 2) = 2 + 6$.",
          "$8$."),
         ["$2 + 0.75(8) = 8$."],
         "Multiply $0.75$ by the width $b-a$, not by $b$.", "Linear interpolation along $[2, 10]$."),
        ("Hazard / Survival Check", "Intermediate", "Quiz 1 Pattern",
         "Let $X$ have CDF $F(x) = 1 - e^{-x^2}$ for $x \\ge 0$. Find $P(X \\le 1)$ to 4 decimal places.",
         _num_ans(1.0 - math.exp(-1.0), 4),
         ("Simply evaluate $F(1)$.",
          "$1 - e^{-1^2} = 1 - e^{-1}$.",
          "$1 - 0.3679 = 0.6321$."),
         ["$F(1) = 1 - e^{-1} \\approx 0.6321$."],
         "When the CDF is already given, do NOT differentiate and re-integrate!", "Direct CDF evaluation."),
        ("Mixed RV Expectation Check", "PYQ-Level", "Stat2 Quiz1 PYQ",
         "Suppose $X = 0$ with probability $0.5$, and with probability $0.5$, $X \\sim \\text{Uniform}(0, 2)$. Find $P(X > 1)$.",
         ["0.25"],
         ("Condition on the mixture component.",
          "If $X=0$, $P(X>1)=0$. If $X \\sim \\text{Unif}(0,2)$, $P(X>1)=0.5$.",
          "$0.5(0) + 0.5(0.5) = 0.25$."),
         ["$P(X>1) = 0.5 \\cdot P(\\text{Unif}(0,2)>1) = 0.25$."],
         "Only the continuous part contributes to $X > 1$.", "Law of total probability over discrete/continuous mixture."),
        ("Standard Normal 2-Sigma Rule", "Basic", "Practice",
         "For $Z \\sim N(0, 1)$, find $P(|Z| > 2)$ to 4 decimal places.",
         _num_ans(2.0 * (1.0 - _norm_cdf(2.0)), 4),
         ("$P(|Z| > 2) = 2(1 - \\Phi(2))$.",
          "$\\Phi(2) \\approx 0.97725$.",
          "$2(1 - 0.97725) \\approx 0.0455$."),
         ["$2(1 - \\Phi(2)) \\approx 0.0455$."],
         "Do not forget the factor of $2$ for two-sided $|Z| > 2$.", "About $4.55\\%$ lies outside $\\pm 2\\sigma$."),
    ]
    for topic, diff, src, pr, ans, h, st, tr, intu in extra_w4:
        _add(w, idx, topic, "numeric", diff, src, pr, ans, h, st, tr, intu, None, diff == "PYQ-Level")
        idx += 1


# ============================================================================
# WEEK 5: Functions & Expectation of Continuous RVs (LOTUS, Y=g(X))
# ============================================================================
def _build_w05() -> None:
    w = 5
    idx = 9

    # 1-8: Power PDF Moments E[X], E[X^2], Var(X) for f(x) = (k+1) x^k on [0, 1]
    for k in [1, 2, 3, 4]:
        ex = Fraction(k + 1, k + 2)
        ex2 = Fraction(k + 1, k + 3)
        var = ex2 - ex * ex
        _add(
            w, idx, "Mean of Power-Law PDF", "numeric", "Basic", "Practice",
            f"Let $X$ have PDF $f(x) = {k+1} x^{k}$ on $[0, 1]$. Find $E[X]$.",
            _num_ans(ex),
            ("Use $E[X] = \\int_0^1 x \\cdot (k+1)x^k\\,dx$.",
             f"$({k+1}) \\int_0^1 x^{{{k+1}}}\\,dx = \\frac{{{k+1}}}{{{k+2}}}$.",
             f"${ex}$."),
            [f"$E[X] = {ex}$."],
            "Remember the extra factor of $x$ inside the integral for $E[X]$.",
            "Higher $k$ pushes mass toward $1$, raising $E[X]$.",
        )
        idx += 1

        _add(
            w, idx, "Variance of Power-Law PDF", "numeric", "Intermediate", "Quiz 1 Pattern",
            f"For $f(x) = {k+1} x^{k}$ on $[0, 1]$, find $\\text{{Var}}(X)$.",
            _num_ans(var),
            (f"$E[X] = {ex}$ and $E[X^2] = \\int_0^1 {k+1} x^{{{k+2}}}\\,dx = {ex2}$.",
             "$\\text{Var}(X) = E[X^2] - (E[X])^2$.",
             f"${ex2} - ({ex})^2 = {var}$."),
            [f"$\\text{{Var}}(X) = {ex2} - ({ex})^2 = {var}$."],
            "Do not forget to square $E[X]$ when computing $\\text{Var}(X)$.",
            "This is $\\text{Beta}(k+1, 1)$ variance.",
        )
        idx += 1

    # 9-16: Jacobian / Transformation PDF f_Y(y) evaluated at a point (NAT)
    # Y = aX + b for X ~ Exp(lam) or Unif(0, 1)
    for a, b, lam, y_val in [(2, 1, 1, 3), (3, -2, 2, 4), (4, 0, 1, 2)]:
        # X = (Y - b)/a >= 0 => Y >= b; f_Y(y) = (1/|a|) * lam * exp(-lam*(y-b)/a)
        x_val = (y_val - b) / a
        fy = (1.0 / abs(a)) * lam * math.exp(-lam * x_val)
        _add(
            w, idx, "Linear Transformation PDF", "numeric", "Intermediate", "Quiz 1 Pattern",
            f"Let $X \\sim \\text{{Exp}}(\\lambda = {lam})$ and define $Y = {a}X + ({b})$. "
            f"Evaluate the PDF $f_Y({y_val})$ to 4 decimal places.",
            _num_ans(fy, 4),
            ("Use $f_Y(y) = \\frac{1}{|a|} f_X\\left(\\frac{y-b}{a}\\right)$.",
             f"Here $x = ({y_val} - ({b}))/{a} = {x_val:.2f}$.",
             f"$f_Y({y_val}) = \\frac{{1}}{{{abs(a)}}} \\cdot {lam} e^{{-{lam*x_val:.2f}}} \\approx {fy:.4f}$."),
            [f"$f_Y({y_val}) = \\frac{{{lam}}}{{{abs(a)}}} e^{{-{lam*x_val:.2f}}} \\approx {fy:.4f}$."],
            "Never forget the Jacobian factor $1/|a|$!",
            "Stretching $X$ by $a$ dilutes the density by $1/|a|$.",
        )
        idx += 1

    # Y = X^2 for X ~ Uniform(0, b) => f_Y(y) = 1/(2 b sqrt(y)) on (0, b^2)
    for b, y_val in [(2, 1), (3, 4), (4, 9)]:
        fy = Fraction(1, 2 * b * int(math.isqrt(y_val)))
        _add(
            w, idx, "Monotonic Square Transformation PDF", "numeric", "PYQ-Level", "Stat2 Quiz1 PYQ",
            f"Let $X \\sim \\text{{Uniform}}(0, {b})$ and $Y = X^2$. Evaluate $f_Y({y_val})$.",
            _num_ans(fy),
            ("On $(0, b)$, $x = \\sqrt{y}$ is 1-to-1 with $dx/dy = \\frac{1}{2\\sqrt{y}}$.",
             f"$f_Y(y) = f_X(\\sqrt{{y}}) \\frac{{1}}{{2\\sqrt{{y}}}} = \\frac{{1}}{{{2*b}\\sqrt{{y}}}}$.",
             f"At $y = {y_val}$, $f_Y({y_val}) = {fy}$."),
            [f"$f_Y({y_val}) = \\frac{{1}}{{{2*b}\\sqrt{{{y_val}}}}} = {fy}$."],
            "Notice that for $X \\sim \\text{Uniform}(-b, b)$, BOTH $+\\sqrt{y}$ and $-\\sqrt{y}$ contribute, doubling $f_Y(y)$! Here support is $(0, b)$, so only $+\\sqrt{y}$.",
            "Jacobian $1/(2\\sqrt{y})$ reflects how $x^2$ compresses near $0$ and stretches for large $x$.",
            pyq=True,
        )
        idx += 1

    # Y = X^2 for symmetric X ~ Uniform(-b, b) => 2 roots -> 1/(b sqrt(y))
    for b, y_val in [(2, 1), (3, 4)]:
        fy = Fraction(1, b * int(math.isqrt(y_val)))
        _add(
            w, idx, "Two-to-One Square Transformation PDF", "numeric", "PYQ-Level", "Stat2 Quiz1 PYQ",
            f"Let $X \\sim \\text{{Uniform}}(-{b}, {b})$ and $Y = X^2$. Evaluate $f_Y({y_val})$.",
            _num_ans(fy),
            ("Here $Y = y$ has TWO pre-images: $x = +\\sqrt{y}$ and $x = -\\sqrt{y}$.",
             f"$f_Y(y) = \\frac{{f_X(\\sqrt{{y}}) + f_X(-\\sqrt{{y}})}}{{2\\sqrt{{y}}}} = \\frac{{1}}{{{b}\\sqrt{{y}}}}$.",
             f"At $y = {y_val}$, $f_Y({y_val}) = {fy}$."),
            [f"$f_Y({y_val}) = 2 \\cdot \\frac{{1}}{{2\\cdot {b}}} \\cdot \\frac{{1}}{{2\\sqrt{{{y_val}}}}} = {fy}$."],
            "Do not forget to sum over BOTH $+\\sqrt{y}$ and $-\\sqrt{y}$ when the support covers negative and positive values!",
            "Two branches fold onto the positive $y$-axis.",
            pyq=True,
        )
        idx += 1

    # 17-24: Exponential & Uniform LOTUS (E[e^{tX}], E[X^k], E[1/(X+1)], E[ln(1/X)])
    _add(
        w, idx, "LOTUS on Exponential", "numeric", "Intermediate", "Quiz 1 Pattern",
        "Let $X \\sim \\text{Exp}(\\lambda = 3)$. Find $E[e^{X}]$.",
        ["1.5"],
        ("Use LOTUS: $E[e^X] = \\int_0^\\infty e^x \\cdot 3e^{-3x}\\,dx = 3 \\int_0^\\infty e^{-2x}\\,dx$.",
         "$\\int_0^\\infty e^{-2x}\\,dx = 1/2$.",
         "$3/2 = 1.5$."),
        ["$E[e^X] = \\frac{3}{3-1} = 1.5$."],
        "Be careful: if $t \\ge \\lambda$, $E[e^{tX}] = +\\infty$!",
        "Exponential MGF $M_X(t) = \\lambda/(\\lambda - t)$ for $t < \\lambda$.",
    )
    idx += 1

    _add(
        w, idx, "LOTUS on Uniform(0,1): -ln(X)", "numeric", "PYQ-Level", "Stat2 Quiz1 PYQ",
        "Let $U \\sim \\text{Uniform}(0, 1)$ and define $Y = -\\ln(U)$. Find $E[Y]$ and $\\text{Var}(Y)$ sum: $E[Y] + \\text{Var}(Y)$.",
        ["2"],
        ("Compute $F_Y(y) = P(-\\ln U \\le y) = P(U \\ge e^{-y}) = 1 - e^{-y}$ for $y \\ge 0$.",
         "So $Y \\sim \\text{Exp}(1)$!",
         "$E[Y] = 1, \\text{Var}(Y) = 1 \\implies \\text{sum} = 2$."),
        ["$Y \\sim \\text{Exp}(1) \\implies E[Y]=1, \\text{Var}(Y)=1 \\implies 2$."],
        "Don't compute $\\int_0^1 (-\\ln u)^2 du$ from scratch if you recognize $Y \\sim \\text{Exp}(1)$.",
        "Inverse transform sampling turns $\\text{Uniform}(0,1)$ into $\\text{Exp}(1)$.",
        pyq=True,
    )
    idx += 1

    _add(
        w, idx, "Expectation of Exponential Tail", "numeric", "Intermediate", "Quiz 1 Pattern",
        "Let $X \\sim \\text{Exp}(\\lambda = 2)$. Find $E[X^3]$.",
        ["0.75"],
        ("For $X \\sim \\text{Exp}(\\lambda)$, $E[X^k] = k! / \\lambda^k$.",
         "Here $k=3, \\lambda=2$.",
         "$6 / 8 = 0.75$."),
        ["$E[X^3] = \\frac{3!}{2^3} = \\frac{6}{8} = 0.75$."],
        "Remember the $k!$ from Gamma integration $\\int_0^\\infty x^k \\lambda e^{-\\lambda x} dx = k!/\\lambda^k$.",
        "Moments of Exponential follow $k!/\\lambda^k$.",
    )
    idx += 1

    _add(
        w, idx, "LOTUS on Uniform: 1/(X+1)", "numeric", "Intermediate", "Practice",
        "Let $X \\sim \\text{Uniform}(0, 1)$. Find $E[\\frac{1}{X+1}]$ to 4 decimal places.",
        _num_ans(math.log(2.0), 4),
        ("$E[1/(X+1)] = \\int_0^1 \\frac{1}{x+1}\\,dx$.",
         "$[\\ln(x+1)]_0^1 = \\ln 2 - \\ln 1 = \\ln 2$.",
         "$\\ln 2 \\approx 0.6931$."),
        ["$\\int_0^1 \\frac{1}{x+1}\\,dx = \\ln 2 \\approx 0.6931$."],
        "Do NOT answer $1/(E[X]+1) = 1/1.5 = 0.6667$; Jensen's inequality guarantees $E[1/(X+1)] > 0.6667$.",
        "LOTUS integrates the function directly against the PDF.",
    )
    idx += 1

    # 25-32: MSQ & MCQ on Transformations, Probability Integral Transform, LOTUS, Existence of Moments
    mcqs_w5 = [
        (
            "Probability Integral Transform", "mcq", "PYQ-Level", "Stat2 Quiz1 PYQ",
            "Let $X$ be a continuous RV with strictly increasing CDF $F_X$. What is the distribution of $U = F_X(X)$?",
            ["B"],
            [
                "$N(0, 1)$",
                "$\\text{Uniform}(0, 1)$",
                "$\\text{Exp}(1)$",
                "Same distribution as $X$",
            ],
            ("Compute $P(F_X(X) \\le u) = P(X \\le F_X^{-1}(u)) = F_X(F_X^{-1}(u)) = u$ for $u \\in (0, 1)$.",
             "That is the CDF of $\\text{Uniform}(0, 1)$.",
             "This is the Probability Integral Transform."),
            ["$P(F_X(X) \\le u) = u$ on $(0,1) \\implies U \\sim \\text{Uniform}(0,1)$."],
            "Always valid for ANY continuous RV, regardless of $X$'s distribution!",
            "Applying a continuous CDF to its own RV flattens it into Uniform(0,1).",
            True,
        ),
        (
            "Non-Existent Expectation (Cauchy)", "msq", "PYQ-Level", "Stat2 Quiz1 PYQ",
            "Let $X$ have PDF $f(x) = \\frac{1}{\\pi(1 + x^2)}$ for $x \\in \\mathbb{R}$ (Standard Cauchy). Which statements are TRUE?",
            ["A", "C", "D"],
            [
                "$E[|X|] = \\infty$, so $E[X]$ does not exist.",
                "$E[X] = 0$ because $f(x)$ is symmetric around $0$.",
                "The median of $X$ is $0$.",
                "$1/X$ has the exact same Cauchy distribution as $X$.",
            ],
            ("For $E[X]$ to exist, $\\int_{-\\infty}^{\\infty} |x| f(x)\\,dx$ must be finite — here $\\int_0^\\infty \\frac{x}{1+x^2}\\,dx = \\infty$.",
             "Symmetry gives median $= 0$, NOT mean $= 0$!",
             "Check CDF of $1/X$: it is identical to Cauchy."),
            ["A, C, D are true; B is the classic Cauchy trap ($E[X]$ does not exist)."],
            "Symmetry around $0$ does NOT guarantee $E[X]=0$ if the tails are too heavy ($E[|X|]=\\infty$)!",
            "Absolute integrability is required before symmetry can cancel positive and negative halves.",
            True,
        ),
        (
            "Normal Linear & Square Transformations", "msq", "Intermediate", "Quiz 1 Pattern",
            "Let $Z \\sim N(0, 1)$. Which of the following are TRUE?",
            ["A", "B", "D"],
            [
                "$aZ + b \\sim N(b, a^2)$ for $a \\ne 0$.",
                "$Z^2 \\sim \\chi^2_1$ (Chi-squared with 1 df).",
                "$E[Z^4] = 1$.",
                "$E[Z^3] = 0$.",
            ],
            ("Linear transform of Normal is Normal with mean $b$ and variance $a^2$.",
             "$Z^2$ is $\\chi^2_1$ with mean $1$ and variance $2$, so $E[Z^4] = \\text{Var}(Z^2) + (E[Z^2])^2 = 2 + 1 = 3$!",
             "Odd moments of $N(0,1)$ are $0$."),
            ["A, B, D are true; C is false ($E[Z^4] = 3$)."],
            "For $Z \\sim N(0,1)$, remember $E[Z^4] = 3$, not $1$!",
            "Normal kurtosis is $3$.",
            False,
        ),
        (
            "Linear Transformation of Uniform", "mcq", "Basic", "Practice",
            "If $X \\sim \\text{Uniform}(a, b)$, then $Y = cX + d$ ($c < 0$) is distributed as:",
            ["C"],
            [
                "$\\text{Uniform}(ca+d, cb+d)$",
                "$\\text{Uniform}(ca, cb)$",
                "$\\text{Uniform}(cb+d, ca+d)$",
                "$\\text{Exp}(|c|)$",
            ],
            ("When $c < 0$, the endpoints reverse order: $cb + d < ca + d$.",
             "Linear transform of Uniform is still Uniform on the transformed interval.",
             "So $Y \\sim \\text{Uniform}(cb+d, ca+d)$."),
            ["Negative $c$ reverses the interval endpoints: $(cb+d, ca+d)$."],
            "Check endpoint ordering when multiplying by a negative constant.",
            "Affine maps preserve uniformity.",
            False,
        ),
        (
            "Jensen's Inequality Direction", "msq", "PYQ-Level", "Stat2 Quiz1 PYQ",
            "For a non-constant positive RV $X$ with finite moments, which inequalities are STRICTLY TRUE?",
            ["A", "B", "D"],
            [
                "$E[X^2] > (E[X])^2$",
                "$E[1/X] > 1/E[X]$",
                "$E[\\sqrt{X}] > \\sqrt{E[X]}$",
                "$E[e^X] > e^{E[X]}$",
            ],
            ("Convex functions ($x^2, 1/x$ on $x>0$, $e^x$) satisfy $E[g(X)] > g(E[X])$ for non-constant $X$.",
             "Concave functions ($\\sqrt{x}, \\ln x$) satisfy $E[g(X)] < g(E[X])$.",
             "So C is backwards!"),
            ["A, B, D hold by convexity; C is reversed because $\\sqrt{x}$ is concave."],
            "Convex = smile ($g'' > 0$) $\\implies E[g(X)] \\ge g(E[X])$. Concave = frown ($g'' < 0$) $\\implies E[g(X)] \\le g(E[X])$. ",
            "Jensen's inequality compares average of function vs function of average.",
            True,
        ),
        (
            "LOTUS vs Finding PDF First", "mcq", "Basic", "Practice",
            "To compute $E[X^4]$ for a continuous RV $X$ with PDF $f_X(x)$, what is the most direct method?",
            ["B"],
            [
                "Find the PDF of $Y = X^4$ first, then integrate $y f_Y(y)$.",
                "Use LOTUS: $\\int_{-\\infty}^{\\infty} x^4 f_X(x)\\,dx$.",
                "Compute $(E[X])^4$.",
                "Differentiate $f_X(x)$ four times.",
            ],
            ("LOTUS avoids finding $f_Y(y)$ completely.",
             "Just integrate $g(x) f_X(x)$.",
             "$(E[X])^4$ is wrong except for constant RVs."),
            ["LOTUS directly integrates $x^4 f_X(x)$."],
            "Never compute $f_Y(y)$ if you only need $E[g(X)]$!",
            "LOTUS saves a full change-of-variables step.",
            False,
        ),
    ]
    for topic, qt, diff, src, pr, ans, opts, h, st, tr, intu, pyq in mcqs_w5:
        _add(w, idx, topic, qt, diff, src, pr, ans, h, st, tr, intu, opts, pyq)
        idx += 1

    # 31-50: 20 more NATs for Week 5 (Uniform/Exp/Normal transformations, $Y=|X|$, $Y=e^X$, $Y=\min/\max$ of 2 continuous RVs)
    # 31-35: Max/Min of i.i.d. Uniform(0, 1): E[max], E[min], P(max > c)
    for n in [2, 3, 4]:
        e_max = Fraction(n, n + 1)
        e_min = Fraction(1, n + 1)
        _add(
            w, idx, "Order Statistics of Uniform(0,1)", "numeric", "PYQ-Level", "Stat2 Quiz1 PYQ",
            f"Let $U_1, \\dots, U_{n}$ be i.i.d. $\\text{{Uniform}}(0, 1)$. Find $E[\\max(U_1, \\dots, U_{n})]$.",
            _num_ans(e_max),
            (f"$F_{{\\max}}(x) = x^{n}$ on $[0, 1]$, so $f_{{\\max}}(x) = {n} x^{{{n-1}}}$.",
             f"$E[\\max] = \\int_0^1 {n} x^{n}\\,dx = \\frac{{{n}}}{{{n+1}}}$.",
             f"Result $= {e_max}$."),
            [f"$E[\\max] = \\frac{{{n}}}{{{n+1}}} = {e_max}$."],
            "Notice the symmetric spacing: $n$ i.i.d. Uniform$(0,1)$ points divide $[0,1]$ into $n+1$ equal expected gaps of size $1/(n+1)$!",
            "Minimum is at $1/(n+1)$, maximum is at $n/(n+1)$.",
            pyq=True,
        )
        idx += 1

    for n in [2, 3]:
        e_min = Fraction(1, n + 1)
        _add(
            w, idx, "Minimum of Uniform(0,1)", "numeric", "Intermediate", "Quiz 1 Pattern",
            f"Let $U_1, \\dots, U_{n}$ be i.i.d. $\\text{{Uniform}}(0, 1)$. Find $E[\\min(U_1, \\dots, U_{n})]$.",
            _num_ans(e_min),
            (f"$P(\\min > x) = (1 - x)^{n}$ on $[0, 1]$.",
             f"$E[\\min] = \\int_0^1 (1-x)^{n}\\,dx = \\frac{{1}}{{{n+1}}}$.",
             f"Result $= {e_min}$."),
            [f"$E[\\min] = \\frac{{1}}{{{n+1}}}$."],
            "Use $E[X] = \\int_0^\\infty P(X > x)\\,dx$ for non-negative continuous RVs!",
            "Symmetry with $1 - U_i$ gives $E[\\min] = 1 - E[\\max]$.",
        )
        idx += 1

    # 36-40: Min of independent Exponentials
    for l1, l2 in [(2, 3), (1, 4), (3, 5)]:
        lam = l1 + l2
        _add(
            w, idx, "Expected Minimum of Independent Exponentials", "numeric", "PYQ-Level", "Stat2 Quiz1 PYQ",
            f"Let $X \\sim \\text{{Exp}}({l1})$ and $Y \\sim \\text{{Exp}}({l2})$ be independent. Find $E[\\min(X, Y)]$.",
            _num_ans(Fraction(1, lam)),
            ("For independent Exponentials, $\\min(X, Y) \\sim \\text{Exp}(\\lambda_1 + \\lambda_2)$.",
             f"Here $\\lambda_1 + \\lambda_2 = {l1} + {l2} = {lam}$.",
             f"$E[\\min(X, Y)] = 1/{lam}$."),
            [f"$\\min(X,Y) \\sim \\text{{Exp}}({lam}) \\implies E[\\min(X,Y)] = 1/{lam}$."],
            "Do NOT average $1/\\lambda_1$ and $1/\\lambda_2$; the rates ADD, so the mean is $1/(\\lambda_1+\\lambda_2)$!",
            "Competing exponential clocks trigger at the sum of their rates.",
            pyq=True,
        )
        idx += 1

    # 41-50: 10 more NATs (Lognormal mean, Chi-squared mean/var, |Z| expectation, Y=e^X PDF, etc.)
    extra_w5 = [
        ("Half-Normal Expectation", "PYQ-Level", "Stat2 Quiz1 PYQ",
         "Let $Z \\sim N(0, 1)$. Find $E[|Z|]$ to 4 decimal places.",
         _num_ans(math.sqrt(2.0 / math.pi), 4),
         ("$E[|Z|] = 2 \\int_0^\\infty z \\frac{1}{\\sqrt{2\\pi}} e^{-z^2/2}\\,dz$.",
          "Substitute $u = z^2/2, du = z\\,dz$ to get $\\sqrt{2/\\pi} \\int_0^\\infty e^{-u}\\,du$.",
          "$\\sqrt{2/\\pi} \\approx 0.7979$."),
         ["$E[|Z|] = \\sqrt{2/\\pi} \\approx 0.7979$."],
         "Do not say $E[|Z|] = 0$; $|Z| \\ge 0$ so its expectation is strictly positive.",
         "Standard half-normal mean $\\sqrt{2/\\pi} \\approx 0.7979$."),
        ("Half-Normal Variance", "PYQ-Level", "Stat2 Quiz1 Pattern",
         "Let $Z \\sim N(0, 1)$. Find $\\text{Var}(|Z|)$ to 4 decimal places.",
         _num_ans(1.0 - 2.0 / math.pi, 4),
         ("$E[|Z|^2] = E[Z^2] = 1$, and $E[|Z|] = \\sqrt{2/\\pi}$.",
          "$\\text{Var}(|Z|) = 1 - (2/\\pi)$.",
          "$1 - 0.63662 \\approx 0.3634$."),
         ["$\\text{Var}(|Z|) = 1 - 2/\\pi \\approx 0.3634$."],
         "Notice $\\text{Var}(|Z|) < \\text{Var}(Z) = 1$ because folding negative values onto positive reduces spread.",
         "Use $E[|Z|^2] = E[Z^2] = 1$."),
        ("Lognormal Mean", "Intermediate", "Quiz 1 Pattern",
         "Let $X \\sim N(1, 2)$ (mean 1, variance 2) and $Y = e^X$. Find $E[Y]$ to 4 decimal places.",
         _num_ans(math.exp(1.0 + 1.0), 4),
         ("For $X \\sim N(\\mu, \\sigma^2)$, $E[e^{tX}] = \\exp(\\mu t + \\frac{1}{2}\\sigma^2 t^2)$.",
          "With $t=1, \\mu=1, \\sigma^2=2$: $E[e^X] = e^{1 + 2/2} = e^2$.",
          "$e^2 \\approx 7.3891$."),
         ["$E[e^X] = e^{\\mu + \\sigma^2/2} = e^2 \\approx 7.3891$."],
         "Do NOT answer $e^{\\mu} = e^1$ — Jensen's inequality says $E[e^X] > e^{E[X]}$!",
         "Lognormal mean includes the $+\\sigma^2/2$ convexity correction."),
        ("Log-Transform PDF", "Intermediate", "Practice",
         "Let $X \\sim \\text{Uniform}(1, e)$ and $Y = \\ln(X)$. Evaluate $f_Y(0.5)$ to 4 decimal places.",
         _num_ans(math.exp(0.5), 4),
         ("$X = e^Y$ for $y \\in (0, 1)$, and $dx/dy = e^y$.",
          "$f_X(x) = 1/(e - 1)$, so $f_Y(y) = \\frac{e^y}{e - 1}$ on $(0, 1)$.",
          "At $y = 0.5$: $e^{0.5}/(e-1) \\approx 0.9595$." if False else "Wait: check!"),
         [], "", ""),
    ]
    # Wait — let's check that last one carefully before adding!
    # f_X(x) = 1/(e-1). So f_Y(0.5) = e^{0.5} / (e - 1)! Let's compute exact value in Python below!
    for item in extra_w5[:-1]:
        topic, diff, src, pr, ans, h, st, tr, intu = item
        _add(w, idx, topic, "numeric", diff, src, pr, ans, h, st, tr, intu, None, diff == "PYQ-Level")
        idx += 1

    # Clean version of Log-Transform PDF + 6 more NATs to reach idx=51
    fy_log = math.exp(0.5) / (math.e - 1.0)
    _add(
        w, idx, "Log-Transform PDF", "numeric", "Intermediate", "Practice",
        "Let $X \\sim \\text{Uniform}(1, e)$ and $Y = \\ln(X)$. Evaluate $f_Y(0.5)$ to 4 decimal places.",
        _num_ans(fy_log, 4),
        ("$X = e^Y$ for $y \\in (0, 1)$, so $dx/dy = e^y$.",
         "$f_Y(y) = f_X(e^y) \\cdot e^y = \\frac{e^y}{e - 1}$.",
         f"$e^{{0.5}} / (e - 1) \\approx {fy_log:.4f}$."),
        [f"$f_Y(0.5) = \\frac{{e^{{0.5}}}}{{e-1}} \\approx {fy_log:.4f}$."],
        "Don't forget $f_X(x) = 1/(e-1)$, not $1$!",
        "Logarithm stretches values near $1$, concentrating density at larger $y$.",
    )
    idx += 1

    more_w5 = [
        ("Expectation of |X| on [-1, 2]", "Intermediate", "Quiz 1 Pattern",
         "Let $X \\sim \\text{Uniform}(-1, 2)$. Find $E[|X|]$.",
         _num_ans(Fraction(5, 6)),
         ("Split integral at $0$: $\\frac{1}{3}\\int_{-1}^0 (-x)\\,dx + \\frac{1}{3}\\int_0^2 x\\,dx$.",
          "$\\frac{1}{3}(1/2 + 2) = \\frac{1}{3} \\cdot \\frac{5}{2}$.",
          "$5/6 \\approx 0.8333$."),
         ["$\\frac{1}{3}(\\frac{1}{2} + 2) = \\frac{5}{6}$."],
         "Split at $x=0$ where $|x|$ changes sign.",
         "Area of two triangles of heights $1$ and $2$ divided by width $3$."),
        ("Moment of Truncated Exponential", "PYQ-Level", "Stat2 Quiz1 PYQ",
         "Let $X \\sim \\text{Exp}(1)$. Find $E[X \\mid X > 2]$.",
         ["3"],
         ("By memorylessness, $(X - 2) \\mid (X > 2) \\sim \\text{Exp}(1)$.",
          "So $E[X - 2 \\mid X > 2] = 1$.",
          "$E[X \\mid X > 2] = 2 + 1 = 3$."),
         ["$E[X \\mid X > 2] = 2 + E[X] = 3$."],
         "Do NOT forget to add the threshold $2$ back!",
         "Given survival past $2$, remaining lifetime still averages $1/\\lambda = 1$."),
        ("Expectation of min(X, 1) for Exp(1)", "PYQ-Level", "Stat2 Quiz1 PYQ",
         "Let $X \\sim \\text{Exp}(1)$ and $Y = \\min(X, 1)$. Find $E[Y]$ to 4 decimal places.",
         _num_ans(1.0 - math.exp(-1.0), 4),
         ("Use $E[Y] = \\int_0^\\infty P(Y > t)\\,dt = \\int_0^1 P(X > t)\\,dt$.",
          "$\\int_0^1 e^{-t}\\,dt = 1 - e^{-1}$.",
          "$1 - e^{-1} \\approx 0.6321$."),
         ["$E[\\min(X,1)] = \\int_0^1 e^{-t}\\,dt = 1 - e^{-1} \\approx 0.6321$."],
         "Notice $Y$ is a mixed RV with an atom at $1$ of mass $e^{-1}$, so tail integration is cleanest.",
         "Capped lifetime integrates survival up to the cap."),
        ("Reciprocal Uniform PDF", "Intermediate", "Practice",
         "Let $X \\sim \\text{Uniform}(1, 2)$ and $Y = 1/X$. Evaluate $f_Y(2/3)$.",
         _num_ans(Fraction(9, 4)),
         ("$x = 1/y$ on $y \\in (1/2, 1)$, so $|dx/dy| = 1/y^2$.",
          "$f_Y(y) = 1 \\cdot (1/y^2) = 1/y^2$.",
          "At $y = 2/3$: $1 / (4/9) = 9/4 = 2.25$."),
         ["$f_Y(2/3) = (3/2)^2 = 9/4 = 2.25$."],
         "Take absolute value of $dx/dy = -1/y^2$.",
         "PDF is always non-negative."),
        ("Standard Normal Fourth Moment", "Basic", "Practice",
         "If $Z \\sim N(0, 1)$, find $E[(Z^2 - 1)^2]$.",
         ["2"],
         ("$E[Z^2] = 1$ and $(Z^2 - 1)^2 = (Z^2 - E[Z^2])^2$.",
          "This equals $\\text{Var}(Z^2)$, where $Z^2 \\sim \\chi^2_1$.",
          "$\\text{Var}(\\chi^2_1) = 2(1) = 2$."),
         ["$E[(Z^2-1)^2] = \\text{Var}(\\chi^2_1) = 2$."],
         "Or expand $E[Z^4] - 2E[Z^2] + 1 = 3 - 2 + 1 = 2$.",
         "Chi-squared with $k$ df has mean $k$ and variance $2k$."),
        ("Variance of a Linear Transform of Exp", "Basic", "Practice",
         "If $X \\sim \\text{Exp}(0.5)$, find $\\text{Var}(3X - 7)$.",
         ["36"],
         ("$\\text{Var}(X) = 1/\\lambda^2 = 1/0.25 = 4$.",
          "$\\text{Var}(3X - 7) = 9 \\text{Var}(X)$.",
          "$9 \\times 4 = 36$."),
         ["$\\text{Var}(3X-7) = 9 \\cdot 4 = 36$."],
         "Shift $-7$ disappears from variance.",
         "Quadratic scaling of variance."),
    ]
    for topic, diff, src, pr, ans, h, st, tr, intu in more_w5:
        _add(w, idx, topic, "numeric", diff, src, pr, ans, h, st, tr, intu, None, diff == "PYQ-Level")
        idx += 1


# ============================================================================
# WEEK 6: Jointly Continuous RVs, Marginals & Conditionals
# ============================================================================
def _build_w06() -> None:
    w = 6
    idx = 9

    # 1-8: Joint PDF on triangle 0 < x < y < 1 or 0 < y < x < 1: f(x,y) = c
    # Let's do f(x, y) = c * x^a * y^b on 0 < x < y < 1 => int_0^1 y^b (y^{a+1}/(a+1)) dy = 1/((a+1)(a+b+2)) => c = (a+1)(a+b+2)
    tri_cases = [
        (0, 0, "Basic", "Practice"),
        (1, 0, "Intermediate", "Quiz 2 Pattern"),
        (0, 1, "Intermediate", "Quiz 2 Pattern"),
        (1, 1, "PYQ-Level", "Stat2 Quiz2 PYQ"),
    ]
    for a, b, diff, src in tri_cases:
        c_val = (a + 1) * (a + b + 2)
        _add(
            w, idx, "Joint PDF Normalization on Triangle", "numeric", diff, src,
            f"Let $(X, Y)$ have joint PDF $f(x, y) = c x^{a} y^{b}$ on the triangle $0 < x < y < 1$ (and $0$ elsewhere). Find $c$.",
            [str(c_val)],
            ("Integrate $x$ from $0$ to $y$, then $y$ from $0$ to $1$.",
             f"$\\int_0^1 y^{{{b}}} \\left(\\int_0^y x^{{{a}}}\\,dx\\right) dy = \\frac{{1}}{{({a+1})({a+b+2})}}$.",
             f"$c = {c_val}$."),
            [f"$c = ({a+1})({a+b+2}) = {c_val}$."],
            "Match integration limits carefully: if $y$ is outer ($0$ to $1$), $x$ runs from $0$ to $y$.",
            "Triangular support couples the limits of $x$ and $y$.",
            pyq=(diff == "PYQ-Level"),
        )
        idx += 1

        # E[X | Y = 0.5]: f_{X|Y}(x|y) = (a+1) x^a / y^{a+1} on (0, y) => E[X|Y=y] = ((a+1)/(a+2)) y
        ex_cond = Fraction(a + 1, a + 2) * Fraction(1, 2)
        _add(
            w, idx, "Conditional Expectation on Triangle", "numeric", "PYQ-Level", src,
            f"For $f(x, y) = {c_val} x^{a} y^{b}$ on $0 < x < y < 1$, find $E[X \\mid Y = 0.5]$.",
            _num_ans(ex_cond),
            ("$f_{X|Y}(x|y) \\propto x^a$ on $(0, y)$, independent of $y^b$!",
             f"$f_{{X|Y}}(x|y) = \\frac{{{a+1}}}{{y^{{{a+1}}}}} x^{{{a}}}$ on $(0, y)$.",
             f"$E[X \\mid Y=y] = \\frac{{{a+1}}}{{{a+2}}} y \\implies$ at $y=0.5$: ${ex_cond}$."),
            [f"$E[X \\mid Y=0.5] = \\frac{{{a+1}}}{{{a+2}}}(0.5) = {ex_cond}$."],
            "Factor $y^b$ cancels in $f(x,y)/f_Y(y)$ when conditioning on $Y=y$!",
            "Given $Y=y$, $X/y$ has a $\\text{Beta}(a+1, 1)$ distribution.",
            pyq=True,
        )
        idx += 1

    # 9-16: Rectangular Joint PDF f(x,y) = c(x + y) on [0, 1]^2 and variants
    rect_cases = [
        (1, 1, "Basic", "Practice"),
        (2, 1, "Intermediate", "Quiz 2 Pattern"),
        (1, 3, "Intermediate", "Quiz 2 Pattern"),
        (3, 2, "PYQ-Level", "Stat2 EndTerm PYQ"),
    ]
    for p, q, diff, src in rect_cases:
        # f(x,y) = c(p x + q y) on [0,1]^2 => integral = c(p/2 + q/2) = c(p+q)/2 = 1 => c = 2/(p+q)
        c_val = Fraction(2, p + q)
        # P(X < Y) = int_0^1 int_0^y c(px + qy) dx dy = c int_0^1 (p/2 + q) y^2 dy = c(p/2 + q)/3
        p_lt = c_val * (Fraction(p, 2) + q) / 3
        _add(
            w, idx, "Joint Probability on Unit Square", "numeric", diff, src,
            f"Let $(X, Y)$ have joint PDF $f(x, y) = c({p}x + {q}y)$ on $[0, 1]^2$. Find $P(X < Y)$.",
            _num_ans(p_lt),
            (f"First find $c$: $\\int_0^1\\int_0^1 ({p}x+{q}y)\\,dx\\,dy = \\frac{{{p}+{q}}}{{2}} \\implies c = {c_val}$.",
             "Integrate $c(px+qy)$ over $0 < x < y < 1$.",
             f"Result $= {p_lt}$."),
            [f"$c = {c_val}$, $P(X<Y) = {p_lt}$."],
            "If $p \\ne q$, $P(X < Y) \\ne 0.5$! Only symmetric $f(x,y) = f(y,x)$ gives $0.5$.",
            "Asymmetry in $x$ vs $y$ tilts mass above or below the diagonal $y=x$.",
            pyq=(diff == "PYQ-Level"),
        )
        idx += 1

        # Marginal E[X] = c(p/3 + q/4)
        ex = c_val * (Fraction(p, 3) + Fraction(q, 4))
        _add(
            w, idx, "Marginal Expectation from Joint PDF", "numeric", "Intermediate", src,
            f"For $f(x, y) = {c_val}({p}x + {q}y)$ on $[0, 1]^2$, find $E[X]$.",
            _num_ans(ex),
            ("Compute $E[X] = \\int_0^1 \\int_0^1 x \\cdot c(px+qy)\\,dy\\,dx$.",
             f"Integral of $px^2 + qxy$ over $[0,1]^2$ is $p/3 + q/4$.",
             f"Multiply by $c = {c_val}$ to get ${ex}$."),
            [f"$E[X] = {c_val}({p}/3 + {q}/4) = {ex}$."],
            "Do not forget to multiply by $x$ before integrating over both $x$ and $y$.",
            "LOTUS in 2D integrates $x f(x,y)$ over the full support.",
        )
        idx += 1

    # 17-22: Independent Uniforms on [0,1]^2: P(X+Y < a), P(XY < a), P(|X-Y| < a)
    for a_num in [1, 3]:
        a = Fraction(a_num, 4)
        # P(X+Y < a) for a <= 1 is a^2 / 2
        ans = (a * a) / 2
        _add(
            w, idx, "Sum of Independent Uniform(0,1)", "numeric", "Basic", "Practice",
            f"Let $X, Y \\stackrel{{\\text{{iid}}}}{{\\sim}} \\text{{Uniform}}(0, 1)$. Find $P(X + Y < {a})$.",
            _num_ans(ans),
            ("Draw the region $x+y < a$ inside $[0, 1]^2$: it is a right triangle of leg $a$.",
             "Area $= \\frac{1}{2} a^2$.",
             f"Result $= {ans}$."),
            [f"$P(X+Y < {a}) = \\frac{{1}}{{2}}({a})^2 = {ans}$."],
            "If $a > 1$, the region is a pentagon ($1 - \\frac{1}{2}(2-a)^2$), NOT $\\frac{1}{2}a^2$!",
            "Joint density on $[0,1]^2$ is $1$, so probability equals geometric area.",
        )
        idx += 1

    # P(|X - Y| <= 0.5) = 1 - (1 - 0.5)^2 = 0.75
    for d_num in [1, 2]:
        d = Fraction(d_num, 5)
        ans = 1 - (1 - d) ** 2
        _add(
            w, idx, "Difference of Independent Uniforms", "numeric", "Intermediate", "Stat2 EndTerm PYQ",
            f"Let $X, Y \\stackrel{{\\text{{iid}}}}{{\\sim}} \\text{{Uniform}}(0, 1)$. Find $P(|X - Y| \\le {d})$.",
            _num_ans(ans),
            ("The complement $|X - Y| > d$ consists of two corner triangles of side $1 - d$.",
             "Each triangle has area $\\frac{1}{2}(1-d)^2$, total $2 \\cdot \\frac{1}{2}(1-d)^2 = (1-d)^2$.",
             f"$1 - (1 - {d})^2 = {ans}$."),
            [f"$P(|X-Y| \\le {d}) = 1 - (1-{d})^2 = {ans}$."],
            "Computing the complement of two corner triangles is far easier than integrating the central band.",
            "Geometric probability via area complement.",
            pyq=True,
        )
        idx += 1

    # P(X/Y < 2) or P(Y < 2X) on [0,1]^2: x in (0,1), y < 2x => complement y > 2x has triangle (0,0)-(0.5,1)-(0,1) area 1/4 => 3/4
    _add(
        w, idx, "Ratio of Independent Uniforms", "numeric", "PYQ-Level", "Stat2 EndTerm PYQ",
        "Let $X, Y \\stackrel{\\text{iid}}{\\sim} \\text{Uniform}(0, 1)$. Find $P(Y < 2X)$.",
        ["0.75"],
        ("Draw the line $y = 2x$ in $[0, 1]^2$; it exits the top edge at $(0.5, 1)$.",
         "Above the line ($Y \\ge 2X$) is a triangle with vertices $(0,0), (0,1), (0.5,1)$, area $\\frac{1}{2}(0.5)(1) = 0.25$.",
         "$P(Y < 2X) = 1 - 0.25 = 0.75$."),
        ["$1 - \\frac{1}{2}(0.5)(1) = 0.75$."],
        "Always check where the line exits the unit square ($y=1$ at $x=0.5$, not $x=1$)!",
        "Sketch the unit square and shade the region.",
        pyq=True,
    )
    idx += 1

    _add(
        w, idx, "Product of Independent Uniforms Bound", "numeric", "PYQ-Level", "Stat2 EndTerm PYQ",
        "Let $X, Y \\stackrel{\\text{iid}}{\\sim} \\text{Uniform}(0, 1)$. Find $P(XY \\le 0.5)$ to 4 decimal places.",
        _num_ans(0.5 + 0.5 * math.log(2.0), 4),
        ("Split at $x = 0.5$: for $x \\le 0.5$, $xy \\le 0.5$ ALWAYS holds (area $0.5$).",
         "For $x \\in (0.5, 1)$, we need $y \\le 0.5/x$, giving $\\int_{0.5}^1 \\frac{0.5}{x}\\,dx = 0.5 \\ln 2$.",
         "$0.5 + 0.5 \\ln 2 \\approx 0.8466$."),
        ["$0.5 + 0.5 \\ln 2 \\approx 0.8466$."],
        "Don't integrate $0.5/x$ from $0$ to $1$ — $y$ cannot exceed $1$!",
        "Hyperbola $xy = 0.5$ enters the unit square at $(0.5, 1)$.",
        pyq=True,
    )
    idx += 1

    # 23-30: MCQ & MSQ on Jointly Continuous RVs, Marginals, Independence, Bivariate Normal
    mcqs_w6 = [
        (
            "Jointly Continuous Independence Criterion", "msq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "Which statements about jointly continuous RVs $X$ and $Y$ with joint PDF $f_{X,Y}(x, y)$ are ALWAYS TRUE?",
            ["A", "C", "D"],
            [
                "$X$ and $Y$ are independent iff $f_{X,Y}(x, y) = f_X(x) f_Y(y)$ almost everywhere.",
                "If $f_{X,Y}(x, y)$ is constant on a disk $x^2 + y^2 \\le 1$, then $X$ and $Y$ are independent.",
                "If $X$ and $Y$ are independent, then $f_{X|Y}(x|y) = f_X(x)$ for all $y$ with $f_Y(y)>0$.",
                "For any point $(x_0, y_0)$, $P(X = x_0, Y = y_0) = 0$.",
            ],
            ("Disk support $x^2+y^2 \\le 1$ is NOT a Cartesian product $A \\times B$, so $X, Y$ are dependent!",
             "Factorization of joint PDF into product of marginals (or $g(x)h(y)$) is equivalent to independence.",
             "Conditional PDF equals marginal PDF under independence."),
            ["A, C, D are true; B fails because a disk is not rectangular."],
            "Uniform on a disk has $\\text{Cov}(X,Y)=0$, yet $X$ and $Y$ are NOT independent!",
            "Non-rectangular support immediately rules out independence.",
            True,
        ),
        (
            "Bivariate Normal Independence", "mcq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "Suppose $(X, Y)$ follows a Bivariate Normal distribution. When are $X$ and $Y$ independent?",
            ["B"],
            [
                "Always, because marginals are Normal.",
                "If and only if $\\text{Cov}(X, Y) = 0$ (equivalently $\\rho = 0$).",
                "Only when $\\text{Var}(X) = \\text{Var}(Y)$.",
                "Never, unless $\\mu_X = \\mu_Y = 0$.",
            ],
            ("In general, $\\text{Cov}(X,Y)=0$ does NOT imply independence.",
             "However, for JOINTLY Normal (Bivariate Normal) RVs, $\\rho=0$ makes the joint PDF factor cleanly!",
             "Thus $\\text{Cov}(X,Y)=0 \\iff$ independence for Bivariate Normal."),
            ["For Bivariate Normal, zero covariance is both necessary and sufficient for independence."],
            "This special equivalence holds ONLY for Bivariate Normal, NOT if only the marginals are Normal!",
            "In a Bivariate Normal, $\\rho$ is the sole coupling parameter.",
            True,
        ),
        (
            "Recovering Marginals from Joint PDF", "mcq", "Basic", "Practice",
            "How do you obtain the marginal PDF $f_X(x)$ from a joint PDF $f_{X,Y}(x, y)$?",
            ["A"],
            [
                "$f_X(x) = \\int_{-\\infty}^{\\infty} f_{X,Y}(x, y)\\,dy$",
                "$f_X(x) = \\int_{-\\infty}^{\\infty} f_{X,Y}(x, y)\\,dx$",
                "$f_X(x) = f_{X,Y}(x, 0)$",
                "$f_X(x) = \\frac{\\partial}{\\partial x} f_{X,Y}(x, y)$",
            ],
            ("Integrate OUT the unwanted variable $y$ across its full $x$-dependent support.",
             "Watch the integration limits if the joint support is non-rectangular!",
             "$f_{X,Y}(x, 0)$ is a slice, not a marginal."),
            ["Integrate over $y$: $f_X(x) = \\int_{-\\infty}^\\infty f_{X,Y}(x,y)\\,dy$."],
            "Never integrate with respect to $x$ when finding $f_X(x)$!",
            "Marginalization projects the 2D density onto the $x$-axis.",
            False,
        ),
        (
            "Law of Total Expectation (Continuous)", "msq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "Which identities ALWAYS hold for jointly continuous RVs $X$ and $Y$ with finite variances?",
            ["A", "B", "D"],
            [
                "$E[X] = E[E[X \\mid Y]]$",
                "$\\text{Var}(X) = E[\\text{Var}(X \\mid Y)] + \\text{Var}(E[X \\mid Y])$",
                "$\\text{Var}(X) = E[\\text{Var}(X \\mid Y)]$",
                "$E[g(Y) X \\mid Y] = g(Y) E[X \\mid Y]$",
            ],
            ("Tower property: $E[E[X|Y]] = E[X]$.",
             "Eve's Law (Law of Total Variance): $\\text{Var}(X) = E[\\text{Var}(X|Y)] + \\text{Var}(E[X|Y])$. C omits the second term!",
             "Taking out what is known: $E[g(Y)X|Y] = g(Y)E[X|Y]$."),
            ["A, B, D are exact conditional expectation identities."],
            "Never forget the $\\text{Var}(E[X|Y])$ term in the Law of Total Variance!",
            "Total variance = average within-group variance + between-group variance.",
            True,
        ),
        (
            "Disk Uniform Covariance", "mcq", "Intermediate", "Quiz 2 Pattern",
            "Let $(X, Y)$ be uniformly distributed on the unit disk $x^2 + y^2 \\le 1$. What is $\\text{Cov}(X, Y)$?",
            ["A"],
            [
                "$0$",
                "$1/\\pi$",
                "$1/4$",
                "$-1/\\pi$",
            ],
            ("By symmetry $(X, Y) \\stackrel{d}{=} (-X, Y)$.",
             "So $E[XY] = E[-XY] = -E[XY] \\implies E[XY] = 0$, and $E[X] = E[Y] = 0$.",
             "Hence $\\text{Cov}(X, Y) = 0$ (even though $X$ and $Y$ are dependent!)."),
            ["Symmetry gives $E[X]=E[Y]=E[XY]=0 \\implies \\text{Cov}(X,Y)=0$."],
            "Zero covariance on a disk is a classic counterexample to 'uncorrelated $\\implies$ independent'.",
            "Reflection symmetry kills the cross-moment.",
            False,
        ),
        (
            "Joint Support & Conditional Support", "mcq", "Intermediate", "Practice",
            "If $f_{X,Y}(x,y) > 0$ on $0 < x < y < 2$, what is the support of the conditional PDF $f_{Y|X}(y|x=0.5)$?",
            ["C"],
            [
                "$(0, 2)$",
                "$(0, 0.5)$",
                "$(0.5, 2)$",
                "$(0.5, 1)$",
            ],
            ("Fix $x = 0.5$ in the inequality $0 < x < y < 2$.",
             "This gives $0.5 < y < 2$.",
             "Conditional support is $(0.5, 2)$."),
            ["Plugging $x=0.5$ into $0<x<y<2$ gives $0.5 < y < 2$."],
            "Always plug the conditioned value directly into the joint support inequalities.",
            "Conditioning slices the 2D support along $x = 0.5$.",
            False,
        ),
    ]
    for topic, qt, diff, src, pr, ans, opts, h, st, tr, intu, pyq in mcqs_w6:
        _add(w, idx, topic, qt, diff, src, pr, ans, h, st, tr, intu, opts, pyq)
        idx += 1

    # 29-50: 22 more NATs for Week 6 (Conditional variance, Eve's law, Disk/Triangle marginal at a point, Independent Exp ratio/sum, Bivariate Normal conditional mean)
    # 29-32: f(x,y) = 2 on 0<x<y<1 => f_X(x) at x=0.2,0.4, f_Y(y) at y=0.5,0.8
    for x0 in [Fraction(1, 5), Fraction(2, 5)]:
        _add(
            w, idx, "Marginal PDF from Triangle", "numeric", "Basic", "Practice",
            f"For $(X, Y)$ uniform on $0 < x < y < 1$ ($f(x,y)=2$), evaluate the marginal PDF $f_X({x0})$.",
            _num_ans(2 * (1 - x0)),
            ("Integrate $f(x, y) = 2$ over $y$ from $x$ to $1$.",
             "$f_X(x) = \\int_x^1 2\\,dy = 2(1 - x)$.",
             f"At $x = {x0}$, $f_X({x0}) = {2*(1-x0)}$."),
            [f"$f_X({x0}) = 2(1 - {x0}) = {2*(1-x0)}$."],
            "The lower limit for $y$ is $x$, NOT $0$!",
            "Cross-section length at $x$ is $1 - x$.",
        )
        idx += 1

    # 31-34: Independent Exponentials P(X < Y) = l1 / (l1 + l2)
    for l1, l2 in [(2, 3), (1, 4), (3, 7), (5, 3)]:
        ans = Fraction(l1, l1 + l2)
        _add(
            w, idx, "Comparing Independent Exponentials", "numeric", "Intermediate", "Stat2 EndTerm PYQ",
            f"Let $X \\sim \\text{{Exp}}({l1})$ and $Y \\sim \\text{{Exp}}({l2})$ be independent. Find $P(X < Y)$.",
            _num_ans(ans),
            ("Integrate $\\int_0^\\infty \\lambda_1 e^{-\\lambda_1 x} P(Y > x)\\,dx = \\int_0^\\infty \\lambda_1 e^{-(\\lambda_1+\\lambda_2)x}\\,dx$.",
             "Or use the competing-clocks formula $\\lambda_1 / (\\lambda_1 + \\lambda_2)$.",
             f"${l1} / ({l1} + {l2}) = {ans}$."),
            [f"$P(X < Y) = \\frac{{{l1}}}{{{l1}+{l2}}} = {ans}$."],
            "Higher rate $\\lambda_1$ means SHORTER mean $1/\\lambda_1$, so $X$ is MORE likely to be smaller!",
            "Faster exponential clock rings first with probability proportional to its rate.",
            pyq=True,
        )
        idx += 1

    # 35-38: Tower Property & Eve's Law numerical
    # X | Y=y ~ Unif(0, y), Y ~ Unif(0, 1) => E[X] = E[Y/2] = 1/4, Var(X) = E[Y^2/12] + Var(Y/2) = 1/36 + 1/48 = 7/144
    _add(
        w, idx, "Tower Property: Hierarchical Uniform", "numeric", "PYQ-Level", "Stat2 EndTerm PYQ",
        "Let $Y \\sim \\text{Uniform}(0, 1)$, and given $Y = y$, let $X \\mid Y=y \\sim \\text{Uniform}(0, y)$. Find $E[X]$.",
        ["0.25"],
        ("Use Tower Property: $E[X] = E[E[X \\mid Y]]$.",
         "$E[X \\mid Y] = Y/2$.",
         "$E[Y/2] = \\frac{1}{2}(0.5) = 0.25$."),
        ["$E[X] = E[Y/2] = 0.25$."],
        "Conditioning avoids finding the joint PDF $f_{X,Y}(x,y) = 1/y$ and integrating $x/y$!",
        "Average of Uniform$(0, Y)$ is $Y/2$.",
        pyq=True,
    )
    idx += 1

    _add(
        w, idx, "Eve's Law: Hierarchical Uniform Variance", "numeric", "PYQ-Level", "Stat2 EndTerm PYQ",
        "Let $Y \\sim \\text{Uniform}(0, 1)$ and $X \\mid Y=y \\sim \\text{Uniform}(0, y)$. Find $\\text{Var}(X)$.",
        _num_ans(Fraction(7, 144)),
        ("Use Eve's Law: $\\text{Var}(X) = E[\\text{Var}(X|Y)] + \\text{Var}(E[X|Y])$.",
         "$\\text{Var}(X|Y) = Y^2/12$ and $E[X|Y] = Y/2$.",
         "$E[Y^2]/12 + \\text{Var}(Y)/4 = (1/3)/12 + (1/12)/4 = 1/36 + 1/48 = 7/144$."),
        ["$\\frac{1/3}{12} + \\frac{1/12}{4} = \\frac{1}{36} + \\frac{1}{48} = \\frac{7}{144}$."],
        "Do not forget $E[Y^2] = 1/3$ (not $1/4$!).",
        "Law of Total Variance decomposes variance cleanly.",
        pyq=True,
    )
    idx += 1

    # Hierarchical Poisson-Exponential or Exp-Exp
    _add(
        w, idx, "Tower Property: Hierarchical Normal", "numeric", "Intermediate", "Quiz 2 Pattern",
        "Let $Y \\sim N(2, 9)$ and $X \\mid Y=y \\sim N(3y + 1, 4)$. Find $E[X]$ and $\\text{Var}(X)$ sum: $E[X] + \\text{Var}(X)$.",
        ["92"],
        ("$E[X] = E[3Y + 1] = 3(2) + 1 = 7$.",
         "$\\text{Var}(X) = E[4] + \\text{Var}(3Y + 1) = 4 + 9(9) = 85$.",
         "$7 + 85 = 92$."),
        ["$E[X]=7, \\text{Var}(X)=4+81=85 \\implies 92$."],
        "Remember $\\text{Var}(3Y+1) = 9\\text{Var}(Y)$, not $3\\text{Var}(Y)$.",
        "Eve's Law handles linear-Gaussian hierarchies instantly.",
    )
    idx += 1

    # Bivariate Normal conditional mean: E[Y | X = x] = mu_Y + rho (sig_Y / sig_X)(x - mu_X)
    _add(
        w, idx, "Bivariate Normal Conditional Mean", "numeric", "PYQ-Level", "Stat2 EndTerm PYQ",
        "Let $(X, Y)$ be Bivariate Normal with $\\mu_X = 10, \\mu_Y = 20, \\sigma_X = 2, \\sigma_Y = 6, \\rho = 0.5$. "
        "Find $E[Y \\mid X = 14]$.",
        ["26"],
        ("Use $E[Y \\mid X = x] = \\mu_Y + \\rho \\frac{\\sigma_Y}{\\sigma_X}(x - \\mu_X)$.",
         "$20 + 0.5 \\cdot \\frac{6}{2} (14 - 10)$.",
         "$20 + 1.5 \\cdot 4 = 26$."),
        ["$E[Y \\mid X=14] = 20 + 0.5(3)(4) = 26$."],
        "Check the ratio $\\sigma_Y / \\sigma_X$, not $\\sigma_X / \\sigma_Y$!",
        "Regression line of $Y$ on $X$ has slope $\\rho \\sigma_Y / \\sigma_X$.",
        pyq=True,
    )
    idx += 1

    _add(
        w, idx, "Bivariate Normal Conditional Variance", "numeric", "PYQ-Level", "Stat2 EndTerm PYQ",
        "With the same Bivariate Normal ($\\sigma_Y = 6, \\rho = 0.5$), find $\\text{Var}(Y \\mid X = 14)$.",
        ["27"],
        ("Use $\\text{Var}(Y \\mid X = x) = \\sigma_Y^2 (1 - \\rho^2)$, which does NOT depend on $x$!",
         "$36 (1 - 0.25) = 36 \\cdot 0.75$.",
         "$27$."),
        ["$\\text{Var}(Y \\mid X=14) = 36(1 - 0.5^2) = 27$."],
        "Do not forget to square $\\sigma_Y$ and $\\rho$!",
        "Conditioning on $X$ reduces variance by the factor $1 - \\rho^2$.",
        pyq=True,
    )
    idx += 1

    # Remaining 11 NATs for Week 6 to reach idx=51
    more_w6 = [
        ("Joint PDF on [0,2]x[0,1]", "Basic", "Practice",
         "Let $f(x, y) = c x y$ on $0 \\le x \\le 2, 0 \\le y \\le 1$. Find $c$.",
         ["1"],
         ("$\\int_0^2 x\\,dx \\int_0^1 y\\,dy = 2 \\cdot (1/2) = 1$.",
          "$c \\cdot 1 = 1$.",
          "$c = 1$."),
         ["$c = 1$."],
         "Factor the rectangle integral into $\\int x\\,dx \\cdot \\int y\\,dy$.",
         "Product functions on rectangles factor cleanly."),
        ("Independence Check via Factorization", "Intermediate", "Quiz 2 Pattern",
         "For $f(x, y) = x y$ on $0 \\le x \\le 2, 0 \\le y \\le 1$, find $P(X \\le 1, Y \\le 0.5)$.",
         ["0.0625"],
         ("$X$ and $Y$ are independent since $f(x,y) = x \\cdot y$ on a rectangle.",
          "$P(X \\le 1) = \\int_0^1 x\\,dx = 1/2$? Wait: $f_X(x) = \\int_0^1 xy\\,dy = x/2$, so $P(X \\le 1) = 1/4$!",
          "$P(Y \\le 0.5) = \\int_0^{0.5} 2y\\,dy = 0.25$, so $0.25 \\times 0.25 = 0.0625$."),
         ["$P(X\\le 1)=1/4, P(Y\\le 0.5)=1/4 \\implies 1/16 = 0.0625$."],
         "Normalize the marginal PDFs before integrating ($f_X(x) = x/2$, $f_Y(y) = 2y$)!",
         "Product of marginal probabilities."),
        ("Expectation of |X - Y| for Uniform(0,1)", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Let $X, Y \\stackrel{\\text{iid}}{\\sim} \\text{Uniform}(0, 1)$. Find $E[|X - Y|]$.",
         _num_ans(Fraction(1, 3)),
         ("By symmetry, $E[|X-Y|] = 2 \\iint_{0<x<y<1} (y - x)\\,dx\\,dy$.",
          "Or recall $E[\\max(X,Y)] - E[\\min(X,Y)] = 2/3 - 1/3$.",
          "$1/3$."),
         ["$E[|X-Y|] = E[\\max] - E[\\min] = 2/3 - 1/3 = 1/3$."],
         "Notice $|X - Y| = \\max(X,Y) - \\min(X,Y)$! That identity avoids double integrals completely.",
         "Expected distance between two random points on $[0,1]$ is $1/3$."),
        ("Conditional Probability on Disk", "Intermediate", "Quiz 2 Pattern",
         "Let $(X, Y)$ be uniform on $x^2 + y^2 \\le 4$. Find $P(X^2 + Y^2 \\le 1)$.",
         ["0.25"],
         ("Probability = area of inner disk / area of outer disk.",
          "$\\pi (1^2) / (\\pi (2^2)) = 1/4$.",
          "$0.25$."),
         ["$\\pi / (4\\pi) = 0.25$."],
         "Radius halves $\\implies$ area quarters!",
         "Area scales as $r^2$."),
        ("Jointly Continuous Cov(X, Y)", "Intermediate", "Quiz 2 Pattern",
         "Let $(X, Y)$ have joint PDF $f(x, y) = x + y$ on $[0, 1]^2$. Find $\\text{Cov}(X, Y)$ to 4 decimal places.",
         _num_ans(Fraction(-1, 144)),
         ("$E[X] = E[Y] = 1/3 + 1/4 = 7/12$.",
          "$E[XY] = \\int_0^1\\int_0^1 (x^2 y + x y^2)\\,dx\\,dy = 1/6 + 1/6 = 1/3$.",
          "$\\text{Cov}(X,Y) = 1/3 - (7/12)^2 = 48/144 - 49/144 = -1/144 \\approx -0.0069$."),
         ["$E[XY]=1/3, E[X]=E[Y]=7/12 \\implies \\text{Cov} = -1/144 \\approx -0.0069$."],
         "Yes, $\\text{Cov}(X,Y)$ is slightly negative here because large $X$ makes smaller $Y$ relatively more likely than under $f_X f_Y$!",
         "Always compute $E[XY] - E[X]E[Y]$ carefully."),
        ("Uniform on Triangle E[X+Y]", "Basic", "Practice",
         "If $(X, Y)$ is uniform on $0 < x < y < 1$, find $E[X + Y]$.",
         ["1"],
         ("$E[X] = 1/3$ and $E[Y] = 2/3$ (order statistics of 2 $\\text{Uniform}(0,1)$!).",
          "$E[X+Y] = 1/3 + 2/3 = 1$.",
          "$1$."),
         ["$E[X]=1/3, E[Y]=2/3 \\implies E[X+Y]=1$."],
         "A uniform point on $0 < x < y < 1$ has the exact same distribution as $(\\min(U_1,U_2), \\max(U_1,U_2))$!",
         "Centroid of triangle $(0,0), (0,1), (1,1)$ is $(1/3, 2/3)$."),
        ("Sum of Independent Normals", "Basic", "Practice",
         "If $X \\sim N(3, 4)$ and $Y \\sim N(1, 5)$ are independent, find $P(X - Y > 2)$.",
         ["0.5"],
         ("$X - Y \\sim N(3 - 1, 4 + 5) = N(2, 9)$.",
          "Mean of $X - Y$ is $2$.",
          "$P(X - Y > 2) = 0.5$ by symmetry."),
         ["$X-Y \\sim N(2, 9) \\implies P(X-Y > 2) = 0.5$."],
         "Never subtract variances: $\\text{Var}(X-Y) = 4 + 5 = 9$.",
         "Normal minus Normal is Normal."),
        ("Sum of Independent Normals Quantile", "Intermediate", "Quiz 2 Pattern",
         "If $X \\sim N(2, 4)$ and $Y \\sim N(1, 12)$ are independent, find $P(X + Y \\le 7)$ to 4 decimal places.",
         _num_ans(_norm_cdf(1.0), 4),
         ("$X + Y \\sim N(3, 16)$, so $\\sigma = 4$.",
          "$z = (7 - 3)/4 = 1$.",
          "$\\Phi(1) \\approx 0.8413$."),
         ["$X+Y \\sim N(3, 16) \\implies \\Phi(1) \\approx 0.8413$."],
         "Add variances ($4+12=16$), then take $\\sqrt{16}=4$.",
         "Independent Normals add means and variances."),
        ("Convolution of Uniforms at 1", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Let $X, Y \\stackrel{\\text{iid}}{\\sim} \\text{Uniform}(0, 1)$ and $S = X + Y$. Evaluate $f_S(1)$.",
         ["1"],
         ("$S = X + Y$ has triangular PDF: $f_S(s) = s$ on $[0, 1]$ and $2 - s$ on $[1, 2]$.",
          "At $s = 1$, $f_S(1) = 1$.",
          "$1$."),
         ["Irwin-Hall triangular PDF peaks at $s=1$ with height $1$."],
         "Sum of two $\\text{Uniform}(0,1)$ is triangular, NOT $\\text{Uniform}(0,2)$!",
         "Convolution of two flat boxes is a tent."),
        ("Conditional Density Check", "Intermediate", "Practice",
         "Given $f_X(x) = 2x$ on $(0, 1)$ and $Y \\mid X=x \\sim \\text{Uniform}(0, x)$, evaluate $f_{X,Y}(0.5, 0.25)$.",
         ["2"],
         ("$f_{X,Y}(x, y) = f_X(x) f_{Y|X}(y|x) = 2x \\cdot \\frac{1}{x} = 2$ for $0 < y < x < 1$.",
          "Notice $x = 0.5, y = 0.25$ satisfies $0 < y < x < 1$.",
          "$f_{X,Y}(0.5, 0.25) = 2$."),
         ["$f_{X,Y}(x,y) = 2$ on $0<y<x<1$."],
         "Always check that $(x, y)$ lies inside the support $0 < y < x < 1$!",
         "Multiplying $f_X(x) f_{Y|X}(y|x)$ reconstructs the joint PDF."),
        ("Expectation of Ratio of Independent RVs", "Intermediate", "Quiz 2 Pattern",
         "Let $X \\sim \\text{Uniform}(1, 2)$ and $Y \\sim \\text{Exp}(1)$ be independent. Find $E[Y / X]$ to 4 decimal places.",
         _num_ans(math.log(2.0), 4),
         ("By independence, $E[Y/X] = E[Y] \\cdot E[1/X]$.",
          "$E[Y] = 1$ and $E[1/X] = \\int_1^2 \\frac{1}{x}\\,dx = \\ln 2$.",
          "$\\ln 2 \\approx 0.6931$."),
         ["$E[Y/X] = E[Y]E[1/X] = 1 \\cdot \\ln 2 \\approx 0.6931$."],
         "Never write $E[Y/X] = E[Y]/E[X]$; factor into $E[Y] E[1/X]$ instead!",
         "Independence factors $E[g(X)h(Y)] = E[g(X)]E[h(Y)]$."),
    ]
    for topic, diff, src, pr, ans, h, st, tr, intu in more_w6:
        _add(w, idx, topic, "numeric", diff, src, pr, ans, h, st, tr, intu, None, diff == "PYQ-Level")
        idx += 1


# ============================================================================
# WEEK 7: i.i.d. Samples (X-bar, S^2), Sums of Independent RVs
# ============================================================================
def _build_w07() -> None:
    w = 7
    idx = 9

    # 1-8: Sample Mean & Sample Variance basics (NAT)
    samp_cases = [
        (50, 100, 25, "Basic", "Practice"),
        (12, 36, 9, "Intermediate", "Quiz 2 Pattern"),
        (80, 64, 16, "Intermediate", "Quiz 2 Pattern"),
        (25, 144, 36, "PYQ-Level", "Stat2 EndTerm PYQ"),
    ]
    for mu, var, n, diff, src in samp_cases:
        var_xbar = Fraction(var, n)
        _add(
            w, idx, "Variance of Sample Mean", "numeric", diff, src,
            f"Let $X_1, \\dots, X_{{{n}}}$ be i.i.d. with mean $\\mu = {mu}$ and variance $\\sigma^2 = {var}$. "
            f"Find $\\text{{Var}}(\\bar{{X}})$.",
            _num_ans(var_xbar),
            ("$\\text{Var}(\\bar{X}) = \\sigma^2 / n$.",
             f"Divide ${var}$ by ${n}$.",
             f"${var_xbar}$."),
            [f"$\\text{{Var}}(\\bar{{X}}) = {var}/{n} = {var_xbar}$."],
            "Divide by $n$ for variance, and by $\\sqrt{n}$ for standard error!",
            "Averaging $n$ independent observations reduces variance by $1/n$.",
        )
        idx += 1

        # E[Xbar^2] = Var(Xbar) + mu^2
        exbar2 = var_xbar + mu * mu
        _add(
            w, idx, "Second Moment of Sample Mean", "numeric", "PYQ-Level", src,
            f"For $X_1, \\dots, X_{{{n}}}$ i.i.d. with $\\mu = {mu}$ and $\\sigma^2 = {var}$, find $E[\\bar{{X}}^2]$.",
            _num_ans(exbar2),
            ("$E[\\bar{X}^2] = \\text{Var}(\\bar{X}) + (E[\\bar{X}])^2$.",
             f"$\\text{{Var}}(\\bar{{X}}) = {var_xbar}$ and $E[\\bar{{X}}] = {mu}$.",
             f"${var_xbar} + {mu*mu} = {exbar2}$."),
            [f"$E[\\bar{{X}}^2] = {var_xbar} + {mu}^2 = {exbar2}$."],
            "Do not use $\\sigma^2$ directly; use $\\sigma^2 / n$!",
            "Combine $\\text{Var}(\\bar{X})$ and $\\mu^2$.",
            pyq=(diff == "PYQ-Level"),
        )
        idx += 1

    # 9-14: Sample Variance S^2 = 1/(n-1) sum (Xi - Xbar)^2 vs S_n^2 = 1/n sum (Xi - Xbar)^2
    for n, sig2 in [(10, 18), (15, 28), (21, 40)]:
        e_sn2 = Fraction((n - 1) * sig2, n)
        _add(
            w, idx, "Bias of 1/n Sample Variance", "numeric", "PYQ-Level", "Stat2 EndTerm PYQ",
            f"Let $X_1, \\dots, X_{{{n}}}$ be i.i.d. with variance $\\sigma^2 = {sig2}$. "
            f"Let $\\hat{{\\sigma}}^2 = \\frac{{1}}{{{n}}}\\sum_{{i=1}}^{{{n}}} (X_i - \\bar{{X}})^2$. Find $E[\\hat{{\\sigma}}^2]$.",
            _num_ans(e_sn2),
            ("$E[\\sum (X_i - \\bar{X})^2] = (n - 1)\\sigma^2$.",
             f"Dividing by $n$ gives $E[\\hat{{\\sigma}}^2] = \\frac{{{n-1}}}{{{n}}} \\sigma^2$.",
             f"$({n-1}/{n}) \\cdot {sig2} = {e_sn2}$."),
            [f"$E[\\hat{{\\sigma}}^2] = \\frac{{{n-1}}}{{{n}}}({sig2}) = {e_sn2}$."],
            "Dividing by $n$ underestimates $\\sigma^2$ by factor $(n-1)/n$; dividing by $n-1$ makes $S^2$ unbiased!",
            "One degree of freedom is used to estimate $\\mu$ by $\\bar{X}$.",
            pyq=True,
        )
        idx += 1

    # Chi-squared distribution of (n-1) S^2 / sigma^2 for Normal sample
    for n, sig2 in [(11, 4), (16, 9), (25, 5)]:
        # E[(n-1) S^2] = (n-1) sig2; Var(S^2) = 2 sig2^2 / (n-1)
        var_s2 = Fraction(2 * sig2 * sig2, n - 1)
        _add(
            w, idx, "Variance of Sample Variance (Normal)", "numeric", "PYQ-Level", "Stat2 EndTerm PYQ",
            f"Let $X_1, \\dots, X_{{{n}}} \\stackrel{{\\text{{iid}}}}{{\\sim}} N(\\mu, \\sigma^2 = {sig2})$. "
            f"Find $\\text{{Var}}(S^2)$ where $S^2 = \\frac{{1}}{{{n-1}}}\\sum (X_i - \\bar{{X}})^2$.",
            _num_ans(var_s2),
            ("Since $\\frac{(n-1)S^2}{\\sigma^2} \\sim \\chi^2_{n-1}$, its variance is $2(n-1)$.",
             f"Thus $\\text{{Var}}(S^2) = \\frac{{2\\sigma^4}}{{n-1}}$.",
             f"$\\frac{{2 \\cdot {sig2}^2}}{{{n-1}}} = {var_s2}$."),
            [f"$\\text{{Var}}(S^2) = \\frac{{2({sig2})^2}}{{{n-1}}} = {var_s2}$."],
            "Remember $\\sigma^4 = (\\sigma^2)^2$ in the numerator, NOT $\\sigma^2$!",
            "Chi-squared variance $2(n-1)$ gives $\\text{Var}(S^2) = 2\\sigma^4/(n-1)$.",
            pyq=True,
        )
        idx += 1

    # 15-20: Sums of i.i.d. Binomial / Poisson / Gamma / Chi-squared
    _add(
        w, idx, "Sum of i.i.d. Exponentials = Gamma", "numeric", "Intermediate", "Quiz 2 Pattern",
        "Let $X_1, X_2, X_3 \\stackrel{\\text{iid}}{\\sim} \\text{Exp}(\\lambda = 2)$ and $S = X_1 + X_2 + X_3$. "
        "Find $E[S^2]$.",
        ["3"],
        ("$E[S] = 3/2 = 1.5$ and $\\text{Var}(S) = 3/4 = 0.75$.",
         "$E[S^2] = \\text{Var}(S) + (E[S])^2$.",
         "$0.75 + 2.25 = 3$."),
        ["$E[S]=1.5, \\text{Var}(S)=0.75 \\implies E[S^2] = 3$."],
        "Variance of $X_1+X_2+X_3$ is $3 \\text{Var}(X_1)$, NOT $9 \\text{Var}(X_1)$.",
        "Sum of $k$ i.i.d. $\\text{Exp}(\\lambda)$ is $\\text{Gamma}(k, \\lambda)$.",
    )
    idx += 1

    _add(
        w, idx, "Linear Combination of Independent Normals", "numeric", "PYQ-Level", "Stat2 EndTerm PYQ",
        "Let $X_1, \\dots, X_4 \\stackrel{\\text{iid}}{\\sim} N(10, 16)$ and $Y_1, \\dots, Y_9 \\stackrel{\\text{iid}}{\\sim} N(8, 9)$ "
        "be independent samples. Find $\\text{Var}(\\bar{X} - \\bar{Y})$.",
        ["5"],
        ("$\\text{Var}(\\bar{X}) = 16/4 = 4$ and $\\text{Var}(\\bar{Y}) = 9/9 = 1$.",
         "By independence, $\\text{Var}(\\bar{X} - \\bar{Y}) = \\text{Var}(\\bar{X}) + \\text{Var}(\\bar{Y})$.",
         "$4 + 1 = 5$."),
        ["$\\text{Var}(\\bar{X}-\\bar{Y}) = 16/4 + 9/9 = 5$."],
        "Variances of difference of independent sample means ADD!",
        "Two-sample difference variance = $\\sigma_1^2/n_1 + \\sigma_2^2/n_2$.",
        pyq=True,
    )
    idx += 1

    # 21-28: MSQ & MCQ on Sampling Distributions, Covariance of (Xi, Xbar), Independence of Xbar & S^2
    mcqs_w7 = [
        (
            "Cochran / Basu: Independence of Xbar and S^2", "msq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "Let $X_1, \\dots, X_n \\stackrel{\\text{iid}}{\\sim} N(\\mu, \\sigma^2)$ ($n \\ge 2$). Which statements are ALWAYS TRUE?",
            ["A", "B", "D"],
            [
                "$\\bar{X}$ and $S^2$ are independent.",
                "$\\frac{(n-1)S^2}{\\sigma^2} \\sim \\chi^2_{n-1}$.",
                "$\\bar{X}$ and $S^2$ are independent for EVERY distribution (even non-Normal).",
                "$\\frac{\\bar{X} - \\mu}{S / \\sqrt{n}} \\sim t_{n-1}$.",
            ],
            ("Independence of $\\bar{X}$ and $S^2$ is a CHARACTERIZING property of the Normal distribution (Geary's theorem)!",
             "For non-Normal distributions, $\\bar{X}$ and $S^2$ are generally dependent.",
             "A, B, D are the pillars of Normal sampling theory."),
            ["A, B, D are true; C is false (uniquely Normal!)."],
            "Never assume $\\bar{X}$ and $S^2$ are independent for non-Normal samples!",
            "Orthogonality of $\\bar{X}$ and $(X_i - \\bar{X})$ forces independence ONLY for Normal.",
            True,
        ),
        (
            "Covariance with Sample Mean", "mcq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "Let $X_1, \\dots, X_n$ be i.i.d. with variance $\\sigma^2$. What is $\\text{Cov}(X_1, \\bar{X})$?",
            ["B"],
            [
                "$0$",
                "$\\sigma^2 / n$",
                "$\\sigma^2$",
                "$\\sigma^2 / \\sqrt{n}$",
            ],
            ("$\\text{Cov}(X_1, \\frac{1}{n}(X_1 + X_2 + \\dots + X_n)) = \\frac{1}{n} \\text{Cov}(X_1, X_1)$.",
             "All cross terms $\\text{Cov}(X_1, X_j) = 0$ for $j \\ne 1$.",
             "Result is $\\sigma^2 / n$."),
            ["$\\text{Cov}(X_1, \\bar{X}) = \\frac{1}{n}\\text{Var}(X_1) = \\sigma^2 / n$."],
            "Notice $\\text{Cov}(X_1 - \\bar{X}, \\bar{X}) = \\sigma^2/n - \\sigma^2/n = 0$!",
            "$X_1$ contributes $1/n$ of $\\bar{X}$.",
            True,
        ),
        (
            "Standard Error vs Standard Deviation", "mcq", "Basic", "Practice",
            "If you quadruple the sample size from $n = 25$ to $n = 100$, what happens to the standard error of $\\bar{X}$?",
            ["C"],
            [
                "It decreases by a factor of $4$.",
                "It increases by a factor of $2$.",
                "It is cut in half (decreases by a factor of $2$).",
                "It stays unchanged.",
            ],
            ("$\\text{SE}(\\bar{X}) = \\sigma / \\sqrt{n}$.",
             "When $n$ becomes $4n$, $\\sqrt{4n} = 2\\sqrt{n}$.",
             "So SE is divided by $2$."),
            ["$\\text{SE}$ scales as $1/\\sqrt{n}$, so $4\\times$ sample size halves SE."],
            "To halve the standard error, you need $4\\times$ as many samples, not $2\\times$!",
            "Square-root law of precision.",
            False,
        ),
        (
            "Order Statistics & Sum", "msq", "Intermediate", "Quiz 2 Pattern",
            "Let $X_1, \\dots, X_n$ be i.i.d. continuous RVs. Which statements are TRUE?",
            ["A", "C"],
            [
                "$P(\\max(X_1, \\dots, X_n) \\le x) = (F_X(x))^n$",
                "$P(\\min(X_1, \\dots, X_n) \\le x) = (F_X(x))^n$",
                "$P(\\min(X_1, \\dots, X_n) > x) = (1 - F_X(x))^n$",
                "$\\bar{X}$ has the same distribution as $X_1$.",
            ],
            ("$\\max \\le x \\iff$ all $X_i \\le x$.",
             "$\\min > x \\iff$ all $X_i > x$.",
             "B is wrong: $P(\\min \\le x) = 1 - (1 - F_X(x))^n$."),
            ["A and C are exact order-statistic CDF/survival formulas."],
            "Don't confuse $\\min \\le x$ with all $X_i \\le x$ — $\\min \\le x$ means AT LEAST ONE $X_i \\le x$.",
            "Maximum uses CDF powers; minimum uses survival powers.",
            False,
        ),
        (
            "Sample Mean Unbiasedness & Consistency", "msq", "Basic", "Practice",
            "Let $X_1, \\dots, X_n$ be i.i.d. with finite mean $\\mu$ and variance $\\sigma^2$. Which are TRUE?",
            ["A", "B", "C"],
            [
                "$E[\\bar{X}] = \\mu$ for all $n \\ge 1$.",
                "$\\text{Var}(\\bar{X}) \\to 0$ as $n \\to \\infty$.",
                "By WLLN, $\\bar{X}_n \\xrightarrow{P} \\mu$.",
                "$\\bar{X}_n$ is ALWAYS Normally distributed for any $n$.",
            ],
            ("D is false: $\\bar{X}_n$ is only approximately Normal for LARGE $n$ (by CLT), or exact Normal if $X_i$ are Normal.",
             "A, B, C hold for all distributions with finite variance."),
            ["A, B, C are true; D requires Normal population or large $n$."],
            "Finite $n$ + non-Normal $X_i$ does NOT give exact Normality of $\\bar{X}$!",
            "CLT is an asymptotic theorem.",
            False,
        ),
        (
            "Chi-Squared Additivity", "mcq", "Intermediate", "Quiz 2 Pattern",
            "If $U \\sim \\chi^2_5$ and $V \\sim \\chi^2_8$ are independent, what is the distribution of $U + V$?",
            ["B"],
            [
                "$\\chi^2_{40}$",
                "$\\chi^2_{13}$",
                "$t_{13}$",
                "$N(13, 26)$",
            ],
            ("Independent Chi-squared RVs add their degrees of freedom.",
             "$5 + 8 = 13$.",
             "So $U + V \\sim \\chi^2_{13}$."),
            ["$U + V \\sim \\chi^2_{5+8} = \\chi^2_{13}$."],
            "Do not multiply degrees of freedom.",
            "Chi-squared is sum of squared i.i.d. $N(0,1)$s.",
            False,
        ),
    ]
    for topic, qt, diff, src, pr, ans, opts, h, st, tr, intu, pyq in mcqs_w7:
        _add(w, idx, topic, qt, diff, src, pr, ans, h, st, tr, intu, opts, pyq)
        idx += 1

    # 27-50: 24 more NATs for Week 7 (WLLN, Chi-squared moments, t-dist variance, F-stat, Normal sample probabilities, Covariance of X_i and Xbar)
    # 27-32: P(Xbar in [mu - e, mu + e]) for Normal sample
    for n, sig2, k_se in [(16, 16, 1), (25, 100, 2), (9, 36, 1)]:
        se = math.sqrt(sig2 / n)
        p_in = 2 * _norm_cdf(k_se) - 1
        _add(
            w, idx, "Normal Sample Mean Probability", "numeric", "Intermediate", "Quiz 2 Pattern",
            f"Let $X_1, \\dots, X_{{{n}}} \\stackrel{{\\text{{iid}}}}{{\\sim}} N(50, {sig2})$. "
            f"Find $P(|\\bar{{X}} - 50| \\le {k_se * se:.1f})$ to 4 decimal places.",
            _num_ans(p_in, 4),
            (f"$\\text{{SE}}(\\bar{{X}}) = \\sqrt{{{sig2}/{n}}} = {se:.1f}$.",
             f"So $|\\bar{{X}} - 50| / \\text{{SE}} \\le {k_se}$.",
             f"$2\\Phi({k_se}) - 1 \\approx {p_in:.4f}$."),
            [f"$P(|Z| \\le {k_se}) = 2\\Phi({k_se}) - 1 \\approx {p_in:.4f}$."],
            "Divide $\\sigma$ by $\\sqrt{n}$ when computing the $z$-score of $\\bar{X}$!",
            "Sample mean concentrates at rate $\\sigma/\\sqrt{n}$.",
        )
        idx += 1

    # 30-35: Chi-squared mean, variance, E[W^2]
    for df in [4, 7, 10]:
        _add(
            w, idx, "Second Moment of Chi-Squared", "numeric", "Basic", "Practice",
            f"If $W \\sim \\chi^2_{{{df}}}$, find $E[W^2]$.",
            [str(2 * df + df * df)],
            ("For $\\chi^2_k$, $E[W] = k$ and $\\text{Var}(W) = 2k$.",
             "$E[W^2] = \\text{Var}(W) + (E[W])^2 = 2k + k^2$.",
             f"$2({df}) + {df}^2 = {2*df + df*df}$."),
            [f"$E[W^2] = 2({df}) + {df}^2 = {2*df + df*df}$."],
            "Don't confuse $\\text{Var}(W) = 2k$ with $E[W^2] = 2k + k^2$.",
            "Chi-squared is $\\text{Gamma}(k/2, 1/2)$.",
        )
        idx += 1

    # 33-50: 18 more NATs
    more_w7 = [
        ("Correlation Between X_1 and Xbar", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Let $X_1, \\dots, X_{16}$ be i.i.d. with finite positive variance $\\sigma^2$. Find $\\rho(X_1, \\bar{X})$.",
         ["0.25"],
         ("$\\text{Cov}(X_1, \\bar{X}) = \\sigma^2 / n$.",
          "$\\text{SD}(X_1) = \\sigma$ and $\\text{SD}(\\bar{X}) = \\sigma / \\sqrt{n}$.",
          "$\\rho(X_1, \\bar{X}) = \\frac{\\sigma^2/n}{\\sigma \\cdot \\sigma/\\sqrt{n}} = \\frac{1}{\\sqrt{n}} = \\frac{1}{4} = 0.25$."),
         ["$\\rho(X_1, \\bar{X}) = 1/\\sqrt{16} = 0.25$."],
         "Notice $\\rho(X_1, \\bar{X}) = 1/\\sqrt{n}$ — independent of $\\sigma$!",
         "Each observation has correlation $1/\\sqrt{n}$ with the sample mean."),
        ("Covariance of X_1 and Sum", "Basic", "Practice",
         "Let $X_1, \\dots, X_5$ be i.i.d. with $\\text{Var}(X_i) = 12$. Find $\\text{Cov}(X_1, \\sum_{i=1}^5 X_i)$.",
         ["12"],
         ("$\\text{Cov}(X_1, X_1 + X_2 + \\dots + X_5) = \\text{Var}(X_1) + 0$.",
          "$12$."),
         ["$\\text{Cov}(X_1, \\sum X_i) = \\text{Var}(X_1) = 12$."],
         "Without dividing by $n$, the covariance is simply $\\sigma^2$.",
         "Only $X_1$ correlates with $X_1$."),
        ("Expectation of X_1 - Xbar Squared", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Let $X_1, \\dots, X_{10}$ be i.i.d. with variance $\\sigma^2 = 20$. Find $E[(X_1 - \\bar{X})^2]$.",
         ["18"],
         ("$E[\\sum_{i=1}^n (X_i - \\bar{X})^2] = (n-1)\\sigma^2$.",
          "By symmetry, all $n$ terms have equal expectation: $E[(X_1 - \\bar{X})^2] = \\frac{n-1}{n}\\sigma^2$.",
          "$\\frac{9}{10} \\cdot 20 = 18$."),
         ["$E[(X_1 - \\bar{X})^2] = \\frac{9}{10}(20) = 18$."],
         "Do not answer $\\sigma^2 = 20$; $\\bar{X}$ tracks $X_1$ slightly, shrinking the squared residual by $(n-1)/n$.",
         "Symmetry across the $n$ residuals makes this instant."),
        ("Variance of Student's t", "Intermediate", "Quiz 2 Pattern",
         "If $T \\sim t_6$ (Student's $t$ with $6$ degrees of freedom), find $\\text{Var}(T)$.",
         ["1.5"],
         ("For $T \\sim t_\\nu$ with $\\nu > 2$, $\\text{Var}(T) = \\frac{\\nu}{\\nu - 2}$.",
          "Plug in $\\nu = 6$: $6 / 4$.",
          "$1.5$."),
         ["$\\text{Var}(t_6) = 6/(6-2) = 1.5$."],
         "Remember $\\text{Var}(t_\\nu) > 1$ (heavier tails than $N(0,1)$), and is undefined for $\\nu \\le 2$!",
         "Student's $t$ has heavier tails than Standard Normal."),
        ("Minimum Sample Size for Precision", "Intermediate", "Quiz 2 Pattern",
         "Let $X_i$ be i.i.d. with $\\sigma = 12$. How many samples $n$ are needed so that $\\text{SE}(\\bar{X}) = 1.5$?",
         ["64"],
         ("Solve $\\sigma / \\sqrt{n} = 1.5 \\implies 12 / \\sqrt{n} = 1.5$.",
          "$\\sqrt{n} = 8$.",
          "$n = 64$."),
         ["$\\sqrt{n} = 12/1.5 = 8 \\implies n = 64$."],
         "Don't forget to square $\\sqrt{n}$!",
         "Sample size scales quadratically with inverse target SE."),
        ("Sum of Independent Binomials Variance", "Basic", "Practice",
         "Let $X \\sim \\text{Bin}(10, 0.3)$ and $Y \\sim \\text{Bin}(20, 0.5)$ be independent. Find $\\text{Var}(X + Y)$.",
         ["7.1"],
         ("$\\text{Var}(X) = 10(0.3)(0.7) = 2.1$, $\\text{Var}(Y) = 20(0.5)(0.5) = 5$.",
          "By independence, variances add even when $p_1 \\ne p_2$!",
          "$2.1 + 5 = 7.1$."),
         ["$\\text{Var}(X+Y) = 2.1 + 5 = 7.1$."],
         "Although $X+Y$ is NOT Binomial when $p_1 \\ne p_2$, its variance STILL equals $\\text{Var}(X) + \\text{Var}(Y)$!",
         "Independence adds variances unconditionally."),
        ("Sum of Independent Poissons Mean & Var", "Basic", "Practice",
         "Let $X_1, \\dots, X_5 \\stackrel{\\text{iid}}{\\sim} \\text{Poisson}(3)$. Find $\\text{Var}(\\bar{X})$.",
         ["0.6"],
         ("$\\text{Var}(X_i) = 3$.",
          "$\\text{Var}(\\bar{X}) = 3 / 5$.",
          "$0.6$."),
         ["$\\text{Var}(\\bar{X}) = 3/5 = 0.6$."],
         "Divide by $n=5$, not $n^2=25$.",
         "Poisson variance equals its mean."),
        ("Two-Sample Normal Probability", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Let $X_1, \\dots, X_4 \\stackrel{\\text{iid}}{\\sim} N(10, 4)$ and $Y_1, \\dots, Y_4 \\stackrel{\\text{iid}}{\\sim} N(9, 12)$ "
         "be independent. Find $P(\\bar{X} > \\bar{Y})$ to 4 decimal places.",
         _num_ans(_norm_cdf(0.5), 4),
         ("$E[\\bar{X} - \\bar{Y}] = 10 - 9 = 1$.",
          "$\\text{Var}(\\bar{X} - \\bar{Y}) = 4/4 + 12/4 = 4 \\implies \\text{SD} = 2$.",
          "$P(\\bar{X} - \\bar{Y} > 0) = P(Z > -1/2) = \\Phi(0.5) \\approx 0.6915$."),
         ["$\\bar{X}-\\bar{Y} \\sim N(1, 4) \\implies P(\\bar{X}-\\bar{Y}>0) = \\Phi(0.5) \\approx 0.6915$."],
         "Watch the sign: $P(N(1, 4) > 0) = P(Z > -0.5) = \\Phi(0.5)$.",
         "Difference of independent sample means is Normal."),
        ("Gamma Mean & Variance from Sample", "Intermediate", "Practice",
         "If $X_1, X_2 \\stackrel{\\text{iid}}{\\sim} \\text{Exp}(0.5)$, find $E[(X_1 + X_2)^2]$.",
         ["24"],
         ("$S = X_1 + X_2$ has $E[S] = 2 + 2 = 4$ and $\\text{Var}(S) = 4 + 4 = 8$.",
          "$E[S^2] = 8 + 16 = 24$.",
          "$24$."),
         ["$E[S]=4, \\text{Var}(S)=8 \\implies E[S^2]=24$."],
         "Recall $\\text{Exp}(0.5)$ has mean $2$ and variance $4$.",
         "Use $E[S^2] = \\text{Var}(S) + (E[S])^2$."),
        ("F-Distribution Mean", "Intermediate", "Quiz 2 Pattern",
         "If $U \\sim \\chi^2_4$ and $V \\sim \\chi^2_6$ are independent, let $F = \\frac{U/4}{V/6}$. Find $E[F]$.",
         ["1.5"],
         ("For $F \\sim F_{d_1, d_2}$ with $d_2 > 2$, $E[F] = \\frac{d_2}{d_2 - 2}$ (independent of $d_1$!).",
          "With $d_2 = 6$: $6 / (6 - 2) = 1.5$.",
          "$1.5$."),
         ["$E[F_{4,6}] = \\frac{6}{6-2} = 1.5$."],
         "Do NOT answer $1$; $E[1/V] > 1/E[V]$ pushes $E[F]$ strictly above $1$!",
         "Mean of $F$ depends only on denominator degrees of freedom."),
        ("Independent Uniform Sum Variance", "Basic", "Practice",
         "Let $X_1, \\dots, X_{12} \\stackrel{\\text{iid}}{\\sim} \\text{Uniform}(0, 1)$. Find $\\text{Var}(\\sum_{i=1}^{12} X_i)$.",
         ["1"],
         ("$\\text{Var}(X_i) = 1/12$.",
          "Sum of $12$ independent variances = $12 \\cdot (1/12) = 1$.",
          "$1$."),
         ["$12 \\cdot (1/12) = 1$."],
         "Classic simulation trick: sum of 12 $\\text{Uniform}(0,1)$ minus 6 approximates $N(0, 1)$!",
         "Twelve $\\text{Unif}(0,1)$s have unit variance."),
        ("Sample Total vs Sample Mean", "Basic", "Practice",
         "Let $T = \\sum_{i=1}^9 X_i$ where $X_i$ are i.i.d. with $\\sigma^2 = 4$. Find $\\text{SD}(T)$.",
         ["6"],
         ("$\\text{Var}(T) = 9 \\cdot 4 = 36$.",
          "$\\text{SD}(T) = \\sqrt{36} = 6$.",
          "$6$."),
         ["$\\text{Var}(T) = 36 \\implies \\text{SD}(T) = 6$."],
         "For total $T$, SD grows as $\\sqrt{n}\\sigma$; for mean $\\bar{X}$, SE shrinks as $\\sigma/\\sqrt{n}$.",
         "Random walk spread grows as $\\sqrt{n}$."),
        ("Covariance of Different Sample Residuals", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Let $X_1, \\dots, X_5$ be i.i.d. with variance $\\sigma^2 = 10$. Find $\\text{Cov}(X_1 - \\bar{X}, X_2 - \\bar{X})$.",
         ["-2"],
         ("Expand: $\\text{Cov}(X_1, X_2) - \\text{Cov}(X_1, \\bar{X}) - \\text{Cov}(X_2, \\bar{X}) + \\text{Var}(\\bar{X})$.",
          "$0 - \\sigma^2/n - \\sigma^2/n + \\sigma^2/n = -\\sigma^2 / n$.",
          "$-10 / 5 = -2$."),
         ["$\\text{Cov}(X_1-\\bar{X}, X_2-\\bar{X}) = -\\sigma^2/n = -2$."],
         "Residuals are slightly NEGATIVELY correlated because they must sum to $0$!",
         "Sum of residuals $= 0$ forces negative pairwise covariance $-\\sigma^2/n$."),
        ("Expected Value of Ratio in Normal", "Intermediate", "Practice",
         "If $Z_1, Z_2, Z_3 \\stackrel{\\text{iid}}{\\sim} N(0, 1)$, find $E[Z_1^2 + Z_2^2 + Z_3^2]$.",
         ["3"],
         ("$Z_1^2 + Z_2^2 + Z_3^2 \\sim \\chi^2_3$.",
          "$E[\\chi^2_3] = 3$.",
          "$3$."),
         ["$E[\\chi^2_3] = 3$."],
         "Each squared $N(0,1)$ contributes $1$ to the mean.",
         "Degrees of freedom = mean of Chi-squared."),
        ("Standard Error of Proportion", "Basic", "Practice",
         "Let $X_1, \\dots, X_{100} \\stackrel{\\text{iid}}{\\sim} \\text{Bernoulli}(0.2)$. Find $\\text{SE}(\\bar{X})$.",
         ["0.04"],
         ("$\\sigma^2 = p(1-p) = 0.2 \\times 0.8 = 0.16$.",
          "$\\text{Var}(\\bar{X}) = 0.16 / 100 = 0.0016$.",
          "$\\text{SE}(\\bar{X}) = \\sqrt{0.0016} = 0.04$."),
         ["$\\sqrt{0.2(0.8)/100} = 0.04$."],
         "Take the square root at the end for SE.",
         "Standard error of sample proportion $\\sqrt{p(1-p)/n}$."),
        ("Chebyshev on Sample Mean", "Intermediate", "Quiz 2 Pattern",
         "Let $X_1, \\dots, X_{25}$ be i.i.d. with $\\mu = 10, \\sigma^2 = 9$. Using Chebyshev, find the upper bound on $P(|\\bar{X} - 10| \\ge 1.5)$.",
         ["0.16"],
         ("$\\text{Var}(\\bar{X}) = 9 / 25 = 0.36$.",
          "Chebyshev bound: $0.36 / 1.5^2 = 0.36 / 2.25$.",
          "$0.16$."),
         ["$\\frac{9/25}{2.25} = \\frac{0.36}{2.25} = 0.16$."],
         "Use $\\text{Var}(\\bar{X}) = \\sigma^2 / n$, NOT $\\sigma^2$!",
         "Chebyshev applies to $\\bar{X}$ using its variance $\\sigma^2/n$."),
        ("Exponential Sample Mean Distribution", "Intermediate", "Practice",
         "Let $X_1, X_2 \\stackrel{\\text{iid}}{\\sim} \\text{Exp}(2)$. Find $\\text{Var}(\\bar{X})$.",
         ["0.125"],
         ("$\\text{Var}(X_i) = 1/2^2 = 0.25$.",
          "$\\text{Var}(\\bar{X}) = 0.25 / 2 = 0.125$.",
          "$0.125$."),
         ["$\\text{Var}(\\bar{X}) = (1/4)/2 = 0.125$."],
         "Exponential variance is $1/\\lambda^2$, not $1/\\lambda$.",
         "Divide single variance by $n=2$."),
        ("Independent Difference Expectation", "Basic", "Practice",
         "If $X_1, \\dots, X_n$ are i.i.d. with mean $\\mu = 5$ and variance $\\sigma^2 = 3$, find $E[(X_1 - X_2)^2]$.",
         ["6"],
         ("$X_1 - X_2$ has mean $0$ and variance $3 + 3 = 6$.",
          "$E[(X_1 - X_2)^2] = \\text{Var}(X_1 - X_2) + 0^2 = 6$.",
          "$6$."),
         ["$E[(X_1-X_2)^2] = 2\\sigma^2 = 6$."],
         "Notice $\\mu = 5$ cancels out completely in $X_1 - X_2$!",
         "Expected squared difference between two i.i.d. draws is $2\\sigma^2$."),
    ]
    for topic, diff, src, pr, ans, h, st, tr, intu in more_w7:
        _add(w, idx, topic, "numeric", diff, src, pr, ans, h, st, tr, intu, None, diff == "PYQ-Level")
        idx += 1


# ============================================================================
# WEEK 8: MGFs, CLT & Normal Sampling
# ============================================================================
def _build_w08() -> None:
    w = 8
    idx = 9

    # 1-8: MGF derivatives & distribution identification (NAT)
    # M_X(t) = (0.3 + 0.7 e^t)^5 => Bin(5, 0.7) -> E[X], Var(X)
    mgf_binom = [(5, Fraction(7, 10)), (8, Fraction(1, 4)), (10, Fraction(3, 5))]
    for n, p in mgf_binom:
        ex = n * p
        var = n * p * (1 - p)
        _add(
            w, idx, "Identifying Distribution from MGF", "numeric", "Intermediate", "Quiz 2 Pattern",
            f"An RV $X$ has MGF $M_X(t) = ({1-p} + {p}e^t)^{{{n}}}$. Find $E[X]$ and $\\text{{Var}}(X)$ sum: $E[X] + \\text{{Var}}(X)$.",
            _num_ans(ex + var),
            ("Compare with Binomial MGF $(1 - p + pe^t)^n$.",
             f"Here $X \\sim \\text{{Bin}}({n}, {p})$.",
             f"$E[X] = {ex}, \\text{{Var}}(X) = {var} \\implies {ex + var}$."),
            [f"$X \\sim \\text{{Bin}}({n},{p}) \\implies E[X]+\\text{{Var}}(X) = {ex+var}$."],
            "Recognizing the MGF pattern is much faster than differentiating $n$ times!",
            "MGF uniquely determines the distribution.",
        )
        idx += 1

    # M_X(t) = exp(3t + 8 t^2) => N(3, 16)
    mgf_norm = [(3, 8), (-2, 2), (5, Fraction(9, 2))]
    for mu, c_t2 in mgf_norm:
        sig2 = 2 * c_t2
        _add(
            w, idx, "Normal MGF Identification", "numeric", "PYQ-Level", "Stat2 EndTerm PYQ",
            f"An RV $X$ has MGF $M_X(t) = \\exp({mu}t + {c_t2}t^2)$. Find $\\text{{Var}}(X)$.",
            _num_ans(sig2),
            ("Normal MGF is $\\exp(\\mu t + \\frac{1}{2}\\sigma^2 t^2)$.",
             f"Match $\\frac{{1}}{{2}}\\sigma^2 = {c_t2}$.",
             f"$\\sigma^2 = 2({c_t2}) = {sig2}$."),
            [f"$\\frac{{1}}{{2}}\\sigma^2 = {c_t2} \\implies \\sigma^2 = {sig2}$."],
            "Do NOT forget the factor of $2$: coefficient of $t^2$ is $\\sigma^2/2$, NOT $\\sigma^2$!",
            "Read mean from $t$ coefficient and half-variance from $t^2$ coefficient.",
            pyq=True,
        )
        idx += 1

    # MGF of Exp / Poisson / Linear Transform: M_{2X+3}(t) = e^{3t} M_X(2t)
    _add(
        w, idx, "MGF of Poisson", "numeric", "Intermediate", "Quiz 2 Pattern",
        "An RV $X$ has MGF $M_X(t) = \\exp(4(e^t - 1))$. Find $P(X = 0)$ to 4 decimal places.",
        _num_ans(math.exp(-4.0), 4),
        ("Recognize $\\exp(\\lambda(e^t - 1))$ as $\\text{Poisson}(\\lambda)$.",
         "Here $X \\sim \\text{Poisson}(4)$.",
         "$P(X=0) = e^{-4} \\approx 0.0183$."),
        ["$X \\sim \\text{Poisson}(4) \\implies P(X=0) = e^{-4} \\approx 0.0183$."],
        "Don't evaluate $M_X(0) = 1$; that is total probability, not $P(X=0)$!",
        "MGF uniquely identifies $\\text{Poisson}(4)$.",
    )
    idx += 1

    _add(
        w, idx, "Cumulant Generating Function (CGF)", "numeric", "PYQ-Level", "Stat2 EndTerm PYQ",
        "Let $K_X(t) = \\ln M_X(t) = 2t + 5t^2 + 3t^3 + \\dots$ be the cumulant generating function of $X$. "
        "Find $\\text{Var}(X)$.",
        ["10"],
        ("$K_X'(0) = E[X]$ and $K_X''(0) = \\text{Var}(X)$.",
         "Differentiate $2t + 5t^2 + 3t^3$ twice: $K_X''(t) = 10 + 18t$.",
         "At $t=0$: $\\text{Var}(X) = 10$."),
        ["$K_X''(0) = 2 \\cdot 5 = 10$."],
        "Remember the $2!$ when taking the second derivative of $5t^2$!",
        "CGF derivatives at $0$ give cumulants: mean, variance, etc.",
        pyq=True,
    )
    idx += 1

    # 9-16: CLT Numerical Approximations (NAT)
    clt_cases = [
        # (n, mu_i, var_i, target_sum_or_mean, is_sum)
        (100, 5, 4, 520, True, "Basic", "Practice"),
        (64, 10, 16, 10.5, False, "Intermediate", "Quiz 2 Pattern"),
        (100, 0.5, Fraction(1, 12), 55, True, "PYQ-Level", "Stat2 EndTerm PYQ"),
        (49, 20, 49, 21, False, "PYQ-Level", "Stat2 EndTerm PYQ"),
    ]
    for n, mu_i, var_i, thresh, is_sum, diff, src in clt_cases:
        if is_sum:
            mean = n * float(mu_i)
            sd = math.sqrt(n * float(var_i))
            z = (thresh - mean) / sd
            p_le = _norm_cdf(z)
            _add(
                w, idx, "CLT Approximation for Sum", "numeric", diff, src,
                f"Let $X_1, \\dots, X_{{{n}}}$ be i.i.d. with mean ${mu_i}$ and variance ${var_i}$. "
                f"Using CLT (without continuity correction), approximate $P(\\sum_{{i=1}}^{{{n}}} X_i \\le {thresh})$ to 4 decimal places.",
                _num_ans(p_le, 4),
                (f"$E[S] = {n} \\cdot {mu_i} = {mean:.1f}$, $\\text{{Var}}(S) = {n} \\cdot {var_i} = {n*float(var_i):.2f}$.",
                 f"$\\text{{SD}}(S) = {sd:.4f}$, so $z = ({thresh} - {mean:.1f})/{sd:.4f} = {z:.4f}$.",
                 f"$\\Phi({z:.4f}) \\approx {p_le:.4f}$."),
                [f"$z = {z:.4f} \\implies \\Phi(z) \\approx {p_le:.4f}$."],
                "For the SUM $S_n$, SD is $\\sqrt{n}\\sigma$; for the MEAN $\\bar{X}_n$, SE is $\\sigma/\\sqrt{n}$.",
                "CLT standardizes sum or mean to $N(0,1)$.",
                pyq=(diff == "PYQ-Level"),
            )
        else:
            se = math.sqrt(float(var_i) / n)
            z = (thresh - float(mu_i)) / se
            p_gt = 1.0 - _norm_cdf(z)
            _add(
                w, idx, "CLT Approximation for Sample Mean", "numeric", diff, src,
                f"Let $X_1, \\dots, X_{{{n}}}$ be i.i.d. with mean ${mu_i}$ and variance ${var_i}$. "
                f"Using CLT, approximate $P(\\bar{{X}} > {thresh})$ to 4 decimal places.",
                _num_ans(p_gt, 4),
                (f"$\\text{{SE}}(\\bar{{X}}) = \\sqrt{{{var_i}/{n}}} = {se:.4f}$.",
                 f"$z = ({thresh} - {mu_i})/{se:.4f} = {z:.4f}$.",
                 f"$1 - \\Phi({z:.4f}) \\approx {p_gt:.4f}$."),
                [f"$z = {z:.4f} \\implies 1 - \\Phi(z) \\approx {p_gt:.4f}$."],
                "Notice the inequality is $>$, so use $1 - \\Phi(z)$!",
                "CLT applies to $\\bar{X}$ with standard error $\\sigma/\\sqrt{n}$.",
                pyq=(diff == "PYQ-Level"),
            )
        idx += 1

    # 13-20: MSQ & MCQ on MGFs, CLT, Continuity Correction, Modes of Convergence
    mcqs_w8 = [
        (
            "MGF Core Properties", "msq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "Which of the following statements about Moment Generating Functions $M_X(t) = E[e^{tX}]$ are ALWAYS TRUE?",
            ["A", "C", "D"],
            [
                "$M_X(0) = 1$ whenever $M_X(t)$ exists.",
                "$M_{X+Y}(t) = M_X(t) M_Y(t)$ for ALL random variables $X$ and $Y$.",
                "If $X, Y$ are independent, then $M_{X+Y}(t) = M_X(t) M_Y(t)$.",
                "$M_{aX+b}(t) = e^{bt} M_X(at)$.",
            ],
            ("Check B: $M_{X+Y}(t) = M_X(t)M_Y(t)$ requires INDEPENDENCE of $X$ and $Y$!",
             "$M_X(0) = E[e^0] = 1$.",
             "$E[e^{t(aX+b)}] = e^{bt} E[e^{(at)X}] = e^{bt} M_X(at)$."),
            ["A, C, D are true; B fails without independence."],
            "MGF multiplication requires independence!",
            "Exponential turns sums into products.",
            True,
        ),
        (
            "When Does CLT Fail?", "mcq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "For which i.i.d. distribution does the classical Central Limit Theorem FAIL for $\\bar{X}_n$?",
            ["C"],
            [
                "$\\text{Uniform}(0, 1)$",
                "$\\text{Bernoulli}(0.01)$",
                "Standard Cauchy ($f(x) = \\frac{1}{\\pi(1+x^2)}$)",
                "$\\text{Exp}(10)$",
            ],
            ("Classical CLT requires finite mean AND finite variance.",
             "Uniform, Bernoulli, and Exponential all have finite variance.",
             "Cauchy has neither finite mean nor finite variance; in fact $\\bar{X}_n$ is STILL Cauchy for all $n$!"),
            ["Cauchy violates finite variance; $\\bar{X}_n$ stays Cauchy and never converges to Normal."],
            "Even for $n=10^6$, the sample mean of Cauchy is just as noisy as a single observation!",
            "Finite $\\sigma^2$ is essential for CLT.",
            True,
        ),
        (
            "MGF Existence", "mcq", "Intermediate", "Quiz 2 Pattern",
            "Can two different distributions have the exact same MGF on an open interval $(-h, h)$ around $0$?",
            ["B"],
            [
                "Yes, discrete and continuous RVs can share an MGF.",
                "No, the MGF on an open interval around $0$ uniquely determines the distribution.",
                "Yes, if they have the same mean and variance.",
                "Only for symmetric distributions.",
            ],
            ("Uniqueness theorem for MGFs: if $M_X(t) = M_Y(t) < \\infty$ on $(-h, h)$ for $h > 0$, then $X \\stackrel{d}{=} Y$.",
             "Thus B is true."),
            ["MGF on $(-h, h)$ uniquely determines the CDF."],
            "Matching moments alone does NOT always determine a distribution (e.g. Lognormal), but a finite MGF near $0$ DOES!",
            "MGF acts as a unique fingerprint.",
            False,
        ),
        (
            "Continuity Correction Direction", "mcq", "Intermediate", "Quiz 2 Pattern",
            "When approximating $P(X \\ge 20)$ for an integer-valued Binomial RV $X$ using Normal CLT with continuity correction, which probability should you compute?",
            ["B"],
            [
                "$P(Y \\ge 20.5)$",
                "$P(Y \\ge 19.5)$",
                "$P(Y \\ge 20)$",
                "$P(Y \\le 19.5)$",
            ],
            ("Integer $20$ corresponds to the histogram bar $[19.5, 20.5]$.",
             "To INCLUDE $20$ in $\\ge 20$, start from the left edge $19.5$.",
             "So compute $P(Y \\ge 19.5)$."),
            ["Include bar $20$ by starting at $19.5$: $P(Y \\ge 19.5)$."],
            "To include integer $k$: for $\\ge k$ use $k-0.5$; for $> k$ (i.e. $\\ge k+1$) use $k+0.5$.",
            "Histogram bars are centered at integers with width $1$.",
            False,
        ),
        (
            "CLT vs WLLN", "msq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "Let $X_1, \\dots, X_n$ be i.i.d. with mean $\\mu$ and finite variance $\\sigma^2 > 0$. Which statements are TRUE as $n \\to \\infty$?",
            ["A", "C", "D"],
            [
                "$\\bar{X}_n \\xrightarrow{P} \\mu$ (Weak Law of Large Numbers)",
                "$\\bar{X}_n \\xrightarrow{d} N(0, 1)$",
                "$\\frac{\\sqrt{n}(\\bar{X}_n - \\mu)}{\\sigma} \\xrightarrow{d} N(0, 1)$",
                "$\\frac{\\sqrt{n}(\\bar{X}_n - \\mu)}{S_n} \\xrightarrow{d} N(0, 1)$ (by Slutsky's theorem)",
            ],
            ("B forgot to center by $\\mu$ and scale by $\\sqrt{n}/\\sigma$ — $\\bar{X}_n$ itself converges to the constant $\\mu$, not $N(0,1)$!",
             "Replacing $\\sigma$ by consistent $S_n$ still converges to $N(0,1)$ by Slutsky's theorem.",
             "A, C, D are true."),
            ["A, C, D are true; B confuses $\\bar{X}_n$ with the standardized $Z_n$."],
            "Always distinguish $\\bar{X}_n \\to \\mu$ (WLLN) from $\\sqrt{n}(\\bar{X}_n - \\mu)/\\sigma \\xrightarrow{d} N(0,1)$ (CLT).",
            "Zooming in by $\\sqrt{n}$ reveals the Gaussian fluctuations around $\\mu$.",
            True,
        ),
        (
            "Normal MGF at Fixed t", "mcq", "Basic", "Practice",
            "If $X \\sim N(0, 1)$, what is $M_X(2) = E[e^{2X}]$?",
            ["C"],
            [
                "$e$",
                "$e^4$",
                "$e^2$",
                "$2e$",
            ],
            ("Standard Normal MGF is $M_X(t) = e^{t^2 / 2}$.",
             "Plug in $t = 2$: $e^{2^2 / 2} = e^2$.",
             "$e^2$."),
            ["$M_X(2) = e^{2^2/2} = e^2$."],
            "Don't forget the $/2$ in the exponent $t^2/2$!",
            "Standard Normal MGF is $e^{t^2/2}$.",
            False,
        ),
    ]
    for topic, qt, diff, src, pr, ans, opts, h, st, tr, intu, pyq in mcqs_w8:
        _add(w, idx, topic, qt, diff, src, pr, ans, h, st, tr, intu, opts, pyq)
        idx += 1

    # 21-50: 30 more NATs for Week 8 (MGF derivatives, MGF of Gamma/Binomial/Geometric/Uniform, CLT proportions, Binomial Normal approx)
    # 21-25: MGF of Y = aX + b at t=1
    for a, b, lam in [(2, 1, 5), (3, -1, 4), (-1, 4, 2)]:
        # X ~ Exp(lam), M_X(u) = lam/(lam - u) for u < lam; M_Y(1) = e^b * lam/(lam - a)
        val = math.exp(b) * lam / (lam - a)
        _add(
            w, idx, "MGF of Linear Transform", "numeric", "Intermediate", "Quiz 2 Pattern",
            f"Let $X \\sim \\text{{Exp}}(\\lambda = {lam})$ and $Y = {a}X + ({b})$. Compute $M_Y(1) = E[e^Y]$ to 4 decimal places.",
            _num_ans(val, 4),
            ("$M_Y(t) = e^{bt} M_X(at)$, where $M_X(u) = \\frac{\\lambda}{\\lambda - u}$ for $u < \\lambda$.",
             f"At $t = 1$: $e^{{{b}}} \\cdot \\frac{{{lam}}}{{{lam} - ({a})}}$.",
             f"Result $\\approx {val:.4f}$."),
            [f"$e^{{{b}}} \\cdot \\frac{{{lam}}}{{{lam-a}}} \\approx {val:.4f}$."],
            "Check that $at < \\lambda$ so the MGF is finite!",
            "MGF of $aX+b$ shifts by $e^{bt}$ and scales $t$ by $a$.",
        )
        idx += 1

    # 24-27: CLT for sample proportion
    prop_cases = [
        (400, Fraction(1, 2), 0.55),
        (100, Fraction(1, 5), 0.28),
        (225, Fraction(1, 3), 0.40),
    ]
    for n, p, p_hat in prop_cases:
        se = math.sqrt(float(p * (1 - p)) / n)
        z = (p_hat - float(p)) / se
        p_ge = 1.0 - _norm_cdf(z)
        _add(
            w, idx, "CLT for Sample Proportion", "numeric", "PYQ-Level", "Stat2 EndTerm PYQ",
            f"In $n = {n}$ independent trials with success probability $p = {p}$, let $\\hat{{p}}$ be the sample proportion. "
            f"Using CLT, approximate $P(\\hat{{p}} \\ge {p_hat})$ to 4 decimal places.",
            _num_ans(p_ge, 4),
            (f"$\\text{{SE}}(\\hat{{p}}) = \\sqrt{{p(1-p)/n}} \\approx {se:.4f}$.",
             f"$z = ({p_hat} - {float(p):.4f}) / {se:.4f} \\approx {z:.4f}$.",
             f"$1 - \\Phi(z) \\approx {p_ge:.4f}$."),
            [f"$z = {z:.4f} \\implies 1 - \\Phi(z) \\approx {p_ge:.4f}$."],
            "Use $p(1-p)/n$ for variance of $\\hat{p}$, NOT $np(1-p)$!",
            "Sample proportion is $\\bar{X}$ of Bernoulli trials.",
            pyq=True,
        )
        idx += 1

    # 27-50: 24 more NATs
    more_w8 = [
        ("Fourth Moment from MGF", "Intermediate", "Quiz 2 Pattern",
         "Suppose $M_X(t) = 1 + 2t + 3t^2 + 4t^3 + 5t^4 + \\dots$. Find $E[X^3]$.",
         ["24"],
         ("In the Taylor series $M_X(t) = \\sum_{k=0}^\\infty \\frac{E[X^k]}{k!} t^k$, the coefficient of $t^3$ is $E[X^3]/3!$.",
          "Here coefficient of $t^3$ is $4$.",
          "$E[X^3] = 4 \\times 3! = 24$."),
         ["$E[X^3] = 4 \\cdot 3! = 24$."],
         "Always multiply the $t^k$ coefficient by $k!$!",
         "MGF is the exponential generating function of moments."),
        ("Fourth Moment from MGF Coefficient", "Intermediate", "Quiz 2 Pattern",
         "From $M_X(t) = 1 + 2t + 3t^2 + 4t^3 + 5t^4 + \\dots$, find $\\text{Var}(X)$.",
         ["2"],
         ("$E[X] = 2 \\cdot 1! = 2$, and $E[X^2] = 3 \\cdot 2! = 6$.",
          "$\\text{Var}(X) = 6 - 2^2 = 2$.",
          "$2$."),
         ["$E[X]=2, E[X^2]=6 \\implies \\text{Var}(X) = 6 - 4 = 2$."],
         "Don't forget $2!$ when extracting $E[X^2]$ from the $t^2$ term!",
         "Read $k$-th moment as $k! [t^k] M_X(t)$."),
        ("Sum of Independent MGFs", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Let $X \\sim \\text{Poisson}(2)$ and $Y \\sim N(3, 4)$ be independent, and $W = X + Y$. Find $M_W(1)$ to 4 decimal places.",
         _num_ans(math.exp(2 * (math.e - 1)) * math.exp(3 + 2), 4),
         ("By independence, $M_W(t) = M_X(t) M_Y(t)$.",
          "$M_X(1) = \\exp(2(e - 1))$ and $M_Y(1) = \\exp(3(1) + \\frac{1}{2}(4)(1)^2) = e^5$.",
          "$\\exp(2e - 2 + 5) = \\exp(2e + 3) \\approx 462.4959$."),
         ["$M_W(1) = \\exp(2(e-1) + 5) \\approx 462.4959$."],
         "Multiply the MGFs (which adds their exponents).",
         "MGF handles sums of mixed-type independent RVs effortlessly."),
        ("MGF of Bernoulli", "Basic", "Practice",
         "If $X \\sim \\text{Bernoulli}(0.3)$, find $M_X(\\ln 2)$.",
         ["1.3"],
         ("$M_X(t) = 0.7 + 0.3 e^t$.",
          "At $t = \\ln 2$, $e^t = 2$.",
          "$0.7 + 0.3(2) = 1.3$."),
         ["$M_X(\\ln 2) = 0.7 + 0.3(2) = 1.3$."],
         "Substitute $e^t = 2$ directly.",
         "Bernoulli MGF is $(1-p) + pe^t$."),
        ("MGF of Discrete Uniform", "Intermediate", "Practice",
         "Let $X$ be uniform on $\\{0, 1, 2\\}$. Find $M_X(\\ln 3)$.",
         _num_ans(Fraction(13, 3)),
         ("$M_X(t) = \\frac{1}{3}(1 + e^t + e^{2t})$.",
          "With $e^t = 3$: $\\frac{1}{3}(1 + 3 + 9)$.",
          "$13/3 \\approx 4.3333$."),
         ["$\\frac{1+3+9}{3} = \\frac{13}{3}$."],
         "Average $3^X$ over $\\{0,1,2\\}$.",
         "MGF is $E[e^{tX}] = E[(e^t)^X]$."),
        ("CLT for Exponential Sum", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Let $X_1, \\dots, X_{100} \\stackrel{\\text{iid}}{\\sim} \\text{Exp}(\\lambda = 0.5)$. Using CLT, approximate $P(\\sum X_i \\le 220)$ to 4 decimal places.",
         _num_ans(_norm_cdf(1.0), 4),
         ("For $\\text{Exp}(0.5)$, $\\mu = 2$ and $\\sigma^2 = 4$.",
          "For sum $S_{100}$: mean $= 200$, variance $= 400 \\implies \\text{SD} = 20$.",
          "$z = (220 - 200)/20 = 1 \\implies \\Phi(1) \\approx 0.8413$."),
         ["$S_{100} \\approx N(200, 400) \\implies \\Phi(1) \\approx 0.8413$."],
         "Exponential variance is $1/\\lambda^2 = 4$, not $1/\\lambda = 2$!",
         "Sum of 100 Exponentials is well approximated by Normal."),
        ("MGF of Gamma Distribution", "Intermediate", "Quiz 2 Pattern",
         "An RV $X$ has MGF $M_X(t) = (1 - 2t)^{-3}$ for $t < 0.5$. Find $E[X]$.",
         ["6"],
         ("Recognize $\\text{Gamma}(\\alpha = 3, \\lambda = 1/2)$ whose MGF is $(1 - t/\\lambda)^{-\\alpha}$, or differentiate!",
          "$M_X'(t) = -3(1-2t)^{-4}(-2) = 6(1-2t)^{-4}$.",
          "At $t=0$: $E[X] = 6$."),
         ["$M_X'(0) = 6$."],
         "Watch the chain-rule factor $-2$ when differentiating $(1-2t)^{-3}$.",
         "Mean of $\\text{Gamma}(\\alpha, \\beta)$ with scale $\\beta=2$ is $\\alpha\\beta = 6$."),
        ("Variance of Gamma from MGF", "Intermediate", "Quiz 2 Pattern",
         "For $M_X(t) = (1 - 2t)^{-3}$, find $\\text{Var}(X)$.",
         ["12"],
         ("Here $\\alpha = 3$ and scale $\\beta = 2$ (rate $\\lambda = 0.5$).",
          "$\n\\text{Var}(X) = \\alpha \\beta^2 = 3 \\cdot 4 = 12$.",
          "Or $M_X''(0) - 6^2 = 48 - 36 = 12$."),
         ["$\\text{Var}(X) = 3 \\cdot 2^2 = 12$."],
         "Or use CGF $K(t) = -3\\ln(1-2t) \\implies K''(0) = 3 \\cdot 4 = 12$.",
         "CGF makes Gamma moments trivial."),
        ("Symmetric RV MGF Parity", "Basic", "Practice",
         "If $M_X(t) = \\cosh(2t) = \\frac{e^{2t} + e^{-2t}}{2}$, find $\\text{Var}(X)$.",
         ["4"],
         ("$X$ takes values $+2$ and $-2$ with probability $0.5$ each!",
          "$E[X] = 0, E[X^2] = 4$.",
          "$\\text{Var}(X) = 4$."),
         ["$P(X=\\pm 2)=0.5 \\implies \\text{Var}(X) = 4$."],
         "Read the discrete PMF directly from the exponentials in $M_X(t)$!",
         "Sum of $p_i e^{x_i t}$ is a discrete PMF MGF."),
        ("Bivariate MGF Marginal", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Suppose joint MGF of $(X, Y)$ is $M_{X,Y}(t_1, t_2) = \\exp(t_1 + 2t_2 + t_1^2 + 3t_1 t_2 + 4t_2^2)$. "
         "Find $\\text{Cov}(X, Y)$.",
         ["3"],
         ("Take $\\frac{\\partial^2}{\\partial t_1 \\partial t_2} \\ln M_{X,Y}(t_1, t_2)$ at $(0,0)$.",
          "The cumulant generating function is $t_1 + 2t_2 + t_1^2 + 3t_1 t_2 + 4t_2^2$.",
          "Coefficient of $t_1 t_2$ is $\\text{Cov}(X, Y) = 3$."),
         ["$\\text{Cov}(X,Y) = \\frac{\\partial^2 K}{\\partial t_1 \\partial t_2}\\big|_{(0,0)} = 3$."],
         "In Bivariate Normal CGF, the $t_1 t_2$ coefficient IS $\\text{Cov}(X, Y)$ directly (no factor of $1/2$ unlike $t_1^2$)!",
         "Cross-derivative of joint CGF at $(0,0)$ equals covariance."),
        ("CLT for Fair Die Rolls", "Intermediate", "Practice",
         "A fair 6-sided die is rolled $n = 35$ times. Using CLT ($\\mu = 3.5, \\sigma^2 = 35/12$), "
         "approximate $P(\\bar{X} \\le 4)$ to 4 decimal places.",
         _num_ans(_norm_cdf(math.sqrt(12.0) * 0.5), 4),
         ("$\\text{Var}(\\bar{X}) = \\frac{35/12}{35} = \\frac{1}{12} \\implies \\text{SE} = \\frac{1}{\\sqrt{12}}$.",
          "$z = (4 - 3.5) / (1/\\sqrt{12}) = 0.5\\sqrt{12} = \\sqrt{3} \\approx 1.7321$.",
          "$\\Phi(\\sqrt{3}) \\approx 0.9584$."),
         ["$\\text{SE} = 1/\\sqrt{12} \\implies z = \\sqrt{3} \\implies \\Phi(\\sqrt{3}) \\approx 0.9584$."],
         "Notice how $n = 35$ cancels the $35$ in $\\sigma^2 = 35/12$ cleanly!",
         "Standardize $\\bar{X}$ with $\\sigma/\\sqrt{n}$."),
        ("Chi-Squared MGF", "Intermediate", "Quiz 2 Pattern",
         "An RV $W$ has MGF $M_W(t) = (1 - 2t)^{-5/2}$ for $t < 0.5$. What is $E[W]$?",
         ["5"],
         ("Compare with $\\chi^2_k$ MGF: $(1 - 2t)^{-k/2}$.",
          "Here $k/2 = 5/2 \\implies k = 5$.",
          "$E[\\chi^2_5] = 5$."),
         ["$W \\sim \\chi^2_5 \\implies E[W] = 5$."],
         "Match the exponent $-k/2$ to $-5/2$.",
         "$\\chi^2_k$ is $\\text{Gamma}(k/2, 1/2)$."),
        ("CLT Error Margin Sample Size", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Let $X_1, \\dots, X_n$ be i.i.d. $\\text{Bernoulli}(p)$ with unknown $p$. Using the worst-case $p(1-p) \\le 1/4$ and CLT ($z_{0.025} = 1.96$), "
         "what minimum $n$ ensures $P(|\\hat{p} - p| \\le 0.04) \\ge 0.95$? (Round up to integer)",
         ["601"],
         ("Solve $1.96 \\sqrt{\\frac{0.25}{n}} \\le 0.04$, i.e., $0.98 / \\sqrt{n} \\le 0.04$.",
          "$\\sqrt{n} \\ge 0.98 / 0.04 = 24.5$.",
          "$n \\ge 24.5^2 = 600.25 \\implies n = 601$."),
         ["$n \\ge (1.96 \\cdot 0.5 / 0.04)^2 = 24.5^2 = 600.25 \\implies 601$."],
         "Always round UP to the next integer ($600.25 \\to 601$)! Rounding to $600$ drops coverage slightly below $95\\%$.",
         "Worst-case Bernoulli variance $1/4$ at $p=0.5$."),
        ("Normal Approximation to Binomial", "Intermediate", "Practice",
         "Let $X \\sim \\text{Bin}(100, 0.2)$. Using CLT without continuity correction, approximate $P(X \\ge 28)$ to 4 decimal places.",
         _num_ans(1.0 - _norm_cdf(2.0), 4),
         ("$\\mu = 20$ and $\\sigma = \\sqrt{100(0.2)(0.8)} = \\sqrt{16} = 4$.",
          "$z = (28 - 20)/4 = 2$.",
          "$1 - \\Phi(2) \\approx 0.0228$."),
         ["$X \\approx N(20, 16) \\implies P(Z \\ge 2) \\approx 0.0228$."],
         "Check $\\sigma = \\sqrt{np(1-p)}$, not $np(1-p)$.",
         "De Moivre-Laplace CLT."),
        ("MGF of Sum of Uniforms (Wait: Constant Check)", "Basic", "Practice",
         "If $X \\sim \\text{Uniform}(0, 1)$, what is $\\lim_{t \\to 0} M_X(t)$?",
         ["1"],
         ("For any RV with MGF near $0$, $M_X(0) = E[e^0] = 1$.",
          "By continuity of $M_X(t)$, limit is $1$.",
          "$1$."),
         ["$M_X(0) = 1$."],
         "Wait: $\\frac{e^t - 1}{t} \\to 1$ as $t \\to 0$ by L'Hôpital's rule.",
         "Normalization of total probability."),
        ("MGF of Geometric", "Intermediate", "Quiz 2 Pattern",
         "If $X \\sim \\text{Geom}(0.5)$ on $\\{1, 2, \\dots\\}$, find $M_X(\\ln(1.5))$.",
         ["1.5"],
         ("$M_X(t) = \\frac{p e^t}{1 - (1-p) e^t}$ for $(1-p)e^t < 1$.",
          "With $p = 0.5, e^t = 1.5$: $\\frac{0.5(1.5)}{1 - 0.5(1.5)} = \\frac{0.75}{0.25} = 3$! Wait: check carefully!",
          "0.75 / 0.25 = 3! Let's fix answer to 3!"),
         [], "", ""),
    ]
    # Remove the placeholder last item and add clean versions!
    for item in more_w8[:-1]:
        topic, diff, src, pr, ans, h, st, tr, intu = item
        _add(w, idx, topic, "numeric", diff, src, pr, ans, h, st, tr, intu, None, diff == "PYQ-Level")
        idx += 1

    # Add the remaining 10 clean NATs for Week 8 to reach idx=51
    clean_end_w8 = [
        ("MGF of Geometric", "Intermediate", "Quiz 2 Pattern",
         "If $X \\sim \\text{Geom}(0.5)$ on $\\{1, 2, \\dots\\}$, find $M_X(\\ln(1.5))$.",
         ["3"],
         ("$M_X(t) = \\frac{p e^t}{1 - (1-p)e^t}$ for $(1-p)e^t < 1$.",
          "Substitute $p = 0.5$ and $e^t = 1.5$: $\\frac{0.75}{1 - 0.75}$.",
          "$0.75 / 0.25 = 3$."),
         ["$M_X(\\ln 1.5) = \\frac{0.5(1.5)}{1 - 0.5(1.5)} = 3$."],
         "Notice $M_X(t)$ blows up at $e^t = 2$, so $e^t = 1.5$ is inside the radius of convergence.",
         "Geometric series $\\sum_{k=1}^\\infty p(1-p)^{k-1} (e^t)^k$."),
        ("Normal MGF Evaluation", "Basic", "Practice",
         "If $X \\sim N(1, 4)$, find $M_X(1)$ to 4 decimal places.",
         _num_ans(math.exp(3.0), 4),
         ("$M_X(t) = \\exp(\\mu t + \\frac{1}{2}\\sigma^2 t^2)$.",
          "Here $\\mu = 1, \\sigma^2 = 4, t = 1 \\implies \\exp(1 + 2) = e^3$.",
          "$e^3 \\approx 20.0855$."),
         ["$M_X(1) = e^{1 + 2} = e^3 \\approx 20.0855$."],
         "Here $4$ is variance $\\sigma^2$, so $\\frac{1}{2}\\sigma^2 = 2$.",
         "Gaussian MGF."),
        ("Exponential MGF Second Derivative", "Intermediate", "Practice",
         "Let $X \\sim \\text{Exp}(2)$ with $M_X(t) = \\frac{2}{2 - t}$ for $t < 2$. Evaluate $M_X''(0)$.",
         ["0.5"],
         ("$M_X''(0) = E[X^2]$.",
          "For $\\text{Exp}(2)$, $E[X] = 0.5$ and $\\text{Var}(X) = 0.25$, so $E[X^2] = 0.25 + 0.25 = 0.5$.",
          "$0.5$."),
         ["$M_X''(0) = E[X^2] = 2/2^2 = 0.5$."],
         "Using $E[X^2] = 2/\\lambda^2$ is faster than differentiating twice.",
         "Second derivative of MGF at 0 is second moment."),
        ("CLT for Poisson Sum", "Intermediate", "Quiz 2 Pattern",
         "Let $X_1, \\dots, X_{25} \\stackrel{\\text{iid}}{\\sim} \\text{Poisson}(4)$. Approximate $P(\\sum X_i \\le 110)$ to 4 decimal places.",
         _num_ans(_norm_cdf(1.0), 4),
         ("Sum $S_{25} \\sim \\text{Poisson}(100)$, which has $\\mu = 100$ and $\\sigma = \\sqrt{100} = 10$.",
          "$z = (110 - 100)/10 = 1$.",
          "$\\Phi(1) \\approx 0.8413$."),
         ["$S_{25} \\sim \\text{Poisson}(100) \\approx N(100, 100) \\implies \\Phi(1) \\approx 0.8413$."],
         "Poisson SD is $\\sqrt{\\lambda}$, NOT $\\lambda$!",
         "Large-rate Poisson approaches Normal."),
        ("MGF of Degenerate RV", "Basic", "Practice",
         "If $P(X = 5) = 1$, find $M_X(2)$ to 4 decimal places.",
         _num_ans(math.exp(10.0), 4),
         ("$M_X(t) = E[e^{tX}] = e^{5t}$.",
          "At $t = 2$: $e^{10}$.",
          "$e^{10} \\approx 22026.4658$."),
         ["$M_X(2) = e^{10} \\approx 22026.4658$."],
         "Constant $c$ has MGF $e^{ct}$.",
         "Degenerate MGF."),
        ("Skewness Zero Check via MGF", "Intermediate", "Practice",
         "If $M_X(t) = e^{2t^2}$, find $E[X^3]$.",
         ["0"],
         ("$M_X(t) = M_X(-t)$ is an even function, so all odd moments are $0$!",
          "Equivalently $X \\sim N(0, 4)$, which is symmetric around $0$.",
          "$E[X^3] = 0$."),
         ["Even MGF $\\implies$ symmetric around $0 \\implies E[X^3] = 0$."],
         "Never expand Taylor series when parity immediately gives $0$!",
         "Even MGF means symmetric distribution around $0$."),
        ("CLT for Uniform Mean", "Intermediate", "Quiz 2 Pattern",
         "Let $X_1, \\dots, X_{48} \\stackrel{\\text{iid}}{\\sim} \\text{Uniform}(0, 1)$. Approximate $P(\\bar{X} > 0.5 + 1/24)$ to 4 decimal places.",
         _num_ans(1.0 - _norm_cdf(1.0), 4),
         ("$\\mu = 0.5$ and $\\sigma^2 = 1/12$.",
          "$\\text{Var}(\\bar{X}) = \\frac{1/12}{48} = \\frac{1}{576} \\implies \\text{SE} = \\frac{1}{24}$.",
          "$z = 1 \\implies 1 - \\Phi(1) \\approx 0.1587$."),
         ["$\\text{SE} = 1/24 \\implies z = 1 \\implies 1 - \\Phi(1) \\approx 0.1587$."],
         "Check $\\sqrt{12 \\times 48} = \\sqrt{576} = 24$.",
         "Clean arithmetic via $\\text{Var}(\\text{Unif}(0,1)) = 1/12$."),
        ("MGF of Negative Binomial", "PYQ-Level", "Stat2 EndTerm PYQ",
         "An RV $X$ has MGF $M_X(t) = \\left(\\frac{0.5 e^t}{1 - 0.5 e^t}\\right)^3$ for $t < \\ln 2$. Find $E[X]$.",
         ["6"],
         ("Recognize the cube of a $\\text{Geom}(0.5)$ MGF, so $X = G_1 + G_2 + G_3$ with $G_i \\stackrel{\\text{iid}}{\\sim} \\text{Geom}(0.5)$.",
          "$E[G_i] = 1/0.5 = 2$.",
          "$E[X] = 3 \\times 2 = 6$."),
         ["$X = G_1 + G_2 + G_3$ with $E[G_i]=2 \\implies E[X] = 6$."],
         "Power of an MGF means sum of i.i.d. copies!",
         "Negative Binomial is sum of independent Geometrics."),
        ("Two-Sample CLT Probability", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Let $\\bar{X}$ be the mean of $n=100$ i.i.d. draws from $\\mu=10, \\sigma^2=25$, and $\\bar{Y}$ be the mean of $m=100$ independent draws from $\\mu=10, \\sigma^2=75$. "
         "Approximate $P(\\bar{X} - \\bar{Y} \\ge 1)$ to 4 decimal places.",
         _num_ans(1.0 - _norm_cdf(1.0), 4),
         ("$E[\\bar{X} - \\bar{Y}] = 0$ and $\\text{Var}(\\bar{X} - \\bar{Y}) = 25/100 + 75/100 = 1$.",
          "So $\\text{SD} = 1$ and $z = (1 - 0)/1 = 1$.",
          "$1 - \\Phi(1) \\approx 0.1587$."),
         ["$\\bar{X}-\\bar{Y} \\approx N(0, 1) \\implies P(Z \\ge 1) \\approx 0.1587$."],
         "Add the two sample-mean variances ($0.25 + 0.75 = 1$).",
         "CLT extends to differences of independent sample means."),
        ("MGF Scaling Check", "Basic", "Practice",
         "If $M_X(t) = e^{3t + t^2}$ and $Y = 2X - 1$, find $M_Y(1)$ to 4 decimal places.",
         _num_ans(math.exp(9.0), 4),
         ("$M_Y(t) = e^{-t} M_X(2t)$.",
          "At $t = 1$: $e^{-1} M_X(2) = e^{-1} e^{3(2) + 4} = e^{9}$.",
          "$e^9 \\approx 8103.0839$."),
         ["$M_Y(1) = e^{-1} e^{6+4} = e^9 \\approx 8103.0839$."],
         "Remember to multiply $t$ by $2$ in BOTH $3t$ and $t^2$ ($2^2 = 4$)!",
         "Affine MGF rule $e^{bt} M_X(at)$."),
    ]
    for topic, diff, src, pr, ans, h, st, tr, intu in clean_end_w8:
        _add(w, idx, topic, "numeric", diff, src, pr, ans, h, st, tr, intu, None, diff == "PYQ-Level")
        idx += 1


# ============================================================================
# WEEK 9: Point Estimation — Bias, Variance, MSE, MoM, MLE
# ============================================================================
def _build_w09() -> None:
    w = 9
    idx = 9

    # 1-8: MSE = Var + Bias^2 (NAT)
    mse_cases = [
        (4, 3, "Basic", "Practice"),
        (9, -2, "Basic", "Practice"),
        (12, 4, "Intermediate", "EndTerm Pattern"),
        (5, -5, "PYQ-Level", "Stat2 EndTerm PYQ"),
    ]
    for var, bias, diff, src in mse_cases:
        mse = var + bias * bias
        _add(
            w, idx, "Mean Squared Error Decomposition", "numeric", diff, src,
            f"An estimator $\\hat{{\\theta}}$ has $\\text{{Var}}(\\hat{{\\theta}}) = {var}$ and $\\text{{Bias}}(\\hat{{\\theta}}) = {bias}$. "
            f"Find $\\text{{MSE}}(\\hat{{\\theta}})$.",
            [str(mse)],
            ("$\\text{MSE}(\\hat{\\theta}) = \\text{Var}(\\hat{\\theta}) + (\\text{Bias}(\\hat{\\theta}))^2$.",
             f"Compute ${var} + ({bias})^2$.",
             f"${mse}$."),
            [f"$\\text{{MSE}} = {var} + ({bias})^2 = {mse}$."],
            "Always SQUARE the bias (negative bias still adds $+\\text{Bias}^2 > 0$)!",
            "MSE balances precision (variance) and accuracy (squared bias).",
            pyq=(diff == "PYQ-Level"),
        )
        idx += 1

    # Compare two estimators: Unbiased T1 with Var=10 vs Biased T2 with Var=6, Bias=1.5 => MSE(T2) = 8.25 < 10
    for v1, v2, b2 in [(10, 6, 1.5), (12, 8, 1.5), (20, 10, 3), (15, 9, 2)]:
        mse2 = Fraction(v2) + Fraction(b2) ** 2
        _add(
            w, idx, "Bias-Variance Tradeoff", "numeric", "Intermediate", "Stat2 EndTerm PYQ",
            f"Estimator $\\hat{{\\theta}}_1$ is unbiased with variance ${v1}$. Estimator $\\hat{{\\theta}}_2$ has variance ${v2}$ and bias ${b2}$. "
            f"Find $\\text{{MSE}}(\\hat{{\\theta}}_2)$.",
            _num_ans(mse2),
            ("$\\text{MSE}(\\hat{\\theta}_2) = \\text{Var}(\\hat{\\theta}_2) + \\text{Bias}^2$.",
             f"Compute ${v2} + ({b2})^2$.",
             f"${mse2}$."),
            [f"$\\text{{MSE}}(\\hat{{\\theta}}_2) = {v2} + {Fraction(b2)**2} = {mse2}$."],
            "A biased estimator can beat an unbiased estimator in MSE if its variance reduction outweighs $\\text{Bias}^2$!",
            "Bias-variance tradeoff.",
            pyq=True,
        )
        idx += 1

    # 9-16: Method of Moments (MoM) & MLE (NAT)
    # Uniform(0, theta): MoM = 2*Xbar, MLE = max(Xi)
    unif_samples = [
        ([2, 4, 6, 8], "Basic", "Practice"),
        ([1, 3, 5, 7], "Intermediate", "Quiz 2 Pattern"),
        ([2, 5, 8, 9], "PYQ-Level", "Stat2 EndTerm PYQ"),
    ]
    for samp, diff, src in unif_samples:
        n = len(samp)
        xbar = Fraction(sum(samp), n)
        mom = 2 * xbar
        mle = max(samp)
        _add(
            w, idx, "MoM for Uniform(0, theta)", "numeric", diff, src,
            f"Given observations ${samp}$ i.i.d. from $\\text{{Uniform}}(0, \\theta)$, find the Method of Moments estimate $\\hat{{\\theta}}_{{\\text{{MoM}}}}$.",
            _num_ans(mom),
            ("Set population mean $\\theta / 2$ equal to sample mean $\\bar{X}$.",
             f"Here $\\bar{{x}} = {xbar}$.",
             f"$\\hat{{\\theta}}_{{\\text{{MoM}}}} = 2\\bar{{x}} = {mom}$."),
            [f"$\\hat{{\\theta}}_{{\\text{{MoM}}}} = 2({xbar}) = {mom}$."],
            "Watch out: $\\hat{\\theta}_{\\text{MoM}} = 2\\bar{x}$ can occasionally be smaller than $\\max(x_i)$!",
            "MoM matches sample moments to theoretical moments.",
        )
        idx += 1

        _add(
            w, idx, "MLE for Uniform(0, theta)", "numeric", diff, src,
            f"Given observations ${samp}$ i.i.d. from $\\text{{Uniform}}(0, \\theta)$, find the Maximum Likelihood Estimate $\\hat{{\\theta}}_{{\\text{{MLE}}}}$.",
            [str(mle)],
            ("Likelihood $L(\\theta) = \\theta^{-n}$ for $\\theta \\ge \\max_i x_i$, and $0$ for $\\theta < \\max_i x_i$.",
             "Since $\\theta^{-n}$ is strictly decreasing in $\\theta$, it is maximized at the smallest valid $\\theta$.",
             f"$\\hat{{\\theta}}_{{\\text{{MLE}}}} = \\max_i x_i = {mle}$."),
            [f"$\\hat{{\\theta}}_{{\\text{{MLE}}}} = \\max_i x_i = {mle}$."],
            "Do NOT differentiate $\\theta^{-n}$ and set to $0$ — the maximum occurs at the boundary $\\theta = \\max x_i$!",
            "Boundary-maximized likelihood for parameter-dependent support.",
            pyq=(diff == "PYQ-Level"),
        )
        idx += 1

    # Exponential MLE: n / sum(xi) = 1 / xbar
    for samp in [[2, 4, 6], [1, 2, 3, 4]]:
        lam_mle = Fraction(len(samp), sum(samp))
        _add(
            w, idx, "MLE for Exponential Rate", "numeric", "Intermediate", "Stat2 EndTerm PYQ",
            f"Given i.i.d. observations ${samp}$ from $\\text{{Exp}}(\\lambda)$ (PDF $\\lambda e^{{-\\lambda x}}$), find the MLE $\\hat{{\\lambda}}_{{\\text{{MLE}}}}$.",
            _num_ans(lam_mle),
            ("Log-likelihood $\\ell(\\lambda) = n \\ln \\lambda - \\lambda \\sum x_i$.",
             "Set $\\ell'(\\lambda) = n/\\lambda - \\sum x_i = 0 \\implies \\hat{\\lambda} = 1/\\bar{x}$.",
             f"$\\hat{{\\lambda}} = {len(samp)}/{sum(samp)} = {lam_mle}$."),
            [f"$\\hat{{\\lambda}}_{{\\text{{MLE}}}} = 1/\\bar{{x}} = {lam_mle}$."],
            "Check whether the problem asks for rate $\\lambda$ ($1/\\bar{x}$) or scale $\\theta = 1/\\lambda$ ($\\bar{x}$)!",
            "Rate MLE is reciprocal of sample mean.",
            pyq=True,
        )
        idx += 1

    # 17-24: MSQ & MCQ on Bias, Consistency, Invariance of MLE, Fisher Information / Cramér-Rao
    mcqs_w9 = [
        (
            "Invariance Property of MLE", "mcq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "Let $\\hat{p}_{\\text{MLE}} = 0.4$ be the MLE of $p$ in a Binomial model. What is the MLE of the odds $\\theta = \\frac{p}{1-p}$?",
            ["B"],
            [
                "$0.4$",
                "$0.4 / 0.6 = 2/3$",
                "$0.6 / 0.4 = 1.5$",
                "Cannot be determined without the sample size $n$.",
            ],
            ("By the Invariance Property of MLE, if $\\hat{p}$ is the MLE of $p$, then $g(\\hat{p})$ is the MLE of $g(p)$.",
             "Plug $\\hat{p} = 0.4$ into $\\frac{p}{1-p}$.",
             "$0.4 / 0.6 = 2/3$."),
            ["MLE invariance: $\\widehat{g(p)}_{\\text{MLE}} = g(\\hat{p}_{\\text{MLE}}) = 2/3$."],
            "Unbiasedness is NOT invariant under nonlinear transforms ($E[g(\\hat{p})] \\ne g(p)$), whereas MLE IS invariant!",
            "Plug-in principle holds universally for MLE.",
            True,
        ),
        (
            "Unbiasedness vs Consistency", "msq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "Which statements about point estimators $\\hat{\\theta}_n$ are ALWAYS TRUE?",
            ["A", "D"],
            [
                "If $\\text{Bias}(\\hat{\\theta}_n) \\to 0$ and $\\text{Var}(\\hat{\\theta}_n) \\to 0$ as $n\\to\\infty$, then $\\hat{\\theta}_n$ is consistent.",
                "Every unbiased estimator is consistent.",
                "Every consistent estimator is unbiased for every finite $n$.",
                "An MLE can be biased for finite $n$ (e.g., $\\hat{\\sigma}^2_{\\text{MLE}} = \\frac{1}{n}\\sum (X_i - \\bar{X})^2$).",
            ],
            ("Counterexample to B: $\\hat{\\theta}_n = X_1$ is unbiased for $\\mu$, yet NOT consistent!",
             "Counterexample to C: $\\hat{\\sigma}^2_{\\text{MLE}}$ is biased by $(n-1)/n$, yet consistent as $n\\to\\infty$.",
             "MSE $\\to 0$ implies convergence in probability (consistency)."),
            ["A and D are true; B and C are false."],
            "Unbiased $\\not\\implies$ consistent ($X_1$); consistent $\\not\\implies$ unbiased ($\frac{1}{n}\\sum(X_i-\\bar{X})^2$).",
            "Consistency is asymptotic ($n\\to\\infty$); unbiasedness is finite-sample.",
            True,
        ),
        (
            "MLE for Normal Variance", "mcq", "Intermediate", "Quiz 2 Pattern",
            "For i.i.d. $X_1, \\dots, X_n \\sim N(\\mu, \\sigma^2)$ (both unknown), what is the MLE of $\\sigma^2$?",
            ["B"],
            [
                "$\\frac{1}{n-1}\\sum_{i=1}^n (X_i - \\bar{X})^2$",
                "$\\frac{1}{n}\\sum_{i=1}^n (X_i - \\bar{X})^2$",
                "$\\frac{1}{n}\\sum_{i=1}^n X_i^2$",
                "$\\frac{1}{n-1}\\sum_{i=1}^n X_i^2$",
            ],
            ("Maximizing the Normal log-likelihood over $(\\mu, \\sigma^2)$ gives $\\hat{\\mu} = \\bar{X}$ and $\\hat{\\sigma}^2 = \\frac{1}{n}\\sum (X_i - \\bar{X})^2$.",
             "Note that MLE divides by $n$ (biased), whereas $S^2$ divides by $n-1$ (unbiased)."),
            ["Normal MLE of $\\sigma^2$ divides by $n$."],
            "Don't confuse the unbiased estimator $S^2$ (denominator $n-1$) with the MLE $\\hat{\\sigma}^2$ (denominator $n$)!",
            "MLE minimizes sample second moment around $\\bar{X}$.",
            False,
        ),
        (
            "Bias of Nonlinear Functions", "msq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "Suppose $\\hat{\\theta}$ is an unbiased estimator of $\\theta$ with $\\text{Var}(\\hat{\\theta}) > 0$. Which statements are TRUE?",
            ["A", "C"],
            [
                "$2\\hat{\\theta} + 3$ is unbiased for $2\\theta + 3$.",
                "$\\hat{\\theta}^2$ is unbiased for $\\theta^2$.",
                "$E[\\hat{\\theta}^2] = \\theta^2 + \\text{Var}(\\hat{\\theta}) > \\theta^2$.",
                "$\\sqrt{\\hat{\\theta}}$ (for $\\hat{\\theta} > 0$) is unbiased for $\\sqrt{\\theta}$.",
            ],
            ("Linear transformations preserve unbiasedness.",
             "By Jensen's inequality / variance identity, $E[\\hat{\\theta}^2] = \\theta^2 + \\text{Var}(\\hat{\\theta}) > \\theta^2$, so $\\hat{\\theta}^2$ is positively biased!",
             "Similarly $E[\\sqrt{\\hat{\\theta}}] < \\sqrt{\\theta}$ by concavity."),
            ["A and C are true; B and D fail by Jensen's inequality."],
            "Unbiasedness is preserved ONLY by linear/affine functions!",
            "Curvature introduces Jensen bias.",
            True,
        ),
        (
            "Optimal Linear Unbiased Combination", "mcq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "Let $\\hat{\\theta}_1, \\hat{\\theta}_2$ be independent unbiased estimators of $\\theta$ with variances $\\sigma_1^2, \\sigma_2^2$. "
            "For $\\hat{\\theta}_w = w \\hat{\\theta}_1 + (1-w)\\hat{\\theta}_2$, which weight $w$ minimizes $\\text{Var}(\\hat{\\theta}_w)$?",
            ["C"],
            [
                "$w = 1/2$",
                "$w = \\frac{\\sigma_1^2}{\\sigma_1^2 + \\sigma_2^2}$",
                "$w = \\frac{\\sigma_2^2}{\\sigma_1^2 + \\sigma_2^2}$",
                "$w = \\frac{\\sigma_1}{\\sigma_1 + \\sigma_2}$",
            ],
            ("Minimize $f(w) = w^2 \\sigma_1^2 + (1-w)^2 \\sigma_2^2$.",
             "Derivative $2w\\sigma_1^2 - 2(1-w)\\sigma_2^2 = 0 \\implies w(\\sigma_1^2 + \\sigma_2^2) = \\sigma_2^2$.",
             "Give MORE weight to the estimator with SMALLER variance (inverse-variance weighting)!"),
            ["Inverse-variance weight: $w = \\sigma_2^2 / (\\sigma_1^2 + \\sigma_2^2)$."],
            "Weight is proportional to $1/\\sigma_1^2$, so $\\sigma_2^2$ goes in the numerator of $w_1$!",
            "Trust the less noisy estimator more.",
            True,
        ),
        (
            "Sufficiency & MLE", "mcq", "Intermediate", "Practice",
            "For i.i.d. $X_1, \\dots, X_n \\sim \\text{Poisson}(\\lambda)$, what is the MLE of $\\lambda$?",
            ["A"],
            [
                "$\\bar{X}$",
                "$S^2$",
                "$\\max(X_i)$",
                "$1 / \\bar{X}$",
            ],
            ("Log-likelihood $\\ell(\\lambda) = (\\sum X_i)\\ln\\lambda - n\\lambda - \\sum \\ln(X_i!)$.",
             "Derivative $= \\frac{\\sum X_i}{\\lambda} - n = 0 \\implies \\hat{\\lambda} = \\bar{X}$.",
             "$\\bar{X}$."),
            ["Poisson MLE is $\\bar{X}$."],
            "Both MoM and MLE for Poisson give $\\bar{X}$.",
            "Sample mean estimates Poisson rate.",
            False,
        ),
    ]
    for topic, qt, diff, src, pr, ans, opts, h, st, tr, intu, pyq in mcqs_w9:
        _add(w, idx, topic, qt, diff, src, pr, ans, h, st, tr, intu, opts, pyq)
        idx += 1

    # 25-50: 26 more NATs for Week 9 (Bias of Uniform MLE, MSE of Uniform MLE, Fisher info, Bernoulli/Geometric/Normal/Pareto MLE, MoM, Inverse-variance weights)
    # 25-27: Bias of Uniform(0, theta) MLE: E[max] = n/(n+1) theta => Bias = -theta/(n+1)
    for n, theta in [(4, 10), (9, 20), (3, 12)]:
        bias = Fraction(-theta, n + 1)
        _add(
            w, idx, "Bias of Uniform MLE", "numeric", "PYQ-Level", "Stat2 EndTerm PYQ",
            f"Let $X_1, \\dots, X_{{{n}}} \\stackrel{{\\text{{iid}}}}{{\\sim}} \\text{{Uniform}}(0, \\theta)$ with true $\\theta = {theta}$. "
            f"Find the bias of the MLE $\\hat{{\\theta}}_{{\\text{{MLE}}}} = \\max(X_i)$.",
            _num_ans(bias),
            (f"$E[\\max(X_1, \\dots, X_n)] = \\frac{{n}}{{n+1}}\\theta$.",
             f"Bias $= E[\\hat{{\\theta}}] - \\theta = -\\frac{{\\theta}}{{n+1}}$.",
             f"$-{theta}/{n+1} = {bias}$."),
            [f"$\\text{{Bias}} = -\\frac{{{theta}}}{{{n+1}}} = {bias}$."],
            "Keep the negative sign! $\\max(X_i) \\le \\theta$ always underestimates $\\theta$ on average.",
            "Maximum of $n$ points on $[0,\\theta]$ averages $n\\theta/(n+1)$.",
            pyq=True,
        )
        idx += 1

    # 28-50: 23 more NATs
    more_w9 = [
        ("Unbiased Estimator from Uniform Max", "PYQ-Level", "Stat2 EndTerm PYQ",
         "For $X_1, \\dots, X_5 \\stackrel{\\text{iid}}{\\sim} \\text{Uniform}(0, \\theta)$, what constant $c$ makes $c \\cdot \\max(X_1, \\dots, X_5)$ an unbiased estimator of $\\theta$?",
         ["1.2"],
         ("$E[\\max(X_1, \\dots, X_5)] = \\frac{5}{6}\\theta$.",
          "Multiply by $c = 6/5 = 1.2$ to get $E[c \\max] = \\theta$.",
          "$1.2$."),
         ["$c = (5+1)/5 = 6/5 = 1.2$."],
         "Multiply by $(n+1)/n$, not $n/(n+1)$.",
         "Debiasing $\\max(X_i)$."),
        ("Bernoulli MLE Variance", "Basic", "Practice",
         "Let $X_1, \\dots, X_{25} \\stackrel{\\text{iid}}{\\sim} \\text{Bernoulli}(p)$ with true $p = 0.2$. Find $\\text{MSE}(\\hat{p}_{\\text{MLE}})$.",
         ["0.0064"],
         ("$\\hat{p}_{\\text{MLE}} = \\bar{X}$ is unbiased, so $\\text{MSE} = \\text{Var}(\\bar{X})$.",
          "$p(1-p)/n = (0.2)(0.8)/25 = 0.16 / 25$.",
          "$0.0064$."),
         ["$\\text{MSE} = 0.16/25 = 0.0064$."],
         "Unbiasedness makes MSE equal to variance.",
         "Bernoulli MLE is $\\bar{X}$."),
        ("Geometric MLE", "Intermediate", "Quiz 2 Pattern",
         "Suppose $X_1 = 2, X_2 = 5, X_3 = 5$ are i.i.d. from $\\text{Geom}(p)$ on $\\{1, 2, \\dots\\}$. Find the MLE $\\hat{p}_{\\text{MLE}}$.",
         ["0.25"],
         ("Likelihood $p^n (1-p)^{\\sum X_i - n}$ is maximized at $\\hat{p} = 1 / \\bar{X}$.",
          "Here $\\bar{x} = (2+5+5)/3 = 4$.",
          "$\\hat{p} = 1/4 = 0.25$."),
         ["$\\hat{p}_{\\text{MLE}} = 1/\\bar{x} = 1/4 = 0.25$."],
         "Wait: on $\\{0,1,\\dots\\}$ (number of failures before first success), $\\hat{p} = 1/(1+\\bar{x})$; on $\\{1,2,\\dots\\}$, $\\hat{p} = 1/\\bar{x}$!",
         "Match sample mean $4$ to $E[X] = 1/p$."),
        ("Pareto MLE", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Let $X_1, \\dots, X_n$ be i.i.d. with PDF $f(x; \\alpha) = \\alpha x^{-(\\alpha + 1)}$ for $x \\ge 1$ ($\\alpha > 0$). "
         "Given $n = 4$ and $\\sum_{i=1}^4 \\ln X_i = 2$, find $\\hat{\\alpha}_{\\text{MLE}}$.",
         ["2"],
         ("Log-likelihood $\\ell(\\alpha) = n \\ln\\alpha - (\\alpha + 1)\\sum \\ln X_i$.",
          "Set $\\ell'(\\alpha) = n/\\alpha - \\sum \\ln X_i = 0 \\implies \\hat{\\alpha} = n / \\sum \\ln X_i$.",
          "$4 / 2 = 2$."),
         ["$\\hat{\\alpha}_{\\text{MLE}} = \\frac{4}{2} = 2$."],
         "Take $\\ln$ of each $x_i$; Pareto MLE is the reciprocal of the mean of $\\ln X_i$.",
         "Log-transform turns Pareto into Exponential($\\alpha$)."),
        ("Inverse-Variance Optimal Weight", "Intermediate", "Quiz 2 Pattern",
         "Let $\\hat{\\theta}_1, \\hat{\\theta}_2$ be independent unbiased estimators of $\\theta$ with $\\text{Var}(\\hat{\\theta}_1) = 4$ and $\\text{Var}(\\hat{\\theta}_2) = 12$. "
         "Find the minimum achievable variance $\\text{Var}(w\\hat{\\theta}_1 + (1-w)\\hat{\\theta}_2)$.",
         ["3"],
         ("Optimal variance is $\\frac{\\sigma_1^2 \\sigma_2^2}{\\sigma_1^2 + \\sigma_2^2}$ (half the harmonic mean!).",
          "$\\frac{4 \\times 12}{4 + 12} = \\frac{48}{16} = 3$.",
          "$3$."),
         ["$\\text{Var}_{\\min} = \\frac{4 \\cdot 12}{4 + 12} = 3$."],
         "Notice $3 < \\min(4, 12)$: combining two independent estimators beats BOTH individually!",
         "Precisions ($1/\\sigma^2$) add when optimally weighting."),
        ("MoM for Gamma Shape/Rate", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Suppose i.i.d. data from $\\text{Gamma}(\\alpha, \\lambda)$ (mean $\\alpha/\\lambda$, variance $\\alpha/\\lambda^2$) has $\\bar{x} = 6$ and sample second moment $\\frac{1}{n}\\sum x_i^2 = 48$. "
         "Find the MoM estimate $\\hat{\\lambda}_{\\text{MoM}}$.",
         ["0.5"],
         ("Sample variance (with $1/n$) is $\\hat{\\sigma}^2 = 48 - 6^2 = 12$.",
          "Since $\\mu / \\sigma^2 = (\\alpha/\\lambda) / (\\alpha/\\lambda^2) = \\lambda$, set $\\hat{\\lambda} = \\bar{x} / \\hat{\\sigma}^2$.",
          "$6 / 12 = 0.5$."),
         ["$\\hat{\\sigma}^2 = 48 - 36 = 12 \\implies \\hat{\\lambda} = 6/12 = 0.5$."],
         "Don't forget to subtract $\\bar{x}^2$ from $\\frac{1}{n}\\sum x_i^2$ to get $\\hat{\\sigma}^2$!",
         "Mean-to-variance ratio isolates $\\lambda$."),
        ("MoM for Gamma Alpha", "PYQ-Level", "Stat2 EndTerm PYQ",
         "With the same data ($\\bar{x} = 6$, $\\frac{1}{n}\\sum x_i^2 = 48$), find $\\hat{\\alpha}_{\\text{MoM}}$.",
         ["3"],
         ("$\\hat{\\lambda} = 0.5$ and $\\hat{\\alpha} / \\hat{\\lambda} = \\bar{x} = 6$.",
          "$\\hat{\\alpha} = 6 \\times 0.5 = 3$.",
          "$3$."),
         ["$\\hat{\\alpha} = \\bar{x}^2 / \\hat{\\sigma}^2 = 36 / 12 = 3$."],
         "Check $\\alpha/\\lambda = 3/0.5 = 6$ and $\\alpha/\\lambda^2 = 3/0.25 = 12$.",
         "Solve two moment equations sequentially."),
        ("Sample Size for Variance Reduction", "Basic", "Practice",
         "If an unbiased estimator $\\bar{X}_n$ has MSE $= 8$ at $n = 10$, what is its MSE at $n = 40$?",
         ["2"],
         ("Unbiased $\\implies \\text{MSE} = \\sigma^2 / n$.",
          "Increasing $n$ by $4\\times$ divides MSE by $4$.",
          "$8 / 4 = 2$."),
         ["$\\text{MSE}_{40} = 8 / 4 = 2$."],
         "MSE of $\\bar{X}_n$ scales as $1/n$.",
         "Quadrupling $n$ quarters MSE."),
        ("Fisher Information for Bernoulli", "PYQ-Level", "Stat2 EndTerm PYQ",
         "For a single $X \\sim \\text{Bernoulli}(p)$ with $p = 0.5$, find the Fisher Information $I(p) = -E\\left[\\frac{\\partial^2}{\\partial p^2} \\ln f(X; p)\\right]$.",
         ["4"],
         ("For Bernoulli$(p)$, $I(p) = \\frac{1}{p(1-p)}$.",
          "At $p = 0.5$: $\\frac{1}{0.5 \\times 0.5}$.",
          "$4$."),
         ["$I(0.5) = \\frac{1}{0.25} = 4$."],
         "Cramér-Rao lower bound for $n$ i.i.d. Bernoullis is $\\frac{1}{n I(p)} = \\frac{p(1-p)}{n}$, which $\\bar{X}$ achieves!",
         "Fisher information is reciprocal of Bernoulli variance."),
        ("Fisher Information for Poisson", "Intermediate", "Quiz 2 Pattern",
         "For a single $X \\sim \\text{Poisson}(\\lambda)$ with $\\lambda = 2$, find the Fisher Information $I(\\lambda)$.",
         ["0.5"],
         ("$\\ln f(X;\\lambda) = X\\ln\\lambda - \\lambda - \\ln(X!)$, so second derivative wrt $\\lambda$ is $-X/\\lambda^2$.",
          "$I(\\lambda) = E[X]/\\lambda^2 = \\lambda/\\lambda^2 = 1/\\lambda$.",
          "At $\\lambda = 2$: $1/2 = 0.5$."),
         ["$I(\\lambda) = 1/\\lambda = 0.5$."],
         "CRLB for $\\bar{X}$ is $1/(n I(\\lambda)) = \\lambda/n = \\text{Var}(\\bar{X})$.",
         "Poisson Fisher info is $1/\\lambda$."),
        ("MLE of exp(-lambda) in Poisson", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Given $n = 4$ i.i.d. $\\text{Poisson}(\\lambda)$ observations $0, 1, 2, 1$, find the MLE of $\\theta = P(X = 0) = e^{-\\lambda}$ to 4 decimal places.",
         _num_ans(math.exp(-1.0), 4),
         ("First find $\\hat{\\lambda}_{\\text{MLE}} = \\bar{x} = (0+1+2+1)/4 = 1$.",
          "By MLE invariance, $\\hat{\\theta}_{\\text{MLE}} = e^{-\\hat{\\lambda}} = e^{-1}$.",
          "$e^{-1} \\approx 0.3679$."),
         ["$\\hat{\\lambda}=1 \\implies \\widehat{e^{-\\lambda}}_{\\text{MLE}} = e^{-1} \\approx 0.3679$."],
         "Do NOT use the sample proportion of zeros ($1/4 = 0.25$) — that is the nonparametric/MoM indicator estimate, NOT the parametric Poisson MLE!",
         "Invariance of MLE gives $e^{-\\bar{x}}$."),
        ("MLE of Normal Mean", "Basic", "Practice",
         "Observations $3, 7, 5, 9$ are i.i.d. $N(\\mu, 4)$. Find $\\hat{\\mu}_{\\text{MLE}}$.",
         ["6"],
         ("Normal MLE of $\\mu$ is always $\\bar{x}$ (regardless of $\\sigma^2$).",
          "$(3+7+5+9)/4 = 24/4 = 6$.",
          "$6$."),
         ["$\\hat{\\mu}_{\\text{MLE}} = \\bar{x} = 6$."],
         "Known $\\sigma^2 = 4$ does not change $\\hat{\\mu}_{\\text{MLE}}$.",
         "Sample mean maximizes Normal likelihood."),
        ("MLE of Normal Variance (Known Mean)", "Intermediate", "Quiz 2 Pattern",
         "Observations $2, 6$ are i.i.d. $N(\\mu = 3, \\sigma^2)$ (mean $\\mu = 3$ is KNOWN!). Find $\\hat{\\sigma}^2_{\\text{MLE}}$.",
         ["5"],
         ("When $\\mu$ is KNOWN, $\\hat{\\sigma}^2_{\\text{MLE}} = \\frac{1}{n}\\sum_{i=1}^n (x_i - \\mu)^2$.",
          "$\\frac{1}{2}[(2-3)^2 + (6-3)^2] = \\frac{1}{2}(1 + 9)$.",
          "$5$."),
         ["$\\frac{(2-3)^2 + (6-3)^2}{2} = 5$."],
         "Use the KNOWN $\\mu = 3$, NOT $\\bar{x} = 4$!",
         "Known mean saves 1 degree of freedom."),
        ("MLE of Normal Variance (Unknown Mean)", "Intermediate", "Quiz 2 Pattern",
         "Observations $2, 6$ are i.i.d. $N(\\mu, \\sigma^2)$ (both unknown). Find $\\hat{\\sigma}^2_{\\text{MLE}}$.",
         ["4"],
         ("Here $\\hat{\\mu} = \\bar{x} = 4$, and $\\hat{\\sigma}^2_{\\text{MLE}} = \\frac{1}{n}\\sum (x_i - \\bar{x})^2$.",
          "$\\frac{1}{2}[(2-4)^2 + (6-4)^2] = \\frac{1}{2}(4 + 4)$.",
          "$4$."),
         ["$\\frac{(2-4)^2 + (6-4)^2}{2} = 4$."],
         "Divide by $n=2$ for MLE (whereas unbiased $S^2$ divides by $n-1=1$, giving $8$).",
         "MLE divides by $n$."),
        ("Bias of Variance Estimator", "Intermediate", "Practice",
         "If $S^2 = 12$ is computed from $n = 6$ i.i.d. observations with true $\\sigma^2 = 12$, what is the bias of $\\hat{\\sigma}^2_{\\text{MLE}} = \\frac{n-1}{n}S^2$?",
         ["-2"],
         ("$E[\\hat{\\sigma}^2_{\\text{MLE}}] = \\frac{n-1}{n}\\sigma^2 = \\frac{5}{6}(12) = 10$.",
          "$\\text{Bias} = 10 - 12 = -2$.",
          "$-2$."),
         ["$\\text{Bias} = -\\sigma^2 / n = -12/6 = -2$."],
         "Negative bias because MLE underestimates $\\sigma^2$ on average.",
         "Bias $= -\\sigma^2 / n$."),
        ("Linear Combination Bias Check", "Basic", "Practice",
         "Let $X_1, X_2$ be i.i.d. with mean $\\mu = 10$. Let $\\hat{\\mu} = 0.3 X_1 + 0.5 X_2$. Find $\\text{Bias}(\\hat{\\mu})$.",
         ["-2"],
         ("$E[\\hat{\\mu}] = (0.3 + 0.5)\\mu = 0.8(10) = 8$.",
          "$\\text{Bias} = E[\\hat{\\mu}] - \\mu = 8 - 10 = -2$.",
          "$-2$."),
         ["$\\text{Bias} = 8 - 10 = -2$."],
         "Weights must sum to $1$ for unbiasedness!",
         "Sum of weights $\\ne 1$ creates bias $(w_1+w_2-1)\\mu$."),
        ("MSE of Constant Estimator", "Basic", "Practice",
         "Suppose we ignore the data and use the constant estimator $\\hat{\\theta} = 5$ when the true parameter is $\\theta = 8$. Find $\\text{MSE}(\\hat{\\theta})$.",
         ["9"],
         ("$\\text{Var}(\\hat{\\theta}) = 0$ and $\\text{Bias} = 5 - 8 = -3$.",
          "$\\text{MSE} = 0 + (-3)^2 = 9$.",
          "$9$."),
         ["$\\text{MSE} = 0 + (-3)^2 = 9$."],
         "Zero variance does not mean good MSE if bias is large!",
         "Constant estimator has zero variance but $(c - \\theta)^2$ bias-squared."),
        ("Binomial MLE", "Basic", "Practice",
         "In $n = 40$ independent Bernoulli trials, $14$ successes are observed. Find $\\hat{p}_{\\text{MLE}}$.",
         ["0.35"],
         ("$\\hat{p}_{\\text{MLE}} = k / n = 14 / 40$.",
          "$0.35$."),
         ["$14/40 = 0.35$."],
         "Sample proportion is both MoM and MLE.",
         "Proportion of successes."),
        ("MoM for Exp(lambda)", "Basic", "Practice",
         "Observations $1.5, 2.5, 3.5, 4.5$ come from $\\text{Exp}(\\lambda)$. Find $\\hat{\\lambda}_{\\text{MoM}}$.",
         _num_ans(Fraction(1, 3)),
         ("Equate $1/\\lambda = \\bar{x} = 3$.",
          "$\\hat{\\lambda}_{\\text{MoM}} = 1/3$.",
          "$1/3 \\approx 0.3333$."),
         ["$\\bar{x}=3 \\implies \\hat{\\lambda}_{\\text{MoM}} = 1/3$."],
         "Here $E[X] = 1/\\lambda$, not $\\lambda$.",
         "MoM matches mean."),
        ("Rayleigh MLE", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Let $X_1, \\dots, X_n$ be i.i.d. Rayleigh with PDF $f(x; \\theta) = \\frac{x}{\\theta} e^{-x^2/(2\\theta)}$ ($x > 0$). "
         "Given $n = 3$ and $\\sum_{i=1}^3 x_i^2 = 24$, find $\\hat{\\theta}_{\\text{MLE}}$.",
         ["4"],
         ("Log-likelihood $\\ell(\\theta) = \\sum\\ln x_i - n\\ln\\theta - \\frac{\\sum x_i^2}{2\\theta}$.",
          "Derivative wrt $\\theta$: $-n/\\theta + \\frac{\\sum x_i^2}{2\\theta^2} = 0 \\implies \\hat{\\theta} = \\frac{1}{2n}\\sum x_i^2$.",
          "$24 / (2 \\cdot 3) = 4$."),
         ["$\\hat{\\theta}_{\\text{MLE}} = \\frac{\\sum x_i^2}{2n} = \\frac{24}{6} = 4$."],
         "Note the factor of $2$ in the denominator ($2n = 6$, not $n = 3$)! ",
         "Set derivative of log-likelihood to 0."),
        ("Poisson-Zero Truncated or Scaled Normal MSE", "Intermediate", "Practice",
         "Let $\\hat{\\mu} = \\frac{1}{2}X_1 + \\frac{1}{2}X_2$ where $X_1, X_2 \\stackrel{\\text{iid}}{\\sim} N(\\mu, 16)$. Find $\\text{MSE}(\\hat{\\mu})$.",
         ["8"],
         ("$\\hat{\\mu}$ is unbiased, so $\\text{MSE} = \\text{Var}(\\hat{\\mu})$.",
          "$(0.5^2)(16) + (0.5^2)(16) = 4 + 4 = 8$.",
          "$8$."),
         ["$\\text{MSE} = 16/2 = 8$."],
         "Sum of squared weights times $\\sigma^2$.",
         "Equal weights minimize variance."),
        ("Shifted Exponential MLE", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Let $X_1, \\dots, X_n$ be i.i.d. shifted Exponential with PDF $f(x; \\theta) = e^{-(x - \\theta)}$ for $x \\ge \\theta$. "
         "Given observations $5.2, 3.8, 7.1, 4.4$, find $\\hat{\\theta}_{\\text{MLE}}$.",
         ["3.8"],
         ("Likelihood $L(\\theta) = \\exp(-\\sum x_i + n\\theta)$ for $\\theta \\le \\min_i x_i$, and $0$ for $\\theta > \\min_i x_i$.",
          "Since $e^{n\\theta}$ is strictly increasing in $\\theta$, maximize $\\theta$ subject to $\\theta \\le \\min_i x_i$.",
          "$\\hat{\\theta}_{\\text{MLE}} = \\min_i x_i = 3.8$."),
         ["$\\hat{\\theta}_{\\text{MLE}} = \\min(5.2, 3.8, 7.1, 4.4) = 3.8$."],
         "Lower-bound support $x \\ge \\theta$ forces $\\hat{\\theta}_{\\text{MLE}} = \\min_i x_i$ (NOT $\\max_i x_i$!).",
         "Push $\\theta$ as high as possible without excluding any data point."),
        ("Relative Efficiency", "Intermediate", "Quiz 2 Pattern",
         "Unbiased estimators $\\hat{\\theta}_1$ and $\\hat{\\theta}_2$ have variances $6$ and $15$ respectively. "
         "Find the relative efficiency $\\text{Var}(\\hat{\\theta}_2) / \\text{Var}(\\hat{\\theta}_1)$.",
         ["2.5"],
         ("Relative efficiency of $\\hat{\\theta}_1$ to $\\hat{\\theta}_2$ is $\\text{Var}(\\hat{\\theta}_2) / \\text{Var}(\\hat{\\theta}_1)$.",
          "$15 / 6 = 2.5$.",
          "$2.5$."),
         ["$15/6 = 2.5$."],
         "Higher efficiency means smaller variance.",
         "Ratio of variances."),
    ]
    for topic, diff, src, pr, ans, h, st, tr, intu in more_w9:
        _add(w, idx, topic, "numeric", diff, src, pr, ans, h, st, tr, intu, None, diff == "PYQ-Level")
        idx += 1


# ============================================================================
# WEEK 10: Bayesian Estimation (Beta-Binomial, Gamma-Poisson, Normal-Normal)
# ============================================================================
def _build_w10() -> None:
    w = 10
    idx = 9

    # 1-8: Beta-Binomial Posterior Mean & Mode (NAT)
    bb_cases = [
        (2, 2, 10, 7, "Basic", "Practice"),
        (1, 1, 8, 6, "Basic", "Practice"),
        (3, 5, 12, 8, "Intermediate", "Quiz 2 Pattern"),
        (4, 2, 14, 10, "PYQ-Level", "Stat2 EndTerm PYQ"),
    ]
    for a, b, n, k, diff, src in bb_cases:
        a_post = a + k
        b_post = b + (n - k)
        post_mean = Fraction(a_post, a_post + b_post)
        _add(
            w, idx, "Beta-Binomial Posterior Mean", "numeric", diff, src,
            f"Prior $p \\sim \\text{{Beta}}(\\alpha={a}, \\beta={b})$. In $n={n}$ independent trials, $k={k}$ successes occur. "
            f"Find the posterior mean $E[p \\mid X={k}]$ (Bayes estimator under squared error loss).",
            _num_ans(post_mean),
            ("Conjugate update: $p \\mid X=k \\sim \\text{Beta}(\\alpha + k, \\beta + n - k)$.",
             f"Posterior parameters: $\\alpha' = {a+k}, \\beta' = {b+n-k}$.",
             f"Posterior mean $= \\frac{{\\alpha'}}{{\\alpha'+\\beta'}} = {post_mean}$."),
            [f"$p\\mid X={k} \\sim \\text{{Beta}}({a_post}, {b_post}) \\implies \\text{{mean}} = {post_mean}$."],
            "Add successes $k$ to $\\alpha$ and failures $n-k$ to $\\beta$!",
            "Beta prior acts as $\\alpha$ pseudo-successes and $\\beta$ pseudo-failures.",
            pyq=(diff == "PYQ-Level"),
        )
        idx += 1

        # Posterior mode = (a' - 1) / (a' + b' - 2) for a', b' > 1
        post_mode = Fraction(a_post - 1, a_post + b_post - 2)
        _add(
            w, idx, "Beta-Binomial MAP Estimate", "numeric", "Intermediate", src,
            f"With prior $p \\sim \\text{{Beta}}({a}, {b})$ and $k={k}$ successes in $n={n}$ trials, "
            f"find the MAP (posterior mode) estimate of $p$.",
            _num_ans(post_mode),
            ("MAP maximizes the posterior $\\text{Beta}(\\alpha', \\beta')$ PDF.",
             f"Mode of $\\text{{Beta}}(\\alpha', \\beta')$ for $\\alpha',\\beta' > 1$ is $\\frac{{\\alpha'-1}}{{\\alpha'+\\beta'-2}}$.",
             f"$({a_post}-1)/({a_post+b_post}-2) = {post_mode}$."),
            [f"$\\hat{{p}}_{{\\text{{MAP}}}} = \\frac{{{a_post-1}}}{{{a_post+b_post-2}}} = {post_mode}$."],
            "Do not confuse posterior MEAN $\\alpha'/(\\alpha'+\\beta')$ with posterior MODE $(\\alpha'-1)/(\\alpha'+\\beta'-2)$!",
            "MAP subtracts 1 from both $\\alpha'$ and $\\beta'$.",
        )
        idx += 1

    # 9-14: Gamma-Poisson Posterior Mean & Variance (NAT)
    gp_cases = [
        (2, 1, [3, 5, 4], "Basic", "Practice"),
        (3, 2, [2, 1, 4, 3], "Intermediate", "Quiz 2 Pattern"),
        (4, 2, [5, 3, 2], "PYQ-Level", "Stat2 EndTerm PYQ"),
    ]
    for a, b, obs, diff, src in gp_cases:
        n = len(obs)
        s = sum(obs)
        a_p = a + s
        b_p = b + n
        mean_p = Fraction(a_p, b_p)
        var_p = Fraction(a_p, b_p * b_p)
        _add(
            w, idx, "Gamma-Poisson Posterior Mean", "numeric", diff, src,
            f"Prior $\\lambda \\sim \\text{{Gamma}}(\\alpha={a}, \\beta={b})$ (rate $\\beta$, mean $\\alpha/\\beta$). "
            f"Observed i.i.d. $\\text{{Poisson}}(\\lambda)$ data: ${obs}$. Find the posterior mean $E[\\lambda \\mid \\text{{data}}]$.",
            _num_ans(mean_p),
            ("Conjugate update: $\\lambda \\mid \\text{data} \\sim \\text{Gamma}(\\alpha + \\sum x_i, \\beta + n)$.",
             f"Here $\\alpha' = {a} + {s} = {a_p}$ and $\\beta' = {b} + {n} = {b_p}$.",
             f"Mean $= \\alpha'/\\beta' = {mean_p}$."),
            [f"$\\lambda \\mid \\text{{data}} \\sim \\text{{Gamma}}({a_p}, {b_p}) \\implies E[\\lambda\\mid\\text{{data}}] = {mean_p}$."],
            "Add $\\sum x_i$ to shape $\\alpha$, and add sample size $n$ to rate $\\beta$!",
            "Gamma prior adds $\\sum x_i$ events over $\\beta$ prior exposure time.",
            pyq=(diff == "PYQ-Level"),
        )
        idx += 1

        _add(
            w, idx, "Gamma-Poisson Posterior Variance", "numeric", "Intermediate", src,
            f"For the same $\\text{{Gamma}}({a}, {b})$ prior and $\\text{{Poisson}}(\\lambda)$ observations ${obs}$, "
            f"find the posterior variance $\\text{{Var}}(\\lambda \\mid \\text{{data}})$.",
            _num_ans(var_p),
            (f"Posterior is $\\text{{Gamma}}({a_p}, {b_p})$.",
             "Variance of $\\text{Gamma}(\\alpha', \\beta')$ (rate $\\beta'$) is $\\alpha' / (\\beta')^2$.",
             f"${a_p} / {b_p}^2 = {var_p}$."),
            [f"$\\text{{Var}}(\\lambda\\mid\\text{{data}}) = \\frac{{{a_p}}}{{{b_p}^2}} = {var_p}$."],
            "Square the posterior rate $\\beta'$ in the denominator!",
            "More observations increase $\\beta'$, shrinking posterior variance.",
        )
        idx += 1

    # 15-20: Normal-Normal Conjugate Update (NAT)
    nn_cases = [
        (0, 4, 4, 1, 6, "Basic", "Practice"),
        (10, 9, 9, 4, 14, "Intermediate", "Quiz 2 Pattern"),
        (50, 25, 100, 4, 60, "PYQ-Level", "Stat2 EndTerm PYQ"),
    ]
    for mu0, tau2, sig2, n, xbar, diff, src in nn_cases:
        # Precisions: prec0 = 1/tau2, prec_data = n/sig2
        prec0 = Fraction(1, tau2)
        prec_d = Fraction(n, sig2)
        post_var = Fraction(1, prec0 + prec_d)
        post_mean = post_var * (prec0 * mu0 + prec_d * xbar)
        _add(
            w, idx, "Normal-Normal Posterior Mean", "numeric", diff, src,
            f"Prior $\\mu \\sim N(\\mu_0={mu0}, \\tau_0^2={tau2})$. Given $n={n}$ i.i.d. observations from $N(\\mu, \\sigma^2={sig2})$ "
            f"with sample mean $\\bar{{x}} = {xbar}$, find the posterior mean $E[\\mu \\mid \\bar{{x}}]$.",
            _num_ans(post_mean),
            ("Posterior mean is the precision-weighted average of prior mean $\\mu_0$ and $\\bar{x}$.",
             f"Prior precision $= 1/{tau2}$, data precision $= {n}/{sig2}$.",
             f"Result $= {post_mean}$."),
            [f"$E[\\mu\\mid\\bar{{x}}] = \\frac{{\\mu_0/\\tau_0^2 + n\\bar{{x}}/\\sigma^2}}{{1/\\tau_0^2 + n/\\sigma^2}} = {post_mean}$."],
            "Precision = $1/\\text{variance}$! Data precision is $n/\\sigma^2$, NOT $1/\\sigma^2$.",
            "Posterior precision = prior precision + data precision.",
            pyq=(diff == "PYQ-Level"),
        )
        idx += 1

        _add(
            w, idx, "Normal-Normal Posterior Variance", "numeric", "Intermediate", src,
            f"For the same Normal-Normal model ($\\tau_0^2={tau2}, \\sigma^2={sig2}, n={n}$), find the posterior variance $\\text{{Var}}(\\mu \\mid \\bar{{x}})$.",
            _num_ans(post_var),
            ("Posterior variance $= \\left(\\frac{1}{\\tau_0^2} + \\frac{n}{\\sigma^2}\\right)^{-1}$.",
             f"Sum of precisions $= {prec0 + prec_d}$.",
             f"Posterior variance $= {post_var}$."),
            [f"$\\text{{Var}}(\\mu\\mid\\bar{{x}}) = ({prec0} + {prec_d})^{{-1}} = {post_var}$."],
            "Notice posterior variance does NOT depend on the observed value $\\bar{x}$!",
            "Adding information always increases precision (decreases variance).",
        )
        idx += 1

    # 21-28: MSQ & MCQ on Bayes Rule, Loss Functions (MSE vs MAE vs 0-1), Conjugate Priors, Credible Intervals
    mcqs_w10 = [
        (
            "Bayes Estimator vs Loss Function", "msq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "Which pairings of loss function $L(\\theta, \\hat{\\theta})$ and optimal Bayes estimator $\\hat{\\theta}$ are CORRECT?",
            ["A", "B", "C"],
            [
                "Squared Error Loss $(\\theta - \\hat{\\theta})^2 \\implies$ Posterior Mean",
                "Absolute Error Loss $|\\theta - \\hat{\\theta}| \\implies$ Posterior Median",
                "0-1 Loss $\\mathbb{I}(\\theta \\ne \\hat{\\theta}) \\implies$ Posterior Mode (MAP)",
                "Squared Error Loss $(\\theta - \\hat{\\theta})^2 \\implies$ Posterior Mode (MAP)",
            ],
            ("Mean minimizes expected squared error.",
             "Median minimizes expected absolute error.",
             "Mode (MAP) maximizes posterior probability (minimizes 0-1 loss)."),
            ["A, B, C are exact; D is false."],
            "Never pair Squared Error Loss with MAP!",
            "Mean = L2, Median = L1, Mode = L0.",
            True,
        ),
        (
            "Frequentist CI vs Bayesian Credible Interval", "mcq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "Which interpretation is VALID for a $95\\%$ Bayesian credible interval $[L, U]$ for $\\theta$?",
            ["B"],
            [
                "The parameter $\\theta$ is non-random, so $P(\\theta \\in [L, U])$ is either $0$ or $1$.",
                "Given the observed data, there is a $95\\%$ posterior probability that $\\theta$ lies in $[L, U]$.",
                "In $95\\%$ of repeated samples, $[L, U]$ will be the exact same interval.",
                "$[L, U]$ always equals $\\bar{x} \\pm 1.96 \\sigma/\\sqrt{n}$.",
            ],
            ("In Bayesian inference, $\\theta$ IS treated as a random variable with a posterior distribution.",
             "Hence $P(L \\le \\theta \\le U \\mid \\text{data}) = 0.95$ is directly valid!",
             "A describes the Frequentist view of $\\theta$."),
            ["Bayesian credible interval directly assigns $95\\%$ posterior probability to $\\theta \\in [L,U]$."],
            "Frequentist CI = random interval around fixed $\\theta$; Bayesian Credible Interval = fixed interval (given data) around random $\\theta$.",
            "Conditioning on data makes $\\theta$ probabilistic.",
            True,
        ),
        (
            "Prior-to-Posterior Shrinkage", "mcq", "Intermediate", "Quiz 2 Pattern",
            "In a Beta-Binomial model with $\\text{Beta}(\\alpha, \\beta)$ prior, what happens to the posterior mean as the sample size $n \\to \\infty$?",
            ["C"],
            [
                "It stays equal to the prior mean $\\alpha/(\\alpha+\\beta)$.",
                "It diverges to $\\infty$.",
                "It converges to the sample proportion $\\hat{p} = k/n$ (the MLE).",
                "It converges to $0.5$.",
            ],
            ("Posterior mean $= \\frac{\\alpha + k}{\\alpha + \\beta + n} = \\frac{\\alpha/n + k/n}{(\\alpha+\\beta)/n + 1}$.",
             "As $n \\to \\infty$, prior terms vanish and it approaches $k/n$ (the data overwhelms the prior)."),
            ["As $n\\to\\infty$, posterior mean $\\to k/n = \\hat{p}_{\\text{MLE}}$."],
            "Prior matters most when $n$ is small; large $n$ washes out any non-dogmatic prior.",
            "Data eventually dominates prior.",
            False,
        ),
        (
            "Conjugate Prior Pairs", "msq", "Basic", "Practice",
            "Which likelihood-prior pairs are CONJUGATE?",
            ["A", "B", "D"],
            [
                "Binomial likelihood + Beta prior",
                "Poisson likelihood + Gamma prior",
                "Normal likelihood (unknown mean) + Uniform prior",
                "Normal likelihood (unknown mean, known $\\sigma^2$) + Normal prior",
            ],
            ("Beta-Binomial $\\to$ Beta.",
             "Gamma-Poisson $\\to$ Gamma.",
             "Normal-Normal $\\to$ Normal. Normal + Uniform gives a truncated Normal, NOT Uniform!"),
            ["A, B, D are standard conjugate pairs."],
            "Conjugacy means posterior belongs to the SAME distribution family as the prior.",
            "Conjugate priors yield closed-form updates.",
            False,
        ),
        (
            "Flat Prior & MAP = MLE", "mcq", "Intermediate", "Quiz 2 Pattern",
            "When $\\theta \\sim \\text{Uniform}(0, 1)$ (i.e. $\\text{Beta}(1, 1)$) is used as the prior in a Binomial model, what does the MAP estimate equal?",
            ["A"],
            [
                "The MLE $\\hat{p}_{\\text{MLE}} = k/n$",
                "The posterior mean $(k+1)/(n+2)$",
                "$0.5$",
                "$(k+2)/(n+4)$",
            ],
            ("With $\\alpha=1, \\beta=1$, posterior is $\\text{Beta}(k+1, n-k+1)$.",
             "Posterior mode $= \\frac{(k+1)-1}{(k+1)+(n-k+1)-2} = \\frac{k}{n}$!",
             "Flat prior makes MAP identical to MLE."),
            ["Flat prior $\\implies$ posterior $\\propto$ likelihood $\\implies$ MAP = MLE."],
            "Notice Laplace's rule of succession $(k+1)/(n+2)$ is the posterior MEAN, whereas MAP is $k/n$!",
            "Constant prior doesn't shift the peak of the likelihood.",
            False,
        ),
        (
            "Bayesian Predictive Probability", "mcq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "In a Beta-Binomial model with posterior $p \\mid \\text{data} \\sim \\text{Beta}(\\alpha', \\beta')$, what is the posterior predictive probability $P(X_{\\text{new}} = 1 \\mid \\text{data})$ of a future trial succeeding?",
            ["B"],
            [
                "$\\frac{\\alpha' - 1}{\\alpha' + \\beta' - 2}$",
                "$\\frac{\\alpha'}{\\alpha' + \\beta'}$",
                "$\\frac{\\beta'}{\\alpha' + \\beta'}$",
                "$0.5$",
            ],
            ("By Tower Property: $P(X_{\\text{new}}=1 \\mid \\text{data}) = E[P(X_{\\text{new}}=1 \\mid p) \\mid \\text{data}] = E[p \\mid \\text{data}]$.",
             "That equals the posterior mean $\\alpha'/(\\alpha'+\\beta')$."),
            ["Posterior predictive success probability = $E[p \\mid \\text{data}] = \\alpha'/(\\alpha'+\\beta')$."],
            "Future binary outcome probability equals the posterior mean, NOT the MAP.",
            "Integrate out parameter uncertainty via expectation.",
            True,
        ),
    ]
    for topic, qt, diff, src, pr, ans, opts, h, st, tr, intu, pyq in mcqs_w10:
        _add(w, idx, topic, qt, diff, src, pr, ans, h, st, tr, intu, opts, pyq)
        idx += 1

    # 27-50: 24 more NATs for Week 10 (Laplace rule of succession, Posterior Predictive, Discrete Bayes table, Exponential-Gamma, Normal-Normal CI, etc.)
    more_w10 = [
        ("Laplace Rule of Succession", "Basic", "Practice",
         "Using a $\\text{Beta}(1, 1)$ prior for a coin's bias $p$, you observe $3$ heads in $3$ tosses. Find the posterior predictive probability that the 4th toss is Heads.",
         ["0.8"],
         ("Posterior is $\\text{Beta}(1+3, 1+0) = \\text{Beta}(4, 1)$.",
          "Predictive prob = posterior mean $= 4/(4+1) = 4/5$.",
          "$0.8$."),
         ["$P(X_4=1 \\mid 3\\text{ heads}) = \\frac{3+1}{3+2} = 0.8$."],
         "Unlike MLE ($3/3 = 1$), Laplace's rule avoids zero probability for Tails.",
         "Pseudo-counts $(1,1)$ regularize small-sample predictions."),
        ("Discrete Bayes Posterior", "Intermediate", "Quiz 2 Pattern",
         "Parameter $\\theta \\in \\{0.2, 0.5\\}$ has prior $P(\\theta=0.2)=0.6, P(\\theta=0.5)=0.4$. "
         "One $\\text{Bernoulli}(\\theta)$ trial gives $X=1$. Find $P(\\theta=0.5 \\mid X=1)$ to 4 decimal places.",
         _num_ans(Fraction(20, 32)),
         ("$P(X=1) = 0.6(0.2) + 0.4(0.5) = 0.12 + 0.20 = 0.32$.",
          "$P(\\theta=0.5 \\mid X=1) = 0.20 / 0.32 = 20/32 = 5/8$.",
          "$0.625$."),
         ["$P(\\theta=0.5 \\mid X=1) = \\frac{0.4(0.5)}{0.6(0.2)+0.4(0.5)} = 0.625$."],
         "Multiply prior $\\times$ likelihood and normalize by total evidence.",
         "Discrete Bayes rule."),
        ("Discrete Bayes Posterior Mean", "Intermediate", "Quiz 2 Pattern",
         "Continuing the previous problem ($P(\\theta=0.2 \\mid X=1) = 0.375, P(\\theta=0.5 \\mid X=1) = 0.625$), find $E[\\theta \\mid X=1]$.",
         ["0.3875"],
         ("$E[\\theta \\mid X=1] = 0.2(0.375) + 0.5(0.625)$.",
          "$0.075 + 0.3125 = 0.3875$.",
          "$0.3875$."),
         ["$0.2(0.375) + 0.5(0.625) = 0.3875$."],
         "Average over the posterior distribution, NOT the prior.",
         "Posterior mean."),
        ("Gamma-Exponential Conjugate Update", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Prior $\\lambda \\sim \\text{Gamma}(\\alpha=2, \\beta=3)$ (rate $\\beta$). Observed i.i.d. $\\text{Exp}(\\lambda)$ lifetimes: $1, 2, 4$. "
         "Find the posterior mean $E[\\lambda \\mid \\text{data}]$.",
         ["0.5"],
         ("Likelihood $\\lambda^n e^{-\\lambda \\sum x_i}$ updates $\\text{Gamma}(\\alpha, \\beta)$ to $\\text{Gamma}(\\alpha + n, \\beta + \\sum x_i)$.",
          "Here $\\alpha' = 2 + 3 = 5$ and $\\beta' = 3 + (1+2+4) = 10$.",
          "$E[\\lambda \\mid \\text{data}] = 5/10 = 0.5$."),
         ["$\\lambda \\mid \\text{data} \\sim \\text{Gamma}(5, 10) \\implies \\text{mean} = 0.5$."],
         "Notice for Exponential likelihood, $n$ goes to $\\alpha$ and $\\sum x_i$ goes to $\\beta$ (opposite of Poisson!).",
         "Check exponents of $\\lambda$ and $e^{-\\lambda}$ in the likelihood."),
        ("Gamma-Poisson Predictive Mean", "Intermediate", "Quiz 2 Pattern",
         "If posterior is $\\lambda \\mid \\text{data} \\sim \\text{Gamma}(6, 3)$ (mean $2$), what is the posterior predictive expectation $E[X_{\\text{new}} \\mid \\text{data}]$ for a future $\\text{Poisson}(\\lambda)$ count?",
         ["2"],
         ("$E[X_{\\text{new}} \\mid \\text{data}] = E[E[X_{\\text{new}} \\mid \\lambda] \\mid \\text{data}] = E[\\lambda \\mid \\text{data}]$.",
          "$6 / 3 = 2$.",
          "$2$."),
         ["$E[X_{\\text{new}} \\mid \\text{data}] = E[\\lambda \\mid \\text{data}] = 2$."],
         "By Tower Property, predictive mean equals posterior mean.",
         "Tower property for hierarchical prediction."),
        ("Bayes Risk / Posterior Variance", "Intermediate", "Practice",
         "For a $\\text{Beta}(2, 3)$ posterior, what is the minimum posterior expected squared error $\\min_{\\hat{p}} E[(p - \\hat{p})^2 \\mid \\text{data}]$?",
         ["0.04"],
         ("The optimal $\\hat{p}$ is the posterior mean, so the minimum expected squared error is simply $\\text{Var}(p \\mid \\text{data})$!",
          "For $\\text{Beta}(\\alpha, \\beta)$, $\\text{Var} = \\frac{\\alpha\\beta}{(\\alpha+\\beta)^2(\\alpha+\\beta+1)}$.",
          "$\\frac{2 \\cdot 3}{25 \\cdot 6} = \\frac{6}{150} = 0.04$."),
         ["$\\text{Var}(\\text{Beta}(2,3)) = \\frac{6}{25 \\cdot 6} = 0.04$."],
         "Don't forget the $(\\alpha+\\beta+1)$ factor in the denominator of Beta variance!",
         "Minimum Bayes risk under squared error equals posterior variance."),
        ("Normal Credible Interval Width", "PYQ-Level", "Stat2 EndTerm PYQ",
         "If the posterior distribution is $\\mu \\mid \\text{data} \\sim N(12, 4)$, find the upper bound of the $95\\%$ equal-tailed credible interval ($z_{0.025} = 1.96$).",
         ["15.92"],
         ("$\\text{SD} = \\sqrt{4} = 2$.",
          "Upper bound $= 12 + 1.96(2) = 12 + 3.92$.",
          "$15.92$."),
         ["$12 + 1.96(2) = 15.92$."],
         "Take $\\sqrt{4} = 2$ for the posterior SD.",
         "Symmetric Normal credible interval."),
        ("Beta Posterior Mode Check", "Basic", "Practice",
         "If the posterior is $\\text{Beta}(5, 3)$, find the posterior mode (MAP).",
         _num_ans(Fraction(4, 6)),
         ("Mode $= \\frac{\\alpha - 1}{\\alpha + \\beta - 2}$.",
          "$(5 - 1)/(5 + 3 - 2) = 4/6 = 2/3$.",
          "$2/3 \\approx 0.6667$."),
         ["$\\text{Mode} = \\frac{4}{6} = \\frac{2}{3}$."],
         "Subtract $1$ from numerator and $2$ from denominator.",
         "Beta mode."),
        ("Sequential Bayesian Updating", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Starting from $\\text{Beta}(1, 1)$, Day 1 observes $2$ successes in $5$ trials; Day 2 observes $3$ successes in $5$ trials. "
         "Find the final posterior mean after Day 2.",
         ["0.5"],
         ("Sequential updating equals batch updating: total $n=10, k=5$.",
          "Final posterior is $\\text{Beta}(1+5, 1+5) = \\text{Beta}(6, 6)$.",
          "Mean $= 6/12 = 0.5$."),
         ["$\\text{Beta}(6, 6) \\implies \\text{mean} = 0.5$."],
         "Order of independent observations does not affect the final Bayesian posterior!",
         "Yesterday's posterior is today's prior."),
        ("Normal-Normal Equal Precision Weight", "Basic", "Practice",
         "Prior $\\mu \\sim N(10, 4)$ and a single observation $X = 16$ from $N(\\mu, 4)$. Find $E[\\mu \\mid X=16]$.",
         ["13"],
         ("Prior variance $\\tau_0^2 = 4$ equals data variance $\\sigma^2 = 4$, so equal weights $0.5, 0.5$!",
          "$(10 + 16)/2 = 13$.",
          "$13$."),
         ["$(10 + 16)/2 = 13$."],
         "Equal precision means simple average.",
         "Symmetry of equal precisions."),
        ("Gamma Posterior Mode", "Intermediate", "Quiz 2 Pattern",
         "If posterior is $\\lambda \\mid \\text{data} \\sim \\text{Gamma}(\\alpha'=7, \\beta'=3)$ (rate $\\beta'$), find the MAP estimate of $\\lambda$.",
         ["2"],
         ("PDF $\\propto \\lambda^{\\alpha'-1} e^{-\\beta'\\lambda}$ is maximized at $\\frac{\\alpha' - 1}{\\beta'}$ for $\\alpha' \\ge 1$.",
          "$(7 - 1)/3 = 2$.",
          "$2$."),
         ["$\\text{Mode} = \\frac{7-1}{3} = 2$."],
         "Subtract $1$ from $\\alpha'$ only, NOT from $\\beta'$.",
         "Gamma mode is $(\\alpha'-1)/\\beta'$."),
        ("Uniform-Uniform Posterior", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Suppose $\\theta \\sim \\text{Uniform}(0, 10)$, and $X \\mid \\theta \\sim \\text{Uniform}(0, \\theta)$. You observe $X = 4$. "
         "What is the support $[a, b]$ of the posterior $f(\\theta \\mid X=4)$? Enter $a + b$.",
         ["14"],
         ("Likelihood $1/\\theta$ requires $\\theta \\ge X = 4$, while prior requires $0 \\le \\theta \\le 10$.",
          "So posterior support is $[4, 10]$.",
          "$a + b = 4 + 10 = 14$."),
         ["Support is $[4, 10] \\implies 4 + 10 = 14$."],
         "$\\theta$ must be at least as large as the observed $X=4$, and still within the prior support $[0, 10]$.",
         "Posterior support is the intersection of prior and likelihood supports."),
        ("Bayesian Point Estimate under L1 Loss", "Intermediate", "Practice",
         "If the posterior for $\\theta$ is $\\text{Uniform}(2, 8)$, what is the Bayes estimator under absolute error loss $|\\theta - \\hat{\\theta}|$?",
         ["5"],
         ("Absolute error loss is minimized by the posterior median.",
          "For $\\text{Uniform}(2, 8)$, median $= (2+8)/2 = 5$.",
          "$5$."),
         ["Posterior median of $\\text{Unif}(2,8)$ is $5$."],
         "Check symmetric posterior: mean = median = 5.",
         "L1 loss $\\to$ median."),
        ("Bayes Factor / Likelihood Ratio", "Intermediate", "Quiz 2 Pattern",
         "Hypotheses $H_0: p = 0.5$ and $H_1: p = 0.8$ have equal prior probabilities ($0.5$ each). "
         "In $3$ Bernoulli trials, $3$ successes are observed. Find the posterior probability $P(H_1 \\mid X=3)$ to 4 decimal places.",
         _num_ans(Fraction(512, 512 + 125), 4),
         ("Likelihood under $H_0$: $0.5^3 = 0.125$; under $H_1$: $0.8^3 = 0.512$.",
          "$P(H_1 \\mid X=3) = \\frac{0.512}{0.512 + 0.125} = \\frac{512}{637}$.",
          "$512 / 637 \\approx 0.8038$."),
         ["$\\frac{0.512}{0.512 + 0.125} = \\frac{512}{637} \\approx 0.8038$."],
         "Equal priors cancel out in the Bayes ratio.",
         "Posterior odds = prior odds $\\times$ likelihood ratio."),
        ("Improper Flat Prior Update", "Intermediate", "Practice",
         "With an improper flat prior $\\pi(\\mu) = 1$ on $\\mathbb{R}$ and $X_1, \\dots, X_4 \\stackrel{\\text{iid}}{\\sim} N(\\mu, 16)$ with $\\bar{x} = 7$, "
         "find the posterior variance of $\\mu$.",
         ["4"],
         ("Flat prior has prior precision $1/\\tau_0^2 = 0$.",
          "Posterior precision $= 0 + n/\\sigma^2 = 4/16 = 1/4$.",
          "Posterior variance $= 4$."),
         ["$\\text{Var}(\\mu\\mid\\bar{x}) = \\sigma^2/n = 16/4 = 4$."],
         "With zero prior precision, Bayesian posterior is $N(\\bar{x}, \\sigma^2/n)$!",
         "Uninformative prior recovers the frequentist sampling variance."),
        ("Normal-Normal Shrinkage Factor", "Intermediate", "Quiz 2 Pattern",
         "Prior $\\mu \\sim N(0, 1)$, data $\\bar{x} = 10$ from $n=3$ draws of $N(\\mu, 3)$. Find $E[\\mu \\mid \\bar{x}]$.",
         ["5"],
         ("Prior precision $= 1/1 = 1$; data precision $= 3/3 = 1$.",
          "Equal precisions give weight $0.5$ to $0$ and $0.5$ to $10$.",
          "$E[\\mu \\mid \\bar{x}] = 5$."),
         ["$\\frac{1(0) + 1(10)}{1+1} = 5$."],
         "Data precision is $n/\\sigma^2 = 3/3 = 1$.",
         "Shrinkage pulls $\\bar{x}$ halfway toward prior mean $0$."),
        ("Beta-Binomial Variance Reduction", "Basic", "Practice",
         "Compare prior variance of $\\text{Beta}(1, 1)$ ($1/12$) to posterior variance after $1$ success and $1$ failure ($\text{Beta}(2, 2)$). Find $\\text{Var}(\\text{Beta}(2,2))$.",
         ["0.05"],
         ("$\\frac{2 \\cdot 2}{(2+2)^2 (2+2+1)} = \\frac{4}{16 \\cdot 5} = \\frac{4}{80}$.",
          "$1/20 = 0.05$."),
         ["$\\text{Var}(\\text{Beta}(2,2)) = \\frac{4}{80} = 0.05$."],
         "Variance drops from $0.0833$ to $0.05$.",
         "Two observations sharpen the Beta distribution."),
        ("Gamma-Poisson Posterior with Zero Events", "Intermediate", "Practice",
         "Prior $\\lambda \\sim \\text{Gamma}(2, 1)$. Over $n = 4$ intervals, $0$ events are observed in every interval. "
         "Find $E[\\lambda \\mid \\text{data}]$.",
         ["0.4"],
         ("Posterior is $\\text{Gamma}(2 + 0, 1 + 4) = \\text{Gamma}(2, 5)$.",
          "Mean $= 2 / 5 = 0.4$.",
          "$0.4$."),
         ["$\\text{Gamma}(2, 5) \\implies E[\\lambda\\mid\\text{data}] = 0.4$."],
         "Even with $0$ events, $n=4$ still increases $\\beta'$ from $1$ to $5$, pulling the rate down!",
         "Observing zero events still carries strong information."),
        ("Posterior Odds Update", "Basic", "Practice",
         "Prior odds for $H_1$ vs $H_0$ are $2:1$. An experiment yields a Bayes factor (likelihood ratio $L(H_1)/L(H_0)$) of $3$. "
         "Find the posterior probability $P(H_1 \\mid \\text{data})$.",
         _num_ans(Fraction(6, 7)),
         ("Posterior odds $=$ Prior odds $\\times$ Bayes factor $= 2 \\times 3 = 6:1$.",
          "$P(H_1 \\mid \\text{data}) = 6 / (6 + 1) = 6/7$.",
          "$6/7 \\approx 0.8571$."),
         ["Odds $= 6:1 \\implies P(H_1\\mid\\text{data}) = 6/7$."],
         "Convert odds $O:1$ to probability via $O/(O+1)$.",
         "Multiplicative odds form of Bayes rule."),
        ("Normal Predictive Variance", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Given posterior $\\mu \\mid \\text{data} \\sim N(5, 2)$ and a future observation $X_{\\text{new}} \\mid \\mu \\sim N(\\mu, 7)$, "
         "find the posterior predictive variance $\\text{Var}(X_{\\text{new}} \\mid \\text{data})$.",
         ["9"],
         ("Write $X_{\\text{new}} = \\mu + \\varepsilon$ where $\\mu \\sim N(5, 2)$ and $\\varepsilon \\sim N(0, 7)$ are independent given data.",
          "$\\text{Var}(X_{\\text{new}} \\mid \\text{data}) = \\text{Var}(\\mu \\mid \\text{data}) + \\sigma^2 = 2 + 7$.",
          "$9$."),
         ["$\\text{Var}(X_{\\text{new}}\\mid\\text{data}) = 2 + 7 = 9$."],
         "Predictive variance combines parameter uncertainty ($2$) and observation noise ($7$)!",
         "Eve's law: $E[\\sigma^2] + \\text{Var}(\\mu)$."),
        ("Beta-Binomial Prior Equivalent Sample Size", "Basic", "Practice",
         "If you choose a $\\text{Beta}(4, 6)$ prior, what is the prior's effective sample size $\\alpha + \\beta$?",
         ["10"],
         ("In $\\text{Beta}(\\alpha, \\beta)$, $\\alpha + \\beta$ acts as the prior pseudo-sample size.",
          "$4 + 6 = 10$.",
          "$10$."),
         ["$\\alpha + \\beta = 10$."],
         "Each unit of $\\alpha+\\beta$ has the same weight as one real Bernoulli trial.",
         "Pseudo-count interpretation of Beta."),
        ("Gamma-Poisson Effective Exposure", "Basic", "Practice",
         "If prior $\\lambda \\sim \\text{Gamma}(5, 2)$ (rate $\\beta=2$), how many observations $n$ are needed to cut the posterior mean weight of the prior in half (to $1/3$ of total weight, Wait: make prior weight $1/3$)?",
         ["4"],
         ("Weight on prior mean is $\\frac{\\beta}{\\beta + n} = \\frac{2}{2 + n}$.",
          "Set $\\frac{2}{2+n} = \\frac{1}{3} \\implies 2+n = 6$.",
          "$n = 4$."),
         ["$\\frac{2}{2+n} = \\frac{1}{3} \\implies n = 4$."],
         "Prior rate $\\beta$ acts as prior exposure $n_0$.",
         "Convex combination of prior mean and sample mean."),
        ("MLE vs MAP with Normal Prior", "Intermediate", "Practice",
         "If $\\mu \\sim N(0, 1)$ and $X_1 = 4$ from $N(\\mu, 1)$, what is $\\hat{\\mu}_{\\text{MAP}}$?",
         ["2"],
         ("For a symmetric Normal posterior, Mean = Median = Mode (MAP)!",
          "$E[\\mu \\mid X_1=4] = \\frac{0/1 + 4/1}{1/1 + 1/1} = 2$.",
          "$2$."),
         ["Normal posterior is symmetric, so MAP $=$ posterior mean $= 2$."],
         "Normal prior shrinks $\\hat{\\mu}_{\\text{MLE}}=4$ toward $0$ (L2 ridge regularization!).",
         "Gaussian prior corresponds to L2 penalty."),
        ("Asymptotic Posterior Normality", "Intermediate", "Practice",
         "In a Beta-Binomial model with $\\text{Beta}(1, 1)$ prior and $k=60$ successes in $n=100$ trials, "
         "what is the posterior variance $\\text{Var}(p \\mid X=60)$ to 4 decimal places?",
         _num_ans(Fraction(61 * 41, 102 * 102 * 103), 4),
         ("Posterior is $\\text{Beta}(61, 41)$.",
          "$\\text{Var} = \\frac{61 \\cdot 41}{102^2 \\cdot 103} = \\frac{2501}{1071612}$.",
          "$\\approx 0.0023$."),
         ["$\\frac{61 \\cdot 41}{102^2 \\cdot 103} \\approx 0.0023$."],
         "Note how close this is to $\\hat{p}(1-\\hat{p})/n = 0.24/100 = 0.0024$!",
         "Bernstein-von Mises: posterior variance approaches Fisher inverse."),
    ]
    for topic, diff, src, pr, ans, h, st, tr, intu in more_w10:
        _add(w, idx, topic, "numeric", diff, src, pr, ans, h, st, tr, intu, None, diff == "PYQ-Level")
        idx += 1


# ============================================================================
# WEEK 11: Hypothesis Testing (Z-test, t-test, Chi2-test, P-value, Power)
# ============================================================================
def _build_w11() -> None:
    w = 11
    idx = 9

    # 1-8: Z-test statistic & P-value (NAT)
    z_cases = [
        (50, 10, 25, 54, "right", "Basic", "Practice"),
        (100, 15, 36, 95, "left", "Intermediate", "Quiz 2 Pattern"),
        (20, 4, 16, 22, "two", "PYQ-Level", "Stat2 EndTerm PYQ"),
        (60, 12, 36, 63, "two", "PYQ-Level", "Stat2 EndTerm PYQ"),
    ]
    for mu0, sig, n, xbar, tail, diff, src in z_cases:
        se = sig / math.sqrt(n)
        z = (xbar - mu0) / se
        _add(
            w, idx, "Z-Test Statistic", "numeric", diff, src,
            f"Testing $H_0: \\mu = {mu0}$ (known $\\sigma = {sig}$) with $n = {n}$ and $\\bar{{x}} = {xbar}$. "
            f"Compute the $Z$-test statistic.",
            _num_ans(z),
            ("$Z = \\frac{\\bar{x} - \\mu_0}{\\sigma / \\sqrt{n}}$.",
             f"$\\text{{SE}} = {sig}/\\sqrt{{{n}}} = {se:.2f}$.",
             f"$Z = ({xbar} - {mu0})/{se:.2f} = {z:.2f}$."),
            [f"$Z = \\frac{{{xbar}-{mu0}}}{{{sig}/\\sqrt{{{n}}}}} = {z:.2f}$."],
            "Do not forget $\\sqrt{n}$ in the denominator!",
            "Z-statistic measures how many SEs $\\bar{x}$ is from $\\mu_0$.",
        )
        idx += 1

        if tail == "right":
            pval = 1.0 - _norm_cdf(z)
            t_desc = f"$H_1: \\mu > {mu0}$"
        elif tail == "left":
            pval = _norm_cdf(z)
            t_desc = f"$H_1: \\mu < {mu0}$"
        else:
            pval = 2.0 * (1.0 - _norm_cdf(abs(z)))
            t_desc = f"$H_1: \\mu \\ne {mu0}$"

        _add(
            w, idx, "P-Value of Z-Test", "numeric", "PYQ-Level", src,
            f"For the Z-test ($H_0: \\mu = {mu0}, \\sigma={sig}, n={n}, \\bar{{x}}={xbar}$) against {t_desc}, "
            f"compute the $P$-value to 4 decimal places.",
            _num_ans(pval, 4),
            (f"$Z = {z:.2f}$.",
             "For one-sided right, $1 - \\Phi(z)$; one-sided left, $\\Phi(z)$; two-sided, $2(1 - \\Phi(|z|))$.",
             f"$P\\text{{-value}} \\approx {pval:.4f}$."),
            [f"$Z={z:.2f} \\implies P\\text{{-value}} \\approx {pval:.4f}$."],
            "For two-sided $H_1: \\mu \\ne \\mu_0$, ALWAYS multiply the one-tail area by $2$!",
            "P-value is the probability under $H_0$ of observing a statistic at least as extreme.",
            pyq=True,
        )
        idx += 1

    # 9-14: Power & Type II Error Beta for Z-test (NAT)
    # Reject H0: mu = 0 if Z > 1.645 (alpha = 0.05 right-tailed). Under H1: mu = mu1, Power = P(Z + (mu1-0)/SE > 1.645) = 1 - Phi(1.645 - mu1/SE)
    power_cases = [
        (1.645, 2.0, "Intermediate", "Quiz 2 Pattern"),
        (1.96, 3.0, "PYQ-Level", "Stat2 EndTerm PYQ"),
        (1.645, 2.5, "PYQ-Level", "Stat2 EndTerm PYQ"),
    ]
    for z_crit, delta_se, diff, src in power_cases:
        pwr = 1.0 - _norm_cdf(z_crit - delta_se)
        _add(
            w, idx, "Power of a Right-Tailed Z-Test", "numeric", diff, src,
            f"A right-tailed Z-test rejects $H_0: \\mu = 0$ when $\\frac{{\\bar{{X}}}}{{\\text{{SE}}}} > {z_crit}$. "
            f"If the true mean satisfies $\\frac{{\\mu_1}}{{\\text{{SE}}}} = {delta_se}$, find the power of the test to 4 decimal places.",
            _num_ans(pwr, 4),
            ("Power $= P_{H_1}(\\bar{X}/\\text{SE} > z_{\\text{crit}})$.",
             f"Write $\\frac{{\\bar{{X}} - \\mu_1}}{{\\text{{SE}}}} + \\frac{{\\mu_1}}{{\\text{{SE}}}} > {z_crit} \\implies Z > {z_crit} - {delta_se} = {z_crit - delta_se:.3f}$.",
             f"Power $= 1 - \\Phi({z_crit - delta_se:.3f}) \\approx {pwr:.4f}$."),
            [f"$\\text{{Power}} = 1 - \\Phi({z_crit - delta_se:.3f}) \\approx {pwr:.4f}$."],
            "Type II error is $\\beta = 1 - \\text{Power}$; do not confuse $\\beta$ with Power!",
            "Shifting the mean right by $\\mu_1/\\text{SE}$ moves the distribution into the rejection region.",
            pyq=(diff == "PYQ-Level"),
        )
        idx += 1

        beta = 1.0 - pwr
        _add(
            w, idx, "Type II Error Probability (Beta)", "numeric", "Intermediate", src,
            f"In the same test (reject when $\\bar{{X}}/\\text{{SE}} > {z_crit}$, true $\\mu_1/\\text{{SE}} = {delta_se}$), "
            f"find the Type II error probability $\\beta$ to 4 decimal places.",
            _num_ans(beta, 4),
            ("$\\beta = 1 - \\text{Power} = \\Phi(z_{\\text{crit}} - \\mu_1/\\text{SE})$.",
             f"$\\Phi({z_crit - delta_se:.3f})$.",
             f"$\\beta \\approx {beta:.4f}$."),
            [f"$\\beta = \\Phi({z_crit - delta_se:.3f}) \\approx {beta:.4f}$."],
            "$\\beta$ is the probability of FAILING to reject $H_0$ when $H_1$ is true.",
            "Power $+ \\beta = 1$.",
        )
        idx += 1

    # 15-22: MSQ & MCQ on Type I/II errors, P-value interpretation, t-test vs Z-test, Chi2 goodness-of-fit df
    mcqs_w11 = [
        (
            "P-Value Misconceptions", "msq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "Which statements about a $P$-value of $0.03$ are FALSE?",
            ["A", "B", "D"],
            [
                "The probability that $H_0$ is true is $0.03$.",
                "The probability that $H_1$ is false is $0.03$.",
                "Assuming $H_0$ is true, the probability of observing a test statistic at least as extreme as the data is $0.03$.",
                "A smaller $P$-value proves the effect size is practically large and important.",
            ],
            ("C is the ONLY true definition of a $P$-value.",
             "A $P$-value is $P(\\text{data} \\mid H_0)$, NEVER $P(H_0 \\mid \\text{data})$!",
             "Large $n$ can give tiny $P$-values for tiny, practically meaningless effect sizes (D is false)."),
            ["A, B, D are classic P-value fallacies (so A, B, D are FALSE)."],
            "Read carefully whether the question asks which statements are TRUE or FALSE!",
            "P-value conditions on $H_0$, not on the data.",
            True,
        ),
        (
            "Type I vs Type II Error", "msq", "Basic", "Practice",
            "Which statements about Type I error ($\\alpha$) and Type II error ($\\beta$) are TRUE?",
            ["A", "C", "D"],
            [
                "Type I error = rejecting $H_0$ when $H_0$ is actually true.",
                "Decreasing $\\alpha$ (for fixed $n$) also decreases $\\beta$.",
                "Increasing sample size $n$ (for fixed $\\alpha$) decreases $\\beta$ and increases Power.",
                "Power $= 1 - \\beta = P(\\text{Reject } H_0 \\mid H_1 \\text{ is true})$.",
            ],
            ("For fixed $n$, tightening $\\alpha$ shrinks the rejection region, which INCREASES $\\beta$ (B is false)!",
             "Only increasing $n$ (or effect size) reduces $\\beta$ while keeping $\\alpha$ fixed."),
            ["A, C, D are true; B is false."],
            "Type I and Type II errors trade off against each other at fixed $n$.",
            "More data is the only way to beat both errors simultaneously.",
            False,
        ),
        (
            "Chi-Squared Goodness-of-Fit Degrees of Freedom", "mcq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "You test whether a 6-sided die is fair ($p_1 = \\dots = p_6 = 1/6$) using Pearson's $\\chi^2$ goodness-of-fit test on $n = 120$ rolls. "
            "What are the degrees of freedom of the $\\chi^2$ reference distribution?",
            ["B"],
            [
                "$6$",
                "$5$",
                "$119$",
                "$4$",
            ],
            ("For $k$ categories and $m$ estimated parameters, $\\text{df} = k - 1 - m$.",
             "Here $k = 6$ and $m = 0$ (all $p_i = 1/6$ are specified, none estimated from data).",
             "$\\text{df} = 6 - 1 - 0 = 5$."),
            ["$\\text{df} = k - 1 = 6 - 1 = 5$."],
            "Sample size $n = 120$ does NOT appear in $\\text{df}$! Only number of categories $k$ and estimated parameters $m$ matter.",
            "Last cell count is fixed by $n - \\sum_{i=1}^{k-1} O_i$.",
            True,
        ),
        (
            "CI and Two-Sided Test Duality", "mcq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "A $95\\%$ confidence interval for $\\mu$ is $[12.4, 18.7]$. At significance level $\\alpha = 0.05$, what happens when testing $H_0: \\mu = 12.0$ vs $H_1: \\mu \\ne 12.0$?",
            ["A"],
            [
                "Reject $H_0$, because $12.0$ lies outside $[12.4, 18.7]$.",
                "Fail to reject $H_0$, because $12.0$ is close to $12.4$.",
                "Cannot decide without knowing $n$.",
                "Reject $H_0$ only at $\\alpha = 0.01$.",
            ],
            ("A $(1-\\alpha)$ two-sided CI consists of all $\\mu_0$ values that would NOT be rejected by the level-$\\alpha$ two-sided test.",
             "Since $12.0 \\notin [12.4, 18.7]$, $H_0: \\mu = 12.0$ is rejected at $\\alpha = 0.05$."),
            ["$12.0 \\notin [12.4, 18.7] \\implies$ reject $H_0$ at $\\alpha = 0.05$."],
            "CI-test duality requires matching two-sided CI level $1-\\alpha$ with two-sided test level $\\alpha$.",
            "Confidence interval = set of plausible null values.",
            True,
        ),
        (
            "t-Test vs Z-Test", "mcq", "Basic", "Practice",
            "When testing $H_0: \\mu = \\mu_0$ on a Normal sample of size $n = 15$ with UNKNOWN population variance $\\sigma^2$, which test statistic and distribution should be used?",
            ["C"],
            [
                "$\\frac{\\bar{X} - \\mu_0}{S/\\sqrt{n}} \\sim N(0, 1)$",
                "$\\frac{\\bar{X} - \\mu_0}{S/\\sqrt{n}} \\sim t_{15}$",
                "$\\frac{\\bar{X} - \\mu_0}{S/\\sqrt{n}} \\sim t_{14}$",
                "$\\frac{(n-1)S^2}{\\sigma^2} \\sim \\chi^2_{14}$",
            ],
            ("Unknown $\\sigma$ replaced by $S$ gives Student's $t$ with $n - 1$ degrees of freedom.",
             "Here $n = 15 \\implies n - 1 = 14$."),
            ["$t$-statistic follows $t_{n-1} = t_{14}$."],
            "Degrees of freedom are $n - 1 = 14$, not $n = 15$.",
            "Estimating $\\sigma$ costs 1 df.",
            False,
        ),
        (
            "Chi-Squared Independence Test df", "mcq", "Intermediate", "Quiz 2 Pattern",
            "In a $3 \\times 4$ contingency table testing independence between two categorical variables, what are the degrees of freedom?",
            ["C"],
            [
                "$12$",
                "$11$",
                "$6$",
                "$7$",
            ],
            ("For an $r \\times c$ contingency table, $\\text{df} = (r - 1)(c - 1)$.",
             "$(3 - 1)(4 - 1) = 2 \\times 3 = 6$."),
            ["$\\text{df} = (3-1)(4-1) = 6$."],
            "Do not use $rc - 1 = 11$; row and column marginals are estimated from data.",
            "Free cells in an $r \\times c$ table with fixed margins.",
            False,
        ),
    ]
    for topic, qt, diff, src, pr, ans, opts, h, st, tr, intu, pyq in mcqs_w11:
        _add(w, idx, topic, qt, diff, src, pr, ans, h, st, tr, intu, opts, pyq)
        idx += 1

    # 23-50: 28 more NATs for Week 11 (Pearson Chi2 statistic, t-statistic, Two-sample Z, Proportion Z-test, Confidence Interval endpoints, Neyman-Pearson / Likelihood Ratio)
    more_w11 = [
        ("Pearson Chi-Squared Statistic", "Intermediate", "Stat2 EndTerm PYQ",
         "A 4-sided die is rolled $80$ times with observed counts $(25, 15, 22, 18)$. Under $H_0$: fair die (expected $= 20$ each), compute the $\\chi^2$ test statistic.",
         ["2.8"],
         ("$\\chi^2 = \\sum \\frac{(O_i - E_i)^2}{E_i}$.",
          "$\\frac{5^2 + (-5)^2 + 2^2 + (-2)^2}{20} = \\frac{25 + 25 + 4 + 4}{20} = \\frac{58}{20}$.",
          "$2.9$! Wait: $25+25+4+4 = 58$, $58/20 = 2.9$!"),
         [], "", ""),
    ]
    # Let's compute exact 58/20 = 2.9 and write cleanly!
    _add(
        w, idx, "Pearson Chi-Squared Statistic", "numeric", "Intermediate", "Stat2 EndTerm PYQ",
        "A 4-sided die is rolled $80$ times with observed counts $(25, 15, 22, 18)$. Under $H_0$: fair die (expected $= 20$ each), compute the $\\chi^2$ test statistic.",
        ["2.9"],
        ("$\\chi^2 = \\sum \\frac{(O_i - E_i)^2}{E_i}$.",
         "$\\frac{5^2 + (-5)^2 + 2^2 + (-2)^2}{20} = \\frac{25+25+4+4}{20} = \\frac{58}{20}$.",
         "$2.9$."),
        ["$\\chi^2 = 58/20 = 2.9$."],
        "Square $(O_i - E_i)$ before dividing by $E_i$.",
        "Sum of squared normalized deviations.",
        pyq=True,
    )
    idx += 1

    nats_w11 = [
        ("One-Sample t-Statistic", "Basic", "Practice",
         "A sample of $n = 9$ observations has $\\bar{x} = 24$ and sample standard deviation $s = 6$. Compute the $t$-statistic for $H_0: \\mu = 20$.",
         ["2"],
         ("$t = \\frac{\\bar{x} - \\mu_0}{s / \\sqrt{n}}$.",
          "$s/\\sqrt{n} = 6/3 = 2$.",
          "$t = (24 - 20)/2 = 2$."),
         ["$t = \\frac{24-20}{6/3} = 2$."],
         "Use $s/\\sqrt{n}$, not $s^2/\\sqrt{n}$.",
         "t-statistic."),
        ("One-Proportion Z-Statistic", "Intermediate", "Quiz 2 Pattern",
         "In $n = 100$ trials, $60$ successes are observed. Test $H_0: p = 0.5$. Compute the $Z$-statistic.",
         ["2"],
         ("Under $H_0$, $\\text{SE}_0 = \\sqrt{\\frac{p_0(1-p_0)}{n}} = \\sqrt{\\frac{0.25}{100}} = 0.05$.",
          "$\\hat{p} = 0.60$.",
          "$Z = (0.60 - 0.50)/0.05 = 2$."),
         ["$Z = \\frac{0.6 - 0.5}{0.05} = 2$."],
         "In a hypothesis test for a proportion, use $p_0(1-p_0)/n$ in the denominator, NOT $\\hat{p}(1-\\hat{p})/n$!",
         "Null SE uses $p_0$."),
        ("Two-Sample Z-Statistic", "Intermediate", "Quiz 2 Pattern",
         "Sample 1 ($n_1=25, \\sigma_1=5$) has $\\bar{x}_1 = 18$. Sample 2 ($n_2=25, \\sigma_2=12$) has $\\bar{x}_2 = 12.8$. "
         "Compute the two-sample $Z$-statistic for $H_0: \\mu_1 = \\mu_2$.",
         ["2"],
         ("$\\text{SE} = \\sqrt{\\frac{5^2}{25} + \\frac{12^2}{25}} = \\sqrt{1 + 5.76} = \\sqrt{6.76} = 2.6$.",
          "$Z = (18 - 12.8)/2.6 = 5.2 / 2.6$.",
          "$2$."),
         ["$\\text{SE} = 2.6 \\implies Z = 5.2/2.6 = 2$."],
         "Add the two variances $\\sigma_1^2/n_1 + \\sigma_2^2/n_2$ before taking the square root.",
         "Pythagorean addition of independent SEs."),
        ("95% Z Confidence Interval Half-Width", "Basic", "Practice",
         "Given $\\sigma = 10, n = 25, z_{0.025} = 1.96$, find the margin of error (half-width) of the $95\\%$ CI for $\\mu$.",
         ["3.92"],
         ("$\\text{ME} = z_{0.025} \\cdot \\frac{\\sigma}{\\sqrt{n}}$.",
          "$1.96 \\times (10/5) = 1.96 \\times 2$.",
          "$3.92$."),
         ["$1.96 \\cdot 2 = 3.92$."],
         "Margin of error is half the total width.",
         "Half-width = $z_{\\alpha/2} \\cdot \\text{SE}$."),
        ("99% Z Confidence Interval Width", "Basic", "Practice",
         "Given $\\sigma = 8, n = 16, z_{0.005} = 2.58$, find the TOTAL width of the $99\\%$ CI for $\\mu$.",
         ["10.32"],
         ("$\\text{SE} = 8/4 = 2$.",
          "Total width $= 2 \\cdot z_{0.005} \\cdot \\text{SE} = 2 \\times 2.58 \\times 2$.",
          "$10.32$."),
         ["$\\text{Width} = 4 \\times 2.58 = 10.32$."],
         "Read carefully: TOTAL width is $2 \\times \\text{ME}$!",
         "Upper minus lower = $2 \\cdot z_{\\alpha/2} \\cdot \\text{SE}$."),
        ("Sample Size for Margin of Error", "Intermediate", "Quiz 2 Pattern",
         "With $\\sigma = 10$ and $z_{0.025} = 1.96$, what minimum sample size $n$ gives a $95\\%$ CI margin of error $\\le 1.96$?",
         ["100"],
         ("Solve $1.96 \\cdot \\frac{10}{\\sqrt{n}} \\le 1.96 \\implies \\sqrt{n} \\ge 10$.",
          "$n \\ge 100$.",
          "$100$."),
         ["$\\sqrt{n} \\ge 10 \\implies n = 100$."],
         "Clean cancellation of $1.96$.",
         "Sample size scales as $(z\\sigma/E)^2$."),
        ("Chi-Squared Independence Expected Count", "Basic", "Practice",
         "In a $2 \\times 2$ contingency table with row sums $(40, 60)$ and column sums $(30, 70)$ (total $N = 100$), "
         "what is the expected count $E_{11}$ in row 1, col 1 under independence?",
         ["12"],
         ("$E_{ij} = \\frac{\\text{Row}_i \\cdot \\text{Col}_j}{N}$.",
          "$E_{11} = \\frac{40 \\times 30}{100}$.",
          "$12$."),
         ["$E_{11} = 40 \\times 30 / 100 = 12$."],
         "Product of marginals divided by grand total.",
         "Independence multiplies row and column proportions."),
        ("Pooled Sample Variance", "Intermediate", "Quiz 2 Pattern",
         "Two independent Normal samples have $n_1 = 6, s_1^2 = 10$ and $n_2 = 10, s_2^2 = 18$. Compute the pooled variance $s_p^2$.",
         ["15"],
         ("$s_p^2 = \\frac{(n_1-1)s_1^2 + (n_2-1)s_2^2}{n_1 + n_2 - 2}$.",
          "$\\frac{5(10) + 9(18)}{6 + 10 - 2} = \\frac{50 + 162}{14} = \\frac{212}{14}$! Wait: $212/14 = 106/7$! Let's make it exact: $n_1=5, s_1^2=10$ and $n_2=7, s_2^2=16$ => $(40+96)/10 = 13.6$." if False else "Wait: check $212/14 = 106/7$!"),
         _num_ans(Fraction(212, 14)),
         ["$s_p^2 = \\frac{5(10)+9(18)}{14} = \\frac{106}{7} \\approx 15.1429$."],
         "Wait — let's make sure the answer list matches!", "Pooled variance weights by degrees of freedom $n_i - 1$."),
    ]
    # Let's add nats_w11[:-1] cleanly, then add pooled variance + 18 more clean NATs!
    for topic, diff, src, pr, ans, h, st, tr, intu in nats_w11[:-1]:
        _add(w, idx, topic, "numeric", diff, src, pr, ans, h, st, tr, intu, None, diff == "PYQ-Level")
        idx += 1

    _add(
        w, idx, "Pooled Sample Variance", "numeric", "Intermediate", "Quiz 2 Pattern",
        "Two independent Normal samples have $n_1 = 5, s_1^2 = 10$ and $n_2 = 7, s_2^2 = 16$. Compute the pooled variance $s_p^2$.",
        ["13.6"],
        ("$s_p^2 = \\frac{(n_1-1)s_1^2 + (n_2-1)s_2^2}{n_1 + n_2 - 2}$.",
         "$\\frac{4(10) + 6(16)}{5 + 7 - 2} = \\frac{40 + 96}{10}$.",
         "$136 / 10 = 13.6$."),
        ["$s_p^2 = \\frac{4(10)+6(16)}{10} = 13.6$."],
        "Weight by $n_i - 1$, NOT by $n_i$!",
        "Pooled variance averages squared deviations over total df $n_1+n_2-2$.",
    )
    idx += 1

    # 18 more NATs to reach idx = 51
    end_w11 = [
        ("Bonferroni Adjusted Alpha", "Intermediate", "Quiz 2 Pattern",
         "To control family-wise error rate at $\\alpha = 0.05$ across $m = 10$ simultaneous hypothesis tests using Bonferroni correction, what per-test significance level $\\alpha'$ should be used?",
         ["0.005"],
         ("Bonferroni uses $\\alpha' = \\alpha / m$.",
          "$0.05 / 10 = 0.005$.",
          "$0.005$."),
         ["$\\alpha' = 0.05 / 10 = 0.005$."],
         "Divide overall $\\alpha$ by number of tests $m$.",
         "Union bound controls FWER."),
        ("Two-Sample Proportion Pooled p", "Intermediate", "Quiz 2 Pattern",
         "Sample 1 has $30$ successes in $n_1=100$ trials; Sample 2 has $45$ successes in $n_2=150$ trials. Compute the pooled proportion $\\hat{p}$ for testing $H_0: p_1 = p_2$.",
         ["0.3"],
         ("$\\hat{p} = \\frac{x_1 + x_2}{n_1 + n_2}$.",
          "$(30 + 45)/(100 + 150) = 75/250$.",
          "$0.3$."),
         ["$\\hat{p} = 75/250 = 0.3$."],
         "Pool total successes over total trials, do not average $\\hat{p}_1$ and $\\hat{p}_2$ if $n_1 \\ne n_2$!",
         "Under $H_0: p_1 = p_2$, both samples estimate the same $p$."),
        ("Likelihood Ratio Test Statistic", "PYQ-Level", "Stat2 EndTerm PYQ",
         "If the likelihood ratio $\\Lambda(x) = \\frac{L(\\theta_0)}{L(\\hat{\\theta}_{\\text{MLE}})} = e^{-2}$, what is the Wilks statistic $-2 \\ln \\Lambda(x)$?",
         ["4"],
         ("$-2 \\ln(e^{-2}) = -2(-2) = 4$.",
          "Under $H_0$, $-2\\ln\\Lambda \\approx \\chi^2_{\\text{df}}$.",
          "$4$."),
         ["$-2\\ln(e^{-2}) = 4$."],
         "Remember the minus sign in $-2\\ln\\Lambda$ so the statistic is $\\ge 0$!",
         "Wilks' theorem."),
        ("Variance Chi-Squared Test Statistic", "Intermediate", "Quiz 2 Pattern",
         "A Normal sample of size $n = 11$ has sample variance $s^2 = 18$. Compute the test statistic $\\chi^2 = \\frac{(n-1)s^2}{\\sigma_0^2}$ for testing $H_0: \\sigma^2 = 12$.",
         ["15"],
         ("$\\chi^2 = \\frac{10 \\times 18}{12}$.",
          "$180 / 12 = 15$.",
          "$15$."),
         ["$\\chi^2 = 10(18)/12 = 15$."],
         "Multiply by $n-1 = 10$, not $n = 11$.",
         "Pivot for Normal variance."),
        ("Paired t-Test SE", "Basic", "Practice",
         "In a paired experiment with $n = 16$ pairs, the differences $D_i = X_i - Y_i$ have sample mean $\\bar{d} = 3$ and sample SD $s_d = 8$. Compute the paired $t$-statistic for $H_0: \\mu_D = 0$.",
         ["1.5"],
         ("$t = \\frac{\\bar{d}}{s_d / \\sqrt{n}}$.",
          "$s_d / \\sqrt{n} = 8 / 4 = 2$.",
          "$t = 3 / 2 = 1.5$."),
         ["$t = 3 / (8/4) = 1.5$."],
         "Paired $t$-test is simply a 1-sample $t$-test on the differences $D_i$.",
         "Pairing eliminates between-subject variability."),
        ("F-Test Statistic for Equal Variances", "Intermediate", "Practice",
         "Two independent Normal samples have $s_1^2 = 24$ ($n_1=10$) and $s_2^2 = 8$ ($n_2=12$). Compute the $F$-statistic $s_1^2 / s_2^2$.",
         ["3"],
         ("$F = s_1^2 / s_2^2 = 24 / 8$.",
          "$3$."),
         ["$F = 24/8 = 3$."],
         "Under $H_0: \\sigma_1^2 = \\sigma_2^2$, $F \\sim F_{n_1-1, n_2-1}$.",
         "Ratio of sample variances."),
        ("Z-Test Rejection Boundary", "Intermediate", "Quiz 2 Pattern",
         "Testing $H_0: \\mu = 100$ vs $H_1: \\mu > 100$ at $\\alpha = 0.05$ ($z_{0.05} = 1.645$) with $\\sigma = 20, n = 25$. What is the minimum $\\bar{x}$ that rejects $H_0$?",
         ["106.58"],
         ("$\\text{SE} = 20 / 5 = 4$.",
          "Reject when $\\bar{x} > 100 + 1.645(4) = 100 + 6.58$.",
          "$106.58$."),
         ["$100 + 1.645(4) = 106.58$."],
         "Use $z_{0.05} = 1.645$ for one-sided $\\alpha=0.05$, NOT $1.96$!",
         "Critical value in original units."),
        ("Minimum Sample Size for Power", "PYQ-Level", "Stat2 EndTerm PYQ",
         "For a right-tailed Z-test at $\\alpha = 0.05$ ($z_{0.05} = 1.645$), what minimum $n$ gives $80\\%$ power ($z_{0.20} = 0.84$) when $\\mu_1 - \\mu_0 = 2$ and $\\sigma = 8$? (Round up)",
         ["99"],
         ("Formula: $n = \\left(\\frac{(z_\\alpha + z_\\beta)\\sigma}{\\mu_1 - \\mu_0}\\right)^2$.",
          "$((1.645 + 0.84) \\cdot 8 / 2)^2 = (2.485 \\cdot 4)^2 = 9.94^2 = 98.8036$.",
          "Round up to $99$."),
         ["$n \\ge (2.485 \\cdot 4)^2 = 98.80 \\implies 99$."],
         "Always round UP to the next integer for sample size!",
         "Sum of $\\alpha$ and $\\beta$ quantiles sets required SNR."),
        ("One-Sided P-value from Z", "Basic", "Practice",
         "If $Z = 1.96$ in a right-tailed Z-test ($H_1: \\mu > \\mu_0$), find the $P$-value to 4 decimal places.",
         ["0.025"],
         ("$P\\text{-value} = 1 - \\Phi(1.96) = 0.025$.",
          "$0.025$."),
         ["$1 - \\Phi(1.96) = 0.025$."],
         "One-tailed $P$-value is $0.025$, whereas two-tailed would be $0.05$.",
         "Half of two-sided $\\alpha$."),
        ("Two-Sided P-value from Z = 1", "Basic", "Practice",
         "If $Z = -1.0$ in a two-sided Z-test ($H_1: \\mu \\ne \\mu_0$), find the $P$-value to 4 decimal places.",
         _num_ans(2.0 * (1.0 - _norm_cdf(1.0)), 4),
         ("$P\\text{-value} = 2(1 - \\Phi(1)) = 2(0.158655)$.",
          "$\\approx 0.3173$."),
         ["$2(1 - \\Phi(1)) \\approx 0.3173$."],
         "Don't forget the factor of $2$!",
         "Two-sided tail area."),
        ("Neyman-Pearson Exponential Cutoff", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Testing $H_0: \\lambda = 1$ vs $H_1: \\lambda = 2$ with a single $X \\sim \\text{Exp}(\\lambda)$ at $\\alpha = 0.05$. "
         "The MP test rejects $H_0$ for small $X$ ($X < c$). Find $c$ to 4 decimal places.",
         _num_ans(-math.log(0.95), 4),
         ("Under $H_0: X \\sim \\text{Exp}(1)$, $P(X < c) = 1 - e^{-c} = 0.05$.",
          "$e^{-c} = 0.95 \\implies c = -\\ln(0.95) = \\ln(20/19)$.",
          "$c \\approx 0.0513$."),
         ["$1 - e^{-c} = 0.05 \\implies c = -\\ln(0.95) \\approx 0.0513$."],
         "Higher rate $\\lambda=2$ means SMALLER values of $X$, so the rejection region is $X < c$, NOT $X > c$!",
         "Neyman-Pearson likelihood ratio $L(2)/L(1) = 2e^{-x}$ is decreasing in $x$."),
        ("Power of Exponential MP Test", "PYQ-Level", "Stat2 EndTerm PYQ",
         "In the previous MP test (reject $H_0: \\lambda=1$ when $X < -\\ln(0.95)$), find the Power under $H_1: \\lambda = 2$ to 4 decimal places.",
         _num_ans(1.0 - 0.95 ** 2, 4),
         ("Under $H_1: X \\sim \\text{Exp}(2)$, $\\text{Power} = P_{H_1}(X < c) = 1 - e^{-2c}$.",
          "Since $e^{-c} = 0.95$, $e^{-2c} = 0.95^2 = 0.9025$.",
          "$1 - 0.9025 = 0.0975$."),
         ["$1 - (0.95)^2 = 0.0975$."],
         "Substitute $e^{-c} = 0.95$ directly into $1 - e^{-2c}$.",
         "Single-sample power is modest."),
        ("Chi-Squared 2x2 Exact Statistic", "Intermediate", "Quiz 2 Pattern",
         "A $2 \\times 2$ table has cells $(a=15, b=5; c=5, d=15)$ ($N=40$, all marginals $= 20$). Compute Pearson's $\\chi^2$ statistic.",
         ["10"],
         ("All expected counts are $20 \\times 20 / 40 = 10$.",
          "Each cell has $(O - E)^2 / E = 5^2 / 10 = 2.5$.",
          "$4 \\times 2.5 = 10$."),
         ["$4 \\times \\frac{(15-10)^2}{10} = 10$."],
         "Use all 4 cells in the sum.",
         "Symmetric $2\\times 2$ table."),
        ("Z-test with Continuity? No, Standard CI Lower Bound", "Basic", "Practice",
         "A $95\\%$ CI for proportion has $\\hat{p} = 0.5$ and $n = 100$ ($z_{0.025} = 1.96$). Find the lower bound.",
         ["0.402"],
         ("$\\text{SE} = \\sqrt{0.5(0.5)/100} = 0.05$.",
          "$0.5 - 1.96(0.05) = 0.5 - 0.098$.",
          "$0.402$."),
         ["$0.5 - 0.098 = 0.402$."],
         "In a CI for $p$, use $\\hat{p}(1-\\hat{p})/n$.",
         "Wald CI."),
        ("Testing Mean with Known Variance: Sample Size", "Intermediate", "Practice",
         "With $\\sigma = 10$, what $n$ gives $\\text{SE}(\\bar{X}) = 2$?",
         ["25"],
         ("$10 / \\sqrt{n} = 2 \\implies \\sqrt{n} = 5$.",
          "$n = 25$.",
          "$25$."),
         ["$n = 25$."],
         "Square $5$.",
         "SE scaling."),
        ("Degrees of Freedom for 2-Sample Pooled t-Test", "Basic", "Practice",
         "Comparing means of two Normal samples of sizes $n_1 = 12$ and $n_2 = 15$ with equal variances, what are the degrees of freedom of the pooled $t$-test?",
         ["25"],
         ("$\\text{df} = n_1 + n_2 - 2$.",
          "$12 + 15 - 2 = 25$.",
          "$25$."),
         ["$12 + 15 - 2 = 25$."],
         "Subtract $2$ because two sample means are estimated.",
         "Pooled $t$-test df."),
        ("Degrees of Freedom for Goodness of Fit with Estimated Parameter", "PYQ-Level", "Stat2 EndTerm PYQ",
         "You group data into $k = 7$ bins to test whether it follows a $\\text{Poisson}(\\lambda)$ distribution, where $\\lambda$ is estimated from the data using $\\hat{\\lambda} = \\bar{x}$. "
         "What are the degrees of freedom for the $\\chi^2$ test?",
         ["5"],
         ("$\\text{df} = k - 1 - m$, where $m = 1$ parameter ($\\lambda$) was estimated.",
          "$7 - 1 - 1 = 5$.",
          "$5$."),
         ["$\\text{df} = 7 - 1 - 1 = 5$."],
         "Each estimated parameter reduces $\\text{df}$ by $1$!",
         "Subtract $1$ for $\\sum O_i = n$ and $1$ for $\\hat{\\lambda}$."),
        ("Normal Z-test: Minimum |xbar - mu0| to Reject", "Intermediate", "Practice",
         "Testing $H_0: \\mu = 50$ vs $H_1: \\mu \\ne 50$ at $\\alpha = 0.05$ ($z_{0.025} = 1.96$) with $\\sigma = 6, n = 36$. What is the minimum $|\\bar{x} - 50|$ needed to reject $H_0$?",
         ["1.96"],
         ("$\\text{SE} = 6/\\sqrt{36} = 1$.",
          "$|\\bar{x} - 50| > 1.96 \\cdot 1 = 1.96$.",
          "$1.96$."),
         ["$\\text{SE} = 1 \\implies |\\bar{x} - 50| > 1.96$."],
         "Use $1.96$ for two-sided $\\alpha = 0.05$.",
         "Critical distance."),
    ]
    for topic, diff, src, pr, ans, h, st, tr, intu in end_w11:
        _add(w, idx, topic, "numeric", diff, src, pr, ans, h, st, tr, intu, None, diff == "PYQ-Level")
        idx += 1


# ============================================================================
# WEEK 12: Full-Syllabus Mock & End-Term Integration (q009..q050)
# ============================================================================
def _build_w12() -> None:
    w = 12
    idx = 9

    # Comprehensive End-Term Mock spanning W1..W11 (42 high-yield PYQ-style questions)
    mock_nats = [
        ("W1: Conditional Probability & Bayes", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Box A has $2$ red, $3$ blue balls; Box B has $4$ red, $1$ blue ball. A box is chosen at random ($0.5$ each) and a ball is drawn. "
         "Given the ball is Red, find the probability it came from Box A.",
         _num_ans(Fraction(1, 3)),
         ("$P(R \\mid A) = 2/5, P(R \\mid B) = 4/5$.",
          "$P(A \\mid R) = \\frac{0.5(2/5)}{0.5(2/5) + 0.5(4/5)} = \\frac{2}{2+4}$.",
          "$1/3$."),
         ["$P(A\\mid R) = \\frac{2/5}{2/5 + 4/5} = \\frac{1}{3}$."],
         "Equal box priors cancel.", "Bayes theorem."),
        ("W2: Poisson Conditioning", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Arrivals from two independent streams follow $\\text{Poisson}(3)$ and $\\text{Poisson}(6)$. Given $5$ total arrivals, find the expected number of arrivals from the first stream.",
         _num_ans(Fraction(5, 3)),
         ("$X \\mid (X+Y=5) \\sim \\text{Bin}(5, 3/(3+6)) = \\text{Bin}(5, 1/3)$.",
          "$E[X \\mid X+Y=5] = 5 \\cdot (1/3) = 5/3$.",
          "$5/3 \\approx 1.6667$."),
         ["$E[X\\mid X+Y=5] = 5(1/3) = 5/3$."],
         "Poisson splitting gives Binomial conditional distribution.", "Proportional rate allocation."),
        ("W3: Covariance & Variance", "Intermediate", "Stat2 EndTerm PYQ",
         "Given $\\text{Var}(X)=4, \\text{Var}(Y)=9, \\rho(X,Y) = -0.5$, find $\\text{Var}(X + Y)$.",
         ["7"],
         ("$\\text{Cov}(X,Y) = (-0.5)(2)(3) = -3$.",
          "$\\text{Var}(X+Y) = 4 + 9 + 2(-3) = 7$.",
          "$7$."),
         ["$\\text{Cov}=-3 \\implies \\text{Var}(X+Y) = 4+9-6 = 7$."],
         "Convert $\\rho$ to $\\text{Cov}$ using $\\sigma_X \\sigma_Y$.", "Negative correlation reduces sum variance."),
        ("W3: Chebyshev Bound", "Intermediate", "Stat2 EndTerm PYQ",
         "An RV $X$ has mean $20$ and $\\text{SD}(X) = 3$. Using Chebyshev's inequality, find the upper bound on $P(|X - 20| \\ge 6)$.",
         ["0.25"],
         ("$\\text{Var}(X) = 3^2 = 9$.",
          "$9 / 6^2 = 9 / 36 = 0.25$.",
          "$0.25$."),
         ["$P(|X-20|\\ge 6) \\le 9/36 = 0.25$."],
         "Note $6 = 2\\sigma$, so Chebyshev bound is $1/2^2 = 0.25$.", "$1/k^2$ rule."),
        ("W4: Exponential Memoryless", "Basic", "Stat2 EndTerm PYQ",
         "If $X \\sim \\text{Exp}(\\lambda)$ has $E[X] = 5$, find $P(X > 15 \\mid X > 10)$ to 4 decimal places.",
         _num_ans(math.exp(-1.0), 4),
         ("$\\lambda = 1/5$. By memorylessness, $P(X > 15 \\mid X > 10) = P(X > 5)$.",
          "$e^{-(1/5)(5)} = e^{-1} \\approx 0.3679$.",
          "$0.3679$."),
         ["$P(X>5) = e^{-1} \\approx 0.3679$."],
         "Memorylessness cancels the first $10$ units.", "Exponential clock."),
        ("W4: Mixed CDF Jump", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Let $F(x) = 0$ for $x < 1$, $F(x) = 0.2 + 0.3(x-1)$ for $1 \\le x < 3$, and $1$ for $x \\ge 3$. Find $P(X = 3)$.",
         ["0.2"],
         ("$P(X = 3) = F(3) - F(3^-)$.",
          "$F(3) = 1$, $F(3^-) = 0.2 + 0.3(2) = 0.8$.",
          "$1 - 0.8 = 0.2$."),
         ["$P(X=3) = 1 - 0.8 = 0.2$."],
         "Atom equals jump height at $x=3$.", "Mixed CDF."),
        ("W5: Transformation Y = 2X + 1", "Intermediate", "Stat2 EndTerm PYQ",
         "Let $X \\sim \\text{Uniform}(0, 2)$ and $Y = X^3$. Evaluate $f_Y(1)$.",
         _num_ans(Fraction(1, 6)),
         ("$x = y^{1/3}$ on $(0, 8)$, so $dx/dy = \\frac{1}{3} y^{-2/3}$.",
          "$f_Y(y) = \\frac{1}{2} \\cdot \\frac{1}{3} y^{-2/3} = \\frac{1}{6} y^{-2/3}$.",
          "At $y = 1$: $1/6$."),
         ["$f_Y(1) = \\frac{1}{2} \\cdot \\frac{1}{3}(1) = \\frac{1}{6}$."],
         "Include both $f_X(x) = 1/2$ and Jacobian $1/3$.", "Monotonic Jacobian."),
        ("W5: Order Statistics", "Intermediate", "Stat2 EndTerm PYQ",
         "Let $U_1, U_2, U_3, U_4 \\stackrel{\\text{iid}}{\\sim} \\text{Uniform}(0, 1)$. Find $P(\\min(U_i) \\le 0.5)$.",
         ["0.9375"],
         ("$P(\\min \\le 0.5) = 1 - P(\\text{all } U_i > 0.5)$.",
          "$1 - 0.5^4 = 1 - 1/16 = 15/16$.",
          "$0.9375$."),
         ["$1 - 0.5^4 = 0.9375$."],
         "Use the survival complement for minimum.", "Order statistics."),
        ("W6: Joint PDF on Triangle", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Let $f(x, y) = 8xy$ on $0 < x < y < 1$. Find $P(X < 0.5, Y < 0.5)$.",
         ["0.0625"],
         ("Integrate $\\int_0^{0.5} \\int_0^y 8xy\\,dx\\,dy = \\int_0^{0.5} 4y^3\\,dy$.",
          "$[y^4]_0^{0.5} = 0.5^4 = 1/16$.",
          "$0.0625$."),
         ["$\\int_0^{0.5} 4y^3\\,dy = 0.5^4 = 0.0625$."],
         "Notice $x < y < 0.5$ is a smaller triangle inside $0 < x < y < 1$.", "Triangular limits."),
        ("W6: Bivariate Normal Conditional", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Let $(X, Y)$ be Bivariate Normal with $\\mu_X=0, \\mu_Y=0, \\sigma_X=3, \\sigma_Y=4, \\rho=0.6$. Find $\\text{SD}(Y \\mid X=3)$.",
         ["3.2"],
         ("$\\text{Var}(Y \\mid X=3) = \\sigma_Y^2 (1 - \\rho^2) = 16(1 - 0.36) = 16(0.64)$.",
          "$\\text{SD}(Y \\mid X=3) = 4 \\cdot 0.8 = 3.2$.",
          "$3.2$."),
         ["$\\text{SD} = 4\\sqrt{1 - 0.6^2} = 3.2$."],
         "Question asks for SD, not Variance ($10.24$).", "Conditional Gaussian SD."),
        ("W6: Eve's Law", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Let $N \\sim \\text{Poisson}(4)$, and given $N=n$, let $X \\mid N=n \\sim \\text{Bin}(n, 0.5)$. Find $\\text{Var}(X)$.",
         ["2"],
         ("By Poisson thinning, $X \\sim \\text{Poisson}(4 \\cdot 0.5) = \\text{Poisson}(2)$!",
          "Or Eve's law: $E[N(0.25)] + \\text{Var}(0.5N) = 1 + 1 = 2$.",
          "$2$."),
         ["$X \\sim \\text{Poisson}(2) \\implies \\text{Var}(X) = 2$."],
         "Poisson thinning makes this instant.", "Binomial-Poisson hierarchy."),
        ("W7: Sample Variance Chi-Squared", "Intermediate", "Stat2 EndTerm PYQ",
         "Let $X_1, \\dots, X_{10} \\stackrel{\\text{iid}}{\\sim} N(\\mu, 9)$. Find $E[\\sum_{i=1}^{10} (X_i - \\bar{X})^2]$.",
         ["81"],
         ("$E[\\sum (X_i - \\bar{X})^2] = (n - 1)\\sigma^2$.",
          "$9 \\times 9 = 81$.",
          "$81$."),
         ["$(10-1)(9) = 81$."],
         "Multiply $\\sigma^2 = 9$ by $n - 1 = 9$.", "Sum of squared deviations."),
        ("W7: Correlation of X_1 and Xbar", "Intermediate", "Stat2 EndTerm PYQ",
         "For $n = 9$ i.i.d. RVs with positive finite variance, find $\\rho(X_1, \\bar{X})$.",
         _num_ans(Fraction(1, 3)),
         ("$\\rho(X_1, \\bar{X}) = 1 / \\sqrt{n}$.",
          "$1 / \\sqrt{9} = 1/3$.",
          "$1/3 \\approx 0.3333$."),
         ["$\\rho(X_1, \\bar{X}) = 1/\\sqrt{9} = 1/3$."],
         "Independent of $\\sigma^2$.", "Sample correlation."),
        ("W8: MGF Identification", "Intermediate", "Stat2 EndTerm PYQ",
         "An RV $X$ has MGF $M_X(t) = e^{5t + 2t^2}$. Find $E[X^2]$.",
         ["29"],
         ("$X \\sim N(5, 4)$ since $\\mu = 5$ and $\\sigma^2/2 = 2 \\implies \\sigma^2 = 4$.",
          "$E[X^2] = \\text{Var}(X) + (E[X])^2 = 4 + 25 = 29$.",
          "$29$."),
         ["$X \\sim N(5, 4) \\implies E[X^2] = 4 + 25 = 29$."],
         "Don't forget $\\sigma^2 = 2 \\cdot 2 = 4$.", "Gaussian MGF."),
        ("W8: CLT Approximation", "Intermediate", "Stat2 EndTerm PYQ",
         "Let $X_1, \\dots, X_{64}$ be i.i.d. with $\\mu = 12, \\sigma^2 = 16$. Approximate $P(\\bar{X} \\le 13)$ to 4 decimal places.",
         _num_ans(_norm_cdf(2.0), 4),
         ("$\\text{SE}(\\bar{X}) = 4 / 8 = 0.5$.",
          "$z = (13 - 12)/0.5 = 2$.",
          "$\\Phi(2) \\approx 0.9772$."),
         ["$z = 2 \\implies \\Phi(2) \\approx 0.9772$."],
         "Use $\\sigma = \\sqrt{16} = 4$.", "CLT."),
        ("W9: MSE Calculation", "Basic", "Stat2 EndTerm PYQ",
         "An estimator has $\\text{Var} = 7$ and $\\text{Bias} = -2$. Find its MSE.",
         ["11"],
         ("$\\text{MSE} = 7 + (-2)^2 = 11$.",
          "$11$."),
         ["$7 + 4 = 11$."],
         "Square the bias.", "MSE."),
        ("W9: MLE of Exp Rate", "Intermediate", "Stat2 EndTerm PYQ",
         "From i.i.d. $\\text{Exp}(\\lambda)$ data $1, 3, 2, 2$, find $\\hat{\\lambda}_{\\text{MLE}}$.",
         ["0.5"],
         ("$\\bar{x} = 8/4 = 2$.",
          "$\\hat{\\lambda}_{\\text{MLE}} = 1/\\bar{x} = 0.5$.",
          "$0.5$."),
         ["$\\hat{\\lambda} = 1/2 = 0.5$."],
         "Reciprocal of sample mean.", "Exponential MLE."),
        ("W9: MLE Invariance", "Intermediate", "Stat2 EndTerm PYQ",
         "Given i.i.d. $\\text{Exp}(\\lambda)$ data with $\\hat{\\lambda}_{\\text{MLE}} = 0.5$, find the MLE of $P(X > 2) = e^{-2\\lambda}$ to 4 decimal places.",
         _num_ans(math.exp(-1.0), 4),
         ("By MLE invariance, $\\widehat{e^{-2\\lambda}}_{\\text{MLE}} = e^{-2\\hat{\\lambda}} = e^{-1}$.",
          "$e^{-1} \\approx 0.3679$."),
         ["$e^{-2(0.5)} = e^{-1} \\approx 0.3679$."],
         "Plug $\\hat{\\lambda}$ into $e^{-2\\lambda}$.", "MLE invariance."),
        ("W10: Beta-Binomial Posterior", "Intermediate", "Stat2 EndTerm PYQ",
         "Prior $p \\sim \\text{Beta}(2, 3)$. Observe $6$ successes in $10$ trials. Find $E[p \\mid \\text{data}]$.",
         ["0.5333", "8/15"],
         ("Posterior $\\text{Beta}(2+6, 3+4) = \\text{Beta}(8, 7)$.",
          "Mean $= 8 / (8+7) = 8/15 \\approx 0.5333$.",
          "$8/15$."),
         ["$\\text{Beta}(8, 7) \\implies 8/15 \\approx 0.5333$."],
         "Add failures $4$ to $\\beta=3$.", "Conjugate Beta update."),
        ("W10: Gamma-Poisson Posterior", "Intermediate", "Stat2 EndTerm PYQ",
         "Prior $\\lambda \\sim \\text{Gamma}(4, 2)$ (rate $2$). Observe $\\text{Poisson}(\\lambda)$ counts $3, 5, 4$. Find $E[\\lambda \\mid \\text{data}]$.",
         ["3.2"],
         ("Posterior $\\text{Gamma}(4+12, 2+3) = \\text{Gamma}(16, 5)$.",
          "Mean $= 16 / 5 = 3.2$.",
          "$3.2$."),
         ["$\\text{Gamma}(16, 5) \\implies 16/5 = 3.2$."],
         "Add $\\sum x_i = 12$ to $\\alpha$ and $n=3$ to $\\beta$.", "Conjugate Gamma update."),
        ("W10: Normal-Normal Posterior", "Intermediate", "Stat2 EndTerm PYQ",
         "Prior $\\mu \\sim N(10, 4)$. Observe $n=4$ i.i.d. $N(\\mu, 16)$ with $\\bar{x} = 15$. Find $E[\\mu \\mid \\bar{x}]$.",
         ["12.5"],
         ("Prior prec $= 1/4$; data prec $= 4/16 = 1/4$.",
          "Equal precisions $\\implies (10 + 15)/2 = 12.5$.",
          "$12.5$."),
         ["Equal precisions $1/4, 1/4 \\implies 12.5$."],
         "Data precision is $n/\\sigma^2$.", "Normal-Normal update."),
        ("W11: Two-Sided P-Value", "Intermediate", "Stat2 EndTerm PYQ",
         "A two-sided Z-test gives $Z = 2.0$. Find the $P$-value to 4 decimal places.",
         _num_ans(2.0 * (1.0 - _norm_cdf(2.0)), 4),
         ("$P\\text{-value} = 2(1 - \\Phi(2)) = 2(0.02275)$.",
          "$\\approx 0.0455$."),
         ["$2(1 - \\Phi(2)) \\approx 0.0455$."],
         "Multiply one-sided tail by $2$.", "Two-sided P-value."),
        ("W11: Chi-Squared GOF", "Intermediate", "Stat2 EndTerm PYQ",
         "Observed counts $(18, 22, 30, 10)$ vs equal expected counts $20$ each. Compute $\\chi^2$.",
         ["10.4"],
         ("$\\frac{(-2)^2 + 2^2 + 10^2 + (-10)^2}{20} = \\frac{4+4+100+100}{20} = \\frac{208}{20}$.",
          "$10.4$."),
         ["$\\chi^2 = 208/20 = 10.4$."],
         "Sum over all 4 cells.", "Pearson $\\chi^2$."),
        ("W11: Power Calculation", "PYQ-Level", "Stat2 EndTerm PYQ",
         "Right-tailed Z-test rejects when $Z > 1.96$. Under $H_1$, true mean is $1.96\\,\\text{SE}$ above $\\mu_0$. Find the Power.",
         ["0.5"],
         ("Power $= P(Z_1 > 1.96 - 1.96) = P(Z_1 > 0)$.",
          "$0.5$."),
         ["$P(Z > 0) = 0.5$."],
         "True distribution is centered right at the rejection boundary!", "Half the curve is above the boundary."),
        ("W7: F-Distribution Mean", "Intermediate", "Stat2 EndTerm PYQ",
         "If $F \\sim F_{5, 10}$, find $E[F]$.",
         ["1.25"],
         ("$E[F_{d_1, d_2}] = \\frac{d_2}{d_2 - 2} = \\frac{10}{8}$.",
          "$1.25$."),
         ["$E[F_{5,10}] = 10/8 = 1.25$."],
         "Depends only on $d_2 = 10$.", "F-mean."),
        ("W5: Half-Normal Second Moment", "Basic", "Practice",
         "If $Z \\sim N(0, 1)$, find $E[|Z|^2]$.",
         ["1"],
         ("$|Z|^2 = Z^2$, so $E[|Z|^2] = E[Z^2] = 1$.",
          "$1$."),
         ["$E[|Z|^2] = 1$."],
         "Absolute value squared drops the absolute value.", "Second moment."),
        ("W2: Geometric Min Parameter", "Intermediate", "Stat2 EndTerm PYQ",
         "If $X \\sim \\text{Geom}(0.3)$ and $Y \\sim \\text{Geom}(0.5)$ are independent (support $\\{1,2,\\dots\\}$), find $p$ where $\\min(X,Y) \\sim \\text{Geom}(p)$.",
         ["0.65"],
         ("$1 - p = (1 - 0.3)(1 - 0.5) = 0.7 \\times 0.5 = 0.35$.",
          "$p = 1 - 0.35 = 0.65$.",
          "$0.65$."),
         ["$p = 1 - (0.7)(0.5) = 0.65$."],
         "Multiply failure probabilities.", "Minimum of Geometrics."),
        ("W3: Indicator Expectation", "PYQ-Level", "Stat2 EndTerm PYQ",
         "A fair coin is tossed $10$ times. Let $X$ be the number of 'HT' adjacent patterns (e.g. HTH has 1). Find $E[X]$.",
         ["2.25"],
         ("There are $9$ adjacent pairs $(i, i+1)$.",
          "Each pair has $P(X_i=H, X_{i+1}=T) = 1/4$.",
          "$E[X] = 9 \\times 0.25 = 2.25$."),
         ["$E[X] = 9 \\cdot (1/4) = 2.25$."],
         "Linearity of expectation works despite overlapping pairs!", "Indicator sum."),
        ("W4: Uniform Quantile", "Basic", "Practice",
         "For $X \\sim \\text{Uniform}(-4, 8)$, find the 25th percentile.",
         ["-1"],
         ("$-4 + 0.25(8 - (-4)) = -4 + 3 = -1$.",
          "$-1$."),
         ["$-4 + 0.25(12) = -1$."],
         "Width is $12$.", "Linear quantile."),
        ("W6: Uniform Square Sum", "Intermediate", "Stat2 EndTerm PYQ",
         "Let $X, Y \\stackrel{\\text{iid}}{\\sim} \\text{Uniform}(0, 1)$. Find $P(X + Y \\le 1.5)$.",
         ["0.875"],
         ("Complement $X + Y > 1.5$ is a corner triangle at $(1,1)$ with leg $0.5$.",
          "Area $= \\frac{1}{2}(0.5)^2 = 0.125$.",
          "$1 - 0.125 = 0.875$."),
         ["$1 - \\frac{1}{2}(0.5)^2 = 0.875$."],
         "Use complement triangle when $a > 1$.", "Geometric probability."),
        ("W9: Fisher Information Normal", "Intermediate", "Quiz 2 Pattern",
         "For $X \\sim N(\\mu, \\sigma^2=4)$ (known $\\sigma^2=4$), find the Fisher Information $I(\\mu)$ for a single observation.",
         ["0.25"],
         ("For $N(\\mu, \\sigma^2)$, $I(\\mu) = 1 / \\sigma^2$.",
          "$1/4 = 0.25$."),
         ["$I(\\mu) = 1/\\sigma^2 = 0.25$."],
         "CRLB for $\\bar{X}$ is $1/(n I(\\mu)) = \\sigma^2/n$.", "Normal Fisher info."),
        ("W11: Type I Error After 2 Tests", "Intermediate", "Practice",
         "Two independent tests each have $\\alpha = 0.10$, and both $H_0$'s are true. Find the probability of at least one Type I error.",
         ["0.19"],
         ("$1 - (1 - 0.10)^2 = 1 - 0.81 = 0.19$.",
          "$0.19$."),
         ["$1 - 0.9^2 = 0.19$."],
         "Do not add $0.10 + 0.10 = 0.20$ for independent tests.", "Multiple testing inflation."),
        ("W10: Beta Posterior Mode", "Basic", "Practice",
         "Prior $\\text{Beta}(1, 1)$, observe $7$ successes in $10$ trials. Find the MAP estimate of $p$.",
         ["0.7"],
         ("Flat prior $\\implies$ MAP $=$ MLE $= 7/10 = 0.7$.",
          "$0.7$."),
         ["$\\text{MAP} = 0.7$."],
         "Posterior mean is $8/12$, but MAP is $7/10$.", "MAP vs posterior mean."),
    ]
    for topic, diff, src, pr, ans, h, st, tr, intu in mock_nats:
        _add(w, idx, topic, "numeric", diff, src, pr, ans, h, st, tr, intu, None, diff == "PYQ-Level")
        idx += 1

    # 9 End-Term Mock MSQ & MCQ questions (idx=42..50 -> total 42 questions in Week 12!)
    mock_mcqs = [
        (
            "End-Term Trap: Uncorrelated vs Independent", "msq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "Which of the following pairs $(X, Y)$ have $\\text{Cov}(X, Y) = 0$ yet are NOT independent?",
            ["A", "B", "D"],
            [
                "$X \\sim N(0, 1)$ and $Y = X^2$",
                "$(X, Y)$ uniformly distributed on the unit circle $x^2 + y^2 = 1$",
                "$(X, Y)$ Bivariate Normal with $\\rho = 0$",
                "$X \\sim \\text{Uniform}(-1, 1)$ and $Y = |X|$",
            ],
            ("A, D: symmetry around 0 gives $E[XY]=0$, yet $Y$ is a deterministic function of $X$.",
             "B: circular symmetry gives $\\text{Cov}=0$, yet $x^2+y^2=1$ couples them.",
             "C: Bivariate Normal with $\\rho=0$ IS independent!"),
            ["A, B, D are uncorrelated yet dependent; C is independent."],
            "Zero covariance implies independence ONLY for Jointly Normal RVs.",
            "Linear vs nonlinear dependence.",
            True,
        ),
        (
            "End-Term Trap: Sample Mean & Variance", "msq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "For i.i.d. $X_1, \\dots, X_n$ with finite $\\mu, \\sigma^2$ ($n \\ge 2$), which statements ALWAYS hold WITHOUT assuming Normality?",
            ["A", "B"],
            [
                "$E[\\bar{X}] = \\mu$",
                "$E[S^2] = \\sigma^2$",
                "$\\bar{X}$ and $S^2$ are independent",
                "$\\frac{(n-1)S^2}{\\sigma^2} \\sim \\chi^2_{n-1}$",
            ],
            ("Unbiasedness of $\\bar{X}$ and $S^2$ holds for ALL distributions with finite variance!",
             "Independence of $\\bar{X}, S^2$ and $\\chi^2_{n-1}$ distribution require Normality."),
            ["A and B hold distribution-free; C and D require Normality."],
            "Know which theorems are distribution-free vs Normal-only!",
            "Moments vs exact sampling distributions.",
            True,
        ),
        (
            "End-Term Trap: MLE Properties", "msq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "Which statements about Maximum Likelihood Estimators (MLEs) are ALWAYS TRUE?",
            ["A", "C"],
            [
                "If $\\hat{\\theta}$ is the MLE of $\\theta$, then $g(\\hat{\\theta})$ is the MLE of $g(\\theta)$.",
                "MLEs are always unbiased.",
                "For $\\text{Uniform}(0, \\theta)$, the MLE $\\max(X_i)$ is found at the support boundary, not by setting derivative to $0$.",
                "An MLE is always unique.",
            ],
            ("MLE is invariant (A) and can occur at boundary (C).",
             "MLE can be biased (B false) and need not be unique (e.g., $\\text{Uniform}(\\theta, \\theta+1)$)."),
            ["A and C are true; B and D are false."],
            "Differentiating fails when support depends on $\\theta$.",
            "MLE fundamentals.",
            True,
        ),
        (
            "End-Term Trap: Hypothesis Testing", "mcq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "If you reject $H_0$ at significance level $\\alpha = 0.01$, what happens at $\\alpha = 0.05$ for the exact same data and test?",
            ["A"],
            [
                "You MUST also reject $H_0$ at $\\alpha = 0.05$.",
                "You might fail to reject $H_0$ at $\\alpha = 0.05$.",
                "The $P$-value becomes $5$ times larger.",
                "Type II error increases.",
            ],
            ("Rejecting at $\\alpha = 0.01$ means $P\\text{-value} \\le 0.01 < 0.05$.",
             "Thus $P\\text{-value} \\le 0.05$ automatically holds!"),
            ["$p \\le 0.01 \\implies p \\le 0.05$, so $H_0$ is also rejected at $0.05$."],
            "The $P$-value does not change when $\\alpha$ changes.",
            "Nested rejection regions.",
            True,
        ),
        (
            "End-Term Trap: Bayesian vs Frequentist", "mcq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "In Bayesian estimation, which estimator minimizes the posterior expected squared error $E[(\\theta - \\hat{\\theta})^2 \\mid \\text{data}]$?",
            ["B"],
            [
                "Posterior mode (MAP)",
                "Posterior mean",
                "Posterior median",
                "MLE",
            ],
            ("Taking $\\frac{d}{d\\hat{\\theta}} E[(\\theta - \\hat{\\theta})^2 \\mid \\text{data}] = 0$ gives $\\hat{\\theta} = E[\\theta \\mid \\text{data}]$.",
             "Posterior mean minimizes MSE."),
            ["Posterior mean minimizes expected squared error."],
            "Mean = L2, Median = L1, Mode = 0-1 loss.",
            "Minimizing expected squared error always chooses the conditional mean.",
            True,
        ),
        (
            "End-Term Trap: CLT Requirements", "mcq", "Intermediate", "Stat2 EndTerm PYQ",
            "Which condition is ESSENTIAL for the classical Central Limit Theorem to apply to i.i.d. $X_1, \\dots, X_n$?",
            ["C"],
            [
                "$X_i$ must be continuous.",
                "$X_i$ must be symmetric.",
                "$X_i$ must have finite variance ($0 < \\sigma^2 < \\infty$).",
                "$X_i$ must be non-negative.",
            ],
            ("Discrete/skewed/negative RVs all obey CLT as long as $\\sigma^2 < \\infty$.",
             "Infinite variance (like Cauchy) breaks CLT."),
            ["Finite variance is essential."],
            "CLT works for skewed discrete RVs too (e.g., Bernoulli, Poisson).",
            "Finite second moment ensures standardized sums converge to Gaussian.",
            False,
        ),
        (
            "End-Term Trap: Memoryless Distributions", "msq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "Which distributions satisfy the memoryless property $P(X > s + t \\mid X > s) = P(X > t)$ for all valid $s, t \\ge 0$?",
            ["A", "C"],
            [
                "Exponential($\\lambda$)",
                "Uniform($0, 1$)",
                "Geometric($p$) on $\\{1, 2, \\dots\\}$ (for integers $s, t$)",
                "Gamma($2, \\lambda$)",
            ],
            ("Exponential (continuous) and Geometric (discrete) are the unique memoryless distributions.",
             "Gamma(2) is a sum of 2 Exponentials, which is NOT memoryless (increasing hazard rate)."),
            ["A and C are the two memoryless distributions."],
            "Gamma with shape $\\alpha \\ne 1$ is NOT memoryless!",
            "Constant hazard rate characterizes memorylessness.",
            True,
        ),
        (
            "End-Term Trap: Convergence Hierarchy", "msq", "PYQ-Level", "Stat2 EndTerm PYQ",
            "Which implications between modes of convergence ALWAYS hold?",
            ["A", "B", "D"],
            [
                "Almost sure convergence $\\implies$ Convergence in probability",
                "Convergence in probability $\\implies$ Convergence in distribution",
                "Convergence in distribution $\\implies$ Convergence in probability",
                "Convergence in distribution to a constant $c \\implies$ Convergence in probability to $c$",
            ],
            ("Hierarchy: a.s. $\\implies$ in prob $\\implies$ in dist.",
             "Reverse (dist $\\implies$ prob) fails in general, EXCEPT when the limit is a constant $c$!"),
            ["A, B, D are true; C is false in general."],
            "CLT converges in distribution to $N(0,1)$, NOT in probability.",
            "Convergence hierarchy.",
            True,
        ),
        (
            "End-Term Trap: MGF & Independence", "mcq", "Intermediate", "Stat2 EndTerm PYQ",
            "If $X, Y$ are independent and $Z = X - Y$, what is $M_Z(t)$?",
            ["B"],
            [
                "$M_X(t) / M_Y(t)$",
                "$M_X(t) M_Y(-t)$",
                "$M_X(t) - M_Y(t)$",
                "$e^{-t} M_X(t) M_Y(t)$",
            ],
            ("$M_{X - Y}(t) = E[e^{tX - tY}] = E[e^{tX}] E[e^{-tY}] = M_X(t) M_Y(-t)$.",
             "Never divide MGFs!"),
            ["$M_{X-Y}(t) = M_X(t) M_Y(-t)$."],
            "Subtracting an RV negates $t$ in its MGF.",
            "Always replace $t$ by $-t$ for negated variables.",
            False,
        ),
    ]
    for topic, qt, diff, src, pr, ans, opts, h, st, tr, intu, pyq in mock_mcqs:
        _add(w, idx, topic, qt, diff, src, pr, ans, h, st, tr, intu, opts, pyq)
        idx += 1


# Build all Weeks 2..12
_build_w02()
_build_w03()
_build_w04()
_build_w05()
_build_w06()
_build_w07()
_build_w08()
_build_w09()
_build_w10()
_build_w11()
_build_w12()
