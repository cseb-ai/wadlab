const API_KEY = "bd5e378503939ddaee76f12ad7a97608"; // Example Free API Key

const getWeather = async () => {
    const city = document.getElementById("city").value.trim();
    const infoDiv = document.getElementById("weather-info");
    const errorDiv = document.getElementById("error-msg");
    
    infoDiv.style.display = "none";
    errorDiv.style.display = "none";

    if (!city) {
        errorDiv.innerText = "Please enter a valid city name.";
        errorDiv.style.display = "block";
        return;
    }

    try {
        const response = await fetch(`https://api.openweathermap.org/data/2.5/weather?q=${city}&appid=${API_KEY}&units=metric`);
        
        if (!response.ok) {
            throw new Error(`City not found (Status: ${response.status})`);
        }

        const data = await response.json();
        
        infoDiv.innerHTML = `
            <h3>Weather in ${data.name}</h3>
            <p><strong>Condition:</strong> ${data.weather[0].description}</p>
            <p><strong>Temperature:</strong> ${data.main.temp} °C</p>
            <p><strong>Humidity:</strong> ${data.main.humidity}%</p>
        `;
        infoDiv.style.display = "block";
        
    } catch (error) {
        errorDiv.innerText = error.message;
        errorDiv.style.display = "block";
    }
};
