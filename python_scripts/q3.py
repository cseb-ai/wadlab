import os

path = "b:/codes/wadlab/shopping-cart-validation"

html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Form Validation</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #fce4ec;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }
        .form-container {
            background-color: white;
            padding: 30px;
            border-radius: 8px;
            box-shadow: 0 4px 10px rgba(0,0,0,0.1);
            width: 100%;
            max-width: 400px;
        }
        h2 { text-align: center; color: #333; }
        .input-group { margin-bottom: 15px; }
        .input-group label { display: block; margin-bottom: 5px; color: #666; }
        .input-group input { 
            width: 100%; 
            padding: 10px; 
            border: 1px solid #ccc; 
            border-radius: 4px; 
            box-sizing: border-box;
        }
        .error { color: #d32f2f; font-size: 0.85em; margin-top: 5px; display: none; }
        .btn {
            width: 100%;
            padding: 10px;
            background-color: #d81b60;
            color: white;
            border: none;
            border-radius: 4px;
            font-size: 16px;
            cursor: pointer;
        }
        .btn:hover { background-color: #c2185b; }
    </style>
</head>
<body>
    <div class="form-container">
        <h2>Register</h2>
        <form id="registrationForm" onsubmit="return validateForm()">
            <div class="input-group">
                <label for="name">Name</label>
                <input type="text" id="name" placeholder="Enter your name">
                <div class="error" id="nameError"></div>
            </div>
            
            <div class="input-group">
                <label for="email">Email</label>
                <input type="text" id="email" placeholder="Enter your email">
                <div class="error" id="emailError"></div>
            </div>
            
            <div class="input-group">
                <label for="password">Password</label>
                <input type="password" id="password" placeholder="Enter your password">
                <div class="error" id="passError"></div>
            </div>
            
            <button type="submit" class="btn">Submit</button>
        </form>
    </div>

    <script src="js/script.js"></script>
</body>
</html>"""

js = """function validateForm() {
    let isValid = true;
    
    // Get fields
    let name = document.getElementById('name').value.trim();
    let email = document.getElementById('email').value.trim();
    let password = document.getElementById('password').value.trim();
    
    // Get error containers
    let nameError = document.getElementById('nameError');
    let emailError = document.getElementById('emailError');
    let passError = document.getElementById('passError');
    
    // Reset errors
    nameError.style.display = "none";
    emailError.style.display = "none";
    passError.style.display = "none";

    // Validate Name (not empty)
    if (name === "") {
        nameError.innerText = "Name cannot be empty.";
        nameError.style.display = "block";
        isValid = false;
    }

    // Validate Email (not empty and proper format)
    let emailRegex = /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/;
    if (email === "") {
        emailError.innerText = "Email cannot be empty.";
        emailError.style.display = "block";
        isValid = false;
    } else if (!emailRegex.test(email)) {
        emailError.innerText = "Please enter a valid email address.";
        emailError.style.display = "block";
        isValid = false;
    }

    // Validate Password (not empty and at least 6 characters)
    if (password === "") {
        passError.innerText = "Password cannot be empty.";
        passError.style.display = "block";
        isValid = false;
    } else if (password.length < 6) {
        passError.innerText = "Password must be at least 6 characters long.";
        passError.style.display = "block";
        isValid = false;
    }

    if (isValid) {
        alert("Form submitted successfully!");
        return false; // prevent page refresh for demo purposes
    }

    return false; // prevent submission if validation failed
}
"""

with open(f"{path}/index.html", "w", encoding="utf-8") as f: f.write(html)
if not os.path.exists(f"{path}/js"): os.makedirs(f"{path}/js")
with open(f"{path}/js/script.js", "w", encoding="utf-8") as f: f.write(js)
