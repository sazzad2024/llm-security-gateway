import { useState } from 'react';
import './Chat.css';

export default function Chat() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  const sendMessage = async (e) => {
    e.preventDefault();
    if (!input.trim()) return;

    const newMessages = [...messages, { role: 'user', content: input }];
    setMessages(newMessages);
    setInput('');
    setIsLoading(true);

    try {
      const response = await fetch(`${import.meta.env.VITE_API_URL || 'http://localhost:8000'}/v1/chat/completions`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-Api-Key': 'admin-key-123'
        },
        body: JSON.stringify({
          messages: newMessages,
          model: "gpt-3.5-turbo"
        })
      });

      if (!response.ok) {
        const errorData = await response.json();
        setMessages(prev => [...prev, { role: 'assistant', content: `🚨 Gateway Blocked: ${errorData.error || response.statusText}` }]);
      } else {
        const result = await response.json();
        const assistantResponse = result.choices[0].message.content;
        setMessages(prev => [...prev, { role: 'assistant', content: assistantResponse }]);
      }
    } catch (err) {
      setMessages(prev => [...prev, { role: 'assistant', content: '🚨 Connection error from Security Gateway proxy.' }]);
    }
    
    setIsLoading(false);
  };

  return (
    <div className="chat-container card">
      <h2>Interactive Security Test Chat</h2>
      <p style={{ color: '#94a3b8', fontSize: '0.9rem', marginBottom: '1rem' }}>
        Try asking for political advice or dropping PII like a SSN (e.g. 123-45-6789).
      </p>
      
      <div className="chat-history">
        {messages.length === 0 && (
          <div style={{ color: '#475569', marginTop: '2rem' }}>
            No messages yet. Send a prompt to start testing the proxy!
          </div>
        )}
        {messages.map((msg, idx) => (
          <div key={idx} className={`message ${msg.role}`}>
            <div className="message-bubble">{msg.content}</div>
          </div>
        ))}
        {isLoading && (
          <div className="message assistant">
            <div className="message-bubble typing">Analyzing input... (Routing via Gateway)</div>
          </div>
        )}
      </div>

      <form onSubmit={sendMessage} className="chat-input-form">
        <input 
          type="text" 
          value={input} 
          onChange={(e) => setInput(e.target.value)} 
          placeholder="Type a prompt to test your gateway..." 
          disabled={isLoading}
        />
        <button type="submit" disabled={isLoading || !input.trim()}>
          Send
        </button>
      </form>
    </div>
  );
}
