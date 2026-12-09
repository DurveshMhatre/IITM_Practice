import { useEffect, useState } from 'react'
import { AlertCircle, Flame, Target, TrendingUp, Trophy } from 'lucide-react'
import { getAnalytics } from '../services/api'
import type { Analytics, CourseId } from '../types'

interface Props {
  course: CourseId
  refreshKey: number
}

export function AnalyticsBanner({ course, refreshKey }: Props) {
  const [data, setData] = useState<Analytics | null>(null)

  useEffect(() => {
    let cancelled = false
    getAnalytics(course)
      .then(payload => {
        if (!cancelled) setData(payload)
      })
      .catch(() => {
        if (!cancelled) setData(null)
      })
    return () => {
      cancelled = true
    }
  }, [course, refreshKey])

  if (!data) return null

  const todayPercent = Math.min(
    Math.round((data.questions_today / Math.max(data.daily_target, 1)) * 100),
    100,
  )

  const stats = [
    {
      icon: <Target size={16} className="text-indigo-500" />,
      label: 'Attempts',
      value: data.total_attempts.toLocaleString(),
    },
    {
      icon: <TrendingUp size={16} className="text-emerald-500" />,
      label: 'Accuracy',
      value: `${data.accuracy_percent.toFixed(1)}%`,
    },
    {
      icon: <Trophy size={16} className="text-violet-500" />,
      label: 'Mastery',
      value: `${data.mastery_percent.toFixed(0)}%`,
    },
    {
      icon: <Flame size={16} className="text-orange-500" />,
      label: 'Streak',
      value: `${data.streak}d`,
    },
    {
      icon: <AlertCircle size={16} className="text-amber-500" />,
      label: 'Open mistakes',
      value: data.open_mistakes,
    },
  ]

  return (
    <div className="mb-5 flex flex-wrap items-stretch gap-3">
      {stats.map(item => (
        <div
          key={item.label}
          className="flex items-center gap-2.5 px-4 py-2.5 rounded-xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))]"
        >
          {item.icon}
          <div>
            <p className="text-[11px] text-[rgb(var(--color-muted))]">{item.label}</p>
            <p className="text-sm font-bold text-[rgb(var(--color-text))]">{item.value}</p>
          </div>
        </div>
      ))}

      <div className="flex-1 min-w-[180px] flex flex-col justify-center px-4 py-2.5 rounded-xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))]">
        <div className="flex items-center justify-between text-[11px] text-[rgb(var(--color-muted))] mb-1.5">
          <span>Today&apos;s target</span>
          <span>{data.questions_today}/{data.daily_target}</span>
        </div>
        <div className="h-2 rounded-full bg-[rgb(var(--color-bg))] overflow-hidden">
          <div
            className="h-full rounded-full bg-gradient-to-r from-indigo-500 to-cyan-400 transition-all"
            style={{ width: `${todayPercent}%` }}
          />
        </div>
      </div>
    </div>
  )
}
