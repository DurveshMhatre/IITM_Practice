import { useCallback, useEffect, useState } from 'react'
import { Archive, ArrowRight, RotateCcw, Search } from 'lucide-react'
import { getQuestions, reattemptQuestion } from '../services/api'
import type { CourseId, Question } from '../types'
import { MathText } from '../utils/katex'

interface Props {
  course: CourseId
  refreshKey: number
  onDataChange: () => void
  onGoToPractice: (questionId: string) => void
}

export function ArchiveSection({ course, refreshKey, onDataChange, onGoToPractice }: Props) {
  const [questions, setQuestions] = useState<Question[]>([])
  const [loading, setLoading] = useState(true)
  const [weekFilter, setWeekFilter] = useState<number | 'all'>('all')
  const [search, setSearch] = useState('')
  const [busyId, setBusyId] = useState<string | null>(null)
  const [banner, setBanner] = useState('')

  const loadArchived = useCallback(() => {
    setLoading(true)
    getQuestions({
      course_id: course,
      weeks: weekFilter === 'all' ? undefined : String(weekFilter),
      search: search.trim() || undefined,
      archived: true,
      limit: 500,
    })
      .then(data => setQuestions(data))
      .catch(() => setQuestions([]))
      .finally(() => setLoading(false))
  }, [course, weekFilter, search])

  useEffect(() => {
    loadArchived()
  }, [loadArchived, refreshKey])

  const handleReattempt = async (q: Question, jumpToPractice: boolean) => {
    setBusyId(q.id)
    try {
      await reattemptQuestion(q.id)
      setQuestions(prev => prev.filter(item => item.id !== q.id))
      onDataChange()
      if (jumpToPractice) {
        onGoToPractice(q.id)
      } else {
        setBanner(`Queued "${q.topic_title ?? q.id}" at the front of Practice Arena (before new questions).`)
      }
    } finally {
      setBusyId(null)
    }
  }

  return (
    <div className="max-w-4xl mx-auto space-y-5">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 className="text-lg font-bold text-[rgb(var(--color-text))] flex items-center gap-2">
            <Archive size={18} className="text-indigo-500" /> Archived Questions
          </h2>
          <p className="text-xs text-[rgb(var(--color-muted))] mt-0.5">
            Old attempted questions archived after a week rollout. Click Reattempt to place a question at the front of Practice Arena.
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2">
          <div className="relative">
            <Search size={14} className="absolute left-3 top-1/2 -translate-y-1/2 text-[rgb(var(--color-muted))]" />
            <input
              type="text"
              value={search}
              onChange={e => setSearch(e.target.value)}
              placeholder="Search archived..."
              className="pl-8 pr-3 py-1.5 rounded-xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] text-xs text-[rgb(var(--color-text))] w-44"
            />
          </div>
          <select
            aria-label="Filter archived questions by week"
            value={weekFilter}
            onChange={e => setWeekFilter(e.target.value === 'all' ? 'all' : Number(e.target.value))}
            className="px-3 py-1.5 rounded-xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] text-xs font-medium text-[rgb(var(--color-text))]"
          >
            <option value="all">All Weeks (1–12)</option>
            {Array.from({ length: 12 }, (_, idx) => idx + 1).map(w => (
              <option key={w} value={w}>
                Week {w}
              </option>
            ))}
          </select>
        </div>
      </div>

      {banner && (
        <div className="rounded-xl border border-indigo-500/30 bg-indigo-500/10 px-4 py-2.5 text-xs text-indigo-700 dark:text-indigo-300 flex items-center justify-between">
          <span>{banner}</span>
          <button type="button" onClick={() => setBanner('')} className="underline ml-3">
            Dismiss
          </button>
        </div>
      )}

      {loading ? (
        <div className="text-center py-16 text-sm text-[rgb(var(--color-muted))]">Loading archive…</div>
      ) : questions.length === 0 ? (
        <div className="rounded-2xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] p-12 text-center text-[rgb(var(--color-muted))]">
          <Archive size={32} className="mx-auto mb-3 opacity-50" />
          <p className="font-medium text-[rgb(var(--color-text))]">No archived questions yet.</p>
          <p className="text-xs mt-1">
            When you finish a week and click <strong>Rollout Week</strong> in Practice, attempted questions move here.
          </p>
        </div>
      ) : (
        <div className="space-y-3">
          <p className="text-xs text-[rgb(var(--color-muted))]">
            Showing {questions.length} archived question{questions.length === 1 ? '' : 's'}
          </p>
          {questions.map(q => (
            <div
              key={q.id}
              className="rounded-2xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] p-4 space-y-3"
            >
              <div className="flex flex-wrap items-center gap-2 text-[11px]">
                <span className="px-2 py-0.5 rounded-full bg-indigo-500/15 text-indigo-600 dark:text-indigo-300 font-medium">
                  Week {q.week_number}
                </span>
                {q.batch_number && (
                  <span className="px-2 py-0.5 rounded-full bg-slate-500/15 text-[rgb(var(--color-muted))]">
                    Batch {q.batch_number}
                  </span>
                )}
                <span className="px-2 py-0.5 rounded-full bg-slate-500/15 text-[rgb(var(--color-muted))]">
                  {q.difficulty}
                </span>
                <span className="px-2 py-0.5 rounded-full bg-emerald-500/15 text-emerald-600 dark:text-emerald-300 capitalize">
                  {q.status.replace('_', ' ')}
                </span>
                {q.topic_title && (
                  <span className="text-[rgb(var(--color-muted))] truncate max-w-xs">{q.topic_title}</span>
                )}

                <div className="ml-auto flex items-center gap-2">
                  <button
                    type="button"
                    disabled={busyId === q.id}
                    onClick={() => void handleReattempt(q, false)}
                    className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl border border-indigo-500/30 bg-indigo-500/10 text-indigo-600 dark:text-indigo-300 text-xs font-semibold hover:bg-indigo-500/20 disabled:opacity-50"
                  >
                    <RotateCcw size={12} /> Reattempt
                  </button>
                  <button
                    type="button"
                    disabled={busyId === q.id}
                    onClick={() => void handleReattempt(q, true)}
                    className="inline-flex items-center gap-1 px-3 py-1.5 rounded-xl bg-indigo-600 text-white text-xs font-semibold hover:bg-indigo-500 disabled:opacity-50"
                  >
                    Reattempt Now <ArrowRight size={12} />
                  </button>
                </div>
              </div>

              <div className="text-sm text-[rgb(var(--color-text))] leading-relaxed">
                <MathText text={q.prompt} />
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
