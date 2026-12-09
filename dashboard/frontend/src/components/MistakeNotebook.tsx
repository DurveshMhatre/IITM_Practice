import { useEffect, useState } from 'react'
import { CheckCircle2, ClipboardList, RotateCcw } from 'lucide-react'
import { getMistakes, resolveMistake } from '../services/api'
import type { CourseId, Mistake } from '../types'
import { MathText } from '../utils/katex'

interface Props {
  course: CourseId
  refreshKey: number
  onReview: (questionId: string) => void
  onDataChange: () => void
}

const CATEGORY_STYLES: Record<string, string> = {
  calculation_slip: 'bg-blue-500/15 text-blue-600 dark:text-blue-300 border-blue-500/30',
  formula_forgotten: 'bg-purple-500/15 text-purple-600 dark:text-purple-300 border-purple-500/30',
  trap_fallen: 'bg-amber-500/15 text-amber-600 dark:text-amber-300 border-amber-500/30',
  concept_gap: 'bg-rose-500/15 text-rose-600 dark:text-rose-300 border-rose-500/30',
  limits_error: 'bg-cyan-500/15 text-cyan-600 dark:text-cyan-300 border-cyan-500/30',
  arithmetic: 'bg-blue-500/15 text-blue-600 dark:text-blue-300 border-blue-500/30',
  formula: 'bg-purple-500/15 text-purple-600 dark:text-purple-300 border-purple-500/30',
  trap: 'bg-amber-500/15 text-amber-600 dark:text-amber-300 border-amber-500/30',
  concept: 'bg-rose-500/15 text-rose-600 dark:text-rose-300 border-rose-500/30',
  limits: 'bg-cyan-500/15 text-cyan-600 dark:text-cyan-300 border-cyan-500/30',
}

const CATEGORY_LABELS: Record<string, string> = {
  calculation_slip: '🔢 Arithmetic slip',
  formula_forgotten: '📐 Formula forgotten',
  trap_fallen: '⚠️ Exam trap',
  concept_gap: '🧠 Concept gap',
  limits_error: '∫ Limits error',
  arithmetic: '🔢 Arithmetic',
  formula: '📐 Formula',
  trap: '⚠️ Exam trap',
  concept: '🧠 Concept',
  limits: '∫ Limit error',
}

const CATEGORY_BAR_COLORS: Record<string, string> = {
  calculation_slip: 'bg-blue-500',
  formula_forgotten: 'bg-purple-500',
  trap_fallen: 'bg-amber-500',
  concept_gap: 'bg-rose-500',
  limits_error: 'bg-cyan-500',
}

function normalizeCategory(cat: string): string {
  const map: Record<string, string> = {
    arithmetic: 'calculation_slip',
    formula: 'formula_forgotten',
    trap: 'trap_fallen',
    concept: 'concept_gap',
    limits: 'limits_error',
  }
  return map[cat] ?? cat
}

export function MistakeNotebook({ course, refreshKey, onReview, onDataChange }: Props) {
  const [mistakes, setMistakes] = useState<Mistake[]>([])
  const [loading, setLoading] = useState(false)
  const [resolving, setResolving] = useState<number | null>(null)
  const [showResolved, setShowResolved] = useState(false)
  const [categoryFilter, setCategoryFilter] = useState<string>('all')

  useEffect(() => {
    let cancelled = false
    setLoading(true)
    getMistakes(course, showResolved)
      .then(data => {
        if (!cancelled) setMistakes(Array.isArray(data) ? data : [])
      })
      .catch(() => {
        if (!cancelled) setMistakes([])
      })
      .finally(() => {
        if (!cancelled) setLoading(false)
      })
    return () => {
      cancelled = true
    }
  }, [course, refreshKey, showResolved])

  const handleResolve = async (id: number) => {
    setResolving(id)
    try {
      await resolveMistake(id)
      setMistakes(previous => previous.filter(item => item.id !== id))
      onDataChange()
    } finally {
      setResolving(null)
    }
  }

  return (
    <div className="max-w-3xl mx-auto space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <h2 className="text-lg font-semibold flex items-center gap-2">
          <ClipboardList size={18} className="text-rose-500" /> Mistake Notebook
        </h2>
        <div className="flex items-center gap-2">
          <span className="text-sm text-[rgb(var(--color-muted))]">{mistakes.length} shown</span>
          <button
            type="button"
            onClick={() => setShowResolved(value => !value)}
            className="px-3 py-1.5 rounded-lg border border-[rgb(var(--color-border))] text-xs text-[rgb(var(--color-muted))] hover:text-[rgb(var(--color-text))]"
          >
            {showResolved ? 'Show open' : 'Show resolved'}
          </button>
        </div>
      </div>

      {!loading && mistakes.length > 0 && (() => {
        const counts: Record<string, number> = {}
        for (const m of mistakes) {
          const k = normalizeCategory(m.diagnostic_category)
          counts[k] = (counts[k] ?? 0) + 1
        }
        const entries = Object.entries(counts).sort((a, b) => b[1] - a[1])
        return (
          <div className="rounded-2xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] p-4 space-y-3">
            <div className="flex items-center justify-between">
              <p className="text-xs font-semibold text-[rgb(var(--color-text))]">
                Mistake Type Breakdown ({mistakes.length} total)
              </p>
              {categoryFilter !== 'all' && (
                <button
                  type="button"
                  onClick={() => setCategoryFilter('all')}
                  className="text-xs text-indigo-500 hover:underline"
                >
                  Clear filter
                </button>
              )}
            </div>
            <div className="h-2.5 w-full rounded-full overflow-hidden flex bg-[rgb(var(--color-border))]">
              {entries.map(([cat, count]) => (
                <div
                  key={cat}
                  style={{ width: `${(count / mistakes.length) * 100}%` }}
                  className={CATEGORY_BAR_COLORS[cat] ?? 'bg-slate-500'}
                  title={`${CATEGORY_LABELS[cat] ?? cat}: ${count}`}
                />
              ))}
            </div>
            <div className="flex flex-wrap gap-2">
              <button
                type="button"
                onClick={() => setCategoryFilter('all')}
                className={`text-xs px-2.5 py-1 rounded-full border transition-all ${
                  categoryFilter === 'all'
                    ? 'border-indigo-500 bg-indigo-500/15 text-indigo-600 dark:text-indigo-300 font-semibold'
                    : 'border-[rgb(var(--color-border))] text-[rgb(var(--color-muted))]'
                }`}
              >
                All ({mistakes.length})
              </button>
              {entries.map(([cat, count]) => {
                const pct = Math.round((count / mistakes.length) * 100)
                const active = categoryFilter === cat
                return (
                  <button
                    key={cat}
                    type="button"
                    onClick={() => setCategoryFilter(active ? 'all' : cat)}
                    className={`text-xs px-2.5 py-1 rounded-full border transition-all ${
                      active
                        ? 'ring-2 ring-indigo-500/50 font-semibold ' + (CATEGORY_STYLES[cat] ?? '')
                        : CATEGORY_STYLES[cat] ?? 'border-[rgb(var(--color-border))] text-[rgb(var(--color-muted))]'
                    }`}
                  >
                    {CATEGORY_LABELS[cat] ?? cat} · {count} ({pct}%)
                  </button>
                )
              })}
            </div>
          </div>
        )
      })()}

      {loading ? (
        <div className="flex items-center justify-center h-64 text-[rgb(var(--color-muted))]">
          <div className="text-center"><div className="text-4xl mb-3 animate-pulse">📔</div><p>Loading notebook…</p></div>
        </div>
      ) : mistakes.length === 0 ? (
        <div className="flex items-center justify-center h-64">
          <div className="text-center space-y-3">
            <div className="text-5xl">{showResolved ? '🗂️' : '✅'}</div>
            <h3 className="text-xl font-semibold">{showResolved ? 'Nothing resolved yet' : 'Notebook clear'}</h3>
            <p className="text-[rgb(var(--color-muted))] text-sm">
              {showResolved
                ? 'Resolved mistakes will appear here as a record of what you fixed.'
                : 'No open mistakes. Wrong answers get tagged here automatically.'}
            </p>
          </div>
        </div>
      ) : (
        <div className="space-y-3">
          {mistakes
            .filter(item => categoryFilter === 'all' || normalizeCategory(item.diagnostic_category) === categoryFilter)
            .map(item => {
            const catStyle = CATEGORY_STYLES[item.diagnostic_category] ?? 'bg-slate-500/15 text-slate-600 dark:text-slate-300 border-slate-500/30'
            const catLabel = CATEGORY_LABELS[item.diagnostic_category] ?? item.diagnostic_category
            return (
              <div
                key={item.id}
                className="rounded-2xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] p-5"
              >
                <div className="flex items-start justify-between gap-4">
                  <div className="flex-1 min-w-0 space-y-2">
                    {item.question_prompt && (
                      <p className="text-sm text-[rgb(var(--color-text))] line-clamp-3">
                        <MathText text={item.question_prompt} />
                      </p>
                    )}
                    <div className="flex flex-wrap items-center gap-2">
                      <span className={`text-xs px-2 py-0.5 rounded-full border ${catStyle}`}>{catLabel}</span>
                      {item.week_number && (
                        <span className="text-xs text-[rgb(var(--color-muted))]">Week {item.week_number}</span>
                      )}
                      {item.difficulty && (
                        <span className="text-xs text-[rgb(var(--color-muted))]">{item.difficulty}</span>
                      )}
                      <span className="text-xs text-[rgb(var(--color-muted))]">
                        {new Date(item.created_at).toLocaleDateString()}
                      </span>
                    </div>
                    {item.user_notes && (
                      <p className="text-xs text-[rgb(var(--color-muted))] italic">{item.user_notes}</p>
                    )}
                  </div>
                  <div className="flex flex-col sm:flex-row gap-2 flex-shrink-0">
                    <button
                      type="button"
                      onClick={() => onReview(item.question_id)}
                      className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg border border-indigo-500/40 text-indigo-600 dark:text-indigo-400 hover:bg-indigo-500/10 text-xs font-medium transition-all"
                      title="Open this question in the practice arena"
                    >
                      <RotateCcw size={13} /> Review
                    </button>
                    {!item.resolved && (
                      <button
                        type="button"
                        onClick={() => void handleResolve(item.id)}
                        disabled={resolving === item.id}
                        className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg border border-emerald-500/40 text-emerald-600 dark:text-emerald-400 hover:bg-emerald-500/10 text-xs font-medium transition-all disabled:opacity-40"
                      >
                        <CheckCircle2 size={13} /> {resolving === item.id ? '…' : 'Resolved'}
                      </button>
                    )}
                  </div>
                </div>
              </div>
            )
          })}
        </div>
      )}
    </div>
  )
}
