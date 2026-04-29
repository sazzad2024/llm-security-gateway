import { useState } from 'react'
import Dashboard from './components/Dashboard'
import Chat from './components/Chat'
import './index.css'

function App() {
  const [activeTab, setActiveTab] = useState('dashboard')

  return (
    <>
      <nav style={{ marginBottom: '2rem', display: 'flex', gap: '1rem', justifyContent: 'center' }}>
        <button 
          onClick={() => setActiveTab('dashboard')} 
          style={{ backgroundColor: activeTab === 'dashboard' ? '#3b82f6' : '#1e293b' }}
        >
          Dashboard Metrics
        </button>
        <button 
          onClick={() => setActiveTab('chat')}
          style={{ backgroundColor: activeTab === 'chat' ? '#3b82f6' : '#1e293b' }}
        >
          Test Chatbot UI
        </button>
      </nav>

      {activeTab === 'dashboard' ? <Dashboard /> : <Chat />}
    </>
  )
}

export default App
