import { useEffect, useState } from 'react'
import { Bookmark, BookmarkCheck } from 'lucide-react'
import { getSavedStatus, saveItem, unsaveItem } from '../services/api'
import type { CourseId, SavedItemType } from '../types'

interface Props {
  itemType: SavedItemType
  itemId: string
  courseId?: CourseId
  showLabel?: boolean
  className?: string
  onToggle?: (saved: boolean) => void
}

export function SaveButton({ itemType, itemId, courseId, showLabel = false, className = '', onToggle }: Props) {
  const [saved, setSaved] = useState(false)
  const [busy, setBusy] = useState(false)

  useEffect(() => {
    let cancelled = false
    getSavedStatus(itemType, itemId)
      .then(result => {
        if (!cancelled) setSaved(result.saved)
      })
      .catch(() => undefined)
    return () => {
      cancelled = true
    }
  }, [itemType, itemId])

  const toggle = async () => {
    if (busy) return
    setBusy(true)
    try {
      if (saved) {
        await unsaveItem(itemType, itemId)
        setSaved(false)
        onToggle?.(false)
      } else {
        await saveItem({ item_type: itemType, item_id: itemId, course_id: courseId })
        setSaved(true)
        onToggle?.(true)
      }
    } finally {
      setBusy(false)
    }
  }

  return (
    <button
      type="button"
      onClick={toggle}
      disabled={busy}
      title={saved ? 'Remove from Saved Library' : 'Save to Saved Library'}
      className={`inline-flex items-center gap-1.5 px-2.5 py-1.5 rounded-lg border text-xs font-medium transition-all disabled:opacity-60 ${
        saved
          ? 'border-amber-500/50 bg-amber-500/15 text-amber-600 dark:text-amber-300'
          : 'border-[rgb(var(--color-border))] text-[rgb(var(--color-muted))] hover:text-[rgb(var(--color-text))]'
      } ${className}`}
    >
      {saved ? <BookmarkCheck size={14} /> : <Bookmark size={14} />}
      {showLabel && <span>{saved ? 'Saved' : 'Save'}</span>}
    </button>
  )
}
