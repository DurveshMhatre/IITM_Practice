import { useCallback, useEffect, useRef, useState } from 'react'
import {
  AlertCircle,
  Archive,
  Bot,
  CheckCircle2,
  ChevronLeft,
  ChevronRight,
  CircleDot,
  RotateCcw,
  Shuffle,
  XCircle,
} from 'lucide-react'
import { archiveReattemptQuestion, checkAnswer, getQuestions, rolloutWeek, setQuestionStatus } from '../services/api'
import type { AnswerResult, CourseId, Question, QuestionFilter, QuestionStatus } from '../types'
import { MathText } from '../utils/katex'
import { AnswerInput } from './AnswerInput'
import { DiagnosticModal } from './DiagnosticModal'
import { HiddenSolution } from './HiddenSolution'
import { ProgressiveHints } from './ProgressiveHints'
import { SaveButton } from './SaveButton'

interface Props {
  course: CourseId
  selectedWeek: number | null
  selectedTopic: string | null
  filter: QuestionFilter
  focusQuestionId: string | null
  refreshKey: number
  onDataChange: () => void
  onAskAI?: (question: Question) => void
}

const DIFFICULTY_STYLES: Record<string, string> = {
  basic: 'bg-emerald-500/15 text-emerald-600 dark:text-emerald-300 border-emerald-500/30',
  intermediate: 'bg-amber-500/15 text-amber-600 dark:text-amber-300 border-amber-500/30',
  'pyq-level': 'bg-rose-500/15 text-rose-600 dark:text-rose-300 border-rose-500/30',
}

const STATUS_STYLES: Record<QuestionStatus, string> = {
  new: 'bg-slate-500/15 text-slate-600 dark:text-slate-300 border-slate-500/30',
  attempted: 'bg-blue-500/15 text-blue-600 dark:text-blue-300 border-blue-500/30',
  needs_review: 'bg-rose-500/15 text-rose-600 dark:text-rose-300 border-rose-500/30',
  mastered: 'bg-emerald-500/15 text-emerald-600 dark:text-emerald-300 border-emerald-500/30',
}

const STATUS_LABELS: Record<QuestionStatus, string> = {
  new: 'New',
  attempted: 'Attempted',
  needs_review: 'Needs review',
  mastered: 'Mastered',
}

function practiceStateKey(course: CourseId, week: number | null, topic: string | null, filter: QuestionFilter) {
  return `iitm-practice:${course}:${week ?? 'all'}:${topic ?? 'all'}:${filter}`
}

function readPracticeState(key: string): { questionId?: string; index?: number; userInput?: string; questionOrder?: string[] } | null {
  try {
    const saved = JSON.parse(window.localStorage.getItem(key) ?? 'null')
    return saved && typeof saved === 'object' ? saved : null
  } catch {
    return null
  }
}

export function PracticeArena({
  course,
  selectedWeek,
  selectedTopic,
  filter,
  focusQuestionId,
  onDataChange,
  onAskAI,
}: Props) {
  const [questions, setQuestions] = useState<Question[]>([])
  const [currentIdx, setCurrentIdx] = useState(0)
  const [loading, setLoading] = useState(true)
  const [userInput, setUserInput] = useState('')
  const [feedback, setFeedback] = useState<AnswerResult | null>(null)
  const [checking, setChecking] = useState(false)
  const [showDiagnostic, setShowDiagnostic] = useState(false)
  const [hintsRevealed, setHintsRevealed] = useState(0)
  const [solutionOpened, setSolutionOpened] = useState(false)
  const [hintSignal, setHintSignal] = useState(0)
  const [solutionSignal, setSolutionSignal] = useState(0)
  const [statusMessage, setStatusMessage] = useState('')
  const [rollingWeek, setRollingWeek] = useState(false)
  const [archivingReattempt, setArchivingReattempt] = useState(false)
  const [loadedSessionKey, setLoadedSessionKey] = useState<string | null>(null)
  const startedAt = useRef(Date.now())
  const questionIdRef = useRef<string | null>(null)
  const sessionKey = practiceStateKey(course, selectedWeek, selectedTopic, filter)

  const question = questions[currentIdx] ?? null

  useEffect(() => {
    let cancelled = false
    setLoading(true)
    const params = {
      course_id: course,
      week_id: selectedWeek ?? undefined,
      topic_id: selectedTopic ?? undefined,
      filter: filter === 'all' ? undefined : filter,
      limit: 500,
    }
    getQuestions(params)
      .then(data => {
        if (cancelled) return
        const saved = focusQuestionId ? null : readPracticeState(sessionKey)
        const questionsById = new Map(data.map(item => [item.id, item]))
        const savedOrder = Array.isArray(saved?.questionOrder)
          ? saved.questionOrder.filter((id): id is string => typeof id === 'string')
          : null
        const orderedData = savedOrder?.length === data.length && savedOrder.every(id => questionsById.has(id))
          ? savedOrder.map(id => questionsById.get(id)!)
          : data
        const savedQuestionId = saved?.questionId
        const savedIndexValue = saved?.index
        const savedIndex = Number.isInteger(savedIndexValue) ? savedIndexValue as number : 0
        const savedQuestionIndex = savedQuestionId
          ? orderedData.findIndex(item => item.id === savedQuestionId)
          : -1
        const resumeIndex = savedQuestionIndex >= 0
          ? savedQuestionIndex
          : Math.min(Math.max(savedIndex, 0), Math.max(orderedData.length - 1, 0))
        questionIdRef.current = !focusQuestionId && orderedData[resumeIndex] ? orderedData[resumeIndex].id : null
        setQuestions(orderedData)
        const focusIndex = focusQuestionId ? orderedData.findIndex(item => item.id === focusQuestionId) : -1
        setCurrentIdx(focusIndex >= 0 ? focusIndex : resumeIndex)
        setUserInput(!focusQuestionId && savedQuestionIndex >= 0 && typeof saved?.userInput === 'string' ? saved.userInput : '')
        setLoadedSessionKey(sessionKey)
      })
      .catch(() => {
        if (!cancelled) setQuestions([])
      })
      .finally(() => {
        if (!cancelled) setLoading(false)
      })
    return () => {
      cancelled = true
    }
  }, [course, selectedWeek, selectedTopic, filter, focusQuestionId, sessionKey])

  useEffect(() => {
    if (loading || loadedSessionKey !== sessionKey || focusQuestionId) return
    try {
      window.localStorage.setItem(sessionKey, JSON.stringify({
        questionId: question?.id,
        index: currentIdx,
        userInput,
        questionOrder: questions.map(item => item.id),
      }))
    } catch {
      // The dashboard remains usable when browser storage is unavailable.
    }
  }, [sessionKey, loadedSessionKey, loading, focusQuestionId, question?.id, currentIdx, userInput, questions])

  useEffect(() => {
    if (!question) return
    if (questionIdRef.current !== question.id) {
      questionIdRef.current = question.id
      setUserInput('')
      setFeedback(null)
      setHintsRevealed(question.hints_revealed)
      setSolutionOpened(question.solution_opened)
      setShowDiagnostic(false)
      setHintSignal(0)
      setSolutionSignal(0)
      setStatusMessage('')
      startedAt.current = Date.now()
    }
  }, [question])

  const goNext = useCallback(() => {
    setCurrentIdx(index => Math.min(index + 1, Math.max(questions.length - 1, 0)))
  }, [questions.length])

  const goPrev = useCallback(() => {
    setCurrentIdx(index => Math.max(index - 1, 0))
  }, [])

  useEffect(() => {
    const handler = (event: KeyboardEvent) => {
      const target = event.target as HTMLElement | null
      if (target && (target.tagName === 'INPUT' || target.tagName === 'TEXTAREA' || target.isContentEditable)) return
      if (event.code === 'Space' || event.key === 'ArrowRight') {
        event.preventDefault()
        goNext()
      } else if (event.key === 'ArrowLeft') {
        event.preventDefault()
        goPrev()
      } else if (event.key.toLowerCase() === 'h') {
        setHintSignal(value => value + 1)
      } else if (event.key.toLowerCase() === 's') {
        setSolutionSignal(value => value + 1)
      }
    }
    window.addEventListener('keydown', handler)
    return () => window.removeEventListener('keydown', handler)
  }, [goNext, goPrev])

  const handleCheck = async () => {
    if (!question || !userInput.trim()) return
    setChecking(true)
    try {
      const result = await checkAnswer({
        question_id: question.id,
        user_input: userInput,
        input_type: question.question_type,
        hints_revealed: hintsRevealed,
        solution_opened: solutionOpened,
        time_spent_seconds: Math.round((Date.now() - startedAt.current) / 1000),
      })
      setFeedback(result)
      setHintsRevealed(result.hints_revealed)
      setSolutionOpened(result.solution_opened)
      onDataChange()
      if (!result.is_correct) {
        window.setTimeout(() => setShowDiagnostic(true), 450)
      }
    } catch {
      setFeedback({
        is_correct: false,
        feedback: 'Could not reach the backend. Is the FastAPI server running on port 8000?',
        status: question.status,
        hints_revealed: hintsRevealed,
        solution_opened: solutionOpened,
      })
    } finally {
      setChecking(false)
    }
  }

  const handleStatus = async (status: QuestionStatus) => {
    if (!question) return
    try {
      await setQuestionStatus(question.id, status)
      setQuestions(previous =>
        previous.map(item => (item.id === question.id ? { ...item, status } : item)),
      )
      setStatusMessage(`Marked as ${STATUS_LABELS[status].toLowerCase()}`)
      onDataChange()
    } catch {
      setStatusMessage('Could not update status')
    }
  }

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64 text-[rgb(var(--color-muted))]">
        <div className="text-center">
          <div className="text-4xl mb-3 animate-pulse">📚</div>
          <p>Loading questions…</p>
        </div>
      </div>
    )
  }

  if (!question) {
    return (
      <div className="flex items-center justify-center h-64 text-[rgb(var(--color-muted))]">
        <div className="text-center max-w-sm">
          <div className="text-4xl mb-3">🎯</div>
          <p className="font-medium text-[rgb(var(--color-text))]">No questions match this selection.</p>
          <p className="text-sm mt-1">Try another week, clear the topic, or switch the filter back to All.</p>
        </div>
      </div>
    )
  }

  const handleShuffleWeek = () => {
    if (questions.length <= 1) return
    const copy = [...questions]
    for (let i = copy.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1))
      ;[copy[i], copy[j]] = [copy[j], copy[i]]
    }
    setQuestions(copy)
    setCurrentIdx(0)
    questionIdRef.current = null
    setStatusMessage('Shuffled questions for a fresh rollout order.')
  }

  const handleResetAndRolloutWeek = async () => {
    if (!selectedWeek || rollingWeek) return
    const confirmed = window.confirm(
      `Rollout 50 brand-new Hybrid questions for Week ${question?.week_number ?? ''}? Old attempted questions will move to Archive.`,
    )
    if (!confirmed) return
    setRollingWeek(true)
    try {
      const res = await rolloutWeek(selectedWeek)
      const fresh = await getQuestions({
        course_id: course,
        week_id: selectedWeek,
        topic_id: selectedTopic ?? undefined,
        filter: filter === 'all' ? undefined : filter,
        limit: 500,
      })
      setQuestions(fresh)
      setCurrentIdx(0)
      questionIdRef.current = null
      setStatusMessage(res.message)
      onDataChange()
    } finally {
      setRollingWeek(false)
    }
  }

  const handleMarkAttemptedAndArchive = async () => {
    if (!question || archivingReattempt) return
    setArchivingReattempt(true)
    try {
      await archiveReattemptQuestion(question.id)
      const remaining = questions.filter(item => item.id !== question.id)
      setQuestions(remaining)
      setCurrentIdx(idx => Math.min(idx, Math.max(remaining.length - 1, 0)))
      questionIdRef.current = null
      setStatusMessage('Marked attempted and moved back to Archive.')
      onDataChange()
    } finally {
      setArchivingReattempt(false)
    }
  }

  const difficultyClass =
    DIFFICULTY_STYLES[question.difficulty?.toLowerCase()] ??
    'bg-slate-500/15 text-slate-600 dark:text-slate-300 border-slate-500/30'
  const progressPercent = questions.length ? ((currentIdx + 1) / questions.length) * 100 : 0

  return (
    <div className="max-w-3xl mx-auto space-y-4">
      <div className="space-y-2">
        <div className="flex items-center justify-between text-sm text-[rgb(var(--color-muted))]">
          <span>
            Question {currentIdx + 1} / {questions.length}
            {selectedWeek ? ` · Week ${question.week_number}` : ' · All weeks'}
          </span>
          <div className="flex flex-wrap items-center gap-2">
            {selectedWeek && (
              <>
                <button
                  type="button"
                  onClick={handleShuffleWeek}
                  title="Shuffle this week's questions for a fresh rollout"
                  className="inline-flex items-center gap-1 text-xs px-2.5 py-0.5 rounded-full border border-indigo-500/30 bg-indigo-500/10 text-indigo-600 dark:text-indigo-300 hover:bg-indigo-500/20"
                >
                  <Shuffle size={11} /> Shuffle
                </button>
                <button
                  type="button"
                  onClick={() => void handleResetAndRolloutWeek()}
                  disabled={rollingWeek}
                  title="Reset this week's progress and rollout all 50 questions again"
                  className="inline-flex items-center gap-1 text-xs px-2.5 py-0.5 rounded-full border border-emerald-500/30 bg-emerald-500/10 text-emerald-600 dark:text-emerald-300 hover:bg-emerald-500/20 disabled:opacity-50"
                >
                  <RotateCcw size={11} /> {rollingWeek ? 'Rolling out…' : 'Rollout Week'}
                </button>
              </>
            )}
            {question.reattempt_queued && (
              <span className="text-xs px-2 py-0.5 rounded-full border bg-amber-500/15 text-amber-600 dark:text-amber-300 border-amber-500/30 font-semibold">
                Reattempt
              </span>
            )}
            {question.is_pyq && (
              <span className="text-xs px-2 py-0.5 rounded-full border bg-violet-500/15 text-violet-600 dark:text-violet-300 border-violet-500/30">
                PYQ
              </span>
            )}
            <span className={`text-xs px-2 py-0.5 rounded-full border ${difficultyClass}`}>
              {question.difficulty}
            </span>
            <span className={`text-xs px-2 py-0.5 rounded-full border ${STATUS_STYLES[question.status]}`}>
              {STATUS_LABELS[question.status]}
            </span>
            <SaveButton itemType="question" itemId={question.id} courseId={course} />
          </div>
        </div>
        <div className="h-1.5 rounded-full bg-[rgb(var(--color-border))] overflow-hidden">
          <div
            className="h-full rounded-full bg-gradient-to-r from-indigo-500 to-cyan-400 transition-all"
            style={{ width: `${progressPercent}%` }}
          />
        </div>
      </div>

      <div className="rounded-2xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] p-6 shadow-sm">
        <div className="flex items-center gap-2 text-xs text-[rgb(var(--color-muted))] mb-4">
          {question.topic_title && (
            <span className="px-2 py-0.5 rounded-full bg-indigo-500/10 text-indigo-600 dark:text-indigo-300 border border-indigo-500/20">
              {question.topic_title}
            </span>
          )}
          {question.source && <span>{question.source}</span>}
        </div>

        <div className="text-base leading-relaxed mb-6">
          <MathText text={question.prompt} />
        </div>

        <AnswerInput question={question} value={userInput} onChange={setUserInput} disabled={checking} />

        <div className="flex gap-3 mt-3">
          <button
            type="button"
            onClick={() => void handleCheck()}
            disabled={checking || !userInput.trim()}
            className="px-5 py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 disabled:opacity-40 text-white text-sm font-semibold transition-all"
          >
            {checking ? 'Checking…' : 'Check answer'}
          </button>
          <button
            type="button"
            onClick={() => { setUserInput(''); setFeedback(null) }}
            className="px-4 py-2.5 rounded-xl border border-[rgb(var(--color-border))] text-sm text-[rgb(var(--color-muted))] hover:text-[rgb(var(--color-text))]"
          >
            Clear
          </button>
          {onAskAI && (
            <button
              type="button"
              onClick={() => onAskAI(question)}
              className="flex items-center gap-1.5 px-4 py-2.5 rounded-xl border border-indigo-500/40 text-indigo-600 dark:text-indigo-300 text-sm font-medium hover:bg-indigo-500/10"
            >
              <Bot size={15} /> Ask AI
            </button>
          )}
          <button
            type="button"
            disabled={archivingReattempt}
            onClick={() => void handleMarkAttemptedAndArchive()}
            className="flex items-center gap-1.5 px-4 py-2.5 rounded-xl border border-emerald-500/40 bg-emerald-500/10 text-emerald-700 dark:text-emerald-300 text-sm font-semibold hover:bg-emerald-500/20 disabled:opacity-50"
          >
            <Archive size={15} /> {archivingReattempt ? 'Archiving…' : 'Mark Attempted & Archive'}
          </button>
        </div>

        {feedback && (
          <div
            className={`mt-4 flex gap-3 p-4 rounded-xl border ${
              feedback.is_correct
                ? 'bg-emerald-500/10 border-emerald-500/30'
                : 'bg-rose-500/10 border-rose-500/30'
            }`}
          >
            {feedback.is_correct ? (
              <CheckCircle2 size={18} className="text-emerald-500 mt-0.5 flex-shrink-0" />
            ) : (
              <XCircle size={18} className="text-rose-500 mt-0.5 flex-shrink-0" />
            )}
            <div className="text-sm space-y-1">
              <p className={feedback.is_correct ? 'text-emerald-700 dark:text-emerald-300 font-semibold' : 'text-rose-700 dark:text-rose-300 font-semibold'}>
                {feedback.is_correct ? 'Correct' : 'Not quite'}
              </p>
              <p className="text-[rgb(var(--color-text))] opacity-80">
                <MathText text={feedback.feedback} />
              </p>
              {feedback.simplified_form && !feedback.is_correct && (
                <p className="text-xs text-[rgb(var(--color-muted))]">
                  Your answer simplifies to <MathText text={`$${feedback.simplified_form}$`} />
                </p>
              )}
            </div>
          </div>
        )}

        {statusMessage && (
          <p className="mt-3 text-xs text-[rgb(var(--color-muted))]">{statusMessage}</p>
        )}

        <ProgressiveHints
          questionId={question.id}
          openSignal={hintSignal}
          onReveal={level => {
            setHintsRevealed(previous => Math.max(previous, level))
            onDataChange()
          }}
        />

        <HiddenSolution
          questionId={question.id}
          openSignal={solutionSignal}
          onOpen={() => {
            setSolutionOpened(true)
            onDataChange()
          }}
        />
      </div>

      <div className="flex flex-wrap gap-2 justify-between">
        <div className="flex flex-wrap gap-2">
          <button
            type="button"
            onClick={() => setShowDiagnostic(true)}
            className="flex items-center gap-1.5 px-4 py-2 rounded-xl border border-rose-500/40 text-rose-600 dark:text-rose-400 hover:bg-rose-500/10 text-sm font-medium transition-all"
          >
            <XCircle size={15} /> Need review
          </button>
          <button
            type="button"
            onClick={() => void handleStatus('attempted')}
            className="flex items-center gap-1.5 px-4 py-2 rounded-xl border border-amber-500/40 text-amber-600 dark:text-amber-400 hover:bg-amber-500/10 text-sm font-medium transition-all"
          >
            <AlertCircle size={15} /> Hinted
          </button>
          <button
            type="button"
            onClick={() => void handleStatus('mastered')}
            className="flex items-center gap-1.5 px-4 py-2 rounded-xl border border-emerald-500/40 text-emerald-600 dark:text-emerald-400 hover:bg-emerald-500/10 text-sm font-medium transition-all"
          >
            <CheckCircle2 size={15} /> Mastered
          </button>
        </div>
        <div className="flex gap-2">
          <button
            type="button"
            onClick={goPrev}
            disabled={currentIdx === 0}
            className="flex items-center gap-1 px-4 py-2 rounded-xl border border-[rgb(var(--color-border))] text-sm disabled:opacity-40"
          >
            <ChevronLeft size={15} /> Prev
          </button>
          <button
            type="button"
            onClick={goNext}
            disabled={currentIdx >= questions.length - 1}
            className="flex items-center gap-1.5 px-5 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 disabled:opacity-40 text-white text-sm font-semibold transition-all"
          >
            Next <ChevronRight size={15} />
          </button>
        </div>
      </div>

      <p className="text-center text-xs text-[rgb(var(--color-muted))] opacity-60 flex items-center justify-center gap-3">
        <span><CircleDot size={11} className="inline" /> Space / → next</span>
        <span>H hint</span>
        <span>S solution</span>
      </p>

      {showDiagnostic && (
        <DiagnosticModal
          questionId={question.id}
          onClose={() => setShowDiagnostic(false)}
          onFlagged={onDataChange}
        />
      )}
    </div>
  )
}
