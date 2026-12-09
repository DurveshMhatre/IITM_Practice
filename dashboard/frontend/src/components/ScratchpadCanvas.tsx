import { useEffect, useRef, useState } from 'react'
import { Download, Eraser, PenLine } from 'lucide-react'

const COLORS = ['#e2e8f0', '#6366f1', '#22d3ee', '#f59e0b', '#ef4444', '#10b981']

export function ScratchpadCanvas() {
  const canvasRef = useRef<HTMLCanvasElement | null>(null)
  const drawing = useRef(false)
  const last = useRef<{ x: number; y: number } | null>(null)
  const [color, setColor] = useState(COLORS[0])
  const [size, setSize] = useState(2)

  useEffect(() => {
    const canvas = canvasRef.current
    if (!canvas) return
    const resize = () => {
      const parent = canvas.parentElement
      if (!parent) return
      const ratio = window.devicePixelRatio || 1
      const rect = parent.getBoundingClientRect()
      const snapshot = canvas.width > 0 ? canvas.toDataURL() : null
      canvas.width = Math.max(Math.floor(rect.width * ratio), 1)
      canvas.height = Math.max(Math.floor(rect.height * ratio), 1)
      canvas.style.width = `${rect.width}px`
      canvas.style.height = `${rect.height}px`
      const context = canvas.getContext('2d')
      if (!context) return
      context.setTransform(ratio, 0, 0, ratio, 0, 0)
      context.lineCap = 'round'
      context.lineJoin = 'round'
      if (snapshot) {
        const image = new Image()
        image.onload = () => context.drawImage(image, 0, 0, rect.width, rect.height)
        image.src = snapshot
      }
    }
    resize()
    window.addEventListener('resize', resize)
    return () => window.removeEventListener('resize', resize)
  }, [])

  const point = (event: React.PointerEvent<HTMLCanvasElement>) => {
    const rect = event.currentTarget.getBoundingClientRect()
    return { x: event.clientX - rect.left, y: event.clientY - rect.top }
  }

  const start = (event: React.PointerEvent<HTMLCanvasElement>) => {
    event.currentTarget.setPointerCapture(event.pointerId)
    drawing.current = true
    last.current = point(event)
  }

  const move = (event: React.PointerEvent<HTMLCanvasElement>) => {
    if (!drawing.current) return
    const canvas = canvasRef.current
    const context = canvas?.getContext('2d')
    const current = point(event)
    if (!context || !last.current) return
    context.strokeStyle = color
    context.lineWidth = size
    context.beginPath()
    context.moveTo(last.current.x, last.current.y)
    context.lineTo(current.x, current.y)
    context.stroke()
    last.current = current
  }

  const end = () => {
    drawing.current = false
    last.current = null
  }

  const clear = () => {
    const canvas = canvasRef.current
    const context = canvas?.getContext('2d')
    if (!canvas || !context) return
    context.clearRect(0, 0, canvas.width, canvas.height)
  }

  const download = () => {
    const canvas = canvasRef.current
    if (!canvas) return
    const link = document.createElement('a')
    link.download = 'iitm-scratchpad.png'
    link.href = canvas.toDataURL('image/png')
    link.click()
  }

  return (
    <div className="space-y-3">
      <div className="flex flex-wrap items-center gap-3">
        <div className="flex items-center gap-1.5">
          <PenLine size={14} className="text-[rgb(var(--color-muted))]" />
          {COLORS.map(item => (
            <button
              key={item}
              type="button"
              onClick={() => setColor(item)}
              className={`w-5 h-5 rounded-full border-2 transition-transform ${
                color === item ? 'border-[rgb(var(--color-text))] scale-110' : 'border-transparent'
              }`}
              style={{ backgroundColor: item }}
              aria-label={`Colour ${item}`}
            />
          ))}
        </div>
        <label className="flex items-center gap-2 text-xs text-[rgb(var(--color-muted))]">
          Brush
          <input
            type="range"
            min={1}
            max={12}
            value={size}
            onChange={event => setSize(Number(event.target.value))}
            className="w-24"
          />
          {size}px
        </label>
        <div className="ml-auto flex gap-2">
          <button
            type="button"
            onClick={clear}
            className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg border border-[rgb(var(--color-border))] text-xs"
          >
            <Eraser size={13} /> Clear
          </button>
          <button
            type="button"
            onClick={download}
            className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg border border-[rgb(var(--color-border))] text-xs"
          >
            <Download size={13} /> Save PNG
          </button>
        </div>
      </div>
      <div className="h-[420px] rounded-xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-bg))] overflow-hidden">
        <canvas
          ref={canvasRef}
          className="touch-none cursor-crosshair"
          onPointerDown={start}
          onPointerMove={move}
          onPointerUp={end}
          onPointerLeave={end}
        />
      </div>
      <p className="text-xs text-[rgb(var(--color-muted))]">
        Use a mouse, trackpad or stylus. Nothing is uploaded; the pad is local to this page.
      </p>
    </div>
  )
}
