function handleSubmit(event) {
    event.preventDefault();

    const password = document.getElementById("password").value;
    const confirmPassword = document.getElementById("confirm_password").value;
    const errorMessage = document.getElementById("error-message");
    const successMessage = document.getElementById("success-message");

    errorMessage.textContent = "";
    successMessage.style.display = "none";

    if (password !== confirmPassword) {
        errorMessage.textContent = "Passwords do not match!";
        return false;
    }

    setTimeout(() => {
        successMessage.style.display = "block";
        successMessage.textContent = "Registration Successful!";

        setTimeout(() => {
            document.getElementById("registrationForm").reset();
            successMessage.style.display = "none";
        }, 2000);
    }, 1000);

    return true;
}

document.getElementById("registrationForm").addEventListener("submit", handleSubmit);

document.getElementById("registrationForm").addEventListener("reset", function() {
    document.getElementById("success-message").style.display = "none";
    document.getElementById("error-message").textContent = "";
});
