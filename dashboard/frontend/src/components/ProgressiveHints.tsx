import { useEffect, useRef, useState } from 'react'
import { FlaskConical, Footprints, Lightbulb } from 'lucide-react'
import { revealHint } from '../services/api'
import { MathText } from '../utils/katex'

interface Props {
  questionId: string
  openSignal?: number
  onReveal?: (level: number) => void
}

const HINTS = [
  { level: 1, label: 'What concept is this?', icon: Lightbulb, color: 'text-yellow-500' },
  { level: 2, label: 'Which formula to use?', icon: FlaskConical, color: 'text-blue-500' },
  { level: 3, label: 'How to set up the first step?', icon: Footprints, color: 'text-purple-500' },
]

export function ProgressiveHints({ questionId, openSignal = 0, onReveal }: Props) {
  const [revealed, setRevealed] = useState<Record<number, string>>({})
  const [loading, setLoading] = useState<number | null>(null)
  const revealedRef = useRef(revealed)
  revealedRef.current = revealed
  const lastSignal = useRef(0)

  useEffect(() => {
    setRevealed({})
    setLoading(null)
  }, [questionId])

  async function handleReveal(level: number) {
    if (revealedRef.current[level]) return
    setLoading(level)
    try {
      const data = await revealHint(questionId, level)
      setRevealed(previous => ({ ...previous, [level]: data.content }))
      onReveal?.(level)
    } catch {
      // Leave the hint collapsed if the backend is unreachable.
    } finally {
      setLoading(null)
    }
  }

  useEffect(() => {
    if (openSignal <= lastSignal.current) return
    lastSignal.current = openSignal
    const next = HINTS.find(hint => !revealedRef.current[hint.level])
    if (next) void handleReveal(next.level)
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [openSignal])

  return (
    <div className="space-y-2 mt-4">
      {HINTS.map(({ level, label, icon: Icon, color }) => (
        <div key={level}>
          <button
            type="button"
            onClick={() => void handleReveal(level)}
            className="flex items-center gap-2 px-4 py-2 rounded-lg border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] hover:opacity-80 transition-all w-full text-left text-sm font-medium"
          >
            <Icon size={16} className={color} />
            <span>Hint {level}: {label}</span>
            {loading === level && <span className="ml-auto animate-spin">⌛</span>}
            {!revealed[level] && loading !== level && <span className="ml-auto text-xs opacity-50">H</span>}
          </button>
          {revealed[level] && (
            <div className="mt-1 ml-4 pl-3 border-l-2 border-blue-400/40 py-2 text-sm">
              <MathText text={revealed[level]} />
            </div>
          )}
        </div>
      ))}
    </div>
  )
}
