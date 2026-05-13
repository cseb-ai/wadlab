// Since this is a lab task, we use a placeholder API key.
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
