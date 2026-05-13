import os

# Q5 
path5 = "b:/codes/wadlab/q05-arrow-functions"
html5 = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Arrow Functions Demo</title>
    <style>
        body { font-family: Arial; padding: 30px; line-height: 1.6; }
        .box { padding: 15px; border: 1px solid #ccc; margin-bottom: 20px; border-radius: 5px; }
        button { padding: 10px; background-color: #007bff; color: white; border: none; cursor: pointer; border-radius: 4px; }
        button:hover { background-color: #0056b3; }
        pre { background-color: #f4f4f4; padding: 10px; border-radius: 4px; }
    </style>
</head>
<body>
    <h2>Demonstration of JavaScript Arrow Functions</h2>
    
    <div class="box">
        <h3>1. Simple Arrow Function</h3>
        <p>Function that adds two numbers: <code>const add = (a, b) => a + b;</code></p>
        <button onclick="demoSimple()">Test add(5, 10)</button>
        <div id="res-simple"></div>
    </div>

    <div class="box">
        <h3>2. Array map() with Arrow Function</h3>
        <p>Doubling an array <code>[1, 2, 3, 4]</code> using <code>array.map(x => x * 2)</code>.</p>
        <button onclick="demoMap()">Map Array</button>
        <div id="res-map"></div>
    </div>

    <div class="box">
        <h3>3. Callback with Arrow Function</h3>
        <p>Using <code>setTimeout(() => { ... }, 1000)</code> as a callback.</p>
        <button onclick="demoCallback()">Start 1-second timeout</button>
        <div id="res-callback"></div>
    </div>

    <script src="js/script.js"></script>
</body>
</html>"""

js5 = """// 1. Simple Function
const add = (a, b) => a + b;

const demoSimple = () => {
    const result = add(5, 10);
    document.getElementById("res-simple").innerHTML = "<strong>Result:</strong> " + result;
};

// 2. Array map()
const demoMap = () => {
    const numbers = [1, 2, 3, 4];
    const doubled = numbers.map(num => num * 2);
    document.getElementById("res-map").innerHTML = `<strong>Original:</strong> [${numbers}] <br> <strong>Doubled:</strong> [${doubled}]`;
};

// 3. Callback Example
const demoCallback = () => {
    const resDiv = document.getElementById("res-callback");
    resDiv.innerHTML = "<strong>Waiting...</strong>";
    
    setTimeout(() => {
        resDiv.innerHTML = "<strong>Callback executed after 1 second!</strong>";
    }, 1000);
};
"""
with open(f"{path5}/index.html", "w", encoding="utf-8") as f: f.write(html5)
if not os.path.exists(f"{path5}/js"): os.makedirs(f"{path5}/js")
with open(f"{path5}/js/script.js", "w", encoding="utf-8") as f: f.write(js5)

# Q6
path6 = "b:/codes/wadlab/q06-weather-async-await"
html6 = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Weather API - Async/Await</title>
    <style>
        body { font-family: Arial, sans-serif; text-align: center; margin-top: 50px; background-color: #f7f9fc; }
        .card { background: white; padding: 30px; margin: auto; max-width: 400px; border-radius: 8px; box-shadow: 0 4px 10px rgba(0,0,0,0.1); }
        input { padding: 10px; width: 80%; margin-bottom: 20px; border: 1px solid #ccc; border-radius: 4px; }
        button { padding: 10px 20px; background-color: #4CAF50; color: white; border: none; cursor: pointer; border-radius: 4px; }
        #weather-info { margin-top: 20px; display: none; text-align: left; background: #e8f5e9; padding: 15px; border-radius: 5px; }
        .error { color: red; margin-top: 20px; display: none; }
    </style>
</head>
<body>
    <div class="card">
        <h2>Async/Await Weather App</h2>
        <input type="text" id="city" placeholder="Enter City Name">
        <br>
        <button onclick="getWeather()">Fetch Data</button>

        <div id="weather-info"></div>
        <div id="error-msg" class="error"></div>
    </div>
    <script src="js/script.js"></script>
</body>
</html>"""

js6 = """const API_KEY = "bd5e378503939ddaee76f12ad7a97608"; // Example Free API Key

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
"""
with open(f"{path6}/index.html", "w", encoding="utf-8") as f: f.write(html6)
if not os.path.exists(f"{path6}/js"): os.makedirs(f"{path6}/js")
with open(f"{path6}/js/script.js", "w", encoding="utf-8") as f: f.write(js6)

# Q7
path7 = "b:/codes/wadlab/q07-promises-simulation"
html7 = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Promise Simulation</title>
    <style>
        body { font-family: Arial; text-align: center; padding: 50px; }
        .output-box { border: 2px dashed #007bff; padding: 20px; width: 300px; margin: 20px auto; min-height: 50px; display: flex; align-items: center; justify-content: center; font-weight: bold; }
        button { padding: 10px 20px; background-color: #007bff; color: white; border: none; cursor: pointer; border-radius: 4px; font-size: 16px; margin: 5px; }
        .success { color: green; }
        .error { color: red; }
        .loading { color: orange; font-style: italic; }
    </style>
</head>
<body>
    <h2>Simulating Data Fetch using Promises</h2>
    <p>This creates a custom Promise that resolves or rejects after 2 seconds.</p>

    <button onclick="simulate(true)">Run Success Simulation</button>
    <button onclick="simulate(false)">Run Failure Simulation</button>

    <div id="output" class="output-box">Output will appear here</div>

    <script src="js/script.js"></script>
</body>
</html>"""

js7 = """const fetchData = (shouldSucceed) => {
    return new Promise((resolve, reject) => {
        setTimeout(() => {
            if (shouldSucceed) {
                resolve("Data fetched successfully from server!");
            } else {
                reject("Error: Failed to connect to server.");
            }
        }, 2000); // 2 second simulation
    });
};

const simulate = (shouldSucceed) => {
    const outputDiv = document.getElementById("output");
    outputDiv.className = "output-box loading";
    outputDiv.innerText = "Fetching data... (Please wait 2 seconds)";

    fetchData(shouldSucceed)
        .then((message) => {
            outputDiv.className = "output-box success";
            outputDiv.innerText = message;
        })
        .catch((error) => {
            outputDiv.className = "output-box error";
            outputDiv.innerText = error;
        });
};
"""
with open(f"{path7}/index.html", "w", encoding="utf-8") as f: f.write(html7)
if not os.path.exists(f"{path7}/js"): os.makedirs(f"{path7}/js")
with open(f"{path7}/js/script.js", "w", encoding="utf-8") as f: f.write(js7)
