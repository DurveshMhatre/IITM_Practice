import { useEffect, useState } from 'react'
import { ChevronDown, ChevronRight, Filter, Layers, Sparkles } from 'lucide-react'
import { getWeeks } from '../services/api'
import { useCourse } from '../context/CourseContext'
import type { QuestionFilter, Week } from '../types'

interface Props {
  selectedWeek: number | null
  onWeekSelect: (weekId: number | null) => void
  selectedTopic: string | null
  onTopicSelect: (topicId: string | null) => void
  filter: QuestionFilter
  onFilterChange: (filter: QuestionFilter) => void
  refreshKey: number
}

const EXAM_PHASE_COLORS: Record<string, string> = {
  'Quiz 1': 'bg-blue-500/15 text-blue-600 dark:text-blue-300 border-blue-500/30',
  'Quiz 2': 'bg-purple-500/15 text-purple-600 dark:text-purple-300 border-purple-500/30',
  'End Term': 'bg-rose-500/15 text-rose-600 dark:text-rose-300 border-rose-500/30',
}

const FILTERS: { id: QuestionFilter; label: string; title: string }[] = [
  { id: 'all', label: 'All', title: 'Every question' },
  { id: 'pyq', label: 'PYQ', title: 'Previous-year style questions' },
  { id: 'unsolved', label: 'Unsolved', title: 'Not yet mastered' },
  { id: 'mastered', label: 'Mastered', title: 'Clean first-try solves' },
  { id: 'mistakes', label: 'Mistakes', title: 'Open mistake notebook entries' },
  { id: 'hinted', label: 'Hinted', title: 'Solved with hints revealed' },
]

function ProgressRing({ progress = 0, size = 32, color = '#6366f1' }: { progress?: number; size?: number; color?: string }) {
  const r = (size - 4) / 2
  const circumference = 2 * Math.PI * r
  const dash = (Math.min(Math.max(progress, 0), 100) / 100) * circumference
  return (
    <svg width={size} height={size} className="flex-shrink-0 -rotate-90">
      <circle cx={size / 2} cy={size / 2} r={r} fill="none" stroke="currentColor" strokeWidth="2.5" className="text-[rgb(var(--color-border))]" />
      <circle
        cx={size / 2} cy={size / 2} r={r} fill="none" stroke={color} strokeWidth="2.5"
        strokeDasharray={`${dash} ${circumference}`} strokeLinecap="round"
        style={{ transition: 'stroke-dasharray 0.5s ease' }}
      />
    </svg>
  )
}

export function Sidebar({
  selectedWeek,
  onWeekSelect,
  selectedTopic,
  onTopicSelect,
  filter,
  onFilterChange,
  refreshKey,
}: Props) {
  const { course } = useCourse()
  const [weeks, setWeeks] = useState<Week[]>([])
  const [loading, setLoading] = useState(false)
  const [expanded, setExpanded] = useState<number | null>(selectedWeek)

  useEffect(() => {
    let cancelled = false
    setLoading(true)
    getWeeks(course)
      .then(data => {
        if (!cancelled) setWeeks(Array.isArray(data) ? data : [])
      })
      .catch(() => {
        if (!cancelled) setWeeks([])
      })
      .finally(() => {
        if (!cancelled) setLoading(false)
      })
    return () => {
      cancelled = true
    }
  }, [course, refreshKey])

  useEffect(() => {
    setExpanded(selectedWeek)
  }, [selectedWeek])

  const accentColor = course === 'maths2' ? '#6366f1' : '#22d3ee'
  const totalQuestions = weeks.reduce((sum, week) => sum + week.question_count, 0)
  const totalMastered = weeks.reduce((sum, week) => sum + week.mastered_count, 0)
  const overall = totalQuestions ? (totalMastered / totalQuestions) * 100 : 0

  return (
    <aside className="w-72 flex-shrink-0 border-r border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] flex flex-col overflow-hidden">
      <div className="p-3 border-b border-[rgb(var(--color-border))]">
        <div className="flex items-center justify-between mb-2">
          <div className="flex items-center gap-1 text-xs text-[rgb(var(--color-muted))]">
            <Filter size={12} />
            <span>Filter</span>
          </div>
          <span className="text-[10px] text-[rgb(var(--color-muted))]">
            {totalMastered}/{totalQuestions} mastered
          </span>
        </div>
        <div className="flex flex-wrap gap-1">
          {FILTERS.map(item => (
            <button
              key={item.id}
              type="button"
              title={item.title}
              onClick={() => onFilterChange(item.id)}
              className={`px-2.5 py-1 rounded-full text-xs font-medium transition-all border ${
                filter === item.id
                  ? 'border-transparent text-white shadow-sm'
                  : 'border-[rgb(var(--color-border))] text-[rgb(var(--color-muted))] hover:text-[rgb(var(--color-text))]'
              }`}
              style={filter === item.id ? { backgroundColor: accentColor } : {}}
            >
              {item.label}
            </button>
          ))}
        </div>
        <div className="mt-3 h-1.5 rounded-full bg-[rgb(var(--color-bg))] overflow-hidden">
          <div
            className="h-full rounded-full transition-all"
            style={{ width: `${overall}%`, backgroundColor: accentColor }}
          />
        </div>
      </div>

      <div className="flex-1 overflow-y-auto py-2">
        <button
          type="button"
          onClick={() => {
            onWeekSelect(null)
            onTopicSelect(null)
          }}
          className={`w-full text-left px-3 py-2.5 flex items-center gap-2 transition-all hover:bg-[rgb(var(--color-bg))] ${
            selectedWeek === null ? 'bg-[rgb(var(--color-bg))]' : ''
          }`}
          style={{ borderLeft: `3px solid ${selectedWeek === null ? accentColor : 'transparent'}` }}
        >
          <Layers size={14} className="text-[rgb(var(--color-muted))]" />
          <span className="text-xs font-semibold">All weeks</span>
          <span className="ml-auto text-[10px] text-[rgb(var(--color-muted))]">{totalQuestions}</span>
        </button>

        {loading ? (
          <div className="flex items-center justify-center py-12 text-sm text-[rgb(var(--color-muted))]">
            Loading weeks…
          </div>
        ) : weeks.length === 0 ? (
          <div className="flex flex-col items-center justify-center py-12 gap-2 text-sm text-[rgb(var(--color-muted))]">
            <span className="text-2xl">📭</span>
            <span>No weeks loaded</span>
          </div>
        ) : (
          weeks.map(week => {
            const isActive = selectedWeek === week.id
            const isOpen = expanded === week.id
            const phaseClass = EXAM_PHASE_COLORS[week.exam_phase] || 'bg-slate-500/15 text-slate-600 dark:text-slate-300 border-slate-500/30'
            return (
              <div key={week.id}>
                <button
                  type="button"
                  onClick={() => {
                    onWeekSelect(isActive ? null : week.id)
                    onTopicSelect(null)
                  }}
                  className={`w-full text-left px-3 py-2.5 flex items-center gap-2.5 transition-all hover:bg-[rgb(var(--color-bg))] ${
                    isActive ? 'bg-[rgb(var(--color-bg))]' : ''
                  }`}
                  style={{ borderLeft: `3px solid ${isActive ? accentColor : 'transparent'}` }}
                >
                  <ProgressRing progress={week.mastery_percent} color={accentColor} />
                  <div className="flex-1 min-w-0">
                    <div className="flex items-center gap-1.5 mb-0.5">
                      <span className={`text-xs font-semibold ${isActive ? '' : 'text-[rgb(var(--color-muted))]'}`}>
                        W{week.week_number}
                      </span>
                      {week.exam_phase && (
                        <span className={`text-[9px] px-1.5 py-0.5 rounded-full border ${phaseClass}`}>
                          {week.exam_phase}
                        </span>
                      )}
                      {week.exam_ready && (
                        <span
                          title="Passed Strict Week Mastery Test (>=75%)"
                          className="text-[9px] px-1.5 py-0.5 rounded-full border bg-emerald-500/15 text-emerald-600 dark:text-emerald-300 border-emerald-500/30 font-semibold"
                        >
                          ✓ Ready
                        </span>
                      )}
                    </div>
                    <p className="text-xs truncate text-[rgb(var(--color-text))] opacity-80">{week.title}</p>
                    <p className="text-[10px] text-[rgb(var(--color-muted))] mt-0.5">
                      {week.mastered_count}/{week.question_count} mastered
                    </p>
                  </div>
                  {isOpen ? (
                    <ChevronDown size={13} className="flex-shrink-0 text-[rgb(var(--color-muted))]" />
                  ) : (
                    <ChevronRight size={13} className="flex-shrink-0 text-[rgb(var(--color-muted))]" />
                  )}
                </button>

                {isActive && week.topics.length > 0 && (
                  <div className="pl-10 pr-3 pb-2 space-y-0.5 bg-[rgb(var(--color-bg))]">
                    {week.topics.map(topic => (
                      <button
                        key={topic.id}
                        type="button"
                        onClick={() => onTopicSelect(selectedTopic === topic.id ? null : topic.id)}
                        className={`w-full text-left text-[11px] px-2 py-1 rounded transition-all truncate ${
                          selectedTopic === topic.id
                            ? 'bg-indigo-500/15 text-indigo-600 dark:text-indigo-300 font-medium'
                            : 'text-[rgb(var(--color-muted))] hover:text-[rgb(var(--color-text))]'
                        }`}
                        title={topic.title}
                      >
                        <Sparkles size={9} className="inline mr-1 opacity-60" />
                        {topic.title}
                      </button>
                    ))}
                  </div>
                )}
              </div>
            )
          })
        )}
      </div>
    </aside>
  )
}
