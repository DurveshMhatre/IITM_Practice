export type CourseId = 'maths2' | 'stats2'

export type Mode = 'practice' | 'flashcards' | 'drill' | 'daily' | 'saved' | 'archive' | 'mock' | 'mistakes' | 'tools'

export type QuestionFilter = 'all' | 'pyq' | 'unsolved' | 'mastered' | 'mistakes' | 'hinted'

export type QuestionStatus = 'new' | 'attempted' | 'needs_review' | 'mastered'

export interface Course {
  id: CourseId
  title: string
  description: string
  accent_color: string
  question_count: number
  mastered_count: number
  attempted_count: number
  mastery_percent: number
}

export interface Topic {
  id: string
  title: string
  week_id?: number
  question_count?: number
}

export interface Week {
  id: number
  course_id: CourseId
  week_number: number
  title: string
  exam_phase: string
  question_count: number
  mastered_count: number
  attempted_count: number
  mastery_percent: number
  exam_ready?: boolean
  topics: Topic[]
}

export interface Question {
  id: string
  week_id: number
  week_number: number
  course_id: CourseId
  topic_id: string | null
  topic_title: string | null
  difficulty: string
  source: string
  question_type: 'numeric' | 'mcq' | 'msq' | 'comprehension'
  prompt: string
  options: string[]
  is_pyq: boolean
  frequency_tag: string | null
  batch_number?: number
  is_archived?: boolean
  reattempt_queued?: boolean
  status: QuestionStatus
  hints_revealed: number
  solution_opened: boolean
}

export interface AnswerResult {
  is_correct: boolean
  feedback: string
  simplified_form?: string
  status: QuestionStatus
  hints_revealed: number
  solution_opened: boolean
}

export interface Flashcard {
  id: string
  week_id: number
  concept_name: string
  formula_latex: string
  key_insight: string
  exam_tip?: string
  sm2_ease_factor: number
  sm2_interval_days: number
  sm2_repetition: number
  next_review_date: string
}

export interface FlashcardStats {
  total: number
  due: number
  reviewed_today: number
}

export interface Mistake {
  id: number
  question_id: string
  question_prompt?: string
  difficulty?: string
  source?: string
  week_id?: number
  week_number?: number
  course_id?: CourseId
  diagnostic_category: string
  user_notes?: string
  resolved: boolean
  created_at: string
}

export interface WeekAccuracy {
  week_id: number
  week_number: number
  title: string
  attempts: number
  correct: number
  accuracy: number
}

export interface ExamResult {
  id: number
  exam_type: string
  score: number
  total: number
  percent: number
  finished_at: string
  duration_seconds?: number
}

export interface Analytics {
  total_attempts: number
  correct_attempts: number
  accuracy_percent: number
  open_mistakes: number
  streak: number
  questions_today: number
  daily_target: number
  mastered_count: number
  total_questions: number
  mastery_percent: number
  accuracy_by_week: WeekAccuracy[]
  diagnostic_breakdown: Record<string, number>
  activity: { date: string; attempts: number }[]
  exam_results: ExamResult[]
}

export interface ExamCountdown {
  date: string
  days_left: number
}

export interface AppConfig {
  exam_dates: Record<string, ExamCountdown>
  daily_question_target: number
  answer_tolerance: number
  ai_tutor: { enabled: boolean; model: string | null }
}

export interface TopicAccuracy {
  topic_id: string
  topic: string
  week_number: number
  course_id: CourseId
  attempts: number
  correct: number
  accuracy: number
}

export interface DailyQuestion extends Question {
  cycle_date: string
  kind: 'daily' | 'roll'
  next_roll_at: string
}

export interface DailyHistoryEntry {
  date: string
  question_id: string
  question_prompt: string
  week_number: number | null
  difficulty: string | null
  source: string | null
  is_pyq: boolean
  kind: 'daily' | 'roll'
  status: QuestionStatus
  hints_revealed: number
  saved: boolean
}

export interface DailyHistory {
  history: DailyHistoryEntry[]
  next_roll_at: string
}

export type SavedItemType = 'question' | 'flashcard'

export interface SavedFlashcard {
  id: string
  week_id: number
  week_number: number | null
  course_id: CourseId | null
  concept_name: string
  formula_latex: string
  key_insight: string
  exam_tip?: string | null
}

export interface SavedItem {
  id: number
  item_type: SavedItemType
  item_id: string
  course_id: CourseId | null
  note: string | null
  created_at: string
  question: Question | null
  flashcard: SavedFlashcard | null
}
