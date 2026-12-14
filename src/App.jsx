import { useState } from 'react'
import './App.css'

function App() {
  const [query, setQuery] = useState('')
  const [suggestions, setSuggestions] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [searched, setSearched] = useState(false)

  async function handleSearch(event) {
    event.preventDefault()

    if (!query.trim()) {
      setError('Please enter a problem description.')
      return
    }

    setLoading(true)
    setError('')
    setSearched(false)

    try {
      const response = await fetch(
        'http://127.0.0.1:8000/suggestions/search',
        {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json'
          },
          body: JSON.stringify({
            query: query,
            top_k: 3
          })
        }
      )

      if (!response.ok) {
        throw new Error('Unable to retrieve suggestions.')
      }

      const data = await response.json()
      setSuggestions(data.suggestions)
      setSearched(true)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app">
      <header>
        <h1>AI Knowledge Base Search</h1>
        <p>Find similar resolved support tickets using AI.</p>
      </header>

      <main>
        <form onSubmit={handleSearch}>
          <label>Describe your issue</label>

          <textarea
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Example: I cannot log into my account..."
            rows="4"
          />

          <button type="submit" disabled={loading}>
            {loading ? 'Searching...' : 'Find Similar Tickets'}
          </button>
        </form>

        {error && <p className="error">{error}</p>}

        {searched && (
          <section className="results">
            <h2>Similar Resolved Tickets</h2>

            {suggestions.length === 0 ? (
              <p>No similar tickets found.</p>
            ) : (
              suggestions.map((ticket) => (
                <article className="ticket" key={ticket.ticket_id}>
                  <div className="ticket-heading">
                    <h3>{ticket.title}</h3>
                    <span>{ticket.ticket_id}</span>
                  </div>

                  <p>{ticket.description}</p>

                  <div className="ticket-footer">
                    <span>{ticket.status}</span>
                    <strong>
                      Similarity: {(ticket.similarity_score * 100).toFixed(2)}%
                    </strong>
                  </div>
                </article>
              ))
            )}
          </section>
        )}
      </main>
    </div>
  )
}

export default App