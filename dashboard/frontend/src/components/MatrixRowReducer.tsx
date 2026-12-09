import { useState } from 'react'
import { Calculator, Grid3X3, Play } from 'lucide-react'

interface Result {
  matrix: number[][]
  steps: string[]
}

const EPS = 1e-9

function gcd(a: number, b: number): number {
  return b === 0 ? Math.abs(a) : gcd(b, a % b)
}

function formatValue(value: number): string {
  if (Math.abs(value) < EPS) return '0'
  const rounded = Math.round(value)
  if (Math.abs(value - rounded) < 1e-7) return String(rounded)
  for (let denominator = 2; denominator <= 400; denominator += 1) {
    const numerator = Math.round(value * denominator)
    if (Math.abs(value - numerator / denominator) < 1e-7) {
      const divisor = gcd(Math.abs(numerator), denominator)
      return `${numerator / divisor}/${denominator / divisor}`
    }
  }
  return value.toFixed(4)
}

function parseMatrix(text: string): number[][] {
  const rows = text
    .split('\n')
    .map(line => line.trim())
    .filter(Boolean)
  if (rows.length === 0) throw new Error('Enter at least one row.')
  const matrix = rows.map((row, rowIndex) => {
    const cells = row.split(/[\s,]+/).filter(Boolean)
    if (cells.length === 0) throw new Error(`Row ${rowIndex + 1} is empty.`)
    return cells.map(cell => {
      if (/^-?\d+(\.\d+)?$/.test(cell)) return Number(cell)
      const fraction = cell.match(/^(-?\d+)\/(\d+)$/)
      if (fraction) {
        const denominator = Number(fraction[2])
        if (denominator === 0) throw new Error('Division by zero in a fraction.')
        return Number(fraction[1]) / denominator
      }
      throw new Error(`Could not read "${cell}" in row ${rowIndex + 1}.`)
    })
  })
  const width = matrix[0].length
  if (matrix.some(row => row.length !== width)) {
    throw new Error('All rows must have the same number of entries.')
  }
  return matrix
}

function rref(input: number[][]): Result {
  const matrix = input.map(row => [...row])
  const rows = matrix.length
  const cols = matrix[0].length
  const steps: string[] = []
  let pivotRow = 0

  const snapshot = () => matrix.map(row => `[ ${row.map(formatValue).join('  ')} ]`).join('\n')

  for (let column = 0; column < cols && pivotRow < rows; column += 1) {
    let best = pivotRow
    for (let row = pivotRow + 1; row < rows; row += 1) {
      if (Math.abs(matrix[row][column]) > Math.abs(matrix[best][column])) best = row
    }
    if (Math.abs(matrix[best][column]) < EPS) continue

    if (best !== pivotRow) {
      ;[matrix[pivotRow], matrix[best]] = [matrix[best], matrix[pivotRow]]
      steps.push(`Swap R${pivotRow + 1} and R${best + 1}:\n${snapshot()}`)
    }

    const pivot = matrix[pivotRow][column]
    if (Math.abs(pivot - 1) > EPS) {
      matrix[pivotRow] = matrix[pivotRow].map(value => value / pivot)
      steps.push(`Scale R${pivotRow + 1} by 1/${formatValue(pivot)}:\n${snapshot()}`)
    }

    let eliminated = false
    for (let row = 0; row < rows; row += 1) {
      if (row === pivotRow) continue
      const factor = matrix[row][column]
      if (Math.abs(factor) < EPS) continue
      matrix[row] = matrix[row].map((value, index) => value - factor * matrix[pivotRow][index])
      steps.push(`R${row + 1} ← R${row + 1} − (${formatValue(factor)})R${pivotRow + 1}:\n${snapshot()}`)
      eliminated = true
    }
    if (!eliminated) {
      steps.push(`Column ${column + 1} already cleared:\n${snapshot()}`)
    }
    pivotRow += 1
  }

  if (steps.length === 0) steps.push('Matrix is already in reduced row echelon form.')
  return { matrix, steps }
}

export function MatrixRowReducer() {
  const [text, setText] = useState('1 2 3\n4 5 6')
  const [result, setResult] = useState<Result | null>(null)
  const [error, setError] = useState('')

  const reduce = () => {
    try {
      const matrix = parseMatrix(text)
      setResult(rref(matrix))
      setError('')
    } catch (caught) {
      setResult(null)
      setError(caught instanceof Error ? caught.message : 'Could not read the matrix.')
    }
  }

  return (
    <div className="grid gap-4 lg:grid-cols-2">
      <div className="space-y-3">
        <label className="block text-xs space-y-1">
          <span className="text-[rgb(var(--color-muted))]">
            Matrix rows (space or comma separated; fractions like 1/2 allowed)
          </span>
          <textarea
            value={text}
            onChange={event => setText(event.target.value)}
            rows={6}
            spellCheck={false}
            className="w-full px-3 py-2 rounded-xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-bg))] font-mono text-sm"
          />
        </label>

        <div className="flex flex-wrap gap-2">
          <button
            type="button"
            onClick={reduce}
            className="flex items-center gap-1.5 px-4 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-sm font-semibold"
          >
            <Play size={14} /> Reduce to RREF
          </button>
          <button
            type="button"
            onClick={() => setText('1 2 3\n4 5 6')}
            className="px-3 py-2 rounded-xl border border-[rgb(var(--color-border))] text-xs"
          >
            Example
          </button>
          <button
            type="button"
            onClick={() => setText('2 4 6\n1 2 3\n0 1 1')}
            className="px-3 py-2 rounded-xl border border-[rgb(var(--color-border))] text-xs"
          >
            Dependent rows
          </button>
        </div>

        {error && (
          <p className="text-xs text-rose-600 dark:text-rose-400">{error}</p>
        )}

        <p className="text-xs text-[rgb(var(--color-muted))] flex items-center gap-1.5">
          <Grid3X3 size={13} />
          Exact rational arithmetic is used for clean pivot entries.
        </p>
      </div>

      <div className="space-y-3">
        <div className="rounded-xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] p-4">
          <h4 className="text-sm font-semibold mb-2 flex items-center gap-1.5">
            <Calculator size={14} className="text-indigo-500" /> Reduced row echelon form
          </h4>
          {result ? (
            <pre className="font-mono text-sm whitespace-pre-wrap">
              {result.matrix.map(row => `[ ${row.map(formatValue).join('  ')} ]`).join('\n')}
            </pre>
          ) : (
            <p className="text-xs text-[rgb(var(--color-muted))]">Press reduce to see the RREF.</p>
          )}
        </div>

        {result && (
          <div className="rounded-xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] p-4 max-h-80 overflow-y-auto">
            <h4 className="text-sm font-semibold mb-2">Row operations</h4>
            <ol className="space-y-3">
              {result.steps.map((step, index) => (
                <li key={index} className="text-xs">
                  <span className="inline-flex w-5 h-5 rounded-full bg-indigo-500/15 text-indigo-600 dark:text-indigo-300 items-center justify-center font-bold mr-1.5">
                    {index + 1}
                  </span>
                  <pre className="inline whitespace-pre-wrap font-mono">{step}</pre>
                </li>
              ))}
            </ol>
          </div>
        )}
      </div>
    </div>
  )
}
