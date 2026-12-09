import { useState } from 'react'
import { X } from 'lucide-react'
import { flagMistake } from '../services/api'

const CATEGORIES = [
  { id: 'calculation_slip', label: '🔢 Arithmetic / calculation slip', hint: 'Right method, small arithmetic error.' },
  { id: 'formula_forgotten', label: '📐 Forgot the formula or condition', hint: 'Could not recall the exact result or its hypotheses.' },
  { id: 'trap_fallen', label: '⚠️ Fell into an exam trap', hint: 'Misread the question or picked a distractor.' },
  { id: 'concept_gap', label: '🧠 Concept is unfamiliar', hint: 'The underlying idea is not clear yet.' },
  { id: 'limits_error', label: '∫ Bounds / limits error', hint: 'Wrong region, support or integration limits.' },
]

interface Props {
  questionId: string
  onClose: () => void
  onFlagged?: () => void
}

export function DiagnosticModal({ questionId, onClose, onFlagged }: Props) {
  const [selected, setSelected] = useState<string | null>(null)
  const [notes, setNotes] = useState('')
  const [saving, setSaving] = useState(false)

  const save = async () => {
    if (!selected || saving) return
    setSaving(true)
    try {
      await flagMistake({
        question_id: questionId,
        diagnostic_category: selected,
        user_notes: notes.trim() || undefined,
      })
      onFlagged?.()
      onClose()
    } finally {
      setSaving(false)
    }
  }

  return (
    <div className="fixed inset-0 bg-black/60 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div className="bg-[rgb(var(--color-surface))] border border-[rgb(var(--color-border))] rounded-2xl p-6 w-full max-w-md shadow-2xl">
        <div className="flex items-center justify-between mb-2">
          <h3 className="font-semibold text-lg">Why did you get this wrong?</h3>
          <button onClick={onClose} className="p-1 rounded hover:opacity-70" aria-label="Close">
            <X size={18} />
          </button>
        </div>
        <p className="text-sm text-[rgb(var(--color-muted))] mb-4">
          Tag the main reason. It goes into your mistake notebook and drives the review queue.
        </p>
        <div className="space-y-2">
          {CATEGORIES.map(category => (
            <button
              key={category.id}
              type="button"
              onClick={() => setSelected(category.id)}
              className={`w-full text-left px-4 py-3 rounded-xl border transition-all text-sm ${
                selected === category.id
                  ? 'border-rose-500 bg-rose-500/10'
                  : 'border-[rgb(var(--color-border))] hover:bg-[rgb(var(--color-bg))]'
              }`}
            >
              <span className="font-medium">{category.label}</span>
              <span className="block text-xs text-[rgb(var(--color-muted))] mt-0.5">{category.hint}</span>
            </button>
          ))}
        </div>
        <textarea
          value={notes}
          onChange={event => setNotes(event.target.value)}
          rows={2}
          placeholder="Optional note to your future self…"
          className="mt-3 w-full px-3 py-2 rounded-xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-bg))] text-sm focus:outline-none focus:ring-2 focus:ring-rose-500/40"
        />
        <div className="flex gap-2 mt-4">
          <button
            type="button"
            onClick={onClose}
            className="flex-1 px-4 py-2 rounded-xl border border-[rgb(var(--color-border))] text-sm"
          >
            Skip
          </button>
          <button
            type="button"
            onClick={() => void save()}
            disabled={!selected || saving}
            className="flex-1 px-4 py-2 rounded-xl bg-rose-600 hover:bg-rose-500 disabled:opacity-40 text-white text-sm font-semibold"
          >
            {saving ? 'Saving…' : 'Save diagnosis'}
          </button>
        </div>
      </div>
    </div>
  )
}
