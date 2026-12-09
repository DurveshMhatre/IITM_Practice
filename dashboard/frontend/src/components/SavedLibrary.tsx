import { useCallback, useEffect, useState } from 'react'
import { Bookmark, BookmarkX, Layers, ListChecks } from 'lucide-react'
import { getSaved, unsaveItem } from '../services/api'
import type { CourseId, SavedItem, SavedItemType } from '../types'
import { MathText } from '../utils/katex'

interface Props {
  course: CourseId
  refreshKey: number
  onDataChange: () => void
}

export function SavedLibrary({ course, refreshKey, onDataChange }: Props) {
  const [tab, setTab] = useState<SavedItemType>('question')
  const [items, setItems] = useState<SavedItem[]>([])
  const [loading, setLoading] = useState(true)

  const load = useCallback(() => {
    setLoading(true)
    getSaved(tab, course)
      .then(setItems)
      .catch(() => setItems([]))
      .finally(() => setLoading(false))
  }, [tab, course])

  useEffect(() => {
    load()
  }, [load, refreshKey])

  const remove = async (item: SavedItem) => {
    await unsaveItem(item.item_type, item.item_id)
    setItems(previous => previous.filter(entry => entry.id !== item.id))
    onDataChange()
  }

  return (
    <div className="max-w-3xl mx-auto space-y-5">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <h2 className="text-lg font-bold text-[rgb(var(--color-text))] flex items-center gap-2">
          <Bookmark size={18} className="text-amber-500" /> Saved Library
        </h2>
        <div className="flex gap-1 bg-[rgb(var(--color-bg))] rounded-lg p-1 border border-[rgb(var(--color-border))]">
          <button
            type="button"
            onClick={() => setTab('question')}
            className={`flex items-center gap-1.5 px-3 py-1.5 rounded-md text-xs font-medium ${
              tab === 'question' ? 'bg-[rgb(var(--color-surface))] shadow-sm' : 'text-[rgb(var(--color-muted))]'
            }`}
          >
            <ListChecks size={13} /> Questions
          </button>
          <button
            type="button"
            onClick={() => setTab('flashcard')}
            className={`flex items-center gap-1.5 px-3 py-1.5 rounded-md text-xs font-medium ${
              tab === 'flashcard' ? 'bg-[rgb(var(--color-surface))] shadow-sm' : 'text-[rgb(var(--color-muted))]'
            }`}
          >
            <Layers size={13} /> Flashcards
          </button>
        </div>
      </div>

      {loading ? (
        <div className="flex items-center justify-center h-48 text-[rgb(var(--color-muted))]">
          <div className="text-center"><div className="text-4xl mb-3 animate-pulse">🔖</div><p>Loading saved items…</p></div>
        </div>
      ) : items.length === 0 ? (
        <div className="text-center py-16 text-[rgb(var(--color-muted))]">
          <div className="text-4xl mb-3">🔖</div>
          <p>Nothing saved yet. Bookmark questions or flashcards to see them here.</p>
        </div>
      ) : (
        <ul className="space-y-3">
          {items.map(item => (
            <li
              key={item.id}
              className="rounded-2xl border border-[rgb(var(--color-border))] bg-[rgb(var(--color-surface))] p-4 flex items-start gap-3"
            >
              <div className="flex-1 space-y-1.5">
                {item.item_type === 'question' && item.question ? (
                  <>
                    <div className="flex flex-wrap items-center gap-2 text-[11px]">
                      <span className="px-2 py-0.5 rounded-full bg-indigo-500/15 text-indigo-600 dark:text-indigo-300 font-medium">
                        Week {item.question.week_number}
                      </span>
                      <span className="px-2 py-0.5 rounded-full bg-slate-500/15 text-[rgb(var(--color-muted))]">{item.question.difficulty}</span>
                      {item.question.is_pyq && (
                        <span className="px-2 py-0.5 rounded-full bg-rose-500/15 text-rose-600 dark:text-rose-300 font-semibold">PYQ</span>
                      )}
                    </div>
                    <div className="text-sm text-[rgb(var(--color-text))]">
                      <MathText text={item.question.prompt} />
                    </div>
                  </>
                ) : item.item_type === 'flashcard' && item.flashcard ? (
                  <>
                    <p className="text-sm font-semibold text-[rgb(var(--color-text))]">{item.flashcard.concept_name}</p>
                    <div className="text-sm text-[rgb(var(--color-text))]">
                      <MathText text={`$${item.flashcard.formula_latex}$`} />
                    </div>
                    <p className="text-xs text-[rgb(var(--color-muted))]"><MathText text={item.flashcard.key_insight} /></p>
                  </>
                ) : (
                  <p className="text-xs text-[rgb(var(--color-muted))]">Item no longer available ({item.item_id})</p>
                )}
              </div>
              <button
                type="button"
                onClick={() => remove(item)}
                title="Remove from Saved Library"
                className="p-2 rounded-lg border border-[rgb(var(--color-border))] text-[rgb(var(--color-muted))] hover:text-rose-500 hover:border-rose-500/40"
              >
                <BookmarkX size={15} />
              </button>
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}
