import { useEffect, useState } from 'react'
import { Bot, Loader2, Send, X } from 'lucide-react'
import { askAI, getAIStatus } from '../services/api'
import { MathText } from '../utils/katex'

interface Props {
  open: boolean
  onClose: () => void
  questionId?: string
  questionPrompt?: string
}

const MODES = [
  { id: 'explain', label: 'Explain the method' },
  { id: 'socratic', label: 'Socratic hints' },
  { id: 'trap', label: 'Exam traps' },
]

export function AITutorDrawer({ open, onClose, questionId, questionPrompt }: Props) {
  const [enabled, setEnabled] = useState<boolean | null>(null)
  const [model, setModel] = useState<string | null>(null)
  const [question, setQuestion] = useState('')
  const [attempt, setAttempt] = useState('')
  const [mode, setMode] = useState('explain')
  const [answer, setAnswer] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  useEffect(() => {
    if (!open) return
    setQuestion(questionPrompt ?? '')
    setAttempt('')
    setAnswer('')
    setError('')
    getAIStatus()
      .then(status => {
        setEnabled(status.enabled)
        setModel(status.model)
      })
      .catch(() => {
        setEnabled(false)
        setModel(null)
      })
  }, [open, questionPrompt])

  if (!open) return null

  const send = async () => {
    if (!question.trim() && !questionId) {
      setError('Type a question first.')
      return
    }
    setLoading(true)
    setError('')
    setAnswer('')
    try {
      const response = await askAI({
        question_id: questionId,
        question: question.trim() || undefined,
        user_attempt: attempt.trim() || undefined,
        mode,
      })
      setAnswer(response.answer)
    } catch (caught) {
      const detail =
        caught && typeof caught === 'object' && 'response' in caught
          ? // eslint-disable-next-line @typescript-eslint/no-explicit-any
            ((caught as any).response?.data?.detail as string | undefined)
          : undefined
      setError(detail ?? 'The AI tutor is unavailable right now.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="fixed inset-0 z-50 flex justify-end">
      <div className="absolute inset-0 bg-black/50 backdrop-blur-sm" onClick={onClose} />
      <aside className="relative w-full max-w-md h-full bg-[rgb(var(--color-surface))] border-l border-[rgb(var(--color-border))] shadow-2xl flex flex-col">
        <header className="flex items-center gap-2 px-4 py-3 border-b border-[rgb(var(--color-border))]">
          <Bot size={18} className="text-indigo-500" />
          <div className="flex-1">
            <h3 className="text-sm font-semibold">AI Tutor</h3>
            <p className="text-[11px] text-[rgb(var(--color-muted))]">
              {enabled === null ? 'Checking…' : enabled ? `Groq · ${model ?? 'ready'}` : 'Not configured'}
            </p>
          </div>
          <button type="button" onClick={onClose} className="p-1 rounded hover:opacity-70" aria-label="Close AI tutor">
            <X size={18} />
          </button>
        </header>

        <div className="flex-1 overflow-y-auto p-4 space-y-3">
          {enabled === false && (
            <div className="rounded-xl border border-amber-500/40 bg-amber-500/10 p-3 text-xs text-amber-700 dark:text-amber-200">
              Set <code className="font-mono">GROQ_API_KEY</code> in the backend environment and restart the API to enable
              the optional AI tutor. Everything else in the dashboard works without it.
            </div>
          )}

          <label className="block text-xs space-y-1">
            <span className="text-[rgb(var(--color-muted))]">Question</span>
            <textarea
              value={question}
              onChange={event => setQuestion(event.target.value)}
              rows={3}
              placeholder="Paste a question or describe what you are stuck on…"
              className="w-full px-3 py-2 rounded-xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-bg))] text-sm"
            />
          </label>

          <label className="block text-xs space-y-1">
            <span className="text-[rgb(var(--color-muted))]">Your attempt (optional)</span>
            <textarea
              value={attempt}
              onChange={event => setAttempt(event.target.value)}
              rows={2}
              placeholder="What did you try?"
              className="w-full px-3 py-2 rounded-xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-bg))] text-sm"
            />
          </label>

          <div className="flex flex-wrap gap-1.5">
            {MODES.map(item => (
              <button
                key={item.id}
                type="button"
                onClick={() => setMode(item.id)}
                className={`px-2.5 py-1 rounded-full text-xs border transition-all ${
                  mode === item.id
                    ? 'border-indigo-500 bg-indigo-500/15 text-indigo-600 dark:text-indigo-300'
                    : 'border-[rgb(var(--color-border))] text-[rgb(var(--color-muted))]'
                }`}
              >
                {item.label}
              </button>
            ))}
          </div>

          {error && <p className="text-xs text-rose-600 dark:text-rose-400">{error}</p>}

          {answer && (
            <div className="rounded-xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-bg))] p-3 text-sm leading-relaxed">
              <MathText text={answer} />
            </div>
          )}
        </div>

        <footer className="p-3 border-t border-[rgb(var(--color-border))]">
          <button
            type="button"
            onClick={() => void send()}
            disabled={loading || enabled === false}
            className="w-full flex items-center justify-center gap-2 px-4 py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-sm font-semibold disabled:opacity-40"
          >
            {loading ? <Loader2 size={15} className="animate-spin" /> : <Send size={15} />}
            {loading ? 'Thinking…' : 'Ask the tutor'}
          </button>
        </footer>
      </aside>
    </div>
  )
}
