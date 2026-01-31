import { useState } from 'react'

function App() {
  const [input, setInput] = useState(`@Test
public void loginTest() {
    driver.get("https://example.com/login");
    driver.findElement(By.id("username")).sendKeys("admin");
    driver.findElement(By.id("password")).sendKeys("secret");
    driver.findElement(By.id("submit")).click();
    Assert.assertTrue(driver.findElement(By.id("welcome")).isDisplayed());
}`)
  const [output, setOutput] = useState('')
  const [logs, setLogs] = useState([])
  const [status, setStatus] = useState('idle') // idle, loading, success, error

  const handleConvert = async () => {
    setStatus('loading')
    setLogs([])
    try {
      const res = await fetch('/convert', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          source_code: input,
          output_language: 'typescript'
        }),
      })
      const data = await res.json()

      if (data.status === 'success') {
        setOutput(data.converted_code)
        setStatus('success')
        setLogs(data.logs || [])
      } else {
        setStatus('error')
        setLogs(data.logs || ['Unknown error'])
      }
    } catch (e) {
      setStatus('error')
      setLogs([e.message])
    }
  }

  return (
    <>
      <header>
        <h1>B.L.A.S.T. Converter</h1>
        <div style={{ color: 'var(--text-secondary)', fontSize: '0.9rem' }}>Selenium Java → Playwright TS</div>
      </header>

      <main>
        <div className="pane">
          <div className="pane-header">
            <span>Java Source</span>
            <span style={{ fontSize: '0.8rem', opacity: 0.7 }}>TestNG / Selenium</span>
          </div>
          <textarea
            className="editor"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            spellCheck="false"
          />
        </div>

        <div className="controls">
          <button
            className="convert-btn"
            onClick={handleConvert}
            disabled={status === 'loading'}
          >
            {status === 'loading' ? 'Converting...' : '→ Convert'}
          </button>
        </div>

        <div className="pane">
          <div className="pane-header">
            <span>Playwright TypeScript</span>
            <span style={{ fontSize: '0.8rem', opacity: 0.7 }}>Generated</span>
          </div>
          <textarea
            className="output"
            value={output}
            readOnly
            spellCheck="false"
            placeholder="Result will appear here..."
          />
        </div>
      </main>

      <div className="status-bar">
        {status === 'loading' && <span>Processing...</span>}
        {status === 'success' && <span className="status-success">✓ Conversion Complete</span>}
        {status === 'error' && <span className="status-error">⚠ Error: {logs.join(', ')}</span>}
        {status === 'idle' && <span>Ready</span>}
      </div>
    </>
  )
}

export default App
