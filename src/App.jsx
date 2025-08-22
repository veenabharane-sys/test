import React, { useState, useEffect } from 'react'
import './App.css'

function App() {
  const [count, setCount] = useState(0)
  const [todos, setTodos] = useState([])
  const [newTodo, setNewTodo] = useState('')
  const [theme, setTheme] = useState('light')

  useEffect(() => {
    document.body.className = theme
  }, [theme])

  const addTodo = () => {
    if (newTodo.trim()) {
      setTodos([...todos, { id: Date.now(), text: newTodo, completed: false }])
      setNewTodo('')
    }
  }

  const toggleTodo = (id) => {
    setTodos(todos.map(todo => 
      todo.id === id ? { ...todo, completed: !todo.completed } : todo
    ))
  }

  const deleteTodo = (id) => {
    setTodos(todos.filter(todo => todo.id !== id))
  }

  const toggleTheme = () => {
    setTheme(theme === 'light' ? 'dark' : 'light')
  }

  return (
    <div className="app">
      <header className="header">
        <h1>🚀 Prototype App</h1>
        <button onClick={toggleTheme} className="theme-toggle">
          {theme === 'light' ? '🌙' : '☀️'}
        </button>
      </header>

      <main className="main">
        <section className="counter-section">
          <h2>Interactive Counter</h2>
          <div className="counter">
            <button onClick={() => setCount(count - 1)} className="btn btn-secondary">-</button>
            <span className="count">{count}</span>
            <button onClick={() => setCount(count + 1)} className="btn btn-primary">+</button>
          </div>
          <button onClick={() => setCount(0)} className="btn btn-outline">Reset</button>
        </section>

        <section className="todo-section">
          <h2>Todo List</h2>
          <div className="todo-input">
            <input
              type="text"
              value={newTodo}
              onChange={(e) => setNewTodo(e.target.value)}
              placeholder="Add a new todo..."
              onKeyPress={(e) => e.key === 'Enter' && addTodo()}
            />
            <button onClick={addTodo} className="btn btn-primary">Add</button>
          </div>
          <div className="todo-list">
            {todos.map(todo => (
              <div key={todo.id} className={`todo-item ${todo.completed ? 'completed' : ''}`}>
                <input
                  type="checkbox"
                  checked={todo.completed}
                  onChange={() => toggleTodo(todo.id)}
                />
                <span>{todo.text}</span>
                <button onClick={() => deleteTodo(todo.id)} className="btn btn-danger">×</button>
              </div>
            ))}
          </div>
        </section>

        <section className="features-section">
          <h2>Features</h2>
          <div className="features-grid">
            <div className="feature-card">
              <h3>🎨 Modern UI</h3>
              <p>Clean, responsive design with smooth animations</p>
            </div>
            <div className="feature-card">
              <h3>🌓 Dark Mode</h3>
              <p>Toggle between light and dark themes</p>
            </div>
            <div className="feature-card">
              <h3>📝 Todo Management</h3>
              <p>Add, complete, and delete todos</p>
            </div>
            <div className="feature-card">
              <h3>🔢 Interactive Counter</h3>
              <p>Simple counter with increment/decrement</p>
            </div>
          </div>
        </section>
      </main>

      <footer className="footer">
        <p>Built with React + Vite • Prototype App</p>
      </footer>
    </div>
  )
}

export default App