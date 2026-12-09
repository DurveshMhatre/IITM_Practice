import { MathText } from '../utils/katex'

interface Props {
  text: string
  block?: boolean
  className?: string
}

export function KaTeXMath({ text, block = false, className = '' }: Props) {
  if (block) {
    return (
      <div className={`math-block overflow-x-auto py-2 ${className}`}>
        <MathText text={`$$${text}$$`} />
      </div>
    )
  }
  return <MathText text={text} className={className} />
}
