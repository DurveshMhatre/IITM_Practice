"""Aggregated 12-week curriculum pack for Maths 2 and Stats 2.

The week titles (Weeks 1-8) are taken verbatim from the official IITM lecture
lists in ``Maths 2 Content.txt`` and ``Stats 2 Content.txt``. Weeks 9-12 are
consolidation / PYQ-mastery weeks that drill the documented Weeks 1-8 material
at IITM exam difficulty (no syllabus topic is invented).
"""
from content_maths2a import FLASHCARDS as M2_FC_A
from content_maths2a import QUESTIONS as M2_Q_A
from content_maths2b import FLASHCARDS as M2_FC_B
from content_maths2b import QUESTIONS as M2_Q_B
from content_maths2_w2_12 import EXPANSION_QUESTIONS as M2_Q_W2_12
from content_stats2a import FLASHCARDS as S2_FC_A
from content_stats2a import QUESTIONS as S2_Q_A
from content_stats2b import FLASHCARDS as S2_FC_B
from content_stats2b import QUESTIONS as S2_Q_B
from content_stats2_w2_12 import EXPANSION_QUESTIONS as S2_Q_W2_12

WEEKS = {
    "maths2": [
        (1, "Vectors, Matrices, Linear Systems & Determinants", "Quiz 1"),
        (2, "Determinants, Cramer's Rule, Echelon Form & Gaussian Elimination", "Quiz 1"),
        (3, "Vector Spaces, Linear Dependence & Independence", "Quiz 1"),
        (4, "Basis, Rank & Dimension", "Quiz 1"),
        (5, "Null Space, Nullity & Linear Mappings", "Quiz 2"),
        (6, "Linear Transformations, Image & Kernel", "Quiz 2"),
        (7, "Equivalence, Similarity, Affine Spaces, Inner Products & Norms", "Quiz 2"),
        (8, "Orthogonality, Orthonormal Bases, Projections & Gram-Schmidt", "Quiz 2"),
        (9, "PYQ Drill - Vectors, Matrices & Systems (Weeks 1-2)", "End Term"),
        (10, "PYQ Drill - Vector Spaces, Basis & Rank (Weeks 3-4)", "End Term"),
        (11, "PYQ Drill - Linear Maps, Inner Products & Orthogonality (Weeks 5-8)", "End Term"),
        (12, "Full-Syllabus Mock & Final Revision", "End Term"),
    ],
    "stats2": [
        (1, "Joint, Marginal & Conditional Distributions", "Quiz 1"),
        (2, "Independence & Functions of Random Variables", "Quiz 1"),
        (3, "Expectation, Variance, Covariance, Correlation & Bounds", "Quiz 1"),
        (4, "CDF, Continuous Random Variables, PDF & Common Distributions", "Quiz 1"),
        (5, "Functions & Expectation of Continuous RVs; Joint Distributions", "Quiz 2"),
        (6, "Jointly Continuous RVs, Marginal & Conditional Densities", "Quiz 2"),
        (7, "Statistics from i.i.d. Samples & Sums of Independent RVs", "Quiz 2"),
        (8, "Moment Generating Functions, CLT & Normal Sampling", "Quiz 2"),
        (9, "PYQ Drill - Joint, Conditional & Independence (Weeks 1-2)", "End Term"),
        (10, "PYQ Drill - Expectation, Variance & Continuous RVs (Weeks 3-4)", "End Term"),
        (11, "PYQ Drill - Joint Densities, Sampling & CLT (Weeks 5-8)", "End Term"),
        (12, "Full-Syllabus Mock & Final Revision", "End Term"),
    ],
}

QUESTIONS = {
    "maths2": M2_Q_A + M2_Q_B + M2_Q_W2_12,
    "stats2": S2_Q_A + S2_Q_B + S2_Q_W2_12,
}

FLASHCARDS = {
    "maths2": M2_FC_A + M2_FC_B,
    "stats2": S2_FC_A + S2_FC_B,
}

# Concept labels for the original Week 1 questions, so the topic selector and
# the 15-second recognition drill work for every week.
WEEK1_TOPICS = {
    "m2-w01-q001": "Vector magnitude",
    "m2-w01-q002": "Vector magnitude",
    "m2-w01-q003": "Dot product",
    "m2-w01-q004": "Orthogonality",
    "m2-w01-q005": "Scalar projection",
    "m2-w01-q006": "Unit vectors",
    "m2-w01-q007": "Angle between vectors",
    "m2-w01-q008": "Matrix multiplication",
    "s2-w01-q001": "Marginal PMF",
    "s2-w01-q002": "Marginal PMF",
    "s2-w01-q003": "Independence of random variables",
    "s2-w01-q004": "Expected value",
    "s2-w01-q005": "Expectation of a function",
    "s2-w01-q006": "Covariance",
    "s2-w01-q007": "Variance",
    "s2-w01-q008": "Correlation",
}

# The four-week blocks used by the timed mock exams.
EXAM_BLOCKS = {
    "Quiz 1": [1, 2, 3, 4],
    "Quiz 2": [5, 6, 7, 8],
    "End Term": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
}
