/**
 * Small, dependency-free scientific expression evaluator for the virtual
 * calculator. It supports + - * / % ^, parentheses, factorials, the constants
 * pi/e and the usual trigonometry/log functions. No eval() is used.
 */

type Token =
  | { type: 'number'; value: number }
  | { type: 'name'; value: string }
  | { type: 'op'; value: string }

const NAMES = new Set([
  'sin', 'cos', 'tan', 'asin', 'acos', 'atan', 'sqrt', 'cbrt', 'ln', 'log',
  'exp', 'abs', 'fact', 'pi', 'e', 'π',
])

function tokenize(input: string, variables: Set<string>): Token[] {
  const tokens: Token[] = []
  let i = 0
  while (i < input.length) {
    const ch = input[i]
    if (/\s/.test(ch)) { i += 1; continue }
    if (/[0-9.]/.test(ch)) {
      let j = i
      while (j < input.length && /[0-9.]/.test(input[j])) j += 1
      if (input[j] === 'e' && /[0-9+-]/.test(input[j + 1] ?? '')) {
        j += 1
        if (input[j] === '+' || input[j] === '-') j += 1
        while (j < input.length && /[0-9]/.test(input[j])) j += 1
      }
      const raw = input.slice(i, j)
      const value = Number(raw)
      if (!Number.isFinite(value)) throw new Error(`Bad number: ${raw}`)
      tokens.push({ type: 'number', value })
      i = j
      continue
    }
    if (/[A-Za-zπ]/.test(ch)) {
      let j = i
      while (j < input.length && /[A-Za-z0-9π]/.test(input[j])) j += 1
      const name = input.slice(i, j).toLowerCase()
      if (!NAMES.has(name) && !variables.has(name)) throw new Error(`Unknown name: ${name}`)
      tokens.push({ type: 'name', value: name })
      i = j
      continue
    }
    if ('+-*/^!()%'.includes(ch)) {
      tokens.push({ type: 'op', value: ch })
      i += 1
      continue
    }
    throw new Error(`Unexpected character: ${ch}`)
  }
  return tokens
}

function factorial(value: number): number {
  if (!Number.isInteger(value) || value < 0 || value > 170) throw new Error('Factorial needs a non-negative integer')
  let result = 1
  for (let i = 2; i <= value; i += 1) result *= i
  return result
}

export function evaluateExpression(
  input: string,
  degrees = false,
  variables: Record<string, number> = {},
): number {
  const variableNames = new Set(Object.keys(variables).map(name => name.toLowerCase()))
  const tokens = tokenize(
    input.replace(/×/g, '*').replace(/÷/g, '/').replace(/−/g, '-'),
    variableNames,
  )
  let pos = 0

  const peek = () => tokens[pos]
  const consume = () => tokens[pos++]
  const isOp = (value: string) => peek()?.type === 'op' && peek().value === value

  function parseExpression(): number {
    let value = parseTerm()
    while (isOp('+') || isOp('-')) {
      const op = consume().value
      const rhs = parseTerm()
      value = op === '+' ? value + rhs : value - rhs
    }
    return value
  }

  function parseTerm(): number {
    let value = parseUnary()
    while (isOp('*') || isOp('/') || isOp('%')) {
      const op = consume().value
      const rhs = parseUnary()
      if (op === '*') value *= rhs
      else if (op === '/') {
        if (rhs === 0) throw new Error('Division by zero')
        value /= rhs
      } else {
        if (rhs === 0) throw new Error('Modulo by zero')
        value %= rhs
      }
    }
    return value
  }

  function parseUnary(): number {
    if (isOp('+')) { consume(); return parseUnary() }
    if (isOp('-')) { consume(); return -parseUnary() }
    return parsePower()
  }

  function parsePower(): number {
    const base = parsePostfix()
    if (isOp('^')) {
      consume()
      return Math.pow(base, parseUnary())
    }
    return base
  }

  function parsePostfix(): number {
    let value = parsePrimary()
    while (isOp('!')) { consume(); value = factorial(value) }
    return value
  }

  function parsePrimary(): number {
    const token = peek()
    if (!token) throw new Error('Unexpected end of expression')

    if (token.type === 'number') {
      consume()
      return token.value
    }

    if (token.type === 'name') {
      consume()
      const name = token.value
      if (name === 'pi' || name === 'π') return Math.PI
      if (name === 'e') return Math.E
      if (variableNames.has(name)) return variables[name] ?? 0

      if (isOp('(')) {
        consume()
        const arg = parseExpression()
        if (!isOp(')')) throw new Error('Missing closing parenthesis')
        consume()
        return applyFunction(name, arg, degrees)
      }
      // Allow "sin 30" as well as "sin(30)".
      const arg = parseUnary()
      return applyFunction(name, arg, degrees)
    }

    if (token.type === 'op' && token.value === '(') {
      consume()
      const value = parseExpression()
      if (!isOp(')')) throw new Error('Missing closing parenthesis')
      consume()
      return value
    }

    throw new Error(`Unexpected token: ${token.value}`)
  }

  const result = parseExpression()
  if (pos !== tokens.length) throw new Error('Unexpected trailing input')
  if (!Number.isFinite(result)) throw new Error('Result is not finite')
  return result
}

function applyFunction(name: string, arg: number, degrees: boolean): number {
  const toRadians = (value: number) => (degrees ? (value * Math.PI) / 180 : value)
  const fromRadians = (value: number) => (degrees ? (value * 180) / Math.PI : value)
  switch (name) {
    case 'sin': return Math.sin(toRadians(arg))
    case 'cos': return Math.cos(toRadians(arg))
    case 'tan': return Math.tan(toRadians(arg))
    case 'asin': return fromRadians(Math.asin(arg))
    case 'acos': return fromRadians(Math.acos(arg))
    case 'atan': return fromRadians(Math.atan(arg))
    case 'sqrt': return Math.sqrt(arg)
    case 'cbrt': return Math.cbrt(arg)
    case 'ln': return Math.log(arg)
    case 'log': return Math.log10(arg)
    case 'exp': return Math.exp(arg)
    case 'abs': return Math.abs(arg)
    case 'fact': return factorial(arg)
    default: throw new Error(`Unknown function: ${name}`)
  }
}

export function formatNumber(value: number): string {
  if (!Number.isFinite(value)) return 'Error'
  if (Number.isInteger(value)) return String(value)
  const rounded = Number(value.toPrecision(12))
  return String(rounded)
}
