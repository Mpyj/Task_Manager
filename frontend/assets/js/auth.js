// frontend/assets/js/auth.js

// ============ Register Form ============
document.addEventListener('DOMContentLoaded', function() {
    const registerForm = document.getElementById('registerForm');
    if (registerForm) {
        registerForm.addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const username = document.getElementById('username')?.value;
            const email = document.getElementById('email')?.value;
            const password = document.getElementById('password')?.value;
            const confirmPassword = document.getElementById('confirmPassword')?.value;
            const fullName = document.getElementById('fullName')?.value;
            
            if (password !== confirmPassword) {
                showError('Passwords do not match');
                return;
            }
            
            if (password.length < 8) {
                showError('Password must be at least 8 characters');
                return;
            }
            
            try {
                const submitBtn = document.getElementById('submitBtn');
                if (submitBtn) submitBtn.classList.add('loading');
                
                const result = await registerUser({
                    username: username,
                    email: email,
                    password: password,
                    full_name: fullName || null
                });
                
                showSuccess('Registration successful! Redirecting to login...');
                
                setTimeout(() => {
                    window.location.href = 'login.html';
                }, 1500);
                
            } catch (error) {
                showError(error.message || 'Registration failed');
            } finally {
                const submitBtn = document.getElementById('submitBtn');
                if (submitBtn) submitBtn.classList.remove('loading');
            }
        });
    }
    
    // ============ Login Form ============
    const loginForm = document.getElementById('loginForm');
    if (loginForm) {
        loginForm.addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const username = document.getElementById('username')?.value;
            const password = document.getElementById('password')?.value;
            
            if (!username || !password) {
                showError('Please enter username and password');
                return;
            }
            
            try {
                const submitBtn = document.getElementById('submitBtn');
                if (submitBtn) submitBtn.classList.add('loading');
                
                const result = await loginUser(username, password);
                
                window.location.href = 'dashboard.html';
                
            } catch (error) {
                showError(error.message || 'Login failed');
            } finally {
                const submitBtn = document.getElementById('submitBtn');
                if (submitBtn) submitBtn.classList.remove('loading');
            }
        });
    }
});

// ============ Helper Functions ============
function showError(message) {
    const globalError = document.getElementById('globalError');
    const globalErrorText = document.getElementById('globalErrorText');
    const globalSuccess = document.getElementById('globalSuccess');
    
    if (globalSuccess) globalSuccess.classList.remove('show');
    
    if (globalError && globalErrorText) {
        globalErrorText.textContent = message;
        globalError.classList.add('show');
    } else {
        alert(message);
    }
}

function showSuccess(message) {
    const globalError = document.getElementById('globalError');
    const globalSuccess = document.getElementById('globalSuccess');
    
    if (globalError) globalError.classList.remove('show');
    
    if (globalSuccess) {
        const span = globalSuccess.querySelector('span');
        if (span) span.textContent = message;
        globalSuccess.classList.add('show');
    }
}