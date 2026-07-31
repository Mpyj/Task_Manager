// frontend/assets/js/auth.js

// ============ Register Form ============
document.addEventListener('DOMContentLoaded', function() {
    const registerForm = document.getElementById('registerForm');
    if (registerForm) {
        registerForm.addEventListener('submit', async function(e) {
            e.preventDefault();
            
            // چک کردن تیک Terms
            const agreeTerms = document.getElementById('agreeTerms');
            const termsError = document.getElementById('termsError');
            
            if (!agreeTerms || !agreeTerms.checked) {
                if (termsError) termsError.classList.add('show');
                return;
            }
            if (termsError) termsError.classList.remove('show');
            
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
        
        // مخفی کردن خطای Terms وقتی تیک زده میشه
        const agreeTermsCheckbox = document.getElementById('agreeTerms');
        const termsErrorMsg = document.getElementById('termsError');
        if (agreeTermsCheckbox && termsErrorMsg) {
            agreeTermsCheckbox.addEventListener('change', function() {
                if (this.checked) {
                    termsErrorMsg.classList.remove('show');
                }
            });
        }
    }
    
    // ============ Login Form ============
    const loginForm = document.getElementById('loginForm');
    if (loginForm) {
        loginForm.addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const username = document.getElementById('username')?.value;
            const password = document.getElementById('password')?.value;
            const rememberMe = document.getElementById('remember')?.checked;
            
            if (!username || !password) {
                showError('Please enter username and password');
                return;
            }
            
            try {
                const submitBtn = document.getElementById('submitBtn');
                if (submitBtn) submitBtn.classList.add('loading');
                
                const result = await loginUser(username, password);
                
                // اگه Remember Me تیک نخورده باشه، از sessionStorage استفاده کن
                // (ولی چون api.js از localStorage استفاده می‌کنه،
                //  می‌تونیم موقع logout چک کنیم و پاک کنیم)
                if (!rememberMe) {
                    // علامت‌گذاری که کاربر نمی‌خواد Remember بشه
                    sessionStorage.setItem('dontRemember', 'true');
                } else {
                    sessionStorage.removeItem('dontRemember');
                }
                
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