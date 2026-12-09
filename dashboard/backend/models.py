from sqlalchemy import (
    Boolean,
    Column,
    Date,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import relationship

from database import Base


class Course(Base):
    __tablename__ = "courses"

    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    accent_color = Column(String, nullable=True)

    weeks = relationship("Week", back_populates="course", cascade="all, delete-orphan")


class Week(Base):
    __tablename__ = "weeks"
    __table_args__ = (UniqueConstraint("course_id", "week_number", name="uq_week_course_number"),)

    id = Column(Integer, primary_key=True, autoincrement=True)
    course_id = Column(String, ForeignKey("courses.id"), nullable=False, index=True)
    week_number = Column(Integer, nullable=False)
    title = Column(String, nullable=False)
    exam_phase = Column(String, nullable=True)

    course = relationship("Course", back_populates="weeks")
    topics = relationship("Topic", back_populates="week", cascade="all, delete-orphan")
    questions = relationship("Question", back_populates="week")
    flashcards = relationship("Flashcard", back_populates="week")


class Topic(Base):
    __tablename__ = "topics"

    id = Column(String, primary_key=True, index=True)
    week_id = Column(Integer, ForeignKey("weeks.id"), nullable=False, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)

    week = relationship("Week", back_populates="topics")
    questions = relationship("Question", back_populates="topic")


class Question(Base):
    __tablename__ = "questions"

    id = Column(String, primary_key=True, index=True)
    week_id = Column(Integer, ForeignKey("weeks.id"), nullable=False, index=True)
    topic_id = Column(String, ForeignKey("topics.id"), nullable=True, index=True)
    difficulty = Column(String, nullable=True)
    source = Column(String, nullable=True)
    question_type = Column(String, nullable=False)  # numeric/mcq/msq/comprehension
    prompt = Column(Text, nullable=False)
    options_json = Column(Text, nullable=True)
    accepted_answers_json = Column(Text, nullable=False)
    hint_1_concept = Column(Text, nullable=True)
    hint_2_formula = Column(Text, nullable=True)
    hint_3_setup = Column(Text, nullable=True)
    solution_steps_json = Column(Text, nullable=False)
    trap_warning = Column(Text, nullable=True)
    geometric_intuition = Column(Text, nullable=True)
    is_pyq = Column(Boolean, default=False, index=True)
    frequency_tag = Column(String, nullable=True)
    batch_number = Column(Integer, nullable=False, default=1)
    is_archived = Column(Boolean, nullable=False, default=False, index=True)
    reattempt_queued = Column(Boolean, nullable=False, default=False, index=True)

    week = relationship("Week", back_populates="questions")
    topic = relationship("Topic", back_populates="questions")
    attempts = relationship("QuestionAttempt", back_populates="question")
    mistakes = relationship("MistakeNotebook", back_populates="question")
    progress = relationship(
        "QuestionProgress", back_populates="question", uselist=False, cascade="all, delete-orphan"
    )


class QuestionProgress(Base):
    """Per-question learning state used by mastery rings, filters and review queues."""

    __tablename__ = "question_progress"

    id = Column(Integer, primary_key=True, autoincrement=True)
    question_id = Column(String, ForeignKey("questions.id"), unique=True, nullable=False, index=True)
    status = Column(String, default="new", nullable=False)  # new | attempted | needs_review | mastered
    hints_revealed = Column(Integer, default=0, nullable=False)
    solution_opened = Column(Boolean, default=False, nullable=False)
    correct_count = Column(Integer, default=0, nullable=False)
    wrong_count = Column(Integer, default=0, nullable=False)
    last_attempted_at = Column(DateTime, nullable=True)
    updated_at = Column(DateTime, nullable=True)

    question = relationship("Question", back_populates="progress")


class QuestionAttempt(Base):
    __tablename__ = "question_attempts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    question_id = Column(String, ForeignKey("questions.id"), nullable=False, index=True)
    attempted_at = Column(DateTime, nullable=False, index=True)
    user_answer = Column(Text, nullable=True)
    is_correct = Column(Boolean, nullable=False)
    hints_revealed = Column(Integer, default=0)
    solution_opened = Column(Boolean, default=False)
    time_spent_seconds = Column(Integer, nullable=True)
    mistake_reason = Column(Text, nullable=True)

    question = relationship("Question", back_populates="attempts")


class Flashcard(Base):
    __tablename__ = "flashcards"

    id = Column(String, primary_key=True, index=True)
    week_id = Column(Integer, ForeignKey("weeks.id"), nullable=False, index=True)
    concept_name = Column(String, nullable=False)
    formula_latex = Column(Text, nullable=False)
    key_insight = Column(Text, nullable=False)
    exam_tip = Column(Text, nullable=True)
    sm2_ease_factor = Column(Float, default=2.5)
    sm2_interval_days = Column(Integer, default=1)
    sm2_repetition = Column(Integer, default=0)
    next_review_date = Column(Date, nullable=False, index=True)

    week = relationship("Week", back_populates="flashcards")
    reviews = relationship("FlashcardReview", back_populates="flashcard", cascade="all, delete-orphan")


class FlashcardReview(Base):
    __tablename__ = "flashcard_reviews"

    id = Column(Integer, primary_key=True, autoincrement=True)
    flashcard_id = Column(String, ForeignKey("flashcards.id"), nullable=False, index=True)
    reviewed_at = Column(DateTime, nullable=False, index=True)
    rating = Column(Integer, nullable=False)  # 1-4

    flashcard = relationship("Flashcard", back_populates="reviews")


class MistakeNotebook(Base):
    __tablename__ = "mistake_notebook"

    id = Column(Integer, primary_key=True, autoincrement=True)
    question_id = Column(String, ForeignKey("questions.id"), nullable=False, index=True)
    diagnostic_category = Column(String, nullable=False)
    user_notes = Column(Text, nullable=True)
    resolved = Column(Boolean, default=False, index=True)
    created_at = Column(DateTime, nullable=False)

    question = relationship("Question", back_populates="mistakes")


class UserPreference(Base):
    __tablename__ = "user_preferences"

    id = Column(Integer, primary_key=True, autoincrement=True)
    key = Column(String, unique=True, nullable=False)
    value = Column(Text, nullable=True)


class DailyQuestion(Base):
    __tablename__ = "daily_questions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    course_id = Column(String, nullable=False, index=True)
    question_id = Column(String, nullable=False, index=True)
    # ``date`` is the rollout cycle date: a new cycle begins each day at 10:00
    # local time, so before 10:00 the previous day's question is still "today".
    date = Column(Date, nullable=False, index=True)
    # "daily" = the deterministic 10:00 rollout; "roll" = an instant re-roll.
    kind = Column(String, default="daily", nullable=False)
    selected_at = Column(DateTime, nullable=False)


class SavedItem(Base):
    """A bookmarked question or flashcard in the user's Saved Library."""

    __tablename__ = "saved_items"
    __table_args__ = (UniqueConstraint("item_type", "item_id", name="uq_saved_item"),)

    id = Column(Integer, primary_key=True, autoincrement=True)
    item_type = Column(String, nullable=False, index=True)  # "question" | "flashcard"
    item_id = Column(String, nullable=False, index=True)
    course_id = Column(String, nullable=True, index=True)
    note = Column(Text, nullable=True)
    created_at = Column(DateTime, nullable=False)


class ActivityLog(Base):
    """Lightweight study activity used for streaks (drills, mock exams, tools)."""

    __tablename__ = "activity_log"

    id = Column(Integer, primary_key=True, autoincrement=True)
    day = Column(Date, nullable=False, index=True)
    kind = Column(String, nullable=False)
    count = Column(Integer, default=1, nullable=False)
    created_at = Column(DateTime, nullable=False)


class ExamAttempt(Base):
    __tablename__ = "exam_attempts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    course_id = Column(String, ForeignKey("courses.id"), nullable=False, index=True)
    exam_type = Column(String, nullable=False)
    started_at = Column(DateTime, nullable=False)
    finished_at = Column(DateTime, nullable=False)
    score = Column(Integer, nullable=False)
    total = Column(Integer, nullable=False)
    duration_seconds = Column(Integer, nullable=True)
    details_json = Column(Text, nullable=True)
