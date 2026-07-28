import { useEffect, useState } from 'react'
import { api } from './api'
import './App.css'

const field = () => ({ label: '', field_type: 'text', required: false })
const call = (path, token, options) => api(path, { token, ...options })

function Auth({ onLogin }) {
  const [register, setRegister] = useState(false)
  const [error, setError] = useState('')
  const [busy, setBusy] = useState(false)
  async function submit(event) {
    event.preventDefault(); setBusy(true); setError('')
    const data = new FormData(event.currentTarget); const body = { email: data.get('email'), password: data.get('password') }
    try { if (register) await api('/auth/register', { method: 'POST', body }); onLogin(await api('/auth/login', { method: 'POST', body })) } catch (e) { setError(e.message) } finally { setBusy(false) }
  }
  return <main className="auth"><section className="panel"><span>AI FORM AGENT</span><h1>{register ? 'Create account' : 'Welcome back'}</h1><form onSubmit={submit}><label>Email<input name="email" type="email" required /></label><label>Password<input name="password" type="password" minLength="8" required /></label><button disabled={busy}>{busy ? 'Please wait…' : register ? 'Create account' : 'Sign in'}</button></form>{error && <p className="alert">{error}</p>}<button className="link" onClick={() => setRegister(!register)}>{register ? 'Already have an account?' : 'Need an account?'}</button></section></main>
}

function Card({ form, token, userId, refresh, setMessage }) {
  const [session, setSession] = useState(null); const [answer, setAnswer] = useState(''); const [error, setError] = useState('')
  const run = async task => { setError(''); try { await task() } catch (e) { setError(e.message) } }
  return <article className="card"><h3>{form.title}</h3><p>{form.description}</p><ul>{form.fields.map(item => <li key={item.id}>{item.label}{item.required ? ' *' : ''}</li>)}</ul><div className="actions"><button onClick={() => run(async () => setSession((await call(`/agent/fill-form/${userId}/${form.id}`, token, { method: 'POST' })).result))}>Fill from profile</button><button className="danger" onClick={() => run(async () => { await call(`/forms/${form.id}`, token, { method: 'DELETE' }); setMessage('Form deleted.'); refresh() })}>Delete</button></div>{error && <p className="alert">{error}</p>}{session && <div className="session"><strong>{session.status === 'completed' ? 'Form completed' : session.question}</strong>{session.status !== 'completed' && <form className="inline" onSubmit={e => { e.preventDefault(); run(async () => { setSession(await call(`/conversation/${session.session_id}`, token, { method: 'POST', params: { answer } })); setAnswer('') }) }}><input value={answer} onChange={e => setAnswer(e.target.value)} required placeholder="Your answer"/><button>Continue</button></form>}</div>}</article>
}

function Workspace({ token, userId, logout }) {
  const [forms, setForms] = useState([]); const [message, setMessage] = useState(''); const [error, setError] = useState(''); const [prompt, setPrompt] = useState(''); const [file, setFile] = useState(null); const [draft, setDraft] = useState({ title: '', description: '', fields: [field()] })
  const refresh = async () => { try { setForms(await call('/forms/', token)) } catch (e) { setError(e.message) } }
  useEffect(() => { refresh() }, [])
  const run = async task => { setError(''); setMessage(''); try { await task() } catch (e) { setError(e.message) } }
  return <main><header><div><span>AI FORM AGENT</span><h1>Form workspace</h1><p>Create forms, upload your CV, and complete forms with your saved profile.</p></div><button className="secondary" onClick={logout}>Sign out</button></header>{error && <p className="alert">{error}</p>}{message && <p className="success">{message}</p>}
    <section className="panel"><h2>Generate with AI</h2><form className="inline" onSubmit={e => { e.preventDefault(); run(async () => { await call('/ai/generate-form', token, { method: 'POST', params: { prompt } }); setPrompt(''); setMessage('AI form created.'); refresh() }) }}><input value={prompt} onChange={e => setPrompt(e.target.value)} required placeholder="Describe the form you need"/><button>Generate</button></form></section>
    <section className="panel two"><div><h2>Create manually</h2><form onSubmit={e => { e.preventDefault(); run(async () => { await call('/forms/', token, { method: 'POST', body: draft }); setDraft({ title: '', description: '', fields: [field()] }); setMessage('Form created.'); refresh() }) }}><input value={draft.title} onChange={e => setDraft({ ...draft, title: e.target.value })} required placeholder="Form title"/><textarea value={draft.description} onChange={e => setDraft({ ...draft, description: e.target.value })} required placeholder="Description"/>{draft.fields.map((item, index) => <div className="fieldrow" key={index}><input value={item.label} onChange={e => { const fields = [...draft.fields]; fields[index] = { ...item, label: e.target.value }; setDraft({ ...draft, fields }) }} required placeholder="Field label"/><select value={item.field_type} onChange={e => { const fields = [...draft.fields]; fields[index] = { ...item, field_type: e.target.value }; setDraft({ ...draft, fields }) }}><option>text</option><option>email</option><option>tel</option><option>date</option></select><label><input type="checkbox" checked={item.required} onChange={e => { const fields = [...draft.fields]; fields[index] = { ...item, required: e.target.checked }; setDraft({ ...draft, fields }) }}/>Required</label></div>)}<button type="button" className="secondary" onClick={() => setDraft({ ...draft, fields: [...draft.fields, field()] })}>Add field</button> <button>Save form</button></form></div><div><h2>Upload CV</h2><p>Upload a PDF to create the profile used for filling forms.</p><input type="file" accept="application/pdf" onChange={e => setFile(e.target.files?.[0])}/><button disabled={!file} onClick={() => run(async () => { const data = new FormData(); data.append('file', file); const result = await call('/documents/upload', token, { method: 'POST', formData: data }); setMessage(`Profile saved: ${result.profile.name || result.profile.email}`) })}>Upload and extract</button></div></section>
    <section><h2>Your forms</h2><div className="grid">{forms.map(form => <Card key={form.id} form={form} token={token} userId={userId} refresh={refresh} setMessage={setMessage}/>)}</div></section>
  </main>
}

export default function App() { const [auth, setAuth] = useState(() => ({ token: localStorage.getItem('access_token'), userId: localStorage.getItem('user_id') })); if (!auth.token) return <Auth onLogin={result => { localStorage.setItem('access_token', result.access_token); localStorage.setItem('user_id', result.user_id); setAuth({ token: result.access_token, userId: result.user_id }) }} />; return <Workspace token={auth.token} userId={auth.userId} logout={() => { localStorage.clear(); setAuth({}) }} /> }
