// frontend/assets/js/dashboard.js

document.addEventListener('DOMContentLoaded', async function() {
    // چک کردن لاگین بودن
    if (!isLoggedIn()) {
        window.location.href = 'login.html';
        return;
    }

    await loadDashboard();
});

async function loadDashboard() {
    try {
        // گرفتن اطلاعات کاربر
        const user = await getCurrentUser();
        updateUserInfo(user);

        // گرفتن آمار
        const stats = await getUserStats();
        updateStats(stats);

        // گرفتن تسک‌های امروز
        const tasks = await getTasks({ date: 'today' });
        updateTaskList(tasks);

        // گرفتن دستاوردها
        const achievements = await getAchievements();
        updateAchievements(achievements);

    } catch (error) {
        console.error('خطا در بارگذاری داشبورد:', error);
    }
}

function updateUserInfo(user) {
    // آپدیت نام کاربر
    const nameEl = document.getElementById('userName');
    if (nameEl) nameEl.textContent = user.full_name || user.username;

    // آپدیت لول
    const levelEl = document.getElementById('userLevel');
    if (levelEl) levelEl.textContent = `Level ${user.level}`;

    // آپدیت XP
    const xpEl = document.getElementById('userXp');
    if (xpEl) xpEl.textContent = `${user.xp} XP`;

    // آپدیت آواتار
    const avatarEl = document.getElementById('userAvatar');
    if (avatarEl) avatarEl.textContent = (user.full_name || user.username).charAt(0).toUpperCase();
}

function updateStats(stats) {
    document.getElementById('tasksDone')?.textContent = stats.tasks_done || 0;
    document.getElementById('streakDays')?.textContent = stats.streak_days || 0;
    document.getElementById('totalXp')?.textContent = stats.xp || 0;
    document.getElementById('coins')?.textContent = stats.coins || 0;
}

function updateTaskList(tasks) {
    const container = document.getElementById('todayTasks');
    if (!container) return;

    if (tasks.length === 0) {
        container.innerHTML = '<p class="text-muted text-center">No tasks for today 🎉</p>';
        return;
    }

    container.innerHTML = tasks.map(task => `
        <div class="task-item ${task.status === 'done' ? 'done' : ''}" data-id="${task.id}">
            <button class="task-check ${task.status === 'done' ? 'checked' : ''}" onclick="toggleTask(${task.id})">
                ${task.status === 'done' ? '✓' : ''}
            </button>
            <div class="task-info">
                <div class="task-name">${task.title}</div>
                <div class="task-meta">${task.priority} • +${task.xp_reward} XP</div>
            </div>
        </div>
    `).join('');
}

function updateAchievements(achievements) {
    const container = document.getElementById('latestAchievement');
    if (!container) return;

    const unlocked = achievements.filter(a => a.unlocked);
    if (unlocked.length === 0) {
        container.innerHTML = '<p class="text-muted">No achievements yet. Keep going! 🚀</p>';
        return;
    }

    // آخرین دستاورد
    const latest = unlocked[unlocked.length - 1];
    container.innerHTML = `
        <div class="achievement-badge">
            <span>🏆</span>
            <div>
                <strong>${latest.name}</strong>
                <p class="text-muted">${latest.description}</p>
            </div>
        </div>
    `;
}

async function toggleTask(taskId) {
    try {
        const result = await completeTask(taskId);
        alert(`✅ Task completed! +${result.xp_gained} XP`);
        if (result.leveled_up) {
            alert(`🎉 Level Up! You are now Level ${result.level}!`);
        }
        await loadDashboard(); // رفرش
    } catch (error) {
        alert(error.message);
    }
}