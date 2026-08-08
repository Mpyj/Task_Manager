// frontend/assets/js/api.js

const API_BASE = 'https://task-manager-0maw.onrender.com';

// ============ توابع کمکی ============
function getToken() {
    return localStorage.getItem('token');
}

function setToken(token) {
    localStorage.setItem('token', token);
}

function removeToken() {
    localStorage.removeItem('token');
}

function isLoggedIn() {
    return !!getToken();
}

async function apiRequest(method, endpoint, body = null, requireAuth = true) {
    const headers = {
        'Content-Type': 'application/json',
    };

    if (requireAuth) {
        const token = getToken();
        if (token) {
            headers['Authorization'] = `Bearer ${token}`;
        }
    }

    const config = {
        method: method,
        headers: headers,
    };

    if (body) {
        config.body = JSON.stringify(body);
    }

    const response = await fetch(`${API_BASE}${endpoint}`, config);

    if (response.status === 401) {
        removeToken();
        window.location.href = 'login.html';
        return;
    }

    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || 'خطایی رخ داده است');
    }

    if (response.status === 204) {
        return null;
    }

    return await response.json();
}

// ============ Auth API ============
async function registerUser(userData) {
    return await apiRequest('POST', '/auth/register', userData, false);
}

async function loginUser(username, password) {
    const formData = new URLSearchParams();
    formData.append('username', username);
    formData.append('password', password);

    const response = await fetch(`${API_BASE}/auth/login`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/x-www-form-urlencoded',
        },
        body: formData,
    });

    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || 'خطا در ورود');
    }

    const data = await response.json();
    setToken(data.access_token);
    return data;
}

async function getCurrentUser() {
    return await apiRequest('GET', '/auth/me');
}

async function updateProfile(updateData) {
    return await apiRequest('PUT', '/auth/update-profile', updateData);
}

async function changePassword(currentPassword, newPassword) {
    return await apiRequest('PUT', '/auth/change-password', {
        current_password: currentPassword,
        new_password: newPassword
    });
}

// ============ Tasks API ============
async function getTasks(filters = {}) {
    const params = new URLSearchParams();
    if (filters.status) params.append('status_filter', filters.status);
    if (filters.priority) params.append('priority_filter', filters.priority);
    if (filters.date) params.append('date_filter', filters.date);

    const queryString = params.toString() ? '?' + params.toString() : '';
    return await apiRequest('GET', `/tasks/${queryString}`);
}

async function createTask(taskData) {
    const params = new URLSearchParams();
    params.append('title', taskData.title);
    if (taskData.description) params.append('description', taskData.description);
    if (taskData.priority) params.append('priority', taskData.priority);
    if (taskData.due_date) params.append('due_date', taskData.due_date);
    if (taskData.xp_reward) params.append('xp_reward', taskData.xp_reward);
    if (taskData.is_repeatable !== undefined) params.append('is_repeatable', taskData.is_repeatable);

    const response = await fetch(`${API_BASE}/tasks/?${params.toString()}`, {
        method: 'POST',
        headers: {
            'Authorization': `Bearer ${getToken()}`,
        },
    });

    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || 'خطا در ساخت تسک');
    }

    return await response.json();
}

async function completeTask(taskId) {
    return await apiRequest('PUT', `/tasks/${taskId}/done`);
}

async function updateTask(taskId, taskData) {
    const params = new URLSearchParams();
    if (taskData.title) params.append('title', taskData.title);
    if (taskData.description !== undefined) params.append('description', taskData.description);
    if (taskData.priority) params.append('priority', taskData.priority);
    if (taskData.due_date) params.append('due_date', taskData.due_date);
    if (taskData.is_repeatable !== undefined) params.append('is_repeatable', taskData.is_repeatable);

    const response = await fetch(`${API_BASE}/tasks/${taskId}?${params.toString()}`, {
        method: 'PUT',
        headers: {
            'Authorization': `Bearer ${getToken()}`,
        },
    });

    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || 'خطا در ویرایش تسک');
    }

    return await response.json();
}

async function deleteTask(taskId) {
    return await apiRequest('DELETE', `/tasks/${taskId}`);
}

// ============ Profile API ============
async function getUserStats() {
    return await apiRequest('GET', '/profile/stats');
}

async function getAchievements() {
    return await apiRequest('GET', '/profile/achievements');
}

async function getTaskHistory(month = null, year = null) {
    const params = new URLSearchParams();
    if (month) params.append('month', month);
    if (year) params.append('year', year);

    const queryString = params.toString() ? '?' + params.toString() : '';
    return await apiRequest('GET', `/profile/history${queryString}`);
}

// ============ Logout ============
function logout() {
    removeToken();
    // برو به صفحه اصلی (index.html در پوشه frontend)
    window.location.href = '../index.html';
}