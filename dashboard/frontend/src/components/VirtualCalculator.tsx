import { useState } from 'react'
import { Delete, RotateCcw } from 'lucide-react'
import { evaluateExpression, formatNumber } from '../utils/calc'

const KEYS: { label: string; insert?: string; action?: 'clear' | 'back' | 'equals' }[] = [
  { label: 'sin', insert: 'sin(' },
  { label: 'cos', insert: 'cos(' },
  { label: 'tan', insert: 'tan(' },
  { label: 'sqrt', insert: 'sqrt(' },
  { label: 'ln', insert: 'ln(' },
  { label: 'log', insert: 'log(' },
  { label: 'exp', insert: 'exp(' },
  { label: 'abs', insert: 'abs(' },
  { label: 'π', insert: 'pi' },
  { label: 'e', insert: 'e' },
  { label: '!', insert: '!' },
  { label: '^', insert: '^' },
  { label: '7', insert: '7' },
  { label: '8', insert: '8' },
  { label: '9', insert: '9' },
  { label: '(', insert: '(' },
  { label: '4', insert: '4' },
  { label: '5', insert: '5' },
  { label: '6', insert: '6' },
  { label: ')', insert: ')' },
  { label: '1', insert: '1' },
  { label: '2', insert: '2' },
  { label: '3', insert: '3' },
  { label: '/', insert: '/' },
  { label: '0', insert: '0' },
  { label: '.', insert: '.' },
  { label: '+', insert: '+' },
  { label: '×', insert: '*' },
  { label: '−', insert: '-' },
  { label: '%', insert: '%' },
  { label: 'C', action: 'clear' },
  { label: '⌫', action: 'back' },
  { label: '=', action: 'equals' },
]

export function VirtualCalculator() {
  const [expression, setExpression] = useState('')
  const [result, setResult] = useState('')
  const [error, setError] = useState('')
  const [degrees, setDegrees] = useState(false)
  const [history, setHistory] = useState<{ expression: string; result: string }[]>([])

  const run = (raw = expression) => {
    if (!raw.trim()) return
    try {
      const value = evaluateExpression(raw, degrees)
      const formatted = formatNumber(value)
      setResult(formatted)
      setError('')
      setHistory(previous => [{ expression: raw, result: formatted }, ...previous].slice(0, 8))
    } catch (caught) {
      setResult('')
      setError(caught instanceof Error ? caught.message : 'Could not evaluate that expression.')
    }
  }

  const press = (key: (typeof KEYS)[number]) => {
    if (key.action === 'clear') {
      setExpression('')
      setResult('')
      setError('')
      return
    }
    if (key.action === 'back') {
      setExpression(value => value.slice(0, -1))
      return
    }
    if (key.action === 'equals') {
      run()
      return
    }
    setExpression(value => value + (key.insert ?? ''))
  }

  return (
    <div className="grid gap-4 lg:grid-cols-[1.2fr_1fr]">
      <div className="space-y-3">
        <div className="rounded-xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-bg))] p-4">
          <input
            value={expression}
            onChange={event => setExpression(event.target.value)}
            onKeyDown={event => {
              if (event.key === 'Enter') {
                event.preventDefault()
                run()
              }
            }}
            placeholder="e.g. 2*sqrt(3) + sin(30)"
            className="w-full bg-transparent text-lg font-mono text-right focus:outline-none"
          />
          <div className="mt-2 text-right text-2xl font-bold font-mono min-h-[2rem]">
            {error ? <span className="text-rose-500 text-sm">{error}</span> : result || '—'}
          </div>
        </div>

        <div className="flex items-center justify-between">
          <label className="flex items-center gap-2 text-xs text-[rgb(var(--color-muted))]">
            <input type="checkbox" checked={degrees} onChange={event => setDegrees(event.target.checked)} />
            Trigonometry in degrees
          </label>
          <button
            type="button"
            onClick={() => {
              setExpression('')
              setResult('')
              setError('')
              setHistory([])
            }}
            className="flex items-center gap-1 text-xs text-[rgb(var(--color-muted))] hover:text-[rgb(var(--color-text))]"
          >
            <RotateCcw size={12} /> Reset
          </button>
        </div>

        <div className="grid grid-cols-6 gap-1.5">
          {KEYS.map(key => (
            <button
              key={key.label}
              type="button"
              onClick={() => press(key)}
              className={`py-2.5 rounded-lg border text-sm font-medium transition-all ${
                key.action === 'equals'
                  ? 'border-indigo-500 bg-indigo-600 text-white hover:bg-indigo-500'
                  : key.action
                    ? 'border-[rgb(var(--color-border))] bg-[rgb(var(--color-bg))] hover:bg-rose-500/10'
                    : 'border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] hover:bg-indigo-500/10'
              }`}
            >
              {key.label}
            </button>
          ))}
        </div>
      </div>

      <div className="rounded-xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] p-4">
        <div className="flex items-center justify-between mb-2">
          <h4 className="text-sm font-semibold">History</h4>
          <Delete size={13} className="text-[rgb(var(--color-muted))]" />
        </div>
        {history.length === 0 ? (
          <p className="text-xs text-[rgb(var(--color-muted))]">Results you compute will appear here.</p>
        ) : (
          <ul className="space-y-2 max-h-72 overflow-y-auto">
            {history.map((item, index) => (
              <li key={`${item.expression}-${index}`}>
                <button
                  type="button"
                  onClick={() => {
                    setExpression(item.expression)
                    setResult(item.result)
                    setError('')
                  }}
                  className="w-full text-left rounded-lg border border-[rgb(var(--color-border))] px-3 py-2 hover:bg-[rgb(var(--color-bg))]"
                >
                  <p className="text-xs font-mono text-[rgb(var(--color-muted))] break-all">{item.expression}</p>
                  <p className="text-sm font-mono font-semibold break-all">= {item.result}</p>
                </button>
              </li>
            ))}
          </ul>
        )}
        <p className="mt-3 text-[11px] text-[rgb(var(--color-muted))]">
          Supports + − × ÷ ^ !, parentheses, sin/cos/tan, sqrt, ln, log, exp, abs, π and e.
        </p>
      </div>
    </div>
  )
}
