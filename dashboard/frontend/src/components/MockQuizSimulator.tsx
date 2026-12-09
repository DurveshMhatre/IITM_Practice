import { useCallback, useEffect, useMemo, useState } from 'react'
import {
  Award,
  CheckCircle2,
  ChevronLeft,
  ChevronRight,
  ClipboardCheck,
  Clock,
  Play,
  RotateCcw,
  ShieldCheck,
  XCircle,
} from 'lucide-react'
import { checkAnswer, getQuestions, getWeeks, logActivity, saveExamResult } from '../services/api'
import type { AnswerResult, CourseId, Question, Week } from '../types'
import { MathText } from '../utils/katex'
import { AnswerInput } from './AnswerInput'

interface Props {
  course: CourseId
  refreshKey: number
  onDataChange: () => void
}

interface Block {
  id: string
  label: string
  weeks: string
  minutes: number
  questionCount?: number
  isStrictWeekTest?: boolean
}

const BLOCKS: Block[] = [
  { id: 'Quiz 1', label: 'Quiz 1 · Weeks 1–4', weeks: '1,2,3,4', minutes: 15, questionCount: 10 },
  { id: 'Quiz 2', label: 'Quiz 2 · Weeks 5–8', weeks: '5,6,7,8', minutes: 15, questionCount: 10 },
  { id: 'End Term', label: 'End Term · Weeks 1–12', weeks: '1,2,3,4,5,6,7,8,9,10,11,12', minutes: 30, questionCount: 10 },
]

type Phase = 'setup' | 'running' | 'review'

function formatTime(total: number): string {
  const minutes = Math.floor(total / 60)
  const seconds = total % 60
  return `${String(minutes).padStart(2, '0')}:${String(seconds).padStart(2, '0')}`
}

export function MockQuizSimulator({ course, refreshKey, onDataChange }: Props) {
  const [phase, setPhase] = useState<Phase>('setup')
  const [block, setBlock] = useState<Block>(BLOCKS[0])
  const [weeksList, setWeeksList] = useState<Week[]>([])
  const [questions, setQuestions] = useState<Question[]>([])
  const [answers, setAnswers] = useState<Record<string, string>>({})
  const [index, setIndex] = useState(0)
  const [secondsLeft, setSecondsLeft] = useState(0)
  const [results, setResults] = useState<Record<string, AnswerResult>>({})
  const [submitting, setSubmitting] = useState(false)
  const [starting, setStarting] = useState(false)
  const [error, setError] = useState('')

  useEffect(() => {
    setPhase('setup')
    setQuestions([])
    setAnswers({})
    setResults({})
    setError('')
  }, [course])

  useEffect(() => {
    getWeeks(course)
      .then(data => setWeeksList(data))
      .catch(() => setWeeksList([]))
  }, [course, refreshKey])

  const start = async (selected: Block) => {
    setStarting(true)
    setError('')
    try {
      const data = await getQuestions({
        course_id: course,
        weeks: selected.weeks,
        limit: selected.questionCount ?? 10,
        random_order: true,
      })
      if (data.length === 0) {
        setError('No questions found for that block yet.')
        return
      }
      setBlock(selected)
      setQuestions(data)
      setAnswers({})
      setResults({})
      setIndex(0)
      setSecondsLeft(selected.minutes * 60)
      setPhase('running')
      void logActivity('mock_exam')
    } catch {
      setError('Could not load the mock exam. Is the backend running?')
    } finally {
      setStarting(false)
    }
  }

  const submit = useCallback(async () => {
    if (submitting || questions.length === 0) return
    setSubmitting(true)
    try {
      const collected: Record<string, AnswerResult> = {}
      await Promise.all(
        questions.map(async question => {
          const answer = (answers[question.id] ?? '').trim()
          if (!answer) return
          try {
            const result = await checkAnswer({
              question_id: question.id,
              user_input: answer,
              input_type: question.question_type,
            })
            collected[question.id] = result
          } catch {
            // A single failed check should not block the whole exam.
          }
        }),
      )
      const correct = Object.values(collected).filter(result => result.is_correct).length
      setResults(collected)
      await saveExamResult({
        course_id: course,
        exam_type: block.id,
        score: correct,
        total: questions.length,
        duration_seconds: block.minutes * 60 - secondsLeft,
        details: { answered: Object.keys(collected).length },
      })
      setPhase('review')
      onDataChange()
    } finally {
      setSubmitting(false)
    }
  }, [answers, block, course, onDataChange, questions, secondsLeft, submitting])

  useEffect(() => {
    if (phase !== 'running') return
    if (secondsLeft <= 0) {
      void submit()
      return
    }
    const timer = window.setTimeout(() => setSecondsLeft(value => value - 1), 1000)
    return () => window.clearTimeout(timer)
  }, [phase, secondsLeft, submit])

  const question = questions[index] ?? null
  const answeredCount = questions.filter(item => (answers[item.id] ?? '').trim()).length
  const score = useMemo(
    () => Object.values(results).filter(result => result.is_correct).length,
    [results],
  )

  if (phase === 'setup') {
    return (
      <div className="max-w-2xl mx-auto space-y-5">
        <div className="text-center space-y-2">
          <div className="text-4xl">📝</div>
          <h2 className="text-xl font-semibold">Timed Mock Exam</h2>
          <p className="text-sm text-[rgb(var(--color-muted))]">
            Ten questions from the selected block, against the clock. Answers are checked when you submit.
          </p>
        </div>

        {error && (
          <div className="rounded-xl border border-rose-500/40 bg-rose-500/10 px-4 py-3 text-sm text-rose-600 dark:text-rose-300">
            {error}
          </div>
        )}

        <div className="grid gap-3">
          {BLOCKS.map(item => (
            <button
              key={item.id}
              type="button"
              disabled={starting}
              onClick={() => void start(item)}
              className="text-left rounded-2xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] p-5 hover:border-indigo-500/60 hover:bg-indigo-500/5 transition-all disabled:opacity-50"
            >
              <div className="flex items-center justify-between">
                <div>
                  <p className="font-semibold text-sm">{item.label}</p>
                  <p className="text-xs text-[rgb(var(--color-muted))] mt-1">
                    10 questions · {item.minutes} minutes
                  </p>
                </div>
                <Play size={16} className="text-indigo-500" />
              </div>
            </button>
          ))}
        </div>

        <div className="space-y-3 pt-2">
          <div className="flex items-center justify-between">
            <h3 className="text-sm font-semibold flex items-center gap-1.5">
              <ShieldCheck size={16} className="text-emerald-500" />
              Strict Week Mastery Test
            </h3>
            <span className="text-[11px] text-[rgb(var(--color-muted))]">
              20 Qs · 25 min · No hints · ≥ 75% to pass
            </span>
          </div>
          <div className="grid grid-cols-2 sm:grid-cols-3 gap-2.5">
            {weeksList.map(w => (
              <button
                key={w.id}
                type="button"
                disabled={starting}
                onClick={() =>
                  void start({
                    id: `Week ${w.week_number} Mastery`,
                    label: `Week ${w.week_number} Strict Mastery`,
                    weeks: String(w.week_number),
                    minutes: 25,
                    questionCount: 20,
                    isStrictWeekTest: true,
                  })
                }
                className={`text-left rounded-xl border p-3 transition-all hover:border-emerald-500/60 hover:bg-emerald-500/5 disabled:opacity-50 ${
                  w.exam_ready
                    ? 'border-emerald-500/40 bg-emerald-500/5'
                    : 'border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))]'
                }`}
              >
                <div className="flex items-center justify-between gap-1">
                  <span className="text-xs font-bold">Week {w.week_number}</span>
                  {w.exam_ready ? (
                    <span className="text-[10px] px-1.5 py-0.5 rounded-full bg-emerald-500/20 text-emerald-600 dark:text-emerald-300 font-semibold">
                      ✓ Ready
                    </span>
                  ) : (
                    <Play size={12} className="text-indigo-500" />
                  )}
                </div>
                <p className="text-[11px] text-[rgb(var(--color-muted))] truncate mt-0.5">{w.title}</p>
              </button>
            ))}
          </div>
        </div>

        <p className="text-center text-xs text-[rgb(var(--color-muted))] opacity-70">
          Your score is saved to analytics when you submit or time runs out.
        </p>
      </div>
    )
  }

  if (phase === 'review') {
    const percent = questions.length ? Math.round((score / questions.length) * 100) : 0
    return (
      <div className="max-w-3xl mx-auto space-y-4">
        <div className="rounded-2xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] p-6 text-center">
          <ClipboardCheck size={28} className="mx-auto text-indigo-500 mb-2" />
          <h2 className="text-xl font-semibold">{block.id} result</h2>
          <p className="text-3xl font-bold mt-2">{score} / {questions.length}</p>
          <p className="text-sm text-[rgb(var(--color-muted))] mt-1">{percent}% · saved to analytics</p>
          {block.isStrictWeekTest && (
            <div
              className={`inline-flex items-center gap-1.5 mt-3 px-3 py-1 rounded-full text-xs font-semibold border ${
                percent >= 75
                  ? 'bg-emerald-500/15 text-emerald-600 dark:text-emerald-300 border-emerald-500/30'
                  : 'bg-rose-500/15 text-rose-600 dark:text-rose-300 border-rose-500/30'
              }`}
            >
              <Award size={14} />
              {percent >= 75
                ? 'Passed (≥ 75%) — Week marked Exam-Ready!'
                : 'Below 75% — Review mistakes and retake to unlock Exam-Ready'}
            </div>
          )}
          <div className="flex justify-center gap-2 mt-4">
            <button
              type="button"
              onClick={() => setPhase('setup')}
              className="px-4 py-2 rounded-xl border border-[rgb(var(--color-border))] text-sm"
            >
              Choose another block
            </button>
            <button
              type="button"
              onClick={() => void start(block)}
              className="flex items-center gap-1.5 px-4 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-sm font-semibold"
            >
              <RotateCcw size={14} /> Retake
            </button>
          </div>
        </div>

        <div className="space-y-2">
          {questions.map((item, itemIndex) => {
            const result = results[item.id]
            const answer = answers[item.id]
            const correct = result?.is_correct === true
            return (
              <div
                key={item.id}
                className={`rounded-xl border p-4 ${
                  correct
                    ? 'border-emerald-500/30 bg-emerald-500/5'
                    : 'border-rose-500/30 bg-rose-500/5'
                }`}
              >
                <div className="flex items-start gap-2">
                  {correct ? (
                    <CheckCircle2 size={16} className="text-emerald-500 mt-0.5 flex-shrink-0" />
                  ) : (
                    <XCircle size={16} className="text-rose-500 mt-0.5 flex-shrink-0" />
                  )}
                  <div className="min-w-0 flex-1 space-y-1">
                    <p className="text-xs text-[rgb(var(--color-muted))]">
                      Q{itemIndex + 1} · Week {item.week_number} · {item.topic_title ?? item.source}
                    </p>
                    <div className="text-sm">
                      <MathText text={item.prompt} />
                    </div>
                    <p className="text-xs text-[rgb(var(--color-muted))]">
                      Your answer: <strong className="text-[rgb(var(--color-text))]">{answer || 'not answered'}</strong>
                    </p>
                    {result && !correct && (
                      <p className="text-xs text-[rgb(var(--color-muted))]">{result.feedback}</p>
                    )}
                  </div>
                </div>
              </div>
            )
          })}
        </div>
      </div>
    )
  }

  if (!question) {
    return (
      <div className="flex items-center justify-center h-64 text-sm text-[rgb(var(--color-muted))]">
        Loading exam…
      </div>
    )
  }

  return (
    <div className="max-w-3xl mx-auto space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 className="text-lg font-semibold flex items-center gap-2">
            <ClipboardCheck size={18} className="text-indigo-500" /> {block.id}
          </h2>
          <p className="text-xs text-[rgb(var(--color-muted))]">
            {answeredCount}/{questions.length} answered
          </p>
        </div>
        <div className={`flex items-center gap-1.5 px-3 py-1.5 rounded-lg border text-sm font-semibold ${
          secondsLeft <= 60
            ? 'border-rose-500/40 text-rose-600 dark:text-rose-400'
            : 'border-[rgb(var(--color-border))] text-[rgb(var(--color-text))]'
        }`}>
          <Clock size={15} /> {formatTime(secondsLeft)}
        </div>
      </div>

      <div className="flex flex-wrap gap-1.5">
        {questions.map((item, itemIndex) => {
          const answered = (answers[item.id] ?? '').trim().length > 0
          return (
            <button
              key={item.id}
              type="button"
              onClick={() => setIndex(itemIndex)}
              className={`w-8 h-8 rounded-lg text-xs font-semibold border transition-all ${
                itemIndex === index
                  ? 'border-indigo-500 bg-indigo-500/15 text-indigo-600 dark:text-indigo-300'
                  : answered
                    ? 'border-emerald-500/40 bg-emerald-500/10 text-emerald-600 dark:text-emerald-400'
                    : 'border-[rgb(var(--color-border))] text-[rgb(var(--color-muted))]'
              }`}
            >
              {itemIndex + 1}
            </button>
          )
        })}
      </div>

      <div className="rounded-2xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] p-6 space-y-4">
        <div className="flex items-center justify-between text-xs text-[rgb(var(--color-muted))]">
          <span>Question {index + 1} of {questions.length} · Week {question.week_number}</span>
          <span>{question.difficulty}</span>
        </div>
        <div className="text-base leading-relaxed">
          <MathText text={question.prompt} />
        </div>
        <AnswerInput
          question={question}
          value={answers[question.id] ?? ''}
          onChange={value => setAnswers(previous => ({ ...previous, [question.id]: value }))}
          disabled={submitting}
        />
      </div>

      <div className="flex flex-wrap items-center justify-between gap-2">
        <div className="flex gap-2">
          <button
            type="button"
            onClick={() => setIndex(value => Math.max(value - 1, 0))}
            disabled={index === 0}
            className="flex items-center gap-1 px-4 py-2 rounded-xl border border-[rgb(var(--color-border))] text-sm disabled:opacity-40"
          >
            <ChevronLeft size={15} /> Prev
          </button>
          <button
            type="button"
            onClick={() => setIndex(value => Math.min(value + 1, questions.length - 1))}
            disabled={index >= questions.length - 1}
            className="flex items-center gap-1 px-4 py-2 rounded-xl border border-[rgb(var(--color-border))] text-sm disabled:opacity-40"
          >
            Next <ChevronRight size={15} />
          </button>
        </div>
        <button
          type="button"
          onClick={() => void submit()}
          disabled={submitting}
          className="px-5 py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-sm font-semibold disabled:opacity-50"
        >
          {submitting ? 'Marking…' : 'Submit exam'}
        </button>
      </div>
    </div>
  )
}
