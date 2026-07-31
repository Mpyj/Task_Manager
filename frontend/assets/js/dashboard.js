// frontend/assets/js/dashboard.js

document.addEventListener('DOMContentLoaded', async function() {
    if (!isLoggedIn()) {
        window.location.href = 'login.html';
        return;
    }

    await loadDashboard();
});

async function loadDashboard() {
    try {
        const user = await getCurrentUser();
        updateUserInfo(user);

        const stats = await getUserStats();
        updateStats(stats);

        const tasks = await getTasks({ date: 'today' });
        updateTaskList(tasks);

        const achievements = await getAchievements();
        updateAchievements(achievements);

    } catch (error) {
        console.error('Error loading dashboard:', error);
    }
}

function updateUserInfo(user) {
    const nameEl = document.getElementById('userName');
    if (nameEl) nameEl.textContent = user.full_name || user.username;

    const levelEl = document.getElementById('userLevel');
    if (levelEl) levelEl.textContent = `Level ${user.level}`;

    const xpEl = document.getElementById('userXp');
    if (xpEl) xpEl.textContent = `${user.xp} XP`;

    const avatarEl = document.getElementById('userAvatar');
    if (avatarEl) avatarEl.textContent = (user.full_name || user.username).charAt(0).toUpperCase();
}

function updateStats(stats) {
    const tasksDone = document.getElementById('tasksDone');
    const streakDays = document.getElementById('streakDays');
    const totalXp = document.getElementById('totalXp');
    const coins = document.getElementById('coins');

    if (tasksDone) tasksDone.textContent = stats.tasks_done || 0;
    if (streakDays) streakDays.textContent = stats.streak_days || 0;
    if (totalXp) totalXp.textContent = stats.xp || 0;
    if (coins) coins.textContent = stats.coins || 0;
}

function updateTaskList(tasks) {
    const container = document.getElementById('todayTasks');
    if (!container) return;

    if (!tasks || tasks.length === 0) {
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
                <div class="task-meta">${task.priority} • +${task.xp_reward || 10} XP</div>
            </div>
        </div>
    `).join('');
}

function updateAchievements(achievements) {
    const container = document.getElementById('latestAchievement');
    if (!container) return;

    if (!achievements || achievements.length === 0) {
        container.innerHTML = '<p class="text-muted">No achievements yet. Keep going! 🚀</p>';
        return;
    }

    const unlocked = achievements.filter(a => a.unlocked);
    if (unlocked.length === 0) {
        container.innerHTML = '<p class="text-muted">No achievements unlocked yet. Complete tasks to earn them! 🏆</p>';
        return;
    }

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
        
        // چک کردن ایمن
        const xpGained = result?.xp_gained || 0;
        const leveledUp = result?.leveled_up || false;
        const level = result?.level || 1;
        
        alert(`✅ Task completed! +${xpGained} XP`);
        
        if (leveledUp) {
            alert(`🎉 Level Up! You are now Level ${level}!`);
        }
        
        await loadDashboard();
    } catch (error) {
        console.error('Toggle task error:', error);
        alert(error.message || 'Error completing task');
    }
}