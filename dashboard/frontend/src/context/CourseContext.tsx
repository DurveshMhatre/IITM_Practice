import { createContext, useContext, useState } from 'react'
type Course = 'maths2' | 'stats2'
interface CourseContextType { course: Course; setCourse: (c: Course) => void }
const CourseContext = createContext<CourseContextType>({ course: 'maths2', setCourse: () => {} })
export function CourseProvider({ children }: { children: React.ReactNode }) {
  const [course, setCourse] = useState<Course>('maths2')
  return <CourseContext.Provider value={{ course, setCourse }}>{children}</CourseContext.Provider>
}
export const useCourse = () => useContext(CourseContext)
