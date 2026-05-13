function validateForm() {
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
    let emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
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
        // Populate welcome card with user details
        document.getElementById('welcomeName').innerText = name;
        document.getElementById('welcomeEmail').innerText = email;

        // Hide form, show welcome card
        document.getElementById('registrationForm').style.display = 'none';
        document.getElementById('welcomeCard').style.display = 'block';
    }

    return false; // prevent page from reloading
}

function goBack() {
    // Reset and show form again
    document.getElementById('registrationForm').reset();
    document.getElementById('registrationForm').style.display = 'block';
    document.getElementById('welcomeCard').style.display = 'none';

    // Clear any lingering error messages
    document.getElementById('nameError').style.display = 'none';
    document.getElementById('emailError').style.display = 'none';
    document.getElementById('passError').style.display = 'none';
}
