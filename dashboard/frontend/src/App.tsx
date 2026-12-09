import { useState } from 'react'
import { ThemeProvider } from './context/ThemeContext'
import { CourseProvider, useCourse } from './context/CourseContext'
import { Navbar } from './components/Navbar'
import { Sidebar } from './components/Sidebar'
import { PracticeArena } from './components/PracticeArena'
import { FlashcardViewer } from './components/FlashcardViewer'
import { DailyRollout } from './components/DailyRollout'
import { SavedLibrary } from './components/SavedLibrary'
import { ArchiveSection } from './components/ArchiveSection'
import { MistakeNotebook } from './components/MistakeNotebook'
import { AnalyticsBanner } from './components/AnalyticsBanner'
import { SpeedRecognitionDrill } from './components/SpeedRecognitionDrill'
import { MockQuizSimulator } from './components/MockQuizSimulator'
import { ToolsPanel } from './components/ToolsPanel'
import type { Tool } from './components/ToolsPanel'
import { AITutorDrawer } from './components/AITutorDrawer'
import type { Mode, Question, QuestionFilter } from './types'

function AppContent() {
  const { course, setCourse } = useCourse()
  const [mode, setMode] = useState<Mode>('practice')
  const [selectedWeek, setSelectedWeek] = useState<number | null>(null)
  const [selectedTopic, setSelectedTopic] = useState<string | null>(null)
  const [filter, setFilter] = useState<QuestionFilter>('all')
  const [focusQuestionId, setFocusQuestionId] = useState<string | null>(null)
  const [refreshKey, setRefreshKey] = useState(0)
  const [toolRequest, setToolRequest] = useState<Tool>('scratchpad')
  const [aiOpen, setAiOpen] = useState(false)
  const [aiQuestion, setAiQuestion] = useState<Question | null>(null)

  const bump = () => setRefreshKey(value => value + 1)

  const openTool = (tool: Tool) => {
    setToolRequest(tool)
    setMode('tools')
  }

  const reviewMistake = (questionId: string) => {
    setFocusQuestionId(questionId)
    setSelectedWeek(null)
    setSelectedTopic(null)
    setFilter('all')
    setMode('practice')
  }

  const askAI = (question: Question | null) => {
    setAiQuestion(question)
    setAiOpen(true)
  }

  const showSidebar = mode === 'practice' || mode === 'mistakes'

  const renderMain = () => {
    switch (mode) {
      case 'flashcards':
        return <FlashcardViewer course={course} refreshKey={refreshKey} onDataChange={bump} />
      case 'daily':
        return <DailyRollout course={course} refreshKey={refreshKey} onDataChange={bump} />
      case 'saved':
        return <SavedLibrary course={course} refreshKey={refreshKey} onDataChange={bump} />
      case 'archive':
        return (
          <ArchiveSection
            course={course}
            refreshKey={refreshKey}
            onDataChange={bump}
            onGoToPractice={reviewMistake}
          />
        )
      case 'drill':
        return <SpeedRecognitionDrill course={course} refreshKey={refreshKey} onDataChange={bump} />
      case 'mock':
        return <MockQuizSimulator course={course} refreshKey={refreshKey} onDataChange={bump} />
      case 'mistakes':
        return (
          <MistakeNotebook
            course={course}
            refreshKey={refreshKey}
            onReview={reviewMistake}
            onDataChange={bump}
          />
        )
      case 'tools':
        return (
          <ToolsPanel
            key={`tools-${toolRequest}`}
            course={course}
            initialTool={toolRequest}
            onAskAI={() => askAI(null)}
          />
        )
      default:
        return (
          <PracticeArena
            course={course}
            selectedWeek={selectedWeek}
            selectedTopic={selectedTopic}
            filter={filter}
            focusQuestionId={focusQuestionId}
            refreshKey={refreshKey}
            onDataChange={bump}
            onAskAI={askAI}
          />
        )
    }
  }

  return (
    <div className="min-h-screen flex flex-col bg-[rgb(var(--color-bg))]">
      <Navbar
        mode={mode}
        setMode={setMode}
        course={course}
        setCourse={setCourse}
        refreshKey={refreshKey}
        onOpenCalculator={() => openTool('calculator')}
        onOpenFormula={() => openTool('formula')}
        onOpenTheory={() => openTool('theory')}
      />
      <div className="flex flex-1 overflow-hidden">
        {showSidebar && (
          <Sidebar
            selectedWeek={selectedWeek}
            onWeekSelect={setSelectedWeek}
            selectedTopic={selectedTopic}
            onTopicSelect={setSelectedTopic}
            filter={filter}
            onFilterChange={setFilter}
            refreshKey={refreshKey}
          />
        )}
        <main className="flex-1 overflow-y-auto p-5">
          <AnalyticsBanner course={course} refreshKey={refreshKey} />
          {renderMain()}
        </main>
      </div>

      <AITutorDrawer
        open={aiOpen}
        onClose={() => setAiOpen(false)}
        questionId={aiQuestion?.id}
        questionPrompt={aiQuestion?.prompt}
      />
    </div>
  )
}

export default function App() {
  return (
    <ThemeProvider>
      <CourseProvider>
        <AppContent />
      </CourseProvider>
    </ThemeProvider>
  )
}
