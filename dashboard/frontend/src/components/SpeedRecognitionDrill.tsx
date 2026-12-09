import { useCallback, useEffect, useMemo, useRef, useState } from 'react'
import { CheckCircle2, Flame, Timer, XCircle, Zap } from 'lucide-react'
import { getQuestions, getWeeks, logActivity } from '../services/api'
import type { CourseId, Question, Week } from '../types'
import { MathText } from '../utils/katex'

interface Props {
  course: CourseId
  refreshKey: number
  onDataChange: () => void
}

const ROUND_SECONDS = 15

function shuffle<T>(items: T[]): T[] {
  const copy = [...items]
  for (let i = copy.length - 1; i > 0; i -= 1) {
    const j = Math.floor(Math.random() * (i + 1))
    ;[copy[i], copy[j]] = [copy[j], copy[i]]
  }
  return copy
}

export function SpeedRecognitionDrill({ course, onDataChange }: Props) {
  const [pool, setPool] = useState<Question[]>([])
  const [topicNames, setTopicNames] = useState<string[]>([])
  const [loading, setLoading] = useState(true)
  const [round, setRound] = useState<Question | null>(null)
  const [options, setOptions] = useState<string[]>([])
  const [selected, setSelected] = useState<string | null>(null)
  const [revealed, setRevealed] = useState(false)
  const [timeLeft, setTimeLeft] = useState(ROUND_SECONDS)
  const [score, setScore] = useState(0)
  const [asked, setAsked] = useState(0)
  const [streak, setStreak] = useState(0)
  const [bestStreak, setBestStreak] = useState(0)
  const lastRoundId = useRef<string | null>(null)

  useEffect(() => {
    let cancelled = false
    setLoading(true)
    Promise.all([getQuestions({ course_id: course, limit: 500 }), getWeeks(course)])
      .then(([questions, weeks]: [Question[], Week[]]) => {
        if (cancelled) return
        const usable = questions.filter(question => question.topic_title)
        setPool(usable)
        const names = Array.from(new Set(weeks.flatMap(week => week.topics.map(topic => topic.title))))
        setTopicNames(names)
        setRound(null)
        setOptions([])
        setSelected(null)
        setRevealed(false)
        setScore(0)
        setAsked(0)
        setStreak(0)
        setBestStreak(0)
      })
      .catch(() => {
        if (!cancelled) {
          setPool([])
          setTopicNames([])
        }
      })
      .finally(() => {
        if (!cancelled) setLoading(false)
      })
    return () => {
      cancelled = true
    }
  }, [course])

  const nextRound = useCallback(() => {
    if (pool.length === 0) return
    let candidate = pool[Math.floor(Math.random() * pool.length)]
    if (pool.length > 1) {
      let guard = 0
      while (candidate.id === lastRoundId.current && guard < 12) {
        candidate = pool[Math.floor(Math.random() * pool.length)]
        guard += 1
      }
    }
    lastRoundId.current = candidate.id
    const correct = candidate.topic_title ?? ''
    const distractors = shuffle(topicNames.filter(name => name !== correct)).slice(0, 3)
    const built = shuffle([correct, ...distractors].filter(Boolean))
    setRound(candidate)
    setOptions(built)
    setSelected(null)
    setRevealed(false)
    setTimeLeft(ROUND_SECONDS)
  }, [pool, topicNames])

  useEffect(() => {
    if (!loading && pool.length > 0 && !round) {
      nextRound()
    }
  }, [loading, pool.length, round, nextRound])

  useEffect(() => {
    if (!round || revealed) return
    if (timeLeft <= 0) {
      setRevealed(true)
      setStreak(0)
      setAsked(value => value + 1)
      void logActivity('drill')
      onDataChange()
      return
    }
    const timer = window.setTimeout(() => setTimeLeft(value => value - 1), 1000)
    return () => window.clearTimeout(timer)
  }, [timeLeft, revealed, round, onDataChange])

  const choose = (option: string) => {
    if (!round || revealed) return
    setSelected(option)
    setRevealed(true)
    setAsked(value => value + 1)
    if (option === round.topic_title) {
      setScore(value => value + 1)
      setStreak(value => {
        const next = value + 1
        setBestStreak(best => Math.max(best, next))
        return next
      })
    } else {
      setStreak(0)
    }
    void logActivity('drill')
    onDataChange()
  }

  const accuracy = asked ? Math.round((score / asked) * 100) : 0
  const progress = (timeLeft / ROUND_SECONDS) * 100

  const timerColor = useMemo(() => {
    if (timeLeft > 9) return 'bg-emerald-500'
    if (timeLeft > 4) return 'bg-amber-500'
    return 'bg-rose-500'
  }, [timeLeft])

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64 text-[rgb(var(--color-muted))]">
        <div className="text-center"><div className="text-4xl mb-3 animate-pulse">⚡</div><p>Preparing the drill…</p></div>
      </div>
    )
  }

  if (!round) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="text-center space-y-2">
          <div className="text-4xl">⚡</div>
          <h3 className="text-lg font-semibold">Not enough tagged questions yet</h3>
          <p className="text-sm text-[rgb(var(--color-muted))]">Practice a few questions first, then come back.</p>
        </div>
      </div>
    )
  }

  return (
    <div className="max-w-2xl mx-auto space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <h2 className="text-lg font-semibold flex items-center gap-2">
          <Zap size={18} className="text-amber-500" /> 15-Second Recognition Drill
        </h2>
        <div className="flex items-center gap-3 text-xs text-[rgb(var(--color-muted))]">
          <span className="flex items-center gap-1"><Flame size={13} className="text-orange-500" /> Streak {streak}</span>
          <span>Best {bestStreak}</span>
          <span>{accuracy}% accuracy</span>
        </div>
      </div>

      <div className="rounded-2xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] p-5 space-y-4">
        <div className="flex items-center justify-between text-xs text-[rgb(var(--color-muted))]">
          <span>Question {asked + (revealed ? 0 : 1)}</span>
          <span className="flex items-center gap-1 font-semibold text-[rgb(var(--color-text))]">
            <Timer size={13} /> {timeLeft}s
          </span>
        </div>
        <div className="h-1.5 rounded-full bg-[rgb(var(--color-bg))] overflow-hidden">
          <div className={`h-full rounded-full transition-all ${timerColor}`} style={{ width: `${progress}%` }} />
        </div>

        <div className="text-sm leading-relaxed max-h-56 overflow-y-auto">
          <MathText text={round.prompt} />
        </div>

        <p className="text-xs font-medium text-[rgb(var(--color-muted))]">
          Which concept is this question testing?
        </p>

        <div className="grid gap-2">
          {options.map(option => {
            const isCorrect = option === round.topic_title
            const isChosen = option === selected
            let style = 'border-[rgb(var(--color-border))] hover:border-indigo-400/60 hover:bg-indigo-500/5'
            if (revealed && isCorrect) style = 'border-emerald-500 bg-emerald-500/10'
            else if (revealed && isChosen) style = 'border-rose-500 bg-rose-500/10'
            return (
              <button
                key={option}
                type="button"
                disabled={revealed}
                onClick={() => choose(option)}
                className={`text-left px-4 py-2.5 rounded-xl border text-sm transition-all flex items-center gap-2 ${style}`}
              >
                {revealed && isCorrect && <CheckCircle2 size={15} className="text-emerald-500" />}
                {revealed && isChosen && !isCorrect && <XCircle size={15} className="text-rose-500" />}
                <span>{option}</span>
              </button>
            )
          })}
        </div>

        {revealed && (
          <div className="flex flex-wrap items-center justify-between gap-3 pt-1">
            <p className="text-sm">
              {selected === round.topic_title ? (
                <span className="text-emerald-600 dark:text-emerald-400 font-semibold">Recognised it.</span>
              ) : (
                <span className="text-rose-600 dark:text-rose-400 font-semibold">
                  {selected ? 'Not this one' : 'Time up'} — it is <strong>{round.topic_title}</strong>.
                </span>
              )}
            </p>
            <button
              type="button"
              onClick={nextRound}
              className="px-5 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-sm font-semibold transition-all"
            >
              Next question
            </button>
          </div>
        )}
      </div>

      <p className="text-center text-xs text-[rgb(var(--color-muted))] opacity-70">
        The goal is pattern recognition: name the concept in under 15 seconds.
      </p>
    </div>
  )
}
