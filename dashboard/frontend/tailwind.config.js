/** @type {import('tailwindcss').Config} */
export default {
  darkMode: 'class',
  content: ['./index.html', './src/**/*.{js,ts,jsx,tsx}'],
  theme: {
    extend: {
      colors: {
        // Dark theme surfaces
        surface: { DEFAULT: '#0f172a', elevated: '#1e293b', border: '#334155' },
        // Maths accent (Indigo)
        maths: { light: '#818cf8', DEFAULT: '#6366f1', dark: '#4f46e5' },
        // Stats accent (Cyan)
        stats: { light: '#67e8f9', DEFAULT: '#22d3ee', dark: '#0891b2' },
      },
      fontFamily: { sans: ['Inter', 'system-ui', 'sans-serif'] },
    },
  },
  plugins: [],
}
