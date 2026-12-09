import { useEffect, useMemo, useState } from 'react'
import {
  AlertTriangle,
  BookOpenCheck,
  CheckCircle2,
  Eye,
  EyeOff,
  Lightbulb,
  Printer,
  Scale,
  Search,
  ShieldAlert,
} from 'lucide-react'
import { THEORY_FACTS, type FactCategory, type TheoryFact } from '../data/theoryFacts'
import type { CourseId } from '../types'
import { MathText } from '../utils/katex'

interface Props {
  course: CourseId
}

const CATEGORY_META: Record<FactCategory, { label: string; badge: string; icon: React.ReactNode }> = {
  axiom: {
    label: 'Axiom / Def',
    badge: 'bg-sky-500/15 text-sky-600 dark:text-sky-300 border-sky-500/30',
    icon: <BookOpenCheck size={13} />,
  },
  theorem: {
    label: 'Theorem',
    badge: 'bg-indigo-500/15 text-indigo-600 dark:text-indigo-300 border-indigo-500/30',
    icon: <Scale size={13} />,
  },
  trap: {
    label: 'MSQ Trap',
    badge: 'bg-rose-500/15 text-rose-600 dark:text-rose-300 border-rose-500/30',
    icon: <AlertTriangle size={13} />,
  },
  counterexample: {
    label: 'Counterexample',
    badge: 'bg-amber-500/15 text-amber-600 dark:text-amber-300 border-amber-500/30',
    icon: <Lightbulb size={13} />,
  },
}

function todayKey() {
  return `iitm_theory_read_${new Date().toISOString().slice(0, 10)}`
}

export function TheoryFactSheet({ course }: Props) {
  const [search, setSearch] = useState('')
  const [phaseFilter, setPhaseFilter] = useState<'all' | 'Quiz 1' | 'Quiz 2' | 'End Term'>('all')
  const [weekFilter, setWeekFilter] = useState<number | 'all'>('all')
  const [catFilter, setCatFilter] = useState<FactCategory | 'all'>('all')
  const [quizMode, setQuizMode] = useState(false)
  const [revealedIds, setRevealedIds] = useState<Record<string, boolean>>({})
  const [readIds, setReadIds] = useState<Record<string, boolean>>(() => {
    try {
      return JSON.parse(localStorage.getItem(todayKey()) || '{}')
    } catch {
      return {}
    }
  })

  useEffect(() => {
    localStorage.setItem(todayKey(), JSON.stringify(readIds))
  }, [readIds])

  const courseFacts = useMemo(
    () => THEORY_FACTS.filter(f => f.course === course),
    [course],
  )

  const filtered = useMemo(() => {
    const needle = search.trim().toLowerCase()
    return courseFacts.filter(fact => {
      if (phaseFilter !== 'all' && fact.examPhase !== phaseFilter) return false
      if (weekFilter !== 'all' && fact.week !== weekFilter) return false
      if (catFilter !== 'all' && fact.category !== catFilter) return false
      if (needle) {
        const hay = `${fact.title} ${fact.statement} ${fact.explanation} ${fact.verdict ?? ''}`.toLowerCase()
        if (!hay.includes(needle)) return false
      }
      return true
    })
  }, [courseFacts, phaseFilter, weekFilter, catFilter, search])

  const groupedByWeek = useMemo(() => {
    const map = new Map<number, TheoryFact[]>()
    filtered.forEach(item => {
      const arr = map.get(item.week) ?? []
      arr.push(item)
      map.set(item.week, arr)
    })
    return Array.from(map.entries()).sort((a, b) => a[0] - b[0])
  }, [filtered])

  const readTodayCount = courseFacts.filter(f => readIds[f.id]).length

  const toggleRead = (id: string) => {
    setReadIds(prev => ({ ...prev, [id]: !prev[id] }))
  }

  const toggleReveal = (id: string) => {
    setRevealedIds(prev => ({ ...prev, [id]: !prev[id] }))
  }

  const markVisibleRead = () => {
    setReadIds(prev => {
      const next = { ...prev }
      filtered.forEach(f => {
        next[f.id] = true
      })
      return next
    })
  }

  return (
    <div className="space-y-4">
      {/* Header & Daily Read Progress */}
      <div className="flex flex-wrap items-center justify-between gap-3 pb-3 border-b border-[rgb(var(--color-border))]">
        <div>
          <h3 className="text-base font-semibold flex items-center gap-2">
            <ShieldAlert size={17} className="text-rose-500" />
            Factual & Theory Data Sheet ({course === 'maths2' ? 'Mathematics II' : 'Statistics II'})
          </h3>
          <p className="text-xs text-[rgb(var(--color-muted))] mt-0.5">
            Daily 5-minute read for MSQ traps, axioms, theorems, and counterexamples across Weeks 1–12.
          </p>
        </div>
        <div className="flex items-center gap-2">
          <span className="text-xs px-2.5 py-1 rounded-full border border-emerald-500/30 bg-emerald-500/10 text-emerald-600 dark:text-emerald-300 font-medium">
            Read today: {readTodayCount} / {courseFacts.length}
          </span>
          <button
            type="button"
            onClick={() => {
              setQuizMode(v => !v)
              setRevealedIds({})
            }}
            className={`flex items-center gap-1.5 px-3 py-1.5 rounded-xl border text-xs font-medium transition-all ${
              quizMode
                ? 'border-indigo-500 bg-indigo-500/15 text-indigo-600 dark:text-indigo-300'
                : 'border-[rgb(var(--color-border))] text-[rgb(var(--color-muted))] hover:text-[rgb(var(--color-text))]'
            }`}
            title="Blur verdicts & explanations to test yourself while reading"
          >
            {quizMode ? <EyeOff size={13} /> : <Eye size={13} />}
            {quizMode ? 'Test Me: ON' : 'Test Me Mode'}
          </button>
          <button
            type="button"
            onClick={markVisibleRead}
            className="flex items-center gap-1.5 px-3 py-1.5 rounded-xl border border-[rgb(var(--color-border))] text-xs hover:bg-[rgb(var(--color-bg))]"
          >
            <CheckCircle2 size={13} className="text-emerald-500" /> Mark shown read
          </button>
          <button
            type="button"
            onClick={() => window.print()}
            className="flex items-center gap-1.5 px-3 py-1.5 rounded-xl border border-[rgb(var(--color-border))] text-xs hover:bg-[rgb(var(--color-bg))]"
          >
            <Printer size={13} /> Print
          </button>
        </div>
      </div>

      {/* Search & Filters */}
      <div className="space-y-2">
        <div className="flex flex-wrap items-center gap-2">
          <div className="relative flex-1 min-w-[220px]">
            <Search size={14} className="absolute left-3 top-1/2 -translate-y-1/2 text-[rgb(var(--color-muted))]" />
            <input
              value={search}
              onChange={e => setSearch(e.target.value)}
              placeholder="Search axioms, traps, counterexamples (e.g. skew-symmetric, covariance)..."
              className="w-full pl-9 pr-3 py-2 rounded-xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-bg))] text-sm"
            />
          </div>

          <select
            value={weekFilter === 'all' ? 'all' : String(weekFilter)}
            onChange={e => setWeekFilter(e.target.value === 'all' ? 'all' : Number(e.target.value))}
            className="px-3 py-2 rounded-xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-bg))] text-xs font-medium"
          >
            <option value="all">All Weeks (1–12)</option>
            {Array.from({ length: 12 }, (_, i) => i + 1).map(w => (
              <option key={w} value={w}>Week {w}</option>
            ))}
          </select>
        </div>

        <div className="flex flex-wrap gap-1.5">
          {(['all', 'Quiz 1', 'Quiz 2', 'End Term'] as const).map(phase => (
            <button
              key={phase}
              type="button"
              onClick={() => setPhaseFilter(phase)}
              className={`px-2.5 py-1 rounded-lg text-xs font-medium border transition-all ${
                phaseFilter === phase
                  ? 'border-indigo-500 bg-indigo-500/15 text-indigo-600 dark:text-indigo-300'
                  : 'border-[rgb(var(--color-border))] text-[rgb(var(--color-muted))]'
              }`}
            >
              {phase === 'all' ? 'All Phases' : phase}
            </button>
          ))}
          <span className="mx-1 border-l border-[rgb(var(--color-border))]" />
          {(['all', 'trap', 'theorem', 'axiom', 'counterexample'] as const).map(cat => (
            <button
              key={cat}
              type="button"
              onClick={() => setCatFilter(cat)}
              className={`px-2.5 py-1 rounded-lg text-xs font-medium border transition-all ${
                catFilter === cat
                  ? 'border-cyan-500 bg-cyan-500/15 text-cyan-600 dark:text-cyan-300'
                  : 'border-[rgb(var(--color-border))] text-[rgb(var(--color-muted))]'
              }`}
            >
              {cat === 'all' ? 'All Types' : CATEGORY_META[cat].label}
            </button>
          ))}
        </div>
      </div>

      {/* Fact Cards Grouped by Week */}
      {groupedByWeek.length === 0 ? (
        <div className="flex items-center justify-center h-40 text-sm text-[rgb(var(--color-muted))]">
          No facts match your current filters.
        </div>
      ) : (
        <div className="space-y-5">
          {groupedByWeek.map(([week, items]) => (
            <section key={week} className="space-y-2.5">
              <div className="flex items-center justify-between">
                <h4 className="text-xs font-semibold uppercase tracking-wide text-[rgb(var(--color-muted))]">
                  Week {week} · {items[0]?.examPhase} Scope ({items.length} facts)
                </h4>
              </div>
              <div className="grid gap-3 md:grid-cols-2">
                {items.map(fact => {
                  const meta = CATEGORY_META[fact.category]
                  const isHidden = quizMode && !revealedIds[fact.id]
                  const isRead = Boolean(readIds[fact.id])
                  const isTrap = fact.verdict === 'FALSE / TRAP'

                  return (
                    <article
                      key={fact.id}
                      className={`rounded-xl border p-3.5 space-y-2 transition-all ${
                        isRead
                          ? 'border-emerald-500/40 bg-emerald-500/[0.04]'
                          : 'border-[rgb(var(--color-border))] bg-[rgb(var(--color-bg))]'
                      }`}
                    >
                      <div className="flex items-start justify-between gap-2">
                        <div className="flex flex-wrap items-center gap-1.5">
                          <span className={`inline-flex items-center gap-1 text-[11px] px-2 py-0.5 rounded-full border font-medium ${meta.badge}`}>
                            {meta.icon}
                            {meta.label}
                          </span>
                          {fact.verdict && !isHidden && (
                            <span
                              className={`text-[11px] px-2 py-0.5 rounded-full border font-semibold ${
                                isTrap
                                  ? 'bg-rose-500/15 text-rose-600 dark:text-rose-300 border-rose-500/30'
                                  : 'bg-emerald-500/15 text-emerald-600 dark:text-emerald-300 border-emerald-500/30'
                              }`}
                            >
                              {fact.verdict}
                            </span>
                          )}
                        </div>
                        <button
                          type="button"
                          onClick={() => toggleRead(fact.id)}
                          title={isRead ? 'Marked read today' : 'Mark read today'}
                          className={`text-xs px-2 py-0.5 rounded-lg border transition-all ${
                            isRead
                              ? 'border-emerald-500/40 bg-emerald-500/15 text-emerald-600 dark:text-emerald-300'
                              : 'border-[rgb(var(--color-border))] text-[rgb(var(--color-muted))] hover:text-[rgb(var(--color-text))]'
                          }`}
                        >
                          {isRead ? '✓ Read' : 'Mark read'}
                        </button>
                      </div>

                      <h5 className="text-sm font-semibold text-[rgb(var(--color-text))]">{fact.title}</h5>

                      <div className="text-sm leading-relaxed">
                        <MathText text={fact.statement} />
                      </div>

                      {isHidden ? (
                        <button
                          type="button"
                          onClick={() => toggleReveal(fact.id)}
                          className="w-full py-2 px-3 rounded-lg border border-dashed border-indigo-500/40 bg-indigo-500/5 text-xs font-medium text-indigo-600 dark:text-indigo-300 hover:bg-indigo-500/10"
                        >
                          👁️ Click to reveal verdict & explanation
                        </button>
                      ) : (
                        <div
                          onClick={() => quizMode && toggleReveal(fact.id)}
                          className={`text-xs rounded-lg p-2.5 border ${
                            isTrap
                              ? 'bg-rose-500/10 border-rose-500/20 text-rose-800 dark:text-rose-200'
                              : 'bg-[rgb(var(--color-surface))] border-[rgb(var(--color-border))] text-[rgb(var(--color-muted))]'
                          } ${quizMode ? 'cursor-pointer' : ''}`}
                        >
                          <strong className="text-[rgb(var(--color-text))]">Why: </strong>
                          <MathText text={fact.explanation} />
                        </div>
                      )}
                    </article>
                  )
                })}
              </div>
            </section>
          ))}
        </div>
      )}
    </div>
  )
}
