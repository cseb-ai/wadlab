import os

path = "b:/codes/wadlab/shopping-cart-app"

html_login = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Login - Shopping Cart</title>
    <link rel="stylesheet" href="css/style.css">
</head>
<body class="flex-center">
    <div class="card">
        <h2>Login</h2>
        <input type="text" id="loginUser" placeholder="Username" required>
        <input type="password" id="loginPass" placeholder="Password" required>
        <button onclick="login()" class="btn">Login</button>
        <p>New user? <a href="register.html">Register here</a></p>
    </div>
    <script src="js/script.js"></script>
</body>
</html>"""

html_register = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Register - Shopping Cart</title>
    <link rel="stylesheet" href="css/style.css">
</head>
<body class="flex-center">
    <div class="card">
        <h2>Register</h2>
        <input type="text" id="regUser" placeholder="Choose Username" required>
        <input type="password" id="regPass" placeholder="Choose Password" required>
        <button onclick="register()" class="btn">Register</button>
        <p>Already have an account? <a href="index.html">Login</a></p>
    </div>
    <script src="js/script.js"></script>
</body>
</html>"""

html_catalog = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Catalog - Shopping Cart</title>
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
    <header class="flex-header">
        <h1>Product Catalog</h1>
        <a href="cart.html" class="btn">Go to Cart</a>
    </header>
    <main class="grid-container">
        <div class="product-card">
            <h3>Laptop</h3>
            <p>₹50,000</p>
            <button onclick="addToCart('Laptop', 50000)" class="btn">Add to Cart</button>
        </div>
        <div class="product-card">
            <h3>Smartphone</h3>
            <p>₹20,000</p>
            <button onclick="addToCart('Smartphone', 20000)" class="btn">Add to Cart</button>
        </div>
        <div class="product-card">
            <h3>Headphones</h3>
            <p>₹2,500</p>
            <button onclick="addToCart('Headphones', 2500)" class="btn">Add to Cart</button>
        </div>
        <div class="product-card">
            <h3>Smartwatch</h3>
            <p>₹5,000</p>
            <button onclick="addToCart('Smartwatch', 5000)" class="btn">Add to Cart</button>
        </div>
    </main>
    <script src="js/script.js"></script>
</body>
</html>"""

html_cart = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cart - Shopping Cart</title>
    <link rel="stylesheet" href="css/style.css">
</head>
<body onload="displayCart()">
    <header class="flex-header">
        <h1>Your Shopping Cart</h1>
        <a href="catalog.html" class="btn">Back to Catalog</a>
    </header>
    <main class="flex-center col">
        <div class="card cart-card">
            <div id="cartItems"></div>
            <hr>
            <h3 id="total">Total: ₹0</h3>
        </div>
    </main>
    <script src="js/script.js"></script>
</body>
</html>"""

css = """/* Universal Box Sizing */
* { box-sizing: border-box; margin: 0; padding: 0; }

body {
    font-family: Arial, sans-serif;
    background-color: #f4f6f9;
    color: #333;
}

/* Flexbox utilities (Required by Lab) */
.flex-center {
    display: flex;
    justify-content: center;
    align-items: center;
    height: 100vh;
}
.col { flex-direction: column; }

.flex-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background-color: #34495e;
    color: white;
    padding: 20px;
}

/* Card Styling */
.card {
    background: white;
    padding: 30px;
    border-radius: 8px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.1);
    width: 100%;
    max-width: 400px;
    text-align: center;
}

.cart-card { max-width: 600px; text-align: left; }

/* Grid Layout for Catalog (Required by Lab) */
.grid-container {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 20px;
    padding: 20px;
}

.product-card {
    background: white;
    padding: 20px;
    border-radius: 8px;
    box-shadow: 0 2px 5px rgba(0,0,0,0.1);
    text-align: center;
}

/* Inputs and Buttons */
input {
    width: 100%;
    padding: 10px;
    margin: 10px 0;
    border: 1px solid #ccc;
    border-radius: 4px;
}

.btn {
    background-color: #2980b9;
    color: white;
    border: none;
    padding: 10px 15px;
    cursor: pointer;
    border-radius: 4px;
    text-decoration: none;
    font-weight: bold;
}
.btn:hover { background-color: #3498db; }
"""

js = """function register() {
    let user = document.getElementById("regUser").value;
    let pass = document.getElementById("regPass").value;

    if(user === "" || pass === "") {
        alert("Please fill all fields");
        return;
    }

    localStorage.setItem("user", user);
    localStorage.setItem("pass", pass);

    alert("Registration Successful. Please Login.");
    window.location = "index.html";
}

function login() {
    let user = document.getElementById("loginUser").value;
    let pass = document.getElementById("loginPass").value;

    if (user === localStorage.getItem("user") && pass === localStorage.getItem("pass")) {
        alert("Login Successful");
        window.location = "catalog.html";
    } else {
        alert("Invalid Username or Password");
    }
}

function addToCart(name, price) {
    let cart = JSON.parse(localStorage.getItem("cart")) || [];
    cart.push({name: name, price: price});
    localStorage.setItem("cart", JSON.stringify(cart));
    alert(name + " added to cart!");
}

function displayCart() {
    let cart = JSON.parse(localStorage.getItem("cart")) || [];
    let cartItemsDiv = document.getElementById("cartItems");
    let totalDiv = document.getElementById("total");
    
    if (cart.length === 0) {
        cartItemsDiv.innerHTML = "<p>Your cart is empty.</p>";
        totalDiv.innerText = "Total: ₹0";
        return;
    }

    let output = "";
    let total = 0;

    cart.forEach((item, index) => {
        output += `<p><strong>${item.name}</strong> - ₹${item.price}</p>`;
        total += item.price;
    });

    cartItemsDiv.innerHTML = output;
    totalDiv.innerText = "Total: ₹" + total;
}
"""

with open(f"{path}/index.html", "w", encoding="utf-8") as f: f.write(html_login)
with open(f"{path}/register.html", "w", encoding="utf-8") as f: f.write(html_register)
with open(f"{path}/catalog.html", "w", encoding="utf-8") as f: f.write(html_catalog)
with open(f"{path}/cart.html", "w", encoding="utf-8") as f: f.write(html_cart)
with open(f"{path}/css/style.css", "w", encoding="utf-8") as f: f.write(css)
with open(f"{path}/js/script.js", "w", encoding="utf-8") as f: f.write(js)
