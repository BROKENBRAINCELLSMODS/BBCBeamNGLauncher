document.getElementById('login-form').addEventListener('submit', async (event) => {
    event.preventDefault();

    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;
    const errorMessage = document.getElementById('error-message');

    errorMessage.textContent = ''; // Clear previous errors

    try {
        const response = await fetch('/api/login', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ username, password }),
        });

        const data = await response.json();

        if (response.ok && data.success) {
            window.location.href = '/launcher';
        } else {
            errorMessage.textContent = data.error || 'Login failed. Please check your credentials.';
        }
    } catch (error) {
        console.error('Error during login:', error);
        errorMessage.textContent = 'An unexpected error occurred. Please try again later.';
    }
});