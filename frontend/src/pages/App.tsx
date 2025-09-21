import React, {useState} from 'react'

export default function App() {
  const [file, setFile] = useState<File | null>(null)
  const [result, setResult] = useState<any>(null)
  const handleUpload = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!file) return alert('Select a file')
    const fd = new FormData()
    fd.append('file', file)
    // Send to n8n webhook via reverse proxy
    const res = await fetch('/n8n/webhook/upload', { method: 'POST', body: fd })
    const json = await res.json()
    setResult(json)
  }
  return (
    <div style={{padding:20}}>
      <h1>ProtectAI - Minimal Frontend</h1>
      <form onSubmit={handleUpload}>
        <input type="file" onChange={e => setFile(e.target.files?.[0] ?? null)} />
        <button type="submit">Upload</button>
      </form>
      <pre>{JSON.stringify(result, null, 2)}</pre>
    </div>
  )
}
