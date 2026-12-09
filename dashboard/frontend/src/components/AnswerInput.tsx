import { MathText } from '../utils/katex'
import type { Question } from '../types'

interface Props {
  question: Question
  value: string
  onChange: (value: string) => void
  disabled?: boolean
  compact?: boolean
}

function optionLetter(option: string, index: number): string {
  const match = option.trim().match(/^([A-F])\s*[:.)]/i)
  return match ? match[1].toUpperCase() : String.fromCharCode(65 + index)
}

function parseMsq(value: string): string[] {
  try {
    const parsed = JSON.parse(value)
    return Array.isArray(parsed) ? parsed.map(String) : []
  } catch {
    return value ? value.split(',').map(item => item.trim()).filter(Boolean) : []
  }
}

export function AnswerInput({ question, value, onChange, disabled = false, compact = false }: Props) {
  const kind = question.question_type

  if (kind === 'mcq') {
    return (
      <div className="grid gap-2">
        {question.options.map((option, index) => {
          const letter = optionLetter(option, index)
          const selected = value.trim().toUpperCase() === letter
          return (
            <button
              key={letter}
              type="button"
              disabled={disabled}
              onClick={() => onChange(letter)}
              className={`text-left px-4 rounded-xl border transition-all ${
                compact ? 'py-2 text-xs' : 'py-3 text-sm'
              } ${
                selected
                  ? 'border-indigo-500 bg-indigo-500/15 text-[rgb(var(--color-text))]'
                  : 'border-[rgb(var(--color-border))] hover:border-indigo-400/60 hover:bg-indigo-500/5'
              } disabled:opacity-60`}
            >
              <span className={`inline-flex items-center justify-center w-6 h-6 rounded-full mr-2 text-xs font-bold ${
                selected ? 'bg-indigo-600 text-white' : 'bg-[rgb(var(--color-bg))] text-[rgb(var(--color-muted))]'
              }`}>
                {letter}
              </span>
              <MathText text={option.replace(/^[A-F]\s*[:.)]\s*/i, '')} />
            </button>
          )
        })}
      </div>
    )
  }

  if (kind === 'msq') {
    const selected = parseMsq(value)
    const toggle = (letter: string) => {
      const next = selected.includes(letter)
        ? selected.filter(item => item !== letter)
        : [...selected, letter].sort()
      onChange(JSON.stringify(next))
    }
    return (
      <div className="grid gap-2">
        {question.options.map((option, index) => {
          const letter = optionLetter(option, index)
          const isSelected = selected.includes(letter)
          return (
            <button
              key={letter}
              type="button"
              disabled={disabled}
              onClick={() => toggle(letter)}
              className={`text-left px-4 rounded-xl border transition-all ${
                compact ? 'py-2 text-xs' : 'py-3 text-sm'
              } ${
                isSelected
                  ? 'border-cyan-500 bg-cyan-500/15'
                  : 'border-[rgb(var(--color-border))] hover:border-cyan-400/60 hover:bg-cyan-500/5'
              } disabled:opacity-60`}
            >
              <span className={`inline-flex items-center justify-center w-5 h-5 rounded mr-2 text-[10px] font-bold border ${
                isSelected ? 'bg-cyan-500 border-cyan-500 text-white' : 'border-[rgb(var(--color-border))] text-[rgb(var(--color-muted))]'
              }`}>
                {isSelected ? '✓' : letter}
              </span>
              <MathText text={option.replace(/^[A-F]\s*[:.)]\s*/i, '')} />
            </button>
          )
        })}
        <p className="text-[11px] text-[rgb(var(--color-muted))]">Select all correct options (MSQ).</p>
      </div>
    )
  }

  return (
    <input
      type="text"
      value={value}
      disabled={disabled}
      onChange={event => onChange(event.target.value)}
      placeholder={kind === 'comprehension' ? 'Type your final answer…' : 'Type your answer (fractions, sqrt, decimals)…'}
      className={`w-full px-4 rounded-xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-bg))] text-[rgb(var(--color-text))] placeholder:text-[rgb(var(--color-muted))] focus:outline-none focus:ring-2 focus:ring-indigo-500/50 ${
        compact ? 'py-2 text-xs' : 'py-2.5 text-sm'
      }`}
    />
  )
}
