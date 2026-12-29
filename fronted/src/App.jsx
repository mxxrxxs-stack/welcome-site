import { useEffect, useState } from 'react'

export default function App() {
  const [heading, setHeading] = useState('Loading…')

  useEffect(() => {
    const controller = new AbortController()

    async function loadGreeting() {
      try {
        const response = await fetch('/api/greeting', {
          signal: controller.signal,
        })
        if (!response.ok) {
          throw new Error(`HTTP ${response.status}`)
        }

        const data = await response.json()
        setHeading(data.message)
      } catch {
        if (!controller.signal.aborted) {
          setHeading('Could not load the greeting.')
        }
      }
    }

    loadGreeting()
    return () => controller.abort()
  }, [])

  return <main><h1>{heading}</h1></main>
}
