import { useEffect, useRef, useState } from 'react'
import { AlertTriangle, Eye, EyeOff, Lightbulb } from 'lucide-react'
import { revealSolution } from '../services/api'
import { MathText } from '../utils/katex'

interface Props {
  questionId: string
  openSignal?: number
  onOpen?: () => void
}

interface Solution {
  steps: string[]
  trap_warning?: string
  geometric_intuition?: string
}

export function HiddenSolution({ questionId, openSignal = 0, onOpen }: Props) {
  const [revealed, setRevealed] = useState(false)
  const [solution, setSolution] = useState<Solution | null>(null)
  const [loading, setLoading] = useState(false)
  const lastSignal = useRef(0)

  useEffect(() => {
    setRevealed(false)
    setSolution(null)
    setLoading(false)
  }, [questionId])

  async function toggle() {
    if (!solution) {
      setLoading(true)
      try {
        const data = await revealSolution(questionId)
        setSolution(data)
        onOpen?.()
      } catch {
        setLoading(false)
        return
      } finally {
        setLoading(false)
      }
    }
    setRevealed(current => !current)
  }

  useEffect(() => {
    if (openSignal <= lastSignal.current) return
    lastSignal.current = openSignal
    if (!revealed) void toggle()
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [openSignal])

  return (
    <div className="mt-4">
      <button
        type="button"
        onClick={() => void toggle()}
        className="flex items-center gap-2 px-5 py-2.5 rounded-xl bg-indigo-600/20 border border-indigo-500/40 hover:bg-indigo-600/30 transition-all w-full text-sm font-semibold text-indigo-500 dark:text-indigo-300"
      >
        {revealed ? <EyeOff size={16} /> : <Eye size={16} />}
        {loading ? 'Loading…' : revealed ? 'Hide step-by-step solution' : 'Reveal full solution'}
        <span className="ml-auto text-xs opacity-50">S</span>
      </button>

      {revealed && solution && (
        <div className="mt-3 rounded-xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] p-4 space-y-4">
          <div>
            <h4 className="text-sm font-semibold text-[rgb(var(--color-muted))] mb-2">Step-by-step solution</h4>
            <ol className="space-y-2">
              {solution.steps.map((step, index) => (
                <li key={index} className="flex gap-3">
                  <span className="flex-shrink-0 w-6 h-6 rounded-full bg-indigo-600/30 text-indigo-500 dark:text-indigo-300 flex items-center justify-center text-xs font-bold">
                    {index + 1}
                  </span>
                  <div className="text-sm pt-0.5"><MathText text={step} /></div>
                </li>
              ))}
            </ol>
          </div>
          {solution.trap_warning && (
            <div className="flex gap-3 p-3 rounded-lg bg-amber-500/10 border border-amber-500/30">
              <AlertTriangle size={16} className="text-amber-500 mt-0.5 flex-shrink-0" />
              <div className="text-sm text-amber-700 dark:text-amber-200">
                <strong>Exam trap:</strong> <MathText text={solution.trap_warning} />
              </div>
            </div>
          )}
          {solution.geometric_intuition && (
            <div className="flex gap-3 p-3 rounded-lg bg-emerald-500/10 border border-emerald-500/30">
              <Lightbulb size={16} className="text-emerald-500 mt-0.5 flex-shrink-0" />
              <div className="text-sm text-emerald-700 dark:text-emerald-200">
                <strong>Geometric intuition:</strong> <MathText text={solution.geometric_intuition} />
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  )
}
