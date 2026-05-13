import os

path = "b:/codes/wadlab/shopping-cart-bootstrap"

html_login = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Login - Bootstrap Shopping Cart</title>
    <!-- Bootstrap CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light d-flex align-items-center vh-100">
    <div class="container">
        <div class="row justify-content-center">
            <div class="col-md-4">
                <div class="card shadow-sm">
                    <div class="card-body text-center">
                        <h3 class="mb-4">Login</h3>
                        <input type="text" id="loginUser" class="form-control mb-3" placeholder="Username" required>
                        <input type="password" id="loginPass" class="form-control mb-3" placeholder="Password" required>
                        <button onclick="login()" class="btn btn-primary w-100 mb-3">Login</button>
                        <p>New user? <a href="register.html">Register here</a></p>
                    </div>
                </div>
            </div>
        </div>
    </div>
    <script src="js/script.js"></script>
</body>
</html>"""

html_register = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Register - Bootstrap Shopping Cart</title>
    <!-- Bootstrap CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light d-flex align-items-center vh-100">
    <div class="container">
        <div class="row justify-content-center">
            <div class="col-md-4">
                <div class="card shadow-sm">
                    <div class="card-body text-center">
                        <h3 class="mb-4">Register</h3>
                        <input type="text" id="regUser" class="form-control mb-3" placeholder="Choose Username" required>
                        <input type="password" id="regPass" class="form-control mb-3" placeholder="Choose Password" required>
                        <button onclick="register()" class="btn btn-success w-100 mb-3">Register</button>
                        <p>Already have an account? <a href="index.html">Login</a></p>
                    </div>
                </div>
            </div>
        </div>
    </div>
    <script src="js/script.js"></script>
</body>
</html>"""

html_catalog = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Catalog - Bootstrap Shopping Cart</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light">
    <!-- Navbar -->
    <nav class="navbar navbar-dark bg-dark mb-4">
        <div class="container">
            <span class="navbar-brand mb-0 h1">Product Catalog</span>
            <a href="cart.html" class="btn btn-outline-light">Go to Cart</a>
        </div>
    </nav>
    
    <div class="container">
        <div class="row">
            <div class="col-md-3 col-sm-6 mb-4">
                <div class="card shadow-sm h-100 text-center">
                    <div class="card-body">
                        <h5 class="card-title">Laptop</h5>
                        <p class="card-text text-muted">₹50000</p>
                        <button onclick="addToCart('Laptop', 50000)" class="btn btn-primary">Add to Cart</button>
                    </div>
                </div>
            </div>
            <div class="col-md-3 col-sm-6 mb-4">
                <div class="card shadow-sm h-100 text-center">
                    <div class="card-body">
                        <h5 class="card-title">Smartphone</h5>
                        <p class="card-text text-muted">₹20000</p>
                        <button onclick="addToCart('Smartphone', 20000)" class="btn btn-primary">Add to Cart</button>
                    </div>
                </div>
            </div>
            <div class="col-md-3 col-sm-6 mb-4">
                <div class="card shadow-sm h-100 text-center">
                    <div class="card-body">
                        <h5 class="card-title">Headphones</h5>
                        <p class="card-text text-muted">₹2500</p>
                        <button onclick="addToCart('Headphones', 2500)" class="btn btn-primary">Add to Cart</button>
                    </div>
                </div>
            </div>
            <div class="col-md-3 col-sm-6 mb-4">
                <div class="card shadow-sm h-100 text-center">
                    <div class="card-body">
                        <h5 class="card-title">Smartwatch</h5>
                        <p class="card-text text-muted">₹5000</p>
                        <button onclick="addToCart('Smartwatch', 5000)" class="btn btn-primary">Add to Cart</button>
                    </div>
                </div>
            </div>
        </div>
    </div>
    <script src="js/script.js"></script>
</body>
</html>"""

html_cart = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cart - Bootstrap Shopping Cart</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light" onload="displayCart()">
    <!-- Navbar -->
    <nav class="navbar navbar-dark bg-dark mb-4">
        <div class="container">
            <span class="navbar-brand mb-0 h1">Your Cart</span>
            <a href="catalog.html" class="btn btn-outline-light">Back to Catalog</a>
        </div>
    </nav>

    <div class="container">
        <div class="row justify-content-center">
            <div class="col-md-8">
                <div class="card shadow-sm p-4">
                    <div id="cartItems" class="mb-4"></div>
                    <hr>
                    <h3 id="total" class="text-end text-success">Total: ₹0</h3>
                </div>
            </div>
        </div>
    </div>
    <script src="js/script.js"></script>
</body>
</html>"""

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
        cartItemsDiv.innerHTML = "<p class='text-center text-muted'>Your cart is empty.</p>";
        totalDiv.innerText = "Total: ₹0";
        return;
    }

    let output = "<table class='table table-bordered'><thead><tr><th>Product Name</th><th>Price</th></tr></thead><tbody>";
    let total = 0;

    cart.forEach((item) => {
        output += `<tr><td>${item.name}</td><td>₹${item.price}</td></tr>`;
        total += item.price;
    });
    
    output += "</tbody></table>";

    cartItemsDiv.innerHTML = output;
    totalDiv.innerText = "Total: ₹" + total;
}
"""

with open(f"{path}/index.html", "w", encoding="utf-8") as f: f.write(html_login)
with open(f"{path}/register.html", "w", encoding="utf-8") as f: f.write(html_register)
with open(f"{path}/catalog.html", "w", encoding="utf-8") as f: f.write(html_catalog)
with open(f"{path}/cart.html", "w", encoding="utf-8") as f: f.write(html_cart)
if not os.path.exists(f"{path}/js"): os.makedirs(f"{path}/js")
with open(f"{path}/js/script.js", "w", encoding="utf-8") as f: f.write(js)
