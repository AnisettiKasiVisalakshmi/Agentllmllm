
import React, { useState, useRef, useEffect } from 'react';
import './App.css';

function App() {
  const [messages, setMessages] = useState([
    { sender: 'bot', text: 'Hello! How can I assist you today?', source: null }
  ]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const sendMessage = async () => {
    if (!input.trim()) return;

    const userMessage = { sender: 'user', text: input, source: null };
    setMessages(prev => [...prev, userMessage]);
    setInput('');
    setLoading(true);

    try {
      const response = await fetch('http://localhost:5000/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: input })
      });

      const data = await response.json();
      const botMessage = {
        sender: 'bot',
        text: data.reply,
        source: data.route || 'Unknown'
      };

      setMessages(prev => [...prev, botMessage]);
    } catch (err) {
      setMessages(prev => [...prev, { sender: 'bot', text: '❌ Error occurred.', source: null }]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <aside className="sidebar">
        <div className="heading">TalkToAI</div>
        <ul>
          <li><span className="icon">🆕</span> New Chat</li>
          <li><span className="icon">🕘</span> Chat History</li>
          <li><span className="icon">👤</span> Profile Page</li>
        </ul>
        <div className="logout">Logout</div>
      </aside>
      <main className="chat">
        <div className="messages">
          {messages.map((msg, index) => (
            <div key={index} className={`message-container ${msg.sender}`}>
              <div className={`message ${msg.sender}`}>
                {msg.text}
                {msg.source && (
                  <div className="source-tag">
                    🔍 Source: {msg.source}
                  </div>
                )}
              </div>
            </div>
          ))}
          {loading && (
            <div className="loading-bar">
              <div className="progress-bar" />
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>
        <div className="input-area">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Type your message..."
          />
          <button onClick={sendMessage}>➤</button>
        </div>
      </main>
    </div>
  );
}

export default App;
