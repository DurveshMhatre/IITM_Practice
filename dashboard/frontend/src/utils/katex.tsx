import katex from 'katex'

export function renderLatex(latex: string, displayMode = false): string {
  try {
    return katex.renderToString(latex, {
      displayMode,
      throwOnError: false,
      trust: true,
      strict: false,
    })
  } catch {
    return escapeHtml(latex)
  }
}

function escapeHtml(value: string): string {
  return value
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
}

// Auto-renders $$...$$ block math and $...$ inline math, escaping all other text.
export function processLatex(text: string): string {
  if (!text) return ''
  const pattern = /\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$/g
  let result = ''
  let lastIndex = 0
  let match: RegExpExecArray | null

  while ((match = pattern.exec(text)) !== null) {
    const plain = text.slice(lastIndex, match.index)
    result += escapeHtml(plain).replace(/\n/g, '<br/>')
    if (match[1] !== undefined) {
      result += `<span class="math-block">${renderLatex(match[1].trim(), true)}</span>`
    } else if (match[2] !== undefined) {
      result += `<span class="math-inline">${renderLatex(match[2].trim(), false)}</span>`
    }
    lastIndex = match.index + match[0].length
  }

  result += escapeHtml(text.slice(lastIndex)).replace(/\n/g, '<br/>')
  return result
}

export function MathText({ text, className = '' }: { text: string; className?: string }) {
  return <span className={className} dangerouslySetInnerHTML={{ __html: processLatex(text) }} />
}
