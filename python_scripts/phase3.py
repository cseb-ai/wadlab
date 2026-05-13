import os

# Q13: React Weather Chart Refit
q13_src = "b:/codes/wadlab/q13-react-weather-chart/src"
q13_app = """import React, { useState } from 'react';
import { Chart as ChartJS, CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend } from 'chart.js';
import { Bar } from 'react-chartjs-2';

ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend);

function App() {
  const [city, setCity] = useState('');
  const [weatherData, setWeatherData] = useState(null);
  
  const API_KEY = 'bd5e378503939ddaee76f12ad7a97608'; // Example ID

  const fetchWeather = async () => {
    if(!city) { alert("Please enter a city!"); return; }
    try {
      const res = await fetch(`https://api.openweathermap.org/data/2.5/weather?q=${city}&appid=${API_KEY}&units=metric`);
      if(!res.ok) throw new Error("City not found");
      setWeatherData(await res.json());
    } catch(err) { alert(err.message); }
  };

  const chartData = {
    labels: ['Temp (°C)', 'Humidity (%)'],
    datasets: [{
      label: `Metrics for ${weatherData?.name || ''}`,
      data: weatherData ? [weatherData.main.temp, weatherData.main.humidity] : [],
      backgroundColor: ['#e74c3c', '#3498db'],
      borderRadius: 5
    }]
  };

  return (
    <div style={{ fontFamily: 'Segoe UI', padding: '30px', maxWidth: '650px', margin: '40px auto', textAlign: 'center', background: '#f8f9fa', borderRadius: '12px', boxShadow: '0 10px 20px rgba(0,0,0,0.1)' }}>
      <h2 style={{ color: '#2c3e50', marginBottom: '20px' }}>🌤️ Weather Analytics</h2>
      <div style={{ display: 'flex', gap: '10px', justifyContent: 'center', marginBottom: '25px' }}>
        <input 
          type="text" 
          value={city} 
          onChange={e => setCity(e.target.value)} 
          placeholder="Enter city (e.g., London)"
          style={{ flex:'1', padding: '12px', borderRadius: '6px', border: '1px solid #ced4da', fontSize: '16px' }}
        />
        <button onClick={fetchWeather} style={{ padding: '12px 25px', cursor: 'pointer', background: '#27ae60', color: 'white', border: 'none', borderRadius: '6px', fontSize: '16px', fontWeight: 'bold' }}>
          Fetch
        </button>
      </div>
      
      {weatherData && (
        <div style={{ background: 'white', padding: '20px', borderRadius: '8px', boxShadow: '0 4px 6px rgba(0,0,0,0.05)' }}>
          <h3 style={{ color: '#34495e', margin: '0 0 15px 0' }}>{weatherData.name} - {weatherData.weather[0].main}</h3>
          <Bar data={chartData} options={{ responsive: true }} />
        </div>
      )}
    </div>
  );
}
export default App;
"""
with open(os.path.join(q13_src, "App.jsx"), "w", encoding="utf-8") as f: f.write(q13_app)

# Q15: React Student Management Multi-Page
q15_src = "b:/codes/wadlab/q15-react-student-mgmt/src"
q15_pages = os.path.join(q15_src, "pages")
if not os.path.exists(q15_pages): os.makedirs(q15_pages)

pages_files = {
    "Home.jsx": """import React from 'react';
export default function Home() {
    return <div style={{padding:'40px'}}><h2>🏠 Home Dashboard</h2><p>Welcome to the central Student Management System.</p></div>;
}""",
    "About.jsx": """import React from 'react';
export default function About() {
    return <div style={{padding:'40px'}}><h2>ℹ️ About Us</h2><p>Our institution provides top-tier tracking for student grading and analytics.</p></div>;
}""",
    "Contact.jsx": """import React from 'react';
export default function Contact() {
    return <div style={{padding:'40px'}}><h2>📞 Contact Support</h2><p>Email: admin@studentmgmt.edu<br/>Phone: 1-800-STUDENT</p></div>;
}""",
    "Login.jsx": """import React from 'react';
export default function Login() {
    return (
        <div style={{padding:'40px', maxWidth:'400px', margin:'auto', textAlign:'center'}}>
            <h2>🔐 Secure Login</h2>
            <input type="text" placeholder="Student ID" style={{width:'100%', padding:'10px', marginBottom:'15px'}}/><br/>
            <input type="password" placeholder="Password" style={{width:'100%', padding:'10px', marginBottom:'15px'}}/><br/>
            <button style={{width:'100%', padding:'10px', background:'#2980b9', color:'white', border:'none', cursor:'pointer'}}>Sign In</button>
        </div>
    );
}""",
    "Registration.jsx": """import React from 'react';
export default function Registration() {
    return (
        <div style={{padding:'40px', maxWidth:'400px', margin:'auto', textAlign:'center'}}>
            <h2>📝 New Student Registration</h2>
            <input type="text" placeholder="Full Legal Name" style={{width:'100%', padding:'10px', marginBottom:'15px'}}/><br/>
            <input type="email" placeholder="Campus Email" style={{width:'100%', padding:'10px', marginBottom:'15px'}}/><br/>
            <input type="password" placeholder="Create Password" style={{width:'100%', padding:'10px', marginBottom:'15px'}}/><br/>
            <button style={{width:'100%', padding:'10px', background:'#27ae60', color:'white', border:'none', cursor:'pointer'}}>Enroll</button>
        </div>
    );
}"""
}

for name, content in pages_files.items():
    with open(os.path.join(q15_pages, name), "w", encoding="utf-8") as f:
        f.write(content)

q15_app = """import React from 'react';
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
"""
with open(os.path.join(q15_src, "App.jsx"), "w", encoding="utf-8") as f: f.write(q15_app)
