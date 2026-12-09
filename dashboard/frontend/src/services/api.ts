import axios from 'axios'
import type {
  Analytics,
  AnswerResult,
  AppConfig,
  Course,
  CourseId,
  DailyHistory,
  DailyQuestion,
  ExamResult,
  Flashcard,
  FlashcardStats,
  Mistake,
  Question,
  QuestionFilter,
  SavedItem,
  SavedItemType,
  Topic,
  TopicAccuracy,
  Week,
} from '../types'

const BASE = (import.meta.env.VITE_API_URL as string | undefined) ?? ''
const api = axios.create({ baseURL: BASE })

export function apiUrl(path: string, params: Record<string, string | number | undefined> = {}) {
  const query = Object.entries(params)
    .filter(([, value]) => value !== undefined && value !== '')
    .map(([key, value]) => `${encodeURIComponent(key)}=${encodeURIComponent(String(value))}`)
    .join('&')
  return `${BASE}${path}${query ? `?${query}` : ''}`
}

export interface QuestionParams {
  course_id?: CourseId
  week_id?: number | null
  weeks?: string
  topic_id?: string | null
  difficulty?: string
  question_type?: string
  is_pyq?: boolean
  only_unsolved?: boolean
  filter?: QuestionFilter
  search?: string
  archived?: boolean
  limit?: number
  offset?: number
  random_order?: boolean
}

export const getCourses = () => api.get<Course[]>('/api/courses').then(r => r.data)
export const getConfig = () => api.get<AppConfig>('/api/config').then(r => r.data)
export const getWeeks = (courseId: string) => api.get<Week[]>(`/api/courses/${courseId}/weeks`).then(r => r.data)
export const getTopics = (weekId: number) => api.get<Topic[]>(`/api/weeks/${weekId}/topics`).then(r => r.data)
export const getQuestions = (params: QuestionParams) =>
  api.get<Question[]>('/api/questions', { params }).then(r => r.data)
export const getQuestion = (id: string) => api.get<Question>(`/api/questions/${id}`).then(r => r.data)

export interface CheckAnswerPayload {
  question_id: string
  user_input: string
  input_type: string
  hints_revealed?: number
  solution_opened?: boolean
  time_spent_seconds?: number
}

export const checkAnswer = (payload: CheckAnswerPayload) =>
  api.post<AnswerResult>('/api/eval/check-answer', payload).then(r => r.data)
export const revealHint = (questionId: string, hintLevel: number) =>
  api
    .post<{ hint_level: number; content: string; status: string }>(`/api/questions/${questionId}/reveal-hint`, {
      hint_level: hintLevel,
    })
    .then(r => r.data)
export const revealSolution = (questionId: string) =>
  api
    .post<{ steps: string[]; trap_warning?: string; geometric_intuition?: string; status: string }>(
      `/api/questions/${questionId}/reveal-solution`,
    )
    .then(r => r.data)
export const setQuestionStatus = (questionId: string, status: string) =>
  api.post(`/api/questions/${questionId}/status`, { status }).then(r => r.data)

export const getDueFlashcards = (courseId: string, limit = 500) =>
  api.get<Flashcard[]>('/api/flashcards/due', { params: { course_id: courseId, limit } }).then(r => r.data)
export const getFlashcards = (courseId: string, weekId?: number | null) =>
  api
    .get<Flashcard[]>('/api/flashcards', { params: { course_id: courseId, week_id: weekId ?? undefined } })
    .then(r => r.data)
export const getFlashcardStats = (courseId: string) =>
  api.get<FlashcardStats>('/api/flashcards/stats', { params: { course_id: courseId } }).then(r => r.data)
export const reviewFlashcard = (id: string, rating: number) =>
  api
    .post<{ next_review: string; interval_days: number; ease_factor: number }>(`/api/flashcards/${id}/review`, {
      rating,
    })
    .then(r => r.data)

export const flagMistake = (payload: {
  question_id: string
  diagnostic_category: string
  user_notes?: string
}) => api.post<{ id: number; message: string }>('/api/mistakes/flag', payload).then(r => r.data)
export const getMistakes = (courseId: string, resolved = false) =>
  api.get<Mistake[]>('/api/mistakes', { params: { course_id: courseId, resolved } }).then(r => r.data)
export const resolveMistake = (id: number) => api.patch(`/api/mistakes/${id}/resolve`).then(r => r.data)

export const getAnalytics = (courseId: string) =>
  api.get<Analytics>('/api/analytics/summary', { params: { course_id: courseId } }).then(r => r.data)
export const getTopicAnalytics = (courseId: string) =>
  api.get<TopicAccuracy[]>('/api/analytics/topics', { params: { course_id: courseId } }).then(r => r.data)

export const logActivity = (kind: string, count = 1) =>
  api.post('/api/activity/log', { kind, count }).then(r => r.data)
export const saveExamResult = (payload: {
  course_id: string
  exam_type: string
  score: number
  total: number
  duration_seconds?: number
  details?: unknown
}) => api.post('/api/exams', payload).then(r => r.data)
export const getExamResults = (courseId: string) =>
  api.get<ExamResult[]>('/api/exams', { params: { course_id: courseId } }).then(r => r.data)

export const getAIStatus = () =>
  api.get<{ enabled: boolean; model: string | null }>('/api/ai/status').then(r => r.data)
export const askAI = (payload: {
  question_id?: string
  question?: string
  user_attempt?: string
  mode?: string
}) => api.post<{ answer: string; model: string }>('/api/ai/explain', payload).then(r => r.data)

export const getDailyQuestion = (courseId: string) =>
  api.get<DailyQuestion>('/api/daily-question', { params: { course_id: courseId } }).then(r => r.data)
export const rollDailyQuestion = (courseId: string, exclude?: string, weekNumber?: number) =>
  api
    .post<DailyQuestion>('/api/daily-question/roll', null, {
      params: { course_id: courseId, exclude, week_number: weekNumber },
    })
    .then(r => r.data)
export const rolloutWeek = (weekId: number) =>
  api
    .post<{
      week_id: number
      week_number: number
      batch_number: number
      archived_count: number
      generated_count: number
      ai_generated_count: number
      message: string
    }>(`/api/weeks/${weekId}/rollout`)
    .then(r => r.data)
export const reattemptQuestion = (questionId: string) =>
  api
    .post<{ id: string; is_archived: boolean; reattempt_queued: boolean }>(`/api/questions/${questionId}/reattempt`)
    .then(r => r.data)
export const archiveReattemptQuestion = (questionId: string) =>
  api
    .post<{ id: string; status: string; is_archived: boolean; reattempt_queued: boolean }>(
      `/api/questions/${questionId}/archive-reattempt`,
    )
    .then(r => r.data)
export const getDailyHistory = (courseId: string, days = 30) =>
  api.get<DailyHistory>('/api/daily-question/history', { params: { course_id: courseId, days } }).then(r => r.data)
export const resetDailyQuestion = (courseId: string) =>
  api.post('/api/daily-question/reset', null, { params: { course_id: courseId } }).then(r => r.data)

export const saveItem = (payload: {
  item_type: SavedItemType
  item_id: string
  course_id?: string
  note?: string
}) => api.post<SavedItem>('/api/saved', payload).then(r => r.data)
export const unsaveItem = (itemType: SavedItemType, itemId: string) =>
  api.delete<{ deleted: number }>(`/api/saved/${itemType}/${encodeURIComponent(itemId)}`).then(r => r.data)
export const getSaved = (itemType?: SavedItemType, courseId?: string) =>
  api.get<SavedItem[]>('/api/saved', { params: { item_type: itemType, course_id: courseId } }).then(r => r.data)
export const getSavedIds = (itemType: SavedItemType) =>
  api.get<{ item_ids: string[] }>('/api/saved/ids', { params: { item_type: itemType } }).then(r => r.data)
export const getSavedStatus = (itemType: SavedItemType, itemId: string) =>
  api
    .get<{ saved: boolean }>('/api/saved/status', { params: { item_type: itemType, item_id: itemId } })
    .then(r => r.data)
