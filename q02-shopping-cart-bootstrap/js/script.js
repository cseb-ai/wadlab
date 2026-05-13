function register() {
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
