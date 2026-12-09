import { useEffect, useRef, useState } from 'react'
import { AlertTriangle, FunctionSquare } from 'lucide-react'
import { evaluateExpression } from '../utils/calc'

interface Bounds {
  upper: string
  lower: string
  xMin: number
  xMax: number
  yMin: number
  yMax: number
}

const PRESETS: { label: string; bounds: Bounds }[] = [
  { label: 'Triangle', bounds: { upper: '1 - x', lower: '0', xMin: 0, xMax: 1, yMin: 0, yMax: 1 } },
  { label: 'Under √x', bounds: { upper: 'sqrt(x)', lower: '0', xMin: 0, xMax: 4, yMin: 0, yMax: 2 } },
  { label: 'Quarter circle', bounds: { upper: 'sqrt(4 - x^2)', lower: '0', xMin: 0, xMax: 2, yMin: 0, yMax: 2 } },
  { label: 'e^{-x}', bounds: { upper: 'exp(-x)', lower: '0', xMin: 0, xMax: 3, yMin: 0, yMax: 1 } },
]

const WIDTH = 640
const HEIGHT = 420
const PAD = 42

export function RegionPlotter2D() {
  const canvasRef = useRef<HTMLCanvasElement | null>(null)
  const [bounds, setBounds] = useState<Bounds>(PRESETS[0].bounds)
  const [error, setError] = useState('')

  useEffect(() => {
    const canvas = canvasRef.current
    const context = canvas?.getContext('2d')
    if (!canvas || !context) return
    const ratio = window.devicePixelRatio || 1
    canvas.width = WIDTH * ratio
    canvas.height = HEIGHT * ratio
    context.setTransform(ratio, 0, 0, ratio, 0, 0)
    context.clearRect(0, 0, WIDTH, HEIGHT)

    const { upper, lower, xMin, xMax, yMin, yMax } = bounds
    if (xMax <= xMin || yMax <= yMin) {
      setError('The maximum must be greater than the minimum on both axes.')
      return
    }

    const toX = (x: number) => PAD + ((x - xMin) / (xMax - xMin)) * (WIDTH - PAD * 2)
    const toY = (y: number) => HEIGHT - PAD - ((y - yMin) / (yMax - yMin)) * (HEIGHT - PAD * 2)

    // background + grid
    context.fillStyle = 'rgba(99, 102, 241, 0.04)'
    context.fillRect(PAD, PAD, WIDTH - PAD * 2, HEIGHT - PAD * 2)

    context.strokeStyle = 'rgba(148, 163, 184, 0.25)'
    context.lineWidth = 1
    for (let step = 0; step <= 8; step += 1) {
      const gx = PAD + (step / 8) * (WIDTH - PAD * 2)
      const gy = PAD + (step / 8) * (HEIGHT - PAD * 2)
      context.beginPath()
      context.moveTo(gx, PAD)
      context.lineTo(gx, HEIGHT - PAD)
      context.stroke()
      context.beginPath()
      context.moveTo(PAD, gy)
      context.lineTo(WIDTH - PAD, gy)
      context.stroke()
    }

    const axisY = Math.min(Math.max(toY(0), PAD), HEIGHT - PAD)
    const axisX = Math.min(Math.max(toX(0), PAD), WIDTH - PAD)
    context.strokeStyle = 'rgba(148, 163, 184, 0.8)'
    context.lineWidth = 1.5
    context.beginPath()
    context.moveTo(PAD, axisY)
    context.lineTo(WIDTH - PAD, axisY)
    context.moveTo(axisX, PAD)
    context.lineTo(axisX, HEIGHT - PAD)
    context.stroke()

    context.fillStyle = 'rgba(148, 163, 184, 1)'
    context.font = '11px Inter, system-ui, sans-serif'
    context.fillText(`${xMin}`, PAD, HEIGHT - PAD + 16)
    context.fillText(`${xMax}`, WIDTH - PAD - 12, HEIGHT - PAD + 16)
    context.fillText(`${yMax}`, axisX + 6, PAD + 10)
    context.fillText(`${yMin}`, axisX + 6, HEIGHT - PAD - 2)

    const samples = 260
    const upperPoints: { x: number; y: number }[] = []
    const lowerPoints: { x: number; y: number }[] = []
    try {
      for (let index = 0; index <= samples; index += 1) {
        const x = xMin + ((xMax - xMin) * index) / samples
        const variables = { x }
        const up = evaluateExpression(upper, false, variables)
        const low = evaluateExpression(lower, false, variables)
        if (!Number.isFinite(up) || !Number.isFinite(low)) throw new Error('Function is undefined in this range.')
        upperPoints.push({ x: toX(x), y: toY(Math.max(Math.min(up, yMax), yMin)) })
        lowerPoints.push({ x: toX(x), y: toY(Math.max(Math.min(low, yMax), yMin)) })
      }
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : 'Could not evaluate the functions.')
      return
    }
    setError('')

    context.beginPath()
    upperPoints.forEach((point, index) => {
      if (index === 0) context.moveTo(point.x, point.y)
      else context.lineTo(point.x, point.y)
    })
    for (let index = lowerPoints.length - 1; index >= 0; index -= 1) {
      context.lineTo(lowerPoints[index].x, lowerPoints[index].y)
    }
    context.closePath()
    context.fillStyle = 'rgba(99, 102, 241, 0.28)'
    context.fill()
    context.strokeStyle = 'rgba(99, 102, 241, 0.9)'
    context.lineWidth = 2
    context.stroke()
  }, [bounds])

  const update = (patch: Partial<Bounds>) => setBounds(previous => ({ ...previous, ...patch }))

  return (
    <div className="space-y-3">
      <div className="flex flex-wrap gap-2">
        {PRESETS.map(preset => (
          <button
            key={preset.label}
            type="button"
            onClick={() => setBounds(preset.bounds)}
            className="px-3 py-1.5 rounded-lg border border-[rgb(var(--color-border))] text-xs hover:bg-indigo-500/10"
          >
            {preset.label}
          </button>
        ))}
      </div>

      <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
        <label className="text-xs space-y-1">
          <span className="text-[rgb(var(--color-muted))]">Upper curve y = f(x)</span>
          <input
            value={bounds.upper}
            onChange={event => update({ upper: event.target.value })}
            className="w-full px-3 py-2 rounded-lg border border-[rgb(var(--color-border))] bg-[rgb(var(--color-bg))] font-mono text-xs"
          />
        </label>
        <label className="text-xs space-y-1">
          <span className="text-[rgb(var(--color-muted))]">Lower curve y = g(x)</span>
          <input
            value={bounds.lower}
            onChange={event => update({ lower: event.target.value })}
            className="w-full px-3 py-2 rounded-lg border border-[rgb(var(--color-border))] bg-[rgb(var(--color-bg))] font-mono text-xs"
          />
        </label>
        <div className="grid grid-cols-2 gap-2">
          {([
            ['xMin', 'x min'],
            ['xMax', 'x max'],
            ['yMin', 'y min'],
            ['yMax', 'y max'],
          ] as const).map(([key, label]) => (
            <label key={key} className="text-xs space-y-1">
              <span className="text-[rgb(var(--color-muted))]">{label}</span>
              <input
                type="number"
                value={bounds[key]}
                onChange={event => update({ [key]: Number(event.target.value) } as Partial<Bounds>)}
                className="w-full px-2 py-2 rounded-lg border border-[rgb(var(--color-border))] bg-[rgb(var(--color-bg))] font-mono text-xs"
              />
            </label>
          ))}
        </div>
      </div>

      {error && (
        <div className="flex items-center gap-2 text-xs text-amber-600 dark:text-amber-300">
          <AlertTriangle size={13} /> {error}
        </div>
      )}

      <div className="rounded-xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-bg))] p-2 overflow-hidden">
        <canvas ref={canvasRef} className="w-full h-auto" style={{ aspectRatio: `${WIDTH} / ${HEIGHT}` }} />
      </div>

      <p className="text-xs text-[rgb(var(--color-muted))] flex items-center gap-1.5">
        <FunctionSquare size={13} />
        Shaded region is g(x) ≤ y ≤ f(x) for x in [x min, x max]. Use for double-integral limits.
      </p>
    </div>
  )
}
