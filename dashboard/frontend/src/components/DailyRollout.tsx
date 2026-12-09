import { useCallback, useEffect, useRef, useState } from 'react'
import {
  CalendarDays,
  CheckCircle2,
  Clock,
  Eye,
  Lightbulb,
  RefreshCw,
  Shuffle,
  XCircle,
} from 'lucide-react'
import {
  checkAnswer,
  getDailyHistory,
  getDailyQuestion,
  getQuestion,
  revealHint,
  revealSolution,
  rollDailyQuestion,
} from '../services/api'
import type {
  AnswerResult,
  CourseId,
  DailyHistoryEntry,
  DailyQuestion,
  Question,
} from '../types'
import { MathText } from '../utils/katex'
import { AnswerInput } from './AnswerInput'
import { SaveButton } from './SaveButton'

interface Props {
  course: CourseId
  refreshKey: number
  onDataChange: () => void
}

type Shown = (DailyQuestion | Question) & { kind?: 'daily' | 'roll'; next_roll_at?: string }

function formatCountdown(targetIso: string | undefined, now: number): string {
  if (!targetIso) return ''
  const target = new Date(targetIso).getTime()
  const diff = Math.max(0, Math.floor((target - now) / 1000))
  const hours = Math.floor(diff / 3600)
  const minutes = Math.floor((diff % 3600) / 60)
  const seconds = diff % 60
  return hours > 0
    ? `${hours}h ${String(minutes).padStart(2, '0')}m`
    : `${minutes}m ${String(seconds).padStart(2, '0')}s`
}

export function DailyRollout({ course, refreshKey, onDataChange }: Props) {
  const [question, setQuestion] = useState<Shown | null>(null)
  const [fromHistory, setFromHistory] = useState(false)
  const [history, setHistory] = useState<DailyHistoryEntry[]>([])
  const [nextRollAt, setNextRollAt] = useState<string | undefined>(undefined)
  const [loading, setLoading] = useState(true)
  const [rolling, setRolling] = useState(false)
  const [selectedWeekNum, setSelectedWeekNum] = useState<number | 'all'>('all')
  const [userInput, setUserInput] = useState('')
  const [feedback, setFeedback] = useState<AnswerResult | null>(null)
  const [checking, setChecking] = useState(false)
  const [hints, setHints] = useState<string[]>([])
  const [hintsRevealed, setHintsRevealed] = useState(0)
  const [solution, setSolution] = useState<{ steps: string[]; trap_warning?: string; geometric_intuition?: string } | null>(null)
  const [now, setNow] = useState(Date.now())
  const startedAt = useRef(Date.now())

  const refreshHistory = useCallback(() => {
    getDailyHistory(course, 30)
      .then(data => {
        setHistory(data.history)
        setNextRollAt(data.next_roll_at)
      })
      .catch(() => setHistory([]))
  }, [course])

  const loadDaily = useCallback(() => {
    setLoading(true)
    getDailyQuestion(course)
      .then(data => {
        setQuestion(data)
        setNextRollAt(data.next_roll_at)
        setFromHistory(false)
      })
      .catch(() => setQuestion(null))
      .finally(() => setLoading(false))
    refreshHistory()
  }, [course, refreshHistory])

  useEffect(() => {
    loadDaily()
  }, [loadDaily, refreshKey])

  useEffect(() => {
    if (!question) return
    setUserInput('')
    setFeedback(null)
    setHints([])
    setHintsRevealed(question.hints_revealed)
    setSolution(null)
    startedAt.current = Date.now()
  }, [question?.id])

  useEffect(() => {
    const timer = setInterval(() => setNow(Date.now()), 1000)
    return () => clearInterval(timer)
  }, [])

  const handleRoll = async () => {
    if (rolling) return
    setRolling(true)
    try {
      const weekParam = selectedWeekNum === 'all' ? undefined : selectedWeekNum
      const data = await rollDailyQuestion(course, question?.id ?? undefined, weekParam)
      setQuestion(data)
      setNextRollAt(data.next_roll_at)
      setFromHistory(false)
      onDataChange()
      refreshHistory()
    } finally {
      setRolling(false)
    }
  }

  const openHistoryEntry = async (entry: DailyHistoryEntry) => {
    setLoading(true)
    try {
      const data = await getQuestion(entry.question_id)
      setQuestion(data)
      setFromHistory(true)
    } finally {
      setLoading(false)
    }
  }

  const handleCheck = async () => {
    if (!question || !userInput.trim() || checking) return
    setChecking(true)
    try {
      const result = await checkAnswer({
        question_id: question.id,
        user_input: userInput,
        input_type: question.question_type,
        hints_revealed: hintsRevealed,
        solution_opened: Boolean(solution),
        time_spent_seconds: Math.round((Date.now() - startedAt.current) / 1000),
      })
      setFeedback(result)
      setHintsRevealed(result.hints_revealed)
      onDataChange()
      refreshHistory()
    } finally {
      setChecking(false)
    }
  }

  const handleHint = async () => {
    if (!question || hintsRevealed >= 3) return
    const level = hintsRevealed + 1
    const result = await revealHint(question.id, level)
    setHints(previous => [...previous, result.content])
    setHintsRevealed(level)
  }

  const handleSolution = async () => {
    if (!question) return
    const result = await revealSolution(question.id)
    setSolution(result)
  }

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64 text-[rgb(var(--color-muted))]">
        <div className="text-center"><div className="text-4xl mb-3 animate-pulse">🎲</div><p>Rolling today's question…</p></div>
      </div>
    )
  }

  return (
    <div className="max-w-3xl mx-auto space-y-5">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 className="text-lg font-bold text-[rgb(var(--color-text))] flex items-center gap-2">
            <Shuffle size={18} className="text-indigo-500" /> Daily Rollout
          </h2>
          <p className="text-xs text-[rgb(var(--color-muted))] flex items-center gap-1.5 mt-0.5">
            <Clock size={12} /> New question in {formatCountdown(nextRollAt, now)} (rolls at 10:00 AM)
          </p>
        </div>
        <div className="flex flex-wrap items-center gap-2">
          <select
            aria-label="Filter rollout by week"
            value={selectedWeekNum}
            onChange={e => setSelectedWeekNum(e.target.value === 'all' ? 'all' : Number(e.target.value))}
            className="px-3 py-2 rounded-xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] text-xs font-medium text-[rgb(var(--color-text))]"
          >
            <option value="all">All Weeks (1–12)</option>
            {Array.from({ length: 12 }, (_, idx) => idx + 1).map(w => (
              <option key={w} value={w}>
                Week {w} (50 Qs)
              </option>
            ))}
          </select>
          <button
            type="button"
            onClick={handleRoll}
            disabled={rolling}
            className="inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-indigo-600 text-white text-sm font-semibold shadow-sm shadow-indigo-600/30 hover:bg-indigo-500 disabled:opacity-60"
          >
            <RefreshCw size={15} className={rolling ? 'animate-spin' : ''} />
            {rolling ? 'Rolling…' : selectedWeekNum === 'all' ? 'Roll new question' : `Roll Week ${selectedWeekNum}`}
          </button>
        </div>
      </div>

      {!question ? (
        <div className="text-center py-16 text-[rgb(var(--color-muted))]">
          <p>No question available. Try rolling again.</p>
        </div>
      ) : (
        <div className="rounded-2xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] p-5 space-y-4">
          <div className="flex flex-wrap items-center gap-2 text-[11px]">
            <span className="px-2 py-0.5 rounded-full bg-indigo-500/15 text-indigo-600 dark:text-indigo-300 font-medium">
              Week {question.week_number}
            </span>
            <span className="px-2 py-0.5 rounded-full bg-slate-500/15 text-[rgb(var(--color-muted))] font-medium">{question.difficulty}</span>
            <span className="px-2 py-0.5 rounded-full bg-slate-500/15 text-[rgb(var(--color-muted))]">{question.source}</span>
            {question.is_pyq && (
              <span className="px-2 py-0.5 rounded-full bg-rose-500/15 text-rose-600 dark:text-rose-300 font-semibold">PYQ</span>
            )}
            {question.kind === 'roll' && (
              <span className="px-2 py-0.5 rounded-full bg-amber-500/15 text-amber-600 dark:text-amber-300">rolled</span>
            )}
            {fromHistory && (
              <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-cyan-500/15 text-cyan-600 dark:text-cyan-300">
                <CalendarDays size={11} /> from history
              </span>
            )}
            <SaveButton itemType="question" itemId={question.id} courseId={course} showLabel className="ml-auto" />
          </div>

          <div className="text-sm text-[rgb(var(--color-text))] leading-relaxed">
            <MathText text={question.prompt} />
          </div>

          <AnswerInput question={question} value={userInput} onChange={setUserInput} disabled={Boolean(feedback)} />

          <div className="flex flex-wrap items-center gap-2">
            <button
              type="button"
              onClick={handleCheck}
              disabled={checking || !userInput.trim() || Boolean(feedback)}
              className="px-4 py-2 rounded-xl bg-emerald-600 text-white text-sm font-semibold hover:bg-emerald-500 disabled:opacity-50"
            >
              {checking ? 'Checking…' : 'Check answer'}
            </button>
            <button
              type="button"
              onClick={handleHint}
              disabled={hintsRevealed >= 3}
              className="inline-flex items-center gap-1.5 px-3 py-2 rounded-xl border border-[rgb(var(--color-border))] text-xs font-medium text-[rgb(var(--color-muted))] hover:text-[rgb(var(--color-text))] disabled:opacity-50"
            >
              <Lightbulb size={14} /> Hint {Math.min(hintsRevealed + 1, 3)}/3
            </button>
            <button
              type="button"
              onClick={handleSolution}
              className="inline-flex items-center gap-1.5 px-3 py-2 rounded-xl border border-[rgb(var(--color-border))] text-xs font-medium text-[rgb(var(--color-muted))] hover:text-[rgb(var(--color-text))]"
            >
              <Eye size={14} /> Show solution
            </button>
          </div>

          {feedback && (
            <div
              className={`flex items-start gap-2 rounded-xl border px-3 py-2 text-sm ${
                feedback.is_correct
                  ? 'border-emerald-500/40 bg-emerald-500/10 text-emerald-600 dark:text-emerald-300'
                  : 'border-rose-500/40 bg-rose-500/10 text-rose-600 dark:text-rose-300'
              }`}
            >
              {feedback.is_correct ? <CheckCircle2 size={16} className="mt-0.5" /> : <XCircle size={16} className="mt-0.5" />}
              <span>{feedback.feedback}</span>
            </div>
          )}

          {hints.map((content, index) => (
            <div key={index} className="rounded-xl border border-amber-500/30 bg-amber-500/5 px-3 py-2 text-xs text-[rgb(var(--color-text))]">
              <span className="font-semibold text-amber-600 dark:text-amber-300">Hint {index + 1}: </span>
              <MathText text={content} />
            </div>
          ))}

          {solution && (
            <div className="rounded-xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-bg))] px-4 py-3 text-xs space-y-1.5">
              <p className="font-semibold text-[rgb(var(--color-text))]">Solution</p>
              <ol className="list-decimal ml-4 space-y-1 text-[rgb(var(--color-text))]">
                {solution.steps.map((step, index) => (
                  <li key={index}><MathText text={step} /></li>
                ))}
              </ol>
              {solution.trap_warning && (
                <p className="text-rose-600 dark:text-rose-300"><strong>Trap:</strong> <MathText text={solution.trap_warning} /></p>
              )}
            </div>
          )}
        </div>
      )}

      <div className="rounded-2xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] p-4">
        <h3 className="text-sm font-semibold text-[rgb(var(--color-text))] mb-3 flex items-center gap-2">
          <CalendarDays size={15} className="text-indigo-500" /> Previous daily questions
        </h3>
        {history.length === 0 ? (
          <p className="text-xs text-[rgb(var(--color-muted))]">No history yet — your daily questions will appear here.</p>
        ) : (
          <ul className="divide-y divide-[rgb(var(--color-border))]">
            {history.map(entry => (
              <li key={entry.date}>
                <button
                  type="button"
                  onClick={() => openHistoryEntry(entry)}
                  className="w-full text-left py-2.5 flex items-center gap-3 hover:bg-[rgb(var(--color-bg))] rounded-lg px-2"
                >
                  <span className="text-[11px] font-mono text-[rgb(var(--color-muted))] w-20 flex-shrink-0">{entry.date}</span>
                  <span className="text-[11px] text-[rgb(var(--color-muted))] w-14 flex-shrink-0">W{entry.week_number ?? '-'}</span>
                  <span className="text-xs text-[rgb(var(--color-text))] truncate flex-1">{entry.question_prompt}</span>
                  {entry.is_pyq && <span className="text-[10px] px-1.5 py-0.5 rounded bg-rose-500/15 text-rose-500">PYQ</span>}
                </button>
              </li>
            ))}
          </ul>
        )}
      </div>
    </div>
  )
}
