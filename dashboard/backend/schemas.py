from datetime import date, datetime
from typing import Any, Optional

from pydantic import BaseModel, ConfigDict, Field, model_validator


class CourseResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    title: str
    description: Optional[str] = None
    accent_color: Optional[str] = None


class WeekResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    course_id: str
    week_number: int
    title: str
    exam_phase: Optional[str] = None


class TopicResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    week_id: int
    title: str
    description: Optional[str] = None


class QuestionResponse(BaseModel):
    """Public question shape. Hints and solutions are never included here."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    week_id: int
    topic_id: Optional[str] = None
    difficulty: Optional[str] = None
    source: Optional[str] = None
    question_type: str
    prompt: str
    options: list[str] = Field(default_factory=list)
    is_pyq: bool = False
    frequency_tag: Optional[str] = None
    status: str = "new"
    hints_revealed: int = 0
    solution_opened: bool = False


class AnswerCheckRequest(BaseModel):
    question_id: str
    user_input: str
    input_type: str = "numeric"  # numeric | mcq | msq | matrix | vector
    hints_revealed: int = 0
    solution_opened: bool = False
    time_spent_seconds: Optional[int] = None


class AnswerCheckResponse(BaseModel):
    is_correct: bool
    feedback: str
    simplified_form: Optional[str] = None


class HintRevealRequest(BaseModel):
    hint_level: int = Field(ge=1, le=3)


class HintRevealResponse(BaseModel):
    hint_level: int
    content: str


class SolutionRevealResponse(BaseModel):
    steps: list[str]
    trap_warning: Optional[str] = None
    geometric_intuition: Optional[str] = None


class FlashcardResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    week_id: int
    concept_name: str
    formula_latex: str
    key_insight: str
    exam_tip: Optional[str] = None
    sm2_ease_factor: float
    sm2_interval_days: int
    sm2_repetition: int
    next_review_date: date


class FlashcardReviewRequest(BaseModel):
    rating: int  # 1=forgot, 2=hard, 3=good, 4=easy

    @model_validator(mode="after")
    def validate_rating(self):
        if self.rating not in (1, 2, 3, 4):
            raise ValueError("rating must be 1, 2, 3, or 4")
        return self


class MistakeFlagRequest(BaseModel):
    question_id: str
    diagnostic_category: str
    user_notes: Optional[str] = None


class SavedItemRequest(BaseModel):
    item_type: str  # "question" | "flashcard"
    item_id: str
    course_id: Optional[str] = None
    note: Optional[str] = None

    @model_validator(mode="after")
    def validate_item_type(self):
        if self.item_type not in {"question", "flashcard"}:
            raise ValueError("item_type must be 'question' or 'flashcard'")
        return self


class MistakeNotebookResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    question_id: str
    diagnostic_category: str
    user_notes: Optional[str] = None
    resolved: bool
    created_at: datetime


class QuestionStatusRequest(BaseModel):
    status: str

    @model_validator(mode="after")
    def validate_status(self):
        if self.status not in {"new", "attempted", "needs_review", "mastered"}:
            raise ValueError("status must be new, attempted, needs_review or mastered")
        return self


class ActivityLogRequest(BaseModel):
    kind: str = "study"
    count: int = 1


class AIExplainRequest(BaseModel):
    question_id: Optional[str] = None
    question: Optional[str] = None
    user_attempt: Optional[str] = None
    mode: str = "explain"  # explain | hint | doubt


class ExamResultRequest(BaseModel):
    course_id: str
    exam_type: str
    started_at: Optional[datetime] = None
    finished_at: Optional[datetime] = None
    score: int
    total: int
    duration_seconds: Optional[int] = None
    details: Optional[Any] = None


class ProgressSummaryResponse(BaseModel):
    streak: int
    questions_today: int
    accuracy_by_week: dict
    diagnostic_breakdown: dict


class AnalyticsSummaryResponse(BaseModel):
    total_attempts: int
    correct_attempts: int
    accuracy_percent: float
    open_mistakes: int
