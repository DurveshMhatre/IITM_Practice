import { useEffect, useState } from 'react'
import { BookOpenCheck, Layers, RefreshCw } from 'lucide-react'
import { getDueFlashcards, getFlashcardStats, getFlashcards, reviewFlashcard } from '../services/api'
import type { CourseId, Flashcard, FlashcardStats } from '../types'
import { MathText } from '../utils/katex'
import { SaveButton } from './SaveButton'

interface Props {
  course: CourseId
  refreshKey: number
  onDataChange: () => void
}

const RATINGS = [
  { rating: 1, label: 'Forgot', sub: 'again', color: 'border-rose-500/40 text-rose-600 dark:text-rose-400 hover:bg-rose-500/10' },
  { rating: 2, label: 'Hard', sub: 'short', color: 'border-amber-500/40 text-amber-600 dark:text-amber-400 hover:bg-amber-500/10' },
  { rating: 3, label: 'Good', sub: 'normal', color: 'border-blue-500/40 text-blue-600 dark:text-blue-400 hover:bg-blue-500/10' },
  { rating: 4, label: 'Easy', sub: 'long', color: 'border-emerald-500/40 text-emerald-600 dark:text-emerald-400 hover:bg-emerald-500/10' },
]

function formulaText(card: Flashcard): string {
  const formula = card.formula_latex.trim()
  return formula.startsWith('$') ? formula : `$${formula}$`
}

export function FlashcardViewer({ course, refreshKey, onDataChange }: Props) {
  const [cards, setCards] = useState<Flashcard[]>([])
  const [stats, setStats] = useState<FlashcardStats | null>(null)
  const [mode, setMode] = useState<'due' | 'all'>('due')
  const [currentIdx, setCurrentIdx] = useState(0)
  const [flipped, setFlipped] = useState(false)
  const [loading, setLoading] = useState(true)
  const [rating, setRating] = useState(false)
  const [message, setMessage] = useState('')

  useEffect(() => {
    let cancelled = false
    setLoading(true)
    setCurrentIdx(0)
    setFlipped(false)
    setMessage('')
    const loader = mode === 'due' ? getDueFlashcards(course) : getFlashcards(course)
    Promise.all([loader, getFlashcardStats(course)])
      .then(([cardData, statsData]) => {
        if (cancelled) return
        setCards(cardData)
        setStats(statsData)
      })
      .catch(() => {
        if (!cancelled) setCards([])
      })
      .finally(() => {
        if (!cancelled) setLoading(false)
      })
    return () => {
      cancelled = true
    }
  }, [course, mode, refreshKey])

  const card = cards[currentIdx] ?? null

  const handleRate = async (value: number) => {
    if (!card || rating) return
    setRating(true)
    try {
      const result = await reviewFlashcard(card.id, value)
      setMessage(`Rated. Next review in ${result.interval_days} day${result.interval_days === 1 ? '' : 's'}.`)
      setCards(previous => previous.filter(item => item.id !== card.id))
      setFlipped(false)
      onDataChange()
    } finally {
      setRating(false)
    }
  }

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64 text-[rgb(var(--color-muted))]">
        <div className="text-center"><div className="text-4xl mb-3 animate-pulse">🃏</div><p>Loading flashcards…</p></div>
      </div>
    )
  }

  return (
    <div className="max-w-2xl mx-auto space-y-5">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div className="flex gap-1 bg-[rgb(var(--color-bg))] rounded-lg p-1 border border-[rgb(var(--color-border))]">
          <button
            type="button"
            onClick={() => setMode('due')}
            className={`flex items-center gap-1.5 px-3 py-1.5 rounded-md text-xs font-medium ${mode === 'due' ? 'bg-[rgb(var(--color-surface))] shadow-sm' : 'text-[rgb(var(--color-muted))]'}`}
          >
            <BookOpenCheck size={13} /> Due today {stats ? `(${stats.due})` : ''}
          </button>
          <button
            type="button"
            onClick={() => setMode('all')}
            className={`flex items-center gap-1.5 px-3 py-1.5 rounded-md text-xs font-medium ${mode === 'all' ? 'bg-[rgb(var(--color-surface))] shadow-sm' : 'text-[rgb(var(--color-muted))]'}`}
          >
            <Layers size={13} /> All cards {stats ? `(${stats.total})` : ''}
          </button>
        </div>
        <div className="flex items-center gap-2 text-xs text-[rgb(var(--color-muted))]">
          <RefreshCw size={12} />
          {stats ? `${stats.reviewed_today} reviewed today` : ''}
        </div>
      </div>

      {!card ? (
        <div className="flex items-center justify-center h-64">
          <div className="text-center space-y-3">
            <div className="text-5xl">🎉</div>
            <h3 className="text-xl font-semibold">All caught up</h3>
            <p className="text-[rgb(var(--color-muted))] text-sm">
              {mode === 'due' ? 'No flashcards due today. Switch to All cards for extra review.' : 'No flashcards found for this course.'}
            </p>
          </div>
        </div>
      ) : (
        <>
          <div className="flex items-center justify-between text-sm text-[rgb(var(--color-muted))]">
            <span>Card {currentIdx + 1} of {cards.length}</span>
            <div className="flex items-center gap-2">
              <span>{message}</span>
              <SaveButton itemType="flashcard" itemId={card.id} courseId={course} showLabel />
            </div>
          </div>

          <div className="flip-card h-80 cursor-pointer" onClick={() => setFlipped(value => !value)}>
            <div className={`flip-card-inner h-full ${flipped ? 'flipped' : ''}`}>
              <div className="flip-card-front rounded-2xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] flex flex-col items-center justify-center p-8 gap-4">
                <span className="text-xs font-semibold text-[rgb(var(--color-muted))] uppercase tracking-widest">Concept</span>
                <h2 className="text-2xl font-bold text-center text-[rgb(var(--color-text))]">{card.concept_name}</h2>
                <p className="text-xs text-[rgb(var(--color-muted))] mt-4">Click to flip</p>
              </div>

              <div className="flip-card-back rounded-2xl border border-indigo-500/40 bg-[rgb(var(--color-surface))] flex flex-col p-6 gap-3 overflow-y-auto">
                <span className="text-xs font-semibold text-indigo-500 dark:text-indigo-400 uppercase tracking-widest">Formula</span>
                <div className="text-lg bg-[rgb(var(--color-bg))] rounded-xl p-4 text-center overflow-x-auto">
                  <MathText text={formulaText(card)} />
                </div>
                {card.key_insight && (
                  <div className="text-sm text-[rgb(var(--color-text))] bg-blue-500/10 border border-blue-500/20 rounded-lg p-3">
                    <span className="font-semibold text-blue-600 dark:text-blue-300">Key insight: </span>
                    <MathText text={card.key_insight} />
                  </div>
                )}
                {card.exam_tip && (
                  <div className="text-sm text-amber-700 dark:text-amber-200 bg-amber-500/10 border border-amber-500/20 rounded-lg p-3">
                    <span className="font-semibold">Exam tip: </span>
                    <MathText text={card.exam_tip} />
                  </div>
                )}
              </div>
            </div>
          </div>

          {flipped ? (
            <div className="grid grid-cols-4 gap-2">
              {RATINGS.map(item => (
                <button
                  key={item.rating}
                  type="button"
                  onClick={() => void handleRate(item.rating)}
                  disabled={rating}
                  className={`flex flex-col items-center py-3 px-2 rounded-xl border text-sm font-semibold transition-all ${item.color} disabled:opacity-40`}
                >
                  {item.label}
                  <span className="text-xs font-normal opacity-70">{item.sub}</span>
                </button>
              ))}
            </div>
          ) : (
            <p className="text-center text-xs text-[rgb(var(--color-muted))] opacity-60">
              Flip the card, then rate your recall. SM-2 schedules the next review.
            </p>
          )}
        </>
      )}
    </div>
  )
}
