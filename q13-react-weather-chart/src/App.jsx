import React, { useState } from 'react';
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
