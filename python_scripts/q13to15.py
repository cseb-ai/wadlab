import os

def create_react_app(path, name, deps, app_jsx):
    src = os.path.join(path, "src")
    if not os.path.exists(src): os.makedirs(src)

    package_json = f"""{{
  "name": "{name}",
  "private": true,
  "version": "0.0.0",
  "type": "module",
  "scripts": {{
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview"
  }},
  "dependencies": {{
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    {deps}
  }},
  "devDependencies": {{
    "@types/react": "^18.2.43",
    "@types/react-dom": "^18.2.17",
    "@vitejs/plugin-react": "^4.2.1",
    "vite": "^5.0.8"
  }}
}}
"""
    
    vite_config = """import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
})
"""

    index_html = """<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>React App - WAD Lab</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>
"""

    main_jsx = """import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.jsx'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)
"""

    with open(os.path.join(path, "package.json"), "w", encoding="utf-8") as f: f.write(package_json)
    with open(os.path.join(path, "vite.config.js"), "w", encoding="utf-8") as f: f.write(vite_config)
    with open(os.path.join(path, "index.html"), "w", encoding="utf-8") as f: f.write(index_html)
    with open(os.path.join(src, "main.jsx"), "w", encoding="utf-8") as f: f.write(main_jsx)
    with open(os.path.join(src, "App.jsx"), "w", encoding="utf-8") as f: f.write(app_jsx)

# Q13: React Weather Chart
q13_deps = '"chart.js": "^4.4.1", "react-chartjs-2": "^5.2.0"'
q13_app = """import React, { useState } from 'react';
import {
  Chart as ChartJS, CategoryScale, LinearScale,
  BarElement, Title, Tooltip, Legend
} from 'chart.js';
import { Bar } from 'react-chartjs-2';

ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend);

function App() {
  const [city, setCity] = useState('');
  const [weatherData, setWeatherData] = useState(null);
  
  const API_KEY = 'bd5e378503939ddaee76f12ad7a97608'; // Example API key

  const fetchWeather = async () => {
    if(!city) return;
    try {
      const res = await fetch(`https://api.openweathermap.org/data/2.5/weather?q=${city}&appid=${API_KEY}&units=metric`);
      if(!res.ok) throw new Error("City not found");
      const data = await res.json();
      setWeatherData(data);
    } catch(err) {
      alert(err.message);
    }
  };

  const chartData = {
    labels: ['Temperature (°C)', 'Humidity (%)'],
    datasets: [
      {
        label: `Weather Metrics for ${weatherData?.name || ''}`,
        data: weatherData ? [weatherData.main.temp, weatherData.main.humidity] : [],
        backgroundColor: ['rgba(255, 99, 132, 0.5)', 'rgba(54, 162, 235, 0.5)'],
      }
    ]
  };

  return (
    <div style={{fontFamily: 'Arial', padding: '20px', maxWidth: '600px', margin: 'auto', textAlign:'center'}}>
      <h2>React Weather Dashboard</h2>
      <input 
        type="text" 
        value={city} 
        onChange={e => setCity(e.target.value)} 
        placeholder="Enter City Name"
        style={{padding:'10px', width:'60%', marginRight:'10px'}}
      />
      <button onClick={fetchWeather} style={{padding:'10px 20px', cursor:'pointer'}}>Get Weather</button>
      
      {weatherData && (
        <div style={{marginTop: '30px'}}>
          <h3>Current Weather in {weatherData.name} ({weatherData.weather[0].main})</h3>
          <Bar data={chartData} options={{ responsive: true }} />
        </div>
      )}
    </div>
  );
}
export default App;
"""
create_react_app("b:/codes/wadlab/q13-react-weather-chart", "q13-react-weather", q13_deps, q13_app)

# Q14: React Cookies Demo
q14_deps = '"js-cookie": "^3.0.5"'
q14_app = """import React, { useState, useEffect } from 'react';
import Cookies from 'js-cookie';

function App() {
  const [username, setUsername] = useState('');
  const [savedUser, setSavedUser] = useState('');

  useEffect(() => {
    const userCookie = Cookies.get('username');
    if (userCookie) {
      setSavedUser(userCookie);
    }
  }, []);

  const saveCookie = () => {
    Cookies.set('username', username, { expires: 7 }); // Expires in 7 days
    setSavedUser(username);
    setUsername('');
    alert("Cookie Saved!");
  };

  const deleteCookie = () => {
    Cookies.remove('username');
    setSavedUser('');
    alert("Cookie Deleted!");
  };

  return (
    <div style={{fontFamily: 'Arial', padding: '50px', textAlign: 'center'}}>
      <h2>React Cookies Demonstration</h2>
      
      <div style={{marginBottom: '20px', padding:'20px', background:'#f0f0f0', display:'inline-block', borderRadius:'8px'}}>
        {savedUser ? 
          <h3>Welcome back, <span style={{color:'green'}}>{savedUser}</span>!</h3> : 
          <h3>No user cookie found.</h3>
        }
      </div>
      <br/>
      <input 
        type="text" 
        value={username} 
        onChange={e => setUsername(e.target.value)} 
        placeholder="Enter your name"
        style={{padding:'10px', fontSize:'16px'}}
      />
      <br/><br/>
      <button onClick={saveCookie} style={{padding:'10px 20px', marginRight:'10px', background:'green', color:'white', border:'none', borderRadius:'4px'}}>Save Cookie</button>
      <button onClick={deleteCookie} style={{padding:'10px 20px', background:'red', color:'white', border:'none', borderRadius:'4px'}}>Delete Cookie</button>
    </div>
  );
}
export default App;
"""
create_react_app("b:/codes/wadlab/q14-react-cookies", "q14-react-cookies", q14_deps, q14_app)

# Q15: React Student Management
q15_deps = '"react-router-dom": "^6.21.1"'
q15_app = """import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';

const Home = () => <h2>Welcome to Student Management System</h2>;
const About = () => <h2>About Us: We manage student data effectively.</h2>;
const Contact = () => <h2>Contact Us: email@studentmgmt.com</h2>;

const Login = () => {
  return (
    <div>
      <h2>Login</h2>
      <input type="text" placeholder="Username" /><br/><br/>
      <input type="password" placeholder="Password" /><br/><br/>
      <button>Login</button>
    </div>
  );
};

const Registration = () => {
  return (
    <div>
      <h2>Registration</h2>
      <input type="text" placeholder="Full Name" /><br/><br/>
      <input type="email" placeholder="Email" /><br/><br/>
      <button>Register</button>
    </div>
  );
};

function App() {
  const navStyle = { margin: '0 10px', textDecoration: 'none', color: 'blue' };

  return (
    <Router>
      <div style={{fontFamily: 'Arial', padding: '20px', textAlign: 'center'}}>
        <nav style={{padding: '20px', background: '#f8f9fa', marginBottom: '30px'}}>
          <Link to="/" style={navStyle}>Home</Link> | 
          <Link to="/about" style={navStyle}>About</Link> | 
          <Link to="/contact" style={navStyle}>Contact</Link> | 
          <Link to="/login" style={navStyle}>Login</Link> | 
          <Link to="/register" style={navStyle}>Registration</Link>
        </nav>

        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/about" element={<About />} />
          <Route path="/contact" element={<Contact />} />
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Registration />} />
        </Routes>
      </div>
    </Router>
  );
}
export default App;
"""
create_react_app("b:/codes/wadlab/q15-react-student-mgmt", "q15-react-student", q15_deps, q15_app)
