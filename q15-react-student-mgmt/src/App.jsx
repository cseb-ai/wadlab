import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';

// Import newly isolated components from the pages directory
import Home from './pages/Home.jsx';
import About from './pages/About.jsx';
import Contact from './pages/Contact.jsx';
import Login from './pages/Login.jsx';
import Registration from './pages/Registration.jsx';

function App() {
  const navBtn = { padding: '10px 20px', textDecoration: 'none', color: '#ecf0f1', fontWeight: 'bold' };

  return (
    <Router>
      <div style={{fontFamily: 'Arial, sans-serif'}}>
        <nav style={{padding: '15px 30px', background: '#2c3e50', display:'flex', gap:'15px', justifyContent:'center'}}>
          <Link to="/" style={navBtn}>Home</Link>
          <Link to="/about" style={navBtn}>About</Link>
          <Link to="/contact" style={navBtn}>Contact</Link>
          <Link to="/login" style={navBtn}>Login</Link>
          <Link to="/register" style={navBtn}>Registration</Link>
        </nav>

        <main style={{ minHeight: '80vh', background: '#f8f9fa' }}>
            <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/about" element={<About />} />
            <Route path="/contact" element={<Contact />} />
            <Route path="/login" element={<Login />} />
            <Route path="/register" element={<Registration />} />
            </Routes>
        </main>
      </div>
    </Router>
  );
}
export default App;
