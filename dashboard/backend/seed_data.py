"""
Seed script: inserts courses, weeks, questions, and flashcards.
Run once: python seed_data.py
Idempotent — skips rows that already exist.
"""
import json
import sys
import os
from datetime import date

# Ensure the backend dir is on the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database import engine, SessionLocal, Base
from models import Course, Week, Question, Flashcard

Base.metadata.create_all(bind=engine)
db = SessionLocal()


def upsert(model, pk_field, pk_value, **kwargs):
    obj = db.query(model).filter(getattr(model, pk_field) == pk_value).first()
    if obj is None:
        obj = model(**{pk_field: pk_value}, **kwargs)
        db.add(obj)
    return obj


# ── COURSES ──────────────────────────────────────────────────────────────────
upsert(Course, "id", "maths2",
       title="Mathematics II",
       description="Linear Algebra, Vectors, Matrices, Eigenvalues, Multivariable Calculus",
       accent_color="#818cf8")

upsert(Course, "id", "stats2",
       title="Statistics II",
       description="Joint Distributions, Marginal & Conditional Distributions, Expectation, Covariance, Continuous RVs",
       accent_color="#22d3ee")

db.commit()

# ── WEEKS — maths2 ───────────────────────────────────────────────────────────
# Titles mirror content_pack.WEEKS (the single source of truth): Weeks 1-8 are
# verbatim from the official IITM lecture lists, Weeks 9-12 consolidate the
# same syllabus at exam / PYQ difficulty.
maths2_weeks_data = [
    (1,  "Vectors, Matrices, Linear Systems & Determinants",                          "Quiz 1"),
    (2,  "Determinants, Cramer's Rule, Echelon Form & Gaussian Elimination",          "Quiz 1"),
    (3,  "Vector Spaces, Linear Dependence & Independence",                           "Quiz 1"),
    (4,  "Basis, Rank & Dimension",                                                   "Quiz 1"),
    (5,  "Null Space, Nullity & Linear Mappings",                                     "Quiz 2"),
    (6,  "Linear Transformations, Image & Kernel",                                    "Quiz 2"),
    (7,  "Equivalence, Similarity, Affine Spaces, Inner Products & Norms",            "Quiz 2"),
    (8,  "Orthogonality, Orthonormal Bases, Projections & Gram-Schmidt",              "Quiz 2"),
    (9,  "PYQ Drill - Vectors, Matrices & Systems (Weeks 1-2)",                       "End Term"),
    (10, "PYQ Drill - Vector Spaces, Basis & Rank (Weeks 3-4)",                       "End Term"),
    (11, "PYQ Drill - Linear Maps, Inner Products & Orthogonality (Weeks 5-8)",       "End Term"),
    (12, "Full-Syllabus Mock & Final Revision",                                       "End Term"),
]

maths2_week_objs = {}
for wnum, wtitle, ephase in maths2_weeks_data:
    existing = db.query(Week).filter(Week.course_id == "maths2", Week.week_number == wnum).first()
    if existing is None:
        w = Week(course_id="maths2", week_number=wnum, title=wtitle, exam_phase=ephase)
        db.add(w)
        db.flush()
    else:
        w = existing
        w.title = wtitle
        w.exam_phase = ephase
    maths2_week_objs[wnum] = w

db.commit()
# refresh to get IDs
for wnum in maths2_week_objs:
    maths2_week_objs[wnum] = db.query(Week).filter(Week.course_id == "maths2", Week.week_number == wnum).first()

# ── WEEKS — stats2 ───────────────────────────────────────────────────────────
stats2_weeks_data = [
    (1,  "Joint, Marginal & Conditional Distributions",                        "Quiz 1"),
    (2,  "Independence & Functions of Random Variables",                       "Quiz 1"),
    (3,  "Expectation, Variance, Covariance, Correlation & Bounds",            "Quiz 1"),
    (4,  "CDF, Continuous Random Variables, PDF & Common Distributions",       "Quiz 1"),
    (5,  "Functions & Expectation of Continuous RVs; Joint Distributions",     "Quiz 2"),
    (6,  "Jointly Continuous RVs, Marginal & Conditional Densities",           "Quiz 2"),
    (7,  "Statistics from i.i.d. Samples & Sums of Independent RVs",           "Quiz 2"),
    (8,  "Moment Generating Functions, CLT & Normal Sampling",                 "Quiz 2"),
    (9,  "PYQ Drill - Joint, Conditional & Independence (Weeks 1-2)",          "End Term"),
    (10, "PYQ Drill - Expectation, Variance & Continuous RVs (Weeks 3-4)",     "End Term"),
    (11, "PYQ Drill - Joint Densities, Sampling & CLT (Weeks 5-8)",            "End Term"),
    (12, "Full-Syllabus Mock & Final Revision",                                "End Term"),
]

stats2_week_objs = {}
for wnum, wtitle, ephase in stats2_weeks_data:
    existing = db.query(Week).filter(Week.course_id == "stats2", Week.week_number == wnum).first()
    if existing is None:
        w = Week(course_id="stats2", week_number=wnum, title=wtitle, exam_phase=ephase)
        db.add(w)
        db.flush()
    else:
        w = existing
        w.title = wtitle
        w.exam_phase = ephase
    stats2_week_objs[wnum] = w

db.commit()
for wnum in stats2_week_objs:
    stats2_week_objs[wnum] = db.query(Week).filter(Week.course_id == "stats2", Week.week_number == wnum).first()


# ── HELPER ────────────────────────────────────────────────────────────────────
def add_question(qid, week_id, qtype, difficulty, source, prompt,
                 accepted_answers, hint_1, hint_2, hint_3, solution_steps,
                 trap=None, geometric_intuition=None, is_pyq=False,
                 options=None, topic_id=None):
    if db.query(Question).filter(Question.id == qid).first():
        return
    q = Question(
        id=qid,
        week_id=week_id,
        topic_id=topic_id,
        question_type=qtype,
        difficulty=difficulty,
        source=source,
        prompt=prompt,
        accepted_answers_json=json.dumps(accepted_answers),
        hint_1_concept=hint_1,
        hint_2_formula=hint_2,
        hint_3_setup=hint_3,
        solution_steps_json=json.dumps(solution_steps),
        trap_warning=trap,
        geometric_intuition=geometric_intuition,
        is_pyq=is_pyq,
        options_json=json.dumps(options) if options else None,
    )
    db.add(q)


def add_flashcard(fcid, week_id, concept_name, formula_latex, key_insight, exam_tip=None):
    if db.query(Flashcard).filter(Flashcard.id == fcid).first():
        return
    fc = Flashcard(
        id=fcid,
        week_id=week_id,
        concept_name=concept_name,
        formula_latex=formula_latex,
        key_insight=key_insight,
        exam_tip=exam_tip,
        sm2_ease_factor=2.5,
        sm2_interval_days=1,
        sm2_repetition=0,
        next_review_date=date.today(),
    )
    db.add(fc)


# ── MATHS2 WEEK 1 QUESTIONS ───────────────────────────────────────────────────
m2w1 = maths2_week_objs[1].id

add_question(
    "m2-w01-q001", m2w1, "numeric", "Basic", "Concept Check",
    r"Find the magnitude of $\vec{v} = (3, 4)$.",
    ["5", "5.0"],
    r"This tests the magnitude (length) formula of a 2D vector.",
    r"$\|\vec{v}\| = \sqrt{v_1^2 + v_2^2}$",
    r"Substitute: $\sqrt{3^2 + 4^2} = \sqrt{9 + 16} = \sqrt{25}$",
    [r"Identify $v_1 = 3, v_2 = 4$",
     r"Apply: $\|\vec{v}\| = \sqrt{3^2 + 4^2} = \sqrt{25} = 5$"],
    trap=r"Do NOT add the components directly (3 + 4 = 7). You must square each component first.",
    geometric_intuition=r"The magnitude is literally the length of the arrow drawn in 2D space from origin (0,0) to point (3,4). By Pythagoras, that diagonal length is 5.",
    is_pyq=False,
)

add_question(
    "m2-w01-q002", m2w1, "numeric", "Basic", "Concept Check",
    r"Let $\vec{u} = (1, 2, -2)$. Find $\|\vec{u}\|$.",
    ["3", "3.0"],
    r"Magnitude formula extended to 3 dimensions.",
    r"$\|\vec{u}\| = \sqrt{u_1^2 + u_2^2 + u_3^2}$",
    r"Compute $\sqrt{1^2 + 2^2 + (-2)^2} = \sqrt{1 + 4 + 4}$",
    [r"$\|\vec{u}\| = \sqrt{1 + 4 + 4} = \sqrt{9} = 3$"],
    trap=r"$(-2)^2 = +4$, NOT $-4$. Squaring always gives a positive value.",
    geometric_intuition=r"A vector of length 3 in 3D space. Imagine a straight stick from origin to point (1,2,-2) measuring exactly 3 units.",
    is_pyq=False,
)

add_question(
    "m2-w01-q003", m2w1, "numeric", "Intermediate", "Concept Check",
    r"Find $\vec{u} \cdot \vec{v}$ where $\vec{u} = (2, -1, 3)$ and $\vec{v} = (4, 2, -1)$.",
    ["3", "3.0"],
    r"This is a dot product (scalar product) question.",
    r"$\vec{u} \cdot \vec{v} = u_1 v_1 + u_2 v_2 + u_3 v_3$",
    r"Multiply component-wise: $(2)(4) + (-1)(2) + (3)(-1)$",
    [r"$(2)(4) = 8$", r"$(-1)(2) = -2$", r"$(3)(-1) = -3$", r"Sum: $8 - 2 - 3 = 3$"],
    trap=r"Be careful with signs. $(-1)(2) = -2$ and $(3)(-1) = -3$. Arithmetic slips here are the most common mistake.",
    geometric_intuition=r"The dot product measures 'how much two vectors point in the same direction.' A result of 3 (positive) means they lean in a generally similar direction.",
    is_pyq=False,
)

add_question(
    "m2-w01-q004", m2w1, "numeric", "Intermediate", "Concept Check",
    r"Let $\vec{v} = (3, 4)$ and $\vec{w} = (1, k)$. If $\vec{v} \perp \vec{w}$, find $k$.",
    ["-3/4", "-0.75"],
    r"Perpendicular (orthogonal) vectors have a special dot product property.",
    r"$\vec{v} \perp \vec{w} \iff \vec{v} \cdot \vec{w} = 0$",
    r"Set up: $(3)(1) + (4)(k) = 0$. Solve for $k$.",
    [r"Set $\vec{v} \cdot \vec{w} = 0$: $(3)(1) + (4)(k) = 0$",
     r"$3 + 4k = 0$",
     r"$k = -\frac{3}{4}$"],
    trap=r"Do NOT confuse orthogonality ($\vec{v} \cdot \vec{w} = 0$) with collinearity. Two vectors are collinear if one is a scalar multiple of the other.",
    geometric_intuition=r"When two vectors are perpendicular, the angle between them is exactly 90°. This forces $\cos 90° = 0$ in the dot product formula, making the entire product zero.",
    is_pyq=False,
)

add_question(
    "m2-w01-q005", m2w1, "numeric", "PYQ-Level", "Maths 2 Sept 2025 FN",
    r"Find the scalar projection of $\vec{u} = (2, -1, 3)$ onto $\vec{v} = (1, 2, 0)$.",
    ["0", "0.0"],
    r"Scalar projection formula uses the dot product and magnitude of the onto-vector.",
    r"$\text{scal}_{\vec{v}}(\vec{u}) = \frac{\vec{u} \cdot \vec{v}}{\|\vec{v}\|}$",
    r"First compute $\vec{u} \cdot \vec{v} = (2)(1) + (-1)(2) + (3)(0)$",
    [r"$\vec{u} \cdot \vec{v} = 2 - 2 + 0 = 0$",
     r"Since dot product is 0, vectors are orthogonal",
     r"Scalar projection $= \frac{0}{\sqrt{1+4+0}} = 0$"],
    trap=r"When the dot product is 0, the projection is immediately 0. You do NOT need to calculate the magnitude of v. This is an exam time-saver.",
    geometric_intuition=r"Scalar projection measures how much of u falls along v. If u and v are perpendicular, none of u falls along v—the shadow is zero.",
    is_pyq=True,
)

add_question(
    "m2-w01-q006", m2w1, "mcq", "PYQ-Level", "Maths 2 Jan 2026 FN",
    r"Which of the following is a unit vector parallel to $\vec{v} = (0, 3, -4)$?",
    ["D"],
    r"Unit vector means magnitude = 1. Parallel means same or opposite direction.",
    r"First find the unit vector: $\hat{v} = \frac{\vec{v}}{\|\vec{v}\|}$. Both $+\hat{v}$ and $-\hat{v}$ are unit vectors parallel to $\vec{v}$.",
    r"$\|\vec{v}\| = \sqrt{0 + 9 + 16} = 5$. So $\hat{v} = (0, 3/5, -4/5)$.",
    [r"$\|\vec{v}\| = \sqrt{0^2 + 3^2 + (-4)^2} = \sqrt{25} = 5$",
     r"Unit vector A: $(0, 3/5, -4/5) = \hat{v}$ ✓",
     r"Unit vector C: $(0, -3/5, 4/5) = -\hat{v}$ ✓ (anti-parallel is also parallel)",
     r"Answer: D (Both A and C are valid unit vectors parallel to v)"],
    trap=r"Many students choose only A and forget that the negative of a unit vector (-v̂) is also a unit vector parallel (antiparallel) to v. IITM MSQs test this exact trap.",
    geometric_intuition=r"Parallel means same line of action. Both forward and backward along a line count as parallel—just different orientations.",
    is_pyq=True,
    options=[r"A: $(0, 3/5, -4/5)$", r"B: $(0, 3, -4)$", r"C: $(0, -3/5, 4/5)$", r"D: Both A and C"],
)

add_question(
    "m2-w01-q007", m2w1, "numeric", "PYQ-Level", "Maths 2 Jan 2026 AN",
    r"Find the angle (in degrees) between vectors $\vec{a} = (1, 0, 0)$ and $\vec{b} = (1, 1, 0)$.",
    ["45", "45.0"],
    r"Use the angle formula involving dot product and magnitudes.",
    r"$\cos\theta = \frac{\vec{a} \cdot \vec{b}}{\|\vec{a}\|\|\vec{b}\|}$",
    r"$\vec{a}\cdot\vec{b}=1$, $\|\vec{a}\|=1$, $\|\vec{b}\|=\sqrt{2}$. So $\cos\theta = \frac{1}{\sqrt{2}}$.",
    [r"$\vec{a}\cdot\vec{b} = (1)(1)+(0)(1)+(0)(0) = 1$",
     r"$\|\vec{a}\| = 1$, $\|\vec{b}\| = \sqrt{1+1+0} = \sqrt{2}$",
     r"$\cos\theta = \frac{1}{1 \cdot \sqrt{2}} = \frac{1}{\sqrt{2}}$",
     r"$\theta = \cos^{-1}\left(\frac{1}{\sqrt{2}}\right) = 45°$"],
    trap=r"Remember to convert from radians to degrees if needed. $\cos^{-1}(1/\sqrt{2}) = \pi/4$ rad $= 45°$.",
    geometric_intuition=r"Vector a points purely along the x-axis. Vector b points diagonally at equal angles to x and y. The 45° angle is geometrically intuitive as the diagonal bisector.",
    is_pyq=True,
)

add_question(
    "m2-w01-q008", m2w1, "numeric", "PYQ-Level", "Maths 2 Sept 2025 AN",
    r"Given $A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ and $B = \begin{pmatrix} 0 & 1 \\ -1 & 2 \end{pmatrix}$, find the $(1,2)$ entry (row 1, col 2) of $AB$.",
    ["5", "5.0"],
    r"Matrix multiplication: each entry $(AB)_{ij}$ is the dot product of row $i$ of $A$ with column $j$ of $B$.",
    r"$(AB)_{12} = \text{Row 1 of A} \cdot \text{Column 2 of B} = (1,2) \cdot (1,2)$",
    r"$(1)(1) + (2)(2) = 1 + 4 = 5$",
    [r"Row 1 of A: $(1, 2)$",
     r"Column 2 of B: $(1, 2)$",
     r"$(AB)_{12} = (1)(1) + (2)(2) = 1 + 4 = 5$"],
    trap=r"Matrix multiplication is NOT element-wise. You multiply entire rows by entire columns. Also, $AB \neq BA$ in general for matrices.",
    geometric_intuition=r"Matrix multiplication composes two linear transformations. The entry $(AB)_{12}$ captures how the x-direction of B's transformation gets projected onto the y-direction by A.",
    is_pyq=True,
)

# ── STATS2 WEEK 1 QUESTIONS ───────────────────────────────────────────────────
s2w1 = stats2_week_objs[1].id

add_question(
    "s2-w01-q001", s2w1, "numeric", "Basic", "Concept Check",
    r"A joint PMF is given: $P(X=0,Y=0)=0.1$, $P(X=0,Y=1)=0.2$, $P(X=1,Y=0)=0.3$, $P(X=1,Y=1)=0.4$. Find $P(X=0)$.",
    ["0.3", "3/10"],
    r"P(X=0) is the marginal probability — sum over all values of Y.",
    r"$P(X=x) = \sum_{y} P(X=x, Y=y)$",
    r"$P(X=0) = P(X=0, Y=0) + P(X=0, Y=1) = 0.1 + 0.2$",
    [r"$P(X=0) = P(X=0,Y=0) + P(X=0,Y=1)$", r"$= 0.1 + 0.2 = 0.3$"],
    trap=r"Marginal probability sums the joint PMF over ALL values of the other variable. Never pick just one joint cell as the marginal.",
    geometric_intuition=r"Think of the joint PMF as a 2D table. The marginal P(X=0) is the sum of the entire first row of the table.",
    is_pyq=False,
)

add_question(
    "s2-w01-q002", s2w1, "numeric", "Basic", "Concept Check",
    r"Using the same PMF, find $P(Y=1)$.",
    ["0.6", "3/5"],
    r"Marginal of Y: sum over all values of X.",
    r"$P(Y=y) = \sum_{x} P(X=x, Y=y)$",
    r"$P(Y=1) = P(X=0,Y=1) + P(X=1,Y=1) = 0.2 + 0.4$",
    [r"$P(Y=1) = P(X=0,Y=1) + P(X=1,Y=1)$", r"$= 0.2 + 0.4 = 0.6$"],
    trap=r"Sum the COLUMN for Y=1 (over all X values), not any individual joint cell.",
    geometric_intuition=r"P(Y=1) is the column-sum in the joint PMF table corresponding to Y=1.",
    is_pyq=False,
)

add_question(
    "s2-w01-q003", s2w1, "msq", "Intermediate", "Stats 2 Quiz 1 Jan 2026",
    r"Given joint PMF: $P(0,0)=0.1$, $P(0,1)=0.2$, $P(1,0)=0.3$, $P(1,1)=0.4$. Which of the following statements are TRUE?",
    ["A", "D"],
    r"Check each statement one by one using the joint PMF table.",
    r"For independence: Check if $P(x,y)=P(X=x)\cdot P(Y=y)$ for ALL $(x,y)$ pairs.",
    r"Compute marginals: $P(X=0)=0.3$, $P(X=1)=0.7$, $P(Y=0)=0.4$, $P(Y=1)=0.6$.",
    [r"A: $P(X=0)=0.1+0.2=0.3$ ✓",
     r"B: Independence check: $P(0,0)=0.1$ vs $P(X=0)P(Y=0)=0.3\times0.4=0.12 \neq 0.1$ ✗ (Dependent!)",
     r"C: $P(1,1)=0.4$ vs $P(X=1)P(Y=1)=0.7\times0.6=0.42 \neq 0.4$ ✗ (Also false)",
     r"D: Probabilities always sum to 1 ✓",
     r"Correct answers: A and D only."],
    trap=r"Independence must hold for ALL (x,y) pairs. If even one pair fails, X and Y are dependent. Always check at least 2 pairs before concluding independence.",
    geometric_intuition=r"If X and Y are independent, the joint PMF table entries equal the product of their row and column marginals everywhere — like a multiplication table. Here it doesn't match, so they're dependent.",
    is_pyq=True,
    options=[r"A: $P(X=0)=0.3$", r"B: $X$ and $Y$ are independent",
             r"C: $P(X=1,Y=1)=P(X=1) \cdot P(Y=1)$", r"D: $\sum \sum P(x,y) = 1$"],
)

add_question(
    "s2-w01-q004", s2w1, "numeric", "Intermediate", "Concept Check",
    r"Find $E[X]$ where $P(X=0)=0.3$ and $P(X=1)=0.7$.",
    ["0.7", "7/10"],
    r"Expected value of a discrete RV: weighted average of values by their probabilities.",
    r"$E[X] = \sum_x x \cdot P(X=x)$",
    r"$E[X] = (0)(0.3) + (1)(0.7)$",
    [r"$E[X] = 0 \times 0.3 + 1 \times 0.7 = 0 + 0.7 = 0.7$"],
    trap=r"Many students confuse E[X] with the most probable value (mode). E[X] = 0.7 does not mean X takes value 0.7; it is the long-run average.",
    geometric_intuition=r"Expected value is the 'balance point' or center of mass of the probability distribution.",
    is_pyq=False,
)

add_question(
    "s2-w01-q005", s2w1, "numeric", "Intermediate", "Concept Check",
    r"Find $E[XY]$ using the joint PMF: $P(0,0)=0.1$, $P(0,1)=0.2$, $P(1,0)=0.3$, $P(1,1)=0.4$.",
    ["0.4", "2/5"],
    r"$E[XY]$ is the expected value of the product, computed directly from the joint distribution.",
    r"$E[XY] = \sum_x \sum_y xy \cdot P(X=x, Y=y)$",
    r"Only the term where both $x=1$ AND $y=1$ contributes (since $xy=0$ whenever $x=0$ or $y=0$).",
    [r"$E[XY] = (0)(0)(0.1) + (0)(1)(0.2) + (1)(0)(0.3) + (1)(1)(0.4)$",
     r"$= 0 + 0 + 0 + 0.4 = 0.4$"],
    trap=r"Only the (1,1) cell contributes because all other combinations give xy=0. This is a time-saving shortcut in exams.",
    geometric_intuition=r"E[XY] measures the 'joint tendency' of X and Y to be large simultaneously.",
    is_pyq=False,
)

add_question(
    "s2-w01-q006", s2w1, "numeric", "PYQ-Level", "Stats 2 Jan 2025 AN",
    r"Given $E[X]=0.7$, $E[Y]=0.6$, $E[XY]=0.4$. Find $\text{Cov}(X,Y)$.",
    ["-0.02", "-1/50"],
    r"Covariance measures the joint variability between X and Y.",
    r"$\text{Cov}(X,Y) = E[XY] - E[X]E[Y]$",
    r"Substitute: $0.4 - (0.7)(0.6)$",
    [r"$\text{Cov}(X,Y) = E[XY] - E[X]E[Y]$",
     r"$= 0.4 - (0.7)(0.6)$",
     r"$= 0.4 - 0.42 = -0.02$"],
    trap=r"The sign matters. Negative covariance means as X increases, Y tends to decrease. Zero covariance does NOT imply independence (unless joint normal).",
    geometric_intuition=r"Negative covariance here means X and Y have a slight inverse relationship: when X is high, Y tends to be slightly lower.",
    is_pyq=True,
)

add_question(
    "s2-w01-q007", s2w1, "numeric", "PYQ-Level", "Stats 2 May 2025 FN",
    r"Find $\text{Var}(X)$ where $E[X]=0.7$ and $E[X^2]=0.7$.",
    ["0.21", "21/100"],
    r"Variance measures the spread of a distribution around its mean.",
    r"$\text{Var}(X) = E[X^2] - (E[X])^2$",
    r"Substitute: $0.7 - (0.7)^2 = 0.7 - 0.49$",
    [r"$\text{Var}(X) = E[X^2] - (E[X])^2$",
     r"$= 0.7 - (0.7)^2 = 0.7 - 0.49 = 0.21$"],
    trap=r"Note that for a Bernoulli(p) RV: $E[X^2] = E[X] = p$ because $X^2 = X$ when X is 0 or 1. This simplifies computation.",
    geometric_intuition=r"Variance = average squared distance from the mean. Var(X)=0.21 means values of X deviate about $\sqrt{0.21} \approx 0.46$ units from their mean on average.",
    is_pyq=True,
)

add_question(
    "s2-w01-q008", s2w1, "numeric", "PYQ-Level", "Stats 2 Jan 2026 AN",
    r"Given $\text{Cov}(X,Y)=-0.02$, $\text{Var}(X)=0.21$, $\text{Var}(Y)=0.24$. Find the correlation coefficient $\rho(X,Y)$ rounded to 4 decimal places.",
    ["-0.0889", "-0.089"],
    r"Correlation coefficient standardizes covariance to a scale of -1 to +1.",
    r"$\rho(X,Y) = \frac{\text{Cov}(X,Y)}{\sqrt{\text{Var}(X) \cdot \text{Var}(Y)}}$",
    r"Denominator: $\sqrt{0.21 \times 0.24} = \sqrt{0.0504}$",
    [r"Denominator: $\sqrt{0.21 \times 0.24} = \sqrt{0.0504} \approx 0.2245$",
     r"$\rho = \frac{-0.02}{0.2245} \approx -0.0889$"],
    trap=r"Correlation close to 0 (like -0.089) indicates very weak linear relationship, but it does NOT mean independence. Always state this in IITM answers.",
    geometric_intuition=r"Correlation of -0.089 means almost no linear relationship. The scatter plot of X vs Y would look nearly random with an extremely slight downward lean.",
    is_pyq=True,
)

db.commit()

# ── MATHS2 WEEK 1 FLASHCARDS ─────────────────────────────────────────────────
flashcards_m2w1 = [
    ("m2-w01-f001", "Vector Magnitude (2D)",
     r"$\|\vec{v}\| = \sqrt{v_1^2 + v_2^2}$",
     "Length of arrow from origin.",
     r"Always square each component before summing."),
    ("m2-w01-f002", "Vector Magnitude (3D)",
     r"$\|\vec{v}\| = \sqrt{v_1^2 + v_2^2 + v_3^2}$",
     "Generalized Pythagoras.",
     r"Squaring removes sign — $(-3)^2 = 9$."),
    ("m2-w01-f003", "Unit Vector",
     r"$\hat{v} = \frac{\vec{v}}{\|\vec{v}\|}$",
     "Scales vector to magnitude 1.",
     r"Both $+\hat{v}$ and $-\hat{v}$ are unit vectors parallel to $\vec{v}$."),
    ("m2-w01-f004", "Dot Product",
     r"$\vec{u}\cdot\vec{v} = u_1v_1+u_2v_2+u_3v_3$",
     "Gives a scalar.",
     r"Order doesn't matter: $\vec{u}\cdot\vec{v}=\vec{v}\cdot\vec{u}$."),
    ("m2-w01-f005", "Orthogonality Condition",
     r"$\vec{u} \perp \vec{v} \iff \vec{u}\cdot\vec{v} = 0$",
     "Zero dot product means 90° angle.",
     "This is the fastest perpendicularity test in exams."),
    ("m2-w01-f006", "Angle Between Vectors",
     r"$\cos\theta = \frac{\vec{u}\cdot\vec{v}}{\|\vec{u}\|\|\vec{v}\|}$",
     "Geometric interpretation of dot product.",
     r"If $\theta=90°$, $\cos\theta=0$, confirming orthogonality."),
    ("m2-w01-f007", "Scalar Projection",
     r"$\text{scal}_{\vec{v}}(\vec{u}) = \frac{\vec{u}\cdot\vec{v}}{\|\vec{v}\|}$",
     "Length of shadow of u onto v.",
     r"If $u\perp v$, projection is immediately 0."),
    ("m2-w01-f008", "Vector Projection",
     r"$\text{proj}_{\vec{v}}(\vec{u}) = \frac{\vec{u}\cdot\vec{v}}{\|\vec{v}\|^2}\vec{v}$",
     "Vector (with direction) shadow of u onto v.",
     r"This divides by $\|v\|^2$ NOT $\|v\|$ — common exam mistake."),
    ("m2-w01-f009", "Matrix Addition",
     r"$(A+B)_{ij} = A_{ij}+B_{ij}$",
     "Element-wise operation, matrices must be same size.",
     r"Matrix addition is commutative: $A+B=B+A$."),
    ("m2-w01-f010", "Matrix Multiplication Entry",
     r"$(AB)_{ij} = \sum_k A_{ik}B_{kj}$",
     "Row of A dotted with Column of B.",
     r"$AB\neq BA$ in general. Inner dimensions must match."),
]

for fcid, cname, formula, insight, tip in flashcards_m2w1:
    add_flashcard(fcid, m2w1, cname, formula, insight, tip)

# ── STATS2 WEEK 1 FLASHCARDS ─────────────────────────────────────────────────
flashcards_s2w1 = [
    ("s2-w01-f001", "Joint PMF Validity",
     r"$\sum_x\sum_y P(X=x,Y=y)=1$ and all entries $\geq 0$",
     "Two conditions for a valid joint PMF.",
     "Always verify sum=1 first in any PMF question."),
    ("s2-w01-f002", "Marginal PMF of X",
     r"$P(X=x)=\sum_y P(X=x,Y=y)$",
     "Sum over all values of the other variable.",
     "This is the 'row sum' in a joint PMF table."),
    ("s2-w01-f003", "Marginal PMF of Y",
     r"$P(Y=y)=\sum_x P(X=x,Y=y)$",
     "Sum over all x values.",
     "This is the 'column sum' in the PMF table."),
    ("s2-w01-f004", "Independence Condition (Discrete)",
     r"$P(X=x,Y=y)=P(X=x)\cdot P(Y=y)$ for ALL $(x,y)$",
     "Must hold for every cell.",
     "One failure = dependent. Never say independent after checking just one cell."),
    ("s2-w01-f005", "Conditional PMF",
     r"$P(X=x|Y=y)=\frac{P(X=x,Y=y)}{P(Y=y)}$",
     "Restricts probability to a fixed Y value.",
     "Denominator is always the marginal of the conditioning variable."),
    ("s2-w01-f006", "Expected Value (Discrete)",
     r"$E[X]=\sum_x x\cdot P(X=x)$",
     "Weighted average.",
     "Compute marginals first, then apply this formula."),
    ("s2-w01-f007", "E[g(X,Y)]",
     r"$E[g(X,Y)]=\sum_x\sum_y g(x,y)P(X=x,Y=y)$",
     "Double sum over joint PMF.",
     "For $g=XY$, only the cell where both are nonzero contributes."),
    ("s2-w01-f008", "Variance",
     r"$\text{Var}(X)=E[X^2]-(E[X])^2$",
     "Shortcut formula.",
     "Never forget the square on E[X]. This is the most common arithmetic error."),
    ("s2-w01-f009", "Covariance",
     r"$\text{Cov}(X,Y)=E[XY]-E[X]E[Y]$",
     "Measures joint variability.",
     "If X and Y are independent, $\\text{Cov}(X,Y)=0$. The converse is NOT generally true."),
    ("s2-w01-f010", "Correlation",
     r"$\rho(X,Y)=\frac{\text{Cov}(X,Y)}{\sqrt{\text{Var}(X)\text{Var}(Y)}}$, $\rho\in[-1,1]$",
     "Standardized covariance.",
     r"$\rho=0$ means no LINEAR relationship, NOT necessarily independence."),
]

for fcid, cname, formula, insight, tip in flashcards_s2w1:
    add_flashcard(fcid, s2w1, cname, formula, insight, tip)

db.commit()
db.close()
print("Seed complete: 2 courses, 24 weeks, 16 questions, 20 flashcards inserted.")
