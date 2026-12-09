import { useEffect, useMemo, useState } from 'react'
import { Download, FileText, Printer, Search } from 'lucide-react'
import { apiUrl, getFlashcards, getWeeks } from '../services/api'
import type { CourseId, Flashcard, Week } from '../types'
import { MathText } from '../utils/katex'

interface Props {
  course: CourseId
}

export function FormulaQuickSheet({ course }: Props) {
  const [cards, setCards] = useState<Flashcard[]>([])
  const [weeks, setWeeks] = useState<Week[]>([])
  const [search, setSearch] = useState('')
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    let cancelled = false
    setLoading(true)
    Promise.all([getFlashcards(course), getWeeks(course)])
      .then(([cardData, weekData]) => {
        if (cancelled) return
        setCards(cardData)
        setWeeks(weekData)
      })
      .catch(() => {
        if (!cancelled) {
          setCards([])
          setWeeks([])
        }
      })
      .finally(() => {
        if (!cancelled) setLoading(false)
      })
    return () => {
      cancelled = true
    }
  }, [course])

  const weekMap = useMemo(() => {
    const map = new Map<number, Week>()
    weeks.forEach(week => map.set(week.id, week))
    return map
  }, [weeks])

  const grouped = useMemo(() => {
    const needle = search.trim().toLowerCase()
    const filtered = needle
      ? cards.filter(card =>
          [card.concept_name, card.formula_latex, card.key_insight, card.exam_tip ?? '']
            .join(' ')
            .toLowerCase()
            .includes(needle),
        )
      : cards
    const groups = new Map<number, Flashcard[]>()
    filtered.forEach(card => {
      const list = groups.get(card.week_id) ?? []
      list.push(card)
      groups.set(card.week_id, list)
    })
    return Array.from(groups.entries()).sort((a, b) => {
      const weekA = weekMap.get(a[0])?.week_number ?? 0
      const weekB = weekMap.get(b[0])?.week_number ?? 0
      return weekA - weekB
    })
  }, [cards, search, weekMap])

  const totalShown = grouped.reduce((sum, [, list]) => sum + list.length, 0)

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-center gap-2">
        <div className="relative flex-1 min-w-[200px]">
          <Search size={14} className="absolute left-3 top-1/2 -translate-y-1/2 text-[rgb(var(--color-muted))]" />
          <input
            value={search}
            onChange={event => setSearch(event.target.value)}
            placeholder="Search formulas, concepts or exam tips…"
            className="w-full pl-9 pr-3 py-2 rounded-xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-bg))] text-sm"
          />
        </div>
        <span className="text-xs text-[rgb(var(--color-muted))]">{totalShown} formulas</span>
        <button
          type="button"
          onClick={() => window.print()}
          className="flex items-center gap-1.5 px-3 py-2 rounded-xl border border-[rgb(var(--color-border))] text-xs"
        >
          <Printer size={13} /> Print
        </button>
        <a
          href={apiUrl('/api/export/pdf', { course_id: course })}
          className="flex items-center gap-1.5 px-3 py-2 rounded-xl border border-[rgb(var(--color-border))] text-xs"
        >
          <Download size={13} /> PDF
        </a>
        <a
          href={apiUrl('/api/export/anki', { course_id: course })}
          className="flex items-center gap-1.5 px-3 py-2 rounded-xl border border-[rgb(var(--color-border))] text-xs"
        >
          <FileText size={13} /> Anki TSV
        </a>
      </div>

      {loading ? (
        <div className="flex items-center justify-center h-40 text-sm text-[rgb(var(--color-muted))]">Loading formulas…</div>
      ) : grouped.length === 0 ? (
        <div className="flex items-center justify-center h-40 text-sm text-[rgb(var(--color-muted))]">
          No formulas match that search.
        </div>
      ) : (
        <div className="space-y-5">
          {grouped.map(([weekId, list]) => {
            const week = weekMap.get(weekId)
            return (
              <section key={weekId}>
                <h4 className="text-xs font-semibold uppercase tracking-wide text-[rgb(var(--color-muted))] mb-2">
                  Week {week?.week_number ?? '?'} · {week?.title ?? ''}
                </h4>
                <div className="grid gap-2 md:grid-cols-2">
                  {list.map(card => (
                    <article
                      key={card.id}
                      className="rounded-xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] p-3 space-y-1.5"
                    >
                      <h5 className="text-sm font-semibold text-indigo-600 dark:text-indigo-300">{card.concept_name}</h5>
                      <div className="text-sm bg-[rgb(var(--color-bg))] rounded-lg px-3 py-2 overflow-x-auto">
                        <MathText text={card.formula_latex.startsWith('$') ? card.formula_latex : `$${card.formula_latex}$`} />
                      </div>
                      {card.key_insight && (
                        <p className="text-xs text-[rgb(var(--color-muted))]">
                          <MathText text={card.key_insight} />
                        </p>
                      )}
                      {card.exam_tip && (
                        <p className="text-xs text-amber-600 dark:text-amber-300">
                          <strong>Tip:</strong> <MathText text={card.exam_tip} />
                        </p>
                      )}
                    </article>
                  ))}
                </div>
              </section>
            )
          })}
        </div>
      )}
    </div>
  )
}
