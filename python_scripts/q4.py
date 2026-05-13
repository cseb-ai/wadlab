import os

path = "b:/codes/wadlab/weather-app"

html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Weather App with Graph</title>
    <!-- Chart.js CDN for Graph -->
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
    <div class="container">
        <h2>Real-Time Weather Data</h2>
        <div class="input-group">
            <input type="text" id="cityInput" placeholder="Enter city name (e.g. London)">
            <button onclick="fetchWeather()">Get Weather</button>
        </div>
        
        <div id="weatherDetails" class="details" style="display:none;">
            <h3>Weather in <span id="cityName"></span></h3>
            <p><strong>Condition:</strong> <span id="condition"></span></p>
            <p><strong>Temperature:</strong> <span id="temp"></span> °C</p>
            <p><strong>Humidity:</strong> <span id="humidity"></span> %</p>
        </div>

        <div class="chart-container">
            <canvas id="weatherChart"></canvas>
        </div>
    </div>

    <script src="js/script.js"></script>
</body>
</html>"""

css = """body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    background-color: #e0f7fa;
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 100vh;
    margin: 0;
}

.container {
    background-color: white;
    padding: 30px;
    border-radius: 10px;
    box-shadow: 0 5px 15px rgba(0,0,0,0.2);
    width: 100%;
    max-width: 500px;
    text-align: center;
}

h2 { color: #00838f; margin-top: 0; }

.input-group {
    display: flex;
    gap: 10px;
    margin-bottom: 20px;
}

.input-group input {
    flex: 1;
    padding: 12px;
    border: 1px solid #ccc;
    border-radius: 5px;
    font-size: 16px;
}

.input-group button {
    padding: 12px 20px;
    background-color: #00bcd4;
    color: white;
    border: none;
    border-radius: 5px;
    cursor: pointer;
    font-size: 16px;
    font-weight: bold;
}

.input-group button:hover {
    background-color: #0097a7;
}

.details {
    background-color: #f1f8e9;
    padding: 15px;
    border-radius: 5px;
    margin-bottom: 20px;
    text-align: left;
}

.chart-container {
    width: 100%;
    max-width: 400px;
    margin: auto;
}
"""

js = """// Since this is a lab task, we use a placeholder API key.
// In reality, students should replace this with their actual OpenWeatherMap API key.
const API_KEY = "bd5e378503939ddaee76f12ad7a97608"; // Example Free API Key (often used in tutorials, ideally insert your own)
let weatherChart = null;

function fetchWeather() {
    const city = document.getElementById('cityInput').value.trim();
    if (!city) {
        alert("Please enter a city name.");
        return;
    }

    const url = `https://api.openweathermap.org/data/2.5/weather?q=${city}&appid=${API_KEY}&units=metric`;

    fetch(url)
        .then(response => {
            if (!response.ok) {
                throw new Error("City not found or API error.");
            }
            return response.json();
        })
        .then(data => {
            displayWeather(data);
        })
        .catch(error => {
            alert(error.message);
        });
}

function displayWeather(data) {
    const temp = data.main.temp;
    const humidity = data.main.humidity;
    const condition = data.weather[0].description;
    const cityName = data.name;

    // Show textual details
    document.getElementById('weatherDetails').style.display = "block";
    document.getElementById('cityName').innerText = cityName;
    document.getElementById('condition').innerText = condition.charAt(0).toUpperCase() + condition.slice(1);
    document.getElementById('temp').innerText = temp;
    document.getElementById('humidity').innerText = humidity;

    // Display Data on Graph using Chart.js
    const ctx = document.getElementById('weatherChart').getContext('2d');
    
    // Destroy existing chart if user searches another city
    if (weatherChart != null) {
        weatherChart.destroy();
    }

    weatherChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ['Temperature (°C)', 'Humidity (%)'],
            datasets: [{
                label: `Weather Data for ${cityName}`,
                data: [temp, humidity],
                backgroundColor: [
                    'rgba(255, 99, 132, 0.6)',  // Red for Temp
                    'rgba(54, 162, 235, 0.6)'   // Blue for Humidity
                ],
                borderColor: [
                    'rgba(255, 99, 132, 1)',
                    'rgba(54, 162, 235, 1)'
                ],
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });
}
"""

with open(f"{path}/index.html", "w", encoding="utf-8") as f: f.write(html)
if not os.path.exists(f"{path}/css"): os.makedirs(f"{path}/css")
with open(f"{path}/css/style.css", "w", encoding="utf-8") as f: f.write(css)
if not os.path.exists(f"{path}/js"): os.makedirs(f"{path}/js")
with open(f"{path}/js/script.js", "w", encoding="utf-8") as f: f.write(js)
