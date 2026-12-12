import { createContext, useContext, useState } from 'react'
type Course = 'maths2' | 'stats2'
interface CourseContextType { course: Course; setCourse: (c: Course) => void }
const CourseContext = createContext<CourseContextType>({ course: 'maths2', setCourse: () => {} })

function readSavedCourse(): Course {
  try {
    const saved = window.localStorage.getItem('iitm-dashboard-course')
    return saved === 'maths2' || saved === 'stats2' ? saved : 'maths2'
  } catch {
    return 'maths2'
  }
}

export function CourseProvider({ children }: { children: React.ReactNode }) {
  const [course, setCourse] = useState<Course>(readSavedCourse)
  const saveCourse = (nextCourse: Course) => {
    setCourse(nextCourse)
    try {
      window.localStorage.setItem('iitm-dashboard-course', nextCourse)
    } catch {
      // The dashboard remains usable when browser storage is unavailable.
    }
  }
  return <CourseContext.Provider value={{ course, setCourse: saveCourse }}>{children}</CourseContext.Provider>
}
export const useCourse = () => useContext(CourseContext)
