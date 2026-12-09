import { useEffect, useState } from 'react'
import {
  Archive,
  BarChart3,
  BookMarked,
  BookOpen,
  Bookmark,
  Calculator,
  ClipboardCheck,
  FileText,
  Moon,
  ShieldAlert,
  Shuffle,
  Sun,
  Timer,
  Wrench,
} from 'lucide-react'
import { getAnalytics, getConfig } from '../services/api'
import { useTheme } from '../context/ThemeContext'
import type { Analytics, AppConfig, CourseId, Mode } from '../types'

interface Props {
  mode: Mode
  setMode: (mode: Mode) => void
  course: CourseId
  setCourse: (course: CourseId) => void
  refreshKey: number
  onOpenCalculator: () => void
  onOpenFormula: () => void
  onOpenTheory: () => void
}

const MODES: { id: Mode; label: string; icon: React.ReactNode }[] = [
  { id: 'practice', label: 'Practice', icon: <BookOpen size={15} /> },
  { id: 'flashcards', label: 'Flashcards', icon: <BookMarked size={15} /> },
  { id: 'daily', label: 'Daily Roll', icon: <Shuffle size={15} /> },
  { id: 'saved', label: 'Saved', icon: <Bookmark size={15} /> },
  { id: 'archive', label: 'Archive', icon: <Archive size={15} /> },
  { id: 'drill', label: '15s Drill', icon: <Timer size={15} /> },
  { id: 'mock', label: 'Mock Exam', icon: <ClipboardCheck size={15} /> },
  { id: 'mistakes', label: 'Mistakes', icon: <BarChart3 size={15} /> },
  { id: 'tools', label: 'Tools', icon: <Wrench size={15} /> },
]

function StreakRing({ value, target, streak }: { value: number; target: number; streak: number }) {
  const size = 34
  const radius = (size - 5) / 2
  const circumference = 2 * Math.PI * radius
  const progress = Math.min(value / Math.max(target, 1), 1)
  return (
    <div className="flex items-center gap-2" title={`${value} of ${target} questions today`}>
      <svg width={size} height={size} className="-rotate-90 flex-shrink-0">
        <circle cx={size / 2} cy={size / 2} r={radius} fill="none" stroke="currentColor" strokeWidth="3" className="text-[rgb(var(--color-border))]" />
        <circle
          cx={size / 2}
          cy={size / 2}
          r={radius}
          fill="none"
          stroke="url(#streakGradient)"
          strokeWidth="3"
          strokeLinecap="round"
          strokeDasharray={`${progress * circumference} ${circumference}`}
        />
        <defs>
          <linearGradient id="streakGradient" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stopColor="#f97316" />
            <stop offset="100%" stopColor="#f43f5e" />
          </linearGradient>
        </defs>
      </svg>
      <div className="leading-tight hidden sm:block">
        <p className="text-xs font-bold text-[rgb(var(--color-text))]">🔥 {streak} day{streak === 1 ? '' : 's'}</p>
        <p className="text-[10px] text-[rgb(var(--color-muted))]">{value}/{target} today</p>
      </div>
    </div>
  )
}

export function Navbar({ mode, setMode, course, setCourse, refreshKey, onOpenCalculator, onOpenFormula, onOpenTheory }: Props) {
  const { theme, toggleTheme } = useTheme()
  const [analytics, setAnalytics] = useState<Analytics | null>(null)
  const [config, setConfig] = useState<AppConfig | null>(null)

  useEffect(() => {
    getAnalytics(course).then(setAnalytics).catch(() => setAnalytics(null))
    getConfig().then(setConfig).catch(() => setConfig(null))
  }, [course, refreshKey])

  useEffect(() => {
    const handler = (event: KeyboardEvent) => {
      if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === 'j') {
        event.preventDefault()
        toggleTheme()
      }
    }
    window.addEventListener('keydown', handler)
    return () => window.removeEventListener('keydown', handler)
  }, [toggleTheme])

  const nextExam = config
    ? Object.entries(config.exam_dates)
        .filter(([, value]) => value.days_left >= 0)
        .sort((a, b) => a[1].days_left - b[1].days_left)[0]
    : null

  return (
    <header className="sticky top-0 z-40 border-b border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))]/90 backdrop-blur">
      <div className="flex items-center gap-3 px-4 h-16">
        <div className="flex items-center gap-2 font-bold text-lg select-none flex-shrink-0">
          <span className="text-2xl">🎓</span>
          <span className="hidden lg:inline text-[rgb(var(--color-text))]">IITM Mastery</span>
        </div>

        <nav className="flex gap-0.5 bg-[rgb(var(--color-bg))] rounded-lg p-1 overflow-x-auto">
          {MODES.map(item => (
            <button
              key={item.id}
              type="button"
              onClick={() => setMode(item.id)}
              title={item.label}
              className={`flex items-center gap-1.5 px-2.5 py-1.5 rounded-md text-xs font-medium whitespace-nowrap transition-all ${
                mode === item.id
                  ? 'bg-[rgb(var(--color-surface))] shadow-sm text-[rgb(var(--color-text))]'
                  : 'text-[rgb(var(--color-muted))] hover:text-[rgb(var(--color-text))]'
              }`}
            >
              {item.icon}
              <span className="hidden xl:inline">{item.label}</span>
            </button>
          ))}
        </nav>

        <div className="flex gap-1 bg-[rgb(var(--color-bg))] rounded-lg p-1 ml-auto">
          <button
            type="button"
            onClick={() => setCourse('maths2')}
            className={`px-3 py-1.5 rounded-md text-xs font-semibold transition-all ${
              course === 'maths2'
                ? 'bg-indigo-600 text-white shadow-sm shadow-indigo-600/30'
                : 'text-[rgb(var(--color-muted))] hover:text-indigo-500'
            }`}
          >
            Maths 2
          </button>
          <button
            type="button"
            onClick={() => setCourse('stats2')}
            className={`px-3 py-1.5 rounded-md text-xs font-semibold transition-all ${
              course === 'stats2'
                ? 'bg-cyan-600 text-white shadow-sm shadow-cyan-600/30'
                : 'text-[rgb(var(--color-muted))] hover:text-cyan-500'
            }`}
          >
            Stats 2
          </button>
        </div>

        {analytics && (
          <StreakRing value={analytics.questions_today} target={analytics.daily_target} streak={analytics.streak} />
        )}

        {nextExam && (
          <div className="hidden md:flex items-center gap-1.5 px-2.5 py-1.5 rounded-lg border border-[rgb(var(--color-border))] text-xs text-[rgb(var(--color-muted))]" title={nextExam[1].date}>
            <Timer size={13} className="text-indigo-500" />
            <span>{nextExam[0]}: <strong className="text-[rgb(var(--color-text))]">{nextExam[1].days_left}d</strong></span>
          </div>
        )}

        <button
          type="button"
          onClick={onOpenTheory}
          className="p-2 rounded-lg border border-[rgb(var(--color-border))] text-[rgb(var(--color-muted))] hover:text-[rgb(var(--color-text))]"
          title="Theory & Facts sheet (Weeks 1-12)"
        >
          <ShieldAlert size={16} />
        </button>
        <button
          type="button"
          onClick={onOpenFormula}
          className="p-2 rounded-lg border border-[rgb(var(--color-border))] text-[rgb(var(--color-muted))] hover:text-[rgb(var(--color-text))]"
          title="Formula quick sheet"
        >
          <FileText size={16} />
        </button>
        <button
          type="button"
          onClick={onOpenCalculator}
          className="p-2 rounded-lg border border-[rgb(var(--color-border))] text-[rgb(var(--color-muted))] hover:text-[rgb(var(--color-text))]"
          title="Virtual calculator"
        >
          <Calculator size={16} />
        </button>
        <button
          type="button"
          onClick={toggleTheme}
          className="p-2 rounded-lg border border-[rgb(var(--color-border))] text-[rgb(var(--color-muted))] hover:text-[rgb(var(--color-text))]"
          title="Toggle theme (Ctrl+J)"
        >
          {theme === 'dark' ? <Sun size={16} /> : <Moon size={16} />}
        </button>
      </div>
    </header>
  )
}
