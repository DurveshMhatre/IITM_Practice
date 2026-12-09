import { useState } from 'react'
import { Bot, Calculator, FileText, Grid3X3, PenTool, Shapes, ShieldAlert, Wrench } from 'lucide-react'
import type { CourseId } from '../types'
import { FormulaQuickSheet } from './FormulaQuickSheet'
import { MatrixRowReducer } from './MatrixRowReducer'
import { RegionPlotter2D } from './RegionPlotter2D'
import { ScratchpadCanvas } from './ScratchpadCanvas'
import { TheoryFactSheet } from './TheoryFactSheet'
import { VirtualCalculator } from './VirtualCalculator'

interface Props {
  course: CourseId
  initialTool?: Tool
  onAskAI: () => void
}

export type Tool = 'scratchpad' | 'calculator' | 'plotter' | 'matrix' | 'formula' | 'theory'

const TOOLS: { id: Tool; label: string; icon: React.ReactNode; hint: string }[] = [
  { id: 'scratchpad', label: 'Scratchpad', icon: <PenTool size={15} />, hint: 'Work by hand without paper' },
  { id: 'calculator', label: 'Calculator', icon: <Calculator size={15} />, hint: 'Safe scientific evaluator' },
  { id: 'plotter', label: 'Region plotter', icon: <Shapes size={15} />, hint: 'Visualise double-integral limits' },
  { id: 'matrix', label: 'Matrix reducer', icon: <Grid3X3 size={15} />, hint: 'Step-by-step RREF' },
  { id: 'formula', label: 'Formula sheet', icon: <FileText size={15} />, hint: 'Search and export formulas' },
  { id: 'theory', label: 'Theory & Facts', icon: <ShieldAlert size={15} />, hint: 'Daily Week 1-12 axioms, theorems & MSQ traps' },
]

export function ToolsPanel({ course, initialTool = 'scratchpad', onAskAI }: Props) {
  const [tool, setTool] = useState<Tool>(initialTool)

  return (
    <div className="max-w-5xl mx-auto space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <h2 className="text-lg font-semibold flex items-center gap-2">
          <Wrench size={18} className="text-indigo-500" /> Exam Tools
        </h2>
        <button
          type="button"
          onClick={onAskAI}
          className="flex items-center gap-1.5 px-3 py-2 rounded-xl border border-indigo-500/40 text-indigo-600 dark:text-indigo-300 text-xs font-medium hover:bg-indigo-500/10"
        >
          <Bot size={14} /> Ask the AI tutor
        </button>
      </div>

      <div className="flex flex-wrap gap-1.5">
        {TOOLS.map(item => (
          <button
            key={item.id}
            type="button"
            title={item.hint}
            onClick={() => setTool(item.id)}
            className={`flex items-center gap-1.5 px-3 py-2 rounded-xl border text-xs font-medium transition-all ${
              tool === item.id
                ? 'border-indigo-500 bg-indigo-500/10 text-indigo-600 dark:text-indigo-300'
                : 'border-[rgb(var(--color-border))] text-[rgb(var(--color-muted))] hover:text-[rgb(var(--color-text))]'
            }`}
          >
            {item.icon}
            {item.label}
          </button>
        ))}
      </div>

      <div className="rounded-2xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] p-4">
        {tool === 'scratchpad' && <ScratchpadCanvas />}
        {tool === 'calculator' && <VirtualCalculator />}
        {tool === 'plotter' && <RegionPlotter2D />}
        {tool === 'matrix' && <MatrixRowReducer />}
        {tool === 'formula' && <FormulaQuickSheet course={course} />}
        {tool === 'theory' && <TheoryFactSheet course={course} />}
      </div>
    </div>
  )
}
